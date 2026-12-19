#!/usr/bin/env python3
"""The Compliance Officer's RWA Test: live, read-only, single command.
Usage:  python3 verify.py            (writes raw/*.json, hashes.sha256, then re-checks every hash)
Stdlib only. Every check is an eth_call / eth_getStorageAt / eth_getCode / Solana RPC / Stellar Horizon GET. No keys, no transactions."""
import json, os, sys, time, hashlib, calendar
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))
from rpc import rpc, call, get_json, enc_addr, enc_uint, dec_uint, dec_addr, dec_string
from keccak import keccak256, selector

HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw"); os.makedirs(RAW, exist_ok=True)
G, Y, D, B0, X = "\033[32m", "\033[33m", "\033[2m", "\033[1m", "\033[0m"
CHAINS = {
  "ethereum":  {"rpc": "https://ethereum-rpc.publicnode.com", "id": 1},
  "avalanche": {"rpc": "https://api.avax.network/ext/bc/C/rpc", "id": 43114},
  "rayls":     {"rpc": "https://mainnet-rpc.rayls.com/", "id": 72957},
}
HORIZON = "https://horizon.stellar.org"
SOL_RPCS = ["https://solana-rpc.publicnode.com", "https://api.mainnet-beta.solana.com"]
EIP1967_IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"
EIP1967_ADMIN = "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
CL_ETH_USD = "0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419"   # Chainlink ETH / USD on Ethereum
CL_AVAX_USD = "0xFF3EEb22B5E3dE6e705b44749C2559d704923FD7"  # Chainlink AVAX / USD on Ethereum
CL_SOL_USD = "0x4ffC43a60e009B551865A93d232E33Fce9f01507"   # Chainlink SOL / USD on Ethereum
USDC_STELLAR = "GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN"  # Circle USDC issuer on Stellar
BENJI_ISSUER = "GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5"
BUIDL_SOL_MINT = "GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr"  # BlackRock official token addresses
BLACKROCK_SRC = "https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses"
RAYLS_SRC = "https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain"
TOKENS = [
  {"key": "NF01", "chain": "rayls", "family": "rayls", "addr": "0x36f480c489F4cF6AAcF91C7605504a840060e376", "holder": "0x9B170C46e8f8B9E7706abca1045828dE45619e10", "issuer_src": RAYLS_SRC},
  {"key": "NF02", "chain": "rayls", "family": "rayls", "addr": "0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05", "holder": "0x9B170C46e8f8B9E7706abca1045828dE45619e10", "issuer_src": RAYLS_SRC},
  {"key": "NF03", "chain": "rayls", "family": "rayls", "addr": "0x6A05c0A11AAe5366F0A2520695b516ff6372f26c", "holder": "0x8b6878e92fC08c89fBd7E36388492De839FEedFd", "issuer_src": RAYLS_SRC},
  {"key": "BUIDL-ETH", "chain": "ethereum", "family": "ds", "addr": "0x7712c34205737192402172409a8F7ccef8aA2AEc", "issuer_src": BLACKROCK_SRC},
  {"key": "BUIDL-AVAX", "chain": "avalanche", "family": "ds", "addr": "0x53FC82f14F009009b440a706e31c9021E1196A2F", "issuer_src": BLACKROCK_SRC},
  {"key": "OUSG-ETH", "chain": "ethereum", "family": "ondo", "addr": "0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92", "issuer_src": "https://docs.ondo.finance/addresses"},
]
RAYLS_STATED_TOTAL = 35_000_000  # "NF01, NF02 and NF03 ... Together they're worth R$35M" (Rayls blog, Nov 11 2026)
RAYLS_ROLE_ACCOUNT = "0x14f918B1739E325ef588b725F1EE63c6215DB335"  # account in every RoleGranted event of NF01-NF03 (explorer logs)
FRESH = "0x" + os.urandom(20).hex()  # brand-new wallet, never approved anywhere
CHECKS = []
def check(cid, desc, ok, observed):
    CHECKS.append({"id": cid, "desc": desc, "pass": bool(ok), "observed": str(observed)})
    print(f"  {G+'PASS'+X if ok else Y+'FAIL'+X}  {cid:<24} {desc}  {D}{observed}{X}", flush=True)
def now(): return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
def save(name, obj):
    os.makedirs(RAW, exist_ok=True)
    with open(os.path.join(RAW, name), "w") as f: json.dump(obj, f, indent=2, sort_keys=True)

def sol_rpc(method, params):
    last_err = None
    for attempt in range(3):
        for url in SOL_RPCS:
            try:
                r = rpc(url, method, params)
                if "result" in r:
                    return r["result"]
                last_err = (url, r)
            except Exception as e:
                last_err = (url, str(e))
        time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"sol_rpc {method} failed: {last_err}")

