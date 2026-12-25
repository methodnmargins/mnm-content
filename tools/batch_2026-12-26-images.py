"""Saturday 26 Dec — 2 IG(+pin) images (Debt, Pricing) and 3 Pinterest-only pins (Paycheck, Budget, Goal).
Facts (all from real app screens):
- Debt: What if lab, "Be debt free by… Pick a month, see what it takes": June 2028 = $2,608 a month, $758 more than plan today (sample).
- Pricing: "Shipping to your customer" switch: No shipping / Buyer pays / Free shipping. No shipping = "Digital items, local pickup, or shipping handled separately."
- Paycheck: recovery plan "Where things stand", sample paycheck $217.90 short. 610 - 25 - 170 - 632.90 = -217.90.
- Budget: "Your budget lives only in this browser on this device. Export a backup now and then". Backups are manual, never say automatic.
- Goal: weekly review cards "A goal feels hard? Adjust it instead of quitting" and "Start the week over. Any day can be day one. Nothing you logged is lost." """
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
_s=importlib.util.spec_from_file_location('b25',os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch_2026-12-25-images.py'))
b=importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
P={}; IG={}
BYD=(2084,852,732,626); REC=(52,745,1066,1095); DAT=(16,16,1112,404); FRE=(2084,446,732,636); SHP=(600,3166,1258,172)

# 1 DEBT — editorial on slate (IG + Pinterest)
D=dict(bg='#27344F',ink='#F3F1EA',acc='#8CCFC2',label='ADHD DEBT PAYOFF TRACKER',l1='Pick a date.',l2='See what it takes.',
  sub='Choose the month you want to be debt free. The tracker shows the monthly budget it needs.',img=A+'debt/d-whatif-card.png',crop=BYD)
D_C=lambda x,y,d: circle(x,y,d,'#8CCFC2','#27344F','SAMPLE','+$758','a month',rot=10,bigfs=round(d*.27))
P['pin-debt-pick-a-date']=b.editorial(1000,1500,**D,pw=680,px=130,py=590,circ=D_C(750,520,210),note='a date makes it a plan.',
  shoplabel='ADHD DEBT PAYOFF TRACKER · SHOP',hfs=112,subw=860,bary=1385)
IG['ig-debt-pick-a-date']=b.editorial(1080,1350,**D,pw=600,px=200,py=530,circ=D_C(800,470,200),note='a date makes it a plan.',
  shoplabel='ADHD DEBT PAYOFF TRACKER · LINK IN BIO',hfs=106,subw=940,bary=1236)

# 2 PRICING — poster on mint (IG + Pinterest SB)
R=dict(bg='#BFE3DC',ink='#0F2230',boxbg='#0F2230',boxfg='#BFE3DC')
def row(n,t,s,hot=False):
    bg,fg,nb,nf=('#0F2230','#fff','#E3B65A','#0F2230') if hot else ('#fff','#0F2230','#BFE3DC','#0F2230')
    return f'<div style="display:flex;align-items:center;gap:24px;background:{bg};color:{fg};border-radius:22px;padding:20px 28px;box-shadow:0 24px 40px -24px rgba(0,0,0,.45)"><div style="flex:none;width:58px;height:58px;border-radius:50%;background:{nb};color:{nf};font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center">{n}</div><div><div style="font-size:32px;font-weight:800;line-height:1.15">{t}</div><div style="font-size:25px;font-weight:600;opacity:.82;line-height:1.3">{s}</div></div></div>'
def r_mid(W,y,w,gap):
    x=round((W-w)/2)
    return browser(A+'pricing/d-calculator.png',x,y,w,*SHP)+f'<div class="a" style="left:{x}px;width:{w}px;top:{y+42+b.ph(SHP,w)+gap}px;z-index:6;display:flex;flex-direction:column;gap:{round(gap*.45)}px">'+row(1,'Selling digital?','Nothing to post, so nothing to add.')+row(2,'Charging for postage?','The buyer covers it on top of your price.')+row(3,'Offering it free?','You cover it, so build it into the price.',True)+'</div>'
R_SUB='“Free” postage comes out of your profit. Pick how you ship before you set the price.'
P['pin-pricing-free-shipping']=b.poster(1000,1500,**R,label='ETSY PRICING CALCULATOR',l1='<span style="display:inline-block;padding-bottom:22px">Free shipping</span>',l2='isn’t free.',sub=R_SUB,
  mid=r_mid(1000,560,860,48),tip='someone always pays for the stamp.',tipy=1262,bary=1372,lfs=110)
IG['ig-pricing-free-shipping']=b.poster(1080,1350,**R,label='ETSY PRICING CALCULATOR',l1='<span style="display:inline-block;padding-bottom:22px">Free shipping</span>',l2='isn’t free.',sub=R_SUB,
  mid=r_mid(1080,500,880,40),tip='someone always pays for the stamp.',tipy=1160,bary=1240,lfs=100,top=108)

# 3 PAYCHECK — polaroid on pale blue (Pinterest)
P['pin-paycheck-next-step']=b.polar(1000,1500,bg='#DBE5F3',ink='#13264A',acc='#A06A12',l1='Paycheck short?',l2='See the next step.',
  sub='See where things stand, what still needs covering, and a few ways to close the gap.',img=A+'paycheck/p-recover.png',crop=REC,pw=640,py=500,
  badge=circle(770,440,190,'#13264A','#E2B85C','NO','shame','just a plan',rot=10,bigfs=54),note='nothing here deletes your history.',
  label='ADHD PAYCHECK PLANNER · SHOP',hfs=108,bary=1372)

# 4 BUDGET — editorial on cream (Pinterest)
P['pin-budget-stays-with-you']=b.editorial(1000,1500,bg='#F3EDDC',ink='#1E3A14',acc='#B0562A',label='ADHD BUDGET PLANNER',l1='Your money data?',l2='It stays with you.',
  sub='No cloud. No bank login. Just a file that opens in your browser.',img=A+'budget/e-data.png',crop=DAT,pw=836,px=58,py=690,
  circ=circle(752,508,200,'#B0562A','#fff','WORKS','offline','no internet needed',rot=10,bigfs=56)+chips(['No account','Pay once','Free demo'],1235,'#1E3A14','#F3EDDC',fs=25),
  note='save a backup whenever you like.',shoplabel='ADHD BUDGET PLANNER · SHOP',hfs=110,subw=640,bary=1385,sfs=29)

# 5 GOAL — polaroid on coral (Pinterest)
P['pin-goal-start-over']=b.polar(1000,1500,bg='#F9DDD3',ink='#1C1C1C',acc='#2456E0',l1='Rough week?',l2='Start it over.',
  sub='You don’t need January 1. Any day can be day one, and nothing you logged is lost.',img=A+'goal/d-review.png',crop=FRE,pw=740,py=520,
  badge=circle(785,445,195,'#2456E0','#fff','ANY DAY','day 1','counts',rot=10,bigfs=58),note='adjust it. don’t quit it.',
  label='ADHD GOAL PLANNER 2027 · SHOP',hfs=118,bary=1372)

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({'2026-12-26-'+k:v for k,v in P.items() if not only or k in only},1000,1500))
    print(render({'2026-12-26-'+k:v for k,v in IG.items() if not only or k in only},1080,1350))
