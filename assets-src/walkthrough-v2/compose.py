import re
import cv2, numpy as np, json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
V='/workspace/w7-video2'
caps=json.load(open(V+'/caps.json')); t0=caps['t0']
CT=[t-t0 for t,_ in caps['caps']]; CS=[s for _,s in caps['caps']]
def pane(tt):
    idx=np.searchsorted(CT, tt, side='right')-1
    idx=max(0,idx)
    return CS[idx].split('\n')[:20]
OX,CW,OY,CH=4,24,2,53
LIME=(236,251,62); PURPLE=(180,154,255); BG=(17,17,19)
FONT='/workspace/rayls-w7-rwa-2026/assets/RethinkSans.ttf'
badge_font=ImageFont.truetype(FONT, 32)
try: badge_font.set_variation_by_axes([700])
except Exception: pass

# highlight segments: (start, end, [ (needle, label or None, colour) ... ])
SEGS=[
 (0.3, 4.5, [('59      r = rpc', 'read-only eth_call, no private keys', LIME), ('No keys, no transactions', None, PURPLE)]),
 (4.6, 7.3, [('$ python3 verify.py', 'one command, live', LIME)]),
 (10.6, 14.2, [('[1/4] Live chains', 'four live chains', PURPLE), ('rayls.deterministic', 'Rayls finalized = latest', LIME)]),
 (14.25, 18.4, [('NF01.2.gate_fresh', 'fresh wallet: CannotTransfer', LIME), ('NF01.2.control', 'approved transfer passes', PURPLE)]),
 (18.5, 21.65, [('NF02.2.gate ', 'NF02: no module attached', LIME)]),
 (21.75, 27.0, [('NF03.2.gate ', 'NF03: no module attached', LIME)]),
 (27.1, 30.5, [('BUIDL-ETH.2.gate_fresh', 'Ethereum: not in registry', LIME), ('BUIDL-ETH.2.control', 'registered holder passes', PURPLE)]),
 (30.6, 35.25, [('BUIDL-AVAX.2.gate_fresh', 'Avalanche: not in registry', LIME), ('BUIDL-AVAX.2.control', 'registered holder passes', PURPLE)]),
 (35.35, 40.2, [('OUSG-ETH.2.gate_fresh', "receiver must be KYC'd", LIME), ('OUSG-ETH.2.control', 'approved transfer passes', PURPLE)]),
 (40.3, 43.5, [('TokenOne.reconcile', 'R$35M reconciled', LIME)]),
 (43.6, 48.3, [('BENJI.auth_required', 'auth required, revocable, clawback', LIME), ('BENJI.auth_revocable', None, LIME), ('BENJI.clawback', None, LIME), ('BENJI.multisig', '15-signer multisig', PURPLE)]),
 (48.4, 56.0, [('RESULT: 54/54', '54/54 PASS', LIME), ('$ sha256sum -c', None, PURPLE), ('raw/bench.json: OK', '4/4 SHA-256 OK', PURPLE), ('raw/stellar_benji.json: OK', None, PURPLE)]),
]
def span(lines, i):
    # include wrapped continuation rows (indented by 4 spaces)
    j=i
    while j+1 < len(lines) and lines[j+1].startswith('    ') and lines[j+1].strip() and not re.match(r'^\s+\d+\s\s', lines[j+1]): j+=1
    return i, j
def locate(lines, needle):
    for i,l in enumerate(lines):
        if needle in l: return span(lines, i)
    return None
def boxes_at(tt):
    out=[]
    lines=pane(tt)
    for (a,b,items) in SEGS:
        if a <= tt < b:
            for needle,label,col in items:
                sp=locate(lines, needle)
                if sp is None: continue
                r0,r1=sp
                seg=[lines[r] for r in range(r0,r1+1)]
                c0=min(len(s)-len(s.lstrip()) for s in seg)
                c1=max(len(s.rstrip()) for s in seg)
                x0=OX+c0*CW-10; x1=OX+c1*CW+10
                y0=OY+r0*CH-2; y1=OY+(r1+1)*CH+2
                out.append(dict(box=(x0,y0,x1,y1), label=label, col=col, a=a, b=b))
    # merge consecutive same-colour boxes that share a label group (BENJI flags)
    merged=[]
    for bx in out:
        if merged and bx['label'] is None and merged[-1]['col']==bx['col'] and abs(bx['box'][1]-merged[-1]['box'][3])<12:
            m=merged[-1]; m['box']=(min(m['box'][0],bx['box'][0]),m['box'][1],max(m['box'][2],bx['box'][2]),bx['box'][3]); continue
        merged.append(dict(bx))
    return merged

FPS=30
END=55.3
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
# camera target per frame from highlights
N=int(END*FPS)
targets=[]
for k in range(N):
    tt=k/FPS
    bx=boxes_at(tt+0.0)
    if not bx:
        targets.append((960.0,540.0,1.0)); continue
    x0=min(b['box'][0] for b in bx); y0=min(b['box'][1] for b in bx)
    x1=max(b['box'][2] for b in bx); y1=max(b['box'][3] for b in bx)
    # leave room for badges
    if any(b['label'] for b in bx): y0-=58; y1+=58
    pad=70
    w=x1-x0+2*pad; h=y1-y0+2*pad
    z=min(1920/w, 1080/h, 1.32); z=max(z,1.0)
    targets.append(((x0+x1)/2,(y0+y1)/2,z))
