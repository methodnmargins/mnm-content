import bpy,bmesh,math,random,sys,os
from mathutils import Vector,Euler,Matrix
D=bpy.data;C=bpy.context;R=math.radians
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=C.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=160;c.use_adaptive_sampling=True;c.adaptive_threshold=.015;c.use_denoising=True;c.max_bounces=10;c.transparent_max_bounces=16;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16'
    w=D.worlds.new('w');s.world=w;w.use_nodes=True
    return s
def lin(h):
    h=h.lstrip('#');r=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for c in r)+(1,)
def world(c,s):b=C.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=lin(c);b.inputs[1].default_value=s
def mat(name,col,rough=.5,metal=0,**k):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;p=n['Principled BSDF'];p.inputs['Base Color'].default_value=lin(col);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    for a,v in k.items():
        if a in('bump','bscale'):continue
        p.inputs[a.replace('_',' ')].default_value=v
    if k.get('bump'):
        L=m.node_tree.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=k.get('bscale',60);t.inputs['Detail'].default_value=8;t.inputs['Roughness'].default_value=.65;tc=n.new('ShaderNodeTexCoord');b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=k['bump'];b.inputs['Distance'].default_value=.02;L.new(tc.outputs['Object'],t.inputs['Vector']);L.new(t.outputs['Fac'],b.inputs['Height']);L.new(b.outputs['Normal'],p.inputs['Normal'])
    return m
