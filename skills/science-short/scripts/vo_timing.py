"""Tighten an ElevenLabs voiceover and build timeline.json (scenes, marks, word-highlight captions).

Reads short.json from the current folder:
{
  "ids":   ["hook", "push", ..., "cta", "loop"],          # one scene per script line, in order
  "lines": ["Roman Hinglish line with CAPS for stressed words", ...],   # caption text, same count as ids
  "marks": [["hook", "ship", 0, "par", 1], ...],          # [scene, mark_name, line_index, word, occurrence]
  "cta_chips": [[8, "steel", 1], ...],                      # optional: words in the CTA line that pop chips
  "cta_scene": "cta",                                       # optional, default "cta"
  "groups": null,                                           # [[first_seg, last_seg], ...] per line, or null = auto
  "p_in": 0.16, "p_line": 0.26, "tempo": 1.0,               # pause inside a line, pause between lines, speed-up
  "noise": "-36dB", "dmin": 0.16                            # silence detection
}

Usage:
  python3 vo_timing.py segments vo_t1.mp3   # list speech segments + the auto grouping, nothing written
  python3 vo_timing.py build vo_t1.mp3      # write vo_tight.wav, vo.wav, timeline.json
Target: total 55-59 s for a Short. Lower p_in/p_line or raise tempo (max ~1.08) if long.
"""
import json, math, os, re, subprocess, sys

VO_OFFSET = 0.15   # voice starts 150 ms into the video (matches adelay=150 in mix.sh)
TAIL = 0.55        # hold after the last word (loop line)
SR = 44100


def load_cfg():
    cfg = json.load(open("short.json", encoding="utf-8"))
    assert len(cfg["ids"]) == len(cfg["lines"]), "ids and lines must have the same length"
    cfg.setdefault("marks", [])
    cfg.setdefault("cta_chips", [])
    cfg.setdefault("cta_scene", "cta")
    cfg.setdefault("groups", None)
    cfg.setdefault("p_in", 0.16)
    cfg.setdefault("p_line", 0.26)
    cfg.setdefault("tempo", 1.0)
    cfg.setdefault("noise", "-36dB")
    cfg.setdefault("dmin", 0.16)
    return cfg


def detect_segments(path, noise, dmin):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", f"silencedetect=noise={noise}:d={dmin}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout.strip())
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    segs, cur = [], 0.0
    for s, e in zip(starts, ends + [dur] * (len(starts) - len(ends))):
        if s - cur > 0.05:
            segs.append([cur, s])
        cur = e
    if dur - cur > 0.05:
        segs.append([cur, dur])
    return segs, dur


def phrases(line):
    return [p.strip() for p in re.split(r"\.\.\.|[.,?!—…;:]", line) if re.search(r"\w", p)]


def auto_groups(segs, lines, lam=1.0):
    """First guess at which speech segments belong to which line: each line's speech time should be proportional
    to its letter count (dynamic programming), with a small bonus for breaking at longer pauses.
    Exact on Short 3; one segment off on two lines of Short 2, so always check the printout."""
    n, L = len(segs), len(lines)
    if n < L:
        raise SystemExit(f"Only {n} speech segments for {L} lines: lower dmin or use a noise floor like -40dB")
    d = [b - a for a, b in segs]
    gap = [segs[k + 1][0] - segs[k][1] for k in range(n - 1)] + [0.0]
    w = [len(re.sub(r"[^\w]", "", l)) for l in lines]
    E = [x / sum(w) * sum(d) for x in w]
    pre = [0.0]
    for x in d:
        pre.append(pre[-1] + x)
    INF = float("inf")
    best = [[INF] * (n + 1) for _ in range(L + 1)]
    arg = [[None] * (n + 1) for _ in range(L + 1)]
    best[0][0] = 0.0
    for i in range(1, L + 1):
        for k in range(i, n - (L - i) + 1):
            for j in range(i - 1, k):
                if best[i - 1][j] == INF:
                    continue
                c = (pre[k] - pre[j] - E[i - 1]) ** 2 / E[i - 1] - (lam * gap[k - 1] if i < L else 0.0)
                if best[i - 1][j] + c < best[i][k]:
                    best[i][k], arg[i][k] = best[i - 1][j] + c, j
    groups, k = [], n
    for i in range(L, 0, -1):
        j = arg[i][k]
        groups.append([j, k - 1])
        k = j
    return groups[::-1]


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def align(lines, line_spans):
    """Spread each line's words over its speech sub-segments, weighted by word length."""
    all_words = []
    for li, (text, subs) in enumerate(zip(lines, line_spans)):
        words = text.split()
        weights = [len(re.sub(r"[^\w]", "", w)) + 1.5 for w in words]
        tot_speech = sum(b - a for a, b in subs)
        tot_w = sum(weights)
        cursor, out = 0.0, []

        def to_abs(x):
            acc = 0.0
            for a, b in subs:
                if x <= acc + (b - a) + 1e-9:
                    return a + (x - acc)
                acc += b - a
            return subs[-1][1]

        for w, wt in zip(words, weights):
            ws = cursor / tot_w * tot_speech
            we = (cursor + wt) / tot_w * tot_speech
            cursor += wt
            out.append({"w": w, "start": to_abs(ws), "end": to_abs(we), "line": li,
                        "hot": w.strip(".,!?—'\"").isupper() and len(norm(w)) > 1 and not w.strip(".,!?").isdigit()})
        all_words.append(out)
    return all_words


