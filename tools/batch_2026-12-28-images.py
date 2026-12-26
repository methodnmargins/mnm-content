"""Monday 28 Dec — 2 IG(+pin) images (Paycheck monthly review remake, Budget rollover) and 3 Pinterest-only pins (Goal, Debt, Pricing). Sample data only.
- Paycheck: monthly review habits list. - Budget: December envelopes, "+$306.60 / 101.95 / 147 / 100.01 from last month".
- Goal: "Your why and your if-then plan. Read it when motivation dips." - Debt: Laptop $1,200 start, $600 left = $600 paid. - Pricing: Labor $2.50 per unit."""
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
_s=importlib.util.spec_from_file_location('b25',os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch_2026-12-25-images.py'))
b=importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
P={}; IG={}
HAB=(1254,46,1026,776); WHY=(1710,774,1104,606); LAP=(578,850,730,520); CST=(596,680,1262,710)
R=dict(bg='#13264A',ink='#F7F1E3',acc='#E2B85C',l1='End of December?',l2='Take five.',sub='A quick look at your money habits. Never a grade.',img=A+'paycheck/e-reviewrow.png',crop=HAB)
RC=lambda x,y,d: circle(x,y,d,'#E2B85C','#13264A','JUST','5 min','no guilt',rot=10,bigfs=round(d*.3))
P['pin-paycheck-monthly-review']=b.polar(1000,1500,**R,pw=780,py=500,badge=RC(785,430,190),note='what went well? start there.',label='ADHD PAYCHECK PLANNER · SHOP',hfs=108,bary=1372)
IG['ig-paycheck-monthly-review']=b.polar(1080,1350,**R,pw=750,py=430,badge=RC(860,350,180),note='what went well? start there.',label='ADHD PAYCHECK PLANNER · LINK IN BIO',hfs=106,bary=1236)
def env(n,v,c): return f'<div style="display:flex;align-items:center;gap:24px;background:#FBF9EC;border-radius:24px;padding:24px 32px;box-shadow:0 24px 40px -26px rgba(0,0,0,.5)"><i style="flex:none;width:26px;height:26px;border-radius:8px;background:{c}"></i><div style="flex:1;text-align:left"><div style="font-size:36px;font-weight:800;color:#1E3A14;line-height:1.15">{n}</div><div style="font-size:23px;font-weight:600;color:#6B7560">left over last month</div></div><div style="font-size:46px;font-weight:900;color:#2F6B1E;letter-spacing:-.02em">{v}</div></div>'
def mid(W,y,w,gap): return f'<div class="a" style="left:{(W-w)//2}px;width:{w}px;top:{y}px;z-index:6;display:flex;flex-direction:column;gap:{gap}px">'+env('Groceries','+$306.60','#3E6B2A')+env('Eating out','+$101.95','#B0562A')+env('Getting around','+$147.00','#D9A93F')+env('Fun money','+$100.01','#7A5BA6')+'<div style="text-align:center;font-size:21px;font-weight:600;color:#1E3A14;opacity:.75">ADHD Budget Planner · sample data</div></div>'
E_=dict(bg='#CFE39A',ink='#1E3A14',boxbg='#1E3A14',boxfg='#CFE39A',label='ADHD BUDGET PLANNER',l1='Money left over?',l2='It comes along.',sub='What you didn’t spend rolls into next month’s envelope, so it isn’t lost.')
P['pin-budget-rollover']=b.poster(1000,1500,**E_,mid=mid(1000,560,820,28),tip='spent less? January says thanks.',tipy=1245,bary=1372,lfs=100)
IG['ig-budget-rollover']=b.poster(1080,1350,**E_,mid=mid(1080,495,840,20),tip='spent less? January says thanks.',tipy=1130,bary=1236,lfs=98,top=112)
P['pin-goal-read-your-why']=b.editorial(1000,1500,bg='#F1EADF',ink='#1C1C1C',acc='#D23A2E',label='ADHD GOAL PLANNER 2027',l1='Motivation gone?',l2='Read your why.',
  sub='Write down why the goal matters now, while you still care. Read it on a hard day.',img=A+'goal/d-goal-detail.png',crop=WHY,pw=850,px=52,py=640,
  circ=circle(765,465,195,'#D23A2E','#fff','WRITE IT','once','read it often',rot=10,bigfs=60),note='future you will need it.',shoplabel='ADHD GOAL PLANNER 2027 · SHOP',hfs=112,subw=660,bary=1385)
P['pin-debt-look-whats-paid']=b.editorial(1000,1500,bg='#D5EAE5',ink='#27344F',acc='#2F7D74',label='ADHD DEBT PAYOFF TRACKER',l1='Debt feels huge?',l2='Look what’s paid.',
  sub='Each debt shows how much you’ve already paid off, not just what’s left.',img=A+'debt/d-debts.png',crop=LAP,pw=790,px=80,py=610,
  circ=circle(765,500,210,'#27344F','#8CCFC2','ALREADY','$600','paid · sample',rot=10,bigfs=60),note='halfway is worth noticing.',shoplabel='ADHD DEBT PAYOFF TRACKER · SHOP',hfs=112,subw=760,bary=1385)
P['pin-pricing-pay-yourself']=b.polar(1000,1500,bg='#0F2230',ink='#F5F0E6',acc='#E3B65A',l1='Working for free?',l2='Price your time.',sub='Labor is a cost too. Leave it out and you pay for it.',
  img=A+'pricing/d-calculator.png',crop=CST,pw=850,py=575,badge=circle(790,395,190,'#E3B65A','#0F2230','SAMPLE','$2.50','of time each',rot=10,bigfs=50),note='your hour is worth something.',label='ETSY PRICING CALCULATOR · SHOP',hfs=108,bary=1372)
if __name__=='__main__':
    only=sys.argv[1:]
    render({'2026-12-28-'+k:v for k,v in P.items() if not only or k in only},1000,1500)
    render({'2026-12-28-'+k:v for k,v in IG.items() if not only or k in only},1080,1350)
