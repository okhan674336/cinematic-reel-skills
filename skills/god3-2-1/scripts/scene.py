#!/usr/bin/env python3
"""Visual command: for every scene of a reel choose the method, departments, effects, Realism keywords and laws, then lay them on every frame.
  scene.py suggest "fisherman pulls net on a boat, rain, morning"   what this scene needs, from all lists
  scene.py suggest "astronaut drops a hammer on the moon"           the same, by the nature of the Moon
  scene.py new WORK [beats.csv]         scenes.csv; times are taken from beats.csv when given
  scene.py fill WORK/scenes.csv         writes suggestions into empty cells, marked ? . You choose, change and delete; ? may not stay
  scene.py check WORK/scenes.csv [planned]
  scene.py frames WORK/scenes.csv [FPS] frames.csv: one line for each frame with its values, keywords and the thing to enlarge
Columns. words: plain scene words. world: earth, moon, mars inside, earth@12000, orbit, spacestation, space, underwater ... (nature.py worlds). see: what the viewer sees. method: 3D, real photo, scan, cutaway, drawing ... Lists are separated by ;
beings: who lives in the scene, or none. contacts: "boot on wet deck; hand on rope", or "none: reason".
changes: numbers that move through the scene, for example  rotor rpm 350>300>120; height m 40>12>0   (equal time between the numbers)
join: how it hands over to the next scene. If a number really jumps there, write  jump: reason
      If the world changes there, write  world: the familiar thing that shows it
proof: which stills, sheets and clips of this scene were looked at."""
import sys, csv, re, pathlib
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lib, real, nature, being, roles
COLS = ["scene", "from_s", "to_s", "words", "world", "see", "method", "departments", "beings", "effects", "keywords", "laws", "contacts", "changes", "camera", "join", "proof"]
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).strip()
split = lambda s: [x.strip() for x in (s or "").split(";") if x.strip()]
CORE = ["Visual command", "Camera", "Lighting", "Visual effects", "Laws of nature", "Colour"]
DEPT = {"Living beings and anatomy": "people animal body organ cell plants", "Costume": "people cloth", "Makeup and hair": "people skin hair", "Art": "indoor city building street kitchen old history", "AI and code visuals": "machine aircraft vehicle ship engine space cell"}
STOP = set("the and with for from into onto over under his her its their this that then when who what are was were a an in on at of to by is it as up down near away off out runs run drops drop falls fall lands land floats float drives drive pulls pull moves move goes comes shows small big large red blue green white black yellow brown orange grey very two three one".split())

def expand(text):
    W = real.words(text); B = being.inside(text)
    for b in B: W |= real.words("people" if b["name"].startswith("human") else "animal"); W |= {"skin"}
    return W, B
def plain(text): return [w for w in dict.fromkeys(re.findall(r"[a-z]+", text.lower())) if w not in STOP and len(w) > 2]
_S = None
def groups():
    global _S
    if _S is None: _S = [g for g in lib.sections() if not re.search(r"mistake|general rules|render|software|engine words|prompt|avoid", g[2] + " " + g[3] + " " + g[4], re.I) and not g[0].startswith("17")]
    return _S
