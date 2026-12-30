import sys,json,re,numpy as np,soundfile as sf;sys.path.insert(0,'/home/claude/work/styles')
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder
from lines_s import L
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');T={};t=0;gap=dict(l1=.3,l2=.45,l3=.55,l4=.45,l5=.6,l6=.4,l7=.55);S='/home/claude/work/styles/'
free=Decoder(samprate=16000,loglevel='FATAL')
for n,tx in L:
    x,sr=k.create(tx,voice='am_fenrir',speed=.86,lang='en-us');i=np.where(np.abs(x)>.012)[0];x=x[max(0,i[0]-480):i[-1]+2400];sf.write(S+f'v-{n}.wav',x,sr)
    y=np.concatenate([np.zeros(1600),resample_poly(x,2,3),np.zeros(3200)]);p=(np.clip(y,-1,1)*32767).astype(np.int16).tobytes()
    w=re.sub(r"[^a-z' ]"," ",tx.lower()).split();d=Decoder(samprate=16000,loglevel='FATAL');d.set_align_text(' '.join(w));d.start_utt();d.process_raw(p,full_utt=True);d.end_utt()
    g=[s.start_frame/100-.1 for s in d.seg() if not s.word.startswith('<') and s.word not in('[NOISE]','(NULL)')];assert len(g)==len(w),n
    free.start_utt();free.process_raw(p,full_utt=True);free.end_utt();t+=gap[n];T[n]=dict(s=round(t,3),e=round(t+len(x)/sr-.1,3),w=[round(t+a,3) for a in g]);t+=len(x)/sr-.1;print(n,T[n]['s'],T[n]['e'],free.hyp().hypstr,list(zip(w,T[n]['w'])))
T['end']=round(t+1.6,2);json.dump(T,open(S+'time.json','w'));print('END',T['end'])
