"""Opens the film in a hidden browser. Run on its own, it only tests that a browser starts."""
import base
import contextlib, functools, os, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.getcwd())
FILM = os.path.basename(os.getcwd()) + '/film.html'
SOFT = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']  # the processor draws: slow, works everywhere
CHIP = ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist']  # Windows graphics chip: about 100 times faster on the submarine reel
WHO = """()=>{const g=document.createElement('canvas').getContext('webgl2');if(!g)return'';
 const e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):''}"""


class Files(SimpleHTTPRequestHandler):
    # Windows can report .js as plain text, and browsers refuse to run that as a module
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.json': 'application/json'}

    def log_message(self, *a):
        pass


def launch(p, args=None):
    """Playwright's own Chromium first, then the Edge or Chrome that is already installed."""
    errors = []
    for channel in (None, 'msedge', 'chrome'):
        try:
            return p.chromium.launch(args=args or SOFT, **({'channel': channel} if channel else {}))
        except Exception as e:
            errors.append(f'{channel or "chromium"}: {str(e).splitlines()[0]}')
    raise RuntimeError('No browser could start. ' + ' | '.join(errors))


def drawer():
    """'1' = graphics chip, '0' = processor. Tested once, then remembered for this run and its workers. Set FILM_GPU=0 or 1 to decide yourself."""
    if os.environ.get('FILM_GPU') not in ('0', '1'):
        name = ''
        if os.name == 'nt':
            try:
                with sync_playwright() as p:
                    b = launch(p, CHIP)
                    try:
                        name = b.new_page(viewport={'width': 64, 'height': 64}).evaluate(WHO)
                    finally:
                        b.close()
            except Exception:
                name = ''
        soft = not name or any(k in name for k in ('SwiftShader', 'llvmpipe', 'Basic Render'))
        os.environ['FILM_GPU'] = '0' if soft else '1'
    return os.environ['FILM_GPU']


@contextlib.contextmanager
def page(url, w=960, h=540, raf=True, log=True):
    # port 0 = any free port, so two workers or two reels never collide
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Files, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        args = CHIP if drawer() == '1' else SOFT
        with sync_playwright() as p:
            b = launch(p, args)
            try:
                pg = b.new_page(viewport={'width': w, 'height': h})
                pg.set_default_timeout(280000)
                if log:
                    pg.on('console', lambda m: print('LOG', m.text[:1200], flush=True) if m.type == 'error' else None)
                    pg.on('pageerror', lambda e: print('ERR', e, (e.stack or '')[:400], flush=True))
                if not raf:
                    pg.add_init_script('window.requestAnimationFrame=f=>1')
                pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/' + url)
                pg.wait_for_function('window.ready', polling=200, timeout=200000)
                yield pg
            finally:
                b.close()
    finally:
        srv.shutdown()
        srv.server_close()


if __name__ == '__main__':
    who = drawer()
    with sync_playwright() as p:
        launch(p, CHIP if who == '1' else SOFT).close()
    print('browser starts; pictures are drawn by the', 'graphics chip' if who == '1' else 'processor')
