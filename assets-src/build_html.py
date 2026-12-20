import markdown, re, html
W='/workspace/rayls-w7-rwa-2026'
CSS="""@font-face{font-family:'Rethink Sans';src:url('assets/RethinkSans.ttf');font-weight:400 800}
body{margin:0;background:#111113;color:#e9e9ee;font-family:'Rethink Sans',system-ui,sans-serif;line-height:1.65;font-size:18px}
main{max-width:860px;margin:0 auto;padding:28px 18px 80px}
h1{font-size:2.1em;line-height:1.12;color:#fff;letter-spacing:-.02em;margin:.4em 0 .5em}
h2{font-size:1.4em;color:#fff;margin:2.2em 0 .5em;line-height:1.25;border-left:4px solid #ecfb3e;padding-left:12px}
a{color:#b49aff} strong{color:#fff} code{background:#1d1d22;border:1px solid #2b2b33;border-radius:5px;padding:1px 5px;font-size:.88em;color:#ecfb3e}
pre{background:#0b0b0d;border:1px solid #2b2b33;border-radius:12px;padding:14px;overflow-x:auto} pre code{background:none;border:0;color:#d6ffd9;padding:0}
img{width:100%;border-radius:14px;border:1px solid #26262d;margin:14px 0}
.tw{overflow-x:auto;margin:14px 0} table{border-collapse:collapse;width:100%;font-size:.8em;min-width:640px}
th{background:#1d1d22;color:#ecfb3e;text-align:left} th,td{border:1px solid #2b2b33;padding:8px;vertical-align:top}
tr:nth-child(even) td{background:#16161a}
.bar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px;font-size:.8em;color:#a9a9b4}
.pill{color:#ecfb3e;border:1.5px solid #ecfb3e;border-radius:99px;padding:3px 12px;font-weight:700;letter-spacing:.08em}
video{width:100%;border-radius:14px;border:1px solid #26262d;margin:10px 0}
.slot{display:inline-block;background:#ecfb3e;color:#111113;font-weight:800;font-size:.75em;border-radius:6px;padding:2px 8px;margin-top:18px}
.note{background:#1a1a1f;border:1px dashed #b49aff;border-radius:12px;padding:12px 14px;font-size:.85em;color:#d6d6dd}"""
def page(title, body, extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="The Compliance Officer's RWA Test: 68 of 68 checks ran across BUIDL, OUSG, BENJI and TokenOne's debentures on Ethereum, Avalanche, Stellar, Solana and Rayls.">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:image" content="https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/cover-medium.png"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style></head><body><main>{extra}{body}</main></body></html>"""
md=open(W+'/article-medium.md').read()
b=markdown.markdown(md, extensions=['tables','fenced_code'])
# Medium drops HTML tables on import, so index.html shows the PNG renders of the 4 tables instead.
TB='https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/table-%d.png?v=e76f089'
tcaps=re.findall(r'<p><strong>(Table (\d)\.[^<]*)</strong></p>', b)
assert len(tcaps)==4, len(tcaps)
tblocks=re.findall(r'<table>.*?</table>', b, flags=re.S)
assert len(tblocks)==4, len(tblocks)
for (cap,n),blk in zip(tcaps,tblocks):
    b=b.replace(blk, f'<p><img alt="{cap}" src="{TB % int(n)}" /></p>', 1)
assert '<table' not in b
vid='<video controls playsinline preload="metadata" poster="assets/terminal-pass.png" src="assets/walkthrough.mp4"></video>'
vl='<p>Narrated walkthrough on YouTube: <a href="https://youtu.be/vKROCpZUgUQ">watch the live run</a></p>\n<p><a href="https://youtu.be/vKROCpZUgUQ">https://youtu.be/vKROCpZUgUQ</a></p>'
assert b.count(vl)==1, 'video line'
b=b.replace(vl, vl+vid)
bar=''
open(W+'/index.html','w').write(page("What is the best blockchain for RWA tokenization in 2026?", b, bar))
bs=open(W+'/binance-square.md').read()
names={"Cover":"IMAGE 1 · cover-binance-square.png (1200×628)","Scorecard":"IMAGE 2 · scorecard.png","Real terminal run":"IMAGE 3 · terminal-pass.png (real screenshot)","Fee and finality":"IMAGE 4 · chart-fee-finality.png","Deal flow":"IMAGE 5 · deal-flow.png"}
bb=markdown.markdown(bs, extensions=['tables'])
for k,v in names.items(): bb=bb.replace(f'<p><img alt="{k}"', f'<span class="slot">{v}</span><p><img alt="{k}"')
note='<div class="note">Binance Square preview. Upload each yellow-labelled image where it appears. Links stay at the bottom. The links at the bottom point to the article page and the hosted walkthrough video; swap in the Medium and YouTube links once published if you want.</div>'
open(W+'/binance-square.html','w').write(page("Binance Square preview: What is the best blockchain for RWA tokenization in 2026?", bb, bar.replace('Binance Square preview','Full article').replace('binance-square.html','index.html')+note))
print("ok", len(b), len(bb))
