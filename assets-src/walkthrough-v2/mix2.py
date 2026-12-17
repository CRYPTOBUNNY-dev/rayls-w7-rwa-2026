import subprocess
S='/workspace/w7-video2/vo2'
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
files=['s0','s1','s2c','s3','s4','s5','s6','s7']
starts=[0.3,10.6,14.2,18.9,27.1,35.35,43.6,49.3]
plan=[]
for i,(f,st) in enumerate(zip(files,starts)):
    d=dur(f'{S}/{f}.wav'); plan.append((i,f,st,d)); print(f, st, round(d,2), round(st+d,2))
end=plan[-1][2]+plan[-1][3]+0.9
inputs=[]; filt=[]
for i,f,st,d in plan:
    inputs+=['-i',f'{S}/{f}.wav']; ms=int(st*1000)
    filt.append(f'[{i+1}:a]adelay={ms}|{ms}[a{i}]')
mix=''.join(f'[a{i}]' for i,_,_,_ in plan)+f'amix=inputs={len(plan)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad[aout]'
fc=';'.join(filt)+';'+mix+';[0:v]tpad=stop_mode=clone:stop_duration=3,fps=30,format=yuv420p[vout]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/workspace/w7-video2/video_only.mp4']+inputs+['-filter_complex',fc,'-map','[vout]','-map','[aout]','-t',f'{end:.2f}','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','/workspace/w7-video2/walkthrough_v2.mp4'],check=True)
print('end',round(end,2))
