import sys,time,base64,json
from playwright.sync_api import sync_playwright
def open_page(p,w=1080,q=''):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':400,'height':700}); pg.on('console',lambda m:print('>',m.text[:600]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'http://localhost:8123/index.html?w={w}{q}'); pg.wait_for_function('window.ready===true',timeout=120000); return b,pg
if __name__=='__main__':
    st=json.load(open(sys.argv[1])); W=int(sys.argv[2]) if len(sys.argv)>2 else 540
    with sync_playwright() as p:
        t=time.time();b,pg=open_page(p,W);print('load',round(time.time()-t,1))
        for k,s in st.items():
            t=time.time();pg.evaluate('s=>drawState(s)',s);d=pg.evaluate('grab(.9)');open(f'stills/{k}.jpg','wb').write(base64.b64decode(d.split(',')[1]));print(k,round(time.time()-t,2),pg.evaluate('stats()'))
        b.close()
