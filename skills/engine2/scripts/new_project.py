"""Start a reel from a finished, working example. usage: new_project.py WORKROOT NAME [jet|raptor|submarine|lift]   (run setup.py first)
jet: spinning machine, breakage, aircraft.   raptor: standing machine, pipes, flowing fluids, fire and frost.
submarine: something large being built indoors, with working people, tools, cinema light, sea and deep water. Needs no orchestra.
lift: real people holding real tools, photo materials, strong contrast, several full places. Needs no orchestra. Run get_assets.py in the project once.
The project gets its own copy of the kit and scripts, so a later change to the skill cannot alter a finished reel."""
import glob, os, shutil, subprocess as sp, sys
import base

if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(os.path.join(sys.argv[1], sys.argv[2]))
kind = sys.argv[3] if len(sys.argv) > 3 else 'jet'
example = os.path.join(skill, 'assets', 'example-' + kind)
if not os.path.isdir(example):
    sys.exit(f'no example called {kind}; use jet, raptor, submarine or lift')
if os.path.exists(dest):
    sys.exit(f'{dest} exists; pick another name, so finished work is never overwritten')
os.makedirs(dest)
for f in glob.glob(os.path.join(skill, 'scripts', '*.py')):
    if os.path.basename(f) not in ('setup.py', 'new_project.py', 'results.py'):
        shutil.copy(f, dest)
for f in glob.glob(os.path.join(skill, 'assets', 'fonts', '*.ttf')) + glob.glob(os.path.join(example, '*')):
    if os.path.isfile(f) and not f.endswith('.jpg'):
        shutil.copy(f, dest)
shutil.copytree(os.path.join(skill, 'assets', 'kit'), os.path.join(dest, 'kit'))
sp.run([base.PY, 'timeline.py'], cwd=dest, check=True, stdout=sp.DEVNULL)
print('project:', dest)
if os.path.exists(os.path.join(dest, 'get_assets.py')):
    print('next, inside it: get_assets.py  (downloads the people, movements and materials; ask the user first, about 1.8 GB)')
