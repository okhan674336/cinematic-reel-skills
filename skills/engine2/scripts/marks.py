"""Every script line with its word numbers (from 0) and times, for picking marks like mk('test.17'). usage: marks.py"""
import base
import json
S=json.loads(base.read('short.json'));T=json.loads(base.read('timeline.json'));print('film',T['dur'],'s')
for i,(d,l) in enumerate(zip(S['ids'],S['lines'])):print(f"\nB[{i}] {d}  starts {T['beats'][i]}\n  "+'  '.join(f"{k}:{w}({T['marks'][f'{d}.{k}']:.1f})" for k,w in enumerate(l.replace('...',' ').split())))
