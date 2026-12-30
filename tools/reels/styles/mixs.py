import numpy as np,json,subprocess,sys
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter,sosfilt
sr=48000;T=json.load(open('time.json'));D=T['end'];N=int(sr*D);w=lambda k,i:T[k]['w'][i];db=lambda v:10**(v/20);rms=lambda x:np.sqrt((x**2).mean())
def ld(f,af=None):
    d=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout;return np.frombuffer(d,np.float32).reshape(-1,2).astype(float)
vo=np.zeros((N,2))
for k in ['l%d'%i for i in range(1,8)]:
    x=ld(f'v-{k}.wav','highpass=f=60,acompressor=threshold=-20dB:ratio=2.3:attack=10:release=140:makeup=1.6');i=int(T[k]['s']*sr);x=x[:N-i];x[-240:]*=np.linspace(1,0,240)[:,None];vo[i:i+len(x)]+=x
act=np.abs(vo).max(1)>.02;vo*=db(-18)/rms(vo[act]);duck=1-uf(act.astype(float),int(.3*sr))*.3
rg=np.random.default_rng(3);bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def pop(f=520,d=.11):t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*t+f*1.1*t*t*3))*np.exp(-t*38)
def ding(f=1318,d=1.1):t=np.arange(int(d*sr))/sr;return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in[(1,1,4),(2.01,.35,7),(3.0,.14,11)])*np.minimum(1,t/.004)
def whoosh(d=.45,a=300,b=2600):n=int(d*sr);x=bp(rg.normal(size=n),a,b);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,n))**2
def coin(f):t=np.arange(int(.16*sr))/sr;return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t)+.4*np.sin(2*np.pi*f*2.3*t))*np.exp(-t*45)
def scratch(d):n=int(d*sr);x=bp(rg.normal(size=n),1800,6500);e=.55+.45*np.sin(np.cumsum(2*np.pi*(9+5*uf(rg.normal(size=n),4000)*60)/sr));x=x/np.abs(x).max()*e;m=int(.03*sr);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m);return x
def thud():t=np.arange(int(.22*sr))/sr;return np.sin(2*np.pi*(150*t-170*t*t))*np.exp(-t*20)
def go(s):
    fx=np.zeros((N,2))
    def put(x,t,g):
        i=int(t*sr);x=x/np.abs(x).max()*db(g);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x[:,None]
    cuts=[w('l1',5) if s=='a' else None,w('l2',0)-.2,w('l3',0)-.2,w('l4',0)-.25,w('l5',0)-.3 if s!='a' else None,w('l6',0)-.2 if s!='a' else None,w('l7',0)-.25]
    for c in cuts:
        if c: put(whoosh(),c-.1,-27)
    keys=[w('l1',2),w('l1',11),w('l2',5),w('l3',0),w('l3',5),w('l3',14),w('l4',5),w('l5',5),w('l6',4),w('l7',6)]
    if s!='a':
        for i,k in enumerate(keys): put(pop(430+40*(i%4)),k-.04,-24)
    put(ding(),w('l6',4),-22);put(ding(1568),w('l7',12)-.05,-24)
    if s=='a':
        for i in range(0,97,2): put(coin(2600+rg.integers(-300,300)),.52+i*.0165,-34)
        for j in range(0,65,2): put(coin(2300+rg.integers(-200,200)),w('l4',1)+j*.021+.6,-35)
        for j in range(0,32,2): put(coin(2900+rg.integers(-200,200)),w('l4',6)+j*.034+.6,-35)
        for i in range(0,50,2): put(coin(2700+i*14),w('l5',5)+i*.045+.48,-33)
    if s=='b':
        for t,d in[(.05,.9),(w('l1',10),.7),(w('l2',0),.7),(w('l3',1),.7),(w('l3',10),1.0),(w('l3',14),.5),(w('l4',0),.8),(w('l4',5),.4),(w('l5',0),.8),(w('l5',12),.5),(w('l6',2),.8),(w('l7',0),.6),(w('l7',12),.5)]: put(scratch(d),t,-31)
    if s=='c':
        put(thud(),w('l1',2)+1.05,-18);put(thud(),w('l5',8)+1.05,-17);put(pop(260,.2),w('l4',2)+.1,-20)
    m=ld(f'mus_{s}.mp3');e=np.abs(m).max(1);i=np.where(e>.01*e.max())[0];m=m[i[0]:i[-1]]
    if s=='a':
        q=np.sqrt(uf((m**2).mean(1),int(1.2*sr)));m=m/np.maximum(q,q.max()*.06)[:,None];m=m[int(1.5*sr):int(30*sr)]
    X=int((.05 if s=='c' else 3)*sr);bed=np.zeros((N+sr,2));t=0;f=np.sin(np.linspace(0,np.pi/2,X))[:,None]
    while t<N:
        x=m.copy()
        if t:x[:X]*=f
        x[-X:]*=f[::-1];x=x[:len(bed)-t];bed[t:t+len(x)]+=x;t+=len(m)-X
    bed=bed[:N];bed*=db(dict(a=-30,b=-29,c=-30)[s])/rms(bed);tm=np.arange(N)/sr;bed*=(duck*np.interp(tm,[0,.6,D-1.4,D],[0,1,1.2,0]))[:,None]
    y=vo+bed+fx;subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-af','loudnorm=I=-15:TP=-1.6:LRA=9,alimiter=limit=0.82:level=0','-ar','48000',f'mix_{s}.wav'],input=y.astype(np.float32).tobytes());print(s,'music len',round(len(m)/sr,1))
for s in 'abc': go(s)
