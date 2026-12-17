import json, math, os, sys
from playwright.sync_api import sync_playwright
W='/workspace/rayls-w7-rwa-2026'; A=W+'/assets'; S=W+'/assets-src/html'; os.makedirs(S,exist_ok=True)
b=json.load(open(W+'/raw/bench.json')); e=json.load(open(W+'/raw/evm_tokens.json')); c=json.load(open(W+'/raw/checks.json')); st=json.load(open(W+'/raw/stellar_benji.json'))
LOGO=open(W+'/assets-src/logo.svg').read()
def logo(w): return LOGO.replace('width="140" height="41.5"', f'width="{w}" height="{w*32/108:.1f}"')
FONT="file:///workspace/rayls/week5-q6/assets/fonts/RethinkSans.ttf"
def base(w,h,extra=""):
    return f"""<html><meta charset="utf-8"><style>@font-face{{font-family:'Rethink Sans';src:url('{FONT}');font-weight:400 800}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{overflow:hidden}}
body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#111113;color:#fff;font-family:'Rethink Sans',sans-serif;-webkit-font-smoothing:antialiased}}
em{{font-style:normal;color:#ecfb3e}}
.pill{{display:inline-block;font-size:17px;letter-spacing:.14em;color:#ecfb3e;border:2px solid #ecfb3e;padding:8px 16px;border-radius:99px;font-weight:700}}
.card{{background:linear-gradient(180deg,#1b1b1f,#161619);border:1px solid rgba(255,255,255,.10);border-radius:24px}}
{extra}</style><body>"""
def deco(w,h):
    return f"""<svg style="position:absolute;inset:0" width="{w}" height="{h}"><defs><radialGradient id="gl" cx="1" cy="0" r="1"><stop offset="0" stop-color="#b49aff" stop-opacity=".30"/><stop offset=".55" stop-color="#b49aff" stop-opacity="0"/></radialGradient><radialGradient id="gy" cx="0" cy="1" r="1"><stop offset="0" stop-color="#ecfb3e" stop-opacity=".11"/><stop offset=".5" stop-color="#ecfb3e" stop-opacity="0"/></radialGradient></defs>
<rect width="{w}" height="{h}" fill="url(#gl)"/><rect width="{w}" height="{h}" fill="url(#gy)"/>
<g fill="none" stroke-width="1.5"><circle cx="{w-40}" cy="40" r="180" stroke="#b49aff" stroke-opacity=".22"/><circle cx="{w-40}" cy="40" r="250" stroke="#b49aff" stroke-opacity=".14" stroke-dasharray="4 8"/><circle cx="{w-40}" cy="40" r="330" stroke="#ecfb3e" stroke-opacity=".10"/>
<path d="M-40 {h-140} A 300 300 0 0 1 260 {h+160}" stroke="#ecfb3e" stroke-opacity=".22"/></g></svg>"""
CHECK='<svg width="26" height="26" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#ecfb3e"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#111113" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOCK='<svg width="26" height="26" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#b49aff"/><rect x="7.5" y="11" width="9" height="7" rx="1.5" fill="#111113"/><path d="M9.5 11V9a2.5 2.5 0 015 0v2" stroke="#111113" stroke-width="2" fill="none"/></svg>'
DOT='<svg width="26" height="26" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="#8a8a96" stroke-width="2" stroke-dasharray="3 3"/></svg>'
date="December 17, 2026"; npass=f"{c['checks_passed']}/{c['checks_total']}"
def tok_cost(k):
    t=e[k]; bb=b[t['chain']]; return t['control_transfer_gas']*bb['gas_price_wei']/1e18*bb['native_to_usd_rate_used']
costs={"Ethereum":(b['ethereum']['basic_transfer_fee_usd'], tok_cost('BUIDL-ETH'), 'BUIDL'),
       "Avalanche":(b['avalanche']['basic_transfer_fee_usd'], tok_cost('BUIDL-AVAX'), 'BUIDL'),
       "Rayls":(b['rayls']['basic_transfer_fee_usd'], tok_cost('NF01'), 'NF01'),
       "Stellar":(b['stellar']['basic_transfer_fee_usd'], None, 'BENJI')}
