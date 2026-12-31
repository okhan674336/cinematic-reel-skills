#!/usr/bin/env python3
"""The story loop: trigger, wait, payoff, next question. Check it on the SCRIPT, before the attention plan and before any credit.
  loop.py new WHERE                  puts loops.csv there, to fill in
  loop.py check loops.csv            is every question opened in time, kept alive, honestly paid, and handed over?
  loop.py draw loops.csv             the loops as a time line
  loop.py match loops.csv beats.csv  does the attention plan really open and close the same questions?
One line for each question. loop: main, or a short name without spaces | opens_s: second it is asked | trigger: the line or picture that asks it
 clues: small rewards on the way, "8 the bubble grows; 14 first guess" | pays_s: second of the answer | payoff: the answer in one sentence
 kind: fact number reveal twist test feeling humour sound | size 1-10 | true_because: source or physics | next: name of the question that takes over;
 for the last answer "replay: words that run into the hook" | camera, sound: how the payoff is shown and heard
Two special lines: "rest" (opens_s to pays_s = a quiet moment) and "end" (pays_s = length of the film).
STOP = repair the script. LOOK = you may keep it, but say why. Seconds are craft targets, not science and not a promise of views."""
import sys, csv, re, pathlib, shutil
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
HERE = pathlib.Path(__file__).resolve().parent.parent; bad = look = 0
KINDS = "fact number reveal twist test feeling humour sound".split()
BAIT = ["wait for the end", "wait till the end", "watch till the end", "end tak dekh", "end tak zaroor", "aakhir tak dekh", "akhir tak dekh", "you won't believe", "yakeen nahi hoga", "before it's deleted", "delete hone se pehle"]
def say(k, n, t):
    global bad, look; bad += k == "STOP"; look += k == "LOOK"; print(f"{k:5}{n:24}{t}")
def read(p):
    L, rest, end = [], [], None
    for i, r in enumerate(csv.DictReader(open(p, encoding="utf-8-sig")), 2):
        r = {k: (v or "").strip() for k, v in r.items() if k}
        if not any(r.values()): continue
        try: r["b"] = float(r["pays_s"]); r["a"] = r["b"] if r["loop"] == "end" and not r["opens_s"] else float(r["opens_s"])
        except (ValueError, KeyError): raise SystemExit(f"Line {i} ({r.get('loop', '')}): opens_s and pays_s must be numbers.")
        if r["loop"] == "end": end = r["b"]
        elif r["loop"] == "rest": rest.append(r)
        else:
            try: r["n"] = float(r["size"])
            except ValueError: raise SystemExit(f"Line {i} ({r['loop']}): size must be a number from 1 to 10.")
            r["c"] = []
            for x in filter(None, map(str.strip, r["clues"].split(";"))):
                m = re.match(r"([\d.]+)\s+\S", x)
                if not m: raise SystemExit(f"Line {i} ({r['loop']}): write each clue as SECOND words, for example: 8 the bubble grows")
                r["c"].append(float(m[1]))
            L.append(r)
    if not L: raise SystemExit("No question in the plan.")
    if end is None: raise SystemExit('Add a line "end" with the length of the film in pays_s.')
    return L, rest, end
