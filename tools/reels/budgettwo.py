"""'Two people, one budget' — ADHD Budget Planner, New Year's Eve reel. Sample numbers from the live demo, 27 Dec 2026. Sync confirmed by owner 27 Dec."""
import sys
from homekit import *
ACC='#3D6928'; LT='#CFE39A'; APP='ADHD Budget Planner'; bg=dark('#3D6928','#16290F',LT); S={}
def st(*a): return step(*a).replace('sample family','sample data')
S['hook']=hook('Two people.','One budget.','4 easy things to agree on tonight.','new year, same team','no money fights',bg)
S['s1']=st('s1','thing 1 of 4','SAME NUMBER',[[W('Look at the',4.3)],[W('same number.',4.8,'i te')]],'SAFE TO SPEND TODAY',
 '<div class="ap" data-in="5.2" data-k="pop" style="font-size:170px;font-weight:900;letter-spacing:-.05em;color:#3D6928;text-align:center;margin-top:34px;line-height:1" data-n="124.39" data-d="2" data-t="5.2">$0</div>'+f'<div class="pill ap" data-in="6.2" data-k="up" style="background:#EEF5DF;color:#1E3A14">$132.79 a day, $8.40 spent so far</div>',520,'no more “how much is left?”','#EFF4E2',ACC,APP)
def e(t,n,l,o): 
    return f'<div class="br ap" data-in="{t}" data-k="up"><div class="bl"><span>{n}</span><b>${l:,.2f}</b></div><div class="tr"><i data-w="{l/o*100:.0f}" data-t="{t+.2}" style="background:#6FA544"></i></div></div>'
S['s2']=st('s2','thing 2 of 4','ENVELOPES',[[W('Share the',9.3)],[W('envelopes.',9.7,'i te')]],'LEFT THIS MONTH',e(10.1,'Groceries',306.60,450)+e(10.6,'Eating out',101.95,160)+e(11.1,'Fun money',100.01,120),620,'fun money counts too.','#FBF1DF',ACC,APP)
ic=lambda x,c: f'<i class="av" style="background:{c}">{x}</i>'
S['s3']=st('s3','thing 3 of 4','ASK FIRST',[[W('Ask before',14.1)],[W('the big ones.',14.5,'i te')]],'CAN WE AFFORD THIS?',
 r(14.9,ic('🏷️','#FFF0C7'),'Type the price','before you buy')+r(15.4,ic('👀','#DDEBF7'),'See what’s left','today and this month')+r(15.9,ic('🤝','#E2F0D3'),'Decide together','yes, no or wait'),580,'it’s a check, not a permission slip.','#EAF0F8',ACC,APP)
S['s4']=st('s4','thing 4 of 4','WEEKLY',[[W('Check in once',19.1)],[W('a week.',19.5,'i te')]],'RIGHT NOW',
 r(19.9,ic('💳','#F6DDD3'),'Credit card payment','due Monday','$150')+r(20.4,ic('✍️','#FFF0C7'),'Log yesterday','or mark a no-spend day')+r(20.9,ic('📅','#E2F0D3'),'Weekly check-in','about 2 minutes','2 min'),580,'two minutes, then snacks.','#F3ECF6',ACC,APP)
S['res']=st('res','how it works','SYNC',[[W('Two phones.',23.9)],[W('One budget.',24.3,'i te')]],'TO GET STARTED',
 '<div class="gr3 ap" data-in="24.6" data-k="up"><div><b>6</b><small>digits to link</small></div><div><b>0</b><small>accounts</small></div><div><b>0</b><small>bank logins</small></div></div>'+f'<div class="pill ap" data-in="25.6" data-k="pop" style="background:{ACC};color:#fff">Only your devices can read it</div>',500,'one logs it, both see it.','#EFF4E2',ACC,APP)
S['out']=out('Happy new year.','Same team.','budget/v27-today-card.png','ADHD Budget Planner · Today',bg)
html=K.build(SC,S,css(ACC,LT),JSX)
SFX=sfx([6.2,10.1,10.6,11.1,14.9,15.4,15.9,19.9,20.4,20.9],[5.2,24.6],[25.6])
if __name__=='__main__': K.render('budgettwo',html,SFX,DUR,[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
