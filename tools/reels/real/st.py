import sys,os,base64,json,time
from playwright.sync_api import sync_playwright
def page(p,u):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1080,'height':1920});g.set_default_timeout(600000);g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',str(e)[:300]));g.goto('file://'+os.path.abspath(u.split('?')[0])+('?'+u.split('?')[1] if '?' in u else ''));g.wait_for_function('window.ready',timeout=120000);return b,g
def save(u,f):open(f,'wb').write(base64.b64decode(u.split(',')[1]))
