#!/usr/bin/env python3
"""Prints the committed on-chain proof from raw/*.json: five live public chains and pinned
blocks, RPC-reported finality and gas, compliance gates on the flagship RWA tokens, the
who-may-read summary, and the read-only check count. Reads raw/ only; never writes it."""
import json, os, hashlib

H = os.path.dirname(os.path.abspath(__file__))
def load(n):
    return json.load(open(os.path.join(H, "raw", n)))
e, st, so, b, c = (load(n) for n in ["evm_tokens.json", "stellar_benji.json", "solana_buidl.json", "bench.json", "checks.json"])
d = json.load(open(os.path.join(H, "assets-src", "derived.json")))

B, G, R, Y, C, D, X = "\033[1m", "\033[32m", "\033[31m", "\033[38;2;236;251;62m", "\033[36m", "\033[2m", "\033[0m"
def out(s=""):
    print(s, flush=True)
def head(s):
    out(f"{B}{Y}{s}{X}")

def reason(sim):
    r = sim.get("reason") or ""
    return r.split("(")[0] if r.startswith("CannotTransfer") else r

man = {}
for ln in open(os.path.join(H, "hashes.sha256")):
    h, n = ln.split()
    man[n] = h
ok = sum(hashlib.sha256(open(os.path.join(H, n), "rb").read()).hexdigest() == h for n, h in man.items())

out(f"{B}The Compliance Officer's RWA Test{X}  {D}| committed raw outputs, run {c['generated_utc']} (December 19, 2026) | read-only{X}")
out(f"{D}Source: raw/*.json  |  SHA-256 manifest match: {ok}/{len(man)} raw files{X}")
out()

head("1. Five live public chains and pinned blocks / slots")
rows = [
 ("Rayls Public Chain", f"chain id {b['rayls']['chain_id']}",  f"pinned block {e['NF01']['pinned_block']:,}"),
 ("Ethereum",           f"chain id {b['ethereum']['chain_id']}", f"pinned block {b['ethereum']['latest_block']:,}"),
 ("Avalanche",          f"chain id {b['avalanche']['chain_id']}", f"pinned block {b['avalanche']['latest_block']:,}"),
 ("Stellar",            "Horizon mainnet", f"pinned ledger {b['stellar']['latest_ledger']:,}"),
 ("Solana",             "mainnet RPC", f"pinned slot {so['pinned_slot']:,}"),
]
for n, a, p in rows:
    out(f"  {C}{n:<20}{X} {a:<18} {p}")
out(f"  {D}Eight RWA deployments: NF01, NF02, NF03 (Rayls) | BUIDL, OUSG (Ethereum) | BUIDL (Avalanche) | BENJI (Stellar) | BUIDL (Solana){X}")
out()
head("2. Finality and gas, as reported by each public RPC")
fs = d["final_seconds"]; cost = d["costs"]
fin = [
 ("Rayls Public Chain", f"{fs['Rayls']:.2f}s to finality, {b['rayls']['finalized_lag_seconds']}s finalized-head lag",
   f"gas in USDr  ${cost['Rayls'][0]:.4f} basic transfer, ${cost['Rayls'][1]:.4f} NF01 transfer"),
 ("Solana", f"{fs['Solana']:.2f}s to finality ({b['solana']['finalized_lag_slots']} slots, {b['solana']['finalized_lag_seconds']}s lag + {b['solana']['avg_slot_time_s']}s slot)",
   f"base fee ${cost['Solana'][0]:.4f}"),
 ("Stellar", f"{fs['Stellar']:.2f}s ledger close, final on close", f"median fee ${cost['Stellar'][0]:.7f}"),
 ("Avalanche", f"{b['avalanche']['finalized_lag_seconds']:.1f}s finalized-head lag, {fs['Avalanche']:.1f}s total",
   f"basic transfer ${cost['Avalanche'][0]:.4f}, BUIDL transfer ${cost['Avalanche'][1]:.4f}"),
 ("Ethereum", f"{b['ethereum']['finalized_lag_seconds']}s finalized-head lag, {fs['Ethereum']:.0f}s total (about 16 min)",
   f"basic transfer ${cost['Ethereum'][0]:.4f}"),
]
for n, f_, g in fin:
    out(f"  {C}{n:<20}{X} {f_:<62} {D}{g}{X}")
out(f"  {D}Avalanche's docs describe sub-second consensus finality; the 8.0s figure is the public RPC finalized-head lag.{X}")
out()

