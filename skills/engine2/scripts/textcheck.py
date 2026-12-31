"""Find text that overlaps other text or leaves the safe area, through the whole film. usage: textcheck.py [step=0.1]
Only the words are drawn, not the 3D picture, so it takes seconds. Run asm.py first (any size).
Exit 1 means something must move. "behind buttons" and "almost touching" are warnings: look at that shot.
It cannot see whether a label hides the machine itself; look at the stills for that."""
import base
import json, sys
from pw import page, FILM

LEFT, RIGHT, TOP, BOTTOM = 40, 1040, 230, 1540
JS = """step=>{const out=[];for(let i=0;i*step<film.DUR;i++){const t=i*step;
 out.push([t,film.text(t).filter(q=>q.a>.3).map(q=>[q.k,q.s,...q.b])])}return out}"""


def problems(items):
    """items: [kind, text, x0, y0, x1, y1]. Returns (serious, message) pairs."""
    r = []
    for i, (k, s, x0, y0, x1, y1) in enumerate(items):
        if x0 < LEFT or x1 > RIGHT or y0 < TOP or y1 > BOTTOM:
            r.append((True, f'outside the safe area: {k} "{s}"'))
        elif k != 'caption' and x1 > 950 and y1 > 1050:
            r.append((False, f'behind buttons: {k} "{s}"'))
        for k2, s2, a0, b0, a1, b1 in items[i + 1:]:
            if k == k2 == 'caption':
                continue
            w, h = min(x1, a1) - max(x0, a0), min(y1, b1) - max(y0, b0)
            if w > 4 and h > 4:
                r.append((True, f'overlap: {k} "{s}" with {k2} "{s2}"'))
            elif k != k2 and w > -14 and h > -14:
                r.append((False, f'almost touching: {k} "{s}" and {k2} "{s2}"'))
    return r


def group(samples, step):
    """Merge the same message in neighbouring samples into one time range. Counting numbers are treated as one text."""
    seen = {}
    for t, items in samples:
        for serious, msg in problems(items):
            key = ''.join('#' if c.isdigit() else c for c in msg).replace('#,', '#')
            while '##' in key:
                key = key.replace('##', '#')
            runs = seen.setdefault((serious, key), [])
            if runs and t - runs[-1][1] < step * 1.6:
                runs[-1][1] = t
            else:
                runs.append([t, t, msg])
    return sorted((a, b, serious, msg) for (serious, _), runs in seen.items() for a, b, msg in runs)


if __name__ == '__main__':
    step = float(sys.argv[1]) if len(sys.argv) > 1 else .1
    with page(FILM, raf=False) as pg:
        found = group(pg.evaluate(JS, step), step)
    base.write('text_check.json', json.dumps(found, ensure_ascii=False, indent=1))
    for a, b, serious, msg in found:
        print(f"{'FIX ' if serious else 'look'} {a:5.1f}-{b:4.1f} s  {msg}")
    bad = sum(x[2] for x in found)
    print(f'{bad} to fix, {len(found) - bad} to look at' if found else 'TEXT IS CLEAR')
    sys.exit(bool(bad))