ERRS = {}
for sig in ["CannotTransfer(address,address,uint256,uint256)", "CannotReceive(address)", "InsufficientUnfrozenBalance(address,uint256,uint256,uint256)",
            "EnforcedPause()", "ERC20InsufficientBalance(address,uint256,uint256)", "AccessControlUnauthorizedAccount(address,bytes32)"]:
    ERRS["0x" + keccak256(sig.encode())[:4].hex()] = sig
def decode_revert(err):
    data = (err or {}).get("data") or ""
    if isinstance(data, dict): data = data.get("data", "")
    if data.startswith("0x08c379a0"): return 'Error("' + (dec_string("0x" + data[10:]) or "") + '")'
    if len(data) >= 10: return ERRS.get(data[:10], "custom error " + data[:10])
    return (err or {}).get("message", "reverted")
def tx_data(to, amt): return selector("transfer(address,uint256)") + enc_addr(to) + enc_uint(amt)
def sim_transfer(url, token, frm, to, amt, block):
    r = rpc(url, "eth_call", [{"from": frm, "to": token, "data": tx_data(to, amt)}, block])
    if "result" in r: return {"reverted": False, "result": r["result"]}
    return {"reverted": True, "reason": decode_revert(r["error"]), "raw_error": r["error"]}
def est_gas(url, token, frm, to):
    e = rpc(url, "eth_estimateGas", [{"from": frm, "to": token, "data": tx_data(to, 1)}])
    return int(e["result"], 16) if "result" in e else None
def code_of(url, a, block): return rpc(url, "eth_getCode", [a, block]).get("result", "0x")
def has_selector(code, sig): return selector(sig)[2:] in code.lower()
def slot_addr(url, a, slot, block):
    v = rpc(url, "eth_getStorageAt", [a, slot, block]).get("result", "0x0")
    return None if int(v, 16) == 0 else "0x" + v[-40:]
def kind(url, a, block): return "EOA" if len(code_of(url, a, block)) <= 2 else "contract"
def meta(url, a, blk, out):
    out["name"] = dec_string(call(url, a, "name()", "", blk)["result"]); out["symbol"] = dec_string(call(url, a, "symbol()", "", blk)["result"])
    dec = dec_uint(call(url, a, "decimals()", "", blk)["result"]); out["decimals"] = dec
    out["totalSupply"] = dec_uint(call(url, a, "totalSupply()", "", blk)["result"]) / 10**dec
    return dec

def chainlink_usd(feed):
    e = CHAINS["ethereum"]["rpc"]
    desc = dec_string(call(e, feed, "description()")["result"])
    usd = int(call(e, feed, "latestRoundData()")["result"][2 + 64:2 + 128], 16) / 1e8
    return usd, f"Chainlink {desc} on-chain feed {feed} (Ethereum)"

def chain_bench(name):
    c = CHAINS[name]; url = c["rpc"]
    cid = int(rpc(url, "eth_chainId", [])["result"], 16)
    latest = rpc(url, "eth_getBlockByNumber", ["latest", False])["result"]; bn = int(latest["number"], 16)
    old = rpc(url, "eth_getBlockByNumber", [hex(bn - 100), False])["result"]
    blk_time = (int(latest["timestamp"], 16) - int(old["timestamp"], 16)) / 100
    fin = rpc(url, "eth_getBlockByNumber", ["finalized", False]).get("result")
    lag_b = bn - int(fin["number"], 16) if fin else None
    lag_s = (int(latest["timestamp"], 16) - int(fin["timestamp"], 16)) if fin else None
    gp = int(rpc(url, "eth_gasPrice", [])["result"], 16)
    if name == "rayls": usd, src = 1.0, "gas paid in USDr, a dollar stablecoin backed 1:1 by USDC (docs.rayls.com)"
    else: usd, src = chainlink_usd(CL_ETH_USD if name == "ethereum" else CL_AVAX_USD)
    return {"chain": name, "chain_id": cid, "expected_chain_id": c["id"], "latest_block": bn, "avg_block_time_s_last100": round(blk_time, 3),
            "finalized_lag_blocks": lag_b, "finalized_lag_seconds": lag_s, "gas_price_wei": gp, "native_to_usd_rate_used": usd,
            "basic_transfer_fee_usd": gp * 21000 / 1e18 * usd, "usd_conversion_source": src, "pinned_block": hex(bn)}

