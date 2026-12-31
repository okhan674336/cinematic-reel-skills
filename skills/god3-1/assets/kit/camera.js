/* god3.1 camera kit. Pure maths, no library, same answer for the same time, so frames can be drawn in any order.
   Every move is a function k(0..1) -> {p:[x,y,z], t:[x,y,z], fov, roll}.  p camera, t point looked at, fov vertical degrees, roll degrees.
   In a reel project: put this file's text before film.js, then in a shot:  go(k,s,t){ use(CAM.dive({...})(k)) }
   Camera transitions: CAM.journey([keys])(seconds). A finished one is in example-journey/
   const use = c => cm(c.p, c.t, c.fov, CAM.up(c));     // cm() is the project's own camera function
   Test: node camera.js test */
const CAM = (() => {
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x, mx=(a,b,k)=>a+(b-a)*k, add=(a,b,s=1)=>a.map((v,i)=>v+b[i]*s), sub=(a,b)=>a.map((v,i)=>v-b[i]),
 dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2], len=a=>Math.hypot(...a), nrm=a=>{const l=len(a)||1;return a.map(v=>v/l)}, mul=(a,s)=>a.map(v=>v*s),
 crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], L3=(a,b,k)=>a.map((v,i)=>mx(v,b[i],k)), D=Math.PI/180;

/* ---- speed curves. flow(a,b): a = speed at the first frame, b = speed at the last, 1 = average. ---- */
const flow=(a=1,b=1)=>k=>{k=cl(k);const q=k*k,c=q*k;return (c-2*q+k)*a+(-2*c+3*q)+(c-q)*b};
const E={ settle:flow(0,0), carry:flow(1,1), in_hot:flow(2,.25), out_hot:flow(.35,2.4), hang:flow(1.6,1.6), swell:flow(.6,.6),
 breath:k=>{k=cl(k);return k<.42?flow(1.9,.12)(k/.42)*.46:k<.6?.46+(k-.42)*.12:.4816+flow(.12*.4/.5184,2.3)((k-.6)/.4)*.5184},   // rush, hang, rush
 snap:k=>{k=cl(k);const e=1-Math.pow(1-k,5);return e+Math.sin(k*Math.PI*3)*.035*(1-k)*(1-k)} };                       // fast hit with a tiny overshoot

/* ---- time. ramp(): real seconds -> scene seconds. keys [[screen second, speed],...]; speed changes smoothly. Use for machine AND camera. ---- */
const ramp=keys=>{const T=[],S=[];let s=0,p=null;const v=t=>{let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const [a,x]=keys[i],[b,y]=keys[Math.min(i+1,keys.length-1)];const k=b>a?cl((t-a)/(b-a)):1;return x*Math.pow(y/x,k*k*(3-2*k))};
 const e=keys[keys.length-1][0]+20;for(let t=0;t<=e;t+=1/240){const q=v(t);if(p!=null)s+=(p+q)/480;T.push(t);S.push(s);p=q}
 return t=>{const x=cl(t,0,e)*240,i=Math.min(S.length-2,Math.floor(x));return mx(S[i],S[i+1],x-i)}};

/* ---- path through points at even speed ---- */
const path=P=>{const Q=[add(P[0],sub(P[0],P[1])),...P,add(P[P.length-1],sub(P[P.length-1],P[P.length-2]))],
 at=u=>{const n=P.length-1,i=Math.min(n-1,Math.floor(cl(u)*n)),k=cl(u)*n-i,[a,b,c,d]=Q.slice(i,i+4),q=k*k,r=q*k;return b.map((_,j)=>.5*((2*b[j])+(-a[j]+c[j])*k+(2*a[j]-5*b[j]+4*c[j]-d[j])*q+(-a[j]+3*b[j]-3*c[j]+d[j])*r))};
 const N=400,A=[0];let l=at(0);for(let i=1;i<=N;i++){const c=at(i/N);A.push(A[i-1]+len(sub(c,l)));l=c}
 return s=>{const w=cl(s)*A[N];let a=0,b=N;while(b-a>1){const m=(a+b)>>1;A[m]<w?a=m:b=m}return at((a+(w-A[a])/((A[b]-A[a])||1))/N)}};
