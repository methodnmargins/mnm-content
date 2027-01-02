from PIL import Image,ImageDraw,ImageFont
import glob
A='/home/claude/methodnmargins/mnm-content/assets/';X='/home/claude/work/ex/img/';B='/tmp/claude-tool-results/16e9f924-947f-5f11-99c6-22372a80acba/mcp-remote-browser-blob-'
W,H=1170,2532
from fontTools.ttLib import TTFont
import os
if not os.path.exists('fonts/i6.ttf'):
    f=TTFont(glob.glob('fonts/node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2')[0]);f.flavor=None;f.save('fonts/i6.ttf')
F=ImageFont.truetype('fonts/i6.ttf',50)
def bar(im,c):
    d=ImageDraw.Draw(im);d.text((150,62),'9:41',font=F,fill=c,anchor='lm')
    x=870
    for i,h in enumerate((16,23,30,37)):d.rounded_rectangle((x+i*13,80-h,x+i*13+9,80),3,fill=c)
    d.arc((936,46,992,102),225,315,fill=c,width=7);d.arc((947,57,981,91),225,315,fill=c,width=7);d.ellipse((959,73,969,83),fill=c)
    d.rounded_rectangle((1008,46,1068,80),10,outline=c,width=4);d.rounded_rectangle((1014,52,1056,74),5,fill=c);d.rounded_rectangle((1071,57,1075,69),2,fill=c)
    d.rounded_rectangle((W/2-180,30,W/2+180,110-6),38,fill='#000')
def home(im,c):ImageDraw.Draw(im).rounded_rectangle((W/2-200,H-28,W/2+200,H-17),6,fill=c)
def fit(i):return i.resize((W,round(i.height*W/i.width)),Image.LANCZOS)
def erase(im,box,src=None):
    c=im.getpixel(src or (box[0]-6,box[1]+4));im.paste(c,box)
# budget / paycheck : full phone captures, old date lines removed
b=Image.open(A+'budget/p-focus.png').convert('RGB');o=Image.new('RGB',(W,H),b.getpixel((4,300)));o.paste(b.crop((0,0,W,2300)),(0,110));o.paste(b.crop((0,2290,W,H)),(0,2290));erase(o,(40,258,600,312),(20,330));bar(o,'#1d2a14');home(o,'#3a4a2c');o.save('scr/budget.png')
def live(n,a,c,top,cc,row):
    a=Image.open(B+a+'.png').convert('RGB');c=Image.open(B+c+'.png').convert('RGB');bg=a.getpixel((6,top+2));s=Image.new('RGB',(1084,a.height-top+c.height-22),bg);s.paste(a.crop((0,top,1084,a.height)),(0,0));s.paste(c,(0,a.height-top));s=fit(s);o=Image.new('RGB',(W,H),bg)
    y=150;y+=max(0,min(50,(2450-y-s.height)//2));o.paste(s,(0,y));e=y+s.height
    o.paste(c.crop((0,row,1084,row+1)).resize((W,H-e+4)),(0,e-4))
    bar(o,cc);home(o,cc);o.save('scr/'+n+'.png');print(n,'ends',e)
live('debt','1798879507085-ss2sup-95671c63','1798879507086-4a7fu4-fa2a23b1',140,'#111111',1104)
live('goal','1798879570368-oj8fxm-77e898bb','1798879570368-cj6zp2-06f6716c',200,'#1c1c1c',1104)
live('meal','1798879540426-lxwj3x-6475820b','1798879540426-2hhxz8-7c6cda47',206,'#2a1512',1094)
live('clean','1798879556219-4g3sx6-8bb5e662','1798879556219-6jrg6a-908ba8e7',206,'#2a1020',745)
live('paycheck','1798879601868-khtrt8-16c5f66e','1798879601868-wp7re5-5f9e24b0',216,'#16213d',870)
def old(n,top,y,cc):
    i=Image.open(X+n+'.png').convert('RGB');bg=i.getpixel((3,20));i=fit(i.crop((0,top,i.width,i.height)));o=Image.new('RGB',(W,H),bg);o.paste(i,(0,y));o.paste(o.crop((96,455,100,458)).resize((560,36)),(92,364));bd=o.crop((62,362,W-62,H-150)).resize((W,H-512),Image.LANCZOS);o.paste(bd,(0,362));bar(o,cc);o.save('scr/'+n+'.png');print(n,'ends',y+i.height)
old('pricing',90,120,'#f5f0e6')
fs=sorted(glob.glob('scr/*.png'));o=Image.new('RGB',(7*300,640),'grey')
for k,q in enumerate(fs):
    i=Image.open(q).resize((292,632));o.paste(i,(k*300,0))
o.save('out/scr.jpg')
