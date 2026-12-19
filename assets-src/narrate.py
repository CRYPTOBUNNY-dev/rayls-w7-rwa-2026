import subprocess, json, os, time
S='/workspace/rayls-w7-rwa-2026/assets-src/vo'; os.makedirs(S, exist_ok=True)
segs = [
 (0.3,  "The Compliance Officer's RWA Test, running live across five chains and three virtual machines. One command, read only, no keys."),
 (6.8,  "First, five live mainnets: Ethereum, Avalanche, Rayls, Stellar and Solana. On Rayls, the finalized block is the latest block, at one point two nine seconds."),
 (14.2, "On Rayls mainnet, TokenOne's NF01 reverts with CannotTransfer for a brand-new wallet, while the approved transfer passes. NF02 and NF03 have no module attached yet, and all three reconcile to thirty five million reais."),
 (25.5, "BlackRock's BUIDL rejects the fresh wallet on Ethereum and Avalanche, while registered holders pass. And the who-may-read check proves anyone with zero credentials can read two hundred seventy two million BUIDL in one wallet."),
 (37.5, "Ondo's OUSG reverts unless the receiver is KYC'd, and its public holder balance is exposed too."),
 (46.8, "On Stellar, Franklin Templeton's BENJI has auth required, revocable and clawback enabled under fifteen signers, yet Horizon still exposes a three hundred ten million BENJI holder."),
 (59.5, "On Solana, BlackRock's BUIDL uses Token twenty twenty two with a transfer hook, freeze authority, permanent delegate, and a program owned authority rather than a plain keypair."),
 (71.0, "All five public chains enforce transfer rules, yet all five expose institutional balances. That is why regulated banks need Rayls Private Networks and Enygma."),
 (78.5, "Sixty eight of sixty eight checks pass, and all five raw files match their SHA-256 hashes."),
]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
plan=[]; prev=0
for i,(t,txt) in enumerate(segs):
    f=f'{S}/s{i}.mp3'
    for k in range(6):
        pr=subprocess.run(['edge-tts','--voice','en-US-AndrewNeural','--rate=+12%','--text',txt,'--write-media',f],capture_output=True,text=True)
        if pr.returncode==0 and os.path.getsize(f)>1000: break
        print('retry',k,pr.stderr[-200:]); time.sleep(3)
    g=f.replace('.mp3','_t.wav')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','48000',g],check=True)
    d=dur(g); st=max(t, prev+0.25); plan.append({"i":i,"start":round(st,2),"dur":round(d,2),"text":txt}); prev=st+d
json.dump(plan, open(S+'/plan.json','w'), indent=1)
for p in plan: print(p['start'], p['dur'], round(p['start']+p['dur'],2), p['text'][:55])
end=prev+1.2
inputs=[]; filt=[]
for p in plan:
    inputs += ['-i', f"{S}/s{p['i']}_t.wav"]
    ms=int(p['start']*1000); filt.append(f"[{p['i']+1}:a]adelay={ms}|{ms},volume=1.0[a{p['i']}]")
mix="".join(f"[a{p['i']}]" for p in plan)+f"amix=inputs={len(plan)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad[aout]"
vdur=dur('/workspace/rayls-w7-rwa-2026/assets-src/raw-screen-recording.mp4'); pad=max(0, end-vdur)
fc=";".join(filt)+";"+mix+f";[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f},fps=30,format=yuv420p[vout]"
cmd=['ffmpeg','-y','-loglevel','error','-i','/workspace/rayls-w7-rwa-2026/assets-src/raw-screen-recording.mp4']+inputs+['-filter_complex',fc,'-map','[vout]','-map','[aout]','-t',f"{max(end,vdur):.2f}",'-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','/workspace/rayls-w7-rwa-2026/assets/walkthrough.mp4']
subprocess.run(cmd,check=True)
print("final", round(dur('/workspace/rayls-w7-rwa-2026/assets/walkthrough.mp4'),2), "video raw", round(vdur,2), "audio end", round(prev,2))
