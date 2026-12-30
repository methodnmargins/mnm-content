import subprocess,glob,sys,json
from PIL import Image,ImageDraw,ImageFont
from mixopt import mix
K='/home/claude/work/music/k/';V='/home/claude/methodnmargins/mnm-content/videos/explainers/'
L=[('Carefree','carefree',0,'5'),('Wholesome','wholesome',0,'0'),('Easy Lemon','easy-lemon',0,'4'),('Local Forecast','local-forecast-elevator',0,'6'),('Wallpaper','wallpaper',0,'7'),('Sweet Sun','sweet-sun',0,'2'),('Sugar and Coffee','sugar-and-coffee',5,'1'),('Inspired','inspired',0,'10')]
F=lambda z:ImageFont.truetype('cb.ttf',z);parts=[]
import os;os.makedirs('opt/s',exist_ok=True)
for i,(t,f,st,n) in enumerate(L,1):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((60,90,1020,220),60,fill='#23907F',outline='#26242B',width=8);d.ellipse((74,98,188,212),fill='#FFD24A',outline='#26242B',width=6);d.text((131,153),str(i),font=F(92),fill='#26242B',anchor='mm');d.text((595,152),t,font=F(84),fill='white',anchor='mm');im.save(f'opt/s/{i}.png')
    mix(n,K+f+'.mp3',st,f'opt/s/{i}.wav');v=glob.glob(V+f'reel-{int(n):02d}-*.mp4')[0]
    e=json.load(open('times.json'))[n];D=min([x for x in e['p'] if x>9]+[13])-.12;D=min(D,14)
    subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-i',f'opt/s/{i}.png','-i',f'opt/s/{i}.wav','-filter_complex',f'[0:v][1:v]overlay=0:0,format=yuv420p[v];[2:a]afade=t=out:st={D-.35}:d=0.35[a]','-map','[v]','-map','[a]','-t',str(D),'-c:v','libx264','-preset','veryfast','-crf','22','-r','30','-c:a','pcm_s16le','-ar','48000',f'opt/s/{i}.mov'],check=True);parts.append(f"file '{i}.mov'");print(i,t,round(D,1))
open('opt/s/l.txt','w').write('\n'.join(parts))
subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i opt/s/l.txt -c:v copy -c:a aac -b:a 192k -movflags +faststart opt/music-sampler-1-to-8.mp4',shell=True,check=True)
