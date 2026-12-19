#!/usr/bin/env python3
"""Offline check of raw/supplemental_checks.json (stdlib only, no network, runs on Linux, macOS and Windows).
1. Every file listed in hashes.sha256 matches its SHA-256.
2. USDY: the saved list results and transfer simulations are internally consistent.
3. TokenOne vault: re-decodes the saved claim calldata and explorer logs and re-checks every delivery match.
Usage: python3 verify_supplemental.py"""
import hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "lib"))
from keccak import keccak256, selector

fails = []
def ok(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond: fails.append(msg)

# 1. hashes
n = 0
for line in open(os.path.join(H, "hashes.sha256"), encoding="utf-8"):
    line = line.strip()
    if not line: continue
    h, name = line.split(None, 1)
    name = name.lstrip("*").strip()
    got = hashlib.sha256(open(os.path.join(H, name), "rb").read()).hexdigest()
    n += 1
    ok(got == h, f"sha256 {name}")
print(f"{n} files listed in hashes.sha256")

d = json.load(open(os.path.join(H, "raw", "supplemental_checks.json"), encoding="utf-8"))

# 2. USDY
u = d["usdy_ethereum"]
ok(u["token"].lower() == "0x96f6ef951840721adbf46ac996b59e0235cb985c" and u["symbol"] == "USDY", "USDY token address and symbol")
ok(u["fresh_wallet"]["nonce"] == 0 and u["fresh_wallet"]["code_bytes"] == 0, "USDY fresh wallet has nonce 0 and no code")
c = u["fresh_wallet_list_checks"]
ok(int(c["allowlist"]["raw_result"], 16) == 1 and c["allowlist"]["value"] is True, "USDY allowlist isAllowed(fresh) = true")
ok(int(c["blocklist"]["raw_result"], 16) == 0 and c["blocklist"]["value"] is False, "USDY blocklist isBlocked(fresh) = false")
ok(int(c["sanctionsList"]["raw_result"], 16) == 0 and c["sanctionsList"]["value"] is False, "USDY sanctionsList isSanctioned(fresh) = false")
ok(u["sim_holder_to_fresh"]["reverted"] is False and int(u["sim_holder_to_fresh"]["result"], 16) == 1, "USDY simulated transfer holder -> fresh wallet succeeds")
ok(u["sim_control_holder_to_holder"]["reverted"] is False, "USDY passing control holder -> holder succeeds")
print(f"      USDY pinned Ethereum block {u['pinned_block']} ({u['pinned_block_time_utc']}), totalSupply {u['totalSupply']:,.2f}")

# 3. TokenOne vault
v = d["tokenone_vault_rayls"]
V = v["vault_share_token"].lower()
tx = v["tx_rpc"]
inp = tx["input"]
ok(tx["hash"].lower() == v["claim_tx"].lower(), "vault claim tx hash matches")
ok(int(tx["blockNumber"], 16) == v["tx_block"], f"vault claim tx is in Rayls block {v['tx_block']}")
ok(inp[:10] == selector("claimSharesOnBehalf(address[])"), "calldata selector is claimSharesOnBehalf(address[])")
words = [inp[10+64*i:10+64*(i+1)] for i in range((len(inp)-10)//64)]
cnt = int(words[1], 16)
claimed = ["0x" + w[-40:] for w in words[2:2+cnt]]
ok(claimed == [a.lower() for a in v["calldata_controllers"]] and cnt == 3, "calldata lists 3 controllers")
TR = "0x" + keccak256(b"Transfer(address,address,uint256)").hex()
DP = "0x" + keccak256(b"Deposit(address,address,uint256,uint256)").hex()
logs = sorted(v["explorer_logs_raw"], key=lambda l: l["index"])
pairs = []
for i, l in enumerate(logs):
    if l["transaction_hash"].lower() != v["claim_tx"].lower():
        fails.append("log from another tx"); continue
    if l["address"]["hash"].lower() == V and l["topics"][0] == TR:
        to = "0x" + l["topics"][2][-40:]; amt = int(l["data"], 16)
        nxt = logs[i+1] if i + 1 < len(logs) else None
        good = bool(nxt) and nxt["topics"][0] == DP and ("0x" + nxt["topics"][2][-40:]) == to and int(nxt["data"][2:][64:128], 16) == amt
        pairs.append((l["index"], nxt["index"] if nxt else None, to, amt, good))
ok(len(pairs) == 3, f"3 RLSTKONE02 Transfer logs in the claim ({len(pairs)} found)")
for (ti, di, to, amt, good), saved in zip(pairs, v["deliveries"]):
    ok(good, f"Transfer log {ti} -> Deposit log {di}: same owner and same share amount")
    ok(to in claimed, f"Transfer log {ti} recipient is one of the 3 controllers in the calldata")
    ok(saved["transfer_log_index"] == ti and saved["shares_raw"] == amt and saved["recipient"].lower() == to, f"Transfer log {ti} matches saved delivery record")
    ok(saved["recipient_balance_at_pinned_block_raw"] == amt, f"Transfer log {ti} recipient balance at Rayls block {v['pinned_block']} equals the delivered shares")
tot = sum(p[3] for p in pairs)
ok(tot == v["total_shares_delivered_raw"], f"total shares delivered {tot / 10**v['share_decimals']:,.6f} RLSTKONE02")
print(f"      vault balances pinned at Rayls block {v['pinned_block']} ({v['pinned_block_time_utc']})")

print()
if fails:
    print(f"{len(fails)} check(s) FAILED"); sys.exit(1)
print("All supplemental checks passed.")
