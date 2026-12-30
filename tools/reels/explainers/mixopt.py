# same reel, different scores: python3 mixopt.py reel name track.mp3 start_seconds
import numpy as np,json,subprocess,sys
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter,sosfilt
sr=48000;db=lambda v:10**(v/20);rms=lambda x:np.sqrt((x**2).mean())
def ld(f,af=None):
    d=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout;return np.frombuffer(d,np.float32).reshape(-1,2).astype(float)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def pop(f=520,d=.11):t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*t+f*1.1*t*t*3))*np.exp(-t*38)
C=json.load(open('cues.json'))
def mix(n,mus,start,out,lev=-28.5):
    q=C[str(n)];D=q['e'];N=int(sr*D);rg=np.random.default_rng(int(n)+3)
    def scratch(d):
        m=int(d*sr);x=bp(rg.normal(size=m),1800,6500);e=.55+.45*np.sin(np.cumsum(2*np.pi*(9+5*uf(rg.normal(size=m),4000)*60)/sr));x=x/np.abs(x).max()*e;h=int(.03*sr);x[:h]*=np.linspace(0,1,h);x[-h:]*=np.linspace(1,0,h);return x
    def whoosh(d=.45):m=int(d*sr);x=bp(rg.normal(size=m),300,2600);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,m))**2
    x=ld(f'vo/v{n}.wav','highpass=f=60,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=1.4');vo=np.zeros((N,2));x=x[:N];x[-480:]*=np.linspace(1,0,480)[:,None];vo[:len(x)]=x
    act=np.abs(vo).max(1)>.02;vo*=db(-18)/rms(vo[act]);duck=1-uf(act.astype(float),int(.45*sr))*.32
    fx=np.zeros((N,2))
    def put(x,t,g):
        i=int(max(0,t)*sr);x=x/np.abs(x).max()*db(g);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x[:,None]
    put(scratch(.9),.02,-32)
    for c in q['c']: put(whoosh(),c-.05,-31);put(scratch(.7),c+.3,-33)
    last=-9
    for i,k in enumerate(q['k']):
        if k-last>.6: put(pop(430+40*(i%4)),k-.04,-29);last=k
    m=ld(mus,'highpass=f=80,equalizer=f=2200:t=q:w=0.8:g=-3');m=m[int(start*sr):];assert len(m)>N;bed=m[:N].copy()
    q2=np.sqrt(uf((bed**2).mean(1),int(3*sr)));bed*=np.clip((np.median(q2)/np.maximum(q2,1e-6)),.6,1.7)[:,None]
    bed*=db(lev)/rms(np.column_stack([bp(bed[:,i],200,6000) for i in(0,1)]));tm=np.arange(N)/sr;bed*=(duck*np.interp(tm,[0,.25,D-1.6,D],[0,1,1.3,0]))[:,None]
    y=(vo+bed+fx).astype(np.float32).tobytes();base=['ffmpeg','-y','-v','info','-f','f32le','-ac','2','-ar',str(sr),'-i','-']
    r=subprocess.run(base+['-af','loudnorm=I=-15:TP=-1.6:LRA=9:print_format=json','-f','null','-'],input=y,capture_output=True).stderr.decode();j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(base[:3]+['error']+base[4:]+['-af',f"loudnorm=I=-15:TP=-1.6:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.82:level=0",'-ar','48000',out],input=y)
if __name__=='__main__': mix(sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4])