final={"Ethereum":b['ethereum']['avg_block_time_s_last100']+b['ethereum']['finalized_lag_seconds'],
       "Avalanche":b['avalanche']['avg_block_time_s_last100']+b['avalanche']['finalized_lag_seconds'],
       "Rayls":b['rayls']['avg_block_time_s_last100']+b['rayls']['finalized_lag_seconds'],
       "Stellar":b['stellar']['avg_block_time_s_last100']}
json.dump({"costs":costs,"final_seconds":final,"ousg_cost":tok_cost('OUSG-ETH')}, open(W+'/assets-src/derived.json','w'), indent=1)
D="\x24"
pages={}
def cover(w,h,big,top):
    s=w/1600
    chips="".join(f'<div class="chip">{CHECK}<span>{n}</span></div>' for n in ["Ethereum","Avalanche","Stellar","Rayls"])
    return base(w,h,f""".top{{position:absolute;left:{64*s}px;right:{64*s}px;top:{46*s}px;display:flex;justify-content:space-between;align-items:center}}
.pill{{font-size:{17*s}px;padding:{8*s}px {16*s}px}}
h1{{position:absolute;left:{64*s}px;top:{top*s}px;width:{1060*s}px;font-size:{big*s}px;line-height:1.02;letter-spacing:-.035em;font-weight:800}}
.sub{{position:absolute;left:{66*s}px;top:{(top+big*2.45)*s}px;font-size:{30*s}px;color:#d6d6dd;width:{1000*s}px;line-height:1.3}}
.chips{{position:absolute;left:{64*s}px;bottom:{64*s}px;display:flex;gap:{16*s}px}}
.chip{{display:flex;align-items:center;gap:{10*s}px;padding:{12*s}px {20*s}px;border-radius:99px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);font-size:{24*s}px;font-weight:600}}
.chip svg{{width:{26*s}px;height:{26*s}px}}
.score{{position:absolute;right:{70*s}px;top:{240*s}px;width:{360*s}px;height:{360*s}px;padding:{30*s}px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.score .n{{font-size:{110*s}px;font-weight:800;letter-spacing:-.04em;color:#ecfb3e;line-height:1}}
.score .l{{margin-top:{12*s}px;font-size:{24*s}px;color:#e6e6ec;line-height:1.3}}
.score .d{{margin-top:{14*s}px;font-size:{18*s}px;color:#a9a9b4}}""")+deco(w,h)+f"""<div class="top">{logo(150*s)}<span class="pill">RAYLS RAIL · DEEP ANSWER</span></div>
<h1>What is the best blockchain for <em>RWA tokenization</em> in 2026?</h1>
<div class="sub">The Compliance Officer's RWA Test: the same live checks on BUIDL, OUSG, BENJI and TokenOne's debentures.</div>
<div class="card score"><div class="n">{npass}</div><div class="l">live checks pass<br>6 tokens · 4 chains</div><div class="d">{date}</div></div>
<div class="chips">{chips}</div></body></html>"""
pages['cover-medium']=(1600,900,cover(1600,900,76,165))
pages['cover-binance-square']=(1200,628,cover(1200,628,66,150))
rows=[
 ("NF01","TokenOne · Rayls",[(LOCK,"Blocked","CannotTransfer"),(CHECK,"Per wallet","setFrozenTokens"),(CHECK,"Yes","forcedTransfer"),(CHECK,"Yes","pause()"),(CHECK,"Fixed code","no proxy"),(DOT,"Issuer key","one EOA, 4 roles")]),
 ("NF02 · NF03","TokenOne · Rayls",[(DOT,"Not attached","issuer can add module"),(CHECK,"Per wallet","setFrozenTokens"),(CHECK,"Yes","forcedTransfer"),(CHECK,"Yes","pause()"),(CHECK,"Fixed code","no proxy"),(DOT,"Issuer key","one EOA, 4 roles")]),
 ("BUIDL","BlackRock · Ethereum",[(LOCK,"Blocked","not in registry"),(CHECK,"Investor lock","lock manager"),(CHECK,"Yes","seize()"),(CHECK,"Yes","pause()"),(DOT,"Upgradeable","DS proxy"),(DOT,"Owner key","EOA")]),
 ("BUIDL","BlackRock · Avalanche",[(LOCK,"Blocked","not in registry"),(CHECK,"Investor lock","lock manager"),(CHECK,"Yes","seize()"),(CHECK,"Yes","pause()"),(DOT,"Upgradeable","ERC-1967"),(DOT,"Owner key","EOA")]),
 ("OUSG","Ondo · Ethereum",[(LOCK,"Blocked","must be KYC'd"),(DOT,"Via KYC list","no token freeze"),(DOT,"Burn only","burn(address,uint)"),(CHECK,"Yes","pause()"),(DOT,"Upgradeable","EIP-1967"),(CHECK,"Contract admin","proxy admin")]),
 ("BENJI","Franklin · Stellar",[(LOCK,"Blocked","auth_required"),(CHECK,"Revocable","auth_revocable"),(CHECK,"Clawback","auth_clawback"),(DOT,"n/a","account level"),(DOT,"n/a","issuer account"),(CHECK,f"{st['signer_count']} signers","high threshold {}".format(st['thresholds']['high_threshold']))]),
]
cols=["Fresh wallet<br>receives?","Freeze","Forced move","Pause","Token logic","Admin key"]
th="".join(f"<div class='th'>{x}</div>" for x in cols)
tr="".join("<div class='tk'><b>%s</b><span>%s</span></div>"%(a,b0)+"".join(f"<div class='cell'>{ic}<div><b>{t}</b><span>{s2}</span></div></div>" for ic,t,s2 in cs) for a,b0,cs in rows)
pages['scorecard']=(1600,1000,base(1600,1000,""".top{position:absolute;left:60px;right:60px;top:40px;display:flex;justify-content:space-between;align-items:center}
h1{position:absolute;left:60px;top:112px;font-size:52px;font-weight:800;letter-spacing:-.03em}
.sub{position:absolute;left:62px;top:180px;font-size:22px;color:#c9c9d1}
.grid{position:absolute;left:60px;right:60px;top:232px;display:grid;grid-template-columns:230px repeat(6,1fr);gap:8px}
.th{font-size:17px;color:#ecfb3e;font-weight:700;letter-spacing:.04em;padding:6px 10px;line-height:1.15;display:flex;align-items:flex-end;height:52px}
.tk{background:rgba(180,154,255,.10);border:1px solid rgba(180,154,255,.30);border-radius:14px;padding:14px 16px;height:98px;display:flex;flex-direction:column;justify-content:center}
.tk b{font-size:24px}.tk span{font-size:16px;color:#c9c9d1;margin-top:4px}
.cell{background:#1a1a1e;border:1px solid rgba(255,255,255,.08);border-radius:14px;padding:12px;height:98px;display:flex;gap:10px;align-items:center}
.cell svg{flex:0 0 26px}.cell b{display:block;font-size:19px;line-height:1.15}.cell span{display:block;font-size:14px;color:#a9a9b4;margin-top:4px;line-height:1.2}
.foot{position:absolute;left:60px;right:60px;bottom:26px;display:flex;justify-content:space-between;font-size:17px;color:#a9a9b4}
.leg{display:flex;gap:22px;align-items:center}.leg i{display:inline-flex;gap:8px;align-items:center;font-style:normal}.leg svg{width:20px;height:20px}""")+deco(1600,1000)+f"""<div class="top">{logo(140)}<span class="pill">{npass} LIVE CHECKS PASS</span></div>
<h1>The Compliance Officer's <em>RWA Test</em></h1><div class="sub">Same read-only checks on live mainnets · eth_call transfer simulations + Stellar Horizon · {date}</div>
<div class="grid"><div class='th'>Token</div>{th}{tr}</div>
<div class="foot"><div class="leg"><i>{LOCK} gate enforced</i><i>{CHECK} control present</i><i>{DOT} design choice / n/a</i></div><div>python3 verify.py · SHA-256 manifest</div></div></body></html>""")
steps=[("1","Business asks for an advance","request sent over WhatsApp"),("2","Invoice verified","with Brazil's licensed registrars"),("3","Tokenised on Rayls","each step recorded onchain"),("4","Funded","from a tokenised fund")]
sh="".join(f"<div class='st card'><div class='nb'>{a}</div><b>{t}</b><span>{d}</span></div>"+("<div class='ar'>→</div>" if a!="4" else "") for a,t,d in steps)
vis=[("Public","Rayls Public Chain tokens: supply and every transfer. TokenOne's NF01 to NF03 are readable by anyone","#ecfb3e"),
     ("Each institution","Its own Rayls Sovereign chain: tokens, client balances and contracts. Activity stays there","#ffffff"),
     ("Network operator","Private Network Hub: registries, encrypted message batches, Enygma commitments that hide amounts","#b49aff"),
     ("Auditor","Auditor Explorer: searches decrypted cross-chain transactions","#b49aff")]
