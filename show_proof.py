#!/usr/bin/env python3
"""Prints the raw eth_call evidence from raw/evm_tokens.json: the exact revert for a fresh wallet and the passing control."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); e = json.load(open(os.path.join(H, "raw", "evm_tokens.json")))
c = json.load(open(os.path.join(H, "raw", "checks.json")))
B, G, R, D, X = "\033[1m", "\033[32m", "\033[31m", "\033[2m", "\033[0m"
print(f"{B}eth_call transfer simulations (read-only, pinned blocks){X}  {D}fresh wallet {c['fresh_wallet']}{X}\n")
for k in ["NF01", "BUIDL-ETH", "BUIDL-AVAX", "OUSG-ETH"]:
    t = e[k]; f, ok = t["sim_holder_to_fresh"], t["sim_control_holder_to_holder"]
    print(f"{B}{k}{X} {D}{t['chain']} {t['address']} block {t['pinned_block']}{X}")
    raw = (f.get("raw_error") or {}).get("data", "")
    print(f"  holder {t['holder'][:12]}.. -> fresh wallet : {R}REVERT{X} {f.get('reason')}")
    if raw: print(f"  {D}revert data {raw[:74]}...{X}")
    print(f"  holder -> approved {t['control_receiver'][:12]}.. : {G}OK{X} returns {ok['result'][-1]} (true), gas {t['control_transfer_gas']:,}\n")
