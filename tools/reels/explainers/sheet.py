# contact sheet: one frame just before each scene change / caption change
import sys,os,math
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import io
ns=sys.argv[1].split(',');step=float(sys.argv[2]) if len(sys.argv)>2 else 1.5
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    for n in ns:
        pg=b.new_page(viewport={'width':1080,'height':1920});er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.goto('file://'+os.path.abspath('r.html')+'?n='+n)
        try: pg.wait_for_function('window.ready',timeout=8000)
        except Exception: print(n,'ERR',er[:3]);continue
        over=pg.evaluate("""()=>{const o=[];document.querySelectorAll('.cap').forEach(d=>{const v=d.style.display;d.style.display='block';d.querySelectorAll('span').forEach(s=>{const r=s.getBoundingClientRect();if(r.left<34||r.right>1046)o.push(d.innerText)});d.style.display=v});return [...new Set(o)]}""")
        E=pg.evaluate('END');ts=[0.0]+[round(step*i+step*.8,2) for i in range(int(E/step))];ims=[]
        for t in ts:
            try: pg.evaluate(f'setT({t})')
            except Exception as e: er.append(str(t)+' '+str(e)[15:110])
            i=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=85))).resize((300,533));ImageDraw.Draw(i).text((6,6),str(t),fill='red');ims.append(i)
        c=10;o=Image.new('RGB',(c*304,math.ceil(len(ims)/c)*537),'grey')
        for k,i in enumerate(ims):o.paste(i,(k%c*304,k//c*537))
        o.save(f'out/s{n}.jpg',quality=88);print(n,'END',E,'frames',len(ims),'overflow',over,'errs',sorted(set(er))[:4]);pg.close()
    b.close()
