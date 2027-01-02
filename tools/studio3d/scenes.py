import sys;sys.path.insert(0,'/home/claude/work/studio')
from lib3d import *
SC='/home/claude/work/studio/scr/';SER='/home/claude/work/studio/fonts/gl.ttf'
def stand(P,x,y,z,yaw=0,lean=-5):
    a=R(90+lean);P.location=(x,y,z+1.515*math.sin(a));P.rotation_euler=(a,0,R(yaw))
def studio(key=4,fill=150,kind='window',roll=14,off=(.5,.2),F=(-7,-6,9),T=(0,0,1.7),sc=1.05,warm='#fff0da',seed=1):
    sun(F,T,key,1.6,warm);gobo(F,T,kind,sc,roll,seed,off)
    area((6.5,-4,4.5),(0,0,1.6),5,fill);area((-6,-7,3),(0,0,1.6),4,fill*.7);area((0,-13,10),(0,0,1.5),8,fill*2.2)
def shot(z=2.6,lz=3.2,d=15.5,f=7,focus=(0,-.1,2),lens=92):cam((0,-d,lz),(0,0,z),lens,f,focus)
def budget():
    world('#eef0dc',.55);cyc('#8fa36c');g=mat('pl','#7f955c',.75,bump=.18,bscale=8);g2=mat('pl2','#eee6cf',.7,bump=.15,bscale=8);gold=mat('gold','#ffd283',.24,1)
    cyl(1.72,.34,(0,.25,0),g,.04);cyl(1.3,.3,(0.05,.3,.34),g2,.035)
    stand(phone(SC+'budget.png','#d8c79c',.97),.1,.32,.64,-8)
    coin((-1.12,-.78,.34+.33),(R(84),0,R(24)),gold,.33);[coin((1.16+.025*(i%2),-.62-.02*(i%3),.38+i*.078),(0,0,i),gold,.3) for i in range(4)]
    studio(4.2,130);shot()
def paycheck():
    world('#c9d4ee',.4);cyc('#22345e');g=mat('pl','#2a3f70',.65,bump=.18,bscale=8);gold=mat('gold','#ffd283',.24,1);pap=mat('pap','#f1e8d4',.8,bump=.12,bscale=40);pi=mat('papi','#dccfae',.85)
    box(3.5,1.9,.5,(0,.1,0),g,.04)
    stand(phone(SC+'paycheck.png','#d6b878',.97),-.36,.3,.5,7)
    E=D.objects.new('env',None);C.collection.objects.link(E)          # pay envelope with its flap, coins in front
    for o in(prism(rr(1.5,1.0,.03,4),.05,'env',pap,.01,3),):o.parent=E
    fl=prism([(-.74,.49),(.74,.49),(.06,-.03),(0,-.05),(-.06,-.03)],.02,'flap',pap,.008,3);fl.location=(0,0,.037);fl.parent=E
    s=cyl(.12,.03,(0,0,0),mat('wax','#c9973c',.35,.9),.012,64);s.location=(0,-.03,.075);s.parent=E
    E.location=(1.02,-.28,.5+.56);E.rotation_euler=(R(76),R(0),R(-14))
    [coin((1.25+.02*(i%2),-.72,.54+i*.072),(0,0,i),gold,.25,.068) for i in range(3)];coin((.62,-.72,.5+.03),(0,0,.4),gold,.25,.068)
    studio(4.6,120,off=(.3,0));shot()
