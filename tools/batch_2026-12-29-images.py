"""29 + 30 Dec — first images for the Family Meal Planner and Family Cleaning App. Screens captured 27 Dec from the free demos (meal./clean.methodnmargins.com/demo), sample family Mia, Sam, Leo.
Facts used: tonight's dinner + who cooks + what to take out; 5 of 7 dinners planned, open nights are fine; one shared grocery list; turns move on by themselves; 5-minute timer; Fair share by minutes (31/27/23)."""
import sys,os,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
_s=importlib.util.spec_from_file_location('b25',os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch_2026-12-25-images.py'))
b=importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
P={}; IG={}
RED='#9A2A23'; GRN='#2E6B3C'; PCH='#FFE1C2'; MAG='#A32A5D'; BL='#FFDAE6'
def duo(k,fn,pin,ig,**c):
    P['pin-'+k]=fn(1000,1500,**{**c,**pin}); IG['ig-'+k]=fn(1080,1350,**{**c,**ig})
ML='FAMILY MEAL PLANNER'; CL='FAMILY CLEANING APP'
# MEAL
duo('meal-whats-for-dinner',b.polar,
 dict(pw=780,py=500,badge=circle(790,430,190,GRN,'#fff','ONE PLAN','Tonight','for everyone',rot=10,bigfs=48),label=ML+' · SHOP',hfs=108,bary=1372),
 dict(pw=750,py=450,badge=circle(865,375,175,GRN,'#fff','ONE PLAN','Tonight','for everyone',rot=10,bigfs=46),label=ML+' · LINK IN BIO',hfs=106,bary=1236),
 bg='#FBEBDC',ink='#2A1210',acc=RED,l1='What’s for dinner?',l2='Everyone knows.',sub='See the meal, who’s cooking, and what to take out.',img=A+'meal/tonight.png',crop=(30,20,1072,710),note='nobody has to ask twice.')
duo('meal-plan-five',b.editorial,
 dict(crop=(26,18,982,1124),pw=570,px=190,py=560,circ=circle(745,490,190,PCH,RED,'PLANNED','5 of 7','is plenty',rot=10,bigfs=54),shoplabel=ML+' · SHOP',hfs=112,subw=800,bary=1385),
 dict(pw=590,px=220,py=488,circ=circle(805,425,185,PCH,RED,'PLANNED','5 of 7','is plenty',rot=10,bigfs=52),shoplabel=ML+' · LINK IN BIO',hfs=106,subw=900,bary=1236),
 bg=RED,ink='#FFF4E8',acc=PCH,label=ML,l1='Plan five dinners.',l2='Leave two open.',sub='You don’t have to fill every night. Leftovers count too.',img=A+'meal/week.png',crop=(26,18,982,960),note='takeout nights are allowed.')
P['pin-meal-shared-list']=b.polar(1000,1500,bg='#E1EFE0',ink='#12301B',acc=GRN,l1='Forgot the milk?',l2='Share one list.',sub='Everyone adds to the same grocery list, from their own phone.',
 img=A+'meal/groceries.png',crop=(26,172,986,980),pw=660,py=500,badge=circle(795,415,185,RED,'#fff','ONE','list','for everyone',rot=10,bigfs=62),note='add it when you think of it.',label=ML+' · SHOP',hfs=112,bary=1372)
# CLEAN
duo('clean-whose-turn',b.polar,
 dict(pw=780,py=500,badge=circle(790,430,190,'#2F9A74','#fff','NEXT UP','Sam','turns move on',rot=10,bigfs=64),label=CL+' · SHOP',hfs=114,bary=1372),
 dict(pw=750,py=450,badge=circle(865,375,175,'#2F9A74','#fff','NEXT UP','Sam','turns move on',rot=10,bigfs=60),label=CL+' · LINK IN BIO',hfs=110,bary=1236),
 bg='#FBE4EC',ink='#33101F',acc=MAG,l1='Whose turn is it?',l2='Just look.',sub='Every chore shows whose turn it is, and who’s next.',img=A+'clean/today.png',crop=(30,20,1070,702),note='the app says it, so you don’t have to.')
duo('clean-fair-share',b.editorial,
 dict(pw=860,px=48,py=640,circ=circle(765,500,200,BL,MAG,'COUNTED BY','minutes','not guesses',rot=10,bigfs=46),shoplabel=CL+' · SHOP',hfs=112,subw=640,bary=1385),
 dict(pw=880,px=76,py=560,circ=circle(835,425,195,BL,MAG,'COUNTED BY','minutes','not guesses',rot=10,bigfs=45),shoplabel=CL+' · LINK IN BIO',hfs=110,subw=730,bary=1236),
 bg='#6E1B40',ink='#FFF1F6',acc=BL,label=CL,l1='Who does more?',l2='Now you can see.',sub='Fair share adds up everyone’s chores by minutes, for the last 7 days.',img=A+'clean/fair-share.png',crop=(40,28,1352,772),note='a calmer way to talk about it.')
P['pin-clean-five-minutes']=b.editorial(1000,1500,bg='#DDF1E8',ink='#14352A',acc=MAG,label=CL,l1='Chores feel huge?',l2='Start with five.',sub='Set a 5-minute timer and begin. Getting started is the hard part.',
 img=A+'clean/today.png',crop=(30,20,1070,560),pw=850,px=52,py=640,circ=circle(760,500,205,MAG,'#fff','JUST','5 min','then decide',rot=10,bigfs=60),note='stop after five if you want.',shoplabel=CL+' · SHOP',hfs=112,subw=660,bary=1385)
D={'meal-whats':'29','clean-whose':'29','meal-shared':'29','meal-plan':'30','clean-fair':'30','clean-five':'30'}
def nm(k): return f"2026-12-{next(v for q,v in D.items() if q in k)}-{k}"
if __name__=='__main__':
    only=sys.argv[1:]
    render({nm(k):v for k,v in P.items() if not only or k in only},1000,1500)
    render({nm(k):v for k,v in IG.items() if not only or k in only},1080,1350)
