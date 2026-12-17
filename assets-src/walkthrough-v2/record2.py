import subprocess, time, os, json, threading
S='/workspace/w7-video2'; D=':58'
for f in ['/tmp/w7v2_done','/tmp/w7v2_snip_shown','/tmp/w7v2_verify_start',S+'/raw2.mp4']:
    if os.path.exists(f): os.remove(f)
env=dict(os.environ, DISPLAY=D)
xv=subprocess.Popen(['Xvfb',D,'-screen','0','1920x1080x24','-ac','-noreset'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.5)
subprocess.run(['tmux','kill-session','-t','w7v2'],stderr=subprocess.DEVNULL)
subprocess.run(['tmux','new-session','-d','-s','w7v2','-x','78','-y','20','bash '+S+'/real_run2.sh'])
subprocess.run(['tmux','set','-t','w7v2','status','off'])
caps=[]; stop=False
def logger():
    while not stop:
        t=time.time()
        out=subprocess.run(['tmux','capture-pane','-p','-t','w7v2'],capture_output=True,text=True).stdout
        caps.append([t,out]); time.sleep(0.05)
term=subprocess.Popen(['xfce4-terminal','--disable-server','--hide-menubar','--hide-toolbar','--hide-scrollbar','--hide-borders','--font=JetBrains Mono 30','--geometry=78x20+0+0','-x','tmux','attach','-t','w7v2'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(0.6)
th=threading.Thread(target=logger); th.start()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','x11grab','-draw_mouse','0','-video_size','1920x1080','-framerate','30','-i',D,'-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','16',S+'/raw2.mp4'],stdin=subprocess.PIPE)
t0=time.time()
ev={}
while not os.path.exists('/tmp/w7v2_done') and time.time()-t0<150:
    for k in ['snip_shown','verify_start']:
        if k not in ev and os.path.exists('/tmp/w7v2_'+k): ev[k]=time.time()
    time.sleep(0.05)
ev['done']=time.time()
time.sleep(7.0)
ff.communicate(b'q'); tstop=time.time(); time.sleep(0.5)
stop=True; th.join()
json.dump({'t0':t0,'events':ev,'caps':caps},open(S+'/caps.json','w'))
term.terminate(); subprocess.run(['tmux','kill-session','-t','w7v2']); xv.terminate()
print('events', {k:round(v-t0,2) for k,v in ev.items()}, 'caps', len(caps))
