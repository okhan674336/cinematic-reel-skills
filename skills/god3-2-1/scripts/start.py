#!/usr/bin/env python3
"""Start a project folder with every working page.
  start.py "Project name" FORMAT [WHERE]
FORMAT: still reel explainer film documentary ad music animation ai interview live
Never overwrites: if the folder exists, it makes _v2, _v3 and so on."""
import sys, pathlib, re, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import roles
if len(sys.argv) < 3 or sys.argv[2] not in roles.CREW: print(__doc__); sys.exit(1)
name, kind = sys.argv[1], sys.argv[2]; where = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else ".")
base = re.sub(r"[^\w .-]", "", name).strip() or "Project"; d = where / base; n = 2
while d.exists(): d = where / f"{base}_v{n}"; n += 1
for s in "01_Brief 02_Script 03_Refs 04_Assets 05_Work 06_Audio 07_Renders 08_Deliver 09_Sources".split(): (d / s).mkdir(parents=True)
T = pathlib.Path(__file__).resolve().parent.parent / "assets" / "templates"
buf = io.StringIO()
sys.stdout.reconfigure(encoding="utf-8")
with contextlib.redirect_stdout(buf):
    by = {r["t"]: r for r in roles.load()}
    for t in roles.CREW[kind]:
        r = by[t]; print(f"- [ ] **{r['t']}** (reports to {r['boss']}): {r['job']}. Hands over: {r['out']}. Check: {r['chk']}.")
for f, to in dict(brief="01_Brief", roles="01_Brief", script="02_Script", look="03_Refs", real_match="03_Refs", sources="09_Sources").items():
    (d / to / f"{f}.md").write_text((T / f"{f}.md").read_text(encoding="utf-8").replace("{{NAME}}", name).replace("{{KIND}}", kind).replace("{{CREW}}", buf.getvalue()), encoding="utf-8")
for f in ("shots.csv", "components.csv", "loops.csv", "beats.csv", "concept.csv"): (d / "02_Script" / f).write_text((T / f).read_text(encoding="utf-8"), encoding="utf-8")
(d / "08_Deliver" / "final_checks.md").write_text((T.parent.parent / "references" / "film" / "13-final-checks.md").read_text(encoding="utf-8"), encoding="utf-8")
import gate; gate.new(d / "02_Script")
print(d.resolve())
if kind in ("still", "reel", "film", "ad", "animation", "ai"): print('Next, with the words of your scene:  real.py new "' + str(d.resolve() / "02_Script") + '" "outdoor metal machine people"   (compulsory: techniques and library together)')
if kind not in ("interview", "live"):
    w = '"' + str(d.resolve() / "02_Script"); print(f'Then visual command:  scene.py new {w}" {w}/beats.csv"   and for each living being:  being.py new {w}" "woman, elephant"')
