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
def old(n,top,y,cc):
    i=Image.open(X+n+'.png').convert('RGB');bg=i.getpixel((3,20));i=fit(i.crop((0,top,i.width,i.height)));o=Image.new('RGB',(W,H),bg);o.paste(i,(0,y));o.paste(o.crop((0,404,W,405)).resize((W,42)),(0,362));bd=o.crop((62,362,W-62,H-150)).resize((W,H-512),Image.LANCZOS);o.paste(bd,(0,362));bar(o,cc);o.save('scr/'+n+'.png');print(n,'ends',y+i.height)
old('pricing',90,120,'#f5f0e6')
