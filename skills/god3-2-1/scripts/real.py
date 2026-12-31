#!/usr/bin/env python3
"""Realism sheet of a reel: render techniques AND the whole Realism library, used together. Compulsory for every reel and every realistic picture.
  real.py find WORDS                     a technique: what for, when, code, settings, mistake
  real.py list [GROUP | mine]            surface shape light shadow reflection water air camera. mine = the user's 48 keywords
  real.py new WORK "scene words"         makes realism.csv, for example: real.py new WORK "outdoor sea metal machine people night"
  real.py check WORK/realism.csv         STOP until every keyword has its answer and the library is truly used
  real.py kinds                          the scene words it understands
Part T: his 48 techniques. status use or no. use needs shot, how (setting or code) and proof (still, time or file that was looked at). no needs a true reason.
Part L: the library. For each area write at least 3 details, separated by ;  They must be words of that guide (find them with lib.py topic / search).
'always' techniques can never be no. A technique that fits a scene word can be no only with a real reason, such as "not visible in any shot"."""
import sys, csv, re, pathlib
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lib
HERE = pathlib.Path(__file__).resolve().parent.parent
TAG = dict(outdoor="outdoor sky sun large", indoor="indoor hall lamp", night="night lamp dark", sea="sea water sky large", river="river water", water="water wet", rain="rain wet water", underwater="underwater water", people="people cloth skin hair", animal="animal", plants="plants tree forest garden grass", city="city building street large window", building="building window", street="street road", machine="machine metal many", metal="metal", vehicle="vehicle paint metal", aircraft="aircraft cockpit exhaust metal", ship="ship large metal", glass="glass", fire="fire hot smoke", hot="hot engine", smoke="smoke", engine="engine hot exhaust", liquid="liquid", fog="fog mist", snow="snow cold", desert="desert sand", rock="rock ground stone", brick="brick wall", floor="floor", kitchen="indoor hot kitchen", space="space", history="old", explosion="explosion", weld="weld grind", macro="macro close-up", moon="moon space dark rock ground", mars="mars space rock sand ground", planet="planet space", orbit="orbit space", asteroid="space rock", comet="space", satellite="orbit space metal machine", spacecraft="orbit space metal machine", spacestation="orbit space indoor machine", rocket="machine metal engine exhaust fire smoke large", crowd="crowd people cloth skin hair", organ="organ body liquid", cell="cell body liquid macro", body="body organ")
for _w in "person man woman child baby boy girl worker farmer fisherman soldier pilot driver doctor engineer astronaut human".split(): TAG[_w] = TAG["people"]
for _w in "elephant horse cow buffalo camel dog cat tiger lion monkey goat bird eagle fish shark whale snake insect bee ant spider".split(): TAG[_w] = "animal"
# areas of the library: name, file, headings that count ("" = whole file), scene words that make it compulsory (always = every time)
AREA = [("light", "01-general.md", "Light|Big word bank for light", "always"), ("shadow", "01-general.md", "Shadow", "always"), ("surface response", "01-general.md", "Surface response", "always"), ("shape", "01-general.md", "Shape and form", "always"), ("surface texture", "01-general.md", "Surface texture|Big word bank for surfaces", "always"), ("colour", "01-general.md", "Colour", "always"), ("imperfection and age", "01-general.md", "Imperfection", "always"), ("physics and motion", "01-general.md", "Physics|Motion word", "always"), ("air and surroundings", "01-general.md", "Environment", "always"), ("camera", "01-general.md", "Camera", "always"),
 ("contact", "02-contact.md", "", "always"), ("stage of age", "03-stages.md", "", "always"), ("material", "04-material.md", "", "always"), ("place", "07-place.md", "", "always"), ("thing", "09-thing.md", "", "always"), ("water", "05-water.md", "", "water wet sea river rain"), ("sky and weather", "06-sky.md", "", "outdoor sky sea"), ("animal and plant", "08-living.md", "", "animal plants tree"), ("sign and text", "10-signs.md", "", "street city vehicle ship aircraft"), ("person", "11-person.md", "", "people"), ("crowd", "12-people.md", "", "crowd"), ("event and effect", "13-effects.md", "", "fire smoke explosion hot weld engine exhaust"), ("cell and organ", "14-inside.md", "", "cell organ body"), ("space", "15-space.md", "", "space"), ("history", "16-history.md", "", "history old"),
 ("human anatomy", "18-human-anatomy.md", "", "people organ body"), ("animal and plant anatomy", "19-animal-and-plant-anatomy.md", "", "animal plants tree"), ("being and surroundings", "20-being-and-surroundings.md", "", "people animal"), ("laws of nature", "21-laws-of-nature.md", "", "always"), ("resolution ladder", "22-micro-to-macro.md", "", "always"), ("other world", "23-other-worlds.md", "", "space")]
