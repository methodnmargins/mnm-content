import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import T from './time.json';
const B=.705, W=1080,H=1920, $=s=>document.querySelector(s);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k, P=(t,a,b)=>cl((t-a)/(b-a));
const eo=k=>1-Math.pow(1-k,3), eio=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2, ex=k=>k>=1?1:1-Math.pow(2,-10*k), back=k=>{const c=1.4;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const R=new THREE.WebGLRenderer({canvas:$('#gl'),antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.toneMapping=THREE.ACESFilmicToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const env=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const DEBTS=[['Travel card','$3,184.22','22nd','#2F7D74'],['Store card','$1,262.50','9th','#B58A4C'],['Car loan','$12,184.90','18th','#7A66A5'],['Student loan','$22,338.40','12th','#4C7FAE'],['Personal loan','$3,876.15','3rd','#A65C78'],['Dental bill','$650.00','27th','#71803F'],['Laptop','$600.00','15th','#C46A3F'],['Balance transfer','$2,900.00','25th','#35507E']];
const MIN=['$96.83','$60.00','$385.00','$245.00','$180.00','$50.00','$100.00','$70.00'];
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;t._c=c;return t};
const stmt=i=>cv(1000,1400,(g,w,h)=>{const d=DEBTS[i%8];g.fillStyle='#F3EFE6';g.fillRect(0,0,w,h);g.fillStyle=d[3];g.fillRect(70,80,90,90);g.fillStyle='#1b2030';g.font='700 58px Inter';g.fillText(d[0],190,145);g.font='500 30px Inter';g.fillStyle='#777';g.fillText('Monthly statement',70,240);
 g.fillStyle='#e4ddcf';g.fillRect(70,290,860,330);g.fillStyle='#555';g.font='600 34px Inter';g.fillText('Balance',110,360);g.fillText('Minimum payment due',110,500);g.fillStyle='#14181f';g.font='800 62px Inter';g.fillText(d[1],110,430);g.fillStyle='#A8432F';g.fillText(MIN[i%8],110,572);
 g.fillStyle='#555';g.font='600 34px Inter';g.fillText('Due the '+d[2],640,572);
 for(let r=0;r<15;r++){const y=690+r*44;g.fillStyle='#b9b2a4';g.fillRect(70,y,180+rnd(r+i*9)*330,12);g.fillRect(800,y,60+rnd(r*3+i)*70,12);g.fillStyle='#dcd5c6';g.fillRect(70,y+26,860,2)}});
const envl=i=>cv(1100,520,(g,w,h)=>{g.fillStyle=['#EDE7DA','#E3DCCB','#F2EDE2','#D9E1E6'][i%4];g.fillRect(0,0,w,h);g.fillStyle='#cfc7b5';g.fillRect(90,250,430,170);g.fillStyle='#f7f4ec';g.fillRect(98,258,414,154);g.fillStyle='#8b8577';[0,1,2].forEach(k=>g.fillRect(120,290+k*36,260-k*50,12));g.fillStyle=DEBTS[i%8][3];g.fillRect(90,70,54,54);g.fillStyle='#333';g.font='700 34px Inter';g.fillText(DEBTS[i%8][0],165,110);g.strokeStyle='#A8432F';g.lineWidth=6;g.strokeRect(720,300,290,84);g.fillStyle='#A8432F';g.font='800 36px Inter';g.fillText('PAYMENT DUE',738,356);g.fillStyle='#c9c1af';g.fillRect(930,60,100,120)});
const cardT=i=>cv(1012,638,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h),c=[['#1c2742','#48608f'],['#2F7D74','#0f3d3a'],['#7a4b23','#d3a35c'],['#2b2b33','#6b6b7d'],['#5b3558','#b5718d']][i%5];q.addColorStop(0,c[0]);q.addColorStop(1,c[1]);g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.07)';g.beginPath();g.arc(820,120,360,0,7);g.fill();g.fillStyle='#d9bd7a';g.beginPath();g.roundRect(80,220,130,100,16);g.fill();g.strokeStyle='#9b7f3f';g.lineWidth=4;[250,290].forEach(y=>{g.beginPath();g.moveTo(80,y);g.lineTo(210,y);g.stroke()});g.fillStyle='#fff';g.font='700 46px Inter';g.fillText(['Travel card','Store card','Rewards','Everyday','Balance transfer'][i%5],80,130);g.font='600 58px Inter';g.fillText('••••  ••••  ••••  '+(1042+i*731),80,440);g.font='500 30px Inter';g.globalAlpha=.7;g.fillText('MAYA · SAMPLE',80,540)});
function rr(w,h,r){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
function face(w,h,r,mat){const g=new THREE.ShapeGeometry(rr(w,h,r),16),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return new THREE.Mesh(g,mat)}
function slab(w,h,r,d,bev,mat){const g=new THREE.ExtrudeGeometry(rr(w-2*bev,h-2*bev,r-bev),{depth:d-2*bev,bevelEnabled:true,bevelSize:bev,bevelThickness:bev,bevelSegments:5,curveSegments:16});g.translate(0,0,-d/2+bev);return new THREE.Mesh(g,mat)}
const S={};
const mk=(bg,fov,envI)=>{const s=new THREE.Scene();s.background=bg?new THREE.Color(bg):null;s.environment=env;s.environmentIntensity=envI;const c=new THREE.PerspectiveCamera(fov,W/H,.05,100);return{s,c}};
const spot=(s,col,i,p,tg,ang=.5,sh=true)=>{const l=new THREE.SpotLight(col,i,0,ang,.7,1.6);l.position.set(...p);l.target.position.set(...tg);if(sh){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0004;l.shadow.radius=6;l.shadow.normalBias=.02}s.add(l,l.target);return l};
// 1a cards
{const o=S.cards=mk('#07090f',34,.35);o.s.fog=new THREE.Fog('#07090f',7,16);o.m=[];for(let i=0;i<11;i++){const g=new THREE.Group(),t=cardT(i);g.add(slab(3.37,2.12,.16,.045,.012,new THREE.MeshStandardMaterial({color:'#c9ced9',metalness:.6,roughness:.3})));const f=face(3.35,2.1,.15,new THREE.MeshPhysicalMaterial({map:t,roughness:.32,metalness:.25,clearcoat:1,clearcoatRoughness:.12}));f.position.z=.0235;g.add(f);o.s.add(g);o.m.push(g)}
spot(o.s,'#ffd2a1',160,[4,5,6],[0,0,0],.7,false);spot(o.s,'#7fd0ff',120,[-6,-2,4],[0,0,-1],.8,false);
o.f=(u)=>{o.m.forEach((g,i)=>{const z=-8.5+i*.92+u*2.6,a=i*2.4;g.position.set(Math.cos(a)*1.5,Math.sin(a*1.3)*2.7+u*.7,z);g.rotation.set(.35+Math.sin(a)*.5+u*.5,Math.cos(a)*.7-u*.8,a*.5+u*.5)});o.c.position.set(0,0,7.2);o.c.rotation.z=u*.12;o.c.lookAt(0,0,0)}}
// 1b papers falling
{const o=S.paper=mk('#0a0a0c',36,.12);o.s.fog=new THREE.Fog('#0a0a0c',6,17);o.m=[];for(let i=0;i<17;i++){const g=new THREE.PlaneGeometry(2.1,2.94,18,24),p=g.attributes.position;for(let k=0;k<p.count;k++){const x=p.getX(k),y=p.getY(k);p.setZ(k,.22*Math.sin(x*1.3+i)+.18*Math.sin(y*1.1+i*2)+.05*x*y)}g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({map:stmt(i),side:2,roughness:.85}));m.castShadow=m.receiveShadow=true;o.s.add(m);o.m.push(m)}
spot(o.s,'#ffc98f',420,[3.5,8,-3],[0,0,0],.7);spot(o.s,'#cfe0ff',60,[-5,2,7],[0,0,0],.7,false);
o.f=u=>{o.m.forEach((m,i)=>{const z=-6+(i%9)*1.12;m.position.set((rnd(i+3)-.5)*4.6,6.2-((i*1.7)%9)-u*3.4*(.7+rnd(i)*.6),z);m.rotation.set(-.4+rnd(i*2)*1.1+u*1.1*(rnd(i)-.3),(rnd(i*5)-.5)*1.3+u*(rnd(i+9)-.5)*1.6,(rnd(i*7)-.5)*2+u*(rnd(i+4)-.5))});o.c.position.set(0,.6-u*.5,7.4);o.c.lookAt(0,-u*.4,0)}}
// 1c/2 desk stack
{const o=S.desk=mk('#0b0a0c',30,.10);o.s.fog=new THREE.Fog('#0b0a0c',9,22);const desk=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({map:cv(1024,1024,(g)=>{g.fillStyle='#3a2519';g.fillRect(0,0,1024,1024);for(let i=0;i<700;i++){g.strokeStyle=`rgba(${rnd(i)>.5?'90,56,34':'22,13,9'},${.08+rnd(i*3)*.16})`;g.lineWidth=1+rnd(i*7)*4;const y=rnd(i*11)*1024;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(340,y+14*rnd(i),680,y-14*rnd(i+1),1024,y);g.stroke()}}),roughness:.42,metalness:.05}));desk.rotation.x=-Math.PI/2;desk.receiveShadow=true;desk.material.map.wrapS=desk.material.map.wrapT=THREE.RepeatWrapping;desk.material.map.repeat.set(5,5);o.s.add(desk);
let y=0;const side=['#e9e2d3','#d8d0bf','#f3efe6','#cdd6dc'];const et=[0,1,2,3,4,5,6,7].map(envl),st=[0,1,2,3].map(stmt);
for(let i=0;i<34;i++){const paper=i%5==2,h=paper?.018:.055+rnd(i)*.05,w=paper?1.75:2.5,d=paper?2.45:1.2;const sm=new THREE.MeshStandardMaterial({color:side[i%4],roughness:.9});const top=new THREE.MeshStandardMaterial({map:paper?st[i%4]:et[i%8],roughness:.8});const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[sm,sm,top,sm,sm,sm]);y+=h/2;m.position.set((rnd(i*3)-.5)*.34,y+.002,(rnd(i*5)-.5)*.26);y+=h/2+.012;m.rotation.y=(rnd(i*7)-.5)*(paper?.9:.5);m.rotation.z=(rnd(i*9)-.5)*.02;m.castShadow=m.receiveShadow=true;o.s.add(m)}
o.top=y;const lean=(i,p,r,w=2.3,d=1.09)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,.035,d),[0,0,1,0,0,0].map(k=>new THREE.MeshStandardMaterial(k?{map:et[i],roughness:.8}:{color:'#e6dfd0',roughness:.9})));m.position.set(...p);m.rotation.set(...r);m.castShadow=m.receiveShadow=true;o.s.add(m)};
lean(1,[-1.55,.72,1.05],[1.02,.35,.1]);lean(4,[1.75,.03,1.3],[0,-.5,0]);lean(6,[-2.3,.03,1.9],[0,.4,0]);lean(3,[1.2,.09,1.9],[0.03,.25,.02]);
const you=new THREE.Mesh(new THREE.PlaneGeometry(2.95,.92),new THREE.MeshBasicMaterial({map:cv(1600,500,(g)=>{g.fillStyle='#fff';g.font='800 400px Inter';g.letterSpacing='-24px';g.textAlign='center';g.fillText('endless',790,380)}),transparent:true,toneMapped:false,fog:false}));you.position.set(0,2.98,-1.0);o.s.add(you);o.you=you;
o.key=spot(o.s,'#ffb978',165,[2.6,6.4,2.6],[0,.6,0],.52);spot(o.s,'#5f93d8',110,[-6,3.6,-3.5],[0,1.2,0],.6,false);spot(o.s,'#ffd9b0',14,[-3,2,7],[0,1,0],.6,false);
o.f=(u,mode)=>{you.visible=mode==1;o.key.intensity=mode==2?92:165;you.material.opacity=mode==1?ex(P(u,0,.18)):0;you.scale.setScalar(1.12-.12*ex(P(u,0,.6)));if(mode==0){o.c.position.set(lerp(4.6,3.2,u),lerp(1.5,2.5,u),lerp(10.4,11.4,u));o.c.lookAt(0,1.75,0)}else if(mode==1){o.c.position.set(lerp(.9,.15,eo(u)),2.5,lerp(12.4,11.7,u));o.c.lookAt(0,2.25,0)}else{o.c.position.set(lerp(-3.6,-2.5,u),lerp(6.2,6.9,u),lerp(6.4,5.6,u));o.c.lookAt(0,2.0,.2)}}}
// macro statement
{const o=S.macro=mk('#08080a',28,.15);const m=new THREE.Mesh(new THREE.PlaneGeometry(5,7,1,1),new THREE.MeshStandardMaterial({map:stmt(0),roughness:.75}));m.rotation.x=-Math.PI/2;o.s.add(m);spot(o.s,'#ffbf85',24,[2.4,2.8,-3.2],[0,0,-1.4],.6,false);spot(o.s,'#7ea9e6',16,[-4,2,2],[0,0,0],.7,false);
o.f=u=>{o.c.position.set(lerp(-2.2,-1.5,u),lerp(6.1,5.5,u),lerp(4.2,3.7,u));o.c.lookAt(lerp(-1.1,-1.0,u),0,-1.35);o.c.rotation.z+=lerp(-.10,-.03,u)}}
// phones
const imgs={};const texOf=im=>{const t=new THREE.Texture(im);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;t.generateMipmaps=true;t.needsUpdate=true;return t};
function phone(tex,ar){const g=new THREE.Group(),w=2,h=w*ar,b=.085;g.add(slab(w+2*b,h+2*b,.34,.2,.05,new THREE.MeshPhysicalMaterial({color:'#20283b',metalness:.85,roughness:.28,clearcoat:.6})));const bz=face(w+2*b-.05,h+2*b-.05,.31,new THREE.MeshStandardMaterial({color:'#05060a',roughness:.4}));bz.position.z=.1005;g.add(bz);const sc=face(w,h,.25,new THREE.MeshBasicMaterial({map:tex,toneMapped:false}));sc.position.z=.103;g.add(sc);const gl=face(w,h,.25,new THREE.MeshPhysicalMaterial({color:'#000',transparent:true,opacity:.10,roughness:.05,metalness:0,clearcoat:1}));gl.position.z=.106;gl.material.blending=THREE.AdditiveBlending;g.add(gl);const cam=new THREE.Mesh(new THREE.CircleGeometry(.045,32),new THREE.MeshBasicMaterial({color:'#07080c'}));cam.position.set(0,h/2-.1,.108);g.add(cam);g.traverse(m=>{m.castShadow=true});g.sc=sc;return g}
const PTS=[[115,735],[160,733],[206,712],[256,685],[287,667],[330,650],[378,642],[420,645],[469,659],[510,682],[551,707],[600,730],[650,736],[700,730],[733,720],[780,700],[818,682],[860,662],[905,648],[968,642]],FL=[206,287,378,469,551,640,733,818,905];
const curve=new THREE.CatmullRomCurve3(PTS.map(p=>new THREE.Vector3(p[0],p[1]-200,0)));
let pathTex;
function drawPath(k){const c=pathTex._c,g=c.getContext('2d');g.drawImage(imgs.path,0,0);const L=lerp(.165,1,k),N=160;g.lineCap='round';if(k>0){g.fillStyle='#fff';g.beginPath();g.arc(256,485,20,0,7);g.fill();g.strokeStyle='#E4E7F0';g.lineWidth=13;g.beginPath();for(let i=20;i<=36;i++){const p=curve.getPointAt(i/N);i>20?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y)}g.stroke();g.fillStyle='#fff';g.strokeStyle='#567470';g.lineWidth=13;g.beginPath();for(let i=0;i<=N*L;i++){const p=curve.getPointAt(Math.min(1,i/N));i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y)}const q=curve.getPointAt(L);g.lineTo(q.x,q.y);g.stroke();g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1.6;g.setLineDash([4,8]);g.stroke();g.setLineDash([]);
 FL.forEach((x,i)=>{if(i&&q.x>x){g.fillStyle='#2F7D74';const y=curve.points[0]&&PTS.reduce((a,p)=>Math.abs(p[0]-x)<Math.abs(a[0]-x)?p:a)[1]-200;g.beginPath();g.moveTo(x+1,y-37);g.lineTo(x+23,y-31);g.lineTo(x+1,y-24);g.fill()}});
 g.shadowColor='rgba(20,30,50,.35)';g.shadowBlur=10;g.fillStyle='#567470';g.beginPath();g.arc(q.x,q.y,15,0,7);g.fill();g.shadowBlur=0;g.fillStyle='#fff';g.beginPath();g.arc(q.x,q.y,11,0,7);g.fill();g.fillStyle='#27344F';g.beginPath();g.arc(q.x,q.y,5,0,7);g.fill();
 const n=FL.filter(x=>q.x>x).length;g.fillStyle='#E2EAE9';g.beginPath();g.roundRect(689,167,316,62,31);g.fill();g.fillStyle='#34524e';g.font='600 27px Inter';g.fillText(n+' of 9 flags reached',716,205)}pathTex.needsUpdate=true}