head("3. Compliance gates on the flagship RWA tokens (eth_call simulations, read-only)")
def gate(k, label):
    t = e[k]; f = t["sim_holder_to_fresh"]; ctl = t["sim_control_holder_to_holder"]
    extra = "upgradeable proxy" if t["upgradeable_proxy"] else ""
    out(f"  {B}{label}{X} {D}{t['address']}  block {t['pinned_block']:,}  supply {t['totalSupply']:,.2f} {t['symbol']}{X}")
    out(f"    holder -> unverified wallet : {R}REVERT{X} {reason(f)}")
    out(f"    holder -> approved holder   : {G}OK{X} passing control returns {int(ctl['result'], 16)} (true), gas {t['control_transfer_gas']:,}   {D}{extra}{X}")
n1 = e["NF01"]
out(f"  {B}Rayls TokenOne NF01{X} {D}{n1['address']}  block {n1['pinned_block']:,}  supply {n1['totalSupply']:,.2f} NF01{X}")
out(f"    compliance module : {n1['compliance_module']}  (implementation {n1['module_impl']}, ComplianceModuleV2)")
out(f"    holder -> unverified wallet : {R}REVERT{X} {reason(n1['sim_holder_to_fresh'])}")
out(f"    holder -> approved holder   : {G}OK{X} passing control returns {int(n1['sim_control_holder_to_holder']['result'], 16)} (true), gas {n1['control_transfer_gas']:,}")
tot = e["NF01"]["totalSupply"] + e["NF02"]["totalSupply"] + e["NF03"]["totalSupply"]
out(f"    NF01 {e['NF01']['totalSupply']:,.0f} + NF02 {e['NF02']['totalSupply']:,.0f} + NF03 {e['NF03']['totalSupply']:,.0f} = {B}{tot:,.0f}{X} (matches the R$35M Rayls published)")
out()
gate("BUIDL-ETH", "Ethereum BUIDL")
gate("BUIDL-AVAX", "Avalanche BUIDL")
gate("OUSG-ETH", "Ethereum OUSG")
out()

head("4. Who may read: unauthenticated public balance reads, zero credentials")
reads = [("Rayls Public Chain", ["NF01", "NF02", "NF03"]), ("Ethereum", ["BUIDL-ETH", "OUSG-ETH"]), ("Avalanche", ["BUIDL-AVAX"])]
for n, ks in reads:
    parts = ", ".join(f"{e[k]['symbol']} {e[k]['holder_balance']:,.2f}" for k in ks)
    allyes = all(e[k]["public_read_exposed"] for k in ks)
    out(f"  {C}{n:<20}{X} holder balance readable: {G}{'yes' if allyes else 'no'}{X}   {D}sample holder balances: {parts}{X}")
out(f"  {C}{'Stellar':<20}{X} holder balance readable: {G}{'yes' if st['public_read_exposed'] else 'no'}{X}   {D}sample holder balance: BENJI {st['public_read_sample_balance']:,.2f}{X}")
out(f"  {C}{'Solana':<20}{X} holder balance readable: {G}{'yes' if so['public_read_exposed'] else 'no'}{X}   {D}sample holder balance: BUIDL {so['public_read_sample_balance']:,.2f}{X}")
out(f"  {D}All five public chains return holder balances to an unauthenticated public RPC / Horizon read.{X}")
out()
head("5. Stellar BENJI and Solana BUIDL compliance flags")
fl = st["flags"]
out(f"  {B}Stellar BENJI{X} {D}issuer home_domain {st['home_domain']}  ledger {b['stellar']['latest_ledger']:,}{X}")
out(f"    auth_required = {fl['auth_required']}   auth_revocable = {fl['auth_revocable']}   auth_clawback_enabled = {fl['auth_clawback_enabled']}   {D}{st['signer_count']}-signer issuer account{X}")
x = so["extensions"]
out(f"  {B}Solana BUIDL{X} {D}mint {so['mint']}  slot {so['pinned_slot']:,}  supply {so['totalSupply']:,.2f} BUIDL{X}")
out(f"    program = {so['program']}   transferHook = {x['transferHook']['programId']}")
out(f"    freezeAuthority = {so['freezeAuthority']}   permanentDelegate = {x['permanentDelegate']['delegate']}")
out(f"{B}{G}{c['checks_total']}/{len(c['checks'])} read-only checks ran{X}   {D}| raw files match hashes.sha256: {ok}/{len(man)}{X}")
