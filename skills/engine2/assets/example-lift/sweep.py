"""Find the body and axe pose where both hands reach the handle with the least bend: tries every combination, prints the best 14.
Runs on an impact moment (8.2 s here: change it). Put the winner in PR at the top of film.js."""
from pw import page,FILM
with page(FILM,raf=False) as pg:
    r=pg.evaluate("""()=>{const o=[];for(const x of[.0,.12,.25,.38])for(const z of[-.6,-.42,-.25])for(const t of[.0,.16,.32,.45])for(const l of[.1,.2,.3])for(const s of[.675,.69]){Object.assign(PR,{d:[x,.8,z],t,l,s});film.text(8.2);const S_=film;let g;try{film.pose(8.2);g=film.dg()}catch(e){return ''+e}o.push([+(g.L.reach+g.R.reach).toFixed(3),g.L.wrist,g.R.wrist,g.head,x,z,t,l,s])}o.sort((a,b)=>a[0]-b[0]||(a[1]+a[2])-(b[1]+b[2]));return o.slice(0,14)}""")
    print(*r,sep='\n') if isinstance(r,list) else print(r)