vh="".join(f"<div class='vc'><div class='vt' style='color:{col}'>{t}</div><div class='vd'>{d}</div></div>" for t,d,col in vis)
pages['deal-flow']=(1600,900,base(1600,900,""".top{position:absolute;left:60px;right:60px;top:40px;display:flex;justify-content:space-between;align-items:center}
h1{position:absolute;left:60px;top:110px;font-size:48px;font-weight:800;letter-spacing:-.03em}
.sub{position:absolute;left:62px;top:172px;font-size:21px;color:#c9c9d1}
.flow{position:absolute;left:60px;right:60px;top:232px;display:flex;align-items:center;gap:14px}
.st{flex:1;height:200px;padding:26px 24px;display:flex;flex-direction:column}
.nb{width:44px;height:44px;border-radius:50%;background:#ecfb3e;color:#111113;font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center;margin-bottom:18px}
.st b{font-size:25px;line-height:1.15}.st span{font-size:18px;color:#c9c9d1;margin-top:8px;line-height:1.3}
.ar{font-size:40px;color:#b49aff}
.vt0{position:absolute;left:60px;top:470px;font-size:20px;letter-spacing:.12em;color:#ecfb3e;font-weight:700}
.vis{position:absolute;left:60px;right:60px;top:508px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.vc{background:#1a1a1e;border:1px solid rgba(255,255,255,.09);border-radius:18px;padding:22px;height:220px}
.vt{font-size:24px;font-weight:700}.vd{font-size:18px;color:#d6d6dd;margin-top:10px;line-height:1.35}
.foot{position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-size:19px;color:#c9c9d1}
.foot b{color:#ecfb3e}""")+deco(1600,900)+f"""<div class="top">{logo(140)}<span class="pill">REGULATED RWA DEAL FLOW</span></div>
<h1>Capitare receivables on <em>Rayls</em></h1><div class="sub">Announced Dec 15, 2026 by Rayls · Núclea has tokenised receivables on a Rayls Private Network since June 2024</div>
<div class="flow">{sh}</div>
<div class="vt0">WHO SEES WHAT ON RAYLS</div><div class="vis">{vh}</div>
<div class="foot"><span><b>Shielded from the public, not from the auditor.</b> Enygma Public is a testnet pilot.</span><span>docs.rayls.com · Private Networks</span></div></body></html>""")
order=["Rayls","Avalanche","Stellar","Ethereum"]
def lw(v,lo,hi): return 40+(math.log10(v)-math.log10(lo))/(math.log10(hi)-math.log10(lo))*400
fr="".join(f"<div class='r'><div class='n'>{k}</div><div class='bar' style='width:{lw(final[k],1,1000):.0f}px;background:{'#ecfb3e' if k=='Rayls' else '#b49aff'}'></div><div class='v'>{final[k]:.1f}s</div></div>" for k in order)
notes="".join(f"<div class='nt'><b>{k}</b> {t}</div>" for k,t in [("Rayls","finalized block = latest block"),("Stellar","a closed ledger is final"),("Avalanche",f"finalized head {b['avalanche']['finalized_lag_blocks']} blocks behind latest"),("Ethereum",f"finalized head {b['ethereum']['finalized_lag_blocks']} blocks ({b['ethereum']['finalized_lag_seconds']}s) behind latest")])
def fmt(v): return D+(f"{v:.4f}" if v>=0.0001 else f"{v:.7f}")
cr=""
for k in order:
    bsc,tc,tn=costs[k]
    cr+=f"<div class='r'><div class='n'>{k}</div><div class='bar' style='width:{lw(bsc,1e-6,1):.0f}px;background:{'#ecfb3e' if k=='Rayls' else '#b49aff'}'></div><div class='v'>{fmt(bsc)}</div></div>"
    if tc: cr+=f"<div class='r s'><div class='n'>{tn} transfer</div><div class='bar' style='width:{lw(tc,1e-6,1):.0f}px;background:{'rgba(236,251,62,.45)' if k=='Rayls' else 'rgba(180,154,255,.45)'}'></div><div class='v'>{fmt(tc)}</div></div>"
