"""Full render. Draws only missing frames, so it is safe to stop and run again until it prints ALL DONE.
usage: render.py [SECONDS_TO_RUN=540] [--workers N]     start or carry on
       render.py --redo FROM TO [SECONDS_TO_RUN]        redraw only this part of the film (seconds), after changing a shot there
       render.py --fresh [SECONDS_TO_RUN]               throw away all frames and start over

ALL DONE is printed only after every frame has been counted, never from a log. A worker that crashes is started again.
If film.html changed after the frames were drawn, it stops and asks which part to redo, so old and new pictures never mix.
The graphics chip draws when there is one (minutes instead of hours); FILM_GPU=0 forces the processor. One film is always drawn by one of them."""
import base
import argparse, glob, hashlib, json, math, os, subprocess as sp, sys, time

from pw import drawer

STAMP = 'fr/film.sha'


def free_gb():
    """Free memory, to choose one worker on a small computer."""
    try:
        if os.name == 'nt':
            import ctypes

            class M(ctypes.Structure):
                _fields_ = [('n', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [(x, ctypes.c_ulonglong) for x in 'abcdefg']
            m = M()
            m.n = ctypes.sizeof(M)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return m.b / 2 ** 30
        return next(int(l.split()[1]) for l in open('/proc/meminfo') if l.startswith('MemAvailable')) / 2 ** 20
    except Exception:
        return 99


def film_hash():
    h = hashlib.sha256()
    for f in ('film.html', 'timeline.json'):
        with open(f, 'rb') as s:
            h.update(s.read())
    return h.hexdigest()


def frame(i):
    return f'fr/{i:04d}.jpg'


def missing(n):
    return [i for i in range(n) if not (os.path.exists(frame(i)) and os.path.getsize(frame(i)) > 0)]


def drop(paths):
    for p in paths:
        if os.path.exists(p):
            os.remove(p)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('seconds', nargs='?', type=float, default=540)
    a.add_argument('--workers', type=int)
    a.add_argument('--redo', nargs=2, type=float, metavar=('FROM', 'TO'))
    a.add_argument('--fresh', action='store_true')
    a = a.parse_args()
    if not os.path.exists('film.html'):
        sys.exit('No film.html here. Run asm.py 1080 1920 4 first.')
    n = round(json.loads(base.read('timeline.json'))['dur'] * 30)
    os.makedirs('fr', exist_ok=True)
    was = base.read(STAMP).split() if os.path.exists(STAMP) and glob.glob('fr/*.jpg') and not a.fresh else []
    if len(was) == 2:
        os.environ['FILM_GPU'] = was[1]  # finish with the drawer that made the other frames
    chip = drawer() == '1'
    now = film_hash() + ' ' + drawer()
    print('drawn by the', 'graphics chip' if chip else 'processor', flush=True)
    if a.fresh:
        drop(glob.glob('fr/*.jpg') + [STAMP, 'video.mp4'])
    if a.redo:
        lo, hi = max(0, math.floor(a.redo[0] * 30)), min(n, math.ceil(a.redo[1] * 30))
        if lo >= hi:
            sys.exit('--redo needs FROM smaller than TO, inside the film')
        drop([frame(i) for i in range(lo, hi)] + ['video.mp4'])
        print(f'redrawing frames {lo} to {hi - 1}')
    drawn = glob.glob('fr/*.jpg')
    if drawn and not a.redo and (not os.path.exists(STAMP) or base.read(STAMP).strip() != now):
        sys.exit('STOPPED: the film changed after these frames were drawn. Use --redo FROM TO for one changed shot, or --fresh for everything.')
    base.write(STAMP, now)
    drop([f for f in drawn if int(os.path.basename(f)[:4]) >= n] + glob.glob('fr/*.t'))  # left over from a longer cut or a stopped worker
    if missing(n):
        drop(['video.mp4'])  # it would no longer match the pictures

    q = a.workers or (1 if chip or free_gb() < 3 else 2)
    end, tries, work = time.time() + a.seconds, [0] * q, [None] * q
    try:
        while missing(n) and time.time() < end:
            for i in range(q):
                if work[i] is None or (work[i].poll() is not None and any((m // 40) % q == i for m in missing(n))):
                    if tries[i] == 4:
                        sys.exit(f'worker {i} failed 4 times. Last lines of r{i}.log:\n' + '\n'.join(base.read(f'r{i}.log').splitlines()[-6:]))
                    tries[i] += 1
                    with open(f'r{i}.log', 'w', encoding='utf-8') as log:
                        work[i] = sp.Popen([base.PY, 'rend.py', str(i), str(q)], stdout=log, stderr=sp.STDOUT)
            time.sleep(1)
        for w in work:  # all frames are there: let the workers close their browsers
            if w and not missing(n):
                try:
                    w.wait(20)
                except sp.TimeoutExpired:
                    pass
    finally:
        for w in work:
            if w and w.poll() is None:
                w.terminate()
                w.wait()
    left = missing(n)
    print('ALL DONE' if not left else 'NOT FINISHED, run render.py again', f'- {n - len(left)} of {n} frames')
    sys.exit(bool(left))


if __name__ == '__main__':
    main()
