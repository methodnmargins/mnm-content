import cv2,numpy as np,json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
FPS=24;W,H=1080,1920;PJ=json.load(open('S/proj.json'));END=27.0
SER='is.ttf';SEI='isi.ttf';IN='in.ttf'
def font(p,z):return ImageFont.truetype(p,z)
load=lambda n:cv2.imread(f'S/{n}.jpg').astype(np.float32)/255
cl=lambda x,a=0,b=1:min(b,max(a,x));P=lambda t,a,d:cl((t-a)/d);ez=lambda k:k*k*(3-2*k);eo=lambda k:1-(1-k)**3
# shot: name,start,end,zoom0,zoom1,pan0,pan1,reveals[(kind,t,dur,proj)],scrim
SH=[('wide',0,3.7,1.03,1.12,(.5,.47),(.5,.52),[],.0),('glide',3.7,6.1,1.13,1.02,(.46,.50),(.54,.47),[],.55),('box',6.1,10.3,1.02,1.10,(.5,.5),(.47,.45),[('hl',7.2,.75,PJ['box'])],.62),
('row1',10.3,14.3,1.02,1.10,(.5,.5),(.5,.49),[('hl',12.3,.55,PJ['row1'])],.62),('row2',14.3,18.0,1.02,1.10,(.5,.5),(.5,.47),[('hl',16.2,.5,PJ['row2'])],.62),
('both',18.0,22.0,1.02,1.12,(.5,.5),(.5,.44),[('pen',18.4,.75,PJ['both'][0]),('pen',19.5,.7,PJ['both'][1])],.62),('end',22.0,END,1.0,1.05,(.5,.5),(.5,.5),[],.0)]
# captions: start,end,lines[(text,italic)], y
CP=[(.0,3.55,[("There’s a box on your",0),("credit card statement",0)],300),(3.85,5.95,[("you’ve probably",0),("never read.",1)],300),(6.6,8.55,[("It’s called the",0),("minimum payment warning.",1)],300),(8.65,10.15,[("US banks have to print it.",0)],300),
(10.6,12.05,[("Pay only the minimum",0),("on $3,184…",0)],300),(12.3,14.15,[("and it takes 13 years.",1)],300),(14.6,15.95,[("Pay $126 a month instead…",0)],300),(16.2,17.85,[("and it takes 3.",1)],300),(18.3,20.2,[("Same debt.",0),("$29 more a month.",0)],300),(20.3,21.85,[("10 years sooner.",1)],300),
(22.3,24.2,[("Find your box tonight.",0)],300),(24.4,END,[("Then find your",0),("debt-free date.",1)],300)]
def cap(lines,z=104):
    im=Image.new('RGBA',(W,560),(0,0,0,0));d=ImageDraw.Draw(im);y=280-len(lines)*56
    for tx,it in lines:
        zz=z
        while True:
            f=font(SEI if it else SER,zz+(6 if it else 0));w=d.textlength(tx,font=f)
            if w<W-110:break
            zz-=2
        d.text(((W-w)/2,y),tx,font=f,fill=(255,250,240,255));y+=112
    return np.asarray(im).astype(np.float32)/255
def small():
    im=Image.new('RGBA',(W,300),(0,0,0,0));d=ImageDraw.Draw(im)
    f=font(IN,46);f.set_variation_by_axes([650]);tx='Free demo · link in bio';w=d.textlength(tx,font=f);x0=(W-w)/2;d.rounded_rectangle((x0-46,20,x0+w+46,118),49,fill=(255,250,240,255));d.text((x0,41),tx,font=f,fill=(24,22,20,255))
    f=font(IN,31);f.set_variation_by_axes([500]);tx='Debt Payoff Tracker by Method & Margins';w=d.textlength(tx,font=f);d.text(((W-w)/2,146),tx,font=f,fill=(255,250,240,215));return np.asarray(im).astype(np.float32)/255
