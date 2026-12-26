"""Text-only reel: 'Start 2027 with a debt plan' — ADHD Debt Payoff Tracker sample data (Maya).
8 open debts, $46,996.17. Snowball order: Laptop $600 (Dec 2026), Dental bill $650 (Jan 2027), Store card $1,262.50 (Feb 2027).
Budget $1,850 = $1,186.83 minimums + $663.17 extra. Plan: Dec 2028; minimums only: Oct 2039; $11,667.52 saved vs minimums
(the sample plan includes a change to $2,000 a month from March 2027, stated on screen)."""
import sys, os
import reelkit as K
W = K.W; head = K.head
A = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../assets')) + '/'
SL = '#27344F'; TE = '#2F7D74'; LT = '#8CCFC2'
DUR = 33.0
SC = [('hook', 0, 4.0), ('s1', 4.0, 9.0), ('s2', 9.0, 14.0), ('s3', 14.0, 18.8), ('s4', 18.8, 23.2), ('res', 23.2, 28.4), ('out', 28.4, DUR)]
def row(t, lab, sub, val, col, cls=''):
    return f'<div class="dr ap {cls}" data-in="{t:.2f}" data-k="up"><i style="background:{col}"></i><div><b>{lab}</b><small>{sub}</small></div><em>{val}</em></div>'
