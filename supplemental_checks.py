#!/usr/bin/env python3
"""Supplemental live read-only checks (December 19, 2026): Ondo USDY on Ethereum and the
TokenOne vault (RLSTKONE02) share delivery on Rayls Public Chain.
Writes raw/supplemental_checks.json. Does not touch the five raw files of the 06:25:55 UTC run.
Stdlib only. eth_call / eth_getLogs / eth_getTransactionByHash / balanceOf reads only. No keys, no transactions."""
import json, os, sys, time, secrets
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "lib"))
from rpc import rpc, call, get_json, enc_addr, enc_uint, dec_uint, dec_addr, dec_string
from keccak import keccak256, selector

ETH = "https://ethereum-rpc.publicnode.com"
RAYLS = "https://mainnet-rpc.rayls.com/"
EXPLORER = "https://explorer.rayls.com/api/v2"
USDY = "0x96F6eF951840721AdBF46Ac996b59E0235CB985C"   # docs.ondo.finance/addresses, "The USDY token on Ethereum"
VAULT = "0x1811630B90e6966573e809270a5e9316A25DE6fe"  # RLSTKONE02, Rayls Token One 02 (Rayls explorer token search)
CLAIM_TX = "0x2ca2145deff94ea870d73a994437f688a802983e395fa57a48abe6f7be0acf21"
now = lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
def ts(url, b):
    blk = rpc(url, "eth_getBlockByNumber", [b, False])["result"]
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(blk["timestamp"], 16)))
def b1(r):
    v = r.get("result"); return None if v in (None, "0x") else int(v, 16) == 1

