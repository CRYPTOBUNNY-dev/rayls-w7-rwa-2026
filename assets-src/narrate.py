import subprocess, json, os
S='/workspace/rayls-w7-rwa-2026/assets-src/vo'; os.makedirs(S, exist_ok=True)
segs = [
 (0.3,  "The Compliance Officer's RWA Test, running live. One command, read only, no keys."),
 (6.8,  "Four live chains first. On Rayls, the finalized block is the latest block."),
 (13.4, "On Rayls mainnet, a transfer of TokenOne's NF01 to a brand-new wallet reverts with CannotTransfer. The approved transfer passes."),
 (22.4, "NF02 and NF03 have no module attached yet. All three add up to the issuer's thirty five million reais."),
 (31.0, "BlackRock's BUIDL rejects the fresh wallet on Ethereum and Avalanche. Registered holders pass."),
 (38.6, "Ondo's OUSG only lets a KYC'd wallet receive."),
 (42.2, "On Stellar, Franklin Templeton's BENJI issuer has auth required, revocable and clawback on."),
 (47.6, "Fifty four of fifty four checks pass, and every raw file matches its SHA-256 hash."),
]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
plan=[]; prev=0
for i,(t,txt) in enumerate(segs):
    f=f'{S}/s{i}.mp3'
    import time
    for k in range(6):
        pr=subprocess.run(['edge-tts','--voice','en-US-AndrewNeural','--rate=+12%','--text',txt,'--write-media',f],capture_output=True,text=True)
        if pr.returncode==0 and os.path.getsize(f)>1000: break
        print('retry',k,pr.stderr[-200:]); time.sleep(3)
    g=f.replace('.mp3','_t.wav')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','48000',g],check=True)
    f=g
    d=dur(f); st=max(t, prev+0.12); plan.append({"i":i,"start":round(st,2),"dur":round(d,2),"text":txt}); prev=st+d
json.dump(plan, open(S+'/plan.json','w'), indent=1)
for p in plan: print(p['start'], p['dur'], round(p['start']+p['dur'],2), p['text'][:50])
end=prev+1.2
inputs=[]; filt=[]
for p in plan:
    inputs += ['-i', f"{S}/s{p['i']}_t.wav"]
    ms=int(p['start']*1000); filt.append(f"[{p['i']+1}:a]adelay={ms}|{ms},volume=1.0[a{p['i']}]")
mix="".join(f"[a{p['i']}]" for p in plan)+f"amix=inputs={len(plan)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad[aout]"
vdur=dur('/tmp/w7_raw.mp4'); pad=max(0, end-vdur)
fc=";".join(filt)+";"+mix+f";[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f},fps=30,format=yuv420p[vout]"
cmd=['ffmpeg','-y','-loglevel','error','-i','/tmp/w7_raw.mp4']+inputs+['-filter_complex',fc,'-map','[vout]','-map','[aout]','-t',f"{max(end,vdur):.2f}",'-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','/workspace/rayls-w7-rwa-2026/assets/walkthrough.mp4']
subprocess.run(cmd,check=True)
print("final", dur('/workspace/rayls-w7-rwa-2026/assets/walkthrough.mp4'), "video raw", vdur, "audio end", round(prev,2))