def keywords(text, W, B, w=None, n=14):
    """Best groups of the library for these words: heading hits count most; no file may fill the list alone."""
    w = nature.world(w or nature.find_world(text)); special = {x for x, y in (("without air", not nature.air(w)), ("without weight", not nature.heavy(w)), ("low weight", .05 <= w["g"] < 7), ("people away from earth", w["name"] != "earth" and "people" in W), ("inside a cabin or base", w["inside"])) if y}
    q = plain(text); tags = [w for w in W if w not in q and len(w) > 3]; L = []
    st = lambda w: re.escape(w[:-1] if w.endswith("s") and len(w) > 4 else w) + r"(s|es)?\b"
    more = []
    for b in B: more += [x for x in ([being.names(b)[0], "body", "hand", "face"] if b["name"].startswith("human") else [being.names(b)[0], b["group"]]) if x not in q]
    for f, part, cat, sub, g, k in groups():
        if f.startswith("14") and not W & {"organ", "cell", "body"}: continue
        head = f"{cat} {sub} {g}".lower(); body = " ".join(k).lower()
        s = sum(5 * bool(re.search(r"\b" + st(w), head)) + 1.5 * bool(re.search(r"\b" + st(w), body)) for w in q) + sum(1.5 * bool(re.search(r"\b" + st(w), head)) for w in more) + sum(1.2 * bool(re.search(r"\b" + re.escape(w), head)) for w in tags)
        if cat.lower() in special: s += 12
        if f.startswith("23") and w["name"] == "earth": s = 0
        if s: L.append((s, f, sub or cat, g, k))
    L.sort(key=lambda x: -x[0]); out, per = [], {}; live = ("08", "11", "14", "18", "19", "20")      # first a place for body, laws, distance and world; then the best of all
    first = ([x for x in L if x[1][:2] in live][:4] if B else []) + [x for x in L if x[1][:2] == "21"][:1] + [x for x in L if x[1][:2] == "22"][:1] + [x for x in L if x[1][:2] == "23"][:3]
    for s, f, sub, g, k in first + [x for x in L if x not in first]:
        if per.get(f, 0) < 3 and len(out) < n: per[f] = per.get(f, 0) + 1; hit = [x for x in k if any(re.search(r"\b" + st(w), x.lower()) for w in q)]; out.append((f, sub, g, list(dict.fromkeys(hit + k))[:4]))
    return out
def effects(W): T = sorted((t for t in real.tech() if real.fits(t["when"], W)), key=lambda t: not t["mine"]); return [t["name"] for t in T if "always" not in t["when"].split()], [t["name"] for t in T if "always" in t["when"].split()]
def depts(W): return CORE + [d for d, t in DEPT.items() if set(t.split()) & W]
def laws(W, w="earth"): L = sorted(nature.fitting(W, w), key=lambda x: (x["name"] != "Gravity", x["group"] != "worlds")); return [x["name"] for x in L if "always" not in x["when"].split()], [x["name"] for x in L if "always" in x["when"].split()]

def suggest(text):
    W, B = expand(text); w = nature.world(nature.find_world(text)); e, ea = effects(W); l, la = laws(W, w); p = lambda t, x: print(f"\n{t}\n  " + x)
    print("Understood as:", ", ".join(sorted(W & set(real.TAG)) or ["nothing known: use simple words such as outdoor, water, people, machine"]))
    print("WORLD:", w["said"], f"- weight {w['g']/9.81:.2f} of Earth, " + ("under water" if w["kind"] == "medium" else "air" if nature.air(w) else "no air") + ". " + (w["diff"] if w["name"] != "earth" else "Another place? Name it in the words.")); p("DEPARTMENTS", "; ".join(depts(W))); p("BEINGS", "; ".join(being.names(b)[0] for b in B) or "none"); p("EFFECTS for this scene", "; ".join(e) or "none beyond the ones for every scene"); p("EFFECTS in every scene", "; ".join(ea))
    p("LAWS for this scene", "; ".join(l)); p("LAWS in every scene", "; ".join(la)); print("\nREALISM KEYWORDS (choose 8 or more that are really visible)")
    for f, s, g, k in keywords(text, W, B): print(f"  [{f[:2]}] {s} > {g}: " + "; ".join(k))
    print("\nMore: lib.py search WORD, real.py find EFFECT, nature.py law NAME, being.py card NAME")

def read(f):
    with open(f, encoding="utf-8-sig", newline="") as h: return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(h)]
def write(f, R):
    with open(f, "w", newline="", encoding="utf-8") as h: w = csv.DictWriter(h, COLS, extrasaction="ignore"); w.writeheader(); w.writerows(R)
