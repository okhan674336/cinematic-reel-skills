/* ================= LEAP-1A style turbofan, metres. Engine axis = local y, front is +y, fan plane y=0 ================= */
const V3=(x,y,z)=>new THREE.Vector3(x,y,z),lerpTab=(T,y)=>{if(y<=T[0][1])return T[0][0];for(let i=1;i<T.length;i++)if(y<=T[i][1]){const a=T[i-1],b=T[i],k=(y-a[1])/(b[1]-a[1]);return mix(a[0],b[0],k)}return T[T.length-1][0]};
const smoothTab=(T,n)=>{const c=new THREE.CatmullRomCurve3(T.map(p=>V3(p[0],p[1],0)),false,'centripetal'),o=[];for(let i=0;i<=n;i++){const p=c.getPointAt(i/n);o.push([p.x,p.y])}return o};
/* closed solid of revolution, optionally a sector, with sharp edges kept sharp */
function rev(P,seg=96,a0=0,a1=6.28318530718){let A=0;for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];A+=p[0]*q[1]-q[0]*p[1]}if(A<0)P=[...P].reverse();const n=P.length,pos=[],nor=[],uv=[],full=a1-a0>6.28,E=[];for(let i=0;i<n;i++){const p=P[i],q=P[(i+1)%n],dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy)||1;E.push([dy/l,-dx/l,l])}let U=0;
  for(let i=0;i<n;i++){const p=P[i],q=P[(i+1)%n],e=E[i],pr=E[(i+n-1)%n],nx=E[(i+1)%n],sm=(a,b)=>a[0]*b[0]+a[1]*b[1]>.86,na=sm(e,pr)?[e[0]+pr[0],e[1]+pr[1]]:e,nb=sm(e,nx)?[e[0]+nx[0],e[1]+nx[1]]:e,u0=U;U+=e[2];
    for(let j=0;j<seg;j++){const t0=a0+(a1-a0)*j/seg,t1=a0+(a1-a0)*(j+1)/seg,v=(r,t,m)=>{pos.push(r[0]*Math.cos(t),r[1],r[0]*Math.sin(t));const L=Math.hypot(m[0],m[1])||1;nor.push(m[0]/L*Math.cos(t),m[1]/L,m[0]/L*Math.sin(t));uv.push(t*Math.max(r[0],.05),m===na?u0:U)};v(p,t0,na);v(q,t0,nb);v(p,t1,na);v(p,t1,na);v(q,t0,nb);v(q,t1,nb)}}
  if(!full){const pts=P.map(p=>new THREE.Vector2(p[0],p[1])),T=THREE.ShapeUtils.triangulateShape(pts,[]);for(const[t,s]of[[a0,1],[a1,-1]])for(const f of T)for(const k of s>0?f:[f[2],f[1],f[0]]){const p=P[k];pos.push(p[0]*Math.cos(t),p[1],p[0]*Math.sin(t));nor.push(Math.sin(t)*s,0,-Math.cos(t)*s);uv.push(p[0],p[1])}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.su=[1,1];return g}
