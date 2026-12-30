# final sound: python3 applymusic.py   (music level is band-weighted RMS, voice sits at -18)
import subprocess,glob,os
from mixopt import mix
K='/home/claude/work/music/k/';V='/home/claude/methodnmargins/mnm-content/videos/explainers/';LEV=-37
M={5:'wholesome',0:'local-forecast-elevator',7:'wallpaper',4:'wholesome',6:'local-forecast-elevator',10:'wallpaper',2:'local-forecast-elevator',3:'wholesome',9:'wallpaper',1:'local-forecast-elevator',8:'wholesome'}
for n,t in M.items():
    mix(n,K+t+'.mp3',0,f'out/mix{n}.wav',LEV);f=glob.glob(V+f'reel-{n:02d}-*.mp4')[0]
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-i',f'out/mix{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f+'.tmp.mp4'],check=True);os.replace(f+'.tmp.mp4',f)
    r=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1]
    print(n,t,'LUFS',r.split('I:')[1].split()[0],'peak',r.split('Peak:')[1].split()[0])
