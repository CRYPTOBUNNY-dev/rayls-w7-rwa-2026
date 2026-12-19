import subprocess, json, os, time
S='/workspace/rayls-w7-rwa-2026/assets-src/vo'; os.makedirs(S, exist_ok=True)
segs = [
 (0.3,  "The Compliance Officer's RWA Test: live, read-only verify.py checks on five public chains, Rayls Public Chain, Ethereum, Avalanche, Stellar and Solana, across eight RWA token deployments, December 19, 2026."),
 (11.0,  "Rayls Public Chain's public RPC reported one point two nine seconds to finality, with zero finalized-head lag. Avalanche's docs describe sub-second consensus finality, but its public RPC showed seven seconds of lag, eight total. Rayls gas is paid in USDr, from one tenth to three tenths of a cent."),
 (25.5,  "On Rayls Public Chain, TokenOne's NF01 uses Compliance Module V2. It rejects a transfer to an unverified wallet with CannotTransfer, while the passing control succeeds."),
 (34.0,  "BUIDL rejects a fresh wallet on Ethereum and Avalanche, while the approved transfer passes. TokenOne's NF01, NF02 and NF03 add up to thirty five million, matching the thirty five million reais Rayls published."),
 (47.3,  "OUSG reverts unless the receiver is KYC'd. Public RPC reads show holder balances on all five public chains. Rayls Private Networks keep internal bank activity on each institution's Sovereign chain, and the network operator can read cross-chain activity through the Auditor Explorer, per Rayls docs. Enygma Public is a testnet pilot."),
 (73.6,  'On Stellar, BENJI requires holder authorization, and on Solana, BUIDL uses a Token twenty twenty two transfer hook. All sixty eight checks ran, and sha256sum dash c hashes dot sha256 passes five of five, so anyone can verify the exact raw outputs on GitHub.'),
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
    d=dur(g); st=max(t, prev+0.3); plan.append({"i":i,"start":round(st,2),"dur":round(d,2),"text":txt}); prev=st+d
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
