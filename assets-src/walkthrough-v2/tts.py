import subprocess, json, os, time
S='/workspace/w7-video2/vo'; os.makedirs(S, exist_ok=True)
segs = [
 "First, the read-only code. This eth call simulates a transfer, with no private keys. Then we run python three verify.",
 "Four live chains. On Rayls, the finalized block is the latest block.",
 "On Rayls mainnet, TokenOne's NF01 reverts with CannotTransfer for a brand-new wallet. The approved transfer passes.",
 "NF02 and NF03 have no module attached. Later, all three add up to thirty five million reais.",
 "BlackRock's BUIDL rejects the fresh wallet on Ethereum and on Avalanche. Registered holders pass.",
 "Ondo's OUSG reverts unless the receiver is KYC'd. The approved transfer passes.",
 "On Stellar, Franklin Templeton's BENJI has auth required, revocable and clawback on, with fifteen signers.",
 "Fifty four of fifty four checks pass, and sha256sum shows OK on all four raw files.",
]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
out=[]
for i,txt in enumerate(segs):
    f=f'{S}/s{i}.mp3'
    for k in range(6):
        pr=subprocess.run(['edge-tts','--voice','en-US-AndrewNeural','--rate=+12%','--text',txt,'--write-media',f],capture_output=True,text=True)
        if pr.returncode==0 and os.path.getsize(f)>1000: break
        time.sleep(3)
    g=f'{S}/s{i}_t.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','48000',g],check=True)
    out.append({"i":i,"dur":round(dur(g),2),"text":txt})
json.dump(out, open(S+'/durs.json','w'), indent=1)
for o in out: print(o)
