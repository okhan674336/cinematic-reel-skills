#!/usr/bin/env python3
"""What the live engine2 skill says now, compared with what god remembers. Reads only, never changes engine2.
  engine2_context.py                 is it installed, what changed since god's memory was written
  engine2_context.py read NAME       print one live guide, for example: read SKILL   or: read hands
  engine2_context.py snapshot        new memory file, written beside this skill's assets (or to a path you give)"""
import sys, json, hashlib, pathlib, difflib, datetime
sys.stdout.reconfigure(encoding="utf-8")
GOD = pathlib.Path(__file__).resolve().parent.parent; MEM = GOD / "assets" / "engine2_memory.json"

def find():
    for d in [GOD.parent / "engine2", pathlib.Path.home() / ".claude" / "skills" / "engine2", *pathlib.Path.home().glob(".claude/skills/*/*/engine2")]:
        if (d / "SKILL.md").exists(): return d

def look(E):
    f = sorted(p for p in E.rglob("*") if p.is_file() and "__pycache__" not in p.parts); n = lambda p: p.relative_to(E).as_posix()
    return dict(text={n(p): p.read_text(encoding="utf-8") for p in f if n(p) == "SKILL.md" or n(p).startswith("references/")}, files={n(p): hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in f})

def main(a):
    E = find()
    if not E: print("engine2 is not installed here. Use guide 17, which holds the memory of it."); return
    now = look(E)
    if a[:1] == ["read"] and len(a) > 1:
        for k, t in now["text"].items():
            if a[1].lower() in k.lower(): print(f"===== {k}\n{t}")
        return
    if a[:1] == ["snapshot"]:
        o = pathlib.Path(a[1]) if len(a) > 1 else MEM; o.write_text(json.dumps(dict(date=str(datetime.date.today()), **now), ensure_ascii=False), encoding="utf-8"); print("saved", o); return
    old = json.loads(MEM.read_text(encoding="utf-8")); print("engine2 found:", E, "\ngod's memory of it was written on", old["date"])
    A, B = old["files"], now["files"]; ch = sorted(k for k in A.keys() | B.keys() if A.get(k) != B.get(k))
    if not ch: print("Nothing changed. Guide 17 is current."); return
    print(len(ch), "files changed. The live engine2 wins over guide 17 for these points:\n")
    for k in ch:
        print("NEW    " if k not in A else "REMOVED" if k not in B else "CHANGED", k)
        if k in old["text"] or k in now["text"]:
            for l in difflib.unified_diff(old["text"].get(k, "").splitlines(), now["text"].get(k, "").splitlines(), lineterm="", n=0):
                if l[:1] in "+-" and l[:3] not in ("+++", "---"): print("     ", l[:400])
    print("\nTell the user in one line what is new, and offer to refresh god's memory (guide 17, presets, snapshot).")
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
