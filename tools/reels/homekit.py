"""Shared pieces for the home-app reels (Family Meal Planner, Family Cleaning App). Text-only, 33 s."""
import os, reelkit as K, debtplan27 as D
W=K.W; head=K.head; DUR=33.0
A=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets'))+'/'
SC=[('hook',0,4.0),('s1',4.0,9.0),('s2',9.0,13.8),('s3',13.8,18.8),('s4',18.8,23.6),('res',23.6,28.4),('out',28.4,DUR)]
AT={k:a for k,a,_ in SC}
AV={'Mia':('🐰','#FFC2DA'),'Sam':('🐻','#C6E9CF'),'Leo':('🦊','#FFE08A')}
def av(n): e,c=AV[n]; return f'<i class="av" style="background:{c}">{e}</i>'
def r(t,left,lab,sub,val='',cls=''): return f'<div class="dr hr ap {cls}" data-in="{t:.2f}" data-k="up">{left}<div><b>{lab}</b><small>{sub}</small></div><em>{val}</em></div>'
def day(d,n): return f'<i class="dy">{d}<u>{n}</u></i>'
def step(k,lab,chip,hd,cl,body,h,nt,bg,acc,app):
    a=AT[k]
    return f'''<div class="bg" style="background:{bg}"></div><div class="dots"></div>{K.top(SC,lab,chip,acc)}{head(hd)}
<div class="card ap" data-in="{a+.9}" data-k="card" style="top:660px;height:{h}px"><div class="cl">{cl}</div>{body}<div class="src">{app} · sample family</div></div>
<div class="note ap" data-in="{a+3.0}" data-k="up" style="top:{660+h+70}px;color:{acc}">{nt}</div>'''
def dark(c1,c2,amp): return f'<div class="bg" style="background:radial-gradient(circle at 50% 30%,{c1},{c2} 70%)"></div><div class="dots" style="opacity:.10"></div><div class="brand" style="color:#fff">Method <span style="color:{amp}">&amp;</span> Margins</div>'
def hook(l1,l2,sub,s1,s2,bg): return bg+f'''<div class="hd" style="color:#fff;top:500px;text-align:center;left:40px;right:40px"><div class="ln">{W(l1,.15)}</div><div class="ln">{W(l2,.6,'i lt')}</div></div>
<div class="ap sub1" data-in="1.5" data-k="up" style="top:830px;color:#fff">{sub}</div><div class="yr ap" data-in="2.1" data-k="pop">{s1}<b>{s2}</b></div>'''
def out(l1,l2,img,cap,bg): return bg+f'''<div class="hd" style="color:#fff;top:240px;text-align:center;left:40px;right:40px"><div class="ln">{W(l1,28.7)}</div><div class="ln">{W(l2,29.2,'i lt')}</div></div>
<div class="shot ap" data-in="29.6" data-k="card" style="top:580px;left:90px;right:90px"><img src="file://{A}{img}"><span>{cap}</span></div>
<div class="obar ap" data-in="30.8" data-k="pop" style="top:1330px"><div><small>FREE DEMO · LINK IN BIO</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
def css(acc,lt): return D.CSS.replace(D.TE,acc).replace(D.LT,lt)+'''
.av{width:76px!important;height:76px!important;border-radius:50%;display:flex!important;align-items:center;justify-content:center;font-size:46px;font-style:normal;font-family:"Noto Color Emoji"}
.dy{width:92px!important;height:92px!important;border-radius:22px!important;background:'''+acc+''';color:#fff;display:flex!important;flex-direction:column;align-items:center;justify-content:center;font-style:normal;font-weight:700;font-size:24px;line-height:1.1}.dy u{text-decoration:none;font-size:38px;font-weight:900}
.hr em{font-size:32px;color:'''+acc+'''}.hr{padding:18px 0}
.tm{display:flex;justify-content:center;align-items:baseline;margin:36px 0 10px;font-size:220px;font-weight:900;letter-spacing:-.05em;color:'''+acc+''';line-height:1}
.pill{display:block;text-align:center;border-radius:24px;padding:24px;font-size:36px;font-weight:800;margin-top:26px}
.flow{display:flex;align-items:center;justify-content:center;gap:34px;margin:44px 0 10px}.flow .av{width:170px!important;height:170px!important;font-size:104px}.flow span{font-size:76px;font-weight:900;color:'''+acc+'''}.fl2{display:flex;justify-content:center;gap:215px;font-size:34px;font-weight:800;color:#14181F;text-align:center}.fl2 small{display:block;font-size:26px;font-weight:600;color:#7A808B}
.gr3{display:flex;gap:22px;margin-top:30px}.gr3 div{flex:1;background:#F6F1EE;border-radius:26px;padding:30px 0;text-align:center}.gr3 b{display:block;font-size:96px;font-weight:900;line-height:1;letter-spacing:-.04em;color:'''+acc+'''}.gr3 small{font-size:28px;font-weight:700;color:#5C626C}
'''
JSX=D.JSX+r'''
 for(const e of $$('[data-cd]')){ const s=300-Math.max(0,Math.floor((t-(+e.dataset.cd))*1)); e.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }
'''
def sfx(bub,pops,chimes):
    e=[['swoosh',0.1,-10],['bubble',2.1,-9]]+[['swoosh',x-.15,-7] for x in (4.0,9.0,13.8,18.8,23.6,28.4)]
    e+=[['bubble',x,-11] for x in bub]+[['bubble',x,-9] for x in pops]+[['chime',x,-8] for x in chimes]
    return e+[['chime',30.8,-9],['music',0,-21]]
