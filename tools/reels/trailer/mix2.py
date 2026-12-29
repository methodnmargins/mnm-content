import numpy as np,subprocess,json
from scipy.ndimage import uniform_filter1d
sr=48000;T=json.load(open('../time.json'));D=T['end'];N=int(sr*D);TT='../../tts/'
def ld(f,af=None):
    d=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout;return np.frombuffer(d,np.float32).reshape(-1,2).astype(float)
w=lambda k,i:T[k]['w'][i]
rms=lambda x:np.sqrt((x**2).mean())
db=lambda v:10**(v/20)
vo=np.zeros((N,2))
for k,v in T.items():
    if k=='end':continue
    x=ld(f'{TT}af_heart-{k}.wav','highpass=f=75,equalizer=f=220:t=q:w=1:g=1.2,equalizer=f=3400:t=q:w=1.2:g=1.8,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=120:makeup=2');n=240;x[:n]*=np.linspace(0,1,n)[:,None];x[-n:]*=np.linspace(1,0,n)[:,None]
    i=int(v['s']*sr);x=x[:N-i];vo[i:i+len(x)]+=x
act=np.abs(vo).max(1)>.02;vo*=db(-18)/rms(vo[act])
# small room
r=np.random.default_rng(1);L=int(.5*sr);ir=r.normal(size=(L,2))*np.exp(-np.arange(L)/sr/.11)[:,None];from scipy.signal import fftconvolve,butter,sosfilt
ir=sosfilt(butter(2,[300,5000],'band',fs=sr,output='sos'),ir,axis=0);wet=fftconvolve(vo,ir,axes=0)[:N];wet*=rms(vo)/rms(wet)*db(-21);vo+=wet
p=ld(TT+'pad.mp3');e=np.sqrt(uniform_filter1d((p**2).mean(1),int(1.2*sr)));p=p*(1/np.maximum(e,e.max()*.06))[:,None];a=p[int(1.5*sr):int(30*sr)];X=int(4*sr);pad=np.zeros((N+sr,2));t=0;first=True
while t<N:
    s=a.copy();f=np.sin(np.linspace(0,np.pi/2,X))[:,None]
    if not first:s[:X]*=f
    s[-X:]*=f[::-1];s=s[:len(pad)-t];pad[t:t+len(s)]+=s;t+=len(a)-X;first=False
pad=pad[:N];pad*=db(-31)/rms(pad)
duck=1-uniform_filter1d(act.astype(float),int(.35*sr))*.22
tm=np.arange(N)/sr;au=np.interp(tm,[0,1.2,w('l3',0),w('l3',11),T['l4']['s'],T['l4']['e'],w('l5',13),w('l5',13)+.4,T['l11']['e'],D-1.8,D],[0,1,1,.8,.55,.5,.9,1.35,1.35,1.6,0]);pad*=(duck*au)[:,None]
fx=np.zeros((N,2));C={k:ld(k+'.mp3') for k in('swoosh','tap','tick','riser','chime')}
def put(k,t,g,a=0,b=None,fi=.01,fo=.12,pk=True):
    x=C[k][int(a*sr):int(b*sr) if b else None].copy();x/=np.abs(x).max();n,m=int(fi*sr),min(len(x),int(fo*sr));x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None]
    if pk:t-=np.argmax(np.abs(x).max(1))/sr
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    x=x[:N-i];fx[i:i+len(x)]+=x*db(g)
for tt,g in[(w('l1',5),-27),(w('l2',3),-28),(w('l3',6),-28),(w('l5',0)-.1,-27),(w('l7',0)-.2,-27),(w('l8',3),-30),(w('l9',0)-.2,-29),(w('l11',0)-.2,-28)]:put('swoosh',tt,g)
for i in range(8):put('tap',w('l2',3)+.12+i*.087,-31)
put('tick',w('l3',6)+.05,-30,0,min(3.3,w('l3',11)-w('l3',6)),.05,.3,False);put('tick',w('l5',8),-30,0,w('l5',13)-w('l5',8),.05,.2,False)
p0=3.29;put('riser',T['l4']['s']-.3,-27,p0-1.9,p0,.8,.08,False)
put('chime',w('l5',13)+.05,-23);put('tap',w('l8',2),-23);put('chime',T['l8']['e']-.25,-28);put('tap',w('l10',2),-23);put('chime',T['l11']['s']+1.5,-27)
def out(y,f):subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-af','loudnorm=I=-15:TP=-1.6:LRA=9,alimiter=limit=0.82:level=0','-ar','48000',f],input=y.astype(np.float32).tobytes())
out(vo+pad+fx,'mix.wav')
gap=~(uniform_filter1d(act.astype(float),int(.2*sr))>.01);print('voice',round(20*np.log10(rms(vo[act])),1),'pad under voice',round(20*np.log10(rms(pad[act])),1),'pad in gaps',round(20*np.log10(rms(pad[gap])),1),'dur',D)
