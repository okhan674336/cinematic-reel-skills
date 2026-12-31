"""Every script line with its word numbers (from 0) and times, for picking marks like mk('test.17'). usage: marks.py"""
import json
S=json.load(open('short.json'));T=json.load(open('timeline.json'));print('film',T['dur'],'s')
for i,(d,l) in enumerate(zip(S['ids'],S['lines'])):print(f"\nB[{i}] {d}  starts {T['beats'][i]}\n  "+'  '.join(f"{k}:{w}({T['marks'][f'{d}.{k}']:.1f})" for k,w in enumerate(l.replace('...',' ').split())))