function initPhones(){const o=S.phone=mk(null,28,.9);pathTex=cv(imgs.path.width,imgs.path.height,g=>g.drawImage(imgs.path,0,0));const A=k=>imgs[k].height/imgs[k].width;
 o.p=['plan','log','path','home','demo'].map(k=>phone(k=='path'?pathTex:texOf(imgs[k]),A(k)));o.b=phone(texOf(imgs.home),A('home'));o.s.add(o.b,...o.p);
 spot(o.s,'#fff4e6',120,[4,6,7],[0,0,0],.6,false);spot(o.s,'#9fd8cf',90,[-6,1,-3],[0,0,0],.8,false);spot(o.s,'#cfdcff',60,[5,-3,-4],[0,0,0],.8,false);
 o.f=(m,u)=>{o.b.visible=m==3;o.p.forEach((p,i)=>p.visible=i==m);o.a=o.p[m];const e=ex(P(u,0,.45));
  if(m==0){o.a.position.set(lerp(1.6,.15,e),lerp(-2,-.95,e)+u*.12,0);o.a.rotation.set(lerp(-.5,-.22,e),lerp(-1.1,-.46,e)+u*.14,lerp(.35,.12,e)-u*.03);o.c.position.set(0,0,lerp(11.4,10.9,u))}
  if(m==1){o.a.position.set(lerp(-1.6,.05,e),lerp(-2,-.82,e)+u*.06,0);o.a.rotation.set(lerp(-.4,-.12,e),lerp(1,.34,e)-u*.12,lerp(-.3,-.07,e));o.c.position.set(0,0,lerp(11.9,11.3,u))}
  if(m==4){o.a.position.set(0,lerp(-3,-1.12,e)+u*.08,0);o.a.rotation.set(lerp(-.6,-.10,e),lerp(-.5,-.20,e)+u*.34,lerp(.1,.03,e));o.c.position.set(0,0,lerp(12.2,11.6,u))}
  if(m==2){drawPath(eio(P(u,.08,.8)));o.a.position.set(lerp(-.32,.32,eio(u))*-.7,-1.55,0);o.a.rotation.set(-.30,lerp(.30,-.26,eio(u)),lerp(.06,-.05,u));o.c.position.set(0,0,lerp(7.9,7.3,u))}
  if(m==3){o.a.position.set(lerp(-3.4,-.98,e),-.75-.05*u,-.3);o.a.rotation.set(-.08,lerp(1.2,.42,e)-u*.08,.06);o.b.position.set(lerp(3.4,1.0,e),-1.25+.05*u,.35);o.b.rotation.set(-.08,lerp(-1.2,-.40,e)+u*.08,-.06);o.c.position.set(0,0,lerp(14.8,14.2,u))}
  o.c.lookAt(0,0,0)}}
