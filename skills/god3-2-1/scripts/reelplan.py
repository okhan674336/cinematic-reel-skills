#!/usr/bin/env python3
"""Check the attention plan of a reel BEFORE anything is built or any credit is spent.
  reelplan.py new WHERE                 puts beats.csv there, with one example line to replace
  reelplan.py check beats.csv           every rule of camera, transition, question, feeling and sound in the plan
  reelplan.py curve beats.csv           draws the feeling line as text
Columns: start,end seconds | job hook meet proof... | question: open NAME, close NAME, or empty | tension 1-10 | new_thing the viewer gets
 move (assets/moves.txt) | speed_in, speed_out: hot (moving over the cut), slow, stop | eye_in, eye_out: x y 0..1 where the viewer looks
 transition_out (assets/transitions.txt, or cut) | sound (write "silence 0.4" for true silence) | tactic (assets/psychology.txt) | sign: yes where the channel's own mark is
STOP = change the plan. LOOK = you may keep it, but say why. The numbers are craft targets, not promises about views."""
import sys, csv, re, pathlib, shutil
sys.stdout.reconfigure(encoding="utf-8")
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from transitions import load
HERE = pathlib.Path(__file__).resolve().parent.parent; bad = look = 0
def say(k, n, t):
    global bad, look; bad += k == "STOP"; look += k == "LOOK"; print(f"{k:5}{n:24}{t}")
def read(p):
    R = []
    for i, r in enumerate(csv.DictReader(open(p, encoding="utf-8-sig")), 2):
        r = {k: (v or "").strip() for k, v in r.items() if k}
        try: r["a"], r["b"], r["n"] = float(r["start"]), float(r["end"]), float(r["tension"])
        except (ValueError, KeyError): raise SystemExit(f"Line {i}: start, end and tension must be numbers.")
        if r["b"] <= r["a"]: raise SystemExit(f"Line {i}: end is not after start.")
        R.append(r)
    if not R: raise SystemExit("The plan is empty.")
    return R
def curve(R):
    for v in range(10, 0, -1): print(f"{v:3} " + "".join("█" if next((r["n"] for r in R if r["a"] <= s * .75 + .01 < r["b"]), 0) >= v else " " for s in range(int(R[-1]["b"] / .75))))
    print("    0" + " " * 12 + "10" + " " * 11 + "20" + " " * 11 + "30" + " " * 11 + "40" + " " * 11 + "50 s")