def step(key, lab, chip, hd, cl, body, h, nt, bg):
    a = dict((k, x) for k, x, y in SC)[key]
    return f'''<div class="bg" style="background:{bg}"></div><div class="dots"></div>{K.top(SC, lab, chip, TE)}
{head(hd)}<div class="card ap" data-in="{a+.9}" data-k="card" style="top:660px;height:{h}px"><div class="cl">{cl}</div>{body}
<div class="src">ADHD Debt Payoff Tracker · sample data</div></div>
<div class="note ap" data-in="{a+3.0}" data-k="up" style="top:{660+h+70}px;color:{TE}">{nt}</div>'''
C1, C2, C3 = '#C9754F', '#6E8244', '#B28A46'
S = {}
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#3B4C72,{SL} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#D5DCEA">Method <span style="color:{LT}">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:500px;text-align:center;left:40px;right:40px"><div class="ln">{W('Start 2027',.15)}</div><div class="ln">{W('with a debt plan.',.6,'i lt')}</div></div>
<div class="ap sub1" data-in="1.6" data-k="up" style="top:830px;color:#D5DCEA">4 calm steps for ADHD brains.</div>
<div class="yr ap" data-in="2.2" data-k="pop">no shame, just<b>a next step</b></div>'''
S['s1'] = step('s1', 'step 1 of 4', 'LIST IT', [[W('Put every debt',4.3)],[W('in one place.',4.8,'i te')]], 'MY DEBTS · 8 OPEN',
  row(5.2,'Laptop','buy now, pay later','$600',C1)+row(5.5,'Dental bill','medical bill','$650',C2)+row(5.8,'Store card','credit card','$1,262.50',C3)
  +f'<div class="tot ap" data-in="6.4" data-k="up"><span>+ 5 more. Total owed</span><b data-n="46996.17" data-d="2" data-t="6.4">$0</b></div>', 700, 'out of your head, onto a list.', '#E8EEF6')
S['s2'] = step('s2', 'step 2 of 4', 'PICK AN ORDER', [[W('Pick one order.',9.3)],[W('Then stick to it.',9.8,'i te')]], 'SNOWBALL · SMALLEST FIRST',
  row(10.2,'Laptop','1st','gone Dec 2026',C1,'g')+row(10.7,'Dental bill','2nd','gone Jan 2027',C2,'g')+row(11.2,'Store card','3rd','gone Feb 2027',C3,'g'), 560, 'quick wins keep you going.', '#FBF0E6')
S['s3'] = step('s3', 'step 3 of 4', 'ONE NUMBER', [[W('Set one budget',14.3)],[W('for all of it.',14.8,'i te')]], 'MONTHLY DEBT BUDGET',
  row(15.2,'Minimums','every debt gets its own','$1,186.83','#8A93A6')+row(15.6,'Extra','all to the first debt','$663.17',TE)
  +f'<div class="tot ap" data-in="16.2" data-k="up"><span>One number a month</span><b data-n="1850" data-d="0" data-t="16.2">$0</b></div>', 550, 'paid one off? roll it on.', '#E6F3F0')
S['s4'] = step('s4', 'step 4 of 4', 'NEXT STEP', [[W('Each day, just do',19.1)],[W('the next one.',19.6,'i te')]], 'WHAT SHOULD I DO RIGHT NOW?',
  f'<div class="now ap" data-in="20.0" data-k="pop"><b>Student loan is due tomorrow</b><small>Pay $245, then log it. About a minute.</small><span>Mark paid</span></div>'
  +row(20.8,'Laptop','due in 4 days','later',C1,'dim')+row(21.1,'Car loan','due in 7 days','later','#5D7FA8','dim'), 720, 'one at a time is plenty.', '#EFEDF7')
S['res'] = f'''<div class="bg" style="background:#EAF2F0"></div><div class="dots"></div>{K.top(SC, 'what a plan changes', 'SAMPLE', TE)}
{head([[W('Same debts.',23.5)],[W('Years sooner.',23.9,'i te')]])}
<div class="card ap" data-in="24.1" data-k="card" style="top:660px;height:640px"><div class="cl">DEBT-FREE DATE</div>
<div class="br"><div class="bl"><span>Minimums only</span><b>Oct 2039</b></div><div class="tr"><i data-w="100" data-t="24.5" style="background:#C2574A"></i></div></div>
<div class="br"><div class="bl"><span>With the plan</span><b>Dec 2028</b></div><div class="tr"><i data-w="16" data-t="25.1" style="background:{TE}"></i></div></div>
<div class="tot ap" data-in="25.8" data-k="up"><span>Saved vs minimums</span><b style="color:{TE}" data-n="11667.52" data-d="2" data-t="25.8">$0</b></div>
<div class="src">Sample data. $1,850 a month, then $2,000 from March 2027.</div></div>
<div class="note ap" data-in="26.6" data-k="up" style="top:1370px;color:{TE}">10 years 10 months sooner.</div>'''
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#3B4C72,{SL} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#D5DCEA">Method <span style="color:{LT}">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:280px;text-align:center;left:40px;right:40px"><div class="ln">{W('One plan.',28.7)}</div><div class="ln">{W('One next step.',29.2,'i lt')}</div></div>
<div class="shot ap" data-in="29.6" data-k="card" style="top:680px"><img src="file://{A}debt/e-plan.png"><span>ADHD Debt Payoff Tracker · Payoff plan</span></div>
<div class="obar ap" data-in="30.8" data-k="pop" style="top:1300px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = K.BASECSS + f'''
.te{{color:{TE}}}.lt{{color:{LT}}}
.yr{{position:absolute;left:0;right:0;margin:auto;top:980px;width:620px;text-align:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.2);border-radius:34px;padding:26px 0 32px;color:#D5DCEA;font-size:34px;font-weight:700}}
.yr b{{display:block;color:#fff;font-family:D;font-style:italic;font-weight:400;font-size:96px;line-height:1.1}}
.dr{{display:flex;gap:22px;align-items:center;padding:22px 0;border-bottom:2px solid #EFE8DC}}.dr i{{width:22px;height:22px;border-radius:50%;flex:none;display:block}}
.dr div{{flex:1}}.dr b{{display:block;font-size:40px;font-weight:800;color:#14181F;line-height:1.2}}.dr small{{display:block;font-size:25px;font-weight:600;color:#7A808B}}
.dr em{{font-style:normal;font-size:44px;font-weight:900;color:#14181F}}.dr.g em{{font-size:36px;color:{TE}}}.dr.dim b,.dr.dim em{{color:#8A8F98}}.dr.dim em{{font-size:30px;font-weight:700}}
.tot{{display:flex;justify-content:space-between;align-items:baseline;padding-top:30px;font-size:33px;font-weight:700;color:#5C626C}}.tot b{{font-size:74px;font-weight:900;letter-spacing:-.04em;color:#14181F}}
.now{{background:{SL};border-radius:28px;padding:32px 34px;margin:22px 0 10px;color:#fff}}.now b{{display:block;font-size:42px;font-weight:800;line-height:1.2}}.now small{{display:block;font-size:28px;font-weight:600;color:#C7D0E2;margin:8px 0 20px}}.now span{{display:inline-block;background:{LT};color:{SL};font-size:30px;font-weight:800;border-radius:16px;padding:12px 28px}}
.obar b{{font-size:42px;letter-spacing:-.02em}}
.br{{margin-top:30px}}.bl{{display:flex;justify-content:space-between;align-items:baseline;font-size:34px;font-weight:700;color:#5C626C}}.bl b{{font-size:54px;font-weight:900;color:#14181F}}
.tr{{height:34px;border-radius:17px;background:#E9EBF0;margin-top:12px;overflow:hidden}}.tr i{{display:block;height:100%;border-radius:17px;width:0}}
'''
JSX = r'''
 for(const e of $$('[data-n]')){ const v=+e.dataset.n, t0=+e.dataset.t, d=+e.dataset.d; e.textContent='$'+(v*eo(cl((t-t0)/.9))).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d}); }
 for(const e of $$('[data-w]')){ e.style.width=(+e.dataset.w*eo(cl((t-(+e.dataset.t))/.9)))+'%'; }
'''
SFX = [['airy', 0.1, -8], ['bubble', 2.2, -9],
 ['swoosh', 3.85, -7], ['slide', 4.9, -6], ['bubble', 5.2, -11], ['bubble', 5.5, -11], ['bubble', 5.8, -11], ['pop', 6.4, -10],
 ['swoosh', 8.85, -7], ['slide', 9.9, -6], ['bubble', 10.2, -11], ['bubble', 10.7, -11], ['bubble', 11.2, -11], ['pop', 12.0, -10],
 ['swoosh', 13.85, -7], ['slide', 14.9, -6], ['bubble', 15.2, -11], ['bubble', 15.6, -11], ['pop', 16.2, -10],
 ['swoosh', 18.65, -7], ['slide', 19.7, -6], ['pop', 20.0, -9], ['bubble', 20.8, -11], ['bubble', 21.1, -11],
 ['swoosh', 23.05, -7], ['slide', 24.1, -6], ['bubble', 25.1, -11], ['chime', 25.8, -8],
 ['swoosh', 28.25, -7], ['slide', 29.6, -6], ['confirm', 30.8, -7], ['music', 0, -21]]
html = K.build(SC, S, CSS, JSX)
if __name__ == '__main__':
    K.render('debtplan27', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