const polar=(c,r,az,h)=>[c[0]+r*Math.sin(az*D),c[1]+h,c[2]+r*Math.cos(az*D)];

/* ---- moves ---- */
const M={
 // straight move with chosen speed curve
 glide:o=>k=>{const e=(o.ease||E.carry)(k);return{p:L3(o.from,o.to,e),t:L3(o.look,o.look2||o.look,e),fov:mx(o.fov||38,o.fov2||o.fov||38,e),roll:0}},
 // dive: distance shrinks by an equal share each moment, so the zoom feels steady from a kilometre to a millimetre
 dive:o=>k=>{const e=(o.ease||E.carry)(k),d=o.near*Math.pow(o.far/o.near,1-e),n=nrm(o.dir),az=(o.turn||0)*D*(1-e),c=Math.cos(az),s=Math.sin(az),v=[n[0]*c+n[2]*s,n[1],-n[0]*s+n[2]*c];return{p:add(o.at,v,d),t:o.at,fov:o.fov||36,roll:(o.roll||0)*(1-e)}},
 orbit:o=>k=>{const e=(o.ease||E.carry)(k);return{p:polar(o.at,mx(o.r,o.r2||o.r,e),mx(o.az,o.az2,e),mx(o.h,o.h2??o.h,e)),t:o.look||o.at,fov:mx(o.fov||38,o.fov2||o.fov||38,e),roll:o.roll||0}},
 // dollyzoom: subject keeps its size while the world stretches
 dollyzoom:o=>k=>{const e=(o.ease||E.swell)(k),n=nrm(sub(o.from,o.at)),d=mx(len(sub(o.from,o.at)),o.dist2,e);return{p:add(o.at,n,d),t:o.at,fov:2*Math.atan(o.height/2/d)/D,roll:0}},
 // chase: camera follows a moving thing a little late, as a heavy real rig does. subject(t) -> [x,y,z], t in seconds
 chase:o=>t=>{let a=[0,0,0],w=0;for(let i=0;i<24;i++){const u=i/23*4*o.lag,q=u*Math.exp(-u/o.lag);a=add(a,o.subject(t-u),q);w+=q}a=mul(a,1/w);const s=o.subject(t),v=nrm(sub(o.subject(t+.05),o.subject(t-.05)));return{p:add(a,o.offset),t:add(s,v,o.lead||0),fov:o.fov||40,roll:0}},
 // thread: through a gap, along a pipe, between gears. Looks ahead and leans into curves
 thread:o=>{const f=path(o.points);return k=>{const e=(o.ease||E.carry)(k),h=o.ahead||.06,p=f(e),q=e+h<=1?f(e+h):add(f(1),nrm(sub(f(1),f(.98))),(e+h-1)*8+1e-3),a=nrm(sub(f(cl(e+.03)),f(cl(e-.01)))),b=nrm(sub(f(cl(e+.08)),f(cl(e+.04)))),y=crs(a,b)[1];return{p,t:q,fov:o.fov||58,roll:cl(-y*(o.lean??60),-22,22)}}},
 // freeze: time stops, the camera does not. Hold the scene's own clock while this runs
 freeze:o=>k=>M.orbit({...o,ease:o.ease||E.breath})(k),
 // reveal: something near hides the view, then slides away
 reveal:o=>k=>{const e=(o.ease||E.in_hot)(k);return{p:L3(o.behind,o.clear,e),t:L3(o.look0||o.look,o.look,flow(0,0)(cl(k*1.25))),fov:o.fov||36,roll:0}},
 // whip: leave one subject, land on another. Put the cut at k = .5, or keep it as one shot
 whip:o=>k=>{const e=k<.5?.5*flow(.1,2.9)(k*2):.5+.5*flow(2.9,.1)(k*2-1),a=sub(o.look,o.p),b=sub(o.look2,o.p),d=nrm(L3(nrm(a),nrm(b),e));return{p:o.p,t:add(o.p,d,mx(len(a),len(b),e)),fov:(o.fov||36)*(1+.12*Math.sin(Math.PI*k)),roll:(o.lean||0)*Math.sin(Math.PI*k)}},
};

