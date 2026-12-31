/* ---------- time of day ---------- */
let P=null,cur=null,scene=null,hour=12,expo=1;
function setTime(h){
  hour=h;const p=cur,el=52*Math.sin((h-6)/12*Math.PI)*Math.PI/180,az=(p.az+(18-h)*15)*Math.PI/180,ce=Math.cos(el),deg=el*57.3,[ma,me]=p.moon;
  U.uSun0.value.set(Math.sin(az)*ce,Math.sin(el),-Math.cos(az)*ce);U.uMoon.value.set(Math.sin(ma)*Math.cos(me),Math.sin(me),-Math.cos(ma)*Math.cos(me));
  const night=1-sstep(-9,-3,deg);U.uNight.value=night;U.uMoonI.value=night*.006;U.uMars.value=p.mars?1:0;
  if(deg>-3){U.uSun.value.copy(U.uSun0.value);const f=sstep(-1.5,1.5,deg);if(p.mars){const l=1-sstep(3,24,deg),i=f*mix(11,3.6,l);U.uSunCol.value.set(i*mix(1,.82,l),i*mix(.83,.86,l),i*mix(.66,.95,l))}else{const T=optical(U.uSun0.value);U.uSunCol.value.set(T[0]*f*20,T[1]*f*20,T[2]*f*20)}}
  else{U.uSun.value.copy(U.uMoon.value);const f=night*(p.mars?.05:.24);U.uSunCol.value.set(.62*f,.8*f,1.15*f)}
  const on=1-sstep(-1,9,deg);U.uLampI.value=on;expo=deg>0?mix(.86,.6,sstep(3,26,deg)):mix(.86,p.nightExpo,sstep(0,-9,deg));if(p.mars&&deg>0)expo*=.8;U.uGlow.value=on*1.9/expo;
  const c=(p.city||0)*sstep(3,-6,deg);U.uCity.value.set(c,c*.55,c*.25);mOut.uniforms.wm.value=p.mars?0:sstep(-4,1,deg)*(1-sstep(5,18,deg))*.8;
  pass(skyM,skyRT);pass(shM,shRT);
  /* shadow map, redrawn only when the light moves */
  const F=p.focus,s=p.sm;lcam.left=lcam.bottom=-s;lcam.right=lcam.top=s;lcam.near=10;lcam.far=900;lcam.position.set(F[0],F[1],F[2]).addScaledVector(U.uSun.value,400);lcam.up.set(0,1,.01);lcam.lookAt(F[0],F[1],F[2]);lcam.updateProjectionMatrix();lcam.updateMatrixWorld();U.uSMat.value.multiplyMatrices(lcam.projectionMatrix,lcam.matrixWorldInverse);
  const v=scene.children.map(m=>m.visible);scene.children.forEach(m=>m.visible=!!m.userData.cast);U.uPass.value=2;U.uSM.value=null;R.setRenderTarget(smRT);R.clear();R.render(scene,lcam);U.uSM.value=smRT.depthTexture;U.uPass.value=0;scene.children.forEach((m,i)=>m.visible=v[i]);
}
/* ---------- lens ---------- */
const tex=()=>V(null);
@@POST@@
const mAO=qm(`uniform sampler2D dT;uniform mat4 pI;uniform float pj;uniform vec2 rs;vec3 vp(vec2 u){vec4 q=pI*vec4(vec3(u,texture2D(dT,u).r)*2.-1.,1.);return q.xyz/q.w;}
void main(){vec3 p=vp(vUv);float z=-p.z;if(z>420.){gl_FragColor=vec4(1.);return;}vec3 n=normalize(cross(dFdx(p),dFdy(p)));float R=.9+z*.022,a=fract(sin(dot(gl_FragCoord.xy,vec2(12.99,78.23)))*43758.5)*6.283,s=0.;
 for(int i=0;i<14;i++){float r=(float(i)+.6)/14.,t=a+float(i)*2.4;vec2 o=vec2(cos(t),sin(t))*r*R*pj/z*.5*vec2(rs.y/rs.x,1.);vec3 v=vp(vUv+o)-p;float d=dot(v,v),f=max(R*R-d,0.);s+=f*f*f*max((dot(v,n)-.012-z*.0012)/(d+.012),0.);}
 gl_FragColor=vec4(mix(clamp(1.-s*5.2/(pow(R,5.)*14.),0.,1.),1.,smoothstep(160.,420.,z)));}`,{dT:tex(),pI:V(new THREE.Matrix4()),pj:V(1),rs:V(new THREE.Vector2())});