def debt():
    world('#e6f3f0',.55);cyc('#a9cfc6');g=mat('pl','#98c3b9',.7,bump=.18,bscale=8)
    cyl(1.75,.45,(0,.2,0),g,.05)
    stand(phone(SC+'debt.png','#4b5872',.95),.2,.35,.45,-9)
    ink=mat('card','#22304a',.34,0,Coat_Weight=.6);chip=mat('chip','#e7bd6a',.25,1);ln=mat('ln','#8ccfc2',.4)
    w,h=1.5,.945;z=[(.06,-h/2),(-.05,-.3),(.09,-.13),(-.06,.05),(.08,.22),(-.02,h/2)]
    def half(s):
        E=D.objects.new('h',None);C.collection.objects.link(E);r=rr(w,h,.07,8)
        L=[p for p in r if p[0]<0] if s<0 else [p for p in r if p[0]>0]
        if s<0:P=[p for p in L if p[1]>0]+[p for p in L if p[1]<0]+z
        else:P=[p for p in L if p[1]<0]+[p for p in L if p[1]>0]+z[::-1]
        prism(P,.03,'half',ink,.006,2).parent=E
        if s<0:
            c=prism(rr(.24,.19,.035,5),.01,'chip',chip,.003,2);c.location=(-.47,.1,.018);c.parent=E
            for k in range(3):q=box(.24,.006,.004,(0,0,0),ink,0);q.location=(-.47,.055+k*.045,.0235);q.parent=E
            for k in range(2):q=prism(rr(.24,.04,.018,4),.004,'l',ln);q.location=(-.5+k*.3,-.25,.016);q.parent=E
        else:
            for k in range(2):q=prism(rr(.2,.04,.018,4),.004,'l',ln);q.location=(.26+k*.26,-.25,.016);q.parent=E
            for dx in(0,.12):q=cyl(.1,.004,(0,0,0),ln if dx else chip,0,64);q.location=(.45+dx,.25,.0155+dx*.01);q.parent=E
        return E
    a=half(-1);a.location=(-.72,-.78,.45+.45);a.rotation_euler=(R(66),R(-7),R(12))
    b=half(1);b.location=(.72,-.78,.45+.022);b.rotation_euler=(0,0,R(-24))
    studio(3.7,120,off=(.4,.1));shot()
def goal():
    world('#fff6e6',.6);cyc('#e9dcc3');g=mat('pl','#efe4cf',.75,bump=.18,bscale=8);bl=mat('bl','#2456e0',.3,0,Coat_Weight=.5);rd=mat('rd','#d23a2e',.55);br=mat('br','#e6c27a',.22,1)
    for i,(x,w,h) in enumerate(((-1.5,.9,.3),(-.02,2.06,.62),(1.5,.98,1.1))):box(w,1.7,h,(x,.1,0),g,.035)
    stand(phone(SC+'goal.png','#2b2b2e',.97),-.05,.25,.62,-6)
    sphere(.26,(-1.5,-.3,.56),bl);cyl(.022,1.25,(1.17,-.1,1.1),br,.006,32)
    n=24;m=10;bm=bmesh.new();V=[[bm.verts.new((i/n*.6,.05*math.sin(i/n*6)*(i/n),(j/m-.5)*.46*(1-.0*i/n))) for j in range(m+1)] for i in range(n+1)]
    for i in range(n):
        for j in range(m):bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    me=D.meshes.new('flag');bm.to_mesh(me);bm.free();o=obj(me,'flag',rd);o.location=(1.18,-.1,2.1);sm=o.modifiers.new('s','SOLIDIFY');sm.thickness=.012;sphere(.04,(1.17,-.1,2.37),br)
    studio(3.3,110,off=(.5,.1));shot()
def pricing():
    world('#b5d2d8',.3);cyc('#21505f');g=mat('pl','#2b6272',.6,bump=.18,bscale=8)
    cyl(1.8,.42,(0,.2,0),g,.045)
    stand(phone(SC+'pricing.png','#c9a866',1.05),.42,.35,.42,-10)
    gl=mat('jar','#fff6ea',.03,0,Transmission_Weight=1.0,IOR=1.45);wax=mat('wax','#f6e6c6',.45,0,Subsurface_Weight=.6);wax.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.3,.16,.07);wax.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin('#ffb45e');wax.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.3
    L=(-.82,-.55,.42);lathe([(0,0),(.37,0),(.40,.03),(.40,.92),(.39,.935),(.375,.92),(.375,.07),(.36,.05),(0,.05)],L,gl)
    lathe([(0,.055),(.355,.055),(.37,.075),(.37,.62),(.35,.635),(.2,.615),(0,.61)],L,wax);cyl(.009,.13,(L[0],L[1],L[2]+.6),mat('wick','#1b120c',.9),0,16)
    fm=mat('flame','#ffb45a',1);p=fm.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=lin('#ffbf6b');p.inputs['Emission Strength'].default_value=9
    lathe([(0,0),(.022,.02),(.04,.06),(.043,.1),(.033,.16),(.015,.225),(0,.27)],(L[0],L[1],L[2]+.685),fm)
    l=D.lights.new('p','POINT');l.energy=75;l.color=lin('#ffb060')[:3];l.shadow_soft_size=.06;o=D.objects.new('p',l);C.collection.objects.link(o);o.location=(L[0],L[1]-.02,L[2]+.86)
    lab=mat('lab','#f5ecd9',.8);tk=mat('tk','#1b2a33',.6)
    E=D.objects.new('tag',None);C.collection.objects.link(E);prism([(-.24,-.36),(.24,-.36),(.24,.24),(.12,.36),(-.12,.36),(-.24,.24)],.02,'tag',lab,.006,3).parent=E
    q=cyl(.035,.006,(0,0,0),mat('ey','#d9b15e',.3,1),0,40);q.location=(0,.26,.011);q.parent=E;t=text3d('$ ?',.36,(0,-.04,.013),(0,0,0),tk,.002,SER);t.parent=E
    E.location=(-.22,-.98,.42+.345);E.rotation_euler=(R(74),0,R(-10))
    F,T=(-7,-6,9),(0,0,1.7);sun(F,T,2.7,1.6,'#fff0da');gobo(F,T,'window',1.05,14,1,(.4,.1));area((6,-4,5),(0,0,1.6),4,190,'#dff2ff');area((-6,-6,4),(0,0,1.6),3,60,'#ffe2b8');area((0,-13,9),(0,0,1.5),7,230);shot()