AIRLESS = {"god rays", "volumetric lights", "heat haze distortion", "flow maps + mist"}; FAR = {"atmospheric scattering", "volumetric clouds", "volumetric fog", "volumetric smoke", "ripple simulation", "caustics", "leaf translucency", "alpha-cut foliage", "instanced foliage"}
LIQUID = {"ripple simulation", "caustics", "wetness", "shoreline wetness", "splash", "depth colour", "flow maps + mist", "steam"}
AIRWORD = re.compile(r"\b(wind|breeze|haze|hazy|mist|fog|smoke|cloud|flutter|rain|puddle|steam|flame|rainbow|streams? from the roots|gust)", re.I)
def new(d, beats=None):
    p = pathlib.Path(d); p = p / "scenes.csv" if p.is_dir() else p
    if p.exists(): raise SystemExit(f"{p} exists already. Nothing was changed.")
    R = [dict.fromkeys(COLS, "") | {"scene": str(i + 1), "from_s": b["start"], "to_s": b["end"], "see": b.get("new_thing", ""), "camera": b.get("move", ""), "join": b.get("transition_out", "")} for i, b in enumerate(read(beats))] if beats else [dict.fromkeys(COLS, "") | {"scene": "1", "from_s": "0", "to_s": "2"}]
    write(p, R); print("made", p, f"with {len(R)} scenes. Write words and see, then: scene.py fill")
def fill(f):
    R = read(f); n = 0
    for r in R:
        t = r["words"] + " " + r["see"]
        if not plain(t): continue
        w = nature.world(r["world"].lstrip("? ") or nature.find_world(t)) or nature.world("earth"); W, B = expand(t); Q = keywords(t, W, B, w); S = dict(world=[w["said"]], departments=depts(W), beings=[being.names(b)[0] for b in B] or ["none"], effects=[x for x in effects(W)[0] if (nature.air(w) or x.lower() not in AIRLESS | FAR) and (w["lrho"] or x.lower() not in LIQUID)][:18], laws=laws(W, w)[1][:4] + laws(W, w)[0][:5], keywords=[k for x in Q for k in x[3][:2]][:16])
        for c, v in S.items():
            if not r[c] and v: r[c] = "? " + "; ".join(v); n += 1
    write(f, R); print(f"{n} cells filled in {f}. Each begins with ? : keep what is really seen, change the rest, then delete the ?")

def changes(s):
    out = {}
    for x in split(s):
        m = re.match(r"(.+?)\s+(-?[\d.]+(?:\s*>\s*-?[\d.]+)+)$", x)
        if not m: return None
        out[m[1].strip().lower()] = [float(v) for v in m[2].split(">")]
    return out
