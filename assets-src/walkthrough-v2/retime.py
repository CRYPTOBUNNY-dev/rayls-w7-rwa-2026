import json, subprocess
V='/workspace/w7-video2'
# source ranges kept at given speed (network waits are sped up, everything else real time)
SEGS=[(0.0,7.6,1.0),(7.6,21.1,4.0),(21.1,34.0,1.0),(34.0,43.2,3.0),(43.2,999,1.0)]
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V+'/raw2_slow.mp4']))
segs=[(a,min(b,dur),s) for a,b,s in SEGS if a<dur]
parts=[];filt=[];out=0.0;mapping=[]
for i,(a,b,s) in enumerate(segs):
    filt.append(f"[0:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{s}[v{i}]")
    mapping.append((a,b,s,out)); out+=(b-a)/s
fc=';'.join(filt)+';'+''.join(f'[v{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=0[v]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V+'/raw2_slow.mp4','-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',V+'/raw2.mp4'],check=True)
def m(t):
    for a,b,s,o in mapping:
        if t<b or (a,b)==(mapping[-1][0],mapping[-1][1]):
            return o+(max(t,a)-a)/s
    return t
c=json.load(open(V+'/caps_slow.json')); t0=c['t0']
c['caps']=[[t0+m(t-t0),s] for t,s in c['caps']]
c['events']={k:t0+m(v-t0) for k,v in c['events'].items()}
json.dump(c,open(V+'/caps.json','w'))
print('mapping',[(round(a,2),round(b,2),s,round(o,2)) for a,b,s,o in mapping],'out',round(out,2))