def meal():
    world('#ffe9dc',.45);tb=mat('tb','#a5342b',.8,bump=.2,bscale=5);box(30,30,.2,(0,0,-.2),tb,0)
    cr=mat('cr','#f8efe0',.18,0,Coat_Weight=.7);cr2=mat('cr2','#e8d3bb',.25,0,Coat_Weight=.6);gold=mat('gold','#ffd48c',.3,1)
    lathe([(0,.03),(1.25,.03),(1.5,.09),(1.83,.16),(1.86,.175),(1.83,.19),(1.5,.125),(1.28,.07),(0,.065)],(0,0,0),cr2)
    lathe([(0,.07),(1.0,.07),(1.2,.12),(1.5,.2),(1.53,.215),(1.5,.235),(1.2,.16),(1.02,.11),(0,.105)],(0,0,0),cr)
    P=phone(SC+'meal.png','#e0c9a6',.97);P.location=(0,0,.34);P.rotation_euler=(0,0,R(-7))
    def tine(x):return [(x-.032,.0),(x-.03,.62),(x-.012,.7),(x+.012,.7),(x+.03,.62),(x+.032,0)]
    fk=[(-.05,-1.5),(-.065,-1.35),(-.03,-.2),(-.05,0),(-.15,.18),(-.17,.35),(-.17,.9),(-.155,1.02),(-.14,1.02),(-.125,.9),(-.118,.5),(-.095,.46),(-.072,.5),(-.07,.9),(-.055,1.02),(-.04,1.02),(-.025,.9),(-.022,.5),(0,.46)]
    fk=fk+[(-x,y) for x,y in fk[::-1][1:]];f=prism(fk,.05,'fork',gold,.016,4);f.location=(-2.28,-.1,.05);f.rotation_euler[2]=R(3)
    kn=[(-.06,-1.5),(-.07,-1.3),(-.045,-.1),(-.05,0),(-.1,.06),(-.11,.5),(-.07,1.0),(.03,1.25),(.055,1.2),(.055,-.05),(.045,-.1),(.07,-1.3),(.06,-1.5)]
    k=prism(kn,.045,'knife',gold,.016,4);k.location=(2.28,-.1,.05);k.rotation_euler[2]=R(-2)
    tm=mat('tm','#d8321f',.16,0,Coat_Weight=.8,Subsurface_Weight=.15);gr=mat('gr','#3f7d3c',.5)
    def leaf(x,y,z,a,s,tilt):
        n=16;bm=bmesh.new();V=[[bm.verts.new((u/n*s,(v/4)*.24*s*math.sin(math.pi*(u/n)**.8)*1.1,.10*s*abs(v/4)+.12*s*math.sin(u/n*3))) for v in range(-4,5)] for u in range(n+1)]
        for i in range(n):
            for j in range(8):bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);me=D.meshes.new('leaf');bm.to_mesh(me);bm.free();o=obj(me,'leaf',gr);o.location=(x,y,z);o.rotation_euler=(R(tilt),0,R(a));o.modifiers.new('s','SOLIDIFY').thickness=.008
    for x,y,r in((1.55,-1.95,.2),(1.98,-1.78,.17),(1.72,-2.32,.16)):
        sphere(r,(x,y,r),tm);[leaf(x,y,r*1.96,a*72+x*50,r*.75,0) for a in range(5)]
    leaf(-1.55,-1.85,.04,200,.62,6);leaf(-1.5,-1.9,.05,130+120,.55,-8);leaf(-1.5,-1.82,.06,300,.5,8)
    F,T=(-7,5,10),(0,0,0);sun(F,T,3.9,1.6,'#fff0da');gobo(F,T,'window',1.15,24,1,(.2,-.2));area((7,-3,8),(0,0,0),5,260);area((-5,-7,7),(0,0,0),4,140)
    cam((0,-1.0,21),(0,.75,0),97,8,(0,0,.4))
