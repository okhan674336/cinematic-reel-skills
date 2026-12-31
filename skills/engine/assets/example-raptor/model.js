/* ================= Raptor 3, metres, bell exit at y=0 ================= */
const V3=(x,y,z)=>new THREE.Vector3(x,y,z),lerpTab=(T,y)=>{if(y<=T[0][1])return T[0][0];for(let i=1;i<T.length;i++)if(y<=T[i][1]){const a=T[i-1],b=T[i],k=(y-a[1])/(b[1]-a[1]);return mix(a[0],b[0],k)}return T[T.length-1][0]};
const smoothTab=(T,n)=>{const c=new THREE.CatmullRomCurve3(T.map(p=>V3(p[0],p[1],0)),false,'centripetal'),o=[];for(let i=0;i<=n;i++){const p=c.getPointAt(i/n);o.push([p.x,p.y])}return o};
/* gas side of the chamber and bell (throat area gives the published 34:1 ratio) */
const IN=smoothTab([[.632,0],[.619,.15],[.594,.35],[.552,.6],[.484,.85],[.394,1.08],[.3,1.28],[.205,1.47],[.14,1.575],[.108,1.64],[.113,1.69],[.148,1.765],[.17,1.84],[.172,1.93],[.172,2.015]],90);
const OUT=smoothTab([[.656,0],[.643,.15],[.618,.35],[.577,.6],[.512,.85],[.424,1.08],[.388,1.165]],40);
const rIn=y=>lerpTab(IN,y),gapA=y=>.0055+.006*sstep(0,1.2,y),gapB=y=>gapA(y)+.007+.009*sstep(0,1.3,y);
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

