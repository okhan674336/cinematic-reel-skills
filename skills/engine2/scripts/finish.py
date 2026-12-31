"""Everything after the render, in order, stopping at the first problem. usage: finish.py voice.mp3 OUT.mp4
every frame is checked -> trims are silent -> no text overlaps -> mix -> voice is clear -> join -> check the finished file"""
import base
import subprocess as sp, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
voice, out = sys.argv[1:]
for step in (['framecheck.py'], ['cuts.py', voice, '--check'], ['textcheck.py'], ['mix.py', voice], ['chk.py', 'master.wav'],
             ['fin.py', 'master.wav', out], ['check_reel.py', out]):
    print('\n==', ' '.join(step), flush=True)
    if sp.run([base.PY, *step]).returncode:
        sys.exit('STOPPED at ' + step[0])
print('\nFINISHED:', out)