def check(R):
    M = {p[2] for p in load("moves.txt")}; T = {p[2]: p[0] for p in load()}; Y = {p[2] for p in load("psychology.txt")}; end = R[-1]["b"]; at = lambda r: f"{r['a']:.1f} s"
    for r in R:
        for c, S in (("move", M), ("tactic", Y)):
            if r[c] and r[c] not in S: say("STOP", c, f"{at(r)}: '{r[c]}' is not in the list")
        if r["transition_out"] and r["transition_out"] not in T and r["transition_out"] != "cut": say("STOP", "transition", f"{at(r)}: '{r['transition_out']}' is not in the list")
    for p, q in zip(R, R[1:]):
        if abs(p["b"] - q["a"]) > .05: say("STOP", "gap", f"{p['b']:.2f} to {q['a']:.2f} s is not covered or is covered twice")
    # camera
    K = Counter(r["move"] for r in R); m, c = K.most_common(1)[0]; n = len(R)
    say("LOOK" if n > 5 and c > .28 * n else "ok", "variety of moves", f"{len(K)} kinds, most used {m} {c} of {n}")
    run = [at(b) for a, b, c_ in zip(R, R[1:], R[2:]) if a["move"] == b["move"] == c_["move"]]; say("LOOK" if run else "ok", "same move three times", ", ".join(run) or "no")
    st = [at(r) for r in R[:-1] if r["speed_out"] == "stop" and "silence" not in r["sound"] and r["move"] != "locked hold"]; say("LOOK" if len(st) > max(2, .12 * n) else "ok", "brakes before the cut", f"{len(st)} shots" + (": " + ", ".join(st) if st else ""))
    calm = [r for r in R if r["move"] in ("locked hold", "watching hand", "creep")]; say("LOOK" if n > 8 and not 1 <= len(calm) <= .3 * n else "ok", "calm shots", f"{len(calm)}; a reel needs some rest, but not much")
    # eye
    far = []
    for p, q in zip(R, R[1:]):
        try: a, b = [tuple(map(float, x.split())) for x in (p["eye_out"], q["eye_in"])]
        except ValueError: continue
        if len(a) == len(b) == 2 and ((a[0] - b[0]) ** 2 * .32 + (a[1] - b[1]) ** 2) ** .5 > .22 and p["transition_out"] not in T: far.append(f"{q['a']:.1f} s")
    say("LOOK" if far else "ok", "eye jumps at the cut", ", ".join(far) or "none")
    # transitions
    H = [r for r in R[:-1] if r["transition_out"] in T and r["transition_out"] not in ("carried cut", "action cut", "eye cut", "smash to silence")]; w = end / 60
    say("LOOK" if n > 5 and not 6 * w <= len(H) <= 13 * w + .5 else "ok", "camera transitions", f"{len(H)}; for this length about {7 * w:.0f} to {12 * w:.0f}, the other cuts carry movement")
    C = Counter(r["transition_out"] for r in H); d = [f"{k} x{v}" for k, v in C.items() if v > 2]; say("LOOK" if d else "ok", "same transition again", ", ".join(d) or "no")
    cl = [f"{b['b']:.1f} s" for a, b in zip(H, H[1:]) if b["b"] - a["b"] < 1.2]; say("LOOK" if cl else "ok", "transitions very close", (", ".join(cl) + "; good only as one planned chain") if cl else "no")
    pl = sum(r["transition_out"] in ("cut", "") for r in R[:-1]); say("LOOK" if n > 5 and pl > .35 * n else "ok", "plain cuts with no plan", f"{pl} of {n - 1}")
    # question
    op, main, hole = {}, None, []
    for r in R:
        for v, nm in re.findall(r"(open|close)\s+([\w-]+)", r["question"]):
            if v == "open": op[nm] = r["a"]; main = main if main is not None else r["a"]
            elif nm not in op: say("STOP", "question", f"{at(r)}: closes '{nm}', which was never opened")
            else: op.pop(nm)
        if not op and r["b"] < end - 2.5: hole.append(at(r))
    say("STOP" if main is None or main > 3 else "ok", "first question", "never opened" if main is None else f"opened at {main:.1f} s")
    say("STOP" if op else "ok", "promises kept", ("never closed: " + ", ".join(op)) if op else "every question is answered")
    say("LOOK" if hole else "ok", "nothing left to wonder", ", ".join(hole) or "never")
    # feeling
    t = [r["n"] for r in R]; pk = max(R, key=lambda r: (r["n"], r["a"])); say("LOOK" if n > 5 and max(t) - min(t) < 5 else "ok", "range of feeling", f"{min(t):.0f} to {max(t):.0f}")
    say("LOOK" if n > 5 and not .55 <= pk["a"] / end <= .92 else "ok", "peak", f"at {pk['a']:.1f} s, {pk['a'] / end * 100:.0f}% of the film; best near 65 to 85%")
    rs = any(a["n"] - b["n"] >= 3 for a, b in zip(R, R[1:])); say("ok" if rs or n < 6 else "LOOK", "rest after a peak", "yes" if rs else "the line never drops by 3")
    l, g = 0., []
    for r in R:
        if r["new_thing"]:
            if r["a"] - l > 3.2: g.append(f"{l:.1f} to {r['a']:.1f} s")
            l = r["a"]
    if end - l > 4: g.append(f"{l:.1f} to {end:.1f} s")
    say("LOOK" if g else "ok", "new thing every 3 s", ", ".join(g) or "yes")
    # sound, tactics, own sign
    s = [float((re.findall(r"silence\s*([\d.]*)", r["sound"]) or [""])[0] or .3) for r in R if "silence" in r["sound"]]; say("LOOK" if n > 5 and not 1 <= len(s) <= 3 else "ok", "true silence", f"{len(s)} places, {sum(s):.1f} s; one to three")
    q = Counter(r["tactic"] for r in R if r["tactic"]); say("LOOK" if n > 5 and len(q) < 6 else "ok", "tactics", f"{len(q)} different")
    g = sum(r["sign"].lower() == "yes" for r in R); say("LOOK" if n > 5 and not 2 <= g <= 5 else "ok", "own sign", f"{g} places; two to five")
    print(f"\n{bad} STOP, {look} LOOK, {n} shots, {end:.1f} s")
def main(a):
    if a[:1] == ["new"] and len(a) == 2:
        d = pathlib.Path(a[1]); d = d / "beats.csv" if d.is_dir() else d
        if d.exists(): raise SystemExit(f"{d} exists already. Nothing was changed.")
        shutil.copy(HERE / "assets" / "templates" / "beats.csv", d); print("made", d)
    elif a[:1] == ["check"] and len(a) == 2: R = read(a[1]); check(R); sys.exit(1 if bad else 0)
    elif a[:1] == ["curve"] and len(a) == 2: curve(read(a[1]))
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
