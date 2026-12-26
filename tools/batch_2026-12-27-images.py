"""Sunday 27 Dec — 2 IG(+pin) images (Paycheck, Goal) and 3 Pinterest-only pins (Debt, Budget, Pricing). All numbers from real app sample screens.
- Paycheck net worth: own 17,640 - owe 6,530 = 11,110. - Goal money card: $860 of $2,000, on pace for April.
- Debt card utilization 45% ($7,347 of $16,500), app text "under 30% is best". - Budget: 7 looks, light/dark/follow device.
- Pricing "Start with a batch total": 117.60 / 12 = 9.80."""
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
_s=importlib.util.spec_from_file_location('b25',os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch_2026-12-25-images.py'))
b=importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
P={}; IG={}
NW=(1788,748,1028,556); PACE=(754,6,730,726); UT=(2272,398,544,310); LOOK=(16,12,1112,698); BAT=(552,4840,1104,878)
# 1 PAYCHECK — editorial on cream/navy
N=dict(bg='#F6EFDF',ink='#13264A',acc='#A06A12',label='ADHD PAYCHECK PLANNER',l1='Own minus owe.',l2='That’s your number.',
  sub='Write your net worth down once before 2027. Next month, you’ll see which way it moved.',img=A+'paycheck/d-worth.png',crop=NW)
NC=lambda x,y,d: circle(x,y,d,'#13264A','#E2B85C','YOUR','start','not a grade',rot=10,bigfs=round(d*.29))
P['pin-paycheck-net-worth']=b.editorial(1000,1500,**N,pw=850,px=52,py=650,circ=NC(745,500,205),note='the trend matters more than the number.',shoplabel='ADHD PAYCHECK PLANNER · SHOP',hfs=100,subw=860,bary=1385)
IG['ig-paycheck-net-worth']=b.editorial(1080,1350,**N,pw=880,px=76,py=560,circ=NC(830,440,195),note='the trend matters more than the number.',shoplabel='ADHD PAYCHECK PLANNER · LINK IN BIO',hfs=108,subw=760,bary=1236)
# 2 GOAL — polaroid on soft blue
G=dict(bg='#DDE6FA',ink='#1C1C1C',acc='#2456E0',l1='Saving for 2027?',l2='See your finish.',
  sub='Add money when you can. The planner shows the month you’re on pace to finish.',img=A+'goal/e-today-cards.png',crop=PACE)
GC=lambda x,y,d: circle(x,y,d,'#2456E0','#fff','ON PACE','April','sample',rot=10,bigfs=round(d*.3))
P['pin-goal-on-pace']=b.polar(1000,1500,**G,pw=670,py=500,badge=GC(780,440,195),note='$25 is a real step.',label='ADHD GOAL PLANNER 2027 · SHOP',hfs=112,bary=1372)
IG['ig-goal-on-pace']=b.polar(1080,1350,**G,pw=600,py=440,badge=GC(810,400,185),note='$25 is a real step.',label='ADHD GOAL PLANNER 2027 · LINK IN BIO',hfs=106,bary=1236)
# 3 DEBT — polaroid on slate
P['pin-debt-card-percent']=b.polar(1000,1500,bg='#27344F',ink='#F3F1EA',acc='#8CCFC2',l1='Card half full?',l2='Know your percent.',
  sub='What you owe on cards, divided by your limits.',img=A+'debt/d-debts.png',crop=UT,pw=800,py=540,
  badge=circle(780,470,195,'#8CCFC2','#27344F','AIM FOR','30%','or less',rot=10,bigfs=62)+chips(['See it at a glance','No bank login','Works offline'],1215,'#8CCFC2','#27344F',fs=25),note='paying a card down lowers it.',label='ADHD DEBT PAYOFF TRACKER · SHOP',hfs=104,bary=1372)
# 4 BUDGET — polaroid on green
P['pin-budget-pick-a-look']=b.polar(1000,1500,bg='#1E3A14',ink='#F6F0DC',acc='#CFE39A',l1='Boring budget?',l2='Pick your colors.',
  sub='If you like looking at it, you’re more likely to open it.',img=A+'budget/e-look.png',crop=LOOK,pw=840,py=520,
  badge=circle(800,405,180,'#CFE39A','#1E3A14','CHOOSE','7','looks',rot=10,bigfs=92),note='light, dark, or match your device.',label='ADHD BUDGET PLANNER · SHOP',hfs=112,bary=1372)
# 5 PRICING — editorial on gold
P['pin-pricing-batch-cost']=b.editorial(1000,1500,bg='#F2CF7E',ink='#0F2230',acc='#0E6E68',label='ETSY PRICING CALCULATOR',l1='Made a batch?',l2='Price just one.',
  sub='Type what the whole batch cost and how many you can sell. You get the cost of one.',img=A+'pricing/d-calculator.png',crop=BAT,pw=740,px=100,py=590,
  circ=circle(770,515,205,'#0F2230','#F2CF7E','SAMPLE','$9.80','each',rot=10,bigfs=54),note='then add fees and profit.',shoplabel='SHOP ON ETSY',hfs=118,subw=860,bary=1385)
if __name__=='__main__':
    only=sys.argv[1:]
    render({'2026-12-27-'+k:v for k,v in P.items() if not only or k in only},1000,1500)
    render({'2026-12-27-'+k:v for k,v in IG.items() if not only or k in only},1080,1350)
