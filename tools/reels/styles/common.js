import T from './time.json';
export {T};export const W=1080,H=1920;export const w=(l,i)=>T[l].w[i];
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,3),eio=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,ex=k=>k>=1?1:1-Math.pow(2,-10*k),back=(k,c=1.7)=>k<=0?0:1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2),rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)},$=q=>document.querySelector(q);
const B='|';
export const CAP=[
['l1',[['You',0],['paid',1],['$97.',2,'h']],()=>w('l1',5)],
['l1',[['But',5],['your',6],['debt',7],['only',8],B,['went',9],['down',10],['$32.',11,'h']],()=>w('l2',0)-.12],
['l2',[['So',0],['where',1],['did',2],B,['the',3],['other',4],['$65',5,'h'],['go?',7]],()=>w('l3',0)-.12],
['l3',[['Interest.',0,'h']],()=>w('l3',1)],
['l3',[['Your',1],['card',2],['charges',3],B,['about',4],['24%',5,'h'],['a',8],['year.',9]],()=>w('l3',10)],
['l3',[['On',10],['this',11],['balance,',12],B,['that’s',13],['$65',14,'h'],['a',17],['month.',18]],()=>w('l4',0)-.12],
['l4',[['And',0],['interest',1],['takes',2],B,['its',3],['cut',4],['first.',5,'h']],()=>w('l4',6)],
['l4',[['Only',6],['what’s',7],['left',8],B,['pays',9],['off',10],['your',11],['debt.',12,'h']],()=>w('l5',0)-.12],
['l5',[['So',0],['here’s',1],['the',2],['trick.',3,'h']],()=>w('l5',4)],
['l5',[['Pay',4],['$50',5,'h'],['extra,',7]],()=>w('l5',8)],
['l5',[['and',8],['all',9,'h'],['of',10],['it',11],B,['goes',12],['to',13],['your',14],['debt.',15]],()=>w('l6',0)-.1],
['l6',[['Now',0],['it',1],['drops',2],B,['by',3],['$82,',4,'h'],['not',7],['$32.',8]],()=>w('l7',0)-.15],
['l7',[['The',0],['Debt',1],['Payoff',2],['Tracker',3],B,['shows',4],['you',5],['which',6],['debt',7,'h'],B,['to',8],['put',9],['it',10],['on.',11]],()=>w('l7',12)-.1]];
export function caps(style){const L=$('#caps');return CAP.map(([l,ws,end])=>{const d=document.createElement('div');d.className='cap';d.innerHTML=ws.map(x=>x===B?'<br>':`<span class="${x[2]||''}"><b>${x[0]}</b></span>`).join(' ');L.append(d);const sp=[...d.querySelectorAll('span')],q=ws.filter(x=>x!==B),e=end();return t=>{const on=t>=w(l,q[0][1])-.06&&t<e;d.style.display=on?'block':'none';if(on)q.forEach((x,i)=>style(sp[i],P(t,w(l,x[1])-.05,.32),x[2]))}})}
export const load=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=s});
export async function boot(fonts,imgs,init){await Promise.all(fonts.map(f=>document.fonts.load(f)));const I={};for(const k of imgs)I[k]=await load('img/'+k+'.png');init(I);window.setT(0);window.ready=1}
