#!/usr/bin/env python3
"""The film crew as a hierarchy.
  roles.py tree [DEPARTMENT]      whole tree, or one department
  roles.py card WORDS             full card of a role: boss, team, job, hand-over, check
  roles.py crew FORMAT            who is needed for: still reel explainer film documentary ad music animation ai interview live
  roles.py chart                  departments under departments, from the owner down
  roles.py count
"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
F = pathlib.Path(__file__).resolve().parent.parent / "assets" / "roles.txt"

def load():
    roles, stack, dept, under = [], [], "", ""
    for raw in F.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"): continue
        if raw.startswith("@"):
            dept, under = [x.strip() for x in raw[1:].split("|")]; stack = []; continue
        lvl = (len(raw) - len(raw.lstrip())) // 2
        t, job, out, chk = [x.strip() for x in raw.split("|")]
        stack = stack[:lvl]
        boss = stack[-1]["t"] if stack else (under[6:] if under.startswith("under ") else "nobody")
        r = dict(t=t, job=job, out=out, chk=chk, lvl=lvl, dept=dept, boss=boss, team=[])
        if stack: stack[-1]["team"].append(t)
        stack.append(r); roles.append(r)
    return roles

# Fewest roles that still cover every decision. Claude plays these one after another.
CREW = {
 "still": ["Director","Visual production director","World keeper","Scene breakdown artist","Visual method chooser","Keyword librarian","Keyword conflict judge","Effects planner","Frame planner","Interaction planner","Visual quality judge","Anatomy director","Movement biomechanist","Being and surroundings specialist","Physics director","Production designer","Director of photography","Gaffer","Look development artist","Code scene builder","Real-world match supervisor","Realism inspector","Frame inspector","Colourist","Poster and thumbnail designer"],
 "reel": ["Producer","Creative producer","Researcher","Fact checker","Originality director","Habit breaker","Audience psychologist","Curiosity keeper","Loop architect","Payoff keeper","Emotion curve designer","Viewer guardian","Hook writer","Head writer","Director","Visual production director","World keeper","Scene breakdown artist","Visual method chooser","Keyword librarian","Keyword conflict judge","Effects planner","Frame planner","Interaction planner","Visual quality judge","Anatomy director","Movement biomechanist","Being and surroundings specialist","Physics director","Storyboard artist","Director of photography","Camera choreographer","Cut-point matcher","Transition director","World-bridge artist","Seam inspector","Loop engineer","Transition sound designer","Music psychologist","Cold viewer","Production designer","Code scene builder","Render technique supervisor","Animator","Look development artist","Real-world match supervisor","Realism inspector","Frame inspector","AI voice operator","Composer","Sound designer","Editor","Motion graphics designer","Subtitle editor","Re-recording mixer","Look designer","Reels colourist","Shot matching artist","Skin tone keeper","Phone screen checker","Quality controller","Poster and thumbnail designer","Copywriter","Channel manager","Audience analyst"],
 "explainer": ["Producer","Researcher","Fact checker","Head writer","Script editor","Director","Storyboard artist","Infographic designer","Map animator","Motion graphics designer","Director of photography","Narrator","Sound designer","Composer","Editor","Subtitle editor","Quality controller","Copywriter"],
 "film": ["Executive producer","Producer","Line producer","First assistant director","Safety officer","Screenwriter","Script editor","Director","Casting director","Visual production director","World keeper","Scene breakdown artist","Visual method chooser","Keyword librarian","Keyword conflict judge","Effects planner","Frame planner","Interaction planner","Visual quality judge","Anatomy director","Movement biomechanist","Being and surroundings specialist","Physics director","Storyboard artist","Location manager","Production designer","Costume designer","Makeup designer","Hair designer","Property master","Director of photography","Camera operator","First assistant camera","Gaffer","Key grip","Production sound mixer","Script supervisor","Loader and data wrangler","Editor","Sound designer","Foley artist","Composer","Re-recording mixer","Visual effects supervisor","Real-world match supervisor","Frame inspector","Colourist","Quality controller","Production lawyer","Distribution manager","Marketing head"],
 "documentary": ["Producer","Series researcher","Fact checker","Historical consultant","Interview producer","Production lawyer","Director","Director of photography","Production sound mixer","Reconstruction director","Narrator","Editor","Map animator","Archivist","Composer","Sound designer","Colourist","Subtitle editor","Quality controller"],
 "ad": ["Executive producer","Producer","Creative producer","Copywriter","Director","Storyboard artist","Casting director","Production designer","Food stylist","Costume designer","Makeup designer","Director of photography","Gaffer","Editor","Visual effects supervisor","Composer","Colourist","Production lawyer","Quality controller"],
 "music": ["Producer","Director","Choreographer","Production designer","Costume designer","Makeup designer","Hair designer","Director of photography","Gaffer","Playback operator","Editor","Colourist","Visual effects supervisor","Music supervisor"],
 "animation": ["Producer","Head writer","Animation director","Visual production director","World keeper","Scene breakdown artist","Visual method chooser","Keyword librarian","Keyword conflict judge","Effects planner","Frame planner","Interaction planner","Visual quality judge","Anatomy director","Movement biomechanist","Being and surroundings specialist","Physics director","Character designer","Background designer","Storyboard artist","Animatic editor","Colour stylist","Key animator","Rigger","Animator","3D lighting artist","Compositor","Voice casting","Composer","Sound designer","Editor"],
 "ai": ["Director","Visual production director","World keeper","Scene breakdown artist","Visual method chooser","Keyword librarian","Keyword conflict judge","Effects planner","Frame planner","Interaction planner","Visual quality judge","Anatomy director","Movement biomechanist","Being and surroundings specialist","Physics director","AI visual director","Prompt writer","Reference keeper","Image generation artist","Video generation artist","Real-world match supervisor","Realism inspector","Frame inspector","AI ethics checker","Editor","Sound designer","Colourist","Quality controller"],
 "interview": ["Producer","Interview producer","Production lawyer","Director","Director of photography","Gaffer","Production sound mixer","Makeup artist","Editor","Subtitle editor","Colourist"],
 "live": ["Producer","Live director","Vision mixer","Floor manager","Graphics operator","Streaming engineer","Production sound mixer","Gaffer","Safety officer"],
}

def card(r):
    print(f"\n{r['t']}  [{r['dept']}]\n  reports to : {r['boss']}\n  leads      : {', '.join(r['team']) or 'nobody'}\n  job        : {r['job']}\n  hands over : {r['out']}\n  checked by : {r['chk']}")

def main(a):
    R = load(); cmd = a[0] if a else "help"
    if cmd == "tree":
        want = " ".join(a[1:]).lower(); d = None; n = 0
        for r in R:
            if want and want not in r["dept"].lower(): continue
            if r["dept"] != d: d = r["dept"]; print(f"\n{d.upper()}" + (f"  (under {r['boss']})" if r["boss"] != "nobody" else ""))
            print("  " + "   " * r["lvl"] + "- " + r["t"]); n += 1
        if not n: print("No such department. Departments:", ", ".join(dict.fromkeys(r["dept"] for r in R)))
    elif cmd == "card" and len(a) > 1:
        q = " ".join(a[1:]).lower(); m = [r for r in R if q == r["t"].lower()] or [r for r in R if q in r["t"].lower()]
        for r in m: card(r)
        if not m: print("No role matches. Try one word, such as: roles.py card light")
    elif cmd == "crew" and len(a) > 1 and a[1] in CREW:
        by = {r["t"]: r for r in R}
        for t in CREW[a[1]]: card(by[t])
    elif cmd == "chart":
        home = {r["t"]: r["dept"] for r in R}; boss = {}; n = {}
        for r in R: n[r["dept"]] = n.get(r["dept"], 0) + 1; r["lvl"] == 0 and boss.setdefault(r["dept"], r["boss"])
        def show(d, k):
            print("   " * k + f"- {d} ({n[d]} roles)" + (f", under {boss[d]}" if boss[d] != "nobody" else ""))
            for x, b in boss.items():
                if x != d and home.get(b.split(" and ")[0]) == d: show(x, k + 1)
        show("Top", 0)
    elif cmd == "count": print(len(R), "roles in", len({r["dept"] for r in R}), "departments")
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