CAP=[cap(c[2]) for c in CP];SM=small()
def blend(fr,im,y,a):
    y=int(y);h=im.shape[0];y0=max(0,y);r=fr[y0:y+h];q=im[y0-y:y0-y+r.shape[0]];al=q[...,3:]*a;sh=cv2.GaussianBlur(q[...,3],(0,0),14)[...,None]*a*.55;r[:]=r*(1-sh);r[:]=r*(1-al)+q[...,2::-1]*al
rng=np.random.default_rng(5);G=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.75) for _ in range(12)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);SC=np.clip(1-(yy-120)/620,0,1);SC=(SC*SC*(3-2*SC))[...,None]
IM={}
def get(n):
    if n not in IM:
        if len(IM)>3:IM.clear()
        IM[n]=load(n)
    return IM[n]
def shot(t):
    s=[q for q in SH if q[1]<=t][-1];n,a,b,z0,z1,p0,p1,rv,sc=s;u=(t-a)/(b-a);A=get(n+'0');im=A
    if rv:
        B=get(n+'1');h,w=A.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32);m=np.zeros((h,w),np.float32)
        for i,(k,ts,d,pj) in enumerate(rv):
            q=P(t,ts,d);
            if q<=0:continue
            q=ez(q)
            if k=='hl':
                x0,y0=pj[0][0]*w,pj[0][1]*h;x1,y1=pj[1][0]*w,pj[1][1]*h;dx,dy=x1-x0,y1-y0;L=np.hypot(dx,dy);v=((X-x0)*dx+(Y-y0)*dy)/L/L;m=np.maximum(m,np.clip((q*1.16-.08-v)*L/9,0,1))
            else:
                cx,cy=pj[2][0]*w,pj[2][1]*h;oy=rv[1-i][3][2][1]*h;near=(np.abs(Y-cy)<np.abs(Y-oy)) if i==0 else ~(np.abs(Y-oy)<np.abs(Y-cy));an=np.mod(np.arctan2((Y-cy)*2.2,(X-cx))+2.35,2*np.pi)/(2*np.pi);m=np.maximum(m,np.where(near,np.clip((q*1.02-an)*60,0,1),0))
        im=A*(1-m[...,None])+B*m[...,None] if m.max()>0 else A
    h,w=im.shape[:2];e=ez(u)*.55+u*.45;z=z0+(z1-z0)*e;hx=np.sin(t*1.9)*2.1+np.sin(t*4.3+1)*.8+np.sin(t*7.7)*.35;hy=np.sin(t*1.6+2)*2.4+np.sin(t*5.1)*.8;ro=np.sin(t*1.2)*.0016
    k=W/w*z;cx=(p0[0]+(p1[0]-p0[0])*e)*w;cy=(p0[1]+(p1[1]-p0[1])*e)*h;c,s_=np.cos(ro)*k,np.sin(ro)*k;hw,hh=W/2/k,H/2/k;cx=cl(cx,hw+8,w-hw-8) if hw+8<w-hw-8 else w/2;cy=cl(cy,hh+8,h-hh-8) if hh+8<h-hh-8 else h/2
    M=np.array([[c,-s_,W/2+hx-c*cx+s_*cy],[s_,c,H/2+hy-s_*cx-c*cy]],np.float32);f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    return f*(1-SC*sc) if sc else f
def frame(t,i):
    f=shot(t).copy()
    for (a,b,ls,y),im in zip(CP,CAP):
        if a<=t<b:
            k=1 if a==0 else eo(P(t,a,.35));o=1-P(t,b-.18,.18) if b<END else 1;blend(f,im,y-280+(1-k)*14,k*o)
    if t>24.9:blend(f,SM,470,eo(P(t,24.9,.5)))
    f*=1+.008*np.sin(t*9)+.006*np.sin(t*23);lum=f.mean(2,keepdims=True);f+=G[i%12][...,None]*.030*(1.15-.6*lum)
    if t>END-.5:f*=1-P(t,END-.5,.5)
    return (np.clip(f,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='f':
        for x in sys.argv[2].split(','):cv2.imwrite(f't/c{x}.jpg',frame(float(x),3))
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','s_v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(END*FPS)):ff.stdin.write(frame(i/FPS,i).tobytes())
        ff.stdin.close();print(ff.wait())
