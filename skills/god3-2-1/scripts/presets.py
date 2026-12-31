#!/usr/bin/env python3
"""How the approved 3D reels were set. Context for planning; engine2 stays a separate skill and builds.
  presets.py                     groups
  presets.py list [GROUP]        names and settings
  presets.py find WORDS          search
  presets.py plan PROJECT        all settings that belonged to the reel style of lift, raptor, jet, submarine, carrier or train"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
P = []; g = about = ""
for l in (pathlib.Path(__file__).resolve().parent.parent / "assets" / "presets.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("@"): g, about = [x.strip() for x in l[1:].split("|", 1)]
    elif l.strip() and not l.startswith("#"): P.append([g, about] + [x.strip() for x in l.split(" | ")])
def show(L):
    k = None
    for g, a, n, s, u, w in L:
        if g != k: k = g; print(f"\n{g.upper()}: {a}")
        print(f"  {n}\n      set   : {s}\n      for   : {u}\n      where : {w}")
a = sys.argv[1:]
if a[:1] == ["list"]: show([p for p in P if len(a) < 2 or p[0] == a[1]] or P)
elif a[:1] == ["find"] and len(a) > 1: show([p for p in P if all(w.lower() in " ".join(p).lower() for w in a[1:])]) or None
elif a[:1] == ["plan"] and len(a) > 1 and a[1] in ("lift", "raptor", "jet", "submarine", "carrier", "train"):
    other = {"lift", "raptor", "jet", "submarine", "carrier"} - ({"lift", "carrier"} if a[1] in ("lift", "carrier") else {a[1]})
    def fits(p):
        t = " ".join(p[2:]).lower()
        if p[0] == "project": return p[2] == a[1]
        if p[0] == "people" and a[1] not in ("lift", "carrier"): return False
        return a[1] in t or not any(o in t for o in other)
    show([p for p in P if fits(p)])
else: print(__doc__); print("Groups:", ", ".join(dict.fromkeys(p[0] for p in P)), f"\n{len(P)} presets")
