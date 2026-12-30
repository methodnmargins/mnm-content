import numpy as np,json,subprocess,sys
sr=48000;db=lambda v:10**(v/20);rms=lambda x:np.sqrt((x**2).mean())
def ld(f,af=None):
    d=subprocess.run(['ffmpeg','-v','error','-i',f'a/{f}.mp3']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout;return np.frombuffer(d,np.float32).reshape(-1,2).astype(float)
def fd(x,a=.006,b=.03):
    x=x.copy();n,m=max(1,int(a*sr)),min(len(x),int(b*sr));x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
def out(y,f,I):subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-af',f'loudnorm=I={I}:TP=-1.6:LRA=11,alimiter=limit=0.82:level=0','-ar','48000',f],input=y.astype(np.float32).tobytes())
class M:
    def __init__(s,D):s.N=int(sr*D);s.b=np.zeros((s.N,2));s.D=D
    def put(s,x,t,g,peak=True):
        x=x/(np.abs(x).max() if peak else rms(x))*db(g);i=int(t*sr);x=x[:s.N-i];s.b[i:i+len(x)]+=x
    def bed(s,x,g,env):
        x=np.tile(x,(1+s.N//len(x),1))[:s.N]*(db(g)/rms(x[:s.N]));s.b+=x*np.interp(np.arange(s.N)/sr,*env)[:,None]
def R():
    J=json.load(open('Rr/seq.json'));F=np.array(J['feed']);D=27.5;m=M(D);p=ld('print');src=[p[int(a*sr):int(b*sr)] for a,b in[(.02,.82),(4.25,5.05),(7.95,8.7)]]
    mv=np.diff(F)>0;i=0;q=0
    while i<len(mv):
        if mv[i]:
            j=i
            while j<len(mv) and mv[j]:j+=1
            d=(j-i)/24+.05;s=src[q%3];o=int((.13*(q*1.7%3))*sr);x=np.tile(s,(3,1))[o:o+int(d*sr)];m.put(fd(x,.008,.025),i/24,-13,True);q+=1;i=j
        else:i+=1
    m.put(fd(ld('rip'),.003,.1),24.45,-9);sl=ld('slide');m.put(fd(sl[int(.3*sr):int(1.1*sr)],.02,.3),24.75,-22)
    m.bed(ld('morn')[int(8*sr):],-44,([0,.4,D-.5,D],[0,1,1,0]));m.bed(ld('pad_r')[int(6*sr):],-31,([0,1,13.4,14.4,D-1.6,D],[0,.8,.8,1.25,1.25,0]));out(m.b,'mix_r.wav',-16)
def S():
    D=27.0;m=M(D);h=ld('hl');pn=ld('pen')
    for (a,b),t in zip([(5.35,6.25),(2.0,2.6),(3.4,4.1)],[7.18,12.27,16.17]):m.put(fd(h[int(a*sr):int(b*sr)],.01,.06),t,-11)
    for (a,b),t in zip([(1.35,2.1),(4.4,5.05)],[18.4,19.48]):m.put(fd(pn[int(a*sr):int(b*sr)],.01,.06),t,-12)
    sl=ld('slide')
    for t,g in[(3.62,-20),(6.02,-22),(10.22,-22),(14.22,-23),(17.92,-23),(21.92,-20)]:m.put(fd(sl[int(.12*sr):int(.75*sr)],.02,.25),t,g)
    m.bed(ld('night')[int(5*sr):],-46,([0,.4,D-.5,D],[0,1,1,0]));m.bed(ld('pad_s')[int(6*sr):],-27,([0,.8,12,12.4,20.2,20.8,D-1.8,D],[.2,.8,.8,.95,1,1.35,1.35,0]));out(m.b,'mix_s.wav',-16)
{'r':R,'s':S}[sys.argv[1]]()
