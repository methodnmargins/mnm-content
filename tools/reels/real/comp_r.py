import cv2,numpy as np,json,subprocess,sys
FPS=24;W,H=1080,1920;J=json.load(open('Rr/seq.json'));SQ=J['seq'];END=27.5
cl=lambda x,a=0,b=1:min(b,max(a,x));P=lambda t,a,d:cl((t-a)/d);ez=lambda k:k*k*(3-2*k)
rng=np.random.default_rng(7);G=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.75) for _ in range(12)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.30*np.clip((np.hypot((xx/W-.5)*.95,(yy/H-.5)*1.05)-.22)/.5,0,1)**1.6)[...,None]
KF=[(0,1.30,.485,.655),(1.3,1.27,.485,.655),(4.6,1.10,.49,.575),(9.5,1.03,.50,.52),(13.6,1.04,.50,.53),(15.4,1.17,.495,.60),(16.8,1.17,.495,.60),(19.6,1.06,.50,.55),(27.5,1.12,.50,.57)]
def key(t):
    for a,b in zip(KF,KF[1:]):
        if t<=b[0]:
            k=ez((t-a[0])/(b[0]-a[0]));return [a[i]+(b[i]-a[i])*k for i in(1,2,3)]
    return KF[-1][1:]
last=[None,None]
def frame(t,i):
    n=SQ[min(i,len(SQ)-1)]
    if last[0]!=n:last[:]=[n,cv2.imread(f'Rr/{n:03d}.jpg').astype(np.float32)/255]
    im=last[1];h,w=im.shape[:2];z,cx,cy=key(t);hx=np.sin(t*1.7)*2.3+np.sin(t*4.1+1)*.8+np.sin(t*7.3)*.3;hy=np.sin(t*1.4+2)*2.6+np.sin(t*4.7)*.8;ro=np.sin(t*1.1)*.0017
    d=J['feed'][min(i+1,len(J['feed'])-1)]-J['feed'][min(i,len(J['feed'])-1)]
    if d>0:hy+=(1 if i%2 else -1)*.9
    k=W/w*z;hw,hh=W/2/k,H/2/k;px=cl(cx*w,hw+8,w-hw-8);py=cl(cy*h,hh+8,h-hh-8);c,s=np.cos(ro)*k,np.sin(ro)*k
    M=np.array([[c,-s,W/2+hx-c*px+s*py],[s,c,H/2+hy-s*px-c*py]],np.float32);f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if k>.95 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
    f=np.clip(f,0,1);f=f**.90*1.07;f=f+(f-.5)*.07;f=f*VG*(1+.012*np.sin(t*.9)+.005*np.sin(t*2.3));lum=f.mean(2,keepdims=True);f=f+G[i%12][...,None]*.030*(1.15-.6*lum)
    if t>END-.4:f*=1-P(t,END-.4,.4)
    return (np.clip(f,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='f':
        for x in sys.argv[2].split(','):cv2.imwrite(f't/r{x}.jpg',frame(float(x),int(float(x)*FPS)))
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','r_v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(END*FPS)):ff.stdin.write(frame(i/FPS,i).tobytes())
        ff.stdin.close();print(ff.wait())