const reRT=new THREE.WebGLRenderTarget(512,512,{type:HF}),mcam=new THREE.PerspectiveCamera();U.uRe.value=reRT.texture;
let main,b1,b2,b3,b4,a1,a2,W=0,Hh=0,top=Math.min(devicePixelRatio||1,1.5),scale=Math.min(top,1);
function size(w=innerWidth,h=innerHeight){R.setPixelRatio(scale);R.setSize(w,h,false);W=Math.max(2,w*scale|0);Hh=Math.max(2,h*scale|0);cam.aspect=w/h;cam.fov=w<h?62:44;cam.updateProjectionMatrix();
  for(const t of[main,b1,b2,b3,b4,a1,a2])t?.dispose();main=rt(W,Hh,{depthBuffer:true,samples:4});main.depthTexture=new THREE.DepthTexture(W,Hh,THREE.UnsignedIntType);const q=k=>[Math.max(1,W/k|0),Math.max(1,Hh/k|0)];b1=rt(...q(4));b2=rt(...q(4));b3=rt(...q(12));b4=rt(...q(12));a1=rt(...q(2));a2=rt(...q(2));reRT.setSize(...q(2))}
const blur=(a,b,r)=>{mBlur.uniforms.t.value=a.texture;mBlur.uniforms.d.value.set(r/a.width,0);pass(mBlur,b);mBlur.uniforms.t.value=b.texture;mBlur.uniforms.d.value.set(0,r/a.height);pass(mBlur,a)};
const tv=V3(0,0,0),pv=V3(0,0,0);
function draw(){
  R.info.reset();cam.updateMatrixWorld();cam.getWorldDirection(tv);
  if(P.mirror){mcam.position.set(cam.position.x,-cam.position.y,cam.position.z);mcam.up.set(0,-1,0);mcam.projectionMatrix.copy(cam.projectionMatrix);mcam.projectionMatrixInverse.copy(cam.projectionMatrixInverse);mcam.lookAt(pv.set(cam.position.x+tv.x,-cam.position.y-tv.y,cam.position.z+tv.z));mcam.updateMatrixWorld();U.uMV.value.multiplyMatrices(mcam.projectionMatrix,mcam.matrixWorldInverse);
    for(const m of P.noMirror)m.visible=false;U.uPass.value=1;U.uRe.value=null;R.setRenderTarget(reRT);R.clear();R.render(scene,mcam);U.uRe.value=reRT.texture;U.uPass.value=0;for(const m of P.noMirror)m.visible=true}
  R.setRenderTarget(main);R.clear();R.render(scene,cam);const tris=R.info.render.triangles;
  const o=mAO.uniforms;o.dT.value=main.depthTexture;o.pI.value.copy(cam.projectionMatrixInverse);o.pj.value=cam.projectionMatrix.elements[5];o.rs.value.set(W,Hh);pass(mAO,a1);blur(a1,a2,1);
  mDown.uniforms.t.value=main.texture;mDown.uniforms.px.value.set(1/W,1/Hh);mDown.uniforms.th.value=.75/expo;pass(mDown,b1);blur(b1,b2,1);mDown.uniforms.t.value=b1.texture;mDown.uniforms.px.value.set(1/b1.width,1/b1.height);mDown.uniforms.th.value=0;pass(mDown,b3);blur(b3,b4,1.3);blur(b3,b4,2.4);
  pv.copy(cam.position).addScaledVector(U.uSun0.value,1000).project(cam);const inF=tv.dot(U.uSun0.value)>.1,q=mOut.uniforms;q.sp.value.set(pv.x*.5+.5,pv.y*.5+.5,inF?.05*(1-U.uNight.value)*sstep(1.7,.9,Math.max(Math.abs(pv.x),Math.abs(pv.y)))*(1-.7*sstep(.1,.5,U.uSun0.value.y)):0);
  q.t.value=main.texture;q.g1.value=b1.texture;q.g2.value=b3.texture;q.ao.value=a1.texture;q.ex.value=expo;q.tm.value=U.uT.value%10;pass(mOut,null);return tris}

/* ---------- camera ---------- */
const DUR=15,tgt=V3(0,0,0);
function film(t){const S=P.shots,i=Math.floor(t/DUR)%S.length,k=(t%DUR)/DUR,[a,b,c,d]=S[i];cam.position.lerpVectors(a,b,k);tgt.lerpVectors(c,d,k);const g=Math.max(hAt(cam.position.x,cam.position.z),0)+1.1;if(cam.position.y<g)cam.position.y=g;cam.up.set(0,1,0);cam.lookAt(tgt);$('fade').style.opacity=t<DUR&&k<.5?0:Math.max(sstep(.055,0,k),sstep(.955,1,k))}
const orb=new OrbitControls(cam,$('c'));orb.enableDamping=true;orb.maxDistance=420;orb.minDistance=4;orb.maxPolarAngle=1.62;orb.zoomSpeed=.7;
let mode='film',ft=0;
function setMode(m){if(m===mode)return;mode=m;$('film').setAttribute('aria-pressed',m==='film');$('free').setAttribute('aria-pressed',m==='free');$('fade').style.opacity=0;if(m==='free'){cam.getWorldDirection(tv);orb.target.copy(cam.position).addScaledVector(tv,Math.min(45,cam.position.distanceTo(tgt)));orb.target.y=Math.max(orb.target.y,1.5);orb.update()}}

