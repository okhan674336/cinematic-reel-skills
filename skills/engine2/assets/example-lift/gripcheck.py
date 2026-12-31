"""Check the hands in every frame where he holds the axe: gap at the wrist, bend, distance of the handle from the head."""
import json;from pw import page,FILM
with page(FILM,raf=False) as pg:
    r=pg.evaluate("""()=>{const o=[];for(let i=0;i<Math.floor(film.DUR*30);i+=2){const t=i/30,a=film.pose(t);if(film.sc()!=='hall')continue;const g=film.dg(),two=film.two();o.push([+t.toFixed(2),film.shot(),two?Math.max(g.L.reach,g.R.reach):g.R.reach,two?Math.max(g.L.wrist,g.R.wrist):g.R.wrist,g.head,two?Math.max(g.L.gap,g.R.gap):g.R.gap])}return o}""")
S={}
for t,s,a,w,h,g in r:
    q=S.setdefault(s,[t,0,0,9,0]);q[1]=max(q[1],a);q[2]=max(q[2],w);q[3]=min(q[3],h);q[4]=max(q[4],g)
for s,q in S.items():print(f'shot {s+1:2d} from {q[0]:5.1f}s  gap {q[1]*100:4.1f} cm  wrist {q[2]:3d} deg  clear of head {q[3]*100:3.0f} cm  finger gap {q[4]*100:.1f} cm', '' if q[1]<.012 and q[2]<65 and q[3]>.17 else 'LOOK')
