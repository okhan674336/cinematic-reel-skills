from playwright.sync_api import sync_playwright
import subprocess,time,contextlib,os
ROOT=os.path.dirname(os.getcwd());PORT=os.environ.get('FILM_PORT','8123');FILM=os.path.basename(os.getcwd())+'/film.html'
@contextlib.contextmanager
def page(url,w=960,h=540,raf=True,log=True):
    s=subprocess.Popen(["python3","-m","http.server",PORT,"-d",ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
            pg=b.new_page(viewport={"width":w,"height":h});pg.set_default_timeout(280000)
            if log:
                pg.on("console",lambda m:print("LOG",m.text[:1200],flush=True) if m.type in("error",) else None);pg.on("pageerror",lambda e:print("ERR",e,(e.stack or'')[:400],flush=True))
            if not raf:pg.add_init_script("window.requestAnimationFrame=f=>1")
            pg.goto(f"http://localhost:{PORT}/"+url);pg.wait_for_function("window.ready",polling=200,timeout=200000);yield pg;b.close()
    finally:s.kill()
