#!/usr/bin/env python3
"""What the live god, god3 or engine2 skill says now, compared with what god3.2.1 remembers of it. Reads only; never changes them.
  context.py                      all three: installed or not, and what changed
  context.py god|god3|engine2          one of them, with every changed line
  context.py read SKILL NAME      print one live guide, for example: context.py read engine2 hands
  context.py snapshot SKILL [OUT] new memory file, for the next version of god3.2.1"""
import sys, json, hashlib, pathlib, difflib, datetime
sys.stdout.reconfigure(encoding="utf-8")
ME = pathlib.Path(__file__).resolve().parent.parent; TEXT = (".md", ".txt", ".csv")
def find(n):                       # several copies can be installed: the newest one counts
    H = pathlib.Path.home(); D = [ME.parent / n, *ME.parents[2].glob(f"*/skills/{n}"), H / ".claude/skills" / n, *H.glob(f".claude/skills/*/*/{n}"), *H.glob(f"AppData/Roaming/Claude/rpm/*/*/*/skills/{n}")]
    return max((d for d in D if (d / "SKILL.md").exists()), key=lambda d: (d / "SKILL.md").stat().st_mtime, default=None)
def body(t):                       # the first block only holds name and description, which the app may rewrite
    return t.split("---", 2)[2].strip() if t.startswith("---") and t.count("---") > 1 else t
def look(E, n):
    f = sorted(p for p in E.rglob("*") if p.is_file() and "__pycache__" not in p.parts); r = lambda p: p.relative_to(E).as_posix(); keep = lambda p: r(p) == "SKILL.md" or r(p).startswith("references/film/" if n in ("god", "god3") else "references/") or r(p) in ("assets/rules.txt", "assets/presets.txt")
    h = lambda p: hashlib.sha256(body(p.read_text(encoding="utf-8")).encode() if p.name == "SKILL.md" else p.read_bytes()).hexdigest()[:16]
    return dict(text={r(p): body(p.read_text(encoding="utf-8")) for p in f if p.suffix in TEXT and keep(p)}, files={r(p): h(p) for p in f})
def report(n, full):
    E = find(n); M = json.loads((ME / "assets" / f"{n}_memory.json").read_text(encoding="utf-8"))
    if not E: print(f"{n}: not installed here. Use what god3.2.1 holds (written {M['date']})."); return
    now = look(E, n); A, B = M["files"], now["files"]; ch = sorted(k for k in A.keys() | B.keys() if A.get(k) != B.get(k))
    if not ch: print(f"{n}: no change since {M['date']}. god3.2.1 is up to date with it."); return
    print(f"{n}: {len(ch)} files changed since {M['date']}. For these points the live {n} wins:")
    for k in ch:
        print("  NEW    " if k not in A else "  REMOVED" if k not in B else "  CHANGED", k)
        if full and (k in M["text"] or k in now["text"]):
            for l in difflib.unified_diff(M["text"].get(k, "").splitlines(), now["text"].get(k, "").splitlines(), lineterm="", n=0):
                if l[:1] in "+-" and l[:3] not in ("+++", "---"): print("       ", l[:500])
    print("  Tell the user in one line what is new and offer to add it to god3.2. Never change the other skill." + ("" if full else f"  Lines: context.py {n}"))
def main(a):
    if not a: [report(n, False) for n in ("god", "god3", "engine2")]
    elif a[0] in ("god", "god3", "engine2"): report(a[0], True)
    elif a[0] == "read" and len(a) > 2 and a[1] in ("god", "god3", "engine2"):
        E = find(a[1])
        if not E: print(a[1], "is not installed here."); return
        for k, t in look(E, a[1])["text"].items():
            if a[2].lower() in k.lower(): print(f"===== {k}\n{t}")
    elif a[0] == "snapshot" and len(a) > 1 and find(a[1]):
        o = pathlib.Path(a[2]) if len(a) > 2 else ME / "assets" / f"{a[1]}_memory.json"; o.write_text(json.dumps(dict(date=str(datetime.date.today()), **look(find(a[1]), a[1])), ensure_ascii=False), encoding="utf-8"); print("saved", o)
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
