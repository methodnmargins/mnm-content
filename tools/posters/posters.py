import sys
from playwright.sync_api import sync_playwright
CSS='''@font-face{font-family:S;src:url(dm.ttf)}@font-face{font-family:T;src:url(it.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:%dpx;overflow:hidden;font-family:T;position:relative;-webkit-font-smoothing:antialiased}
.top,.foot{position:absolute;left:72px;right:72px;display:flex;justify-content:space-between;align-items:baseline;z-index:5}.top{top:56px}.foot{bottom:54px;font-size:30px;font-weight:600}.top b{font:400 36px S}.top span{font-size:25px;font-weight:600}.foot span:last-child{font-weight:500}
h1{font:400 132px/1.0 S;letter-spacing:-.018em}p{font-size:36px;line-height:1.32;font-weight:500}.abs{position:absolute}.num{font-variant-numeric:tabular-nums}'''
def page(k,H,bg,fg,prod,body):
    return f'<meta charset=utf-8><style>{CSS%H} body{{background:{bg};color:{fg}}}</style><div class=top><b>Method &amp; Margins</b><span>{prod}</span></div>{body}<div class=foot><span>etsy.com/shop/MethodNMargins</span><span>Try the free demo</span></div>'
def budget(H):
    x=H-1350;return page('b',H,'#CFE47A','#1F3D14','ADHD Budget Planner',f'''
    <div class=abs style="left:72px;top:{146+x*.1}px"><h1 style="font-size:{138 if not x else 142}px">“It’s only $35.”<br><span style="color:#5B7F10">Is it, though?</span></h1></div>
    <div class=abs style="left:{150 if not x else 92}px;width:{780 if not x else 896}px;top:{478+x*.32}px;border-radius:40px;overflow:hidden;background:#FDFCEF;box-shadow:0 50px 80px -30px #1F3D1477"><img src=s-afford.png style="width:100%;display:block"></div>''')
def paycheck(H):
    x=H-1350;R=328+x*.16;cy=438+x*.32;import math;C=2*math.pi*R;d=3/14
    return page('p',H,'#14264B','#FBF3DF','ADHD Paycheck Planner',f'''
    <svg class=abs style="left:0;top:0" width=1080 height={H}><circle cx=540 cy={cy+90} r={R} fill=none stroke="#2A4070" stroke-width=74 /><circle cx=540 cy={cy+90} r={R} fill=none stroke="#EBC06A" stroke-width=74 stroke-linecap=round stroke-dasharray="{C*d} {C}" transform="rotate(-90 540 {cy+90})"/></svg>
    <div class=abs style="left:140px;width:800px;top:{cy-155}px;text-align:center"><div style="font:400 385px/.95 S;color:#EBC06A">3</div><p style="font-size:44px;font-weight:600;margin-top:0">days to payday</p></div>
    <div class=abs style="left:72px;right:60px;bottom:{142+x*.12}px"><h1 style="font-size:140px">$634 left.<br><span style="color:#EBC06A">$211 a day.</span></h1></div>''')
def debt(H):
    x=H-1350;L=[('Old phone plan','Paid off'),('Laptop','Jan 2027'),('Dental bill','Feb 2027'),('Store card','Mar 2027'),('Balance transfer','May 2027'),('Travel card','Jul 2027'),('Personal loan','Sep 2027'),('Car loan','Mar 2028'),('Student loan','Jan 2029')]
    rh=(H-536-142-x*.16)/9;r=''
    for i,(a,b) in enumerate(L):
        c='#8FD6C7' if i in(0,) else '#F4F1E8';r+=f'<div style="height:{rh}px;display:flex;align-items:center;justify-content:space-between;border-top:2px solid #F4F1E833;color:{c};font-size:{44 if x else 42}px;font-weight:600"><span style="{"text-decoration:line-through;text-decoration-thickness:5px" if i==0 else ""}">{a}</span><span class=num style="font-weight:500">{b}</span></div>'
    return page('d',H,'#26344F','#F4F1E8','ADHD Debt Payoff Tracker',f'''<div class=abs style="left:72px;top:{140+x*.1}px"><h1 style="font-size:150px"><span style="color:#8FD6C7">One gone.</span><br>Eight to go.</h1><p style="margin-top:16px">Every debt gets an end date.</p></div><div class=abs style="left:72px;right:72px;top:{528+x*.16}px">{r}</div>''')
def goal(H):
    x=H-1350;done={0,1,3,4,5,7,8,10,11,12,14,15,16,17,19,20,21};g=''.join(f'<i style="border-radius:26px;{"background:#F6EFE0" if i in done else "border:5px solid #F6EFE055"}"></i>' for i in range(30))
    s=(936-9*16)/10;rows=3
    if x: pass
    c=6;rw=5;gap=18;w=936;ht=(H-662-x*.1)
    return page('g',H,'#2455E6','#F6EFE0','2027 Goal Planner',f'''<div class=abs style="left:72px;width:{w}px;top:{142+x*.05}px;height:{ht}px;display:grid;grid-template-columns:repeat({c},1fr);grid-template-rows:repeat({rw},1fr);gap:{gap}px">{g}</div>
    <div class=abs style="left:72px;right:40px;bottom:{206+x*.05}px"><h1 style="font-size:136px">13 days missed.<br><span style="color:#FFD36B">17 still count.</span></h1></div><p class=abs style="left:72px;bottom:{124+x*.05}px;font-size:36px">Missing a day never resets your progress.</p>''')