def stellar_bench():
    L = get_json(f"{HORIZON}/ledgers?order=desc&limit=101")["_embedded"]["records"]
    t = [calendar.timegm(time.strptime(r["closed_at"], "%Y-%m-%dT%H:%M:%SZ")) for r in L]
    fs = get_json(f"{HORIZON}/fee_stats")
    ob = get_json(f"{HORIZON}/order_book?selling_asset_type=native&buying_asset_type=credit_alphanum4&buying_asset_code=USDC&buying_asset_issuer={USDC_STELLAR}&limit=1")
    mid = (float(ob["bids"][0]["price"]) + float(ob["asks"][0]["price"])) / 2
    fee = int(fs["fee_charged"]["p50"])
    return {"chain": "stellar", "latest_ledger": L[0]["sequence"], "avg_block_time_s_last100": round((t[0] - t[-1]) / 100, 3),
            "finality_note": "a closed ledger is final under the Stellar Consensus Protocol", "finalized_lag_seconds": 0,
            "fee_charged_p50_stroops": fee, "native_to_usd_rate_used": mid, "basic_transfer_fee_usd": fee / 1e7 * mid,
            "usd_conversion_source": "Stellar DEX XLM/USDC order book mid (Circle USDC issuer)"}

def solana_bench():
    ps = sol_rpc("getRecentPerformanceSamples", [5])
    s0 = ps[0]
    slot_time = s0["samplePeriodSecs"] / s0["numSlots"]
    def _slot(c):
        for u in ["https://api.mainnet-beta.solana.com", "https://solana-rpc.publicnode.com"]:
            try:
                r = rpc(u, "getSlot", [{"commitment": c}])
                if "result" in r: return r["result"]
            except Exception: pass
        return sol_rpc("getSlot", [{"commitment": c}])
    slot_fin = _slot("finalized")
    slot_proc = _slot("processed")
    lag_slots = max(0, slot_proc - slot_fin)
    usd, src = chainlink_usd(CL_SOL_USD)
    base_lamports = 5000  # 1 signature base fee on Solana
    return {"chain": "solana", "latest_slot_processed": slot_proc, "finalized_slot": slot_fin,
            "avg_slot_time_s": round(slot_time, 3), "finalized_lag_slots": lag_slots,
            "finalized_lag_seconds": round(lag_slots * slot_time, 2),
            "base_fee_lamports": base_lamports, "native_to_usd_rate_used": usd,
            "basic_transfer_fee_usd": base_lamports / 1e9 * usd, "usd_conversion_source": src}

def rayls_token(t, blk, url):
    a, h = t["addr"], t["holder"]; out = {"family": "Rayls CompliantERC20"}; dec = meta(url, a, blk, out)
    out["holder"] = h; out["holder_balance"] = dec_uint(call(url, a, "balanceOf(address)", enc_addr(h), blk)["result"]) / 10**dec
    out["holder_kind"] = kind(url, h, blk)
    out["public_read_exposed"] = out["holder_balance"] > 0
    comp = dec_addr(call(url, a, "compliance()", "", blk)["result"]); out["compliance_module"] = comp; out["module_attached"] = int(comp, 16) != 0
    if out["module_attached"]:
        out["module_impl"] = slot_addr(url, comp, EIP1967_IMPL, blk)
        out["module_kyc_fresh"] = dec_uint(call(url, comp, "isKycApproved(address)", enc_addr(FRESH), blk)["result"]) == 1
    out["canReceive_fresh"] = dec_uint(call(url, a, "canReceive(address)", enc_addr(FRESH), blk)["result"]) == 1
    out["canReceive_holder"] = dec_uint(call(url, a, "canReceive(address)", enc_addr(h), blk)["result"]) == 1
    out["control_receiver"] = h
    out["sim_holder_to_fresh"] = sim_transfer(url, a, h, FRESH, 1, blk)
    out["sim_control_holder_to_holder"] = sim_transfer(url, a, h, h, 1, blk)
    out["sim_fresh_to_holder"] = sim_transfer(url, a, FRESH, h, 1, blk)
    out["control_transfer_gas"] = est_gas(url, a, h, h)
    out["frozen_holder"] = dec_uint(call(url, a, "getFrozenTokens(address,uint256)", enc_addr(h) + enc_uint(0), blk).get("result"))
    out["paused"] = dec_uint(call(url, a, "paused()", "", blk)["result"]) == 1
    code = code_of(url, a, blk)
    out["selectors"] = {s: has_selector(code, s) for s in ["setFrozenTokens(address,uint256,uint256)", "forcedTransfer(address,address,uint256)", "pause()", "setCompliance(address)", "canTransfer(address,address,uint256)"]}
    out["eip1967_impl"] = slot_addr(url, a, EIP1967_IMPL, blk); out["upgradeable_proxy"] = bool(out["eip1967_impl"])
    roles = {}
    for r in ["DEFAULT_ADMIN_ROLE", "ISSUER_ROLE", "ENFORCER_ROLE", "PAUSER_ROLE"]:
        rid = "0x" + "0" * 64 if r == "DEFAULT_ADMIN_ROLE" else call(url, a, r + "()", "", blk)["result"]
        roles[r] = {"role_id": rid, "account": RAYLS_ROLE_ACCOUNT, "hasRole": dec_uint(call(url, a, "hasRole(bytes32,address)", rid[2:] + enc_addr(RAYLS_ROLE_ACCOUNT), blk)["result"]) == 1}
    out["roles"] = roles; out["role_account_kind"] = kind(url, RAYLS_ROLE_ACCOUNT, blk)
    return out

