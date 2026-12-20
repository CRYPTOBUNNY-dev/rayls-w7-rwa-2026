#!/usr/bin/env python3
"""Supplemental live read-only checks: Ondo USDY on Ethereum and the TokenOne vault (RLSTKONE02)
share delivery on Rayls Public Chain (December 19, 2026), plus BlackRock BUIDL on Arbitrum One (December 20, 2026).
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

ARB = "https://arb1.arbitrum.io/rpc"
BUIDL_ARB = "0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872"  # BlackRock official token addresses, "Arbitrum: 0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872"
ETH_USD_FEED = "0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419"  # Chainlink ETH/USD on Ethereum
EIP1967_IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"

def revert_reason(err):
    data = (err or {}).get("data")
    if isinstance(data, dict): data = data.get("data")
    if isinstance(data, str) and data.startswith("0x08c379a0"):
        b = bytes.fromhex(data[10:]); ln = int.from_bytes(b[32:64], "big")
        return b[64:64+ln].decode("utf-8", "replace")
    return (err or {}).get("message")

def buidl_arbitrum():
    out = {"started_utc": now(), "rpc": ARB, "token": BUIDL_ARB,
           "token_source": "https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses",
           "explorer": "https://arbiscan.io/token/" + BUIDL_ARB}
    out["chain_id"] = int(rpc(ARB, "eth_chainId", [])["result"], 16)
    bn = rpc(ARB, "eth_blockNumber", [])["result"]
    blk = rpc(ARB, "eth_getBlockByNumber", [bn, False])["result"]
    out["pinned_block"], out["pinned_block_time_utc"] = int(bn, 16), ts(ARB, bn)
    out["pinned_block_l1_block"] = int(blk["l1BlockNumber"], 16) if blk.get("l1BlockNumber") else None
    out["token_code_bytes"] = (len(rpc(ARB, "eth_getCode", [BUIDL_ARB, bn])["result"]) - 2)//2
    impl = rpc(ARB, "eth_getStorageAt", [BUIDL_ARB, EIP1967_IMPL, bn])["result"]
    out["eip1967_implementation"] = "0x" + impl[-40:]
    out["upgradeable_proxy"] = int(impl, 16) != 0
    for s in ["name()", "symbol()"]: out[s[:-2]] = dec_string(call(ARB, BUIDL_ARB, s, "", bn)["result"])
    dec = dec_uint(call(ARB, BUIDL_ARB, "decimals()", "", bn)["result"]); out["decimals"] = dec
    out["totalSupply"] = dec_uint(call(ARB, BUIDL_ARB, "totalSupply()", "", bn)["result"]) / 10**dec
    out["walletCount"] = dec_uint(call(ARB, BUIDL_ARB, "walletCount()", "", bn)["result"])
    out["isPaused"] = b1(call(ARB, BUIDL_ARB, "isPaused()", "", bn))
    fresh = "0x" + secrets.token_hex(20)
    out["fresh_wallet"] = {"address": fresh,
        "nonce": int(rpc(ARB, "eth_getTransactionCount", [fresh, bn])["result"], 16),
        "code_bytes": (len(rpc(ARB, "eth_getCode", [fresh, bn])["result"]) - 2)//2,
        "balanceOf_raw": dec_uint(call(ARB, BUIDL_ARB, "balanceOf(address)", enc_addr(fresh), bn)["result"])}
    # addresses seen in BUIDL Transfer logs over the last ~10M Arbitrum blocks (the RPC allows 10M per query)
    T = "0x" + keccak256(b"Transfer(address,address,uint256)").hex()
    span = 9_999_999
    lg = rpc(ARB, "eth_getLogs", [{"address": BUIDL_ARB, "topics": [T], "fromBlock": hex(int(bn, 16) - span), "toBlock": bn}])
    logs = lg.get("result") or []
    out["transfer_log_scan"] = {"from_block": int(bn, 16) - span, "to_block": int(bn, 16), "transfer_logs": len(logs)}
    cands = []
    for l in logs:
        for t in l["topics"][1:3]:
            a = "0x" + t[-40:]
            if int(a, 16) and a not in cands: cands.append(a)
    seen = []
    for a in cands:
        seen.append({"address": a, "code_bytes": (len(rpc(ARB, "eth_getCode", [a, bn])["result"]) - 2)//2,
                     "balance": dec_uint(call(ARB, BUIDL_ARB, "balanceOf(address)", enc_addr(a), bn)["result"]) / 10**dec})
    out["addresses_seen"] = seen
    holders = sorted([x for x in seen if x["balance"] >= 1 and x["code_bytes"] == 0], key=lambda x: -x["balance"])
    big = holders[0]["address"]                      # largest holder: who-may-read public balance read
    sender = holders[-1]["address"]                  # a smaller holder EOA used as the transfer sender
    out["public_read_holder"] = big
    out["public_read_holder_balance"] = holders[0]["balance"]
    out["public_read_unauthenticated"] = True
    out["sender"] = sender
    out["sender_balance"] = holders[-1]["balance"]
    def sim(frm, to):
        r = rpc(ARB, "eth_call", [{"from": frm, "to": BUIDL_ARB, "data": selector("transfer(address,uint256)") + enc_addr(to) + enc_uint(10**dec)}, bn])
        if "result" in r: return {"reverted": False, "result": r["result"]}
        return {"reverted": True, "reason": revert_reason(r["error"]), "raw_error": r["error"]}
    out["sim_sender_to_fresh"] = sim(sender, fresh)
    out["sim_largest_holder_to_fresh"] = sim(big, fresh)
    pc = call(ARB, BUIDL_ARB, "preTransferCheck(address,address,uint256)", enc_addr(sender) + enc_addr(fresh) + enc_uint(10**dec), bn)
    res = pc.get("result") or "0x"
    out["preTransferCheck_fresh"] = {"raw_result": res, "code": int(res[2:66], 16) if len(res) >= 66 else None,
                                     "reason": revert_reason({"data": "0x08c379a0" + res[2+128:]}) if len(res) > 130 else None}
    control = None
    for x in seen:
        if x["address"] != sender and not sim(sender, x["address"])["reverted"]:
            control = x["address"]; break
    out["control_receiver"] = control
    out["sim_control_sender_to_registered"] = sim(sender, control) if control else None
    if control:
        g = rpc(ARB, "eth_estimateGas", [{"from": sender, "to": BUIDL_ARB, "data": selector("transfer(address,uint256)") + enc_addr(control) + enc_uint(10**dec)}, bn])
        out["control_transfer_gas_estimate"] = int(g["result"], 16) if "result" in g else None
    gp = int(rpc(ARB, "eth_gasPrice", [])["result"], 16)
    out["gas_price_wei"] = gp
    out["gas_price_gwei"] = gp / 1e9
    feed = call(ETH, ETH_USD_FEED, "latestAnswer()")
    px = int(feed["result"], 16) / 1e8
    out["eth_usd"] = {"feed": ETH_USD_FEED, "chain": "ethereum", "price": px}
    out["cost_usd_basic_transfer_21000_gas"] = 21000 * gp / 1e18 * px
    if out.get("control_transfer_gas_estimate"):
        out["cost_usd_buidl_transfer"] = out["control_transfer_gas_estimate"] * gp / 1e18 * px
    out["finished_utc"] = now()
    return out

if __name__ == "__main__":
    p = os.path.join(H, "raw", "supplemental_checks.json")
    prev = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    data = {"description": "Supplemental read-only checks run after the 06:25:55 UTC committed run (USDY on Ethereum and the TokenOne vault on Rayls, December 19, 2026; BUIDL on Arbitrum One, December 20, 2026); the five original raw files are unchanged."}
    # The December 19 USDY and TokenOne vault records are kept exactly as committed; they are only run if missing.
    data["usdy_ethereum"] = prev["usdy_ethereum"] if "usdy_ethereum" in prev else usdy()
    data["tokenone_vault_rayls"] = prev["tokenone_vault_rayls"] if "tokenone_vault_rayls" in prev else vault()
    data["buidl_arbitrum"] = buidl_arbitrum()
    with open(p, "w", newline="\n") as f:
        json.dump(data, f, indent=1, sort_keys=True); f.write("\n")
    print("wrote", p)
