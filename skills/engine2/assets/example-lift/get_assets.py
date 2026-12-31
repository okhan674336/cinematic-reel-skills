"""Download and prepare everything the realistic look needs, into the folder a/ of this project. usage: get_assets.py [EXT]
EXT keeps the downloads (about 1.8 GB on disk; a/ itself is 150 MB), so a second reel does not fetch them again. Default: ../ext. Run once, from inside the project, with the workspace's Python.
People and movement: Microsoft Rocketbox (MIT). Photo materials and light: Poly Haven and ambientCG files packed in aframe-enviropacks (MIT). Brick: three.js (MIT). Marble: BabylonJS Assets.
Edit PEOPLE, CLIPS and WALKS for another story. Browse the people as PNG previews in Microsoft-Rocketbox/Assets/Avatars."""
import base
import glob, os, shutil, subprocess as sp, sys, tarfile

PEOPLE = ['Professions/Business_Female_02', 'Professions/Business_Female_03', 'Professions/Business_Male_01', 'Professions/Business_Male_02', 'Professions/Business_Male_03',
          'Professions/Business_Male_04', 'Professions/Business_Male_05', 'Professions/Construction_Male_03', 'Adults/Female_Adult_09', 'Adults/Female_Adult_11',
          'Adults/Male_Adult_08', 'Adults/Male_Adult_13', 'Adults/Male_Adult_20']
CLIPS = ['f_cheer_01', 'f_claphands_01', 'f_gestic_listen_excited_01', 'f_gestic_listen_neutral_01', 'f_idle_nervous_01', 'f_idle_neutral_01', 'm_cheer_01', 'm_cheer_03',
         'm_claphands_01', 'm_claphands_02', 'm_crouch_idle', 'm_gestic_listen_excited_01', 'm_gestic_listen_neutral_01', 'm_gestic_presentation_right_01', 'm_gestic_talk_excited_01',
         'm_idle_breathe_01', 'm_idle_look_around_01', 'm_idle_nervous_01', 'm_idle_neutral_01', 'm_idle_neutral_03', 'm_wave_01', 'm_work_mid']  # stay in place
WALKS = ['f_walk_neutral_01', 'm_run_neutral_01', 'm_walk_neutral_01']  # travel forward
X = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join('..', 'ext'))
os.makedirs(X, exist_ok=True)
run = lambda *a, **k: sp.run(a, check=True, **k)


def git(url, commit, paths):  # only the files we need, from one fixed version
    d = os.path.join(X, url.split('/')[-1][:-4])
    if not os.path.isdir(os.path.join(d, '.git')):
        os.makedirs(d, exist_ok=True)
        run('git', 'init', '-q', cwd=d); run('git', 'remote', 'add', 'origin', url, cwd=d)
        run('git', 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', commit, cwd=d)
    run('git', 'sparse-checkout', 'set', '--no-cone', *paths, cwd=d)
    run('git', 'checkout', '-q', commit, cwd=d)


def npm(pack, name):
    d = os.path.join(X, name)
    if os.path.isdir(os.path.join(d, 'package')):
        return
    os.makedirs(d, exist_ok=True)
    run(shutil.which('npm') or sys.exit('MISSING: npm (Node.js)'), 'pack', pack, '--silent', cwd=d, stdout=sp.DEVNULL)
    for t in glob.glob(os.path.join(d, '*.tgz')):
        with tarfile.open(t) as f:
            f.extractall(d, filter='data')
        os.remove(t)


try:
    import cv2
except ImportError:
    run(sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', 'opencv-python-headless')
A = '/Assets/Animations/all_animations_max_motextr_'
git('https://github.com/microsoft/Microsoft-Rocketbox.git', '0943055db6ec570bcef9f2c8b41c9e5467c808f9',
    ['/LICENSE.md'] + [f'/Assets/Avatars/{p}/{q}/' for p in PEOPLE for q in ('Export', 'Textures')] + [f'{A}static/{c}.max.fbx' for c in CLIPS] + [f'{A}xy/{c}.max.fbx' for c in WALKS])
git('https://github.com/BabylonJS/Assets.git', '45ed004fdd76b7291b6ce89c511554ecd1ca1eb5', ['/LICENSE', '/meshes/Marble/marble/'])
git('https://github.com/mrdoob/three.js.git', '0fe7e6bb91025073059da5e532e569a2e0f377a0', ['/LICENSE', '/examples/textures/brick_*.jpg', '/examples/textures/equirectangular/pedestrian_overpass_1k.hdr'])
npm('aframe-enviropacks@0.10.0', 'env'); npm('fbx2gltf@0.9.7-p1', 'f2g')
for d in ('p', 'm', 't', 'h'):
    os.makedirs(os.path.join('a', d), exist_ok=True)
for h in ('large_corridor_1k.hdr', 'winter_lake_01_2k.hdr'):
    shutil.copy(os.path.join(X, 'env', 'package', 'asset', 'hdris', h), 'a/h')
shutil.copy(os.path.join(X, 'three.js', 'examples', 'textures', 'equirectangular', 'pedestrian_overpass_1k.hdr'), 'a/h')
F = glob.glob(os.path.join(X, 'f2g', 'package', 'bin', {'win32': 'Windows_NT', 'darwin': 'Darwin'}.get(sys.platform, 'Linux'), 'FBX2glTF*'))[0]
R = os.path.join(X, 'Microsoft-Rocketbox')
todo = [(os.path.join(R, 'Assets', 'Avatars', p, 'Export', p.split('/')[1] + '.fbx'), f"a/p/{p.split('/')[1]}.glb") for p in PEOPLE]
todo += [(R + f'{A}static/{c}.max.fbx', f'a/m/{c}.glb') for c in CLIPS] + [(R + f'{A}xy/{c}.max.fbx', f'a/m/{c}.glb') for c in WALKS]
for s, o in todo:
    if not os.path.exists(o):
        run(F, '-b', '-i', s, '-o', os.path.abspath(o), stdout=sp.DEVNULL)
run(sys.executable, 'prep_people.py', X); run(sys.executable, 'prep_mats.py', X); run(sys.executable, 'prep_otis.py')
print('ready:', len(glob.glob('a/p/*.glb')), 'people,', len(glob.glob('a/m/*.glb')), 'movements,', len(glob.glob('a/t/*_c.jpg')), 'materials')
