from st import *
FPS=24
with sync_playwright() as p:
    b,g=page(p,'r.html?s=1.25&n=8');n=int(27.5*FPS);F=[g.evaluate('feed(%f)'%(i/FPS)) for i in range(n+1)];st=[];seq=[]
    for i in range(n):
        t=i/FPS;f0,f1=round(F[i],1),round((F[i]+F[i+1])/2 if F[i+1]!=F[i] else F[i],1);tr=round(max(0,min(1,(t-24.6)/.13)),2);k=(f0,f1,tr)
        if k not in st: st.append(k)
        seq.append(st.index(k))
    json.dump({'seq':seq,'feed':F},open('Rr/seq.json','w'));print('states',len(st),flush=True);t=time.time()
    for i,(a,c,tr) in enumerate(st):
        save(g.evaluate('([a,b,c,n])=>state(a,b,c,n)',[a,c,tr,9 if a==c else 6]),f'Rr/{i:03d}.jpg')
        if i%10==0: print(i,round(time.time()-t),flush=True)
    b.close();print('DONE',flush=True)