/* ---------- switching places ---------- */
const made={},pre=[...document.querySelectorAll('[data-h]')],tabs=[...document.querySelectorAll('[data-p]')];
function time(h){setTime(h);$('hour').value=h;const m=Math.round(h*60)%1440;$('clock').textContent=String(m/60|0).padStart(2,'0')+':'+String(m%60).padStart(2,'0');pre.forEach(b=>b.setAttribute('aria-pressed',Math.abs(+b.dataset.h-h)<.03))}
let goal=null,busy=false,run=true;
async function go(id,h){
  if(busy)return;busy=true;goal=null;$('load').hidden=false;$('load').style.opacity=1;await say('Building the '+PLACES[id].name.toLowerCase().replace('mars','Mars'),40);
  cur=PLACES[id];if(!made[id]){seed=11;const r=cur.build();await say('Placing the lights',75);const s=new THREE.Scene();s.add(...r.parts,dome());if(r.lamps.length)s.add(halos(r.lamps));const ht=heightTex(),lt=lampTex(r.lamps);
    const water=s.children.filter(m=>m.userData.water),mirror=!!r.wet||water.length>0;made[id]={...r,scene:s,H,ht,lt,mirror,noMirror:[...water,...(r.wet?[r.parts[0]]:[])]}}
  P=made[id];scene=P.scene;H=P.H;U.uHt.value=P.ht;U.uLt.value=P.lt[0];U.uGr.value=P.lt[1];U.uMist.value=cur.mist;$('mist').value=cur.mist;U.uHaze.value=cur.haze;U.uCloud.value=cur.cloud;tabs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===id));
  await say('Lighting the scene',90);time(h??cur.hour);ft=.5;film(ft);if(mode==='free'){mode='';setMode('free')}draw();$('load').style.opacity=0;setTimeout(()=>{if(!busy)$('load').hidden=true},900);busy=false;last=performance.now()}
tabs.forEach(b=>b.onclick=()=>go(b.dataset.p));pre.forEach(b=>b.onclick=()=>goal=+b.dataset.h);
$('hour').oninput=e=>{goal=null;if(!busy)time(+e.target.value)};$('mist').oninput=e=>U.uMist.value=+e.target.value;$('film').onclick=()=>setMode('film');$('free').onclick=()=>setMode('free');
$('hide').onclick=()=>{document.body.classList.add('bare');$('show').focus({preventScroll:true})};$('show').onclick=()=>document.body.classList.remove('bare');
for(const e of['pointerdown','wheel'])$('c').addEventListener(e,()=>setMode('free'),{capture:true,passive:true});addEventListener('resize',()=>size());
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;if(calm)setTimeout(()=>setMode('free'));
let last=performance.now(),acc=0,cnt=0;size();await go('fort');
/* step-by-step rendering for stills: places.still(place, seconds, hour) */
window.places={async still(id,t,h){run=false;await go(id,h??undefined);U.uT.value=20+t;film(t);$('fade').style.opacity=0;$('load').hidden=true;return[draw(),P.lamps.length]},R};
function loop(now){requestAnimationFrame(loop);if(!run||busy||document.hidden){last=now;return}const dt=Math.min((now-last)/1000,.1);last=now;if(!calm)U.uT.value+=dt;
  if(goal!=null){let d=goal-hour;if(d>12)d-=24;if(d<-12)d+=24;if(Math.abs(d)<.03){time(goal);goal=null}else time((hour+d*Math.min(1,dt*1.9)+Math.sign(d)*Math.min(Math.abs(d),dt*.25)*.5+24)%24)}
  if(mode==='film'){ft+=dt;film(ft)}else{orb.update();const g=Math.max(hAt(cam.position.x,cam.position.z),0)+1.1;if(cam.position.y<g){cam.position.y=g;cam.lookAt(orb.target)}}draw();
  /* keep it smooth: trade sharpness for speed when the graphics chip is slow */
  acc+=dt;if(++cnt===45){const ms=acc/45*1000;acc=cnt=0;let s=scale;if(ms>27){top=Math.max(.5,scale*.95);s=Math.max(.5,scale*.8)}else if(ms<18.5&&scale<top-.02)s=Math.min(top,scale*1.15);if(Math.abs(s-scale)>.02){scale=s;size()}}}
requestAnimationFrame(loop);window.ready=true;
