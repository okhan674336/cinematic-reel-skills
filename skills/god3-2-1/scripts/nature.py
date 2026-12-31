#!/usr/bin/env python3
"""Laws of nature for ANY place in the universe. SI units. Planning values, not engineering.
Every calculator takes the world of the scene:   --on moon        (default earth. All names: nature.py worlds)
  --on "mars inside"   a cabin with normal air, but the gravity of Mars       --on earth@12000   12000 m up
  --on "planet mass=5 radius=1.6 rho=3 t=40 gas=44"    any planet: mass and radius in Earths, or g= directly
  --for person         the thing that falls or flies: feather leaf ball hammer stone hailstone parachute ... or  --for "kg=2 area=0.1 cd=0.5"
WORLD   worlds | world NAME              what is different there: weight, air, sound, sky, light, ground
LAWS    laws ["scene words"] | law WORDS which laws hold there, and which do not
MOVE    fall METRES · throw SPEED ANGLE · jump EARTH_HEIGHT · swing METRES · stop KMH [dry|wet|snow|ice] · orbit KM_UP
FLUID   drop MM · wave LENGTH [DEPTH] · float DENSITY [FLUID] · boil
SIZE    scale SMALL REAL (model filmed on Earth, real thing in that world) · see DISTANCE FOV [WIDTH] · move SPEED DISTANCE FOV [WIDTH] [FPS] · spin RPM BLADES [FPS]
LIGHT   sun LAT SEASON HOUR · shadow GAP · haze DISTANCE VISIBILITY · glow KELVIN · light KM
        sun: SEASON is the day 1 to 365 on Earth; elsewhere 0 to 360 (0 spring, 90 northern summer). HOUR 0 to 24 = share of that world's own day, 12 = noon
SOUND   sound METRES
EXTREME hole SUNS [KM_FROM_MIDDLE] (size of a black hole, its shadow, how slow time runs) · fast SHARE_OF_LIGHT (0.9 = nine tenths of the speed of light)
"""
import sys, math, pathlib, re
sys.stdout.reconfigure(encoding="utf-8")
A = pathlib.Path(__file__).resolve().parent.parent / "assets"; RG = 8.314
K = ("name", "kind", "R", "g", "rho", "T", "M", "gam", "day", "au", "tilt", "liquid", "sky", "ground", "diff")