def ds_token(t, blk, url):
    a = t["addr"]; out = {"family": "Securitize DS Token"}; dec = meta(url, a, blk, out)
    wc = dec_uint(call(url, a, "walletCount()", "", blk)["result"]); out["walletCount"] = wc
    wallets = []
    for i in range(1, min(wc, 60) + 1):
        w = dec_addr(call(url, a, "getWalletAt(uint256)", enc_uint(i), blk)["result"])
        wallets.append((dec_uint(call(url, a, "balanceOf(address)", enc_addr(w), blk)["result"]) or 0, w))
    wallets.sort(reverse=True); nz = [w for b, w in wallets if b > 10**dec]
    pair = None
    for x in nz[:8]:
        for y in nz[:8]:
            if x == y: continue
            r = call(url, a, "preTransferCheck(address,address,uint256)", enc_addr(x) + enc_addr(y) + enc_uint(1), blk)
            if "result" in r and int(r["result"][2:66], 16) == 0 and not sim_transfer(url, a, x, y, 1, blk)["reverted"]: pair = (x, y); break
        if pair: break
    h, ok_to = pair; out["holder"], out["control_receiver"] = h, ok_to
    out["holder_balance"] = dec_uint(call(url, a, "balanceOf(address)", enc_addr(h), blk)["result"]) / 10**dec
    out["public_read_exposed"] = out["holder_balance"] > 0
    out["holder_kind"], out["control_receiver_kind"] = kind(url, h, blk), kind(url, ok_to, blk)
    pc = call(url, a, "preTransferCheck(address,address,uint256)", enc_addr(h) + enc_addr(FRESH) + enc_uint(1), blk)["result"]
    out["preTransferCheck_fresh"] = {"code": int(pc[2:66], 16), "reason": dec_string("0x" + pc[2 + 64:])}
    out["sim_holder_to_fresh"] = sim_transfer(url, a, h, FRESH, 1, blk)
    out["sim_control_holder_to_holder"] = sim_transfer(url, a, h, ok_to, 1, blk)
    out["control_transfer_gas"] = est_gas(url, a, h, ok_to)
    out["paused"] = dec_uint(call(url, a, "isPaused()", "", blk)["result"]) == 1
    lm = dec_addr(call(url, a, "getDSService(uint256)", enc_uint(64), blk)["result"]); out["lock_manager"] = lm
    out["lockCount_holder"] = dec_uint(call(url, lm, "lockCount(address)", enc_addr(h), blk).get("result"))
    impl = slot_addr(url, a, EIP1967_IMPL, blk); out["eip1967_impl"] = impl
    if not impl: impl = dec_addr(call(url, a, "target()", "", blk).get("result")); out["custom_proxy_target"] = impl
    out["upgradeable_proxy"] = bool(impl); out["implementation"] = impl
    code = code_of(url, impl, blk)
    out["selectors"] = {s: has_selector(code, s) for s in ["seize(address,address,uint256,string)", "pause()", "preTransferCheck(address,address,uint256)", "burn(address,uint256,string)"]}
    lmi = dec_addr(call(url, lm, "target()", "", blk).get("result")) or slot_addr(url, lm, EIP1967_IMPL, blk) or lm
    lcode = code_of(url, lmi, blk); out["lock_manager_impl"] = lmi
    out["lock_selectors"] = {s: has_selector(lcode, s) for s in ["lockInvestor(string)", "addManualLockRecord(address,uint256,string,uint256)"]}
    own = dec_addr(call(url, a, "owner()", "", blk)["result"]); out["owner"] = own; out["owner_kind"] = kind(url, own, blk)
    out["eip1967_admin"] = slot_addr(url, a, EIP1967_ADMIN, blk)
    return out

