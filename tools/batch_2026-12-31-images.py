"""Thursday 31 Dec, New Year's Eve — 2 IG(+pin): Budget (sync), Goal (word). 3 pins: Debt (sync), Paycheck, Pricing. Screens captured 27 Dec from the live demos.
- Owner 27 Dec: Budget, Goal and Debt sync between phones. Paycheck and Pricing: do NOT claim sync.
- Budget: safe to spend $124.39. Paycheck: 634.01 / 9 = 70.44 a day. Pricing: direct 20.95 keeps 8.71; wholesale 10.48 keeps 0.67 (10.48 - 9.80 = 0.68, app shows 0.67 after rounding)."""
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
_s=importlib.util.spec_from_file_location('b25',os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch_2026-12-25-images.py'))
b=importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
P={}; IG={}
def duo(k,fn,pin,ig,**c):
    P['pin-'+k]=fn(1000,1500,**{**c,**pin}); IG['ig-'+k]=fn(1080,1350,**{**c,**ig})
LIME='#CFE39A'; GD='#1E3A14'
duo('budget-two-people',b.polar,
 dict(pw=850,py=510,badge=circle(790,420,190,LIME,GD,'LINK WITH','6 digits','one time',rot=10,bigfs=50)+chips(['No account','No bank login','Works offline'],1215,LIME,GD,fs=25),label='ADHD BUDGET PLANNER · SHOP',hfs=120,bary=1372),
 dict(pw=880,py=450,badge=circle(865,360,180,LIME,GD,'LINK WITH','6 digits','one time',rot=10,bigfs=47)+chips(['No account','No bank login','Works offline'],1122,LIME,GD,fs=25),label='ADHD BUDGET PLANNER · LINK IN BIO',hfs=116,bary=1236),
 bg=GD,ink='#F6F0DC',acc=LIME,l1='Two people.',l2='One budget.',sub='Link both phones. See the same number.',img=A+'budget/v27-today.png',crop=(38,26,1356,702),note='“how much is left?” answered.')
W4=['Steady','Enough','Gentle','Brave','Lighter']
duo('goal-pick-one-word',b.editorial,
 dict(pw=850,px=52,py=620,circ=circle(775,500,195,'#D23A2E','#fff','TONIGHT','1 word','not 10 goals',rot=10,bigfs=50)+chips(W4,1165,'#2456E0','#fff',fs=30),shoplabel='ADHD GOAL PLANNER 2027 · SHOP',hfs=112,subw=680,bary=1385),
 dict(pw=880,px=76,py=535,circ=circle(850,425,185,'#D23A2E','#fff','TONIGHT','1 word','not 10 goals',rot=10,bigfs=47)+chips(W4,1078,'#2456E0','#fff',fs=27),shoplabel='ADHD GOAL PLANNER 2027 · LINK IN BIO',hfs=106,subw=760,bary=1236),
 bg='#F1EADF',ink='#1C1C1C',acc='#D23A2E',label='ADHD GOAL PLANNER 2027',l1='New year tonight?',l2='Pick one word.',sub='Something to come back to when a week goes sideways.',img=A+'goal/v27-year.png',crop=(10,4,1072,450),note='')
P['pin-debt-shared-plan']=b.polar(1000,1500,bg='#D5EAE5',ink='#27344F',acc='#2F7D74',l1='Same debts?',l2='Share one plan.',sub='Link your phones and watch the same debt-free date.',
 img=A+'debt/v27-hero.png',crop=(38,26,1324,812),pw=850,py=510,badge=circle(790,425,190,'#2F7D74','#fff','ONE DATE','2 phones','linked',rot=10,bigfs=40),note='you’re on the same team.',label='ADHD DEBT PAYOFF TRACKER · SHOP',hfs=120,bary=1372)
P['pin-paycheck-daily-number']=b.polar(1000,1500,bg='#F2DFB4',ink='#13264A',acc='#8A5A0C',l1='Payday far away?',l2='Know your day.',sub='See what you can spend each day until the next paycheck.',
 img=A+'paycheck/v27-left.png',crop=(36,24,1254,856),pw=840,py=510,badge=circle(790,425,190,'#13264A','#E2B85C','SAMPLE','$70.44','a day',rot=10,bigfs=54),note='one small number at a time.',label='ADHD PAYCHECK PLANNER · SHOP',hfs=108,bary=1372)
def big(t,s,p,k,bg,fg,ac): return f'<div style="background:{bg};color:{fg};border-radius:28px;padding:30px 38px;display:flex;align-items:center;box-shadow:0 26px 44px -26px rgba(0,0,0,.5)"><div style="flex:1;text-align:left"><div style="font-size:38px;font-weight:800;line-height:1.15">{t}</div><div style="font-size:26px;font-weight:600;opacity:.8">{s} {p}</div></div><div style="text-align:right"><div style="font-size:22px;font-weight:700;opacity:.8">you keep</div><div style="font-size:66px;font-weight:900;letter-spacing:-.03em;line-height:1;color:{ac}">{k}</div></div></div>'
P['pin-pricing-wholesale']=b.poster(1000,1500,bg='#F0B79F',ink='#0F2230',boxbg='#0F2230',boxfg='#F0B79F',label='ETSY PRICING CALCULATOR',l1='A shop wants 20?',l2='Check first.',sub='Wholesale can cut your profit to almost nothing. See the number before you say yes.',
 mid='<div class="a" style="left:80px;width:840px;top:600px;z-index:6;display:flex;flex-direction:column;gap:30px">'+big('Sold on Etsy','at','$20.95','$8.71','#fff','#0F2230','#0E7F78')+big('Sold wholesale','at','$10.48','$0.67','#0F2230','#fff','#F0B79F')+'<div style="text-align:center;font-size:22px;font-weight:600;color:#0F2230;opacity:.8">Sample candle, true cost $9.80 · Etsy (US) fees</div></div>',
 tip='a big order isn’t always a good one.',tipy=1130,bary=1372,lfs=100)
if __name__=='__main__':
    only=sys.argv[1:]
    render({'2026-12-31-'+k:v for k,v in P.items() if not only or k in only},1000,1500)
    render({'2026-12-31-'+k:v for k,v in IG.items() if not only or k in only},1080,1350)
