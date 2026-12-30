import sys,os,subprocess,time
from playwright.sync_api import sync_playwright
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto('file://'+os.path.abspath(os.environ['PG']))
    try: pg.wait_for_function('window.ready',timeout=60000)
    except Exception as e: print('notready',errs[:5]); sys.exit(1)
    if mode=='f':
        os.makedirs('fr',exist_ok=True)
        for x in sys.argv[2].split(','):
            t0=time.time(); pg.evaluate(f'setT({float(x)})'); pg.screenshot(path=f'fr/{x}.jpg',type='jpeg',quality=90); print(x,round(time.time()-t0,2),end=' | ')
    else:
        a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; sub=int(sys.argv[5]) if len(sys.argv)>5 else 1
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(30*sub),'-c:v','mjpeg','-i','-',*(['-vf',f'tmix=frames={sub},select=eq(mod(n\\,{sub})\\,{sub-1}),setpts=N/30/TB'] if sub>1 else []),'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a*sub,z*sub): pg.evaluate(f'setT({max(0,(i-(sub-1)*.5)/30/sub)})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=94))
        ff.stdin.close(); rc=ff.wait()
        if rc==0: os.replace(out+'.tmp.mp4',out)
        print('rc',rc)
    print('errs',errs[:4]); b.close()