def clean():
    world('#fff0f4',.6);cyc('#eab3c6');g=mat('pl','#e5a5bb',.7,bump=.18,bscale=8)
    box(3.5,1.9,.45,(0,.1,0),g,.05);stand(phone(SC+'clean.png','#e9c3cf',.97),-.34,.32,.45,8)
    wh=mat('wh','#fbf6f0',.14,0,Coat_Weight=.8);rim=mat('rim','#a32a5d',.3)
    for i in range(4):
        z=.45+i*.075;lathe([(0,.0),(.34,0),(.36,.02),(.56,.085),(.57,.095),(.56,.105),(.36,.045),(0,.04)],(1.1+.012*(i%2),-.38,z),wh);lathe([(.548,.1015),(.562,.1075),(.572,.096)],(1.1+.012*(i%2),-.38,z),rim)
    sp=mat('sp','#ffd45c',.95);n=sp.node_tree.nodes;L=sp.node_tree.links;v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=26;tc=n.new('ShaderNodeTexCoord');b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.9;b.inputs['Distance'].default_value=.03;rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.12;rp.color_ramp.elements[1].position=.32;L.new(tc.outputs['Object'],v.inputs['Vector']);L.new(v.outputs['Distance'],rp.inputs[0]);L.new(rp.outputs[0],b.inputs['Height']);L.new(b.outputs['Normal'],n['Principled BSDF'].inputs['Normal'])
    a=box(.66,.42,.2,(1.1,-.4,.83),sp,.04,rot=-16);a2=box(.66,.42,.07,(1.1,-.4,1.03),mat('sc','#2f9a74',.95,bump=.9,bscale=70),.02,rot=-16)
    bb=D.materials.new('bub');bb.use_nodes=True;n=bb.node_tree.nodes;L=bb.node_tree.links;n.remove(n['Principled BSDF']);lw=n.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.5;tr=n.new('ShaderNodeBsdfTransparent');gs=n.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.02;mx=n.new('ShaderNodeMixShader');cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=0;e[0].color=lin('#ffffff');e[1].position=1;e[1].color=lin('#9fe3ff')
    for p,c in((.35,'#ffd6ef'),(.55,'#bdefff'),(.7,'#fff0a8'),(.85,'#ff9fd0')):q=e.new(p);q.color=lin(c)
    fa=n.new('ShaderNodeMath');fa.operation='POWER';fa.inputs[1].default_value=2.2;ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.75;ad.inputs[2].default_value=.05;L.new(lw.outputs['Facing'],fa.inputs[0]);L.new(fa.outputs[0],ad.inputs[0]);L.new(lw.outputs['Facing'],cr.inputs[0]);L.new(cr.outputs[0],gs.inputs[0]);L.new(ad.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(gs.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],n['Material Output'].inputs[0])
    for x,y,z,r in((1.28,-.3,1.75,.27),(.86,-.5,1.42,.13),(1.55,-.2,2.35,.17),(1.05,-.2,2.75,.1),(-1.42,-.5,.72,.27),(-1.72,-.3,1.35,.15),(-1.35,-.2,1.75,.09),(1.62,-.5,1.3,.09)):o=sphere(r,(x,y,z),bb);o.visible_shadow=False
    studio(3.6,130,off=(.4,.1));shot()
S=dict(budget=budget,paycheck=paycheck,debt=debt,goal=goal,pricing=pricing,meal=meal,clean=clean)
if __name__=='__main__':
    import time
    for n in sys.argv[1].split(','):
        pct=int(sys.argv[2]);reset();S[n]();t=time.time();render(n+('' if pct==100 else '_p'),pct,int(sys.argv[3]));print(n,'sec',round(time.time()-t),flush=True)
