import json,re,glob,subprocess,sys,numpy as np
from pocketsphinx import Decoder
U='/mnt/user-data/uploads/*2026-12-30T18_*Aeon*.mp3'
S=json.load(open('scripts.json'))
fs=sorted(glob.glob(U),key=lambda f:re.search(r'T(18_\d\d_\d\d)',f)[1]);assert len(fs)==11
def ld(f,sr):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
W=lambda t:re.sub(r"[^a-z' ]"," ",t.lower()).replace(" ' "," ").split()
free=Decoder(samprate=16000,loglevel='FATAL')
out={}
for n,f in enumerate(fs):
    x=ld(f,16000);paras=[W(p) for p in S[str(n)]];words=sum(paras,[])
    q=np.concatenate([np.zeros(1600),x,np.zeros(3200)]);p=(np.clip(q,-1,1)*32767).astype(np.int16).tobytes()
    bad=[w for w in set(words) if free.lookup_word(w) is None]
    free.start_utt();free.process_raw(p,full_utt=True);free.end_utt();h=free.hyp().hypstr
    d=Decoder(samprate=16000,loglevel='FATAL');[d.add_word(b,{'tacos':'T AA K OW Z','fridge':'F R IH JH','planner':'P L AE N ER','tracker':'T R AE K ER','payoff':'P EY AO F'}[b],True) for b in bad]
    d.set_align_text(' '.join(words));d.start_utt();d.process_raw(p,full_utt=True);d.end_utt()
    g=[(s.start_frame/100-.1,s.end_frame/100-.09) for s in d.seg() if not s.word.startswith('<') and s.word not in('[NOISE]','(NULL)') and not s.word.startswith('[')]
    # silences
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'));sil=[];on=None
    for i in range(0,len(e),80):
        if e[i]<.006:
            on=i if on is None else on
        else:
            if on is not None and i-on>16000*.28: sil.append((round(on/16000,2),round(i/16000,2)))
            on=None
    ov=len(set(h.split())&set(words))/len(set(words))
    print(f"\n#{n} {f[38:60]} dur {len(x)/16000:.1f} words {len(words)} aligned {len(g)} overlap {ov:.2f} oov {bad}\n  heard: {h}")
    k=0;st=[]
    for p_ in paras:
        a=g[k][0];b=g[k+len(p_)-1][1];pre=[s for s in sil if abs(s[1]-a)<.25];st.append((round(a,2),round(b,2),p_[0],'ok' if pre or k==0 else 'NO-SIL'));k+=len(p_)
    print('  paras',st)
    out[n]=dict(file=f,dur=len(x)/16000,paras=[len(p_) for p_ in paras],words=words,t=[[round(a,3),round(b,3)] for a,b in g],sil=sil)
json.dump(out,open('align.json','w'))