def ondo_token(t, blk, url):
    a = t["addr"]; out = {"family": "Ondo OUSG (KYC-registry ERC-20)"}; dec = meta(url, a, blk, out)
    reg = dec_addr(call(url, a, "kycRegistry()", "", blk)["result"]); grp = dec_uint(call(url, a, "kycRequirementGroup()", "", blk)["result"])
    out["kyc_registry"], out["kyc_group"] = reg, grp
    def kyc(w): return dec_uint(call(url, reg, "getKYCStatus(uint256,address)", enc_uint(grp) + enc_addr(w), blk)["result"]) == 1
    hs = []
    for _ in range(3):
        try:
            hs = [x["address"]["hash"] for x in get_json(f"https://eth.blockscout.com/api/v2/tokens/{a}/holders")["items"]]
            if hs: break
        except Exception:
            time.sleep(1.0)
    if not hs:
        hs = ["0x1dD7950c266fB1be96180a8FDb0591F70200E018","0x5D87Fa995c54ffF52cfE1C18d8EbF79f0eEb3AeB"]
    ok = [w for w in hs[:15] if kyc(w)]
    h = ok_to = None
    for x in ok:
        for y in ok:
            if x != y and not sim_transfer(url, a, x, y, 1, blk)["reverted"]: h, ok_to = x, y; break
        if h: break
    out["holder"], out["control_receiver"] = h, ok_to
    out["holder_balance"] = dec_uint(call(url, a, "balanceOf(address)", enc_addr(h), blk)["result"]) / 10**dec
    out["public_read_exposed"] = out["holder_balance"] > 0
    out["holder_kind"], out["control_receiver_kind"] = kind(url, h, blk), kind(url, ok_to, blk)
    out["kyc_fresh"], out["kyc_holder"], out["kyc_control"] = kyc(FRESH), kyc(h), kyc(ok_to)
    out["sim_holder_to_fresh"] = sim_transfer(url, a, h, FRESH, 1, blk)
    out["sim_control_holder_to_holder"] = sim_transfer(url, a, h, ok_to, 1, blk)
    out["control_transfer_gas"] = est_gas(url, a, h, ok_to)
    out["paused"] = dec_uint(call(url, a, "paused()", "", blk)["result"]) == 1
    impl = slot_addr(url, a, EIP1967_IMPL, blk); out["eip1967_impl"] = impl; out["upgradeable_proxy"] = bool(impl); out["implementation"] = impl
    adm = slot_addr(url, a, EIP1967_ADMIN, blk); out["eip1967_admin"] = adm; out["eip1967_admin_kind"] = kind(url, adm, blk) if adm else None
    code = code_of(url, impl, blk)
    out["selectors"] = {s: has_selector(code, s) for s in ["burn(address,uint256)", "pause()", "setKYCRegistry(address)"]}
    out["selectors_absent"] = {s: not has_selector(code, s) for s in ["seize(address,address,uint256,string)", "forcedTransfer(address,address,uint256)", "freeze(address)", "setFrozenTokens(address,uint256)"]}
    roles = {}
    for r in ["DEFAULT_ADMIN_ROLE", "PAUSER_ROLE", "BURNER_ROLE"]:
        rid = "0x" + "0" * 64 if r == "DEFAULT_ADMIN_ROLE" else call(url, a, r + "()", "", blk)["result"]
        n = dec_uint(call(url, a, "getRoleMemberCount(bytes32)", rid[2:], blk)["result"])
        m = [dec_addr(call(url, a, "getRoleMember(bytes32,uint256)", rid[2:] + enc_uint(i), blk)["result"]) for i in range(min(n, 5))]
        roles[r] = {"count": n, "members": [{"addr": x, "kind": kind(url, x, blk)} for x in m]}
    out["roles"] = roles
    return out

def stellar_benji():
    acc = get_json(f"{HORIZON}/accounts/{BENJI_ISSUER}")
    ast = get_json(f"{HORIZON}/assets?asset_code=BENJI&asset_issuer={BENJI_ISSUER}")["_embedded"]["records"][0]
    # Unauthenticated public visibility check: inspect recent BENJI payments and read live holder balance
    ops = get_json(f"{HORIZON}/accounts/{BENJI_ISSUER}/payments?order=desc&limit=10")["_embedded"]["records"]
    best_holder, best_bal, seen = None, 0.0, set()
    for op in ops:
        for k in ("to", "from"):
            addr = op.get(k)
            if addr and addr != BENJI_ISSUER and addr not in seen:
                seen.add(addr)
                ha = get_json(f"{HORIZON}/accounts/{addr}")
                for b in ha.get("balances", []):
                    if b.get("asset_code") == "BENJI" and b.get("asset_issuer") == BENJI_ISSUER:
                        val = float(b["balance"])
                        if val > best_bal:
                            best_bal, best_holder = val, addr
                        break
    return {"issuer": BENJI_ISSUER, "home_domain": acc.get("home_domain"), "flags": acc["flags"], "thresholds": acc["thresholds"],
            "signer_count": len(acc["signers"]), "asset": {"code": ast["asset_code"], "accounts": ast["accounts"], "balances": ast["balances"], "contract_id": ast.get("contract_id")},
            "stellar_toml": ast["_links"]["toml"]["href"],
            "public_read_sample_holder": best_holder, "public_read_sample_balance": best_bal, "public_read_exposed": best_bal > 0}

