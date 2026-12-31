"""One-time workspace. usage: setup.py WORKROOT [--music] [--check]
Gets three.js r160 (npm, about 20 MB unpacked), a private Python environment in WORKROOT/venv and, if the computer has
no Chromium, Edge or Chrome, a Chromium for Playwright. --music also fetches the free orchestra recordings (VSCO 2 CE, CC0, about 1 GB). Only the jet and raptor scores need them;
the submarine score is made in code and needs no download.
--check only reports what is missing and downloads nothing."""
import os, shutil, subprocess as sp, sys, tarfile
import base

PACKAGES = ['numpy', 'scipy', 'soundfile', 'pillow', 'playwright']
MODULES = 'numpy,scipy,soundfile,PIL,playwright'
SAMPLES = ['/Brass/F Horn/stac/', '/Brass/F Horn/sus/', '/Brass/Tenor Trombone/stac/', '/Brass/Tenor Trombone/sus/',
           '/Brass/Trumpet/sus/', '/Brass/Trumpet/stac/', '/Brass/Tuba/sus/', '/Brass/Tuba/stac/',
           '/Strings/Cello Section/spic/', '/Strings/Cello Section/susvib/', '/Strings/Cello Section/trem/',
           '/Strings/Solo Contrabass/Spic/', '/Strings/Solo Contrabass/SusVib/', '/Strings/Viola Section/spic/',
           '/Strings/Viola Section/susvib/', '/Strings/Viola Section/trem/', '/Strings/Violin Section/Spic/',
           '/Strings/Violin Section/Trem/', '/Strings/Violin Section/susVib/', '/Strings/Harp/', '/Percussion/Timpani/',
           '/VSCO 1 Percussion/drums/bass/', '/VSCO 1 Percussion/varMetal/Cymbals/', '/VSCO 1 Percussion/varMetal/Gong/',
           '/VSCO 1 Percussion/drums/snare/drum3_marching/', '/LICENSE', '/README.md']


def venv_python(root):
    return os.path.join(root, 'venv', *(('Scripts', 'python.exe') if os.name == 'nt' else ('bin', 'python')))


def ok(cmd):
    try:
        return sp.run(cmd, stdout=sp.DEVNULL, stderr=sp.DEVNULL).returncode == 0
    except OSError:
        return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    root = os.path.abspath(args[0])
    here = os.path.dirname(os.path.abspath(__file__))
    py = venv_python(root)
    three = os.path.join(root, 'lib', 'package', 'build', 'three.module.js')
    strings = os.path.join(root, 'vsco', 'Strings')
    music = '--music' in sys.argv
    missing = []
    for tool, why in (('ffmpeg', 'sound and video'), ('ffprobe', 'checks')):
        if not shutil.which(tool):
            missing.append(f'{tool} ({why}): install it yourself, this script does not')

    if '--check' in sys.argv:
        if not os.path.exists(three):
            missing.append('three.js')
        if not (os.path.exists(py) and ok([py, '-c', 'import ' + MODULES])):
            missing.append('Python tools: ' + ', '.join(PACKAGES))
        elif not ok([py, os.path.join(here, 'pw.py')]):
            missing.append('a browser that Playwright can start')
        if music and not os.path.isdir(strings):
            missing.append('orchestra recordings, about 1 GB')
        print('\n'.join('MISSING: ' + m for m in missing) or 'ready: ' + root)
        sys.exit(bool(missing))

    os.makedirs(root, exist_ok=True)
    if not os.path.exists(three):
        npm = shutil.which('npm') or sys.exit('MISSING: npm (Node.js)')
        lib = os.path.join(root, 'lib')
        os.makedirs(lib, exist_ok=True)
        sp.run([npm, 'pack', 'three@0.160.0', '--silent'], cwd=lib, check=True, stdout=sp.DEVNULL)
        tgz = os.path.join(lib, 'three-0.160.0.tgz')
        with tarfile.open(tgz) as t:
            t.extractall(lib, filter='data')
        os.remove(tgz)
    if not os.path.exists(py):
        sp.run([sys.executable, '-m', 'venv', os.path.join(root, 'venv')], check=True)
    if not ok([py, '-c', 'import ' + MODULES]):
        sp.run([py, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', *PACKAGES], check=True)
    if not ok([py, os.path.join(here, 'pw.py')]):
        sp.run([py, '-m', 'playwright', 'install', 'chromium'], check=True)
        if not ok([py, os.path.join(here, 'pw.py')]):
            missing.append('a browser that Playwright can start')
    if music and not os.path.isdir(strings):
        dest = os.path.join(root, 'vsco')
        sp.run(['git', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--no-checkout',
                'https://github.com/sgossner/VSCO-2-CE.git', dest], check=True)
        sp.run(['git', 'sparse-checkout', 'set', '--no-cone', *SAMPLES], cwd=dest, check=True)
        sp.run(['git', 'checkout', '-q'], cwd=dest, check=True)
    for m in missing:
        print('MISSING:', m)
    print('workspace:', root)
    print('run the scripts with:', py)
    sys.exit(bool(missing))


if __name__ == '__main__':
    main()
