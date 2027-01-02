import sys,os,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
PV='-p' in sys.argv
T=dict(
 budget=(["Can I","spend this?"],"One number: what is safe to spend.","#fffbea"),
 paycheck=(["Will it last","to payday?"],"See what is left after every bill.","#fbf1da"),
 debt=(["When does","this end?"],"Get the month you will be debt-free.","#16263f"),
 goal=(["Too big?","Start tiny."],"A 2-minute version still counts.","#1c1c1c"),
 pricing=(["Are you charging","enough?"],"Put every cost into your price.","#fbf1da"),
 meal=(["Dinner,","decided."],"One plan the whole family can see.","#fff6e8"),
 clean=(["Tired of","asking?"],"The app says whose turn it is.","#5a0f31"))
def f(n,s,w=None):
    x=ImageFont.truetype(f'fonts/{n}.ttf',s)
    if w:x.set_variation_by_axes([w])
    return x
def track(d,xy,s,ft,fill,tr,anchor='m'):
    w=sum(d.textlength(c,font=ft)+tr for c in s)-tr;x=xy[0]-(w/2 if anchor=='m' else 0)
    for c in s:d.text((x,xy[1]),c,font=ft,fill=fill,anchor='ls');x+=d.textlength(c,font=ft)+tr
def grade(im,seed):
    a=np.asarray(im).astype(np.float32)/255;a=a+.05*(a-.5)*(1-np.abs(2*a-1));g=np.random.default_rng(seed).normal(0,1,a.shape[:2]);g=np.asarray(Image.fromarray((g*40+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)/128-1
    return Image.fromarray(((a+g[...,None]*.022)*255).clip(0,255).astype('uint8'))
def make(n,fmt):
    im=Image.open(f'out/{n}{"_p" if PV else ""}.png').convert('RGB').resize((1440,2160),Image.LANCZOS)
    if fmt=='ig':t=282 if n=='meal' else 250;im=im.crop((0,t,1440,t+1800))
    W,H=im.size;im=grade(im,7);d=ImageDraw.Draw(im);L,sub,c=T[n];size=(196 if fmt=='pin' else 142);size={'pricing':.82,'paycheck':.95}.get(n,1)*size;ft=f('gl',int(size));lh=int(size*1.02)
    top=(118 if fmt=='pin' else 72);y=top+int(size*.74)
    for l in L:d.text((W/2,y),l,font=ft,fill=c,anchor='ms');y+=lh
    y+=(98 if fmt=='pin' else 78)-lh;d.text((W/2,y),sub,font=f('it',46 if fmt=='pin' else 42,500),fill=c,anchor='ms')
    b=H-(48 if fmt=='pin' else 46);col=c if n not in('budget',) else '#fffbea';sm=f('it',34,600)
    if n=='goal' and fmt=='ig':
        a,bb=f('it',30,600),f('it',30,500);w1,w2=d.textlength('Method & Margins',font=a),d.textlength('etsy.com/shop/MethodNMargins',font=bb);x=713-(w1+w2+34)/2;d.text((x,b),'Method & Margins',font=a,fill=col,anchor='ls');d.text((x+w1+34,b),'etsy.com/shop/MethodNMargins',font=bb,fill=col,anchor='ls');return im
    d.text((84,b),'Method & Margins',font=sm,fill=col,anchor='ls');d.text((W-84,b),'etsy.com/shop/MethodNMargins',font=f('it',34,500),fill=col,anchor='rs')
    return im
if __name__=='__main__':
    for n in sys.argv[1].split(','):
        for k in('ig','pin'):
            i=make(n,k);i.save(f'out/{k}-{n}.jpg',quality=94,subsampling=0)