/* ---- helpers that make cuts feel like one movement ---- */
const basis=c=>{const f=nrm(sub(c.t,c.p));let r=crs(f,Math.abs(f[1])>.999?[0,0,1]:[0,1,0]);r=nrm(r);const u=crs(r,f),a=(c.roll||0)*D;return{f,r:add(mul(r,Math.cos(a)),u,Math.sin(a)),u:add(mul(u,Math.cos(a)),r,-Math.sin(a))}};
const up=c=>basis(c).u;
// where a point lands: x 0..1 from left, y 0..1 from top, z distance
const see=(c,q,asp=9/16)=>{const b=basis(c),d=sub(q,c.p),z=dot(d,b.f),h=Math.tan(c.fov*D/2);return{x:.5+dot(d,b.r)/z/(h*asp)/2,y:.5-dot(d,b.u)/z/h/2,z}};
// frame(): turn the camera until point q sits at (x,y) of the picture. Next subject where the eye already is
const frame=(c,q,x=.5,y=.42,asp=9/16)=>{let o={...c};for(let i=0;i<14;i++){const s=see(o,q,asp),b=basis(o),h=Math.tan(o.fov*D/2),L=len(sub(o.t,o.p));const d=add(add(b.f,b.r,(s.x-x)*2*h*asp),b.u,-(s.y-y)*2*h);o={...o,t:add(o.p,nrm(d),L)}}return o};
// speed(): how fast the point crosses the picture, in picture widths and heights a second, and how fast it grows (1 = doubles in e-fold second)
const speed=(move,k,sec,q,asp=9/16)=>{const h=.004,a=see(move(k-h),q,asp),b=see(move(k+h),q,asp),dt=2*h*sec;return{x:(b.x-a.x)/dt,y:(b.y-a.y)/dt,grow:Math.log(a.z/b.z)/dt}};
// carry(): the new shot starts with the old shot's screen movement and lets it die in about tau seconds.
const carry=(move,sec,v,q,tau=.22,asp=9/16)=>k=>{const c=move(k),s=k*sec,w=tau*Math.exp(-s/tau),b=basis(c),z=Math.max(.01,dot(sub(q,c.p),b.f)),h=Math.tan(c.fov*D/2),
  off=add(mul(b.r,v.x*w*2*h*asp*z),b.u,-v.y*w*2*h*z),g=z*(1-Math.exp(-(v.grow||0)*w)) ;const p=add(add(c.p,off),b.f,-g);return{...c,p,t:add(c.t,off)}};
// hand(): a calm human hand. amount 1 is gentle. Fades out at both ends so loops still join
const hand=(c,t,amount=1,k=.5)=>{const a=amount*Math.min(1,k*8,(1-k)*8),b=basis(c),L=len(sub(c.t,c.p)),n=(f,g,h)=>Math.sin(t*f+h)*.6+Math.sin(t*g+h*2.7)*.4;return{...c,t:add(add(c.t,b.r,L*.0032*a*n(1.7,3.1,0)),b.u,L*.0028*a*n(1.3,2.9,4)),roll:(c.roll||0)+.18*a*n(.9,2.2,8)}};
// hit(): one knock that dies. s = seconds since the hit
const hit=(c,s,power=1)=>{if(s<0||s>.7)return c;const a=power*Math.exp(-s*7),b=basis(c),L=len(sub(c.t,c.p));return{...c,t:add(add(c.t,b.u,L*.022*a*Math.cos(s*52)),b.r,L*.010*a*Math.sin(s*61)),roll:(c.roll||0)+.7*a*Math.sin(s*47)}};
/* ---- journey(): one camera, no cut. keys: {t seconds, p, l, f, r, yaw}. p = camera place, l = point looked at, f = lens angle, r = lean in degrees.
   p and l may be functions, so a key can be tied to something that moves: {t:1.2, p:()=>onJet(3.5,1.4,0), l:()=>onJet(4.2,1,.3), f:55}.
   Speed never jumps and never overshoots a key. The turn takes the short way round; put a key side-on in a 180 degree flip. ---- */