def pricing(H):
    x=H-1350;T=560+x*.3;hh=H-T-150-x*.05;L=[(8.71,'#E9B44C','You keep','$8.71','#12303B'),(2.44,'#E8836B','Selling fees','$2.44','#12303B'),(9.80,'#1F5A66','Cost to make it','$9.80','#FBF4E4')];b='';t='';y=T;tot=20.95
    for v,c,a,n,f in L:
        h=hh*v/tot;b+=f'<rect x=72 y={y} width=440 height={h+1} fill="{c}"/>';big=v>3
        t+=f'<div class=abs style="left:560px;right:72px;top:{y}px;height:{h}px;display:flex;flex-direction:{"column" if big else "row"};justify-content:{"center" if big else "space-between"};align-items:{"flex-start" if big else "center"};border-top:3px solid #12303B"><span style="font-size:38px;font-weight:600">{a}</span><span style="font:400 {(128 if a=="You keep" else 92) if big else 56}px/1.05 S">{n}</span></div>';y+=h
    return page('r',H,'#FAF1DD','#12303B','Product Pricing App',f'''<div class=abs style="left:72px;top:{140+x*.08}px;right:20px"><h1 style="white-space:nowrap;font-size:113px">Sold for $20.95.<br><span style="color:#B4761A">What do you keep?</span></h1></div>
    <svg class=abs style="left:0;top:0" width=1080 height={H}><defs><clipPath id=c><path d="M72 {T+18} a18 18 0 0 1 18 -18 h404 a18 18 0 0 1 18 18 v{hh-68} a50 50 0 0 1 -50 50 h-340 a50 50 0 0 1 -50 -50z"/></clipPath></defs><path d="M292 {T+4} v-52" stroke="#12303B" stroke-width=9 stroke-linecap=round /><path d="M292 {T-142} c34 44 44 62 44 86 a44 44 0 0 1 -88 0 c0 -24 14 -40 44 -86z" fill="#E8836B"/><path d="M292 {T-88} c14 20 20 30 20 42 a20 20 0 0 1 -40 0 c0 -12 8 -22 20 -42z" fill="#FFE2A0"/><g clip-path="url(#c)">{b}</g></svg>{t}''')
def meal(H):
    x=H-1350;M=[('Saturday','Chicken tacos','Sam cooks'),('Sunday','Spaghetti with meat sauce','Mia cooks'),('Monday','Homemade pizza','Sam cooks'),('Tuesday','Leftovers','Nobody cooks')]
    T=500+x*.2;h=H-T-136;r=''.join(f'<div style="text-align:center"><div style="font-size:27px;font-weight:600;color:#A62B22">{a}</div><div style="font:400 {62 if x else 58}px/1.12 S;margin:2px 0 0">{b}</div><div style="font-size:30px;font-weight:500;color:#6B3A2E">{c}</div></div>' for a,b,c in M)
    return page('m',H,'#B22E23','#FFF3DF','Family Meal Planner',f'''<div class=abs style="left:72px;top:{140+x*.09}px"><h1 style="font-size:134px">5 p.m. panic?<br><span style="color:#FFCF8A">Read the menu.</span></h1></div>
    <div class=abs style="left:130px;width:820px;top:{T}px;height:{h}px;background:#FFF6E6;color:#3A1510;padding:20px;box-shadow:0 40px 70px -25px #3a0a0699"><div style="border:3px solid #A62B22;height:100%;padding:{26 if not x else 44}px 20px;display:flex;flex-direction:column;justify-content:space-between">{r}</div></div>''')
def clean(H):
    x=H-1350;T=500+x*.18;h=(H-T-136)/3;R=''
    for i,(n,im,j,s) in enumerate((('Mia','mia','Do the dishes','#A32A5D'),('Sam','sam','Clear the coffee table','#2F8F6E'),('Leo','leo','Fold one basket','#6A55C8'))):
        R+=f'<div class=abs style="left:0;right:0;top:{T+i*h}px;height:{h+1}px;background:{s};color:#FFF3F6;display:flex;align-items:center;padding:0 72px;gap:44px"><span style="width:{150 if not x else 172}px;height:{150 if not x else 172}px;border-radius:50%;background:url({im}.png) center/102%;flex:none"></span><span><span style="font:400 {112 if not x else 126}px/1 S;display:block">{n}</span><span style="font-size:42px;font-weight:600;display:block;margin-top:6px">{j}</span></span></div>'
    return page('c',H,'#FBD9E4','#4A0E2A','Family Cleaning App',f'''<div class=abs style="left:72px;top:{140+x*.08}px"><h1 style="font-size:156px">Always you?<br><span style="color:#A32A5D">Not today.</span></h1></div>{R}''')
if __name__=='__main__':
    N=dict(budget=budget,paycheck=paycheck,debt=debt,goal=goal,pricing=pricing,meal=meal,clean=clean);pick=sys.argv[1].split(',') if len(sys.argv)>1 else N
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        for k,H in(('ig',1350),('pin',1620)):
            g=b.new_page(viewport=dict(width=1080,height=H),device_scale_factor=2)
            for n in pick:
                open('t.html','w').write(N[n](H));g.goto('file:///home/claude/work/p2/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=f'{k}-{n}.jpg',type='jpeg',quality=93)
    from PIL import Image
    A=list(N);o=Image.new('RGB',(4*520,2*650),'white')
    for i,n in enumerate(A):o.paste(Image.open(f'ig-{n}.jpg').resize((512,640),Image.LANCZOS),(i%4*520,i//4*650))
    o.save('s-ig.jpg',quality=92);o=Image.new('RGB',(7*300,450),'white')
    for i,n in enumerate(A):o.paste(Image.open(f'pin-{n}.jpg').resize((294,441),Image.LANCZOS),(i*300,0))
    o.save('s-pin.jpg',quality=92)
