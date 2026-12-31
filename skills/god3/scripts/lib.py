#!/usr/bin/env python3
"""Realism library: 121,512 entries. No internet, no installs.
  lib.py search WORDS [--max 60]        details first, then names, words, colours, places
  lib.py names WORDS | words WORDS | places WORDS     one big list only
  lib.py topics [PART]                  what each realism guide holds, with file names
  lib.py topic WORDS                    print the full section(s) whose heading matches
  lib.py material WORDS                 measured 3D values (122 materials) + how it looks
  lib.py colour "NAME"  |  lib.py near HEX [N]        shade by name, or nearest named shades
  lib.py sizes [WORD] | speeds [WORD] | lights [WORD] | water [WORD] | roughness [WORD] | albedo [WORD]
  lib.py ideas KIND [N]                 ready detail lines. KIND: metal stone wood cloth person small-water large-water machine animal food place
  lib.py prompt "SUBJECT" [--place P] [--time T] [--kind KIND] [--blocks 5,7] [--extra "a, b"] [--seed N]
"""
import sys, json, re, random, pathlib, argparse
sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB, REAL = ROOT / "assets" / "library", ROOT / "references" / "realism"
J = lambda n: json.loads((LIB / f"{n}.json").read_text(encoding="utf-8"))

def sections():
    """Every group line of the realism guides: file, category, subcategory, group, words, note."""
    for f in sorted(REAL.glob("*.md")):
        part = cat = sub = ""
        for l in f.read_text(encoding="utf-8").splitlines():
            if l.startswith("# "): part = l[2:]
            elif l.startswith("## "): cat, sub = l[3:], ""
            elif l.startswith("### "): sub = l[4:]
            elif l.startswith("- **"):
                g, _, k = l[4:].partition(":**"); yield f.name, part, cat, sub, g, [x.strip() for x in k.split(",") if x.strip()]

def hit(text, words): return all(re.search(r"\b" + re.escape(w), text, re.I) for w in words)