const smooth=(T,Y,t)=>{const n=T.length;if(n<2||t<=T[0])return Y[0];if(t>=T[n-1])return Y[n-1];let i=0;while(t>T[i+1])i++;const h=k=>T[k+1]-T[k],d=k=>(Y[k+1]-Y[k])/h(k),m=k=>{if(k===0)return d(0);if(k===n-1)return d(n-2);const a=d(k-1),b=d(k);if(a*b<=0)return 0;const u=2*h(k)+h(k-1),v=h(k)+2*h(k-1);return(u+v)/(u/a+v/b)};const H=h(i),x=(t-T[i])/H,q=x*x,c=q*x;return(2*c-3*q+1)*Y[i]+(c-2*q+x)*H*m(i)+(-2*c+3*q)*Y[i+1]+(c-q)*H*m(i+1)};
const val=v=>typeof v==='function'?v():v;
const journey=K=>t=>{const T=K.map(k=>k.t),P=K.map(k=>val(k.p)),Q=K.map(k=>val(k.l)),A=[],B=[];let y0=null;K.forEach((k,i)=>{const d=nrm(sub(Q[i],P[i]));let y=k.yaw??Math.atan2(d[0],d[2]);if(k.yaw==null&&y0!=null&&Math.hypot(d[0],d[2])<.03)y=y0;if(y0!=null){while(y-y0>Math.PI)y-=2*Math.PI;while(y-y0<-Math.PI)y+=2*Math.PI}y0=y;A.push(y);B.push(Math.asin(cl(d[1],-.9995,.9995)))});
 const p=[0,1,2].map(j=>smooth(T,P.map(v=>v[j]),t)),y=smooth(T,A,t),e=smooth(T,B,t),z=smooth(T,K.map((k,i)=>len(sub(Q[i],P[i]))),t),F=[Math.sin(y)*Math.cos(e),Math.sin(e),Math.cos(y)*Math.cos(e)];return{p,t:add(p,F,Math.max(.02,z)),fov:smooth(T,K.map(k=>k.f||45),t),roll:smooth(T,K.map(k=>k.r||0),t),yaw:y}};
