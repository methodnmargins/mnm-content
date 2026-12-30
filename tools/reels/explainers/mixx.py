# voice (owner's) + soft bed + pencil sounds, one mix per reel
import numpy as np,json,subprocess,sys,os,re
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter,sosfilt
from playwright.sync_api import sync_playwright
sr=48000;db=lambda v:10**(v/20);rms=lambda x:np.sqrt((x**2).mean())
def ld(f,af=None):
    d=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout;return np.frombuffer(d,np.float32).reshape(-1,2).astype(float)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def pop(f=520,d=.11):t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*t+f*1.1*t*t*3))*np.exp(-t*38)
def ding(f=1318,d=1.1):t=np.arange(int(d*sr))/sr;return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in[(1,1,4),(2.01,.35,7),(3.0,.14,11)])*np.minimum(1,t/.004)
def cues():
    r={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        for n in range(11):
            pg=b.new_page();pg.goto('file://'+os.path.abspath('r.html')+f'?n={n}');pg.wait_for_function('window.ready');r[n]=pg.evaluate('({k:KEYS,c:CUTS,d:DING,e:END})');pg.close()
        b.close()
    return r
C=cues();json.dump(C,open('cues.json','w'))
for n in ([int(x) for x in sys.argv[1:]] or range(11)):
    q=C[n];D=q['e'];N=int(sr*D);rg=np.random.default_rng(n+3)
    def scratch(d):
        m=int(d*sr);x=bp(rg.normal(size=m),1800,6500);e=.55+.45*np.sin(np.cumsum(2*np.pi*(9+5*uf(rg.normal(size=m),4000)*60)/sr));x=x/np.abs(x).max()*e;h=int(.03*sr);x[:h]*=np.linspace(0,1,h);x[-h:]*=np.linspace(1,0,h);return x
    def whoosh(d=.45):m=int(d*sr);x=bp(rg.normal(size=m),300,2600);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,m))**2
    x=ld(f'vo/v{n}.wav','highpass=f=60,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=1.4');vo=np.zeros((N,2));x=x[:N];x[-480:]*=np.linspace(1,0,480)[:,None];vo[:len(x)]=x
    act=np.abs(vo).max(1)>.02;vo*=db(-18)/rms(vo[act]);duck=1-uf(act.astype(float),int(.3*sr))*.3
    fx=np.zeros((N,2))
    def put(x,t,g):
        i=int(max(0,t)*sr);x=x/np.abs(x).max()*db(g);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x[:,None]
    put(scratch(.9),.02,-31)
    for c in q['c']: put(whoosh(),c-.05,-28);put(scratch(.7),c+.3,-32)
    last=-9
    for i,k in enumerate(q['k']):
        if k-last>.45: put(pop(430+40*(i%4)),k-.04,-25);last=k
    for i,d in enumerate(q['d']): put(ding(1318 if i==0 else 1568),d,-23)
    m=ld(f'mus/{n}.mp3');e=np.abs(m).max(1);i=np.where(e>.01*e.max())[0];m=m[i[0]:i[-1]];X=int(3*sr);bed=np.zeros((N+sr,2));t=0;f=np.sin(np.linspace(0,np.pi/2,X))[:,None]
    while t<N:
        y=m.copy()
        if t:y[:X]*=f
        y[-X:]*=f[::-1];y=y[:len(bed)-t];bed[t:t+len(y)]+=y;t+=len(m)-X
    bed=bed[:N];bed*=db(-29.5)/rms(bed);tm=np.arange(N)/sr;bed*=(duck*np.interp(tm,[0,.6,D-1.4,D],[0,1,1.2,0]))[:,None]
    y=(vo+bed+fx).astype(np.float32).tobytes();base=['ffmpeg','-y','-v','info','-f','f32le','-ac','2','-ar',str(sr),'-i','-']
    r=subprocess.run(base+['-af','loudnorm=I=-15:TP=-1.6:LRA=9:print_format=json','-f','null','-'],input=y,capture_output=True).stderr.decode();j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(base[:3]+['error']+base[4:]+['-af',f"loudnorm=I=-15:TP=-1.6:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.82:level=0",'-ar','48000',f'out/mix{n}.wav'],input=y)
    print(n,'mixed',round(D,1),'music',round(len(m)/sr,1))
