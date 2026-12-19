#!/usr/bin/env python3
"""Prints the raw on-chain evidence: EVM eth_call reverts + passing controls, Solana Token-2022 extensions, and 5-chain public balance visibility."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
e = json.load(open(os.path.join(H, "raw", "evm_tokens.json")))
st = json.load(open(os.path.join(H, "raw", "stellar_benji.json")))
so = json.load(open(os.path.join(H, "raw", "solana_buidl.json")))
c = json.load(open(os.path.join(H, "raw", "checks.json")))
B, G, R, Y, D, X = "\033[1m", "\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[0m"
print(f"{B}1. EVM eth_call transfer simulations (read-only, pinned blocks){X}  {D}fresh wallet {c['fresh_wallet']}{X}\n")
for k in ["NF01", "BUIDL-ETH", "BUIDL-AVAX", "OUSG-ETH"]:
    t = e[k]; f, ok = t["sim_holder_to_fresh"], t["sim_control_holder_to_holder"]
    print(f"{B}{k}{X} {D}{t['chain']} {t['address']} block {t['pinned_block']}{X}")
    raw = (f.get("raw_error") or {}).get("data", "")
    print(f"  holder {t['holder'][:12]}.. -> fresh wallet : {R}REVERT{X} {f.get('reason')}")
    if raw: print(f"  {D}revert data {raw[:74]}...{X}")
    print(f"  holder -> approved {t['control_receiver'][:12]}.. : {G}OK{X} returns {ok['result'][-1]} (true), gas {t['control_transfer_gas']:,}\n")

print(f"{B}2. Solana Token-2022 compliance extensions (BUIDL-SOL){X}  {D}slot {so['pinned_slot']}{X}")
print(f"  mint {so['mint']} ({so['program']}, supply {so['totalSupply']:,.2f} BUIDL)")
print(f"  transferHook     : {G}{so['extensions']['transferHook']['programId']}{X}")
print(f"  permanentDelegate: {G}{so['extensions']['permanentDelegate']['delegate']}{X}")
print(f"  freezeAuthority  : {G}{so['freezeAuthority']}{X} (owner prog {so['authority_account']['owner_program'][:12]}..)\n")

print(f"{B}3. Who-may-read test (unauthenticated public balance reads across all 5 chains){X}")
for k in ["NF01", "BUIDL-ETH", "BUIDL-AVAX", "OUSG-ETH"]:
    t = e[k]
    print(f"  {Y}EXPOSED{X}  {k:<11} ({t['chain']:<9})  {t['holder'][:12]}.. -> {t['holder_balance']:>16,.2f} {t['symbol']}")
print(f"  {Y}EXPOSED{X}  {'BENJI':<11} ({'stellar':<9})  {st['public_read_sample_holder'][:12]}.. -> {st['public_read_sample_balance']:>16,.2f} BENJI")
print(f"  {Y}EXPOSED{X}  {'BUIDL-SOL':<11} ({'solana':<9})  {so['public_read_sample_owner'][:12]}.. -> {so['public_read_sample_balance']:>16,.2f} BUIDL\n")
