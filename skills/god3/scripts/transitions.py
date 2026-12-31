#!/usr/bin/env python3
"""Camera transitions: the camera itself flies from one shot into the next. No editing effects live here.
  transitions.py list [GROUP]      groups: through ride match swing scale time close plain
  transitions.py find WORDS        search in names, meanings, places where the join hides
  transitions.py pick WORDS        three choices for this moment, for example: pick inside hand, pick rope below, pick heat
How to build them: references/film/20-camera-transitions.md and assets/kit (camera.js, example-journey)."""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent.parent
LAB = ["means", "camera", "join", "build", "sound", "frames", "danger"]
def load(f="transitions.txt"):
    P, g, ab = [], "", ""
    for l in (HERE / "assets" / f).read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): g, ab = [x.strip() for x in l[1:].split("|", 1)]
        elif l.strip() and not l.startswith("#"): P.append([g, ab] + [x.strip() for x in l.split(" | ")])
    return P
def show(L, lab):
    k = None
    for p in L:
        if p[0] != k: k = p[0]; print(f"\n{k.upper()}: {p[1]}")
        print(f"  {p[2]}"); [print(f"      {n:8}: {v}") for n, v in zip(lab, p[3:])]
def main(a):
    if a[:1] == ["list"]: P = load(); show([p for p in P if len(a) < 2 or p[0] == a[1]] or P, LAB)
    elif a[:1] == ["find"] and len(a) > 1: show([p for p in load() if all(x.lower() in " ".join(p).lower() for x in a[1:])], LAB)
    elif a[:1] == ["pick"] and len(a) > 1:
        W = [x.lower().rstrip("s") for x in a[1:] if len(x) > 2]; S = sorted(((sum(3 * (x in (p[2] + p[3]).lower()) + (x in " ".join(p[4:]).lower()) for x in W), -i, p) for i, p in enumerate(load())), reverse=True); show([p for s, _, p in S[:3] if s], LAB)
        if not S[0][0]: print("Nothing matches. Try: inside, below, rope, heat, hand, behind, huge, small, water, why, time.")
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