const MT={black:20,frost:21,cast:22,steel:23,copper:24,rotor:27,rib:30,hot:31};
const PIPE_A=curve([[.66,2.3,.05],[.655,2.335,.12],[.58,2.35,.21],[.47,2.33,.285],[.375,2.22,.325],[.31,2.05,.335],[.255,1.88,.33],[.19,1.73,.325],[.1,1.6,.315],[.0,1.542,.292],[-.05,1.535,.27]]);
const PIPE_B=curve([[.5,1.66,0],[.5,1.575,-.005],[.485,1.51,-.02],[.43,1.475,-.045],[.35,1.485,-.075],[.26,1.515,-.1]]);
const PIPE_L=curve([[.41,1.24,.1],[.44,1.3,.11],[.43,1.4,.12],[.385,1.5,.13],[.37,1.6,.12],[.335,1.74,.12],[.33,1.9,.1],[.33,2.03,.1]]);
const PIPE_T=curve([[-.2,2.05,-.12],[-.3,1.98,-.17],[-.33,2.2,-.17],[-.3,2.44,-.13],[-.2,2.47,-.09]]);
function parts(){const G={},mk=n=>G[n]=new Build(),BK=[.0125,.0135,.015],BR=[.085,.07,.066],ST=[.6,.6,.61],CU=[.74,.36,.2],RO=[.5,.47,.43];const rr=(b,P,m,c,x=0,seg=96,a0,a1)=>b.add(rev(P,seg,a0,a1),x,0,0,m,c,0,0,0,0);
  const tor=(b,R_,y,r,m,c,x=0)=>{const g=new THREE.TorusGeometry(R_,r,18,96);g.su=[6.283*R_,6.283*r];b.add(g,x,y,0,m,c,Math.PI/2,0,0,0)};
  const bolts=(b,R_,y,n,h=.03,r=.0085,x=0,a0=0,a1=6.283)=>{for(let i=0;i<n;i++){const a=a0+(a1-a0)*i/n;b.cyl(r,r,h,x+Math.cos(a)*R_,y,Math.sin(a)*R_,MT.steel,ST,6,0,a,0);b.cyl(r*.55,r*.55,h*1.5,x+Math.cos(a)*R_,y+h*.25,Math.sin(a)*R_,MT.steel,ST,8)}};
  /* copper liner with real ribs, and the outer jacket: the methane runs between them */
  let b=mk('liner');const ys=IN;rr(b,shell(ys,ys.map(([r,y])=>[r+gapA(y),y])),MT.copper,CU,0,180);
  {const n=150;for(let k=0;k<n;k++){const a=(k+.5)/n*6.2832,w=.0019,ca=Math.cos(a),sa=Math.sin(a),g=surf((u,v)=>{const y=mix(.02,2.0,u),r0=rIn(y)+gapA(y),r1=rIn(y)+gapB(y),q=v*3,s=q<1?-w:q<2?mix(-w,w,q-1):w,r=q<1?mix(r0,r1,q):q<2?r1:mix(r1,r0,q-2);return[r*ca-s*sa,y,r*sa+s*ca]},34,3);b.add(g,0,0,0,MT.rib,CU,0,0,0,0)}}
  b=mk('jacket');rr(b,shell([...ys.filter(p=>p[1]<=1.19).map(([r,y])=>[r+gapB(y),y])],OUT.concat([[.4,1.172],[.4,1.19]])),MT.black,BK,0,180);
  rr(b,shell(ys.filter(p=>p[1]>1.18).map(([r,y])=>[r+gapB(y),y]),[[.4,1.19],[.4,1.2],[.372,1.205],[.368,1.26],[.36,1.275],[.235,1.497],[.225,1.52]].concat([[.215,1.57],[.18,1.63],[.168,1.68],[.176,1.725],[.196,1.765],[.2,1.81],[.206,1.85],[.206,1.95],[.215,2.0],[.215,2.015]])),MT.frost,BK,0,160);
  rr(b,[[rIn(0)+.001,-.012],[.659,-.012],[.659,.012],[rIn(0)+.02,.012]],MT.black,BK,0,180);
  tor(b,.405,1.235,.037,MT.black,BK);tor(b,.262,1.537,.049,MT.frost,BK);tor(b,.207,1.775,.024,MT.black,BK);tor(b,.222,1.985,.038,MT.black,BK);
  /* injector: two plates and coaxial tubes */
  b=mk('inject');const holes=[];for(const[R_,n]of[[0,1],[.034,6],[.066,12],[.099,18],[.132,24],[.158,30]])for(let i=0;i<n;i++)holes.push([R_*Math.cos(i/n*6.283+R_*9),R_*Math.sin(i/n*6.283+R_*9)]);
  rr(b,[[.0005,2.016],[.171,2.016],[.171,2.034],[.0005,2.034]],MT.copper,CU,0,72);rr(b,[[.0005,2.122],[.171,2.122],[.171,2.142],[.0005,2.142]],MT.steel,RO,0,72);for(const[x,z]of holes)b.add(rev([[.0045,2.0],[.0078,2.0],[.0078,2.15],[.0045,2.15]],12),x,0,z,MT.steel,ST,0,0,0,0);
  /* the black plate that joins both power heads and carries hot gas between them */
  b=mk('plate');const gp=.3;rr(b,[[.173,2.018],[.298,2.018],[.305,2.035],[.305,2.075],[.292,2.08],[.292,2.09],[.305,2.095],[.305,2.13],[.298,2.146],[.173,2.146]],MT.black,BK,0,120,gp,6.2832-gp);
  rr(b,[[.118,2.018],[.196,2.018],[.202,2.035],[.202,2.13],[.196,2.146],[.118,2.146]],MT.black,BK,.5,80,Math.PI+gp*1.5,3*Math.PI-gp*1.5);
  b.at(0,0,0);for(const[y,h]of[[2.029,.024],[2.135,.024]])b.box(.19,h,.2,.335,y,0,MT.black,BK,0,0,0,0);for(const s of[-1,1])b.box(.19,.13,.045,.335,2.082,s*.082,MT.black,BK);
  bolts(b,.272,2.165,44,.042,.0095);bolts(b,.176,2.16,24,.03,.0075,.5);
  /* oxygen power head */
  b=mk('ohouse');const bore=[[.105,3.03],[.105,2.8],[.12,2.775],[.176,2.725],[.19,2.68],[.186,2.62],[.17,2.585],[.153,2.55],[.15,2.4],[.143,2.355],[.143,2.25],[.158,2.215],[.17,2.18],[.17,2.148]];
  rr(b,shell(bore,[[.13,3.03],[.13,2.835],[.152,2.83],[.152,2.795],[.224,2.79],[.23,2.78],[.23,2.735],[.222,2.725],[.226,2.7],[.232,2.64],[.228,2.55],[.205,2.46],[.18,2.38],[.172,2.31],[.18,2.255],[.2,2.23],[.245,2.215],[.25,2.2],[.25,2.15],[.25,2.148]]),MT.cast,BR,0,120);
  rr(b,[[.036,2.545],[.133,2.545],[.133,2.562],[.12,2.575],[.036,2.575]],MT.steel,RO,0,80);rr(b,[[.131,2.98],[.14,2.98],[.14,3.03],[.131,3.03]],MT.steel,ST,0,80);rr(b,[[.1305,2.84],[.138,2.84],[.138,2.97],[.1305,2.97]],MT.steel,ST,0,80);
  bolts(b,.192,2.8,30,.05,.008);bolts(b,.226,2.222,36,.03,.007);for(let i=0;i<9;i++){const a=i/9*6.283+.2;b.at(Math.cos(a)*.228,2.63,Math.sin(a)*.228,-a);b.cyl(.036,.038,.018,.005,0,0,MT.black,[.03,.03,.032],28,0,0,Math.PI/2);b.cyl(.02,.02,.012,.018,0,0,MT.black,[.03,.03,.032],20,0,0,Math.PI/2);for(let k=0;k<8;k++)b.cyl(.0045,.0045,.01,.017,Math.cos(k*.785)*.029,Math.sin(k*.785)*.029,MT.steel,ST,6,0,0,Math.PI/2)}b.at(0,0,0);
  b=mk('stat');for(let i=0;i<38;i++){const a=i/38*6.283,g=surf((u,v)=>{const y=2.338+.03*u,r=mix(.1,.143,v),t=a+.12*u*u;return[r*Math.cos(t),y,r*Math.sin(t)]},3,1);b.add(g,0,0,0,MT.rotor,RO,0,0,0,0)}
  /* spinning oxygen shaft: screw-shaped inducer, impeller, turbine */
  const inducer=(b,y0,y1,rh,rt_,n,x=0,tw=3.9)=>{for(let i=0;i<n;i++){const a=i/n*6.283;for(const s of[0,.0022])b.add(surf((u,v)=>{const t=a+tw*u,r=mix(rh,rt_*(.8+.2*Math.min(1,u*4)),v);return[r*Math.cos(t),y1-(y1-y0)*u-s,r*Math.sin(t)]},30,3),x,0,0,MT.rotor,RO,0,0,0,0)}};
  const impeller=(b,yb,yt,rh,re,n,x=0)=>{b.add(rev([[rh*.5,yb-.012],[re,yb-.012],[re,yb],[re*.7,yb+.006],[mix(rh,re,.35),yb+(yt-yb)*.3],[rh*1.25,yt-.01],[rh,yt],[rh*.5,yt]],90),x,0,0,MT.rotor,RO,0,0,0,0);for(let i=0;i<n;i++){const a=i/n*6.283,hf=i&1?.38:0;b.add(surf((u,v)=>{const w=mix(hf,1,u),r=mix(rh*1.1,re,w**1.2),t=a-1.35*w**1.15,yh=yb+(yt-yb)*.92*(1-w)**2.1,h=mix((yt-yb)*.42,.016,w**.7);return[r*Math.cos(t),yh+h*v,r*Math.sin(t)]},16,2),x,0,0,MT.rotor,RO,0,0,0,0)}};
  const turbine=(b,y,rd,rt_,n,x=0)=>{b.add(rev([[.01,y-.012],[rd*.5,y-.012],[rd*.6,y-.007],[rd,y-.014],[rd,y+.014],[rd*.6,y+.007],[rd*.5,y+.012],[.01,y+.012]],80),x,0,0,MT.rotor,RO,0,0,0,0);for(let i=0;i<n;i++){const a=i/n*6.283;b.add(surf((u,v)=>{const s=u*2-1,t=a+(.115*(1-s*s)-.02*s)*(.1/rd)*.9,r=mix(rd,rt_,v);return[r*Math.cos(t),y+.0145*s,r*Math.sin(t)]},6,1),x,0,0,MT.rotor,RO,0,0,0,0)}};
  b=mk('orot');b.cyl(.026,.026,.62,0,2.56,0,MT.rotor,RO,32);b.ball(.034,0,2.945,0,MT.rotor,RO,28,1.7);rr(b,[[.0005,2.74],[.05,2.74],[.036,2.93],[.0005,2.93]],MT.rotor,RO,0,40);inducer(b,2.79,2.9,.034,.1,3);impeller(b,2.622,2.735,.046,.168,14);turbine(b,2.297,.1,.14,56);
  /* methane power head */
  b=mk('fhouse');rr(b,shell([[.066,2.52],[.066,2.38],[.09,2.36],[.112,2.33],[.115,2.29],[.112,2.215],[.1,2.19],[.075,2.17],[.075,2.158],[.105,2.156],[.105,2.148]],[[.085,2.52],[.085,2.42],[.1,2.415],[.1,2.4],[.15,2.395],[.158,2.38],[.158,2.345],[.15,2.335],[.156,2.29],[.156,2.21],[.165,2.19],[.165,2.148]]),MT.cast,BR,.5,90);
  rr(b,[[.0855,2.43],[.094,2.43],[.094,2.52],[.0855,2.52]],MT.steel,ST,.5,60);bolts(b,.132,2.402,20,.034,.007,.5);
  rr(b,shell([[.058,1.66],[.062,1.7],[.066,1.76],[.066,1.93],[.092,1.965],[.094,2.018]],[[.092,1.66],[.1,1.7],[.104,1.74],[.093,1.785],[.1,1.82],[.112,1.855],[.1,1.9],[.096,1.925],[.112,1.965],[.124,2.0],[.124,2.018]]),MT.black,BK,.5,80);
  b.at(.655,2.29,0);{const f=hose(PIPE_A,.062,70,26);b.at(0,0,0);for(const g of f)b.add(g,0,0,0,MT.frost,BK,0,0,0,0);const e=PIPE_A.getPointAt(0),t=PIPE_A.getTangentAt(.0),q=new THREE.Quaternion().setFromUnitVectors(V3(0,1,0),t);for(const[r,h,o]of[[.088,.026,.0],[.08,.02,.03]]){const g=new THREE.CylinderGeometry(r,r,h,40);g.applyQuaternion(q);g.su=[1,1];b.add(g,e.x+t.x*o,e.y+t.y*o,e.z+t.z*o,o?MT.black:MT.steel,o?BK:ST,0,0,0,0)}for(let i=0;i<14;i++){const a=i/14*6.283,v=V3(Math.cos(a)*.077,.02,Math.sin(a)*.077).applyQuaternion(q),g=new THREE.CylinderGeometry(.006,.006,.03,6);g.applyQuaternion(q);g.su=[1,1];b.add(g,e.x+v.x,e.y+v.y,e.z+v.z,MT.steel,ST)}}
  for(const g of hose(PIPE_B,.09,40,26))b.add(g,0,0,0,MT.black,BK,0,0,0,0);for(const g of hose(PIPE_L,.0135,60,12))b.add(g,0,0,0,MT.black,BK,0,0,0,0);for(const g of hose(PIPE_T,.016,60,12))b.add(g,0,0,0,MT.steel,ST,0,0,0,0);
  for(const p of[[[.12,2.7,.19],[.16,2.76,.22],[.26,2.74,.2],[.3,2.6,.17],[.3,2.45,.15]],[[.17,2.66,.16],[.24,2.7,.16],[.3,2.62,.12],[.36,2.5,.1],[.4,2.42,.08]],[[.1,2.25,.24],[.2,2.27,.27],[.27,2.32,.24]]])for(const g of hose(curve(p),.013,30,12))b.add(g,0,0,0,MT.steel,ST,0,0,0,0);
  /* silver valve block between the two heads */
  for(const[x,y,z,w,h,d]of[[.27,2.4,.14,.13,.12,.11],[.25,2.3,.17,.1,.1,.12],[.34,2.33,.17,.1,.09,.1],[.3,2.24,.17,.14,.05,.1]])b.box(w,h,d,x,y,z,MT.steel,ST,0,0,0,0);for(const[x,y,z,r]of[[.33,2.33,.225,.042],[.255,2.41,.2,.03],[.24,2.3,.235,.03]]){b.cyl(r,r,.02,x,y,z,MT.steel,ST,28,Math.PI/2);for(let k=0;k<8;k++)b.cyl(.0045,.0045,.012,x+Math.cos(k*.785)*r*.76,y+Math.sin(k*.785)*r*.76,z+.014,MT.steel,ST,6,Math.PI/2)}
  b=mk('frot');b.cyl(.019,.019,.46,.5,2.21,0,MT.rotor,RO,28);b.ball(.024,.5,2.44,0,MT.rotor,RO,24,1.7);inducer(b,2.35,2.42,.024,.062,3,.5);impeller(b,2.262,2.335,.032,.105,12,.5);impeller(b,2.205,2.25,.032,.1,12,.5);turbine(b,1.99,.062,.09,44,.5);
  return G}
