# put the chosen scores under the finished reels (picture untouched)
import subprocess,glob,os,re
from mixopt import mix
K='/home/claude/work/music/k/';R='/home/claude/methodnmargins/mnm-content/';V=R+'videos/explainers/'
W,L,P=('Wholesome','wholesome'),('Local Forecast - Elevator','local-forecast-elevator'),('Wallpaper','wallpaper')
PLAN={5:W,0:P,7:L,4:W,6:L,10:P,2:W,3:P,9:L,1:W,8:P}
C=open('captions.md').read().split('\n## ');out=[C[0]]
for n,(t,f) in PLAN.items():
    v=glob.glob(V+f'reel-{n:02d}-*.mp4')[0];mix(n,K+f+'.mp3',0,f'out/m{n}.wav')
    subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-i',f'out/m{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','out/tmp.mp4'],check=True);os.replace('out/tmp.mp4',v)
    e=subprocess.run(['ffmpeg','-nostats','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(n,t,re.findall(r'I:\s+(-[\d.]+)',e)[-1],re.findall(r'Peak:\s+(-[\d.]+)',e)[-1],subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip())
for b in C[1:]:
    n=int(re.match(r'Reel (\d+)',b)[1]);t=PLAN[n][0];cr=f'🎵 "{t}" Kevin MacLeod (incompetech.com), edited. Licensed under Creative Commons: By Attribution 4.0 https://creativecommons.org/licenses/by/4.0/'
    i=b.index('**Pinterest title');head=b[:i].rstrip();j=head.rindex('\n\n#');head=head[:j]+'\n\n'+cr+head[j:]
    tail=b[i:].rstrip();tail+=f' Music: "{t}" Kevin MacLeod (incompetech.com), edited, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/';out.append(head+'\n\n'+tail+'\n')
s='\n## '.join(out);open('captions.md','w').write(s);open(V+'captions.md','w').write(s)
for b in s.split('\n## ')[1:]:
    ig=b.split('YouTube**\n')[1].split('**Pinterest title')[0].strip();px=re.search(r'text:\*\* (.*)',b)[1];assert len(px)<=500 and len(ig)<2200;assert ig.count('🎵')==1
print('captions ok')
