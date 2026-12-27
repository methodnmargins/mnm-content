"""'What's for dinner?' — Family Meal Planner, first reel. All from the live demo's sample family (captured 27 Dec 2026)."""
import sys
from homekit import *
ACC='#A02C25'; LT='#FFD9B0'; APP='Family Meal Planner'; bg=dark('#B23A31','#6B1712',LT); S={}
S['hook']=hook('What’s for','dinner? Again?','4 ways to stop asking every night.','decide it once','then relax',bg)
S['s1']=step('s1','way 1 of 4','PLAN AHEAD',[[W('Plan a few nights,',4.3)],[W('not all of them.',4.8,'i te')]],'THIS WEEK',
 r(5.2,day('Mon',28),'Spaghetti','35 min')+r(5.6,day('Tue',29),'Homemade pizza','30 min')+r(6.0,day('Wed',30),'Leftovers','yes, that counts')+r(6.4,day('Thu',31),'Still open','decide later',''),700,'5 of 7 is plenty.','#FBEEDF',ACC,APP)
S['s2']=step('s2','way 2 of 4','TAKE TURNS',[[W('Take turns',9.3)],[W('cooking.',9.7,'i te')]],'TONIGHT · CHICKEN TACOS',
 r(10.1,av('Sam'),'Sam is cooking','25 minutes','tonight')+r(10.6,av('Mia'),'Mia is next','spaghetti','tomorrow')+r(11.1,'<i class="av" style="background:#DDEBF7">❄️</i>','Take out: chicken','so it’s ready in time',''),600,'no more “I thought you were.”','#E6F1E6',ACC,APP)
S['s3']=step('s3','way 3 of 4','ONE LIST',[[W('Share one',14.1)],[W('grocery list.',14.5,'i te')]],'GROCERIES · EVERYONE’S PHONE',
 r(14.9,av('Mia'),'Lettuce','for chicken tacos','2 cups')+r(15.3,av('Mia'),'Tortillas','for chicken tacos','8')+r(15.7,av('Sam'),'Milk','the big one','2')+r(16.3,av('Leo'),'Yogurt','strawberry','added'),700,'add it when you think of it.','#EAF0F8',ACC,APP)
S['s4']=step('s4','way 4 of 4','WISHES',[[W('Let everyone',19.1)],[W('make a wish.',19.5,'i te')]],'DINNER WISHES',
 r(20.0,av('Leo'),'Pancakes for dinner','tap to pick a night','')+r(20.5,av('Sam'),'Grandma’s lasagna','tap to pick a night','')+f'<div class="pill ap" data-in="21.2" data-k="pop" style="background:{LT};color:#5A130E">Put it on an open night</div>',540,'fewer complaints at the table.','#FBF1DF',ACC,APP)
S['res']=step('res','how it works','TOGETHER',[[W('Two phones.',23.9)],[W('One plan.',24.3,'i te')]],'TO GET STARTED',
 '<div class="gr3 ap" data-in="24.6" data-k="up"><div><b>6</b><small>digits to link</small></div><div><b>0</b><small>accounts</small></div><div><b>1</b><small>payment</small></div></div>'+f'<div class="pill ap" data-in="25.6" data-k="pop" style="background:{ACC};color:#fff">Works offline too</div>',500,'one of you adds it, both see it.','#F3ECF6',ACC,APP)
S['out']=out('Dinner’s sorted.','Everyone knows.','meal/tonight-top.png','Family Meal Planner · Tonight',bg)
html=K.build(SC,S,css(ACC,LT),JSX)
SFX=sfx([5.2,5.6,6.0,6.4,10.1,10.6,11.1,14.9,15.3,15.7,20.0,20.5],[16.3,21.2,24.6],[25.6])
if __name__=='__main__': K.render('mealreel1',html,SFX,DUR,[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