const shell=(a,b)=>[...a,...[...b].reverse()];
/* surface from a function of two parameters */
function surf(f,nu,nv){const pos=[],nor=[],uv=[],P=(i,j)=>f(i/nu,j/nv),N=(i,j)=>{const e=.002,u=i/nu,v=j/nv,a=f(Math.min(1,u+e),v),b=f(Math.max(0,u-e),v),c=f(u,Math.min(1,v+e)),d=f(u,Math.max(0,v-e));return V3(a[0]-b[0],a[1]-b[1],a[2]-b[2]).cross(V3(c[0]-d[0],c[1]-d[1],c[2]-d[2])).normalize()};
  for(let i=0;i<nu;i++)for(let j=0;j<nv;j++)for(const[a,b]of[[i,j],[i+1,j],[i,j+1],[i,j+1],[i+1,j],[i+1,j+1]]){const p=P(a,b),n=N(a,b);pos.push(...p);nor.push(n.x,n.y,n.z);uv.push(a/nu*.1,b/nv*.1)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.su=[1,1];return g}
const curve=(pts)=>new THREE.CatmullRomCurve3(pts.map(p=>V3(...p)),false,'centripetal');
function hose(c,r,n=60,seg=20,wall=.35){const o=new THREE.TubeGeometry(c,n,r,seg);o.su=[6.283*r,c.getLength()];const i=new THREE.TubeGeometry(c,n,r*(1-wall),seg),ix=i.index.array;for(let k=0;k<ix.length;k+=3){const t=ix[k];ix[k]=ix[k+1];ix[k+1]=t}const nn=i.attributes.normal.array;for(let k=0;k<nn.length;k++)nn[k]*=-1;i.su=o.su;return[o,i]}


const MT={weave:20,blade:22,steel:23,alu:24,spin:25,paint:26,ti:27,orange:28,liner:29,hot:30,yel:31,tyre:32,glass:33,red:34,sand:35,cone:36};
const RT=.985,RH=.29,NB=18,D2R=Math.PI/180;
/* one wide-chord swept fan blade, pointing along +x */
const bChord=u=>lerpTab([[.25,0],[.31,.3],[.385,.62],[.395,.8],[.34,.93],[.27,1]],u),bBeta=u=>(20+44*Math.pow(u,.9))*D2R,bSweep=u=>.045*Math.sin(Math.PI*Math.min(1,u/.62))-.13*Math.pow(Math.max(0,(u-.5)/.5),1.7);
const bladeF=s=>(u,v)=>{const r=RH+(RT-RH)*u,c=bChord(u),b=bBeta(u),q=v-.5,th=(.03*(1-u)**1.5+.0075)*Math.pow(Math.max(0,1-Math.pow(Math.abs(2*v-1),2.4)),.6),cam=(.05-.03*u)*c*2.2*(1-4*q*q),n=cam+s*th*.5,ax=q*c*Math.cos(b)-n*Math.sin(b)+bSweep(u),tg=-(q*c*Math.sin(b)+n*Math.cos(b)),a=tg/r;return[r*Math.cos(a),ax,r*Math.sin(a)]};
const addBlade=(b,a,m,c)=>{for(const s of[1,-1]){const g=surf(bladeF(s),46,18);b.add(g,0,0,0,m,c,0,a,0,0)}const g=surf((u,v)=>{const r=.2+.1*u,w=.034-.012*u,z=(v-.5)*2*w;return[r,.0,z]},2,2)};
/* a ring of small blades: compressor and turbine stages, guide vanes */
const stage=(b,y,r0,r1,n,ch,beta,m,c)=>{const cb=Math.cos(beta*D2R),sb=Math.sin(beta*D2R);for(let k=0;k<n;k++){const g=surf((u,v)=>{const r=r0+(r1-r0)*u,q=(v-.5)*ch,n_=.12*ch*(1-4*(v-.5)*(v-.5)),ax=q*cb-n_*sb,t=(q*sb+n_*cb)/r;return[r*Math.cos(t),ax,r*Math.sin(t)]},2,5);b.add(g,0,y,0,m,c,0,k/n*6.28318,0,.1)}};
function parts(){const G={},mk=n=>G[n]=new Build(),rr=(b,P,m,c,seg=96)=>b.add(rev(P,seg),0,0,0,m,c,0,0,0,0),CB=[.05,.052,.056],ST=[.6,.6,.61],TI=[.42,.43,.45],WH=[.78,.79,.8],AL=[.8,.81,.83];
 const tor=(b,R_,y,r,m,c)=>{const g=new THREE.TorusGeometry(R_,r,14,120);g.su=[6.283*R_,6.283*r];b.add(g,0,y,0,m,c,Math.PI/2,0,0,0)},bolts=(b,R_,y,n,h=.03,r=.008)=>{for(let i=0;i<n;i++){const a=6.283*i/n;b.cyl(r,r,h,Math.cos(a)*R_,y,Math.sin(a)*R_,MT.steel,ST,6)}};
 let b=mk('fan');for(let i=1;i<NB;i++)addBlade(b,i/NB*6.28318,MT.blade,CB);
 b=mk('one');addBlade(b,0,MT.orange,[.95,.3,.03]);b=mk('oned');addBlade(b,0,MT.blade,CB);
 b=mk('hub');rr(b,[[.0005,.10],[.2,.1],[.262,.1],[.285,.04],[.3,-.13],[.29,-.16],[.0005,-.16]],MT.ti,TI,72);for(let i=0;i<NB;i++){const a=i/NB*6.28318;b.box(.03,.2,.075,.283*Math.cos(a),-.02,-.283*Math.sin(a),MT.steel,ST,0,a,0)}bolts(b,.225,.105,36,.025,.007);
 {const P=[];for(let i=0;i<=22;i++){const u=i/22;P.push([.0005+.262*Math.sin(u*Math.PI/2)**.92,.1+.36*(1-u)**1.15])}rr(b,[...P,[.255,.095],[.0005,.095]],MT.spin,[.035,.036,.04],96)}
 b=mk('chg');b.box(.03,.035,.055,.312,.052,0,MT.tyre,[.05,.05,.055]);b.cyl(.0085,.0085,.012,.318,.074,.0,37,[.5,.02,.01],14,0,0,0);b.rod([.3,.075,.014],[.24,.106,.03],.0045,MT.red,[.6,.03,.02],8);b.rod([.3,.075,-.01],[.24,.106,.0],.0045,MT.yel,[.7,.5,.04],8);
 b=mk('case');rr(b,shell([[1.0,.24],[1.0,-.26],[1.0,-.72]],[[1.022,.24],[1.026,.19],[1.034,.16],[1.036,-.16],[1.026,-.2],[1.022,-.72]]),MT.weave,CB,180);
 b=mk('liner');rr(b,shell([[.991,.17],[.991,-.2]],[[1.0,.17],[1.0,-.2]]),MT.liner,[.62,.58,.47],160);
 b=mk('bell');rr(b,[[.998,.24],[1.0,.36],[1.03,.47],[1.1,.55],[1.19,.575],[1.215,.56],[1.215,.535],[1.12,.505],[1.06,.43],[1.045,.32],[1.045,.24]],MT.alu,AL,140);
 b=mk('trim');for(const y of[.24,-.24,-.7]){rr(b,[[1.02,y-.014],[1.075,y-.014],[1.075,y+.014],[1.02,y+.014]],MT.steel,[.45,.45,.47],140);bolts(b,1.056,y,72,.05,.0075)}for(const y of[-.36,-.48,-.6])rr(b,[[1.02,y-.006],[1.05,y-.006],[1.05,y+.006],[1.02,y+.006]],MT.ti,TI,140);
 {const pth=(a0,a1,y0,y1,R_)=>curve([[Math.cos(a0)*R_,y0,Math.sin(a0)*R_],[Math.cos(a0+(a1-a0)*.3)*(R_+.02),mix(y0,y1,.2),Math.sin(a0+(a1-a0)*.3)*(R_+.02)],[Math.cos(a0+(a1-a0)*.7)*(R_+.02),mix(y0,y1,.8),Math.sin(a0+(a1-a0)*.7)*(R_+.02)],[Math.cos(a1)*R_,y1,Math.sin(a1)*R_]]);for(const[a0,a1,y0,y1,r]of[[.6,2.3,-.32,-.42,.017],[.7,2.6,-.42,-.54,.012],[.4,1.4,-.56,-.3,.02],[1.9,3.4,-.3,-.5,.014],[-.2,-1.2,-.44,-.56,.013],[3.6,4.4,-.35,-.62,.016]])for(const g of hose(pth(a0,a1,y0,y1,1.085),r,60,12))b.add(g,0,0,0,MT.steel,[.55,.53,.5],0,0,0,0);
  for(const[a,w,h,d,y,c]of[[1.15,.3,.26,.13,-.48,[.12,.13,.14]],[1.75,.42,.3,.17,-.45,[.36,.37,.36]],[2.3,.24,.22,.12,-.5,[.12,.13,.14]],[.55,.2,.24,.1,-.42,[.3,.31,.3]]]){const g=new THREE.BoxGeometry(d,h,w);g.su=[w,h];b.add(g,Math.cos(a)*(1.04+d/2),y,Math.sin(a)*(1.04+d/2),MT.ti,c,0,-a,0)}}
 b=mk('ogv');stage(b,-.62,.5,1.0,42,.2,-14,MT.ti,[.5,.51,.53]);rr(b,[[.5,-.5],[.52,-.5],[.52,-.76],[.5,-.76]],MT.ti,TI);
 b=mk('cowl');rr(b,shell([[.498,-.32],[.53,-.5],[.56,-.9],[.55,-1.4],[.5,-2.1],[.47,-2.95]],[[.502,-.31],[.545,-.5],[.6,-.9],[.61,-1.35],[.56,-2.0],[.49,-2.95]]),MT.paint,[.5,.51,.53],120);
 b=mk('plug');rr(b,[[.0005,-2.9],[.3,-2.9],[.29,-3.05],[.18,-3.35],[.06,-3.6],[.0005,-3.62]],MT.hot,[.4,.36,.33],72);
 b=mk('core');rr(b,shell([[.37,-.36],[.385,-.8],[.3,-.95],[.24,-1.5],[.3,-1.58],[.36,-1.66],[.36,-1.8],[.31,-1.88],[.34,-2.06],[.45,-2.4],[.455,-2.86]],[[.505,-.36],[.5,-.8],[.42,-.95],[.3,-1.5],[.39,-1.58],[.42,-1.66],[.42,-1.82],[.37,-1.92],[.4,-2.06],[.49,-2.4],[.468,-2.86]].map(([r,y])=>[Math.min(r,.49),y])),MT.ti,TI,90);
 b=mk('lp');rr(b,[[.05,-.1],[.066,-.1],[.06,-.8],[.052,-2.1],[.06,-2.85],[.04,-2.85],[.034,-2.1],[.04,-.8]],MT.steel,ST,48);rr(b,[[.2,-.16],[.27,-.17],[.36,-.34],[.37,-.78],[.35,-.78],[.34,-.36],[.25,-.2]],MT.ti,TI,72);for(const[y,r]of[[-.44,.49],[-.57,.49],[-.7,.485]])stage(b,y,.37,r,44,.06,30,MT.ti,[.5,.5,.52]);
 for(let i=0;i<7;i++){const y=-2.12-i*.105,r=mix(.35,.45,Math.min(1,i/3.5));stage(b,y,r-.13,r,54,.05,-34,MT.hot,[.5,.44,.4]);rr(b,[[.1,y-.01],[r-.13,y-.02],[r-.13,y+.02],[.1,y+.01]],MT.hot,[.42,.38,.35],60)}rr(b,[[.05,-2.42],[.1,-2.42],[.1,-2.46],[.05,-2.46]],MT.steel,ST,48);
 b=mk('hp');rr(b,shell([[.12,-.9],[.12,-1.5],[.1,-1.6],[.1,-2.0]],[[.2,-.9],[.205,-1.5],[.13,-1.58],[.13,-2.0]]),MT.ti,TI,72);for(let i=0;i<10;i++){const y=-.95-i*.056;stage(b,y,.2,lerpTab([[.24,-1.5],[.3,-.95]].map(p=>[p[0]-.006,p[1]]),y),36+i*4,.036,32,MT.ti,[.52,.52,.54])}for(const y of[-1.92,-2.0]){stage(b,y,.2,.31,48,.05,-36,MT.hot,[.55,.45,.38]);rr(b,[[.13,y-.02],[.2,y-.025],[.2,y+.025],[.13,y+.02]],MT.hot,[.5,.42,.36],60)}
 b=mk('nac');rr(b,[[.996,.13],[.978,.34],[.985,.52],[1.02,.645],[1.075,.7],[1.13,.67],[1.185,.55],[1.235,.28],[1.262,-.15],[1.262,-.7],[1.2,-1.35],[1.1,-1.78],[1.085,-1.78],[1.03,-1.4],[1.0,-.74],[1.04,-.74],[1.08,-.3],[1.05,.13]],MT.paint,[.86,.87,.88],160);
 return G}
/* the outdoor test stand; world metres relative to the engine centre */
function stand(){const b=new Build(),Y=[.62,.4,.03],G=[.33,.34,.35],D=[.12,.125,.13];b.at(0,EY,0);
 for(const s of[-1,1]){b.box(.42,6.3,.55,s*2.75,-.05,-1.0,MT.yel,Y,0,0,0,0);b.box(.6,.12,.75,s*2.75,-3.14,-1.0,MT.steel,G);b.rod([s*2.75,-1.2,-1.2],[s*3.3,-3.2,-4.4],.13,MT.yel,Y,12);b.box(.1,2.4,.7,s*2.4,2.2,-1.0,MT.yel,Y,0,0,s*.62);for(let i=0;i<9;i++)b.box(.5,.03,.03,s*2.75,-2.7+i*.55,-.71,MT.steel,[.6,.6,.6])}
 b.box(6.3,.62,.8,0,2.85,-1.0,MT.yel,Y);b.box(6.3,.05,.95,0,3.18,-1.0,MT.steel,G);b.box(6.3,.05,.95,0,2.52,-1.0,MT.steel,G);
 b.box(.55,.5,3.1,0,2.25,-1.35,MT.steel,G);
 for(let i=0;i<8;i++)b.pipe([[-2.4+i*.05,2.45,-.55],[-.7+i*.03,2.45,-.55],[-.35+i*.02,2.1,-.6],[-.32+i*.02,1.25,-.6]],.016,MT.tyre,D,7);
 for(const[x,z]of[[-6.5,-6],[6.8,-7],[-7.4,-1]]){b.cyl(.06,.09,8,x,.8,z,MT.steel,G,10);b.box(.9,.35,.25,x,4.8,z,MT.steel,[.7,.7,.7])}
 b.box(5,3,4,-13,-1.7,-15,M.clad,[.5,.52,.54]);b.box(9,4.4,6,14,-1,-22,M.clad,[.42,.45,.5]);b.cyl(1.6,1.6,4,-20,-1.2,-26,M.paint,[.7,.7,.7],30);
 return b}
/* moving mount: links between the engine and the stand */
function mount(){const b=new Build(),S_=[.55,.55,.57];for(const s of[-1,1]){b.rod([s*.42,.98,-.62],[s*.2,2.02,-.62],.045,MT.steel,S_,16);b.rod([s*.2,.62,-2.2],[s*.14,2.02,-2.2],.036,MT.steel,S_,14);b.rod([s*.3,.75,-.75],[s*.12,2.0,-1.9],.03,MT.steel,S_,14);b.cyl(.075,.075,.16,s*.42,.98,-.62,MT.ti,[.4,.41,.43],20,Math.PI/2);b.cyl(.075,.075,.16,s*.2,2.0,-.62,MT.ti,[.4,.41,.43],20,Math.PI/2)}b.box(.72,.14,.2,0,2.03,-.62,MT.ti,[.35,.36,.38]);b.box(.95,.12,.18,0,.93,-.62,MT.ti,[.35,.36,.38]);for(const s of[-1,1])for(const z of[-.04,.04])b.cyl(.022,.022,.2,s*.28,2.04,-.62+z*1.4,MT.steel,S_,6);return b}
/* a loaded tipper truck, metres, hung from y=0 */
function truck(){const b=new Build(),K=[.03,.03,.033];b.box(8.6,.28,.9,0,-3.3,0,MT.steel,[.1,.1,.11]);b.box(1.9,2.15,2.4,3.45,-2.15,0,MT.red,[.85,.33,.03]);b.box(.06,.85,2.1,4.42,-1.75,0,MT.glass,[.03,.04,.05]);for(const s of[-1,1]){b.box(1.0,.75,.04,3.55,-1.75,s*1.2,MT.glass,[.03,.04,.05]);b.box(.5,.22,.3,4.35,-2.85,s*.85,MT.alu,[.9,.88,.8])}b.box(.2,.4,2.4,4.45,-3.05,0,MT.steel,[.12,.12,.13]);
 const c=[.16,.26,.42];b.box(6.0,.14,2.45,-1.0,-3.02,0,MT.red,c);for(const s of[-1,1]){b.box(6.0,1.5,.1,-1.0,-2.3,s*1.2,MT.red,c);for(let i=0;i<8;i++)b.box(.1,1.5,.1,-3.7+i*.77,-2.3,s*1.28,MT.red,[.12,.2,.33])}b.box(.1,1.5,2.4,-4.0,-2.3,0,MT.red,c);b.box(.1,1.8,2.4,2.0,-2.15,0,MT.red,c);
 const g=surf((u,v)=>[-3.95+5.9*u,-1.75+.95*Math.sin(Math.PI*u)**.7*Math.sin(Math.PI*v)**.7+.08*vn(u*22,v*11),(v-.5)*2.36],40,20);b.add(g,0,0,0,MT.sand,[.4,.3,.19],0,0,0,0);
 for(const x of[3.3,-1.6,-2.95])for(const s of[-1,1]){b.cyl(.54,.54,.34,x,-3.6,s*1.0,MT.tyre,K,28,Math.PI/2);b.cyl(.27,.27,.36,x,-3.6,s*1.01,MT.steel,[.5,.5,.5],18,Math.PI/2)}
 for(const[x,z]of[[3.9,1.1],[3.9,-1.1],[-3.8,1.1],[-3.8,-1.1]])b.rod([x,-1.0,z],[0,2.2,0],.05,MT.steel,[.6,.6,.62],10);b.ring(.22,.07,0,2.3,0,MT.steel,[.6,.6,.62],24,10);return b}
const EY=3.2;
/* a plain single-aisle airliner around the engine; x right, y up, z forward, engine centre at 0 */
function plane(){const b=new Build(),W_=[.82,.83,.85],GR=[.5,.52,.55],cx=-5.75,cy=1.62;
 {const P=[];for(const[z,r]of[[12,.02],[11.85,.35],[11.4,.78],[10.6,1.24],[9.4,1.66],[8,1.89],[6.5,1.97],[-10,1.97],[-14,1.85],[-19,1.25],[-23,.62],[-25.5,.2],[-25.6,.02]])P.push([r,z]);const g=rev([...P,[.0005,-25.6],[.0005,12]],72);b.add(g,cx,cy,0,MT.paint,W_,Math.PI/2,0,0,0)}
 for(let i=0;i<34;i++)for(const s of[-1,1]){const z=7.2-i*.533;b.box(.03,.34,.23,cx+s*1.945,cy+.42,z,MT.glass,[.02,.025,.03],0,0,-s*.2)}
 for(const s of[-1,1]){b.box(.03,.42,1.0,cx+s*1.0,cy+.75,10.35,MT.glass,[.02,.025,.03],-.35,s*.55,0);b.box(.75,.42,.03,cx+s*.42,cy+.82,10.75,MT.glass,[.02,.025,.03],-.75,s*.18,0)}
 const wing=(x0,x1,y0,dy,le0,sw,c0,c1,th)=>{const f=s=>(u,v)=>{const x=mix(x0,x1,u),c=mix(c0,c1,Math.pow(u,.8)),le=le0-Math.abs(x-x0)*sw,q=v,t=th*c*(2.6*Math.sqrt(q)*(1-q)*.62+.02*(1-q));return[x,y0+Math.abs(x-x0)*dy+s*t*(s>0?1:.62),le-q*c]};for(const s of[1,-1])b.add(surf(f(s),24,22),0,0,0,MT.paint,s>0?W_:GR,0,0,0,0)};
 wing(cx+1.5,11.3,.92,.082,1.4,.51,6.6,1.5,.13);wing(cx-1.5,cx-17.05,.92,.082,1.4,.51,6.6,1.5,.13);{const g=new THREE.SphereGeometry(1,40,26);g.scale(1.75,.95,4.4);g.su=[6,4];b.add(g,cx,cy-1.35,-2.2,MT.paint,GR,0,0,0,0)}
 wing(cx+.5,cx+6.2,cy+.55,.1,-19.6,.6,3.4,1.3,.1);wing(cx-.5,cx-6.2,cy+.55,.1,-19.6,.6,3.4,1.3,.1);
 {const f=s=>(u,v)=>{const c=mix(5.6,2.0,u),le=-17.2-u*4.6;return[cx+s*(.1*c*2.2*Math.sqrt(v)*(1-v)*.6+.01),cy+1.7+u*5.9,le-v*c]};for(const s of[1,-1])b.add(surf(f(s),12,14),0,0,0,MT.red,[.95,.6,.03],0,0,0,0)}
 {const g=new THREE.SphereGeometry(1,24,18);g.scale(.2,.26,1.95);g.su=[2,3];b.add(g,0,1.32,-2.35,MT.paint,W_,.03,0,0,0)}
 const N=[[.996,.13],[.978,.34],[.985,.52],[1.02,.645],[1.075,.7],[1.13,.67],[1.185,.55],[1.235,.28],[1.262,-.15],[1.262,-.7],[1.2,-1.35],[1.1,-1.78],[1.085,-1.78],[1.0,-.74],[1.0,.0]];b.add(rev(N,80),2*cx,0,0,MT.paint,[.86,.87,.88],Math.PI/2,0,0,0);b.cyl(.98,.98,.05,2*cx,0,.0,MT.tyre,[.03,.03,.035],40,Math.PI/2);b.lathe([[.0,.45],[.12,.33],[.27,.05]].reverse(),2*cx,0,0,MT.tyre,[.05,.05,.05],30);return b}
