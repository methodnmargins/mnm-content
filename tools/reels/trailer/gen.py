import sys,json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder
from lines import L
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');v,spd=sys.argv[1],float(sys.argv[2]);out={}
free=Decoder(samprate=16000,loglevel='FATAL')
for n,t in L:
    x,sr=k.create(t,voice=v,speed=spd,lang='en-us');e=np.abs(x);i=np.where(e>.012)[0];x=x[max(0,i[0]-480):i[-1]+2400]
    sf.write(f'{v}-{n}.wav',x,sr);y=np.concatenate([np.zeros(1600),resample_poly(x,2,3),np.zeros(3200)]);p=(np.clip(y,-1,1)*32767).astype(np.int16).tobytes()
    d=Decoder(samprate=16000,loglevel='FATAL');w=re.sub(r"[^a-z' ]"," ",t.lower()).split()
    miss=[q for q in w if d.lookup_word(q) is None]
    for q in miss: print('missing',q)
    d.set_align_text(' '.join(w));d.start_utt();d.process_raw(p,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100-.1,s.end_frame/100-.1) for s in d.seg() if not s.word.startswith('<') and s.word not in('[NOISE]','(NULL)')]
    free.start_utt();free.process_raw(p,full_utt=True);free.end_utt()
    out[n]=dict(dur=len(x)/sr,words=[(re.sub(r'\(\d\)','',a),round(b,2)) for a,b,c in seg]);print(n,round(len(x)/sr,2),'|',free.hyp().hypstr if free.hyp() else None)
json.dump(out,open(f'{v}.json','w'));print(v,'total',sum(o['dur'] for o in out.values()))