def check(L, rest, end):
    N = {r["loop"]: r for r in L}; P = sorted(L, key=lambda r: r["b"]); first, last = min(L, key=lambda r: r["a"]), P[-1]; far = 8 if end <= 180 else 45
    j = lambda x, no: ("LOOK", ", ".join(x)) if x else ("ok", no)
    # every line complete and honest
    for r in L:
        n = r["loop"]
        for c in ("trigger", "payoff", "true_because", "next"):
            if len(r[c]) < 3 or re.search(r"todo|source needed|\?\?", r[c], re.I): say("STOP", n, f"'{c}' is empty or not finished" + ("; an answer without a source is not ready" if c == "true_because" else ""))
        if r["kind"] not in KINDS: say("STOP", n, f"kind '{r['kind']}' is not one of: {' '.join(KINDS)}")
        if not 1 <= r["n"] <= 10: say("STOP", n, "size must be from 1 to 10")
        if r["b"] <= r["a"]: say("STOP", n, "the answer comes before the question")
        elif r["b"] - r["a"] < 1.5: say("LOOK", n, f"only {r['b'] - r['a']:.1f} s to wonder")
        if r["b"] > end + .05: say("STOP", n, "the answer comes after the film ends")
        for c in r["c"]:
            if not r["a"] <= c <= r["b"]: say("STOP", n, f"clue at {c:g} s lies outside its own question")
        for w in BAIT:
            if w in (r["trigger"] + " " + r["next"]).lower().replace("’", "'"): say("STOP", n, f"'{w}' is bait, not a question")
    if len(N) < len(L): say("STOP", "names", "two questions have the same name")
    if "main" not in N: say("STOP", "main question", "there is no line called main")
    # 1 trigger
    k = first["a"]; say("STOP" if k > 3 else "LOOK" if k > 1 else "ok", "1 trigger", f"first question at {k:.1f} s; best inside the first second")
    # 2 wait
    gaps, t = [], first["a"]
    for r in sorted(L, key=lambda r: r["a"]):
        if r["a"] > t + .05 and r is not first: gaps.append((t, r["a"]))
        t = max(t, r["b"]) if r is not first else r["b"]
    say("STOP" if any(b - a > 1.5 for a, b in gaps) else "LOOK" if gaps else "ok", "2 always one open", ", ".join(f"nothing to wonder about from {a:.1f} to {b:.1f} s" for a, b in gaps) or "yes")
    W = sorted({0., *(r["b"] for r in L), *(c for r in L for c in r["c"])})
    say(*(lambda x: (x[0], "2 waits too long", x[1]))(j([f"{a:.1f} to {b:.1f} s" for a, b in zip(W, W[1:]) if b - a > far], f"no; a payoff or clue at least every {far} s")))
    m = max(sum(q["a"] <= r["a"] < q["b"] for q in L) for r in L); say("LOOK" if m > 3 else "ok", "2 open at once", f"{m}; three is the most people can hold")
    # 3 payoff
    say(*(lambda x: (x[0], "3 same reward again", x[1]))(j([f"{b['loop']} ({b['kind']} after {a['kind']})" for a, b in zip(P, P[1:]) if a["kind"] == b["kind"]], "no, the kind changes")))
    if "main" in N:
        M = N["main"]; B = [r for r in P if r["b"] <= M["b"]]
        big = [r["loop"] for r in L if r is not M and r["n"] >= M["n"]]; say("STOP" if big else "ok", "3 main answer biggest", (", ".join(big) + " is as big or bigger; the hook promised the main one") if big else f"size {M['n']:g}")
        say(*(lambda x: (x[0], "3 answers grow", x[1]))(j([f"{b['loop']} drops from {a['n']:g} to {b['n']:g}" for a, b in zip(B, B[1:]) if b["n"] < a["n"]], "yes, up to the main one")))
        q = M["b"] / end; say("ok" if .55 <= q <= .93 else "LOOK", "3 place of main answer", f"{M['b']:.1f} s, {q * 100:.0f}% of the film; best near 60 to 90%")
    # 4 next question
    for r in P[:-1]:
        n = r["next"].split(":")[0].strip(); q = N.get(n)
        if n == "replay": say("STOP", "4 " + r["loop"], "hands over to the replay, but it is not the last answer")
        elif q is None: say("STOP", "4 " + r["loop"], f"hands over to '{n}', which is not in the plan")
        elif q["b"] <= r["b"]: say("STOP", "4 " + r["loop"], f"hands over to '{n}', which is already answered")
        elif q["a"] > r["b"] + .05: say("LOOK", "4 " + r["loop"], f"'{n}' opens {q['a'] - r['b']:.1f} s after this answer; open it before, or on the same line")
        else: say("ok", "4 " + r["loop"], f"'{n}' is already open")
    ok = re.match(r"replay\s*:\s*\S.{4,}", last["next"]); say("ok" if ok else "STOP", "4 replay", "last words run into the hook" if ok else f"the last answer ({last['loop']}) needs next = replay: the words that lead back to frame zero")
    if end - last["b"] > 4 and end <= 180: say("LOOK", "4 tail", f"{end - last['b']:.1f} s after the last answer")
    # rest
    s = sum(r["b"] - r["a"] for r in rest); say("LOOK" if end > 25 and not s else "ok", "rest", f"{len(rest)} quiet places, {s:.1f} s" + ("" if s or end <= 25 else "; nonstop shocks make people tired"))
    print(f"\n{bad} STOP, {look} LOOK, {len(L)} questions, {sum(len(r['c']) for r in L)} clues, {end:.1f} s")
def draw(L, rest, end):
    w = 60; x = lambda s: min(w - 1, int(s / end * w))
    for r in sorted(L, key=lambda r: r["a"]) + rest:
        R = [" "] * w; R[x(r["a"]):x(r["b"]) + 1] = ("~" if r["loop"] == "rest" else "─") * (x(r["b"]) - x(r["a"]) + 1)
        for c in r.get("c", []): R[x(c)] = "·"
        if "n" in r: R[x(r["a"])], R[x(r["b"])] = "?", "★"
        print(f"{r['loop'][:12]:13}{''.join(R)} " + (f"{r['a']:g} to {r['b']:g} s, {r['kind']} {r['n']:g}" if "n" in r else f"{r['a']:g} to {r['b']:g} s"))
    print(f"{'':13}0{'':{w - 6}}{end:g} s\n? question  · clue  ★ payoff  ~ rest")
def match(L, beats):
    from reelplan import read as rb
    B = rb(beats); E = {}
    for r in B:
        for v, n in re.findall(r"(open|close)\s+([\w-]+)", r["question"]): E[v, n] = r
    for r in L:
        for v, t in (("open", r["a"]), ("close", r["b"])):
            q = E.pop((v, r["loop"]), None); ok = q and q["a"] - 1 <= t <= q["b"] + 1
            say("ok" if ok else "STOP", r["loop"], f"{v}s at {t:g} s" + ("" if ok else ", but the attention plan never does it" if not q else f", but in the attention plan at {q['a']:g} to {q['b']:g} s"))
    for v, n in E: say("STOP", n, f"the attention plan has '{v} {n}', the loop sheet does not")
    print(f"\n{bad} STOP, {look} LOOK")
def main(a):
    if a[:1] == ["new"] and len(a) == 2:
        d = pathlib.Path(a[1]); d = d / "loops.csv" if d.is_dir() else d
        if d.exists(): raise SystemExit(f"{d} exists already. Nothing was changed.")
        shutil.copy(HERE / "assets" / "templates" / "loops.csv", d); print("made", d)
    elif a[:1] == ["check"] and len(a) == 2: check(*read(a[1])); sys.exit(1 if bad else 0)
    elif a[:1] == ["draw"] and len(a) == 2: draw(*read(a[1]))
    elif a[:1] == ["match"] and len(a) == 3: match(read(a[1])[0], a[2]); sys.exit(1 if bad else 0)
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
