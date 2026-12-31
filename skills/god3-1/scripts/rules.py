#!/usr/bin/env python3
"""The rules as a ranked tree. A lower level number always wins.
  rules.py tree [LEVEL 1-7]        the tree with numbers
  rules.py find WORDS              rules that mention the words, with reason, exception and guard
  rules.py guard ROLE              rules this role must protect
  rules.py clash NUMBER NUMBER     which of two rules wins, for example: rules.py clash 4.1.1 7.1
"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
F = pathlib.Path(__file__).resolve().parent.parent / "assets" / "rules.txt"

def load():
    out, lv, name, why, cnt = [], "", "", "", []
    for raw in F.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@"):
            h, why = [x.strip() for x in raw[1:].split("|")]; lv, name = h.split(" ", 1); cnt = []; continue
        d = (len(raw) - len(raw.lstrip())) // 2
        cnt = cnt[:d + 1] + [0] * (d + 1 - len(cnt)); cnt[d] += 1
        r, w, b, g = [x.strip() for x in raw.split("|")]
        out.append(dict(id=".".join([lv] + [str(c) for c in cnt]), lv=int(lv), level=name, about=why, d=d, r=r, w=w, b=b, g=g))
    return out

def show(x): print(f"\n{x['id']}  {x['r']}  [level {x['lv']}: {x['level']}]\n   why     : {x['w']}\n   break it: {x['b']}\n   guard   : {x['g']}")

def main(a):
    R = load(); c = a[0] if a else ""; q = " ".join(a[1:]).lower()
    if c == "tree":
        n = None
        for x in R:
            if q and str(x["lv"]) != q: continue
            if x["lv"] != n: n = x["lv"]; print(f"\nLEVEL {n}: {x['level'].upper()}. {x['about']}")
            print("  " + "   " * x["d"] + f"{x['id']} {x['r']}")
    elif c in ("find", "guard") and q:
        m = [x for x in R if (q in x["g"].lower() if c == "guard" else all(w in (x["r"] + x["w"] + x["level"]).lower() for w in q.split()))]
        for x in m: show(x)
        if not m: print("Nothing found. Try one word.")
    elif c == "clash" and len(a) == 3:
        p = {x["id"]: x for x in R}
        if a[1] not in p or a[2] not in p: print("Unknown number. See: rules.py tree"); return
        x, y = p[a[1]], p[a[2]]
        if x["lv"] == y["lv"]: print(f"Same level ({x['level']}). Prefer the one closer to the aim of this work; the director decides."); show(x); show(y); return
        w, l = (x, y) if x["lv"] < y["lv"] else (y, x)
        print(f"WINS: {w['id']} {w['r']} (level {w['lv']}, {w['level']})\nGIVES WAY: {l['id']} {l['r']} (level {l['lv']}, {l['level']})\nFirst try to keep both by changing the shot.")
    elif c == "count": print(len(R), "rules in", len({x["lv"] for x in R}), "levels")
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
