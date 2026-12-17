import subprocess, time, os, sys
A='/workspace/rayls-w7-rwa-2026/assets'; S='/workspace/rayls-w7-rwa-2026/assets-src'
D=':57'
for f in ['/tmp/w7_run_done','/tmp/w7_raw.mp4']:
    if os.path.exists(f): os.remove(f)
env=dict(os.environ, DISPLAY=D)
xv=subprocess.Popen(['Xvfb',D,'-screen','0','1920x1080x24','-ac','-noreset'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.5)
# dark Rayls-like terminal profile via xfconf-less rc file
rc=os.path.expanduser('~/.config/xfce4/terminal'); os.makedirs(rc,exist_ok=True)
open(rc+'/terminalrc','w').write("[Configuration]\nColorForeground=#E6E6EC\nColorBackground=#111113\nColorCursor=#ECFB3E\nColorPalette=#111113;#ff6b6b;#5be37d;#ECFB3E;#b49aff;#b49aff;#7fd6ff;#E6E6EC;#6c6c78;#ff8a8a;#7dffa0;#f4ff7a;#cbb8ff;#cbb8ff;#a8e6ff;#ffffff\nFontName=JetBrains Mono 13\nMiscCursorBlinks=FALSE\nScrollingBar=TERMINAL_SCROLLBAR_NONE\nMiscMenubarDefault=FALSE\nMiscToolbarDefault=FALSE\nMiscBordersDefault=FALSE\n")
term=subprocess.Popen(['xfce4-terminal','--disable-server','--hide-menubar','--hide-toolbar','--hide-scrollbar','--hide-borders','--geometry=228x45+0+0','--maximize','-x','bash',S+'/real_run.sh'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(0.2)
grab=['-f','x11grab','-draw_mouse','0','-video_size','1920x1080']
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error']+grab+['-framerate','30','-i',D,'-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','18','/tmp/w7_raw.mp4'],stdin=subprocess.PIPE)
t0=time.time()
while not os.path.exists('/tmp/w7_run_done') and time.time()-t0<150: time.sleep(0.1)
tdone=time.time()-t0
time.sleep(3.0)
subprocess.run(['ffmpeg','-y','-loglevel','error']+grab+['-i',D,'-frames:v','1',A+'/terminal-pass.png'])
ff.communicate(b'q'); time.sleep(0.5)
term.terminate(); time.sleep(0.3)
# proof screenshot: show_proof.py + sha256sum -c
open('/tmp/w7_proof.sh','w').write("#!/bin/bash\ncd /workspace/rayls-w7-rwa-2026\nprintf '\\033[1;38;2;236;251;62m$ python3 show_proof.py\\033[0m\\n'\npython3 show_proof.py\nprintf '\\033[1;38;2;236;251;62m$ sha256sum -c hashes.sha256\\033[0m\\n'\nsha256sum -c hashes.sha256\ncat hashes.sha256\ntouch /tmp/w7_proof_done\nsleep 30\n")
os.chmod('/tmp/w7_proof.sh',0o755)
if os.path.exists('/tmp/w7_proof_done'): os.remove('/tmp/w7_proof_done')
term=subprocess.Popen(['xfce4-terminal','--disable-server','--hide-menubar','--hide-toolbar','--hide-scrollbar','--hide-borders','--geometry=228x45+0+0','--maximize','-x','bash','/tmp/w7_proof.sh'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t1=time.time()
while not os.path.exists('/tmp/w7_proof_done') and time.time()-t1<30: time.sleep(0.1)
time.sleep(1.5)
subprocess.run(['ffmpeg','-y','-loglevel','error']+grab+['-i',D,'-frames:v','1',A+'/terminal-proof-hashes.png'])
term.terminate(); xv.terminate()
print('run done at', round(tdone,2))