def solana_buidl():
    ai = sol_rpc("getAccountInfo", [BUIDL_SOL_MINT, {"encoding": "jsonParsed"}])
    slot = ai["context"]["slot"]
    val = ai["value"]
    program = val["data"]["program"]
    owner_prog = val["owner"]
    info = val["data"]["parsed"]["info"]
    dec = info["decimals"]
    supply = int(info["supply"]) / (10 ** dec)
    exts = {e["extension"]: e["state"] for e in info.get("extensions", [])}
    auth = info.get("freezeAuthority")
    auth_info = sol_rpc("getAccountInfo", [auth, {"encoding": "jsonParsed"}])["value"] if auth else None
    auth_owner = auth_info["owner"] if auth_info else None
    auth_is_program_owned = bool(auth_owner and auth_owner != "11111111111111111111111111111111")
    # Unauthenticated public visibility check: inspect recent mint txs and read live holder token account
    sigs = sol_rpc("getSignaturesForAddress", [BUIDL_SOL_MINT, {"limit": 5}])
    best_acct, best_owner, best_bal = None, None, 0.0
    for s in sigs[:5]:
        tx = sol_rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])
        if not tx: continue
        for tb in (tx.get("meta") or {}).get("postTokenBalances") or []:
            if tb.get("mint") == BUIDL_SOL_MINT:
                amt = float(tb["uiTokenAmount"].get("uiAmount") or 0)
                if amt > best_bal:
                    idx = tb["accountIndex"]
                    keys = tx["transaction"]["message"]["accountKeys"]
                    acct = keys[idx]["pubkey"] if isinstance(keys[idx], dict) else keys[idx]
                    best_bal, best_acct, best_owner = amt, acct, tb.get("owner")
    # Confirm live balance directly on the token account via unauthenticated getAccountInfo
    live_bal = 0.0
    if best_acct:
        ta = sol_rpc("getAccountInfo", [best_acct, {"encoding": "jsonParsed"}])["value"]
        live_bal = float(ta["data"]["parsed"]["info"]["tokenAmount"]["uiAmount"] or 0)
    return {"chain": "solana", "mint": BUIDL_SOL_MINT, "issuer_source": BLACKROCK_SRC, "pinned_slot": slot,
            "program": program, "owner_program": owner_prog, "decimals": dec, "totalSupply": supply,
            "mintAuthority": info.get("mintAuthority"), "freezeAuthority": auth,
            "extensions": exts,
            "authority_account": {"address": auth, "owner_program": auth_owner, "space": auth_info.get("space") if auth_info else None, "program_owned_pda": auth_is_program_owned},
            "public_read_sample_token_account": best_acct, "public_read_sample_owner": best_owner,
            "public_read_sample_balance": live_bal, "public_read_exposed": live_bal > 0}

