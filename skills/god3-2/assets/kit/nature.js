/* god3.2 nature kit: movement that obeys the nature of ANY world. Plain numbers, no library. Metres, seconds, radians.
   Everything depends only on time t, so frames can be drawn in any order and by several workers.
   const N = on('moon')          all functions with the gravity and air of that world; on({g:12,air:3}) for any other one
   N.fall(t,h,{end})             height left after t seconds. end = last speed on EARTH (person 55, big raindrop 9, leaf 1.5); it is converted to the world; ignored without air
   N.throwAt(t,p,v)              place of a thrown thing        N.bounce(t,h,e)  height of a bouncing thing, e 0.3 to 0.9
   N.swing(t,L,a,damp)           angle of a hanging thing; without weight it keeps its angle
   N.gait(leg,speed)             stride, rate, duty for this size, speed and gravity
   N.legs(t,{kind,leg,speed,start}) feet that never slide: [{x,lift,down}], x along the path; kinds walk2 run2 walk4 trot pace gallop insect
   N.wind([x,y,z],t,{speed,gust,dir,size,seed})   strength at a place, 0 without air; gusts travel with the wind, one call for hair, cloth, grass, smoke
   N.push(speed)                 how hard this wind pushes, compared with the same wind on Earth
   curve(P,u)                    value through key numbers, same as scene.py frames
   settle(t,hz,damp)             0 to 1 with overshoot, for springs and stops
   follow(f,t,hz,damp)           hair, cloth, cargo, belly: lags behind f(t) and swings past it
   breath(t,{rate,seed})  0 out to 1 in     blink(t,{rate,seed})  0 open to 1 closed     pulse(t,bpm)  0 to 1
   moments(pixels)               how many moments to average for blur */
export const WORLDS={earth:[9.81,1.225],underwater:[9.81,1025],moon:[1.62,0],mercury:[3.7,0],venus:[8.87,65],mars:[3.73,.016],phobos:[.0057,0],ceres:[.28,0],asteroid:[.00006,0],jupiter:[25.92,.16],io:[1.8,0],europa:[1.31,0],ganymede:[1.43,0],callisto:[1.24,0],saturn:[11.19,.19],titan:[1.35,5.4],enceladus:[.113,0],uranus:[9.01,.42],neptune:[11.27,.45],triton:[.78,0],pluto:[.62,0],orbit:[0,0],spacestation:[0,1.2],space:[0,0]};
const fr=x=>x-Math.floor(x),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=x=>{x=cl(x);return x*x*(3-2*x)};
const rnd=(i,s=0)=>fr(Math.sin(i*127.1+s*311.7+1.7)*43758.5453);
export function curve(P,u){const n=P.length-1,d=[];for(let i=0;i<n;i++)d.push(P[i+1]-P[i]);const m=[d[0]];for(let i=1;i<n;i++)m.push(d[i-1]*d[i]<=0?0:2*d[i-1]*d[i]/(d[i-1]+d[i]));m.push(d[n-1]);
 const x=cl(u)*n,i=Math.min(Math.floor(x),n-1),t=x-i;return P[i]*(1+2*t)*(1-t)**2+m[i]*t*(1-t)**2+P[i+1]*t*t*(3-2*t)+m[i+1]*t*t*(t-1)}
