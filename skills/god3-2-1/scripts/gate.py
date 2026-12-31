#!/usr/bin/env python3
"""Gates of a reel: what must be proved before the next step. Made from faults the user had to find himself.
  gate.py list [GATE]              topic script voice preview final post live
  gate.py new WORK                 makes gates.csv in the folder WORK
  gate.py update WORK/gates.csv    adds lines that are new in this version to an older sheet; answers stay
  gate.py check WORK/gates.csv [GATE]   STOP until this gate and all gates before it are proved
Fill: answer = yes or out. yes needs proof. out needs a true reason in the proof column, and is not possible for a "never" line.
Proof of kind file is a picture beside gates.csv (or a full path). Several files: separate them with ;
The lines about the 48 techniques, scenes and beings read realism.csv, scenes.csv and beings.csv themselves; write the file name as proof."""
import sys, csv, re, io, contextlib, pathlib
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import real
F = pathlib.Path(__file__).resolve().parent.parent / "assets" / "gates.txt"
ORDER = ["topic", "script", "voice", "preview", "final", "post", "live"]
COLS = ["gate", "check", "answer", "proof", "must_be_true", "kind", "may_be_out_when"]

def load():
    return [dict(zip(("gate", "check", "must", "kind", "out"), [x.strip() for x in l.split(" | ")]))
            for l in F.read_text(encoding="utf-8").splitlines() if l.strip() and l[0] != "#"]

def new(d):
    p = pathlib.Path(d); p = p / "gates.csv" if p.is_dir() else p
    if p.exists(): raise SystemExit(f"{p} exists already. Nothing was changed.")
    with open(p, "w", newline="", encoding="utf-8") as h:
        csv.writer(h).writerows([COLS] + [[g["gate"], g["check"], "", "", g["must"], g["kind"], g["out"]] for g in load()])
    print("made", p)