/* ---------- the test stand around it, copied from the reference photo ---------- */
const EY=3.0;
function stand(){const b=new Build(),K=[.03,.03,.032],GR=[.24,.23,.21],WH=[.62,.63,.63];b.at(0,0,0);
  b.box(15,.45,.7,-1,2.86,-2.6,M.conc,[.36,.22,.16]);b.box(15,3,.4,-1,1.3,-2.75,M.conc,[.3,.19,.14]);b.box(15,.12,3.2,-1,3.04,-4.2,M.conc,GR);for(let i=-3;i<=2;i++)for(let j=0;j<4;j++)b.box(3.96,.1,2.96,i*4,.0,-1.02+j*3,M.conc,[.27,.24,.21]);
  for(let i=-7;i<=6;i++)b.box(.07,1.15,.07,i*1.05-.4,3.65,-2.45,M.paint,K);for(const y of[3.62,4.2])b.box(15,.06,.05,-1,y,-2.45,M.paint,K);
  b.box(.3,7,.34,2.25,5.2,-1.5,M.paint,K);b.rod([.75,5.45,-.7],[2.7,2.6,-1.2],.13,M.paint,K,4);b.box(8,.5,1.8,0,6.55,-.5,M.paint,K);b.box(8,.14,2.4,0,6.24,-.5,M.paint,[.2,.2,.2]);
  for(const s of[-1,1]){b.rod([s*.19,EY+2.42,-.16],[s*.62,6.25,-.55],.045,M.paint,K,12);b.rod([s*.19,EY+2.42,-.16],[s*.32,EY+2.85,-.29],.028,MT.steel,[.6,.6,.6],12)}b.cyl(.15,.15,.55,0,EY+3.15,0,MT.steel,[.6,.6,.61],36);b.cyl(.1,.1,1.1,.5,EY+3.0,0,MT.steel,[.6,.6,.61],30);
  /* water tower and sheds in the field */
  b.at(-26,3,-95);for(let k=0;k<4;k++){const a=k*1.571+.7;b.rod([Math.cos(a)*3,0,Math.sin(a)*3],[Math.cos(a)*2,17,Math.sin(a)*2],.18,M.paint,WH,8)}b.cyl(.5,.5,17,0,8.5,0,M.paint,WH,14);b.ball(3.4,0,19,0,M.paint,WH,30,.85);b.cyl(3.42,3.42,.4,0,18.8,0,M.paint,[.3,.36,.45],30);
  b.at(0,3,0);for(const[x,z,r,h]of[[-14,-90,2.4,3],[-8,-92,2.4,3],[24,-120,3.4,4]])b.cyl(r,r,h,x,h/2,z,M.paint,WH,30);b.box(26,5,9,40,2.5,-130,M.paint,WH);b.box(14,4,8,-52,2,-140,M.paint,WH);for(let i=0;i<14;i++){b.rod([-90+i*15,0,-150],[-90+i*15,9,-150],.12,M.wood,[.2,.14,.1],5);b.rod([-90+i*15-1.2,8.2,-150],[-90+i*15+1.2,8.2,-150],.08,M.wood,[.2,.14,.1],4)}
  return b}
