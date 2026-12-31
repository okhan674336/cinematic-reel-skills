#!/usr/bin/env python3
"""Hindi (or any) subtitles from the real word times of the voice. New in god3.2.1.
  srt.py WORDS.json TEXT.txt OUT.hi_IN.srt
WORDS.json: the spoken words with times: [[{"w":"Yeh","t":0.0,"e":0.2}, ...], ...] line by line, a flat list, or {"lines": [...]}.
TEXT.txt: the same lines in the script of the subtitles, UTF-8, one spoken line each, with exactly as many words as were spoken.
Breaks come at punctuation, never in the middle of a short phrase; each subtitle stays 0.8 s or longer where the line allows.
The .hi_IN part of the name tells Facebook the language."""
import sys, json, pathlib
sys.stdout.reconfigure(encoding="utf-8"); MAX, MIN = 42, .8

def main(wj, tx, out):
    J = json.loads(pathlib.Path(wj).read_text(encoding="utf-8-sig")); J = J["lines"] if isinstance(J, dict) else J; W = [w for l in J for w in (l if isinstance(l, list) else [l])]
    T = [l.split() for l in pathlib.Path(tx).read_text(encoding="utf-8-sig").splitlines() if l.strip()]; n = sum(map(len, T))
    if n != len(W):
        k = 0
        for l in T: print(len(l), "|", " ".join(l), "|", " ".join(w["w"] for w in W[k:k + len(l)])); k += len(l)
        raise SystemExit(f"STOP  {n} words in the text, {len(W)} spoken. The line where both stop agreeing is the wrong one.")
    O = []; k = 0
    for l in T:
        P = [[]]                                                        # phrases: (index, word)
        for i, w in enumerate(l):
            P[-1].append((k + i, w))
            if w[-1] in "।?!….," and i < len(l) - 1: P.append([])
        k += len(l); text = lambda p: " ".join(w for _, w in p); dur = lambda p: W[p[-1][0]]["e"] - W[p[0][0]]["t"]; i = 0
        while i < len(P):                                               # too short: join with the neighbour of the same line
            if dur(P[i]) < MIN and len(P) > 1:
                N = [j for j in (i + 1, i - 1) if 0 <= j < len(P) and len(text(P[i]) + text(P[j])) < MAX]
                if N: a, b = sorted((i, N[0])); P[a:b + 1] = [P[a] + P[b]]; i = 0; continue
            i += 1
        for p in P:                                                     # too long: cut near the middle
            Q = [p]
            while any(len(text(q)) > MAX and len(q) > 1 for q in Q):
                j = next(j for j, q in enumerate(Q) if len(text(q)) > MAX and len(q) > 1); q = Q[j]; c = min(range(1, len(q)), key=lambda c: abs(len(text(q[:c])) - len(text(q[c:])))); Q[j:j + 1] = [q[:c], q[c:]]
            O += [[W[q[0][0]]["t"], W[q[-1][0]]["e"], text(q)] for q in Q]
    for a, b in zip(O, O[1:]): a[1] = round(max(a[1], min(b[0] - .02, a[1] + .4)) if b[0] - .02 > a[1] else b[0] - .001, 3)
    f = lambda x: (lambda m: f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}")(round(x * 1000))
    pathlib.Path(out).write_text("\n".join(f"{i}\n{f(a)} --> {f(b)}\n{t}\n" for i, (a, b, t) in enumerate(O, 1)), encoding="utf-8", newline="\n")
    s = [t for a, b, t in O if b - a < MIN]; print(f"{len(O)} subtitles -> {out}" + (f"\nLOOK  shorter than {MIN} s: " + " | ".join(s) if s else ""))
if __name__ == "__main__": main(*sys.argv[1:]) if len(sys.argv) == 4 else print(__doc__)
