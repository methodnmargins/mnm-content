import json,re,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work');from feat import ld
from pocketsphinx import Decoder
from lines import L
B=[(0.17,2.11),(2.64,5.51),(6.01,10.09),(10.77,12.08),(12.73,17.45),(17.96,19.77),(20.5,22.88),(23.43,26.68),(27.28,29.45),(29.94,32.33),(32.75,36.284)]
x=ld('user_vo.mp3',sr=44100);y=ld('user_vo.mp3',sr=16000);out={}
for (n,t),(a,b) in zip(L,B):
    a0=max(0,a-.04);b0=min(len(x)/44100,b+.14);sf.write(f'user-{n}.wav',x[int(a0*44100):int(b0*44100)],44100,subtype='FLOAT')
    q=np.concatenate([np.zeros(1600),y[int(a0*16000):int(b0*16000)],np.zeros(3200)]);p=(np.clip(q,-1,1)*32767).astype(np.int16).tobytes()
    w=re.sub(r"[^a-z' ]"," ",t.lower()).split();d=Decoder(samprate=16000,loglevel='FATAL');d.set_align_text(' '.join(w));d.start_utt();d.process_raw(p,full_utt=True);d.end_utt()
    g=[(re.sub(r'\(\d\)','',s.word),round(s.start_frame/100-.1,2)) for s in d.seg() if not s.word.startswith('<') and s.word not in('[NOISE]','(NULL)')]
    assert len(g)==len(w),(n,g);out[n]=dict(dur=b0-a0,words=g);print(n,round(b0-a0,2),g)
json.dump(out,open('user.json','w'));print('spoken',sum(o['dur'] for o in out.values()))
