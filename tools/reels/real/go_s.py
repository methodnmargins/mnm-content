from st import *
J=[('wide','0',[]),('glide','0',[]),('box','0',[]),('box','1',['warn']),('row1','0',['warn']),('row1','1',['warn','y13']),('row2','0',['warn','y13']),('row2','1',['warn','y13','y3']),('both','0',['warn','y13','y3']),('both','1',['warn','y13','y3','c13','c3']),('end','0',['warn','y13','y3','c13','c3'])]
with sync_playwright() as p:
    b,g=page(p,'s.html?s=1.25')
    json.dump({'box':g.evaluate("proj('box','warn')"),'row1':g.evaluate("proj('row1','y13')"),'row2':g.evaluate("proj('row2','y3')"),'both':[g.evaluate("proj('both','c13')"),g.evaluate("proj('both','c3')")]},open('S/proj.json','w'))
    for k,v,m in J:
        t=time.time();save(g.evaluate('([k,m])=>still(k,m,52)',[k,m]),f'S/{k}{v}.jpg');print(k,v,round(time.time()-t,1),flush=True)
    b.close();print('DONE')