// up vector of a journey, safe when looking straight down
const upJ=c=>{const d=nrm(sub(c.t,c.p)),R=[-Math.cos(c.yaw),0,Math.sin(c.yaw)],U=crs(R,d),a=(c.roll||0)*D;return add(mul(U,Math.cos(a)),R,-Math.sin(a))};
// retime(): keep the path, change how long each part lasts. old = key times, dur = new length of each part
const retime=(old,dur)=>{const now=dur.reduce((a,d)=>[...a,a[a.length-1]+d],[0]);return{to:o=>{let i=0;while(i<old.length-2&&o>old[i+1])i++;return now[i]+(o-old[i])/(old[i+1]-old[i])*(now[i+1]-now[i])},from:t=>smooth(now,old,t),end:now[now.length-1]}};
return{E,flow,ramp,journey,upJ,retime,smooth,path,polar,...M,up,see,frame,speed,carry,hand,hit,basis}})();
if(typeof module!=='undefined')module.exports=CAM;
if(typeof process!=='undefined'&&process.argv&&process.argv[2]==='test'){
 const ok=(n,b,x='')=>{console.log((b?'ok   ':'FAIL ')+n+' '+x);if(!b)process.exitCode=1},q=[0,1,0];
 const d=CAM.dive({at:q,dir:[1,.4,1],far:200,near:.2,turn:40}),g=[.1,.5,.9].map(k=>CAM.speed(d,k,2,q).grow);ok('dive grows at an even rate',Math.max(...g)/Math.min(...g)<1.02,g.map(v=>v.toFixed(2)).join(' '));
 const c=CAM.frame({p:[4,2,6],t:[0,0,0],fov:38,roll:7},[.6,1.4,.2],.33,.61),s=CAM.see(c,[.6,1.4,.2]);ok('frame puts the subject at .33 .61',Math.abs(s.x-.33)+Math.abs(s.y-.61)<1e-3,s.x.toFixed(4)+' '+s.y.toFixed(4));
 const A=CAM.glide({from:[-2,1,6],to:[2,1,6],look:[-2,1,0],look2:[2,1,0],ease:CAM.E.out_hot}),v=CAM.speed(A,.99,1.5,q),B0=CAM.glide({from:[1,1.4,3],to:[1,1.4,2.6],look:q,ease:CAM.E.swell}),B=CAM.carry(B0,1.5,v,q),w0=CAM.speed(B0,.01,1.5,q),w=CAM.speed(B,.01,1.5,q),e=CAM.speed(B,.9,1.5,q),e0=CAM.speed(B0,.9,1.5,q);
 ok('carry keeps the direction and most of the speed over the cut',w.x*v.x>0&&Math.abs(w.x/v.x)>.7&&Math.abs(w.x/v.x)<1.4,`before ${v.x.toFixed(2)}, plain cut ${w0.x.toFixed(2)}, carried ${w.x.toFixed(2)}, later ${e.x.toFixed(2)} (plain ${e0.x.toFixed(2)})`);
 const r=CAM.ramp([[0,2],[.8,2],[1,.1],[2,.1],[2.2,3]]);let m=1;for(let t=0;t<4;t+=.01)if(r(t+.01)<r(t))m=0;ok('ramp only runs forward',m,`at 1 s ${r(1).toFixed(2)}, at 2 s ${r(2).toFixed(2)}, at 3 s ${r(3).toFixed(2)}`);
 const z=CAM.dollyzoom({from:[0,1,10],at:q,dist2:2.5,height:3}),h=[0,.5,1].map(k=>{const c=z(k);return CAM.see(c,[0,2.5,0]).y});ok('dollyzoom holds the size',Math.max(...h)-Math.min(...h)<1e-6);
 const T=CAM.thread({points:[[0,0,0],[0,0,-5],[4,1,-9],[4,1,-16]]});let mxs=0,l=T(0).p,st=[];for(let i=1;i<=60;i++){const c=T(i/60);const u=Math.hypot(...c.p.map((v,j)=>v-l[j]));st.push(u);l=c.p;if(!c.p.concat(c.t,[c.roll]).every(Number.isFinite))mxs=9}ok('thread has no jumps',mxs===0&&Math.max(...st)/Math.min(...st)<1.8,`step ${Math.min(...st).toFixed(3)} to ${Math.max(...st).toFixed(3)}`);
 const C=CAM.chase({subject:t=>[20*Math.max(0,t),0,0],lag:.25,offset:[0,2,8],lead:2}),c2=C(2);ok('chase follows late',c2.p[0]<40&&c2.p[0]>25,c2.p[0].toFixed(1)+' m behind point 40');
 {const K=[{t:0,p:[0,1,9],l:[0,1,0],f:50},{t:.5,p:[0,1,7],l:[0,1,0],f:50},{t:.7,p:[0,2.2,0],l:[0,1.5,-6],f:62},{t:.8,p:[.8,1,-3],l:[-2,0,-3],f:62,r:9},{t:.9,p:[1,.4,-3.4],l:[0,.5,0],f:52},{t:1.4,p:[1.4,.4,-3],l:[0,.5,0],f:50}],J=CAM.journey(K);let bad=0,mxv=0,a=J(0);for(let i=1;i<=1400;i++){const b=J(i/1000),v=Math.hypot(...b.p.map((x,j)=>x-a.p[j]))*1000,u=CAM.upJ(b),f=b.t.map((x,j)=>x-b.p[j]);if(![...b.p,...b.t,...u].every(Number.isFinite)||Math.abs(u[0]*f[0]+u[1]*f[1]+u[2]*f[2])>1e-6)bad++;if(v>90)bad++;mxv=Math.max(mxv,v);a=b}const h=J(.25),e=J(.5);ok('journey is smooth and hits its keys',!bad&&Math.abs(e.p[2]-7)<1e-9,`fastest ${mxv.toFixed(0)} m/s`);const R=CAM.retime([0,1,2],[.5,.2]);ok('retime keeps the order',R.to(1)===.5&&Math.abs(R.from(.5)-1)<1e-9&&Math.abs(R.end-.7)<1e-9)}
 for(const[n,f]of Object.entries(CAM.E)){let p=f(0),b=1;for(let i=1;i<=100;i++){const x=f(i/100);if(n!=='snap'&&x<p-1e-6)b=0;p=x}ok('curve '+n,b&&Math.abs(f(0))<1e-9&&Math.abs(f(1)-1)<1e-6)}
}