def worlds():
    out = []
    for l in (A / "worlds.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l[0] == "#": continue
        w = dict(zip(K, [x.strip() for x in l.split(" | ")])); m = re.match(r"(\S+)(?: \((.*)\))?", w["name"]); w["name"], w["other"] = m[1], (m[2] or "").split()
        for k in K[2:11]: w[k] = float(w[k])
        w["lrho"] = float(w["liquid"].split()[-1]) if w["liquid"] != "none" else 0; w["inside"] = False; w["up"] = 0; out.append(w)
    return out
def world(s="earth"):
    """'moon', 'mars inside', 'earth@8848', 'planet mass=5 radius=1.6 rho=3 t=40 gas=44' -> values. None when unknown."""
    if isinstance(s, dict): return s
    s = re.sub(r"space[ -]station", "spacestation", (s or "earth").lower().strip()); val = {k: float(v) for k, v in re.findall(r"(\w+)=(-?[\d.eE+-]+)", s)}; n = re.match(r"[a-z-]+", s); n = n[0] if n else "earth"
    W = {x: w for w in worlds() for x in [w["name"], *w["other"]]}
    if n == "planet":
        if not ("g" in val or {"mass", "radius"} <= val.keys()): return None
        w = dict(W["earth"], name="planet", other=[], sky="by its gas and star: say it is an assumption", ground="unknown: say it is an assumption", diff="invented or little known world: label it", liquid="none", lrho=0, rho=0.0, tilt=0.0)
    elif n in W: w = dict(W[n])
    else: return None
    if "radius" in val: w["R"] = 6371 * val["radius"]
    if "g" in val: w["g"] = val["g"]
    elif "mass" in val: w["g"] = 9.81 * val["mass"] / (w["R"] / 6371) ** 2
    for a, b in (("rho", "rho"), ("t", "T"), ("gas", "M"), ("day", "day"), ("au", "au"), ("tilt", "tilt")):
        if a in val: w[b] = val[a]
    if n == "planet" and w["rho"] <= 0: w["M"] = 0.0
    m = re.search(r"@\s*(\d+)", s)
    if m and w["kind"] == "ground":
        z = float(m[1]); w["up"] = z; g0 = w["g"]; w["g"] = g0 * (w["R"] * 1000 / (w["R"] * 1000 + z)) ** 2
        if w["rho"] > 0 and w["M"]:
            if w["name"] == "earth":                                     # standard atmosphere to 11 km, then even temperature: good to about 25 km
                t = 288.15 - .0065 * min(z, 11000); w["rho"] = 1.225 * (t / 288.15) ** 4.2559 * math.exp(-max(0, z - 11000) / 6341.6); w["T"] = t - 273.15
            else: w["rho"] *= math.exp(-z * w["M"] / 1000 * g0 / RG / (w["T"] + 273.15))
    if re.search(r"\binside\b", s): w.update(inside=True, rho=1.2, T=22.0, M=28.97, gam=1.4, sky="lamps; outside only through a window", liquid="water 1000", lrho=1000.0)
    w["said"] = s; return w
def find_world(text):
    """World named in scene words; earth when none is named."""
    t = re.sub(r"space[ -]station", "spacestation", text.lower())
    if re.search(r"\b(underwater|undersea|seabed)\b", t): return "underwater"
    hits = [w["name"] for w in worlds() if w["name"] not in ("earth", "space", "sun", "underwater") and any(re.search(r"\b" + re.escape(x) + r"\b", t) for x in [w["name"], *w["other"]])]
    if hits: return hits[0]
    return "space" if re.search(r"\b(space|galaxy|nebula|interstellar)\b", t) else "earth"
air = lambda w: w["rho"] >= .005
heavy = lambda w: w["g"] >= .05
def sound(w): return 1500.0 if w["kind"] == "medium" else math.sqrt(w["gam"] * RG * (w["T"] + 273.15) / (w["M"] / 1000)) if air(w) and w["M"] else 0.0
def pressure(w): return w["rho"] * RG * (w["T"] + 273.15) / (w["M"] / 1000) if w["M"] else 0.0

def laws():
    out, g = [], ""
    for l in (A / "laws.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): g = l[1:].split("|")[0].strip()
        elif l.strip() and l[0] != "#": out.append(dict(zip(("name", "law", "when", "see", "check", "bad"), [x.strip() for x in l.split(" | ")]), group=g))
    return out
def holds(x, w):
    """Does this law act in this world? Marks in 'when': +air -air +medium under +weight -weight +liquid low strong dense off-earth"""
    w = world(w); q = {"+air": air(w) and w["kind"] != "medium", "-air": not air(w), "+medium": air(w), "under": w["kind"] == "medium", "+weight": heavy(w), "-weight": not heavy(w), "+liquid": w["lrho"] > 0, "low": .05 <= w["g"] < 7, "strong": w["g"] > 12, "dense": w["rho"] > 3 and w["kind"] != "medium", "off-earth": w["name"] not in ("earth", "underwater")}
    return all(q[m] for m in x["when"].split() if m in q)
def fitting(W, w="earth"):
    return [x for x in laws() if holds(x, w) and ("always" in x["when"].split() or set(x["when"].split()) & set(W))]

THING = dict(person=(80, .6, .7), skydiver=(80, .6, .7), parachute=(100, 50, 1.5), feather=(.00005, .0006, 1.3), leaf=(.001, .004, 1.2), hammer=(1.3, .008, 1.0), stone=(1, .009, .6), hailstone=(.004, .0002, .6), ball=(.43, .038, .25), snowflake=(.000003, .00002, 1.3), car=(1300, 6, .9), coin=(.006, .0004, 1.1), rover=(900, 5, 1.0), capsule=(3000, 12, 1.4))
def thing(s):
    if not s: return None
    v = {k: float(x) for k, x in re.findall(r"(\w+)=([\d.eE-]+)", s.lower())}
    if {"kg", "area"} <= v.keys(): return v["kg"], v["area"], v.get("cd", 1.0)
    return THING[s.lower().strip()]
def vend(w, t): return math.sqrt(2 * t[0] * w["g"] / (w["rho"] * t[1] * t[2])) if t and w["rho"] > 1e-9 and w["g"] > 0 else math.inf
def fall(h, w="earth", t=None):
    w = world(w); g = w["g"]
    if g <= 0: return math.inf, 0.0
    e = vend(w, t)
    if e == math.inf or g * h / e ** 2 < 1e-6: s = math.sqrt(2 * h / g); return s, g * s
    x = g * h / e ** 2; s = e / g * (x + math.log(2) if x > 300 else math.acosh(math.exp(x))); return s, e * math.tanh(g * s / e)
def fallen(s, w, t): g = w["g"]; e = vend(w, t); return g * s * s / 2 if e == math.inf else e * e / g * (g * s / e - math.log(2) if g * s / e > 300 else math.log(math.cosh(g * s / e)))
def dropspeed(mm, w="earth"):
    w = world(w)
    if w["name"] == "earth" and not w["up"] and not w["inside"]: return 9.65 - 10.3 * math.exp(-.6 * mm) if mm >= .6 else min(3.0e7 * (mm / 1000) ** 2, 4.0 * mm)     # Atlas and others 1973; Stokes for mist
    return math.sqrt(4 * w["lrho"] * w["g"] * mm / 1000 / (3 * w["rho"] * .6)) if w["lrho"] and w["rho"] > 0 else 0.0
def swing(l, w="earth"): g = world(w)["g"]; return 2 * math.pi * math.sqrt(l / g) if g > 0 else math.inf
MU = dict(dry=.7, wet=.4, snow=.2, ice=.1)
def stop(kmh, road="dry", w="earth"): v = kmh / 3.6; g = world(w)["g"]; return (v * v / (2 * MU[road] * g), v / (MU[road] * g)) if g > 0 else (math.inf, math.inf)
def wave(L, d=1e9, w="earth"): k = 2 * math.pi / L; c = math.sqrt(world(w)["g"] / k * math.tanh(min(k * d, 50))); return c, L / c if c else math.inf
def spin(rpm, n, fps=30):
    a = rpm * 6 / fps; p = 360 / n; e = (a + p / 2) % p - p / 2; return a, a / 2, e
def px(fov, wide, dist): return 2 * dist * math.tan(math.radians(fov) / 2) / wide
def sun(lat, season, hour, w="earth"):
    w = world(w); d = math.radians(23.44) * math.sin(math.radians(360 / 365 * (284 + season))) if w["name"] == "earth" else math.asin(math.sin(math.radians(w["tilt"])) * math.sin(math.radians(season)))
    p = math.radians(lat); h = math.radians(15 * (hour - 12)); s = math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h); alt = math.asin(max(-1, min(1, s)))
    return math.degrees(alt), math.degrees(math.atan2(-math.sin(h) * math.cos(d), math.sin(d) * math.cos(p) - math.cos(d) * math.sin(p) * math.cos(h))) % 360
def planck(T):                        # colour of a glowing body: Planck's law with fitted eye curves (Wyman and others 2013). The same everywhere in the universe
    g = lambda x, m, a, b: math.exp(-.5 * ((x - m) * (a if x < m else b)) ** 2); X = Y = Z = 0
    for l in range(380, 781, 5):
        B = 1 / (l * 1e-9) ** 5 / math.expm1(.014388 / (l * 1e-9 * T))
        X += B * (.362 * g(l, 442, .0624, .0374) + 1.056 * g(l, 599.8, .0264, .0323) - .065 * g(l, 501.1, .049, .0382))
        Y += B * (.821 * g(l, 568.8, .0213, .0247) + .286 * g(l, 530.9, .0613, .0322)); Z += B * (1.217 * g(l, 437, .0845, .0278) + .681 * g(l, 459, .0385, .0725))
    c = [3.2406 * X - 1.5372 * Y - .4986 * Z, -.9689 * X + 1.8758 * Y + .0415 * Z, .0557 * X - .204 * Y + 1.057 * Z]; c = [max(0, v) / max(c) for v in c]
    return "#" + "".join(f"{round(255 * (12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)):02x}" for v in c)
def show(w):
    s = sound(w); p = pressure(w); print(f"\n{w['said'].upper()}  [{w['kind']}]")
    if w["kind"] == "extreme": print("  Newton's formulas and these calculators do not hold here. Take every number and picture from a scientific source or a published simulation.")
    print(f"  weight : {w['g']:.3g} m/s2 = {w['g']/9.81:.2f} of Earth" + ("" if heavy(w) or w["kind"] == "extreme" else ": things float") + (f"; 1 m falls in {fall(1, w)[0]:.2f} s" if heavy(w) else ""))
    print("  medium : water, 1025 kg/m3; it carries most of the weight of a body" if w["kind"] == "medium" else "  air    : " + (f"{w['rho']:.3g} kg/m3 = {w['rho']/1.225:.2g} of Earth's" + (f", {p/101325:.2g} of our pressure" if p else "") if air(w) else "none: no wind, haze, smoke rolls, flame, flutter or sound") + f"; about {w['T']:.0f} C")
    print("  sound  : " + (f"{s:.0f} m/s" + (", weak and dull" if w["rho"] < .1 else "") if s else "none; only through ground, hull or suit"))
    if w["au"] and not w["inside"]: print(f"  Sun    : {1/w['au']**2*100:.3g}% of our sunlight, disc {.533/w['au']:.2g} degrees wide" + (f", one day lasts {w['day']:g} h" if w["day"] else ""))
    print(f"  liquid : {w['liquid']}"); [print(f"  {a:7}: {w[b]}") for a, b in (("sky", "sky"), ("ground", "ground"), ("look", "diff"))]

def main(a):
    o = {}
    for k in ("--on", "--for"):
        if k in a: i = a.index(k); o[k] = a[i + 1]; a = a[:i] + a[i + 2:]
    if not a: print(__doc__); return
    w = world(o.get("--on", "earth"))
    if not w: print("Unknown world. See: nature.py worlds. A new one: --on \"planet mass=5 radius=1.6 rho=3 t=40 gas=44\""); sys.exit(2)
    c, r = a[0], a[1:]; n = lambda i, d=None: float(r[i]) if len(r) > i else d; on = "" if w["said"] == "earth" else f" [{w['said']}]"; T = thing(o.get("--for"))
    if w["kind"] in ("extreme", "star") and c in "fall throw jump drop swing stop wave float boil scale sound haze sun shadow".split(): print(f"{w['said']}: no ground, or gravity and gas far outside these formulas. Use a scientific source."); sys.exit(2)
    if c == "worlds": [print(f"{x['name']:12}{x['kind']:9}{x['g']:>10.4g} m/s2   air {x['rho']:<8.3g}{x['T']:>8.0f} C   {x['diff'][:70]}") for x in worlds()]
    elif c == "world":
        x = world(" ".join(r)) if r else w; show(x) if x else print("Unknown world. See: nature.py worlds")
    elif c in ("laws", "law"):
        if c == "law": L = [x for x in laws() if all(q.lower() in " ".join(x.values()).lower() for q in r)]
        else:
            import real; t = " ".join(r); w = w if o.get("--on") else world(find_world(t)); L = fitting(real.words(t), w) if r else [x for x in laws() if holds(x, w)]
        for x in L: print(f"\n{x['name']}  [{x['group']}]" + ("" if holds(x, w) else f"   DOES NOT ACT on {w['said']}") + f"\n  law    : {x['law']}\n  see    : {x['see']}\n  check  : {x['check']}\n  mistake: {x['bad']}")
        print(f"\n{len(L)} laws, world: {w['said']}")
        no = [x["name"] for x in laws() if not holds(x, w)]
        if c == "laws" and no: print("Not acting here:", "; ".join(no))
    elif c == "fall":
        if w["g"] <= 0: print(f"No fall{on}: it floats, or keeps the speed it was given."); return
        t, v = fall(n(0), w, T); e = vend(w, T); print(f"{n(0):g} m{on}: {t:.2f} s, {v:.1f} m/s ({v*3.6:.0f} km/h) at the end. Frames at 30 a second: {t*30:.0f}")
        print("way fallen (m) at each fifth of the time:", ", ".join(f"{fallen(t*i/5, w, T):.3g}" for i in range(6)))
        if T: print(f"Last speed in this air: {e:.1f} m/s" if e < 1e5 else "No air: feather and hammer fall together.")
        elif w["rho"] * v * v / 2 > 380: print("Air already matters here. Add --for person, leaf, stone ... to count it.")
    elif c == "throw":
        if w["g"] <= 0: print(f"Straight line{on}: {n(0):g} m/s for ever, no arch."); return
        v, q = n(0), math.radians(n(1)); print(f"height {(v*math.sin(q))**2/2/w['g']:.3g} m, distance {v*v*math.sin(2*q)/w['g']:.3g} m, time {2*v*math.sin(q)/w['g']:.3g} s, air not counted{on}")
    elif c == "jump":
        if not heavy(w): print(f"A push with the legs sends the body away{on}; it does not come back, or only after minutes."); return
        h = n(0) * 9.81 / w["g"]; print(f"the same push that gives {n(0):g} m on Earth gives about {h:.2f} m{on}, {2*math.sqrt(2*h/w['g']):.1f} s in the air. A suit's weight and stiff joints make it less")
    elif c == "drop":
        if not heavy(w): print(f"No rain{on}: water hangs as a wobbling ball, any size" + ("" if air(w) else "; in vacuum it boils and freezes at once")); return
        if not w["lrho"] or not air(w) or w["kind"] == "medium": print(f"No falling drops of liquid{on}" + (": bubbles rise instead" if w["kind"] == "medium" else ". " + w["diff"])); return
        mx = 6 * math.sqrt((.017 if "methane" in w["liquid"] else .072) / .072 * 1000 / w["lrho"] * 9.81 / w["g"])
        if n(0) > mx: print(f"Drops above about {mx:.0f} mm break up{on}."); return
        v = dropspeed(n(0), w); print(f"{n(0):g} mm {w['liquid'].split()[0]}{on}: about {v:.2f} m/s; one frame at 1/60 s shows a streak of {v/60*100:.1f} cm; largest drop about {mx:.0f} mm")
    elif c == "swing": s = swing(n(0), w); print(f"{n(0):g} m{on}: " + ("no swing without weight; it drifts or turns" if s > 1e4 else f"{s:.2f} s there and back; the mass does not matter"))
    elif c == "stop":
        q = r[1] if len(r) > 1 else "dry"; s, t = stop(n(0), q, w); print(f"no weight, no grip{on}: only a counter push stops it" if s > 1e6 else f"{n(0):g} km/h, {q}{on}: {s:.0f} m and {t:.1f} s of braking, plus about {n(0)/3.6:.0f} m in one second of reaction. Grip values are for tyre on road; loose dust holds less")
    elif c == "wave":
        if not w["lrho"] or not heavy(w): print(f"No open liquid with waves{on}."); return
        L, d = n(0), n(1, 1e9); s, t = wave(L, d, w); print(f"wave of {L:g} m" + (f" in {d:g} m of depth" if d < 1e8 else " in deep liquid") + f"{on}: {s:.2f} m/s, one crest every {t:.1f} s" + (f". Feels the bottom below {L/2:.1f} m; breaks near a height of {.78*d:.1f} m" if d < 1e8 else ""))
    elif c == "float":
        f = n(1, 1025 if w["name"] in ("earth", "underwater") else w["lrho"] or None)
        if not f: print(f"No liquid{on}; give the density of one."); return
        q = n(0) / f; print("sinks" if q > 1 else f"{q*100:.0f}% below the surface, {100-q*100:.0f}% above. Gravity does not change this, only the two densities" if heavy(w) else "without weight nothing floats up or sinks")
    elif c == "boil":
        p = pressure(w); print(f"Water cannot stay liquid{on}: it boils and freezes away" if p < 700 else f"water boils at about {1/(1/373.15-RG*math.log(p/101325)/40660)-273.15:.0f} C{on} (pressure {p/101325:.3g} of ours)")
    elif c == "orbit":
        if not w["R"] or w["kind"] == "extreme": print("Give a world with a radius: --on mars"); return
        b = next(x for x in worlds() if x["name"] == ("earth" if w["kind"] in ("free", "medium") or w["up"] else w["name"])) if w["name"] != "planet" else w; q = b["R"] * 1000 + n(0) * 1000; v = math.sqrt(b["g"] * (b["R"] * 1000) ** 2 / q); print(f"{n(0):g} km above {b['name']}: {v/1000:.2f} km/s, once round in {2*math.pi*q/v/60:.0f} min; leaving for ever from there takes {v*math.sqrt(2)/1000:.2f} km/s")
    elif c == "hole":
        q = 2.953 * n(0); print(f"black hole of {n(0):g} suns, not turning: edge of no return {q:.4g} km from the middle; dark shadow {2.598*q*2:.4g} km wide (larger than the edge, because light is bent); steady gas ring from about {3*q:.4g} km outward")
        if len(r) > 1: d = n(1); print("inside the edge: nothing comes back" if d <= q else f"standing still at {d:g} km: 1 hour there is {1/math.sqrt(1-q/d):.3g} hours far away")
        print("From far away it pulls like any mass of the same size. A turning one differs. Label: simulation.")
    elif c == "fast":
        b = n(0)
        if not 0 <= b < 1: print("Give a share between 0 and 1; nothing with mass reaches the speed of light."); return
        q = 1 / math.sqrt(1 - b * b); print(f"at {b:g} of the speed of light: 1 hour on board is {q:.3g} hours at home; seen from home the ship is {1/q*100:.3g}% as long; light from ahead is {math.sqrt((1+b)/(1-b)):.3g} times bluer, stars crowd to the front")
    elif c == "light": s = n(0) / 299792.458; print(f"{n(0):g} km: light and radio need {s:.3g} s" + (f" = {s/60:.1f} min" if s > 90 else ""))
    elif c == "spin":
        q, b, e = spin(n(0), int(n(1)), n(2, 30)); print(f"{q:.1f} degrees a frame, blur of {b:.1f} degrees with a 180 degree shutter")
        print(f"seems to turn {e:+.1f} degrees a frame" + (": it looks almost still. Blur must carry it" if abs(e) < 2 else ": backwards" if e < 0 else "")); print(f"moments: at least {max(3, min(24, math.ceil(b/2.5)))}")
        if not air(w): print(f"No air{on}: a rotor or propeller gives no lift and no wind there.")
    elif c == "move":
        s = n(0) / n(4, 30) / px(n(2), n(3, 1080), n(1)); print(f"{s:.1f} pixels a frame. " + ("No extra blur needed." if s < 4 else f"Moments: {max(3, min(24, math.ceil(s/4)))}" + (". Hard to follow: go further away or slower" if s > 90 else "")))
    elif c == "see":
        s = px(n(1), n(2, 1080), n(0)); print(f"one pixel = {s*1000:.3g} mm. Smallest thing that reads (3 pixels): {s*3000:.3g} mm")
        print("Ladder step needed:", next(k for m, k in ((1e-6, "molecules"), (3e-5, "cells and grains"), (3e-4, "surface: pores, threads, scratches"), (3e-3, "detail: hairs, joints, letters"), (3e-2, "part"), (1, "whole"), (1e99, "place and land")) if s < m), "- and hint the step below. Guide: lib.py topic ladder")
    elif c == "sun":
        if w["kind"] == "free" or not w["au"]: print(f"No horizon{on}: choose one direction for the Sun and keep it. In orbit it rises and sets every 92 minutes."); return
        if w["name"] == "venus": print("Under the clouds of Venus the Sun has no disc and there is almost no shadow."); return
        h, z = sun(n(0), n(1), n(2), w); print(f"Sun {h:.1f} degrees high, direction {z:.0f} (0 north, 90 east){on}" + (f"; shadow {1/math.tan(math.radians(h)):.2f} times the height, towards {(z+180)%360:.0f}" if h > .5 else ": below or at the horizon") + f". It moves {360/w['day']:.3g} degrees an hour" + ("; under haze without a clear disc" if w["name"] == "titan" else ""))
    elif c == "shadow":
        if not w["au"]: print("Name the star, its size and distance first."); return
        q = n(0) * .0093 / w["au"]; print(f"soft edge about {q*100:.2g} cm wide{on}; a thing narrower than this has no dark core" + ("" if air(w) else ". No sky light: the shade is lit only by the ground, a planet or a lamp, so it is very dark, not pure black"))
    elif c == "scale":
        if not heavy(w): print("Without weight size sets no speed: use the real speeds given for the scene."); return
        q = math.sqrt(n(1) / n(0) * 9.81 / w["g"]); print(f"A movement of 1 s in the small one on Earth takes {q:.2f} s in the real one{on}")
    elif c == "sound":
        s = sound(w); print(f"{n(0)/s:.2f} s after the flash ({n(0)/s*30:.0f} frames), {s:.0f} m/s{on}" if s else f"No sound{on}. Heard only: own breath, radio, and what comes through ground, tool or hull. Music and voice-over may go on")
    elif c == "haze":
        if not air(w): print(f"No air{on}: far hills keep full contrast. Size must be shown by known things, not by haze."); return
        q = math.exp(-3.912 * n(0) / n(1)); print(f"{q*100:.0f}% of the contrast is left; the rest is the colour of the air: {w['sky']}. Half is left at {n(1)*math.log(2)/3.912:.3g} units")
    elif c == "glow": print(f"{n(0):g} K ({n(0)-273:.0f} C): " + ("no visible glow" if n(0) < 780 else planck(n(0))) + ". The same colour in every world")
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
    except (IndexError, TypeError, ValueError, KeyError) as e: print(f"A number or name is missing or wrong ({e}).\n" + __doc__); sys.exit(2)
