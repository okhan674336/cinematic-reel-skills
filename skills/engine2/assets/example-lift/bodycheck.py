"""Check that nobody's arm goes through his own body: every visible person within 9 m, every 3rd frame, both arms.
Prints the worst depth in cm for each person in each shot. 0 is clear; anything over 2 is a LOOK. usage: bodycheck.py [every]"""
import base
import sys
from pw import page, FILM

n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
with page(FILM, raf=False) as pg:
    r = pg.evaluate("""n=>{const o=[];for(let i=0;i<Math.floor(film.DUR*30);i+=n){const t=i/30;film.pose(t);for(const q of film.body())o.push([t,film.shot(),...q])}return o}""", n)
W = {}; P = set()
for t, s, who, arm, d, k in r:
    P.add((s, k)); q = W.setdefault((s, who, arm, k), [d, t])
    if d > q[0]:
        W[(s, who, arm, k)] = [d, t]
bad = sorted(((s, t, who, arm, d) for (s, who, arm, k), (d, t) in W.items() if d > 2))
for s, t, who, arm, d in bad:
    print(f'LOOK shot {s + 1:2d}  {t:5.2f} s  {who} {"left" if arm == "L" else "right"} arm  {d} cm inside the body')
print(f'{len(P)} people in {len({s for s, _ in P})} shots checked,', len(bad), 'to look at')
sys.exit(bool(bad))
