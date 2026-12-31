#!/usr/bin/env python3
"""Is this idea ours, or the same reel everyone makes?
  unique.py ideas [NUMBER] [--seed 7] [--axis camera_idea]     fresh combinations from assets/ideas.txt, never one already used
  unique.py check concept.csv                                  compares the last line of the file with the common format and with his own reels
  unique.py used                                               what was made before
Ten parts: question teller structure camera_idea world_change look sound_idea proof human ending.
Pass: 5 or more parts differ from the common format, 4 or more from each of the last three reels, and world_change is not "hard cut".
Words are compared, so judge the meaning yourself: a new name for an old idea is still the old idea."""
import sys, csv, random, re, pathlib
sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent.parent; AX = "question teller structure camera_idea world_change look sound_idea proof human ending".split()
rows = lambda p: [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(open(p, encoding="utf-8-sig")) if any((v or "").strip() for k, v in r.items() if k)]
words = lambda s: {w for w in re.findall(r"\w+", s.lower()) if len(w) > 2 and w not in ("the", "and", "its", "with", "that", "one", "every", "each", "from")}
def same(a, b): x, y = words(a), words(b); return bool(x and y) and len(x & y) / min(len(x), len(y)) >= .5
def main(a):
    used = rows(HERE / "assets" / "used_ideas.csv")
    if a[:1] == ["used"]:
        for r in used: print(f"\n{r['name']}"); [print(f"  {k:13}{r[k]}") for k in AX]
    elif a[:1] == ["ideas"]:
        I = {}
        for l in (HERE / "assets" / "ideas.txt").read_text(encoding="utf-8").splitlines():
            if l.strip() and l[0] != "#": k, t, n = [x.strip() for x in l.split(" | ")]; I.setdefault(k, []).append((t, n))
        R = random.Random(int(a[a.index("--seed") + 1]) if "--seed" in a else None); ax = a[a.index("--axis") + 1] if "--axis" in a else None
        if ax: [print(f"- {t}\n    needs: {n}") for t, n in I.get(ax, [])]; return
        n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 3
        for i in range(n):
            P = R.sample(["question", "teller", "structure"], 2) + R.sample(["camera_idea", "world_change"], 1) + R.sample(["look", "sound_idea", "proof"], 1) + R.sample(["human", "ending"], 1); print(f"\nCOMBINATION {i + 1}")
            for k in P: t, w = R.choice(I[k]); print(f"  {k:13}{t}\n  {'':13}needs: {w}")
        print("\nKeep only a combination that makes THIS subject clearer. Change parts that fight each other.")
    elif a[:1] == ["check"] and len(a) == 2:
        c = rows(a[1])[-1]; empty = [k for k in AX if not c.get(k)]
        if empty: print("STOP fill in:", ", ".join(empty)); sys.exit(1)
        bad = 0; print(c["name"])
        for r, need in [(used[0], 5)] + [(r, 4) for r in used[1:][-3:]]:
            s = [k for k in AX if same(c[k], r[k])]; d = 10 - len(s); f = d < need; bad += f; print(f"{'STOP' if f else 'ok':5}{d:2} of 10 new against {r['name']}" + (f"   same: {', '.join(s)}" if s else ""))
        h = same(c["world_change"], "hard cut"); bad += h; print(f"{'STOP' if h else 'ok':5}how one world becomes the next: {c['world_change']}")
        print("\nAlso look: search the same subject on Instagram and YouTube, note the first pictures of the top ten, and do not open like them."); sys.exit(1 if bad else 0)
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
