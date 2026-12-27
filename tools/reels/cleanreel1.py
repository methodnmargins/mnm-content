"""'Whose turn is it?' — Family Cleaning App, first reel. All from the live demo's sample home (captured 27 Dec 2026): 31+27+23 = 81 min, 15 chores, 4 rooms."""
import sys
from homekit import *
ACC='#A32A5D'; LT='#FFC9DC'; APP='Family Cleaning App'; bg=dark('#B8386E','#5A1434',LT); S={}
assert 31+27+23==81 and 6+5+4==15
S['hook']=hook('Whose turn','is it?','4 ways to share chores without the argument.','stop asking,','just look',bg)
S['s1']=step('s1','way 1 of 4','TAKE TURNS',[[W('Let the turns',4.3)],[W('move along.',4.8,'i te')]],'DO THE DISHES',
 '<div class="flow ap" data-in="5.3" data-k="up">'+av('Mia')+'<span>→</span>'+av('Sam')+'</div><div class="fl2 ap" data-in="5.8" data-k="up"><div>Mia<small>today</small></div><div>Sam<small>next</small></div></div>'+f'<div class="pill ap" data-in="6.6" data-k="pop" style="background:{LT};color:#5A1434">Mark it done, it moves on</div>',620,'nobody has to be the boss.','#FCEBF1',ACC,APP)
S['s2']=step('s2','way 2 of 4','START SMALL',[[W('Start with just',9.3)],[W('five minutes.',9.7,'i te')]],'5-MINUTE TIMER',
 '<div class="tm ap" data-in="10.0" data-k="pop"><span data-cd="10.6">5:00</span></div>'+f'<div class="pill ap" data-in="10.8" data-k="up" style="background:#F6F1EE;color:#14181F">Tip: glasses first, greasy pans last</div>',540,'starting is the hard part.','#E4F3EC',ACC,APP)
S['s3']=step('s3','way 3 of 4','NO GUILT',[[W('Still not done?',14.1)],[W('Open to anyone.',14.6,'i te')]],'AFTER 2 DAYS · ANYONE',
 r(14.9,'<i class="av" style="background:#DDEBF7">🧺</i>','Start one load','laundry','5 min')+r(15.3,'<i class="av" style="background:#FFF0C7">🪟</i>','Open the windows','whole home','1 min')+r(15.7,'<i class="av" style="background:#E6DCFA">🛏️</i>','Make the bed','bedroom','2 min'),580,'whoever gets there first.','#EAF0F8',ACC,APP)
def sh(t,n,m,c): return f'<div class="br ap" data-in="{t}" data-k="up"><div class="bl"><span>{n} · {c} chores</span><b>{m} min</b></div><div class="tr"><i data-w="{m/31*100:.0f}" data-t="{t+.2}" style="background:#2F9A74"></i></div></div>'
S['s4']=step('s4','way 4 of 4','FAIR SHARE',[[W('Count minutes,',19.1)],[W('not arguments.',19.5,'i te')]],'THE LAST 7 DAYS',sh(19.9,'Mia',31,6)+sh(20.4,'Sam',27,5)+sh(20.9,'Leo',23,4),620,'a calmer way to talk about it.','#FBF1DF',ACC,APP)
S['res']=step('res','one week later','TEAMWORK',[[W('Look what you',23.9)],[W('all did.',24.3,'i te')]],'THIS WEEK, TOGETHER',
 '<div class="gr3 ap" data-in="24.6" data-k="up"><div><b>15</b><small>chores</small></div><div><b>81</b><small>minutes</small></div><div><b>4</b><small>rooms</small></div></div>'+f'<div class="pill ap" data-in="25.6" data-k="pop" style="background:{ACC};color:#fff">On everyone’s phone</div>',500,'done is better than perfect.','#F3ECF6',ACC,APP)
S['out']=out('Whose turn?','Everyone knows.','clean/today-top.png','Family Cleaning App · Today',bg)
html=K.build(SC,S,css(ACC,LT),JSX)
SFX=sfx([5.3,5.8,10.8,14.9,15.3,15.7,19.9,20.4,20.9],[6.6,10.0,24.6],[25.6])
if __name__=='__main__': K.render('cleanreel1',html,SFX,DUR,[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