def chunks_of(words):
    """Caption chunks: break at punctuation/dashes, max ~4 words per chunk."""
    phrases, cur = [], []
    for w in words:
        if w["w"] == "—" and cur:
            cur.append(w)
            phrases.append(cur)
            cur = []
            continue
        cur.append(w)
        if re.search(r"(\.\.\.|[.?!,])['\"]?$", w["w"]):
            phrases.append(cur)
            cur = []
    if cur:
        phrases.append(cur)
    merged = []
    for p in phrases:
        cnt = len([x for x in p if x["w"] != "—"])
        if merged and cnt == 1 and len(merged[-1]) <= 3:
            merged[-1].extend(p)
        else:
            merged.append(p)
    chunks = []
    for p in merged:
        n = len(p)
        k = math.ceil(n / 4)
        size = math.ceil(n / k)
        for i in range(0, n, size):
            chunks.append(p[i:i + size])
    return chunks


def build(cfg, line_spans):
    ids, lines = cfg["ids"], cfg["lines"]
    words = align(lines, line_spans)
    O = VO_OFFSET
    starts = [line_spans[i][0][0] + O for i in range(len(lines))]
    total = line_spans[-1][-1][1] + O + TAIL
    scenes = []
    for i, sid in enumerate(ids):
        st = 0.0 if i == 0 else starts[i] - 0.12
        en = total if i == len(ids) - 1 else starts[i + 1] - 0.12
        scenes.append({"id": sid, "start": round(st, 3), "end": round(en, 3), "marks": {}})
    sc = {s["id"]: s for s in scenes}

    def find(li, word, occ):
        k = 0
        for w in words[li]:
            if norm(w["w"]) == norm(word):
                k += 1
                if k == occ:
                    return w["start"] + O
        raise SystemExit(f"mark word '{word}' (occurrence {occ}) not found in line {li}: {lines[li]}")

    for sid, name, li, word, occ in cfg["marks"]:
        sc[sid]["marks"][name] = round(find(li, word, occ) - sc[sid]["start"], 3)
    if cfg["cta_chips"] and cfg["cta_scene"] in sc:
        cs = sc[cfg["cta_scene"]]
        cs["marks"]["chips"] = [round(find(li, w, o) - cs["start"], 3) for li, w, o in cfg["cta_chips"]]
    caps = []
    for li, ws in enumerate(words):
        for ch in chunks_of(ws):
            caps.append({"start": round(ch[0]["start"] + O, 3), "end": round(ch[-1]["end"] + O + 0.08, 3),
                         "words": [{"w": w["w"], "start": round(w["start"] + O, 3), "end": round(w["end"] + O, 3), "hot": w["hot"]} for w in ch]})
    for a, b in zip(caps, caps[1:]):   # hold each caption until the next starts (max 0.6 s), never overlapping
        if b["start"] - a["end"] < 0.6:
            a["end"] = b["start"]
    return {"total": round(total, 3), "vo_offset": O, "scenes": scenes, "captions": caps}


def tighten(cfg, src, groups, segs, dur):
    """Cut each speech segment, rejoin with short pauses, optional speed-up. Returns per-line spans in output seconds."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    PRE, POST = 0.03, 0.05
    line_of = {k: li for li, (a, b) in enumerate(groups) for k in range(a, b + 1)}
    pieces, t, spans_seg = [], 0.0, []
    for k, (a, b) in enumerate(segs):
        a0, b0 = max(0.0, a - PRE), min(dur, b + POST)
        y = x[int(a0 * SR):int(b0 * SR)].copy()
        f = int(0.01 * SR)
        y[:f] *= np.linspace(0, 1, f)
        y[-f:] *= np.linspace(1, 0, f)
        spans_seg.append([t + (a - a0), t + (a - a0) + (b - a)])
        pieces.append(y)
        t += len(y) / SR
        if k < len(segs) - 1:
            gap = max((cfg["p_line"] if line_of[k] != line_of[k + 1] else cfg["p_in"]) - PRE - POST, 0.04)
            pieces.append(np.zeros(int(gap * SR), np.float32))
            t += gap
    y = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "vo_tight.wav"],
                   input=y.astype(np.float32).tobytes(), check=True)
    T = cfg["tempo"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "vo_tight.wav", "-af", f"atempo={T}", "-ar", str(SR), "vo.wav"], check=True)
    spans_seg = [[a / T, b / T] for a, b in spans_seg]
    return [spans_seg[a:b + 1] for a, b in groups], t / T


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("segments", "build"):
        raise SystemExit(__doc__)
    mode, src = sys.argv[1], sys.argv[2]
    cfg = load_cfg()
    segs, dur = detect_segments(src, cfg["noise"], cfg["dmin"])
    groups = cfg["groups"] or auto_groups(segs, cfg["lines"])
    assert groups[-1][1] == len(segs) - 1, f"groups cover {groups[-1][1] + 1} segments but {len(segs)} were detected"
    if mode == "segments":
        print(f"{len(segs)} segments, {dur:.2f} s raw  ({'groups from short.json' if cfg['groups'] else 'AUTO groups: check them'})")
        for li, (a, b) in enumerate(groups):
            durs = " ".join(f"{segs[k][1] - segs[k][0]:.2f}" for k in range(a, b + 1))
            print(f"line {li:2d} segs {a:2d}-{b:2d}  [{durs}]")
            print(f"        phrases: {' | '.join(phrases(cfg['lines'][li]))}")
        print("Each line's segment lengths should follow its phrase lengths. If a boundary looks wrong, move one")
        print("segment across it and put the fixed list in short.json as \"groups\".")
        print("groups:", json.dumps(groups))
        return
    spans, vdur = tighten(cfg, src, groups, segs, dur)
    tl = build(cfg, spans)
    json.dump(tl, open("timeline.json", "w"), indent=1)
    print("vo", round(vdur, 2), "total", tl["total"], "captions", len(tl["captions"]))
    for s in tl["scenes"]:
        print(f"{s['id']:12s} {s['start']:7.2f} {s['end']:7.2f} {s['marks']}")


if __name__ == "__main__":
    main()
