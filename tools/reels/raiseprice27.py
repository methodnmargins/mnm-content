"""Text-only reel: 'Raising prices for 2027? Do this math first' — Etsy Pricing Calculator sample candle, Etsy (US) fees.
Real price table rows: $19.06 -> fees 2.26, keep 7.00 · $20.95 -> 2.44, 8.71 · $22.84 -> 2.62, 10.42. True cost 9.80.
Our own arithmetic: 100 x 7.00 = 700; 700 / 8.71 = 80.4, so 81 sales (81 x 8.71 = 705.51)."""
import sys
import reelkit as K, debtplan27 as D
W = K.W; head = K.head; A = D.A; row = D.row
assert round(19.06-9.80-2.26,2)==7.00 and round(20.95-9.80-2.44,2)==8.71 and round(22.84-9.80-2.62,2)==10.42
assert 80*8.71 < 700 <= 81*8.71
DK = '#0F2230'; TE = '#0E7F78'; GO = '#E3B65A'; DUR = 33.0
SC = [('hook', 0, 4.0), ('s1', 4.0, 9.0), ('s2', 9.0, 13.8), ('s3', 13.8, 18.6), ('s4', 18.6, 24.0), ('res', 24.0, 28.4), ('out', 28.4, DUR)]
def step(key, lab, chip, hd, cl, body, h, nt, bg, src='Etsy Pricing Calculator · sample candle, Etsy (US) fees'):
    a = dict((k, x) for k, x, y in SC)[key]
    return f'''<div class="bg" style="background:{bg}"></div><div class="dots"></div>{K.top(SC, lab, chip, TE)}
{head(hd)}<div class="card ap" data-in="{a+.9}" data-k="card" style="top:660px;height:{h}px"><div class="cl">{cl}</div>{body}<div class="src">{src}</div></div>
<div class="note ap" data-in="{a+3.0}" data-k="up" style="top:{660+h+70}px;color:{TE}">{nt}</div>'''
def tot(t, lab, v, d=2, col='#14181F'):
    return f'<div class="tot ap" data-in="{t}" data-k="up"><span>{lab}</span><b style="color:{col}" data-n="{v}" data-d="{d}" data-t="{t}">$0</b></div>'
bgd = f'<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D4152,{DK} 70%)"></div><div class="dots" style="opacity:.10"></div><div class="brand" style="color:#D3E3E6">Method <span style="color:{GO}">&amp;</span> Margins</div>'
S = {}
S['hook'] = bgd + f'''<div class="hd" style="color:#fff;top:500px;text-align:center;left:40px;right:40px"><div class="ln">{W('Raising prices',.15)}</div><div class="ln">{W('for 2027?',.6,'i go')}</div></div>
<div class="ap sub1" data-in="1.5" data-k="up" style="top:830px;color:#D3E3E6">4 numbers for Etsy sellers to check.</div>
<div class="yr ap" data-in="2.1" data-k="pop">before you edit a listing<b>do this math</b></div>'''
S['s1'] = step('s1', 'number 1 of 4', 'TRUE COST', [[W('What does one',4.3)],[W('really cost you?',4.8,'i te')]], 'ONE SOY CANDLE',
  row(5.2,'Materials + packaging','and delivery of supplies','$6.10','#C9754F')+row(5.6,'Your time','yes, it counts','$2.50',TE)+row(6.0,'Overhead','rent, power, tools','$1.20','#B28A46')+tot(6.6,'True cost',9.80), 700, 'your time is a cost too.', '#E6F3F1')
S['s2'] = step('s2', 'number 2 of 4', 'WHAT YOU KEEP', [[W('Take the fees out',9.3)],[W('before you smile.',9.8,'i te')]], 'IF YOU SELL IT AT $19.06',
  row(10.2,'Etsy fees','transaction, payment, listing','−$2.26','#C2574A')+row(10.6,'True cost','from number 1','−$9.80','#8A93A6')+tot(11.2,'You keep',7.00,2,TE), 560, '$7 on every candle.', '#FBF1DF')
S['s3'] = step('s3', 'number 3 of 4', 'A SMALL RAISE', [[W('Raise it a little.',14.1)],[W('Look again.',14.6,'i te')]], 'NOW TRY $20.95',
  row(15.0,'Price','up $1.89','$20.95','#B28A46')+row(15.4,'Fees + cost','fees go up a little too','−$12.24','#C2574A')+tot(16.0,'You keep',8.71,2,TE), 560, 'that’s 24% more profit each.', '#E8EEF6')