def update(f):
    p = pathlib.Path(f)
    with open(p, encoding="utf-8-sig", newline="") as h: R = list(csv.DictReader(h))
    old = {(r["gate"], r["check"]) for r in R}; N = [g for g in load() if (g["gate"], g["check"]) not in old]
    if not N: print("nothing to add"); return
    K = list(R[0]) if R else COLS; rows = R + [dict(zip(COLS, [g["gate"], g["check"], "", "", g["must"], g["kind"], g["out"]])) for g in N]; rows.sort(key=lambda r: ORDER.index(r["gate"]) if r["gate"] in ORDER else 99)
    with open(p, "w", newline="", encoding="utf-8") as h: w = csv.DictWriter(h, K, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(f"added {len(N)}: " + ", ".join(g["gate"] + " / " + g["check"] for g in N))

def sheet(f, planned):
    """His 48 techniques in realism.csv: planned = every one answered; otherwise the full real.py check."""
    if not f.is_file(): return f"{f.name} not found. Make it with: real.py new WORK \"scene words\""
    if not planned:
        b = io.StringIO()
        try:
            with contextlib.redirect_stdout(b): bad = real.check(f)
        except SystemExit as e: return str(e)
        L = [l[6:].split("  ")[0].strip() for l in b.getvalue().splitlines() if l.startswith("STOP")]
        return f"{len(L)} not proved: {', '.join(L[:8])}{' ...' if len(L) > 8 else ''}. See: real.py check {f.name}" if bad else None
    with open(f, encoding="utf-8-sig", newline="") as h: by = {r["name"].strip().lower(): r for r in csv.DictReader(h) if r["part"] == "T"}
    v = lambda r, k: (r.get(k) or "").strip(); L = []
    for t in (t for t in real.tech() if t["mine"]):
        r = by.get(t["name"].lower(), {}); s = v(r, "status").lower()
        ok = v(r, "shot") and len(v(r, "how_or_details")) >= 4 if s == "use" else s == "no" and "always" not in t["when"].split() and len(v(r, "reason_if_no")) >= 5
        if not ok: L.append(t["name"])
    return f"{len(L)} of 48 not planned: {', '.join(L[:8])}{' ...' if len(L) > 8 else ''}" if L else None

def cards(kind, f):
    """scenes.csv or beings.csv through its own checker."""
    import scene, being
    who, stage = kind.split(); m = scene if who == "scenes" else being; b = io.StringIO()
    with contextlib.redirect_stdout(b): bad = m.check(f, stage == "plan")
    L = [l[6:].strip() for l in b.getvalue().splitlines() if l.startswith("STOP")]
    return f"{len(L)} open: {' | '.join(L[:3])}{' ...' if len(L) > 3 else ''}. See: {m.__name__}.py check {f.name}" if bad else None

def fault(g, r, base):
    a, p = (r.get("answer") or "").strip().lower(), (r.get("proof") or "").strip()
    if a == "out":
        if g["out"] == "never": return "cannot be left out"
        s = base / "scenes.csv"
        if g["kind"].startswith("beings") and s.is_file():
            with open(s, encoding="utf-8-sig", newline="") as h: n = [x["scene"] for x in csv.DictReader(h) if (x.get("beings") or "").strip().lower() not in ("", "none")]
            if n: return "scenes.csv names a living being in scene " + ", ".join(n[:6])
        return None if len(p) >= 8 else f"left out without a reason (allowed when: {g['out']})"
    if a != "yes": return "not answered: " + g["must"]
    if g["kind"].split()[0] in ("scenes", "beings"):
        f = pathlib.Path(p or g["kind"].split()[0] + ".csv"); return cards(g["kind"], f if f.is_absolute() else base / f)
    if g["kind"] in ("plan", "sheet"):
        f = pathlib.Path(p or "realism.csv"); return sheet(f if f.is_absolute() else base / f, g["kind"] == "plan")
    if g["kind"] == "file":
        names = [x.strip() for x in p.split(";") if x.strip()]
        if not names: return "yes, but no picture named"
        lost = [n for n in names if not ((base / n).is_file() or pathlib.Path(n).is_file())]
        return "picture not found: " + ", ".join(lost) if lost else None
    if g["kind"] == "credits":
        m = re.search(r"price\D*([\d,]+).*?left\D*([\d,]+)", p, re.I)
        if not m: return 'write it as: price 778 left 2726'
        c, l = (int(x.replace(",", "")) for x in m.groups())
        return None if l >= c else f"not enough credits: {c} needed, {l} left. Tell him before asking for a yes"
    return None if len(p) >= 8 else "yes, but the proof is empty or too short"

def check(f, upto=None):
    p = pathlib.Path(f)
    if upto and upto not in ORDER: raise SystemExit("Unknown gate. Use: " + " ".join(ORDER))
    with open(p, encoding="utf-8-sig", newline="") as h: R = {(r["gate"], r["check"]): r for r in csv.DictReader(h)}
    use = ORDER[:ORDER.index(upto) + 1] if upto else ORDER; n = 0
    for k in use:
        L = [(g["check"], fault(g, R.get((k, g["check"]), {}), p.resolve().parent)) for g in load() if g["gate"] == k]
        bad = [x for x in L if x[1]]; n += len(bad)
        print(f"{k:8} " + ("open: go on" if not bad else f"{len(bad)} of {len(L)} not proved"))
        for c, w in bad: print(f"   STOP  {c:16} {w}")
    print("\nNo STOP." if not n else f"\n{n} STOP. Do not go past this gate.")
    return 1 if n else 0

def main(a):
    if a[:1] == ["list"]:
        for g in load():
            if len(a) < 2 or g["gate"] == a[1]: print(f"{g['gate']:8} {g['check']:16} {g['must']}  [{g['kind']}; out: {g['out']}]")
    elif a[:1] == ["new"] and len(a) == 2: new(a[1])
    elif a[:1] == ["update"] and len(a) == 2: update(a[1])
    elif a[:1] == ["check"] and len(a) in (2, 3): sys.exit(check(*a[1:]))
    else: print(__doc__)

if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
