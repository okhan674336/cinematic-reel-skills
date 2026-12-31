#!/usr/bin/env python3
"""Living beings: body plan, proportions, joint limits, gait, and a sheet that must be proved for each being in a film.
  being.py list                       beings with a card
  being.py card NAME                  inside, outside, movement, surroundings, and numbers for its size
  being.py body HEIGHT                human segment lengths and landmarks in cm
  being.py age YEARS                  heads in the height
  being.py joints [NAME]              human joint limits in degrees: easy range and end range
  being.py gait LEG [SPEED] [--on moon]   step length, steps a second, walk or run, with the weight of that world
  being.py pose FILE.csv [FPS]        checks every frame: columns frame,being,joint,degrees. Joint names: being.py joints
  being.py new WORK "woman, elephant" makes beings.csv, 16 lines for each being
  being.py check WORK/beings.csv [planned]
Fill: answer yes or out. details = at least 2 words of the Realism library (08, 11, 14, 18, 19, 20), separated by ;  proof = what was looked at. out needs a true reason in proof."""
import sys, csv, re, math, pathlib
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lib, nature
F = pathlib.Path(__file__).resolve().parent.parent / "assets" / "beings.txt"
K = ("name", "group", "size", "kg", "leg", "foot", "kmh", "inside", "outside", "moves", "world")
# name: (easy low, easy high, end low, end high, what the numbers mean). Common clinical ranges for healthy adults, rounded.
JOINT = {"shoulder flexion": (-20, 120, -60, 180, "arm forward up; minus = back"), "shoulder abduction": (0, 100, 0, 180, "arm sideways up; above 90 the blade must turn"),
 "shoulder rotation": (-50, 60, -90, 90, "minus = inwards"), "elbow": (5, 135, 0, 150, "0 = straight; never below"), "forearm": (-60, 60, -80, 80, "minus = palm down"),
 "wrist flexion": (-35, 40, -70, 80, "minus = back of the hand up"), "wrist side": (-10, 20, -20, 30, "minus = thumb side"), "finger knuckle": (0, 80, -30, 90, "0 = in line with the palm"),
 "finger middle": (0, 90, 0, 110, "never backwards"), "finger end": (0, 50, 0, 80, "follows the middle joint at about two thirds"), "thumb end": (0, 60, -10, 80, ""),
 "hip flexion": (-10, 90, -30, 120, "minus = leg back"), "hip abduction": (-10, 30, -30, 45, "minus = across"), "hip rotation": (-30, 30, -45, 45, "minus = inwards"),
 "knee": (0, 120, 0, 140, "0 = straight; never below"), "ankle": (-30, 12, -50, 20, "minus = toes down"), "foot tilt": (-15, 20, -20, 35, "plus = sole inwards"), "big toe": (-10, 50, -45, 70, "plus = up, needed to push off"),
 "neck flexion": (-35, 35, -60, 50, "minus = look up"), "neck side": (-25, 25, -45, 45, ""), "neck turn": (-55, 55, -80, 80, ""), "trunk flexion": (-10, 50, -30, 80, "whole back; more comes from the hips"), "trunk side": (-15, 15, -35, 35, ""), "trunk turn": (-25, 25, -45, 45, "chest part, not the waist"),
 "jaw": (0, 20, 0, 35, "opening"), "eye": (-15, 15, -45, 45, "beyond 15 to 20 the head follows")}
# share of standing height (Drillis and Contini, in Winter, Biomechanics and Motor Control of Human Movement)
SEG = [("eyes above ground", .936), ("chin above ground", .870), ("shoulder joint above ground", .818), ("elbow above ground", .630), ("hip joint above ground", .530), ("wrist above ground", .485), ("fingertip above ground", .377), ("knee above ground", .285), ("ankle above ground", .039), ("head height", .130), ("shoulder width", .259), ("hip width", .191), ("upper arm", .186), ("forearm", .146), ("hand", .108), ("thigh", .245), ("shin", .246), ("foot length", .152)]
AGE = [(0, 4), (2, 5), (6, 6), (12, 7), (18, 7.5)]
PART = [("true look", "real photos of this kind, age and build beside the picture, two angles"), ("skeleton", "segment lengths and landmarks; body, card or guide 14"), ("muscle and fat", "which muscle works now, which hangs; what slides under the skin"),
 ("joints", "every bend within the limits, no jump; being.py pose"), ("cover", "skin, fur, feathers, scales: direction, thin and thick places, marks"), ("face and eyes", "lids, shine, look, small movements, mood"),
 ("hands, feet, claws", "count, pads, nails, grip or stance"), ("weight and balance", "plumb line falls in the base; load changes the stance"), ("main movement", "order of feet, wings or fins; speed fits size; being.py gait"),
 ("small life", "breath, blink, pulse, ear, tail; two beings never in time together"), ("ground touch", "no slide, no gap; print, dust, bent grass, contact shadow"), ("touch with things and others", "both sides give way; weight is carried"),
 ("light on the body", "same source as the place; thin parts glow; eyes mirror the scene"), ("air, water, heat", "wind, rain, sweat, breath, wetness fit the place"), ("reaction", "sees, decides, moves, touches, recovers"), ("inside", "organs, vessels, bone in a cutaway: place, colour, movement, label")]