S['s4'] = step('s4', 'number 4 of 4', 'SALES NEEDED', [[W('What if fewer',18.9)],[W('people buy?',19.4,'i te')]], 'SALES TO MAKE ABOUT $700 PROFIT',
  f'<div class="vs"><div class="ap" data-in="19.8" data-k="up"><small>at $19.06</small><b>100</b><span>sales</span></div><div class="hot ap" data-in="20.5" data-k="pop"><small>at $20.95</small><b>81</b><span>sales</span></div></div>'
  '<div class="ln2 ap" data-in="21.3" data-k="up">You could sell <b>19 fewer</b> and still earn as much.</div>', 640, 'less packing, same profit.', '#EFEDF7', 'Our math: $700 ÷ $8.71 = 80.4, rounded up to 81.')
mx = 10.42
def bar(t, p, v, col): return f'<div class="br"><div class="bl"><span>Sell at {p}</span><b>${v:.2f}</b></div><div class="tr"><i data-w="{v/mx*100:.1f}" data-t="{t}" style="background:{col}"></i></div></div>'
S['res'] = f'''<div class="bg" style="background:#E9F3F1"></div><div class="dots"></div>{K.top(SC, 'side by side', 'SAMPLE', TE)}
{head([[W('Same candle.',24.3)],[W('Your choice.',24.7,'i te')]])}
<div class="card ap" data-in="24.8" data-k="card" style="top:660px;height:640px"><div class="cl">PROFIT ON EACH ONE</div>{bar(25.0,'$19.06',7.00,'#9DB3B8')}{bar(25.4,'$20.95',8.71,TE)}{bar(25.8,'$22.84',10.42,GO)}
<div class="src">Etsy Pricing Calculator · sample candle, Etsy (US) fees</div></div>
<div class="note ap" data-in="26.6" data-k="up" style="top:1370px;color:{TE}">test it on one listing first.</div>'''
S['out'] = bgd + f'''<div class="hd" style="color:#fff;top:280px;text-align:center;left:40px;right:40px"><div class="ln">{W('Know the number.',28.7)}</div><div class="ln">{W('Then raise it.',29.2,'i go')}</div></div>
<div class="shot ap" data-in="29.6" data-k="card" style="top:680px"><img src="file://{A}pricing/e-table.png"><span>Etsy Pricing Calculator · price table</span></div>
<div class="obar ap" data-in="30.8" data-k="pop" style="top:1300px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = D.CSS.replace(D.TE, TE) + f'''
.go{{color:{GO}}}
.vs{{display:flex;gap:26px;margin-top:30px}}.vs>div{{flex:1;background:#F1F2F5;border-radius:28px;padding:28px 0;text-align:center}}.vs small{{display:block;font-size:30px;font-weight:700;color:#5C626C}}.vs b{{display:block;font-size:130px;font-weight:900;letter-spacing:-.05em;line-height:1.05;color:#14181F}}.vs span{{font-size:30px;font-weight:700;color:#5C626C}}
.vs .hot{{background:{DK}}}.vs .hot b{{color:{GO}}}.vs .hot small,.vs .hot span{{color:#D3E3E6}}
.ln2{{font-size:35px;font-weight:600;color:#3D434D;margin-top:34px;line-height:1.35}}.ln2 b{{color:{TE};font-weight:900}}
'''
SFX = [['airy',0.1,-8],['bubble',2.1,-9],
 ['swoosh',3.85,-7],['slide',4.9,-6],['bubble',5.2,-11],['bubble',5.6,-11],['bubble',6.0,-11],['pop',6.6,-10],
 ['swoosh',8.85,-7],['slide',9.9,-6],['bubble',10.2,-11],['bubble',10.6,-11],['pop',11.2,-10],
 ['swoosh',13.65,-7],['slide',14.7,-6],['bubble',15.0,-11],['bubble',15.4,-11],['pop',16.0,-10],
 ['swoosh',18.45,-7],['slide',19.5,-6],['bubble',19.8,-11],['pop',20.5,-9],
 ['swoosh',23.85,-7],['slide',24.8,-6],['bubble',25.4,-11],['chime',25.8,-8],
 ['swoosh',28.25,-7],['slide',29.6,-6],['confirm',30.8,-7],['music',0,-21]]
html = K.build(SC, S, CSS, D.JSX)
if __name__ == '__main__':
    K.render('raiseprice27', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
