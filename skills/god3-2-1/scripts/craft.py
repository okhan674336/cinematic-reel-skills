#!/usr/bin/env python3
"""Camera moves and psychology, by feeling.
  craft.py moves [GROUP | find WORDS]      closer away around with across height hidden still
  craft.py mind  [GROUP | find WORDS]      stop stay feel understand remember share
  craft.py pick WORDS                      best moves, transitions and tactics for one moment, together"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from transitions import load, show, LAB
M = ["feels", "goes", "code", "use for", "danger"]; Y = ["mind", "picture", "camera", "sound", "evidence", "limit"]
def best(P, W, n): return [p for s, _, p in sorted(((sum(3 * (x in (p[2] + " " + p[3]).lower()) + (x in " ".join(p).lower()) for x in W), -i, p) for i, p in enumerate(P)), reverse=True)[:n] if s]
def main(a):
    if a[:1] in (["moves"], ["mind"]):
        P = load("moves.txt" if a[0] == "moves" else "psychology.txt"); b = a[1:]
        if b[:1] == ["find"]: P = [p for p in P if all(x.lower() in " ".join(p).lower() for x in b[1:])]
        elif b: P = [p for p in P if " ".join(b).lower().replace("height", "up and down") in (p[0].lower(), p[2].lower())]
        show(P, M if a[0] == "moves" else Y); print(f"\n{len(P)} entries")
    elif a[:1] == ["pick"] and len(a) > 1:
        W = [x.lower().rstrip("s") for x in a[1:] if len(x) > 2]
        for t, f, l, n in (("CAMERA", "moves.txt", M, 3), ("TRANSITION OUT", "transitions.txt", LAB, 2), ("PSYCHOLOGY AND SOUND", "psychology.txt", Y, 2)): print(f"\n===== {t}"); show(best(load(f), W, n), l)
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