def cards():
    return [dict(zip(K, [x.strip() for x in l.split(" | ")])) for l in F.read_text(encoding="utf-8").splitlines() if l.strip() and l[0] not in "#@"]
def names(c): m = re.match(r"([^(]+)(?:\((.*)\))?", c["name"]); return [m[1].strip()] + (m[2] or "").split()
def find(w): w = w.lower().strip(); return next((c for c in cards() if w in names(c)), None)
def inside(text):
    """Beings named in a text, in order, each card once."""
    out = []
    for w in re.findall(r"[a-z-]+", text.lower()):
        c = find(w)
        if c and c not in out: out.append(c)
    return out
def gait(leg, v=None, G=9.81):
    top = math.sqrt(.5 * G * leg); v = v or .42 * math.sqrt(G * leg); fr = v * v / G / leg; s = 2.3 * leg * fr ** .3     # Froude number; Alexander 1976
    return dict(v=v, fr=fr, stride=s, rate=v / s, change=top, kind="walk" if fr < .5 else "run or trot" if fr < 2.5 else "fast run or gallop")
def life(c):
    m = float(c["kg"])
    if m <= 0 or c["group"] not in ("mammal", "bird"): return None
    return (241 * m ** -.25, 53.5 * m ** -.26) if c["group"] == "mammal" else (156 * m ** -.23, 17.2 * m ** -.31)
def show(c):
    print(f"\n{names(c)[0].upper()}  [{c['group']}]  {c['size']}, about {c['kg']} kg, top about {c['kmh']} km/h" if float(c["kg"]) else f"\n{names(c)[0].upper()}  [{c['group']}]  {c['size']}, up to about {c['kmh']} km/h")
    for k, t in (("foot", "stands"), ("inside", "inside"), ("outside", "outside"), ("moves", "moves"), ("world", "world")): print(f"  {t:8}: {c[k]}")
    if life(c): print("  at rest : about {:.0f} heart beats and {:.0f} breaths a minute (rule for its weight; look up the species)".format(*life(c)))
    if float(c["leg"]) and c["group"] in ("mammal", "bird"): g = gait(float(c["leg"])); print(f"  walk    : easy {g['v']:.1f} m/s, stride {g['stride']:.2f} m, {g['rate']:.2f} strides a second; changes gait near {g['change']:.1f} m/s")

COLS = ["being", "part", "answer", "shot", "details", "proof", "hint"]
def new(d, who):
    p = pathlib.Path(d); p = p / "beings.csv" if p.is_dir() else p
    if p.exists(): raise SystemExit(f"{p} exists already. Nothing was changed.")
    W = [w.strip() for w in who.split(",") if w.strip()]
    with open(p, "w", newline="", encoding="utf-8") as h:
        w = csv.writer(h); w.writerow(COLS)
        for b in W: [w.writerow([b, n, "", "", "", "", t]) for n, t in PART]
    print("made", p)
    for b in W: c = inside(b); print(f"  {b}: " + ("card found: being.py card " + names(c[0])[0] if c else "no card. Collect photos and a source for its body first"))
def words_of_library():
    norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).strip()
    return norm, {norm(x) for f, *_, k in lib.sections() if f[:2] in ("02", "08", "11", "12", "14", "18", "19", "20", "23") for x in k}
def check(f, planned=False):
    f = pathlib.Path(f)
    if not f.is_file(): print(f"STOP  {f.name} not found. Make it with: being.py new WORK \"woman, elephant\""); return 1
    with open(f, encoding="utf-8-sig", newline="") as h: R = list(csv.DictReader(h))
    norm, have = words_of_library(); v = lambda r, k: (r.get(k) or "").strip(); n = 0; who = list(dict.fromkeys(v(r, "being") for r in R))
    if not R: print("STOP  no being in the sheet"); return 1
    for b in who:
        by = {v(r, "part"): r for r in R if v(r, "being") == b}
        for p, hint in PART:
            r = by.get(p, {}); a = v(r, "answer").lower(); w = None
            if a == "out": w = None if len(v(r, "proof")) >= 10 else "left out without a true reason"
            elif a != "yes": w = "no answer: " + hint
            else:
                D = [norm(x) for x in v(r, "details").split(";") if x.strip()]; no = [x for x in D if x not in have]
                if len(D) - len(no) < 2: w = "needs 2 details of the library" + (f"; not found: {', '.join(no[:3])}" if no else "")
                elif not v(r, "shot"): w = "no shot named"
                elif not planned and len(v(r, "proof")) < 6: w = "not proved: say what was looked at"
            if w: n += 1; print(f"STOP  {b}: {p:30}{w}")
    print(f"\n{len(who)} beings, " + (f"{n} STOP." if n else "no STOP. Now look at them beside real photos.")); return 1 if n else 0

