"""Middle (or any fraction) of every shot, to pass to still.py. usage: mids.py [0.6]"""
import base
import sys;from pw import page,FILM
f=float(sys.argv[1]) if len(sys.argv)>1 else .6
with page(FILM,raf=False) as pg:print(','.join(f"{x:.1f}" for x in pg.evaluate("f=>film.SH.map((s,i)=>s.t+((i<film.SH.length-1?film.SH[i+1].t:film.DUR)-s.t)*f)",f)))