# smooth camera: gaussian over time
T=np.array(targets)
sig=int(0.45*FPS)
ker=np.exp(-0.5*(np.arange(-3*sig,3*sig+1)/sig)**2); ker/=ker.sum()
S=np.stack([np.convolve(np.pad(T[:,i],(3*sig,3*sig),mode='edge'),ker,mode='valid') for i in range(3)],axis=1)

def crop_for(cx,cy,z):
    w=1920/z; h=1080/z
    x=min(max(cx-w/2,0),1920-w); y=min(max(cy-h/2,0),1080-h)
    return x,y,w,h

cap=cv2.VideoCapture(V+'/raw2.mp4')
vw=cv2.VideoWriter(V+'/video_only.mp4', cv2.VideoWriter_fourcc(*'mp4v'), FPS, (1920,1080))
k=0; last=None
while k<N:
    ok,fr=cap.read()
    if not ok:
        if last is None: break
        fr=last.copy()
    last=fr
    tt=k/FPS
    bxs=boxes_at(tt)
    if bxs:
        img=Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert('RGBA')
        ov=Image.new('RGBA', img.size, (0,0,0,0)); d=ImageDraw.Draw(ov)
        for b in bxs:
            a=min(ease((tt-b['a'])/0.35), ease((b['b']-tt)/0.3))
            x0,y0,x1,y1=b['box']; col=b['col']
            d.rounded_rectangle([x0,y0,x1,y1], radius=12, fill=col+(int(34*a),), outline=col+(int(255*a),), width=4)
        img=Image.alpha_composite(img, ov); d=ImageDraw.Draw(img)
        badges=[]
        for b in bxs:
            if not b['label']: continue
            a=min(ease((tt-b['a'])/0.35), ease((b['b']-tt)/0.3))
            if a<=0.02: continue
            badges.append((b,a))
        fr=cv2.cvtColor(np.array(img.convert('RGB')), cv2.COLOR_RGB2BGR)
    cx,cy,z=S[k]
    # never clip terminal text: limit zoom by the widest visible row
    lens=[len(l.rstrip()) for l in pane(tt)[:20]]
    xmax=OX+(max(lens) if lens else 78)*CW+14
    z=1.0  # full frame: any zoom would clip full-width terminal lines
    cx=960.0
    if z>1.003:
        x,y,w,h=crop_for(cx,cy,z)
        M=np.array([[1920/w,0,-x*1920/w],[0,1080/h,-y*1080/h]],dtype=np.float32)
        fr=cv2.warpAffine(fr,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if bxs and badges:
        zz=z if z>1.003 else 1.0
        if zz>1.003: x,y,w,h=crop_for(cx,cy,zz)
        else: x,y=0.0,0.0
        img=Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert('RGBA')
        d=ImageDraw.Draw(img)
        placed=[]
        for b,a in badges:
            X0,Y0,X1,Y1=b['box']; col=b['col']
            x0=(X0-x)*zz; y0=(Y0-y)*zz; x1=(X1-x)*zz; y1=(Y1-y)*zz
            tw=d.textlength(b['label'], font=badge_font); bw=tw+30; bh=46
            cands=[(x1-bw, y0-bh-10), (x0, y0-bh-10), (x1-bw, y1+10), (x0, y1+10)]
            grid=[]
            for gy in range(8, int(1074-bh), 14):
                for gx in range(8, int(1912-bw)+1, 24):
                    dist=abs(gy-(y0-bh-10))+0.35*abs(gx-(x1-bw))
                    grid.append((dist,gx,gy))
            cands += [(gx,gy) for _,gx,gy in sorted(grid)]
            pick=None
            for cx0,cy0 in cands:
                cx0=min(max(cx0,8),1912-bw)
                if cy0<6 or cy0+bh>1074: continue
                r=(cx0,cy0,cx0+bw,cy0+bh)
                if any(not (r[2]<p[0] or r[0]>p[2] or r[3]<p[1] or r[1]>p[3]) for p in placed): continue
                # avoid covering text: check source pixels under the badge rect
                sx0=int(cx0/zz+x); sy0=int(cy0/zz+y); sx1=int((cx0+bw)/zz+x); sy1=int((cy0+bh)/zz+y)
                src=last[max(sy0-8,0):min(sy1+8,1080), max(sx0-6,0):min(sx1+6,1920)]
                if src.size and (src.max(axis=2)>80).mean()>0.0015: continue
                pick=r; break
            if pick is None:
                pick=None
            if pick is None: continue
            placed.append(pick)
            layer=Image.new('RGBA', img.size, (0,0,0,0)); dl=ImageDraw.Draw(layer)
            dl.rounded_rectangle(list(pick), radius=10, fill=col+(int(255*a),))
            dl.text((pick[0]+15, (pick[1]+pick[3])/2), b['label'], font=badge_font, fill=BG+(int(255*a),), anchor='lm')
            img=Image.alpha_composite(img, layer); d=ImageDraw.Draw(img)
        fr=cv2.cvtColor(np.array(img.convert('RGB')), cv2.COLOR_RGB2BGR)
    vw.write(fr); k+=1
vw.release()
print('frames',k)