def obj(me,name,m=None,smooth=True):
    o=D.objects.new(name,me);C.collection.objects.link(o)
    if m:me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def rr(w,h,r,n=14):
    P=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):t=R(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def prism(P,d,name,m,bev=0,seg=4,z=0):
    """flat outline extruded along z (centred), with bevelled edges"""
    bm=bmesh.new();vs=[bm.verts.new((x,y,z-d/2)) for x,y in P];f=bm.faces.new(vs);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,d));bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new(name);bm.to_mesh(me);bm.free();o=obj(me,name,m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=R(40);b.harden_normals=False
    w=o.modifiers.new('wn','WEIGHTED_NORMAL');w.keep_sharp=True
    return o
def box(w,d,h,loc,m,bev=.03,name='box',rot=0):
    o=prism([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],h,name,m,bev);o.location=(loc[0],loc[1],loc[2]+h/2);o.rotation_euler[2]=R(rot);return o
def cyl(r,h,loc,m,bev=.03,n=128,name='cyl'):
    o=prism([(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)],h,name,m,bev);o.location=(loc[0],loc[1],loc[2]+h/2);return o
def lathe(P,loc,m,n=160,name='lathe'):
    bm=bmesh.new();rings=[]
    for r,z in P:rings.append([bm.verts.new((max(r,1e-4)*math.cos(2*math.pi*i/n),max(r,1e-4)*math.sin(2*math.pi*i/n),z)) for i in range(n)])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new(name);bm.to_mesh(me);bm.free();o=obj(me,name,m);o.location=loc;return o
def sphere(r,loc,m,name='s',seg=96):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r);me=D.meshes.new(name);bm.to_mesh(me);bm.free();o=obj(me,name,m);o.location=loc;return o
def cyc(col,y=3.2,w=40,r=2.2,bump=.25):
    """seamless plaster backdrop: floor curving into the wall"""
    m=mat('cyc',col,.85,bump=bump,bscale=5);P=[(-14,0)]+[(y-r+r*math.sin(R(a)),r-r*math.cos(R(a))) for a in range(0,91,3)]+[(y,20)]
    bm=bmesh.new();A=[bm.verts.new((-w/2,p[0],p[1])) for p in P];B=[bm.verts.new((w/2,p[0],p[1])) for p in P]
    for i in range(len(P)-1):bm.faces.new((A[i],B[i],B[i+1],A[i+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new('cyc');bm.to_mesh(me);bm.free();return obj(me,'cyc',m)
PW,PH,PD=1.46,3.02,.165
def phone(img,frame='#3b3b3f',glow=1.0):
    """detailed generic smartphone, standing in XZ plane facing -Y, origin at centre"""
    E=D.objects.new('phone',None);C.collection.objects.link(E);parts=[]
    fr=mat('frame',frame,.28,1);gl=mat('glass','#050506',.06,0,Coat_Weight=1.0,Coat_Roughness=.03)
    parts.append(prism(rr(PW,PH,.235,20),PD,'body',fr,.032,6));parts.append(prism(rr(PW-.05,PH-.05,.212,20),.03,'front',gl,.012,4,z=PD/2-.004))
    sw,sh=PW-.115,PH-.115;P=rr(sw,sh,.185,20);bm=bmesh.new();vs=[bm.verts.new((x,y,PD/2+.0125)) for x,y in P];f=bm.faces.new(vs);uv=bm.loops.layers.uv.new('uv')
    for l in f.loops:l[uv].uv=(l.vert.co.x/sw+.5,l.vert.co.y/sh+.5)
    me=D.meshes.new('screen');bm.to_mesh(me);bm.free();m=mat('screen','#000000',.09,0);n=m.node_tree.nodes;p=n['Principled BSDF'];t=n.new('ShaderNodeTexImage');t.image=D.images.load(img);t.interpolation='Cubic';m.node_tree.links.new(t.outputs['Color'],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=glow;p.inputs['Specular IOR Level'].default_value=.35;parts.append(obj(me,'screen',m))
    for x,y,h in((-PW/2,.62,.13),(-PW/2,.33,.26),(-PW/2,0,.26),(PW/2,.42,.42)):
        q=prism(rr(.05,h,.02,6),.045,'btn',fr,.008,3);q.location=(x,y,0);parts.append(q)
    for q in parts:q.parent=E
    E.rotation_euler=(R(90),0,0);return E
def area(loc,tgt,size,power,col='#ffffff',sy=None):
    l=D.lights.new('a','AREA');l.energy=power;l.size=size;l.color=lin(col)[:3]
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=D.objects.new('a',l);C.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def sun(frm,tgt,power,angle=1.2,col='#fff1dc'):
    l=D.lights.new('s','SUN');l.energy=power;l.angle=R(angle);l.color=lin(col)[:3];o=D.objects.new('s',l);C.collection.objects.link(o);o.location=frm;o.rotation_euler=(Vector(tgt)-Vector(frm)).to_track_quat('-Z','Y').to_euler();return o
def gobo(frm,tgt,kind='window',scale=1,roll=0,seed=1,off=(0,0)):
    """shapes between the sun and the set that throw soft window or leaf shadows"""
    d=(Vector(tgt)-Vector(frm)).normalized();q=d.to_track_quat('-Z','Y').to_matrix().to_4x4();M=Matrix.Translation(Vector(tgt)-d*9)@q@Matrix.Rotation(R(roll),4,'Z');m=mat('gobo','#000000',1);rnd=random.Random(seed);L=[]
    def pl(P):
        bm=bmesh.new();bm.faces.new([bm.verts.new((x*scale+off[0],y*scale+off[1],0)) for x,y in P]);me=D.meshes.new('g');bm.to_mesh(me);bm.free();o=obj(me,'g',m,False);o.matrix_world=M;o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False;L.append(o)
    re=lambda x,y,w,h:[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
    if kind=='window':
        W2,H2=5.2,6.4
        for x in(-1,0,1):pl(re(x*W2/3+ (0 if x else 0),0,.16,H2)) if x==0 else None
        for y in(-1,1):pl(re(0,y*H2/6,W2,.16))
        for s in(-1,1):pl(re(s*(W2/2+8),0,16,40));pl(re(0,s*(H2/2+8),16,16))
    if kind=='leaf':
        for k in range(3):
            a0=R(-150+k*38);ox,oy=3.6-k*.7,2.8+k*.5
            for i in range(13):
                t=i/12;bx,by=ox+math.cos(a0)*t*5,oy+math.sin(a0)*t*5
                for s in(-1,1):
                    a=a0+s*R(58-18*t);ln=1.5*(1-.55*t)*(.9+.2*rnd.random());pl([(bx+math.cos(a)*ln*u+math.cos(a+math.pi/2)*w*.11,by+math.sin(a)*ln*u+math.sin(a+math.pi/2)*w*.11) for u,w in((0,0),(.25,.8),(.55,1),(.85,.5),(1,0),(.85,-.5),(.55,-1),(.25,-.8))])
    return L
def cam(loc,tgt,lens=85,f=5.6,focus=None,shift=(0,0),res=(1440,2160)):
    c=D.cameras.new('c');o=D.objects.new('c',c);C.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.sensor_width=24;c.sensor_height=36;c.sensor_fit='VERTICAL';c.shift_x,c.shift_y=shift;c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(focus or tgt)-Vector(loc)).length;s=C.scene;s.camera=o;s.render.resolution_x,s.render.resolution_y=res;return o
def text3d(s,size,loc,rot,m,ext=.004,font=None,align='CENTER'):
    c=D.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ext;c.align_x=align;c.align_y='CENTER'
    if font:c.font=D.fonts.load(font)
    o=D.objects.new('t',c);C.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o
def coin(loc,rot,m,r=.34,h=.075):
    E=D.objects.new('coin',None);C.collection.objects.link(E);n=180;P=[((r+(.006 if i%3 else -.004))*math.cos(2*math.pi*i/n),(r+(.006 if i%3 else -.004))*math.sin(2*math.pi*i/n)) for i in range(n)];a=prism(P,h,'c',m,.01,3);a.parent=E
    for s in(1,-1):
        q=lathe([(r*.86,h/2-.001),(r*.86,h/2+.008),(r*.97,h/2+.008),(r*.985,h/2-.001)],(0,0,0),m,128);q.parent=E;q.scale[2]=s
        st=[((.17 if i%2==0 else .072)*r/.34*math.cos(math.pi/2+i*math.pi/5),(.17 if i%2==0 else .072)*r/.34*math.sin(math.pi/2+i*math.pi/5)) for i in range(10)];k=prism(st,.016,'st',m,.005,2);k.location[2]=s*h/2;k.parent=E
    E.location=loc;E.rotation_euler=rot;return E
def render(name,pct=100,samples=None):
    s=C.scene;s.render.resolution_percentage=pct;s.render.filepath=f'/home/claude/work/studio/out/{name}.png'
    if samples:s.cycles.samples=samples
    bpy.ops.render.render(write_still=True)