// ---- DOM text
const caps=[];const layer=$('#caps');
function cap(a,b,o,words){const d=document.createElement('div');d.className='cap '+(o.c||'');d.style.top=(o.y||960)+'px';d.style.fontSize=(o.s||92)+'px';d.innerHTML=words.map(w=>w[0]=='|'?'<br>':`<span class="${w[2]||''}">${w[0]}</span>`).join(' ');layer.append(d);const sp=[...d.querySelectorAll('span')];const ws=words.filter(w=>w[0]!='|');caps.push(t=>{const on=t>=a*B&&t<b*B;d.style.display=on?'block':'none';if(!on)return;ws.forEach((w,i)=>{const k=ex(P(t,w[1]*B,w[1]*B+.52)),s=sp[i];s.style.opacity=t<w[1]*B?0:cl(k*1.6);s.style.transform=`translateY(${(1-k)*38}px) scale(${1.12-.12*k})`;s.style.filter=k<.98?`blur(${(1-k)*14}px)`:'none'})})}

const caps2=[];function C(k,ws,end,o={}){const S0=T[k].w[ws.find(w=>w[0]!='|')[1]]-.04;cap(S0/B,end/B,{y:400,s:88,c:o.c||''},ws.map(w=>w[0]=='|'?w:[w[0],(T[k].w[w[1]]-.04)/B,w[2]]))}
const X=(k,i)=>T[k].w[i]-.04, dk={c:'dk'};
const Z={paper:X('l1',3),stack:X('l1',5),pile:X('l2',0)-.5,tiles:X('l2',3),macro:X('l3',0)-.15,black:X('l3',6),beam:X('l4',0)-.45,hero:X('l5',0)-.3,plan:X('l7',0)-.25,log:X('l8',0)-.12,path:X('l8',3),both:X('l9',0)-.2,demo:X('l10',0)-.25,end:X('l11',0)-.2};
C('l1',[['Paying',0],['off',1],['debt',2,'i'],['|'],['can',3],['feel',4]],Z.pile);
C('l2',[['Say',0],['you',1],['have',2]],Z.tiles);
C('l2',[['eight',3],['debts,',4,'i']],X('l2',5),dk);
C('l2',[['with',5],['eight',6],['different',7],['|'],['due',8,'i'],['dates.',9,'i']],Z.macro,dk);
C('l3',[['If',0],['you',1],['only',2],['pay',3],['|'],['the',4],['minimums,',5,'i']],Z.black);
C('l3',[['you’ll',6],['be',7],['paying',8],['until',9]],Z.beam);
C('l4',[['But',0],['what',1],['if',2],['|'],['you',3],['had',4],['a',5],['plan?',6,'i']],Z.hero);
C('l5',[['With',0],['a',1],['plan,',2,'i'],['and',3],['some',4],['|'],['extra',5],['each',6],['month,',7]],X('l5',8));
C('l5',[['you’re',8],['debt-free',9,'i'],['in',11]],X('l6',0));
C('l6',[['That’s',0],['almost',1],['|'],['11',2],['years',3,'i'],['sooner.',4,'i']],Z.plan);
C('l7',[['The',0],['Debt',1],['Payoff',2],['Tracker',3],['|'],['builds',4],['that',5],['plan',6,'i'],['for',7],['you.',8]],Z.log,dk);
C('l8',[['Log',0],['each',1],['payment,',2,'i']],Z.path,dk);
C('l8',[['and',3],['watch',4],['yourself',5],['get',6],['|'],['closer',7],['to',8],['debt-free.',9,'i']],Z.both,dk);
C('l9',[['Sharing',0],['debts?',1],['|'],['Link',2],['both',3,'i'],['your',4],['phones.',5]],Z.demo,dk);
C('l10',[['Try',0],['the',1],['free',2,'i'],['demo',3,'i'],['first.',4],['|'],['No',5],['sign-up',6],['needed.',8]],Z.end,dk);
C('l11',[['If',0],['you',1],['like',2],['it,',3],['|'],['pay',4],['once,',5,'i'],['and',6],['it’s',7],['yours.',8]],X('l11',9));
C('l11',[['No',9],['subscription.',10,'i']],T.end+1);
// tiles
const tl=$('#tiles');DEBTS.forEach((d,i)=>{const e=document.createElement('div');e.className='tile';e.innerHTML=`<i style="background:${d[3]}"></i><b>${d[0]}</b><s class="v1">${d[1]}</s><s class="v2">Due the ${d[2]}</s>`;tl.append(e)});const tiles=[...tl.children];
function tilesAt(t){const x=(t-Z.tiles)/.74,fl=(X('l2',8)-.25-Z.tiles)/.74,cz=(Z.macro-Z.tiles)/.74;tiles.forEach((e,i)=>{const c=i%2,r=i>>1,k=back(P(x,.05+i*.14,.75+i*.14)),o=ex(P(x,cz-.55,cz+.05));const X=90+c*460,Y=600+r*218;const cx=lerp(X,320,o),cy=lerp(Y,900,o);const j=Math.sin(t*1.7+i)*5;e.style.transform=`translate(${cx}px,${cy+(1-k)*260+j}px) rotate(${(1-k)*(c?14:-14)}deg) scale(${lerp(.7,1,k)*(1-.55*o)})`;e.style.opacity=cl(P(x,.05+i*.14,.25+i*.14))*(1-P(x,cz-.15,cz+.05));const f=P(x,fl+i*.07,fl+.45+i*.07);e.style.setProperty('--r',f<.5?`${f*180}deg`:`${(f-1)*180}deg`);e.classList.toggle('two',f>=.5)})}
// statement scroll
$('#rows').innerHTML=Array.from({length:60},(_,i)=>{const m=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][i%12];return `<div><u>${m} ${2027+Math.floor(i/12)}</u><span>Minimum payment</span><b>${MIN[(i*3)%8]}</b></div>`}).join('');
// odometer
const YR=$('#yr');function year(v,mon,mk){const f=v-Math.floor(v),a=Math.floor(v),p=1920;YR.innerHTML='';const n=String(a),m=String(a+1);let h='';for(let i=0;i<4;i++){const ch=n[i],nx=m[i];const go=ch!=nx?eio(P(f,.35,1)):0;h+=`<span class="dg"><em style="transform:translateY(${-go*100}%)">${ch}</em><em style="transform:translateY(${100-go*100}%)">${nx}</em></span>`}YR.innerHTML=h;$('#mon').textContent=mon}
// end dots
const ec=$('#dots').getContext('2d');function road(s){const y=2020-s*2140;return[540+Math.sin(s*7.2+.6)*330*(1-.35*s),y]}
const RP=Array.from({length:220},(_,i)=>road(i/219));
const GR=[];for(let y=12;y<1920;y+=24)for(let x=12;x<1080;x+=24){let b=1e9,bi=0;RP.forEach((p,i)=>{const d=(p[0]-x)**2+(p[1]-y)**2;if(d<b){b=d;bi=i}});GR.push([x,y,Math.sqrt(b),bi/219,rnd(x*3.1+y*7.7)])}
function dots(t){const u=t-Z.end;ec.fillStyle='#0E1524';ec.fillRect(0,0,W,H);const head=eio(P(u,.05,1.7))*1.08;GR.forEach(([x,y,d,s,r])=>{const w=95+60*r;const on=s<head?Math.exp(-(d*d)/(w*w)):0;const lead=Math.exp(-((s-head)**2)/.002)*Math.exp(-(d*d)/16000)*(u<1.5?.8:0);const tw=.55+.45*Math.sin(t*3+r*40);const mid=1-.86*Math.exp(-((y-880)**2)/(2*250**2));let a=(.07+on*.95*tw)*mid+lead;if(a<.03)return;const z=2.2+on*5.2*(.6+.4*r)*mid+lead*3;ec.globalAlpha=cl(a);ec.fillStyle=lead>.35?'#fff':r>.82?'#E9C98B':r>.45?'#8CCFC2':'#4FA396';ec.beginPath();ec.arc(x,y,z,0,7);ec.fill()});ec.globalAlpha=1}
const scr=(el,txt,k)=>{const n=Math.floor(txt.length*k),C='$%&/=?+#08';el.textContent=k<=0?'':txt.slice(0,n)+(k<1?[...txt.slice(n,n+4)].map((c,i)=>c==' '?' ':C[Math.floor(rnd(n*7+i+Math.floor(k*60))*C.length)]).join(''):'')};
const show=(id,on)=>{$(id).style.display=on?'block':'none'};
const ORD=['cards','paper','stack','pile','tiles','macro','black','beam','hero','plan','log','path','both','demo','end'];Z.cards=0;
const DK=['cards','paper','stack','pile','macro'],PH=['plan','log','path','both','demo'];
window.END=T.end;window.setT=t=>{let i=0;ORD.forEach((k,j)=>{if(t>=Z[k])i=j});const n=ORD[i],t0=Z[n],t1=i<14?Z[ORD[i+1]]:T.end,u=(t-t0)/(t1-t0),b=t-t0;
 const dkS=DK.includes(n),ph=PH.indexOf(n);show('#gl',dkS||ph>=0);show('#white',n=='tiles');show('#black',n=='black');show('#q',n=='beam');show('#hero',n=='hero');show('#sky',ph>=0);show('#end',n=='end');show('#yrw',n=='black'||n=='hero');show('#ts',dkS&&n!='stack'&&n!='macro');show('#vig',dkS||n=='black');
 const r=(o,...a)=>{o.f(...a);R.render(o.s,o.c)};
 if(n=='cards')r(S.cards,.15+u*.85);if(n=='paper')r(S.paper,.1+b*.55);if(n=='stack')r(S.desk,cl(b/2.8),1);if(n=='pile')r(S.desk,u,2);if(n=='macro')r(S.macro,u);
 $('#tap').style.display='none';
 if(ph>=0){R.setClearColor(0,0);r(S.phone,ph,u);const tap=(o,px,py,im,k)=>{const tp=$('#tap');if(k<=0||k>=1)return;const v=new THREE.Vector3(lerp(-1,1,px/im.width),lerp(1,-1,py/im.height)*im.height/im.width,.11).applyMatrix4(o.matrixWorld).project(S.phone.c);tp.style.display='block';tp.style.left=(v.x*.5+.5)*W+'px';tp.style.top=(-v.y*.5+.5)*H+'px';tp.style.transform=`translate(-50%,-50%) scale(${.3+1.2*eo(k)})`;tp.style.opacity=1-k};
  if(n=='log')tap(S.phone.a,920,1924,imgs.log,P(t,X('l8',2),X('l8',2)+.5));if(n=='demo')tap(S.phone.a,520,137,imgs.demo,P(t,X('l10',2),X('l10',2)+.55))}
 if(n=='tiles')tilesAt(t);
 if(n=='black'){$('#rows').style.transform=`translateY(${-b*290-b*b*25}px)`;$('#black').style.setProperty('--o',.16);const a0=Z.black+.1,a1=X('l3',11)+.1;const k=eo(P(t,a0,a1));year(2027+12*k,'October');$('#yrw').className='red';const z=ex(P(b,0,.4));$('#yrw').style.transform=`scale(${.82+.18*z+.012*b})`;$('#yrw').style.opacity=z;$('#sub').textContent='12 years 11 months · sample data';$('#sub').style.opacity=P(t,a1,a1+.25)}
 if(n=='beam'){const k=eio(u);$('#beam').style.transform=`scaleX(${.02+k*.35+Math.pow(k,14)*14})`;$('#beam').style.opacity=.35+.65*k}
 if(n=='hero'){const a0=X('l5',8),a1=X('l5',13)+.05;const k=eio(P(t,a0,a1));year(2039-11*k,'October');$('#yrw').className='grn';$('#mon').textContent=k<.5?'October':'December';const p=ex(P(t,a1,a1+.5));$('#yrw').style.opacity=1;$('#yrw').style.transform=`scale(${.96+.04*ex(P(b,0,.5))+.05*p})`;$('#sub').textContent=k<1?'12 years 11 months · sample data':'2 years 1 month · sample data';$('#sub').style.opacity=k<1?1-P(t,a0,a0+.2):P(t,a1+.05,a1+.3);$('#hero').style.setProperty('--k',.12+.88*eio(P(t,a0,a1+.1)));$('#ring').style.transform=`translate(-50%,-50%) scale(${p*3.2})`;$('#ring').style.opacity=t<a1?0:(1-p)*.8}
 if(n=='end'){dots(t);const l=(q,a)=>{const k=ex(P(b,a,a+.8));const e=$(q);e.style.opacity=k;e.style.transform=`translateY(${(1-k)*46}px)`;e.style.filter=k<.98?`blur(${(1-k)*12}px)`:'none'};l('#e1',.5);l('#e2',.75);l('#e3',1.5);l('#e5',2.6);scr($('#e4'),'etsy.com/shop/MethodNMargins',P(b,2,3.2))}
 caps.forEach(f=>f(t));
 const pu=1-ex(P(b,0,.6));$('#st').style.transform=`scale(${1+(i&&n!='hero'&&n!='end'&&ph<0||n=='path'||n=='both'?pu*.03:0)})`;$('#fl').style.opacity=n=='hero'?(1-eo(P(b,0,.6)))*.9:n=='tiles'||n=='plan'?(1-P(b,0,.15))*.7:dkS&&i?(1-P(b,0,.09))*.16:0;
 const g=Math.floor(t*24);$('#gr').style.backgroundPosition=`${rnd(g)*512}px ${rnd(g+5)*512}px`;$('#gr').style.opacity=dkS||n=='black'?.16:.06};
(async()=>{await Promise.all(['400 20px Inter','500 20px Inter','600 20px Inter','700 20px Inter','800 20px Inter','italic 400 20px IS'].map(f=>document.fonts.load(f)));for(const k of['home','plan','log','path','demo']){imgs[k]=new Image();imgs[k].src='img/'+k+'.png';await imgs[k].decode()}
 [S.cards,S.paper,S.desk,S.macro].forEach(o=>o.s.traverse(m=>{[].concat(m.material||[]).forEach(q=>{if(q.map&&q.map._r)0})}));initPhones();const n=$('#gr');const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d'),d=g.createImageData(512,512);for(let i=0;i<d.data.length;i+=4){const v=rnd(i*.37)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);n.style.backgroundImage=`url(${c.toDataURL()})`;window.setT(0);window.ready=1})();