pages['chart-fee-finality']=(1600,900,base(1600,900,""".top{position:absolute;left:60px;right:60px;top:40px;display:flex;justify-content:space-between;align-items:center}
h1{position:absolute;left:60px;top:110px;font-size:46px;font-weight:800;letter-spacing:-.03em}
.sub{position:absolute;left:62px;top:170px;font-size:21px;color:#c9c9d1}
.p{position:absolute;top:226px;width:720px;height:580px;padding:28px 30px}
.p h2{font-size:26px;margin-bottom:6px}.p .h{font-size:16px;color:#a9a9b4;margin-bottom:22px;line-height:1.35}
.r{display:flex;align-items:center;gap:14px;height:56px}.r.s{height:40px;margin-top:-8px}
.r .n{flex:0 0 150px;font-size:21px;font-weight:600}.r.s .n{font-size:15px;color:#c9c9d1;font-weight:500}
.bar{flex:0 0 auto;height:26px;border-radius:8px}.r.s .bar{height:16px}
.v{font-size:21px;font-weight:700}.r.s .v{font-size:16px;color:#d6d6dd;font-weight:600}
.foot{position:absolute;left:60px;right:60px;bottom:24px;font-size:16px;color:#a9a9b4;line-height:1.4}.nts{margin-top:30px;border-top:1px solid rgba(255,255,255,.1);padding-top:20px}.nt{font-size:18px;color:#c9c9d1;margin:8px 0}.nt b{color:#fff;margin-right:6px}""")+deco(1600,900)+f"""<div class="top">{logo(140)}<span class="pill">LIVE BENCHMARK · {date.upper()}</span></div>
<h1>Time to finality and the cost of a <em>transfer</em></h1><div class="sub">Measured by verify.py from live RPC and Horizon data at pinned blocks (log scale)</div>
<div class="card p" style="left:60px"><h2>Seconds until a transfer is final</h2><div class="h">average block time + measured gap to the finalized block</div>{fr}<div class='nts'>{notes}</div></div>
<div class="card p" style="left:820px"><h2>USD cost per transfer</h2><div class="h">basic 21,000-gas transfer (Stellar: one payment)<br>lighter bar = the RWA token's own transfer</div>{cr}</div>
<div class="foot">USD via Chainlink ETH/USD and AVAX/USD on-chain feeds, USDr gas on Rayls, Stellar DEX XLM/USDC. Token transfer = eth_estimateGas of the passing control × live gas price. Fees move block to block.</div></body></html>""")
mk=[("Ethereum",10.90e9),("Stellar",4.21e9),("BNB Chain",3.41e9),("Solana",1.80e9),("Arbitrum",877.8e6),("Avalanche",588.4e6),("XRP Ledger",169.5e6),("Base",164.4e6)]
def hv(v): return D+(f"{v/1e9:.2f}B" if v>=1e9 else f"{v/1e6:.1f}M")
mr="".join(f"<div class='r'><div class='n' style='flex:0 0 150px'>{n}</div><div class='bar' style='flex:0 0 auto;width:{lw(v,1e6,1.2e10)+60:.0f}px'></div><div class='v'>{hv(v)}</div></div>" for n,v in mk)
pages['chart-rwa-market']=(1600,900,base(1600,900,""".top{position:absolute;left:60px;right:60px;top:40px;display:flex;justify-content:space-between;align-items:center}
h1{position:absolute;left:60px;top:110px;font-size:46px;font-weight:800;letter-spacing:-.03em}
.sub{position:absolute;left:62px;top:170px;font-size:21px;color:#c9c9d1}
.p{position:absolute;top:226px;left:60px;width:960px;height:590px;padding:26px 30px}
.r{display:flex;align-items:center;gap:14px;height:66px}.n{width:150px;font-size:21px;font-weight:600}
.bar{height:26px;border-radius:8px;background:#b49aff}.v{font-size:21px;font-weight:700}
.q{position:absolute;top:226px;left:1044px;width:496px;height:590px;padding:30px}
.q .k{font-size:18px;letter-spacing:.1em;color:#ecfb3e;font-weight:700}.q .big{font-size:84px;font-weight:800;letter-spacing:-.04em;margin-top:10px}
.q .t{font-size:20px;color:#d6d6dd;line-height:1.4;margin-top:10px}.q .sm{font-size:16px;color:#a9a9b4;margin-top:22px;line-height:1.4}
.foot{position:absolute;left:60px;right:60px;bottom:26px;font-size:16px;color:#a9a9b4}""")+deco(1600,900)+f"""<div class="top">{logo(140)}<span class="pill">RWA MARKET · {date.upper()}</span></div>
<h1>Where tokenised <em>RWAs</em> live today</h1><div class="sub">Distributed value by chain, top 8 of 17 chains on the RWAWeekly board (log scale)</div>
<div class="card p">{mr}</div>
<div class="card q"><div class="k">RAYLS PUBLIC CHAIN</div><div class="big">{D}6.1M</div><div class="t">tokenised RWAs on the Rayls Transparency Portal. TokenOne's NF01 to NF03 debentures (R{D}35M at issue) live on the same chain</div>
<div class="sm">Separate source, not on the RWAWeekly board yet. Check it yourself: dapp.rayls.com/transparency, explorer.rayls.com, or python3 verify.py</div></div>
<div class="foot">Sources: rwaweekly.io/chains (data as of Dec 17, 2026, on-chain supply via public RPC) · dapp.rayls.com/transparency (read Dec 17, 2026)</div></body></html>""")
only=sys.argv[1:] or list(pages)
CHK = """(d) => { const W=d[0],H=d[1]; const r=[]; for (const e of document.querySelectorAll('body *')) { if (e.closest('svg')) continue; const b=e.getBoundingClientRect(); if (!b.width) continue; if (b.right>W+0.5||b.bottom>H+0.5||b.left<-0.5) r.push('OUT '+e.tagName+'.'+e.className+' '+Math.round(b.right)+'x'+Math.round(b.bottom)); if (e.scrollHeight>e.clientHeight+2 && e.tagName==='DIV') r.push('OVF '+e.className+' '+e.scrollHeight+'>'+e.clientHeight);} return r.slice(0,8); }"""
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--allow-file-access-from-files"])
    for k in only:
        w,hh,html=pages[k]; open(f"{S}/{k}.html","w").write(html)
        pg=br.new_page(viewport={"width":w,"height":hh}); pg.goto(f"file://{S}/{k}.html"); pg.wait_for_timeout(600)
        print(k, pg.evaluate(CHK,[w,hh])); pg.screenshot(path=f"{A}/{k}.png"); pg.close()
    br.close()
print(json.dumps({k:[round(x,6) if x else x for x in v[:2]] for k,v in costs.items()}), final)