def pose(f, fps=30):
    with open(f, encoding="utf-8-sig", newline="") as h: R = list(csv.DictReader(h))
    bad = look = 0; last = {}
    for r in R:
        j, d, t = r["joint"].strip().lower(), float(r["degrees"]), int(float(r["frame"])); q = JOINT.get(re.sub(r"^(left|right) ", "", j)); k = (r["being"], j)
        if not q: bad += 1; print(f"STOP  frame {t}: unknown joint {j}"); continue
        if not q[2] - .5 <= d <= q[3] + .5: bad += 1; print(f"STOP  frame {t}: {r['being']} {j} {d:g} degrees; a human reaches {q[2]} to {q[3]}. {q[4]}")
        elif not q[0] <= d <= q[1]: look += 1
        if k in last and t > last[k][0]:
            s = abs(d - last[k][1]) / (t - last[k][0]) * fps
            if s > 700: bad += 1; print(f"STOP  frame {t}: {r['being']} {j} turns {s:.0f} degrees a second: a jump, unless it is a throw, kick or punch (then prove it with a real film)")
        last[k] = (t, d)
    print(f"\n{len(R)} angles, {bad} STOP, {look} outside the easy range (allowed for a short effort: the face and posture must show it)."); return 1 if bad else 0

def main(a):
    on = "earth"
    if "--on" in a: i = a.index("--on"); on = a[i + 1]; a = a[:i] + a[i + 2:]
    W = nature.world(on)
    if not W: raise SystemExit("Unknown world. See: nature.py worlds")
    c, r = (a[0], a[1:]) if a else ("", [])
    if c == "list": [print(f"{names(x)[0]:14}{x['group']:12}{x['size']}") for x in cards()]
    elif c == "card" and r:
        L = inside(" ".join(r)); [show(x) for x in L]
        if not L: print("No card. Nearest group: lib.py topic mammals / birds / reptile / fish / insect. Collect photos and a source for this species.")
    elif c == "body" and r: h = float(r[0]) * (100 if float(r[0]) < 3 else 1); print(f"adult of {h:.0f} cm (average person; real people differ by a few percent)"); [print(f"  {n:30}{h*s:6.1f} cm") for n, s in SEG]
    elif c == "age" and r:
        y = float(r[0]); A = AGE; k = next((i for i in range(len(A) - 1) if y <= A[i + 1][0]), None); print(f"about {A[-1][1] if k is None else A[k][1] + (A[k+1][1]-A[k][1])*(y-A[k][0])/(A[k+1][0]-A[k][0]):.1f} heads in the height")
    elif c == "joints":
        for n, q in JOINT.items():
            if not r or " ".join(r).lower() in n: print(f"{n:20} easy {q[0]:4} to {q[1]:4}   end {q[2]:4} to {q[3]:4}   {q[4]}")
    elif c == "gait" and r and not nature.heavy(W): print(f"No walking on {on}: the body floats, pulls itself along with the hands, turns with arms and legs, and hooks its feet to stay.")
    elif c == "gait" and r: g = gait(float(r[0]), float(r[1]) if len(r) > 1 else None, W["g"]); print(("" if on == "earth" else f"[{on}] ") + f"{g['v']:.2f} m/s: {g['kind']}, stride {g['stride']:.2f} m (same foot to same foot), {g['rate']:.2f} strides a second = {g['rate']*2:.1f} steps for two legs; walk becomes run near {g['change']:.1f} m/s" + (". Nobody lives there without a suit or cabin; a suit makes each step stiffer and heavier" if on != "earth" and not W["inside"] and W["kind"] != "medium" and not on.startswith("earth") else ""))
    elif c == "pose" and r: sys.exit(pose(r[0], float(r[1]) if len(r) > 1 else 30))
    elif c == "new" and len(r) == 2: new(*r)
    elif c == "check" and r: sys.exit(check(r[0], r[1:] == ["planned"]))
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