export function settle(t,hz=2,damp=.3){if(t<=0)return 0;const w=2*Math.PI*hz,q=w*Math.sqrt(1-damp*damp);return 1-Math.exp(-damp*w*t)*(Math.cos(q*t)+damp*w/q*Math.sin(q*t))}
export function follow(f,t,hz=2,damp=.35){const w=2*Math.PI*hz,T=Math.min(4,3.5/(damp*w)),n=Math.ceil(T*hz*40),h=T/n;let x=f(t-T),v=0;for(let i=1;i<=n;i++){v+=(w*w*(f(t-T+i*h)-x)-2*damp*w*v)*h;x+=v*h}return x}
export function breath(t,o={}){const r=(o.rate??15)/60,s=o.seed??0,p=fr(t*r+rnd(1,s)+.06*Math.sin(t*.37+s)+.03*Math.sin(t*.83+2*s));return p<.4?ss(p/.4):p<.9?1-ss((p-.4)/.5):0}
export function blink(t,o={}){const T=60/(o.rate??15),s=o.seed??0,i=Math.floor(t/T),a=t-(i+.1+.7*rnd(i,s))*T;return a<0?0:a<.08?ss(a/.08):a<.12?1:a<.28?1-ss((a-.12)/.16):0}
export const pulse=(t,bpm=70)=>{const p=fr(t*bpm/60);return Math.exp(-(((p-.12)/.06)**2))+.35*Math.exp(-(((p-.38)/.08)**2))};
export const moments=px=>px<4?1:Math.max(3,Math.min(24,Math.ceil(px/4)));
const n1=(x,s)=>{const i=Math.floor(x),f=x-i;return rnd(i,s)*(1-ss(f))+rnd(i+1,s)*ss(f)};
const PH={walk2:[0,.5],run2:[0,.5],walk4:[0,.25,.5,.75],trot:[0,.5,.5,0],pace:[0,0,.5,.5],gallop:[0,.55,.12,.68],insect:[0,.5,0,.5,0,.5]};  // walk4 to gallop: left hind, left fore, right hind, right fore
export function on(world='earth'){
 const W=typeof world==='string'?WORLDS[world]:[world.g,world.air??0];if(!W)throw new Error('unknown world '+world+': use one of '+Object.keys(WORLDS)+' or {g,air}');
 const G=W[0],R=W[1],AIR=R>=.005,HEAVY=G>=.05;
 const fall=(t,h,o={})=>{if(t<=0||G<=0)return h;if(!o.end||!AIR)return Math.max(0,h-G*t*t/2);const e=o.end*Math.sqrt(G/9.81*1.225/R),q=G*t/e;return Math.max(0,h-e*e/G*(q>300?q-Math.LN2:Math.log(Math.cosh(q))))};
 const throwAt=(t,p,v)=>[p[0]+v[0]*t,p[1]+v[1]*t-G*t*t/2,p[2]+v[2]*t];
 const bounce=(t,h,e=.6)=>{if(!HEAVY)return h;let T=Math.sqrt(2*h/G);if(t<T)return h-G*t*t/2;t-=T;let v=e*G*T;for(let i=0;i<60;i++){T=2*v/G;if(T<.004)return 0;if(t<T)return v*t-G*t*t/2;t-=T;v*=e}return 0};
 const swing=(t,L,a,damp=.02)=>{if(!HEAVY)return a;const w=Math.sqrt(G/L),d=AIR?damp:damp*.3;return a*Math.exp(-d*w*t)*Math.cos(w*Math.sqrt(1-d*d)*t)};
 const wind=(p,t,o={})=>{if(!AIR)return 0;const v=o.speed??4,d=o.dir??[1,0,0],L=o.size??12,s=o.seed??0,a=p[0]*d[0]+p[1]*d[1]+p[2]*d[2]-v*t,b=p[0]*d[2]-p[2]*d[0],h=Math.max(.05,p[1]);
  const g=n1(a/L+.35*n1(b/L,s+3),s)*.65+n1(a/L*3.1+b/L,s+1)*.25+n1(a/L*8.3,s+2)*.1;return v*Math.min(1.5,(h/10)**.16)*(1+(o.gust??.5)*2*(g-.5))};
 const gait=(leg,speed)=>{if(!HEAVY)throw new Error('no walking without weight: let the body float and pull itself along');const F=speed*speed/G/leg,S=2.3*leg*F**.3;return{froude:F,stride:S,rate:speed/S,duty:cl(.65-.1*F,.25,.65),run:F>=.5}};
 const legs=(t,o)=>{const g=gait(o.leg,o.speed),k=o.kind??(g.run?'run2':'walk2'),D={walk2:Math.max(.55,g.duty),run2:Math.min(.45,g.duty),walk4:.65,trot:.45,pace:.5,gallop:.25,insect:.55}[k];
  return PH[k].map(f=>{const c=t*g.rate+f,i=Math.floor(c),p=c-i,at=n=>(o.start??0)+(n-f)*g.stride+g.stride*D/2;if(p<D)return{x:at(i),lift:0,down:true};const q=(p-D)/(1-D);return{x:at(i)+g.stride*ss(q),lift:(o.lift??.12*o.leg)*Math.sin(Math.PI*q)**1.3*(1-.35*q),down:false}})};
 return{g:G,density:R,air:AIR,weight:HEAVY,fall,throwAt,bounce,swing,wind,push:()=>R/1.225,gait,legs}}
export const {fall,throwAt,bounce,swing,wind,gait,legs}=on('earth');   // short form for scenes on Earth only