def curve(P, u):
    """Smooth way through the numbers that never overshoots (monotone cubic) and does not brake at the keys."""
    n = len(P) - 1; d = [P[i + 1] - P[i] for i in range(n)]; m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n)] + [d[-1]]
    x = min(max(u, 0), 1) * n; i = min(int(x), n - 1); t = x - i
    return P[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * t * (1 - t) ** 2 + P[i + 1] * t * t * (3 - 2 * t) + m[i + 1] * t * t * (t - 1)

def check(f, planned=False, fps=30):
    f = pathlib.Path(f)
    if not f.is_file(): print(f"STOP  {f.name} not found. Make it with: scene.py new WORK beats.csv"); return 1
    R = read(f); have = {norm(x): g[0] for g in lib.sections() for x in g[5]}; T = {t["name"].lower(): t for t in real.tech()}; L = {x["name"].lower() for x in nature.laws()}; D = {r["dept"].lower() for r in roles.load()}
    bad, look, end, prev, used, total = [], [], 0.0, None, set(), 0
    for r in R:
        s = r["scene"]; B = lambda w: bad.append((s, w)); K = lambda w: look.append((s, w))
        try: a, b = float(r["from_s"]), float(r["to_s"])
        except ValueError: B("from_s and to_s must be numbers"); continue
        if abs(a - end) > .5 / fps: B(f"starts at {a:g} s, but the scene before ends at {end:g} s: frames without a plan, or planned twice")
        if b <= a: B("ends before it starts")
        end = b; e = [c for c in COLS[3:16] if not r[c]]; q = [c for c in COLS if r[c].startswith("?")]
        if e: B("empty: " + ", ".join(e))
        if q: B("only suggested, not chosen: " + ", ".join(q))
        W, who = expand(r["words"] + " " + r["see"]); clean = lambda c: split(r[c].lstrip("? "))
        w = nature.world(r["world"].lstrip("? ")) if r["world"] else None
        if r["world"] and not w: B("unknown world: " + r["world"] + " (nature.py worlds)")
        elif w:
            f2 = nature.find_world(r["words"] + " " + r["see"])
            if f2 != "earth" and w["name"] != f2 and not (f2 == "space" and w["name"] != "earth") and "seen" not in r["world"]: B(f"the words name {f2}, but the world is {w['said']}. If {f2} is only seen in the sky, write: {w['name']} (seen from here)")
            if not w["lrho"]: x = [k for k in clean("effects") if k.lower() in LIQUID]; x and K(f"no open liquid in this world ({w['said']}); right only for something else: " + ", ".join(x))
            if not nature.air(w):
                x = [k for k in clean("effects") if k.lower() in AIRLESS]; x and B(f"no air in this world ({w['said']}), so not: " + ", ".join(x))
                x = [k for k in clean("effects") if k.lower() in FAR]; x and K("only on a planet seen from outside, in a cabin or a gas cloud: " + ", ".join(x))
                x = [k for k in clean("keywords") if AIRWORD.search(k)]; x and K(f"needs air or liquid; there is none ({w['said']}): " + ", ".join(x))
            if prev and prev[3] and (abs(prev[3]["g"] - w["g"]) > .5 or nature.air(prev[3]) != nature.air(w)) and "world:" not in prev[0]["join"].lower(): B(f"the world changes from {prev[3]['said']} to {w['said']}; write in join of scene {prev[0]['scene']}  world: what shows it")
        x = [k for k in clean("departments") if k.lower() not in D]; x and B("unknown department: " + ", ".join(x))
        miss = [d for d in depts(W) if d.lower() not in {k.lower() for k in clean("departments")}]; miss and K("department not called: " + ", ".join(miss))
        E = [k.lower() for k in clean("effects")]; used |= set(E); x = [k for k in E if k not in T]; x and B("unknown effect: " + ", ".join(x) + " (real.py list)")
        kw = [norm(k) for k in clean("keywords")]; ok = [k for k in kw if k in have]; no = [k for k in kw if k not in have]; total += len(set(ok))
        if no: B("not in the Realism library: " + ", ".join(no[:6]))
        if len(set(ok)) < 8: B(f"{len(set(ok))} Realism keywords; 8 or more are needed")
        elif len({have[k] for k in ok}) < 3: B("all keywords come from one or two guides: also take light, contact, air, physics")
        if prev and kw and len(set(kw) & set(prev[1])) / len(set(kw)) > .7: K("almost the same keywords as the scene before: what is new to see?")
        x = [k for k in clean("laws") if k.lower() not in L]; x and B("unknown law: " + ", ".join(x) + " (nature.py laws)")
        if w: x = [k for k in clean("laws") for y in nature.laws() if y["name"].lower() == k.lower() and not nature.holds(y, w)]; x and B(f"this law does not act in this world ({w['said']}): " + ", ".join(x))
        if len(clean("laws")) < 2: B("fewer than 2 laws of nature")
        if who:
            nb = [being.names(w)[0] for w in who]
            if norm(r["beings"]) in ("", "none"): B("a being is in the scene (" + ", ".join(nb) + ") but beings says none")
            elif sum(have[k][:2] in ("08", "11", "12", "14", "18", "19", "20", "23") for k in ok) < 3: B("beings need 3 keywords of body and movement (guides 08, 11, 14, 18, 19, 20)")
        if r["contacts"].lower().startswith("none") and len(r["contacts"]) < 12: B("contacts: none needs a reason")
        c = changes(r["changes"])
        if r["changes"] and c is None: B("changes must look like: height m 40>12>0; rpm 350>300")
        if prev and c and prev[2]:
            for k in c.keys() & prev[2].keys():
                p, n = prev[2][k][-1], c[k][0]
                if abs(p - n) > .02 * max(1e-9, max(map(abs, prev[2][k] + c[k]))) and "jump:" not in prev[0]["join"].lower(): B(f"{k} ends at {p:g} in the scene before and starts at {n:g} here: a jump between two frames")
        if not planned and len(r["proof"]) < 6: B("not proved: say which frames were looked at")
        prev = (r, kw, c or {}, w)
    rf = f.parent / "realism.csv"
    if rf.is_file():
        lost = [r["name"] for r in read(rf) if r["part"] == "T" and r["status"].lower() == "use" and r["name"].lower() not in used and "always" not in T.get(r["name"].lower(), {"when": ""})["when"].split()]
        if lost: bad.append(("all", "planned in realism.csv, but in no scene: " + ", ".join(lost)))
    if not R: bad.append(("-", "no scene"))
    for s, w in bad: print(f"STOP  scene {s}: {w}")
    for s, w in look: print(f"LOOK  scene {s}: {w}")
    print(f"\n{len(R)} scenes, {end:g} s, {round(end*fps)} frames, {len(used)} special effects, {total} Realism keywords. " + (f"{len(bad)} STOP." if bad else "No STOP.")); return 1 if bad else 0

def frames(f, fps=30):
    f = pathlib.Path(f); R = read(f); o = f.with_name("frames.csv"); n = 0; steps = {}
    with open(o, "w", newline="", encoding="utf-8") as h:
        w = csv.writer(h); w.writerow(["frame", "time", "scene", "world", "part", "values", "effects", "keywords", "laws", "camera", "enlarge", "seen"]); last = {}
        for r in R:
            a, b = round(float(r["from_s"]) * fps), round(float(r["to_s"]) * fps); c = changes(r["changes"]) or {}; E = split(r["contacts"]) + split(r["keywords"]) + split(r["beings"])
            for i in range(a, b):
                u = (i - a) / max(1, b - a - 1); v = {k: curve(p, u) for k, p in c.items()}
                for k, x in v.items():
                    if k in last and last[k][0] == i - 1: steps[k] = max(steps.get(k, (0, 0)), (abs(x - last[k][1]), i))
                    last[k] = (i, x)
                w.writerow([i, f"{i/fps:.3f}", r["scene"], r["world"], f"{u:.2f}", "; ".join(f"{k} {x:.4g}" for k, x in v.items()), r["effects"], r["keywords"], r["laws"], r["camera"], E[(i - a) // 5 % len(E)] if E else "", ""]); n += 1
    print(f"{o}: {n} frames"); [print(f"  {k}: largest step {s:.4g} in one frame, at frame {i}") for k, (s, i) in steps.items()]
    print("Use the values in the scene code. 'enlarge' names one contact, detail or being to look at closely in each frame; write yes in 'seen' only after looking.")

def main(a):
    c, r = (a[0], a[1:]) if a else ("", [])
    if c == "suggest" and r: suggest(" ".join(r))
    elif c == "new" and r: new(*r[:2])
    elif c == "fill" and r: fill(r[0])
    elif c == "check" and r: sys.exit(check(r[0], r[1:] == ["planned"]))
    elif c == "frames" and r: frames(r[0], float(r[1]) if len(r) > 1 else 30)
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
