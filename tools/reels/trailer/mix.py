import numpy as np,subprocess
sr=48000;B=.705;D=30.0
def ld(f):
    d=subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(d,np.float32).reshape(-1,2).copy()
N=int(sr*(D+.2));mus=np.zeros((N,2));fx=np.zeros((N,2))
def fade(x,a=.004,b=.05):
    x=x.copy();n=int(a*sr);m=int(b*sr);x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
def put(buf,x,t,db):
    i=int(t*sr);
    if i<0:x=x[-i:];i=0
    x=x[:N-i];buf[i:i+len(x)]+=x*10**(db/20)
norm=lambda x:x/np.abs(x).max()
m=norm(ld('music'));L=16*B
seg=lambda a,b:fade(m[int((a-.01)*sr):int((b+.03)*sr)],.008,.03)
put(mus,seg(.64,.64+L),-.01,-8);put(mus,seg(.64,.64+L),L-.01,-8);put(mus,fade(m[int((.64+8*B-.01)*sr):],.008,.8),2*L-.01,-8)
t=np.arange(N)/sr;env=np.interp(t,[0,16.6*B,17*B,18.8*B,19*B-.01,19*B+.02,D-.9,D],[1,1,.16,.10,.10,1.12,1.12,0]);mus*=env[:,None]
pk={k:np.argmax(np.abs(ld(k)).max(1))/sr for k in['swoosh','chime','riser','tap','paper','shimmer','tick']};print(pk)
def hit(k,t,db,a=None,b=None):
    x=norm(ld(k));x=x if a is None else x[int(a*sr):int(b*sr)];x=fade(norm(x),.01,.12);p=np.argmax(np.abs(x).max(1))/sr;put(fx,x,t-p,db)
def at(k,t,db,a,b,fi=.02,fo=.15):put(fx,fade(norm(ld(k)[int(a*sr):int(b*sr)]),fi,fo),t,db)
for b,db in[(1,-20),(4,-18),(8,-16),(12,-20),(23,-16),(25,-20),(27,-20),(29.5,-18),(32,-16)]:hit('swoosh',b*B,db)
at('paper',.8*B,-15,0,1.4);at('paper',5.4*B,-20,1.6,2.5)
for i in range(8):hit('tap',(8.15+i*.14+.3)*B,-24)
at('tick',13.9*B,-19,0,1.2,.05,.25);at('tick',19.15*B,-18,0,1.23,.05,.2)
x=ld('riser');p=pk['riser'];s=19*B-17*B;at('riser',17*B,-13,max(0,p-s),max(p,s),.7,.06)
hit('chime',20.95*B,-13);hit('tap',26.05*B,-14);hit('chime',29.0*B,-19);at('shimmer',32.1*B,-17,0,5.0,.2,1.2)
y=mus+fx;y=y[:int(D*sr)]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.83:level=0','-ar','48000','mix.wav'],input=y.astype(np.float32).tobytes())