def usdy():
    out = {"started_utc": now(), "rpc": ETH, "token": USDY, "token_source": "https://docs.ondo.finance/addresses"}
    bn = rpc(ETH, "eth_blockNumber", [])["result"]
    out["pinned_block"], out["pinned_block_time_utc"] = int(bn, 16), ts(ETH, bn)
    for s in ["name()", "symbol()"]: out[s[:-2]] = dec_string(call(ETH, USDY, s, "", bn)["result"])
    dec = dec_uint(call(ETH, USDY, "decimals()", "", bn)["result"]); out["decimals"] = dec
    out["totalSupply"] = dec_uint(call(ETH, USDY, "totalSupply()", "", bn)["result"]) / 10**dec
    lists = {}
    for s in ["allowlist()", "blocklist()", "sanctionsList()"]:
        lists[s[:-2]] = dec_addr(call(ETH, USDY, s, "", bn)["result"])
    out["lists"] = lists
    fresh = "0x" + secrets.token_hex(20)
    out["fresh_wallet"] = {"address": fresh,
        "nonce": int(rpc(ETH, "eth_getTransactionCount", [fresh, bn])["result"], 16),
        "code_bytes": (len(rpc(ETH, "eth_getCode", [fresh, bn])["result"]) - 2)//2}
    q = {"allowlist": "isAllowed(address)", "blocklist": "isBlocked(address)", "sanctionsList": "isSanctioned(address)"}
    res = {}
    for k, s in q.items():
        r = call(ETH, lists[k], s, enc_addr(fresh), bn)
        res[k] = {"call": s, "contract": lists[k], "raw_result": r.get("result"), "value": b1(r)}
    out["fresh_wallet_list_checks"] = res
    zero = "0x" + "0"*40
    out["zero_address_isAllowed"] = b1(call(ETH, lists["allowlist"], "isAllowed(address)", enc_addr(zero), bn))
    code = rpc(ETH, "eth_getCode", [lists["allowlist"], bn])["result"]
    out["allowlist_code"] = code
    out["allowlist_code_bytes"] = (len(code)-2)//2
    # holders seen in recent USDY Transfer logs, used as the sender and the passing control
    T = "0x" + keccak256(b"Transfer(address,address,uint256)").hex()
    logs = rpc(ETH, "eth_getLogs", [{"address": USDY, "topics": [T], "fromBlock": hex(int(bn,16)-5000), "toBlock": bn}]).get("result") or []
    cands = []
    for l in logs:
        for t in l["topics"][1:3]:
            a = "0x" + t[-40:]
            if int(a,16) and a not in cands: cands.append(a)
    eoas = [a for a in cands if len(rpc(ETH, "eth_getCode", [a, bn])["result"]) <= 2
            and dec_uint(call(ETH, USDY, "balanceOf(address)", enc_addr(a), bn)["result"]) >= 10**dec]
    holder, control = eoas[0], eoas[1]
    out["holder"], out["control_receiver"] = holder, control
    out["holder_balance"] = dec_uint(call(ETH, USDY, "balanceOf(address)", enc_addr(holder), bn)["result"]) / 10**dec
    def sim(frm, to):
        r = rpc(ETH, "eth_call", [{"from": frm, "to": USDY, "data": selector("transfer(address,uint256)") + enc_addr(to) + enc_uint(10**dec)}, bn])
        if "result" in r: return {"reverted": False, "result": r["result"]}
        return {"reverted": True, "raw_error": r["error"]}
    out["sim_holder_to_fresh"] = sim(holder, fresh)
    out["sim_control_holder_to_holder"] = sim(holder, control)
    out["finished_utc"] = now()
    return out

def vault():
    out = {"started_utc": now(), "rpc": RAYLS, "vault_share_token": VAULT, "claim_tx": CLAIM_TX,
           "explorer_logs_api": f"{EXPLORER}/transactions/{CLAIM_TX}/logs"}
    bn = rpc(RAYLS, "eth_blockNumber", [])["result"]
    out["pinned_block"], out["pinned_block_time_utc"] = int(bn, 16), ts(RAYLS, bn)
    out["share_name"] = dec_string(call(RAYLS, VAULT, "name()", "", bn)["result"])
    out["share_symbol"] = dec_string(call(RAYLS, VAULT, "symbol()", "", bn)["result"])
    dec = dec_uint(call(RAYLS, VAULT, "decimals()", "", bn)["result"]); out["share_decimals"] = dec
    out["share_totalSupply"] = dec_uint(call(RAYLS, VAULT, "totalSupply()", "", bn)["result"]) / 10**dec
    asset = dec_addr(call(RAYLS, VAULT, "asset()", "", bn)["result"]); out["asset"] = asset
    out["asset_symbol"] = dec_string(call(RAYLS, asset, "symbol()", "", bn)["result"])
    tx = rpc(RAYLS, "eth_getTransactionByHash", [CLAIM_TX])["result"]
    out["tx_rpc"] = tx
    tb = tx["blockNumber"]
    out["tx_block"], out["tx_block_time_utc"] = int(tb, 16), ts(RAYLS, tb)
    inp = tx["input"]; sel = inp[:10]
    out["selector"] = sel
    out["selector_matches_claimSharesOnBehalf_address_array"] = sel == selector("claimSharesOnBehalf(address[])")
    words = [inp[10+64*i:10+64*(i+1)] for i in range((len(inp)-10)//64)]
    n = int(words[1], 16)
    claimed = ["0x" + w[-40:] for w in words[2:2+n]]
    out["calldata_controllers"] = claimed
    rc = rpc(RAYLS, "eth_getTransactionReceipt", [CLAIM_TX])
    out["receipt_rpc"] = rc.get("result")
    out["receipt_rpc_note"] = None if rc.get("result") else "public Rayls RPC returned null for this receipt (older receipts are pruned)"
    ex = get_json(f"{EXPLORER}/transactions/{CLAIM_TX}/logs")["items"]
    out["explorer_logs_raw"] = ex
    TR = "0x" + keccak256(b"Transfer(address,address,uint256)").hex()
    DP = "0x" + keccak256(b"Deposit(address,address,uint256,uint256)").hex()
    logs = sorted(ex, key=lambda l: l["index"])
    deliveries = []
    for i, l in enumerate(logs):
        if l["address"]["hash"].lower() != VAULT.lower() or l["topics"][0] != TR: continue
        frm, to = "0x" + l["topics"][1][-40:], "0x" + l["topics"][2][-40:]
        amt = int(l["data"], 16)
        nxt = logs[i+1] if i+1 < len(logs) else None
        dep = None
        if nxt and nxt["topics"][0] == DP and nxt["address"]["hash"].lower() == VAULT.lower():
            d = nxt["data"][2:]
            dep = {"log_index": nxt["index"], "owner": "0x" + nxt["topics"][2][-40:],
                   "assets_raw": int(d[0:64], 16), "shares_raw": int(d[64:128], 16)}
        bal = dec_uint(call(RAYLS, VAULT, "balanceOf(address)", enc_addr(to), bn)["result"])
        deliveries.append({"transfer_log_index": l["index"], "from": frm, "recipient": to,
            "shares_raw": amt, "shares": amt / 10**dec, "paired_deposit": dep,
            "deposit_owner_matches_recipient": bool(dep) and dep["owner"].lower() == to.lower(),
            "deposit_shares_match_transfer": bool(dep) and dep["shares_raw"] == amt,
            "recipient_in_calldata": to.lower() in [c.lower() for c in claimed],
            "recipient_balance_at_pinned_block_raw": bal,
            "recipient_balance_equals_delivered": bal == amt})
    out["deliveries"] = deliveries
    out["delivery_count"] = len(deliveries)
    out["total_shares_delivered_raw"] = sum(d["shares_raw"] for d in deliveries)
    out["total_shares_delivered"] = out["total_shares_delivered_raw"] / 10**dec
    out["tx_sender"] = tx["from"]
    out["finished_utc"] = now()
    return out

if __name__ == "__main__":
    data = {"description": "Supplemental read-only checks run after the 06:25:55 UTC committed run; the five original raw files are unchanged.",
            "usdy_ethereum": usdy(), "tokenone_vault_rayls": vault()}
    p = os.path.join(H, "raw", "supplemental_checks.json")
    with open(p, "w", newline="\n") as f:
        json.dump(data, f, indent=1, sort_keys=True); f.write("\n")
    print("wrote", p)