def tech():
    P, g = [], ""
    for l in (HERE / "assets" / "techniques.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): g = l[1:].split("|")[0].strip()
        elif l.strip() and l[0] != "#": m = l.startswith("*"); P.append(dict(zip(("name", "for_", "when", "how", "set", "bad"), [x.strip() for x in l.lstrip("* ").split(" | ")]), group=g, mine=m))
    return P
def show(L):
    for p in L: print(f"\n{p['name']}  [{p['group']}]{' *' if p['mine'] else ''}\n  real   : {p['for_']}\n  when   : {p['when']}\n  how    : {p['how']}\n  set    : {p['set']}\n  mistake: {p['bad']}")
    print(f"\n{len(L)} techniques")
def words(s): W = set(re.findall(r"[a-z-]+", s.lower())); return W | {x for w in W for x in TAG.get(w, "").split()}
def fits(when, W): return "always" in when.split() or bool(set(when.split()) & W)
def bank(a):
    n, f, h, _ = a; S = {}
    for file, part, cat, sub, g, k in lib.sections():
        if file == f and (not h or re.match(h, cat)): S.setdefault((cat, sub, g), k)
    return S
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).strip()
COLS = ["part", "name", "status", "shot", "how_or_details", "proof", "reason_if_no", "hint"]
def new(d, scene):
    p = pathlib.Path(d); p = p / "realism.csv" if p.is_dir() else p
    if p.exists(): raise SystemExit(f"{p} exists already. Nothing was changed.")
    W = words(scene); plain = set(re.findall(r"[a-z]+", scene.lower())); un = [w for w in plain if w not in TAG]; R = [["S", "scene", "", "", scene, "", "", "scene words; change them here if the film changes"]]
    for t in tech():
        if t["mine"]: a = "always" in t["when"].split(); u = fits(t["when"], W); R.append(["T", t["name"], "use" if u else "", "", "", "", "", ("ALWAYS. " if a else "FITS THIS SCENE. " if u else "look: is it anywhere in this film? ") + t["how"]])
    for a in AREA:
        if not fits(a[3], W): continue
        B = bank(a); q = sorted(B.items(), key=lambda x: -sum(any(w in norm(" ".join(x[0]) + " " + " ".join(x[1])) for w in [w[:5]]) for w in plain))[:2]
        R.append(["L", a[0], "use", "", "", "", "", f"{a[1]}: " + " / ".join(f"{k[2]}: {'; '.join(v[:4])}" for k, v in q)])
    with open(p, "w", newline="", encoding="utf-8") as h: csv.writer(h).writerows([COLS] + R)
    print("made", p, f"\n{sum(r[0] == 'T' for r in R)} techniques, {sum(r[0] == 'L' for r in R)} library areas."); un and print("Not known as scene words:", ", ".join(sorted(un)), "(see: real.py kinds)")
def check(f):
    R = list(csv.DictReader(open(f, encoding="utf-8-sig"))); g = lambda r, k: (r.get(k) or "").strip(); S = next((r for r in R if g(r, "part") == "S"), None)
    if not S: raise SystemExit("STOP  The scene line is missing. Make the sheet with: real.py new")
    W = words(g(S, "how_or_details")); by = {(g(r, "part"), g(r, "name").lower()): r for r in R}; bad = []; used = lused = det = 0
    for t in [t for t in tech() if t["mine"]]:
        r = by.get(("T", t["name"].lower())); n = t["name"]
        if not r: bad.append((n, "is missing from the sheet")); continue
        s = g(r, "status").lower(); a = "always" in t["when"].split(); u = fits(t["when"], W)
        if s == "use":
            miss = [k for k, l in (("shot", 1), ("how_or_details", 4), ("proof", 3)) if len(g(r, k)) < l]
            bad.append((n, "use, but empty: " + ", ".join(miss))) if miss else None; used += not miss
        elif s == "no":
            if a: bad.append((n, "belongs to every realistic reel; it cannot be no"))
            elif len(g(r, "reason_if_no")) < (15 if u else 5): bad.append((n, "fits this scene; say why it is not used" if u else "no, but without a reason"))
        else: bad.append((n, "has no answer: use or no"))
    for a in AREA:
        if not fits(a[3], W): continue
        r = by.get(("L", a[0]))
        if not r: bad.append((a[0], "library area is missing from the sheet")); continue
        have = {norm(x) for v in bank(a).values() for x in v}; D = [x.strip() for x in g(r, "how_or_details").split(";") if x.strip()]; ok = [x for x in D if norm(x) in have]; no = [x for x in D if norm(x) not in have]
        if len(ok) < 3: bad.append((a[0], f"library area needs 3 of its own details, has {len(ok)}" + (f"; not in {a[1]}: {', '.join(no[:4])}" if no else "")))
        elif len(g(r, "shot")) < 1 or len(g(r, "proof")) < 3: bad.append((a[0], "library details chosen, but no shot or proof"))
        else: lused += 1; det += len(ok)
    al = [norm(x) for r in R if g(r, "part") == "L" for x in g(r, "how_or_details").split(";") if x.strip()]; dup = {x for x in al if al.count(x) > 1}
    if dup: bad.append(("library", "same detail written twice: " + ", ".join(sorted(dup)[:4])))
    for n, w in bad: print(f"STOP  {n:28}{w}")
    print(f"\n{used} of his 48 techniques used and proved, {lused} library areas with {det} details. " + (f"{len(bad)} STOP." if bad else "No STOP. Now look at the film itself."))
    return 1 if bad else 0
def main(a):
    if a[:1] == ["find"] and len(a) > 1: show([p for p in tech() if all(w.lower() in " ".join(map(str, p.values())).lower() for w in a[1:])])
    elif a[:1] == ["list"]: k = a[1] if len(a) > 1 else ""; show([p for p in tech() if not k or p["group"] == k or (k == "mine" and p["mine"])])
    elif a[:1] == ["new"] and len(a) == 3: new(a[1], a[2])
    elif a[:1] == ["check"] and len(a) == 2: sys.exit(check(a[1]))
    elif a[:1] == ["kinds"]: print(", ".join(TAG))
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