def search(words, cap):
    n = 0; seen = set()
    for f, part, cat, sub, g, k in sections():
        head = f"{sub} {g}"
        m = k if hit(head, words) else [x for x in k if hit(x, words)]
        if m and n < cap: print(f"[{f}] {cat} > {sub} > {g}: {', '.join(m)}"); n += 1
    for name in ("names", "words", "colours", "places"): big(name, words, max(3, cap // 10))
    if not n: print("No detail line matches all words. Try one simpler word, or: lib.py topics")

def big(name, words, cap=20):
    out = []
    for a, b, g, k in J(name):
        m = k if hit(f"{b} {g}", words) and name != "colours" else [x for x in k if hit(x.split("|")[0], words)]
        if m: out.append((a, b, g, m))
    tot = sum(len(o[3]) for o in out)
    if tot: print(f"\n{name.upper()}: {tot} found")
    for a, b, g, m in out[:cap]: print(f"  {a} > {b} > {g}: " + ", ".join(x.replace("|", " #") for x in m[:40]) + (" ..." if len(m) > 40 else ""))
    return tot

def rgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def lab(c):
    r, g, b = [((v / 255 + .055) / 1.055) ** 2.4 if v > 10 else v / 255 / 12.92 for v in c]
    x, y, z = (.4124*r+.3576*g+.1805*b)/.95047, .2126*r+.7152*g+.0722*b, (.0193*r+.1192*g+.9505*b)/1.08883
    f = lambda t: t ** (1/3) if t > .008856 else 7.787 * t + 16/116
    return 116*f(y)-16, 500*(f(x)-f(y)), 200*(f(y)-f(z))

def linear(h): return "[" + ", ".join(f"{(((v/255)+.055)/1.055)**2.4 if v > 10 else v/255/12.92:.3f}" for v in rgb(h)) + "]"

def main(a):
    c, r = (a[0], a[1:]) if a else ("help", [])
    F = lambda: J("facts")
    if c == "search" and r:
        cap = 60
        if "--max" in r: i = r.index("--max"); cap = int(r[i + 1]); del r[i:i + 2]
        search(" ".join(r).split(), cap)
    elif c in ("names", "words", "places") and r:
        if not big(c, " ".join(r).split(), 60): print("Not found.")
    elif c == "topics":
        for f in sorted(REAL.glob("*.md")):
            if r and r[0].lower() not in f.name: continue
            t = f.read_text(encoding="utf-8"); print(f"\n{f.name}  {t.splitlines()[0][2:]}\n   " + "; ".join(re.findall(r"(?m)^## (.+)$", t)))
    elif c == "topic" and r:
        w = " ".join(r).split(); any_ = False
        for f in sorted(REAL.glob("*.md")):
            for b in re.split(r"(?m)^(?=#{2,3} )", f.read_text(encoding="utf-8"))[1:]:
                if hit(b.splitlines()[0], w): print(f"[{f.name}]\n{b.rstrip()}\n"); any_ = True
        if not any_: print("No heading matches all words. Searching instead.\n"); search(w, 40)
    elif c == "material" and r:
        w = " ".join(r).split(); m = [p for p in J("pbr") if hit(p[0].replace("Aluminum", "Aluminum Aluminium"), w)]
        for n, h, me, ro, ior, tr, den, ss in m:
            print(f"{n}: colour #{h or '-'} linear {linear(h) if h else '-'}, metal {me}, roughness {ro}" + (f", IOR {ior}" if ior else "") + (", see-through" if tr else "") + (", light sinks in" if ss else "") + (f", density {den} kg/m3" if den else ""))
        if not m: print("No measured entry. Use the nearest one, and the roughness and albedo tables.")
        if any(p[3] == 0 for p in m): print("Roughness 0 means a perfect lab surface. Real things need more, uneven: see lib.py roughness")
        print(); search(w, 12)
    elif c in ("colour", "color") and r: big("colours", " ".join(r).split(), 30) or print("No such shade.")
    elif c == "near" and r:
        t = lab(rgb(r[0])); n = int(r[1]) if len(r) > 1 else 12
        L = [(sum((p - q) ** 2 for p, q in zip(t, lab(rgb(x.split("|")[1])))) ** .5, x) for *_, k in J("colours") for x in k]
        for d, x in sorted(L)[:n]: print(f"{x.replace('|', ' #')}   linear {linear(x.split('|')[1])}   difference {d:.1f}")
    elif c in ("sizes", "speeds", "lights", "water", "roughness", "albedo"):
        for k, v in F()[c]:
            if not r or hit(k, r): print(f"{k}: {v}")
    elif c == "ideas" and r:
        K = {k.lower().replace(" ", "-"): v for k, v in F()["kinds"].items()}
        if r[0] not in K: print("KIND is one of:", ", ".join(K)); return
        for _ in range(int(r[1]) if len(r) > 1 else 5):
            s, d, w = K[r[0]]; print("- " + ", ".join([random.choice(s)] + random.sample(d, 2) + random.sample(w, 2) + [random.choice(F()["light"]), random.choice(F()["camera"])]))
    elif c == "prompt" and r:
        p = argparse.ArgumentParser(); p.add_argument("subject")
        for o in ("--place", "--time", "--kind", "--blocks", "--extra"): p.add_argument(o, default="")
        p.add_argument("--seed", type=int); o = p.parse_args(r); f = F(); rnd = random.Random(o.seed)
        K = {k.lower().replace(" ", "-"): v for k, v in f["kinds"].items()}
        s = o.subject + (f" in {o.place}" if o.place else "") + (f", {o.time}" if o.time else "")
        d = []
        if o.kind in K: d = rnd.sample(K[o.kind][1], 2) + rnd.sample(K[o.kind][2], 2)
        elif o.kind: print("Unknown kind, ignored. Use:", ", ".join(K), "\n")
        if o.extra: d += [x.strip() for x in o.extra.split(",")]
        print("PROMPT\n" + s[0].upper() + s[1:] + (", " + ", ".join(d) if d else "") + ". " + f["general"])
        for b in [x for x in o.blocks.split(",") if x]: print(f["blocks"][int(b) - 1][1])
        print("\nAVOID\n" + f["avoid"] + "\n\nExtra blocks you can add: " + "; ".join(b[0] for b in f["blocks"][1:-1]))
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