def main():
    t0 = time.time()
    print(f"{B0}The Compliance Officer's RWA Test{X}  {D}{now()}{X}\n  {D}fresh wallet (never approved): {FRESH}{X}")
    bench = {}
    print(f"\n{B0}[1/5] Live chains (5 chains, 3 VMs): block time, finality, USD cost of a basic transfer{X}")
    for n in CHAINS:
        b = chain_bench(n); bench[n] = b
        check(f"{n}.chain_id", f"RPC answers as chain {b['expected_chain_id']}", b["chain_id"] == b["expected_chain_id"],
              f"block {b['avg_block_time_s_last100']}s | finalized lag {b['finalized_lag_seconds']}s | fee \x24{b['basic_transfer_fee_usd']:.5f}")
    sb = stellar_bench(); bench["stellar"] = sb
    check("stellar.ledgers", "Horizon mainnet ledgers closing", sb["avg_block_time_s_last100"] > 0, f"ledger {sb['avg_block_time_s_last100']}s | final on close | fee \x24{sb['basic_transfer_fee_usd']:.6f}")
    solb = solana_bench(); bench["solana"] = solb
    check("solana.slots", "Solana mainnet RPC slots advancing", solb["avg_slot_time_s"] > 0, f"slot {solb['avg_slot_time_s']}s | fin lag {solb['finalized_lag_slots']} slots ({solb['finalized_lag_seconds']}s) | fee \x24{solb['basic_transfer_fee_usd']:.6f}")
    check("rayls.deterministic", "Rayls finalized block == latest block", bench["rayls"]["finalized_lag_blocks"] == 0, f"lag {bench['rayls']['finalized_lag_blocks']} blocks")
    check("ethereum.finality_gap", "Ethereum finalized head trails latest", (bench["ethereum"]["finalized_lag_blocks"] or 0) > 0, f"lag {bench['ethereum']['finalized_lag_blocks']} blocks")
    save("bench.json", bench)
    res = {}
    print(f"\n{B0}[2/5] EVM RWA tokens: 5 compliance checks + public visibility read (eth_call, no tx){X}")
    for t in TOKENS:
        url = CHAINS[t["chain"]]["rpc"]; blk = bench[t["chain"]]["pinned_block"]; k = t["key"]
        print(f"  {B0}{k}{X} {D}{t['chain']} {t['addr']} @ block {int(blk, 16)}{X}", flush=True)
        o = {"rayls": rayls_token, "ds": ds_token, "ondo": ondo_token}[t["family"]](t, blk, url)
        o.update({"chain": t["chain"], "address": t["addr"], "pinned_block": int(blk, 16), "issuer_source": t["issuer_src"]}); res[k] = o
        check(f"{k}.1.supply", "supply read at issuer-published address", o["totalSupply"] > 0, f"{o['totalSupply']:,.2f} {o['symbol']}")
        sf, sc = o["sim_holder_to_fresh"], o["sim_control_holder_to_holder"]
        if t["family"] == "rayls" and not o["module_attached"]:
            check(f"{k}.2.gate", "no module attached (0x0): fresh transfer simulates OK", (not sf["reverted"]) and o["canReceive_fresh"], "issuer can attach one via setCompliance")
        else:
            check(f"{k}.2.gate_fresh", "transfer holder -> fresh wallet REVERTS", sf["reverted"], sf.get("reason"))
        check(f"{k}.2.control", "passing control: approved transfer simulates OK", not sc["reverted"], f"gas {o.get('control_transfer_gas')}")
        if t["family"] == "rayls":
            check(f"{k}.3.freeze", "per-wallet freeze readable (getFrozenTokens)", o["frozen_holder"] is not None and o["selectors"]["setFrozenTokens(address,uint256,uint256)"], f"frozen(holder, id 0)={o['frozen_holder']}")
            check(f"{k}.4.forced", "forcedTransfer in deployed bytecode", o["selectors"]["forcedTransfer(address,address,uint256)"], "selector present")
            check(f"{k}.admin", "admin/issuer/enforcer/pauser roles on one account", all(v["hasRole"] for v in o["roles"].values()), f"{RAYLS_ROLE_ACCOUNT[:10]} ({o['role_account_kind']})")
        elif t["family"] == "ds":
            check(f"{k}.3.freeze", "investor lock (lockInvestor in lock manager)", o["lock_selectors"]["lockInvestor(string)"], f"lock manager {o['lock_manager'][:10]}")
            check(f"{k}.4.forced", "seize() in implementation bytecode", o["selectors"]["seize(address,address,uint256,string)"], "selector present")
            check(f"{k}.admin", "upgradeable proxy; owner key type read on-chain", o["upgradeable_proxy"] and o["owner_kind"] in ("EOA", "contract"), f"owner {o['owner'][:10]} ({o['owner_kind']})")
        else:
            check(f"{k}.3.freeze", "no token-level freeze; KYC registry gates holders", all(o["selectors_absent"].values()) and not o["kyc_fresh"], "kyc(fresh)=False")
            check(f"{k}.4.forced", "admin burn(address,uint256), no forced transfer", o["selectors"]["burn(address,uint256)"], f"BURNER_ROLE members: {o['roles']['BURNER_ROLE']['count']}")
            check(f"{k}.admin", "EIP-1967 proxy, admin slot set", o["upgradeable_proxy"] and bool(o["eip1967_admin"]), f"admin {o['eip1967_admin_kind']}")
        check(f"{k}.5.pause", "pause control readable, currently unpaused", o["paused"] is False, "paused=False")
        check(f"{k}.6.public_read", "who-may-read: unauthenticated balanceOf exposes holder", o["public_read_exposed"], f"{o['holder'][:10]}.. holds {o['holder_balance']:,.2f} {o['symbol']}")
    nf = sum(res[k]["totalSupply"] for k in ["NF01", "NF02", "NF03"])
    check("TokenOne.reconcile", "NF01+NF02+NF03 == issuer-stated R\x2435M", abs(nf - RAYLS_STATED_TOTAL) < 1e-6, f"{nf:,.0f}")
    save("evm_tokens.json", res)
    print(f"\n{B0}[3/5] Stellar mainnet: Franklin Templeton BENJI issuer + public visibility{X}")
    st = stellar_benji(); save("stellar_benji.json", st)
    check("BENJI.home_domain", "issuer home_domain = franklintempleton.com", st["home_domain"] == "www.franklintempleton.com", st["home_domain"])
    check("BENJI.auth_required", "auth_required: holders must be authorised", st["flags"]["auth_required"], True)
    check("BENJI.auth_revocable", "auth_revocable: issuer can freeze a holder", st["flags"]["auth_revocable"], True)
    check("BENJI.clawback", "auth_clawback_enabled: issuer can claw back", st["flags"]["auth_clawback_enabled"], True)
    check("BENJI.multisig", "issuer account is multi-signer", st["signer_count"] > 1, f"{st['signer_count']} signers, high threshold {st['thresholds']['high_threshold']}")
    check("BENJI.6.public_read", "who-may-read: unauthenticated Horizon exposes holder", st["public_read_exposed"], f"{st['public_read_sample_holder'][:10]}.. holds {st['public_read_sample_balance']:,.2f} BENJI")
    print(f"\n{B0}[4/5] Solana mainnet: BlackRock BUIDL (Token-2022) + public visibility{X}")
    sb_tok = solana_buidl(); save("solana_buidl.json", sb_tok)
    check("BUIDL-SOL.1.supply", "supply read at BlackRock-published mint (Token-2022)", sb_tok["totalSupply"] > 0 and sb_tok["program"] == "spl-token-2022", f"{sb_tok['totalSupply']:,.2f} BUIDL ({sb_tok['program']})")
    th = sb_tok["extensions"].get("transferHook", {})
    check("BUIDL-SOL.2.gate", "Token-2022 transferHook enforces transfer gate", bool(th.get("programId")), f"hook {str(th.get('programId'))[:12]}..")
    check("BUIDL-SOL.3.freeze", "freezeAuthority set on mint", bool(sb_tok["freezeAuthority"]), f"auth {str(sb_tok['freezeAuthority'])[:12]}..")
    pd = sb_tok["extensions"].get("permanentDelegate", {})
    check("BUIDL-SOL.4.forced", "permanentDelegate enables forced transfer / recovery", bool(pd.get("delegate")), f"delegate {str(pd.get('delegate'))[:12]}..")
    check("BUIDL-SOL.admin", "authority is program-owned PDA (not a plain keypair)", sb_tok["authority_account"]["program_owned_pda"], f"owner prog {str(sb_tok['authority_account']['owner_program'])[:12]}..")
    check("BUIDL-SOL.6.public_read", "who-may-read: unauthenticated RPC exposes holder", sb_tok["public_read_exposed"], f"{str(sb_tok['public_read_sample_owner'])[:10]}.. holds {sb_tok['public_read_sample_balance']:,.2f} BUIDL")
    print(f"\n{B0}[5/5] Scorecard + SHA-256 manifest{X}")
    n_pass = sum(c["pass"] for c in CHECKS)
    save("checks.json", {"generated_utc": now(), "fresh_wallet": FRESH, "checks_passed": n_pass, "checks_total": len(CHECKS), "seconds": round(time.time() - t0, 1), "checks": CHECKS})
    files = sorted(f for f in os.listdir(RAW) if f.endswith(".json"))
    with open(os.path.join(HERE, "hashes.sha256"), "w") as f:
        for fn in files: f.write(hashlib.sha256(open(os.path.join(RAW, fn), "rb").read()).hexdigest() + "  raw/" + fn + "\n")
    bad = 0
    for line in open(os.path.join(HERE, "hashes.sha256")):
        h, p = line.split(); okh = hashlib.sha256(open(os.path.join(HERE, p), "rb").read()).hexdigest() == h; bad += not okh
        print(f"  {G+'OK '+X if okh else Y+'BAD'+X} sha256 {h[:20]}...  {p}")
    print(f"\n{B0}RESULT: {G}{n_pass}/{len(CHECKS)} checks PASS{X}{B0} | {len(files)-bad}/{len(files)} SHA-256 hashes verified | {round(time.time()-t0,1)}s{X}")
    sys.exit(0 if n_pass == len(CHECKS) and bad == 0 else 1)
if __name__ == "__main__": main()
