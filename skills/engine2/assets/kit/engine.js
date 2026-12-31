/* ---------- land grid: dense in the middle, stretching out to the horizon ---------- */
const N=small?400:640,WA=190,WK=4.1,wrap=u=>WA*Math.sinh(WK*u),unwrap=x=>Math.asinh(x/WA)/WK;
let H=new Float32Array(N*N);
const hAt=(x,z)=>{let u=clamp((unwrap(x)*.5+.5)*(N-1),0,N-1.001),v=clamp((unwrap(z)*.5+.5)*(N-1),0,N-1.001);const i=u|0,j=v|0;u-=i;v-=j;const k=j*N+i;return mix(mix(H[k],H[k+1],u),mix(H[k+N],H[k+N+1],u),v)};

/* ---------- shared shader code ---------- */
const V=v=>({value:v});
const U={uSky:V(null),uNoise:V(null),uHt:V(null),uShade:V(null),uSM:V(null),uLt:V(null),uGr:V(null),uFrond:V(null),uSun:V(new THREE.Vector3(0,1,0)),uSunCol:V(new THREE.Vector3()),uT:V(0),uMist:V(.4),uHaze:V(1),uNight:V(0),uPass:V(0),
  uLampI:V(0),uGlow:V(0),uSun0:V(new THREE.Vector3()),uMoon:V(new THREE.Vector3()),uMoonI:V(0),uMars:V(0),uCloud:V(1),uCity:V(new THREE.Vector3()),uSMat:V(new THREE.Matrix4()),uRe:V(null),uMV:V(new THREE.Matrix4())};
const COMMON=`
uniform sampler2D uSky,uNoise,uHt,uShade,uSM,uLt,uGr,uFrond,uRe;uniform vec3 uSun,uSunCol,uMoon,uSun0,uCity;uniform float uT,uMist,uHaze,uNight,uPass,uLampI,uGlow,uMars,uCloud;uniform mat4 uSMat,uMV;
vec2 wuv(vec2 p){vec2 a=p/${WA.toFixed(1)};return (asinh(a)/${WK.toFixed(2)}*.5+.5)*(${N}.-1.)/${N}.+.5/${N}.;}
vec4 nz(vec2 p){return texture2D(uNoise,p/256.);}
vec4 snz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(uNoise,(i+f+.5)/256.);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*snz(p).r;p=mat2(1.6,1.2,-1.2,1.6)*p+11.3;a*=.5;}return s;}
vec3 sky(vec3 d){float e=asin(clamp(d.y,-1.,1.));return texture2D(uSky,vec2(atan(d.z,d.x)/6.283185+.5,.5+.5*sign(e)*sqrt(abs(e)/1.570796))).rgb;}
vec3 fog(vec3 c,vec3 w){
  vec3 v=w-cameraPosition;float d=length(v);vec3 r=v/d;
  vec3 sc=sky(normalize(vec3(r.x,max(r.y,0.)*.4+.03,r.z)));
  vec3 T=exp(-d*mix(vec3(.85,1.2,1.9),vec3(1.1,1.35,1.6),uMars)*1.15e-4*uHaze);c=c*T+sc*(1.-T);
  float y0=max(cameraPosition.y,0.),dy=max(w.y,0.)-y0,b=.045,k=abs(dy)<.05?1.:(1.-exp(-b*dy))/(b*dy);
  float od=uMist*.0024*exp(-b*y0)*k*max(d-12.,0.)*(.4+1.2*fb(w.xz*.012+vec2(uT*.03,0.)+w.y*.02));
  float ph=pow(max(dot(r,uSun),0.),6.);return mix(c,sc*.95+uSunCol*ph*.03,1.-exp(-od));}
/* bumps from a height value, using the pixel's own neighbours */
vec3 bmp(vec3 P,vec3 n,float h){vec3 a=dFdx(P),b=dFdy(P),r=cross(b,n),s=cross(n,a);float d=dot(a,r);vec3 g=sign(d)*(dFdx(h)*r+dFdy(h)*s);return normalize(abs(d)*n-g+n*1e-9);}
float sunShade(vec3 w,vec3 n){float s=texture2D(uShade,wuv(w.xz)).r;vec4 q=uSMat*vec4(w+n*.09,1.);vec3 c=q.xyz*.5+.5;
  if(c.x>.01&&c.y>.01&&c.x<.99&&c.y<.99&&c.z<1.){float a=fract(sin(dot(gl_FragCoord.xy,vec2(12.99,78.23)))*43758.5)*6.283,m=0.;for(int i=0;i<12;i++){float r=sqrt((float(i)+.5)/12.)*1.9/2048.,t=a+float(i)*2.4;m+=step(c.z-.0004,texture2D(uSM,c.xy+vec2(cos(t),sin(t))*r).r);}s*=m/12.;}
  return s;}
float ggx(vec3 n,vec3 v,vec3 l,float ro){vec3 h=normalize(v+l);float a=ro*ro,a2=a*a,nh=max(dot(n,h),0.),nv=max(dot(n,v),.03),nl=max(dot(n,l),0.),d=nh*nh*(a2-1.)+1.,k=a*.5;return min(a2/(3.1416*d*d)/(4.*(nl*(1.-k)+k)*(nv*(1.-k)+k)),40.)*nl;}
/* full material lighting: sun or moon, sky, and the six nearest lamps */
vec3 lit(vec3 alb,float ro,float me,vec3 n,vec3 w,float sh,float ao){
  vec3 v=normalize(cameraPosition-w);float nl=max(dot(n,uSun),0.);vec3 dif=alb*(1.-me),F0=mix(vec3(.04),alb,me);
  float fr=pow(1.-max(dot(n,v),0.),5.);vec3 F=F0+(1.-F0)*fr*(1.-ro*.8);
  vec3 a=sky(normalize(vec3(n.x*.8,abs(n.y)*.75+.45,n.z*.8)));a=mix(a,(uSunCol*.05*max(uSun.y,.06)+a*.4)*vec3(1.05,.95,.85),max(-n.y,0.)*.9+.18*(1.-abs(n.y)));
  vec3 c=dif*(uSunCol*nl*sh*.318+a*ao*1.2)+uSunCol*sh*F*ggx(n,v,uSun,max(ro,.12));
  vec3 rf=reflect(-v,n);rf.y=abs(rf.y)+ro*.3;vec3 rs=sky(normalize(rf));rs=mix(rs,vec3(dot(rs,vec3(.3,.5,.2)))*vec3(1.05,1.,.93),.5);c+=rs*F*ao*mix(1.,.35,ro)*1.1;
  if(uLampI>.004){vec2 g=(w.xz/8.+32.);if(g.x>0.&&g.y>0.&&g.x<64.&&g.y<64.){ivec2 q=ivec2(g);vec4 A=texelFetch(uGr,ivec2(q.x*2,q.y),0),B=texelFetch(uGr,ivec2(q.x*2+1,q.y),0);
    for(int i=0;i<6;i++){float id=i<4?A[i]:B[i-4];if(id<0.)break;vec4 P=texelFetch(uLt,ivec2(int(id),0),0),C=texelFetch(uLt,ivec2(int(id),1),0);vec3 l=P.xyz-w;float d2=dot(l,l);l/=sqrt(d2);
      float at=1./(d2+1.2),wd=max(1.-d2*d2/(P.w*P.w*P.w*P.w),0.);at*=wd*wd*mix(1.,smoothstep(-.35,.5,l.y),C.a);float ndl=max(dot(n,l),0.)*.85+.08;
      c+=C.rgb*uLampI*at*(dif*ndl*(.4+.6*ao)+F*ggx(n,v,l,max(ro,.16))*.8);}}}
  return c;}
#define PASS if(uPass>1.5){gl_FragColor=vec4(1.);return;}if(uPass>.5&&vW.y<.02)discard;
`;
const mat=(vs,fs,o={},u={})=>new THREE.ShaderMaterial({uniforms:{...U,...u},vertexShader:COMMON.replace(/vec3 bmp[\s\S]*#define PASS.*\n/,'')+vs,fragmentShader:COMMON+fs,...o});

let R;
try{R=new THREE.WebGLRenderer({canvas:$('c'),antialias:false,powerPreference:'high-performance'})}
catch(e){$('msg').textContent='This browser has 3D graphics (WebGL 2) turned off, so the places cannot be drawn.';throw e}
R.autoClear=false;R.info.autoReset=false;
const cam=new THREE.PerspectiveCamera(42,1,.25,9000),HF=THREE.HalfFloatType,rt=(w,h,o={})=>new THREE.WebGLRenderTarget(w,h,{type:HF,depthBuffer:false,...o});
const quadS=new THREE.Scene(),quadC=new THREE.OrthographicCamera(-1,1,1,-1,0,1),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));quad.frustumCulled=false;quadS.add(quad);
const QV='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const pass=(m,t)=>{quad.material=m;R.setRenderTarget(t);R.render(quadS,quadC)};
const qm=(fs,u={},common=false)=>new THREE.ShaderMaterial({uniforms:common?{...U,...u}:u,vertexShader:QV,fragmentShader:'varying vec2 vUv;'+(common?COMMON:'')+fs,depthTest:false,depthWrite:false});
@@NOISE@@

/* ---------- air: Earth uses real scattering, Mars uses dust colours with a blue sunset ---------- */
const skyRT=rt(256,128,{wrapS:THREE.RepeatWrapping});U.uSky.value=skyRT.texture;
const skyM=qm(`uniform vec3 uSun0,uMoon,uCity;uniform float uMoonI,uMars,uNight;
@@SCAT@@
vec3 mars(vec3 d,vec3 s){float mu=max(dot(d,s),0.),day=smoothstep(-.16,.3,s.y),low=1.-smoothstep(.05,.4,s.y),y=max(d.y,0.);
  vec3 c=mix(vec3(1.5,.93,.56),vec3(.5,.3,.18),pow(y,.45))*day*1.5;c=mix(c,c*vec3(.72,.62,.6),low);
  c+=mix(vec3(1.2,.95,.75)*.5,vec3(.42,.66,1.)*1.5,low)*smoothstep(-.2,.02,s.y)*(pow(mu,9.)*.5+pow(mu,60.)*1.3+pow(mu,500.)*3.)*exp(-y*1.5*low);return c+vec3(.004,.003,.003);}
void main(){float a=(vUv.x-.5)*6.283185,k=vUv.y*2.-1.,e=sign(k)*k*k*1.570796;e=max(e,.004);vec3 d=vec3(cos(a)*cos(e),sin(e),sin(a)*cos(e));
  vec3 c=uMars>.5?mars(d,uSun0):scat(d,uSun0)+scat(d,uMoon)*uMoonI*vec3(.8,.95,1.25)+vec3(.0009,.0014,.003);
  gl_FragColor=vec4(c+uCity*(exp(-d.y*5.)+.12),1.);}`,{uSun0:U.uSun0,uMoon:U.uMoon,uMoonI:U.uMoonI,uMars:U.uMars,uCity:U.uCity,uNight:U.uNight});
const shRT=rt(1024,1024,{type:THREE.UnsignedByteType});U.uShade.value=shRT.texture;
const shM=qm(`float ht(vec2 p){return texture2D(uHt,wuv(p)).r;}
void main(){vec2 u=(vUv-.5/${N}.)*${N}./(${N}.-1.),p=${WA.toFixed(1)}*sinh(${WK.toFixed(2)}*(u*2.-1.));float cs=2.+length(p)*.018,h=max(ht(p),0.)+cs*.12,s=1.,t=cs*1.2;
  for(int i=0;i<72;i++){vec2 q=p+uSun.xz*t;s=min(s,.5+30.*(h+uSun.y*t-ht(q))/t);if(s<0.)break;t*=1.09;}
  float o=0.;for(int i=0;i<10;i++){float a=float(i)*.6283;vec2 d=vec2(cos(a),sin(a));float m=0.;for(int j=1;j<7;j++){float r=float(j*j)*cs*1.4;m=max(m,(ht(p+d*r)-h)/r);}o+=m/sqrt(1.+m*m);}
  gl_FragColor=vec4(smoothstep(0.,1.,s),pow(max(1.-o*.1,0.),1.4),0.,1.);}`,{},true);
const smRT=new THREE.WebGLRenderTarget(2048,2048,{depthBuffer:true});smRT.depthTexture=new THREE.DepthTexture(2048,2048,THREE.UnsignedIntType);U.uSM.value=smRT.depthTexture;
const lcam=new THREE.OrthographicCamera(-1,1,1,-1,1,900);
@@OPTICAL@@

/* ---------- builder: every solid is merged into one mesh with a material number ---------- */
const M={mud:0,wood:1,paint:2,clad:3,conc:4,glow:5,leaf:6,solar:7,rust:8,green:9,cloth:10,glass:11};
class Build{
  constructor(){this.p=[];this.n=[];this.c=[];this.u=[];this.l=[];this.m=new THREE.Matrix4();this.g=new THREE.Matrix3();this.v=new THREE.Vector3();this.e=new THREE.Euler();this.base=new THREE.Matrix4();this.wob=0}
  at(x,y,z,ry=0){this.base.makeRotationY(ry).setPosition(x,y,z);return this}
  add(g,x,y,z,m,c,rx=0,ry=0,rz=0,vary=.12){const P=g.parameters||{},su=g.su||(P.width?null:[1,1]);if(g.index)g=g.toNonIndexed();const pa=g.attributes.position,na=g.attributes.normal,ua=g.attributes.uv,v=this.v,j=1-vary/2+rnd()*vary;
    this.m.makeRotationFromEuler(this.e.set(rx,ry,rz)).setPosition(x,y,z).premultiply(this.base);this.g.getNormalMatrix(this.m);
    for(let i=0;i<pa.count;i++){v.fromBufferAttribute(pa,i).applyMatrix4(this.m);if(this.wob){const w=this.wob,a=v.x,b=v.y,d=v.z;v.x+=(vn(b*.45+d*.3,d*.5)-.5)*w;v.z+=(vn(a*.5+7,b*.45+a*.3)-.5)*w;v.y+=(vn(a*.35+3,d*.35)-.5)*w*.7}
      this.p.push(v.x,v.y,v.z);v.fromBufferAttribute(na,i).applyMatrix3(this.g).normalize();this.n.push(v.x,v.y,v.z);this.c.push(c[0]*j,c[1]*j,c[2]*j,m);
      let s=su;if(!s){const f=i/pa.count*6|0;s=f<2?[P.depth,P.height]:f<4?[P.width,P.depth]:[P.width,P.height]}this.u.push(ua.getX(i)*s[0],ua.getY(i)*s[1])}return this}
  box(w,h,d,x,y,z,m,c,rx,ry,rz,q=0){const s=k=>q?Math.max(1,Math.round(k/q)):1;return this.add(new THREE.BoxGeometry(w,h,d,s(w),s(h),s(d)),x,y,z,m,c,rx,ry,rz)}
  cyl(rt_,rb,h,x,y,z,m,c,seg=20,rx,ry,rz,hs=1,open=false){const g=new THREE.CylinderGeometry(rt_,rb,h,seg,hs,open);g.su=[6.283*rb,h];return this.add(g,x,y,z,m,c,rx,ry,rz)}
  ball(r,x,y,z,m,c,seg=20,sy=1,half=false){const g=new THREE.SphereGeometry(r,seg,half?seg/3|0:seg*.6|0,0,6.2832,0,half?Math.PI/2:Math.PI);g.scale(1,sy,1);g.su=[6.283*r,3.14*r];return this.add(g,x,y,z,m,c)}
  ring(R_,r,x,y,z,m,c,seg=24,s=5){const g=new THREE.TorusGeometry(R_,r,s,seg);g.su=[6.283*R_,1];return this.add(g,x,y,z,m,c,Math.PI/2)}
  rod(a,b,r,m,c,seg=6){const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),l=d.length(),g=new THREE.CylinderGeometry(r,r,l,seg,1,true);g.su=[6.283*r,l];g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));return this.add(g,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,m,c)}
  pipe(P,r,m,c,seg=10){for(let i=0;i<P.length-1;i++){this.rod(P[i],P[i+1],r,m,c,seg);if(i)this.ball(r*1.04,...P[i],m,c,seg)}return this}
  lathe(pts,x,y,z,m,c,seg=40){const g=new THREE.LatheGeometry(pts.map(q=>new THREE.Vector2(q[0],q[1])),seg);g.su=[6.283*Math.max(...pts.map(q=>q[0])),pts[pts.length-1][1]];return this.add(g,x,y,z,m,c)}
  lamp(x,y,z,c,rad=30,down=1,halo=1){this.v.set(x,y,z).applyMatrix4(this.base);this.l.push([this.v.x,this.v.y,this.v.z,rad,...c,down,halo]);return this}
  mesh(){const g=new THREE.BufferGeometry(),f=(n,a,s)=>g.setAttribute(n,new THREE.BufferAttribute(new Float32Array(a),s));f('position',this.p,3);f('normal',this.n,3);f('col',this.c,4);f('uv',this.u,2);this.p=this.n=this.c=this.u=null;const m=new THREE.Mesh(g,solid);m.frustumCulled=false;m.userData.cast=1;return m}
}
const solid=mat(`attribute vec4 col;varying vec3 vW,vN;varying vec4 vC;varying vec2 vU;void main(){vW=position;vN=normal;vC=col;vU=uv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`
 varying vec3 vW,vN;varying vec4 vC;varying vec2 vU;
 void main(){int id=int(vC.a+.5);vec2 q=vU;if(id==6){vec4 t=texture2D(uFrond,q);if(t.a<.42)discard;}PASS
  vec3 n=normalize(gl_FrontFacing?vN:-vN),c=vC.rgb;float ro=.85,me=0.,h=0.,D=distance(vW,cameraPosition),fd=1./(1.+D*.012);
  float gr=fb(vW.xz*.7+vW.y*.6),fine=snz(q*9.).r*.5+snz(q*23.).g*.3+snz(q*51.).b*.2;
  if(id==0){vec2 b=q/vec2(.95,.42);b.x+=.5*mod(floor(b.y),2.)+snz(vec2(floor(b.y),3.)).r;vec2 f=fract(b),i=floor(b);float jt=smoothstep(0.,.07,f.x)*smoothstep(1.,.93,f.x)*smoothstep(0.,.14,f.y)*smoothstep(1.,.86,f.y);
    float pl=smoothstep(.42,.56,fb(q*.33+vW.xz*.05)),st=fb(vec2(q.x*1.1,q.y*.1)+3.);c*=mix(.78+.42*nz(i*1.7+.5).r,1.06,pl);c*=mix(mix(.62,1.,jt),1.,pl);c*=.72+.42*fine;c*=mix(1.,.72,smoothstep(.5,.72,st));c*=.8+.45*gr;
    h=(mix(jt*.05,.055,pl)+fine*.03+gr*.05)*fd*1.1;ro=.95;}
  else if(id==1){float g=snz(vec2(q.x*14.,q.y*1.1)).r*.6+snz(vec2(q.x*40.,q.y*3.)).g*.4;c*=.5+.9*g;h=g*.02*fd;ro=.8;}
  else if(id==2){vec2 b=q/vec2(2.4,1.6),f=fract(b);vec2 e=smoothstep(vec2(0.),vec2(.018,.026),f)*smoothstep(vec2(1.),vec2(.982,.974),f);float s=e.x*e.y,st=fb(vec2(q.x*2.2,q.y*.16)+5.);c*=mix(.5,1.,s)*(.9+.14*nz(floor(b)+.5).r);c=mix(c,c*vec3(.55,.45,.36),smoothstep(.5,.78,st)*.55+smoothstep(.55,.8,gr)*.25);
    ro=.42+.3*gr;h=s*.02*fd;if(uMars>.5){float du=smoothstep(.55,.0,vW.y*.16+gr*.5-.25)*.75+max(n.y,0.)*.35;c=mix(c,vec3(.34,.17,.09),clamp(du,0.,.8));ro=mix(ro,.9,du);}}
  else if(id==3){float b=q.y/1.15,f=fract(b),s=smoothstep(0.,.03,f)*smoothstep(1.,.97,f),v=smoothstep(.0,.012,fract(q.x/2.3));c*=mix(.45,1.,s*v)*(.86+.2*nz(vec2(floor(b),floor(q.x/2.3))+.5).r);float st=fb(vec2(q.x*1.6,q.y*.13));c=mix(c,vec3(.16,.09,.05),smoothstep(.56,.8,st)*.6);me=.75*(1.-smoothstep(.56,.8,st));ro=.3+.26*gr+.1*fine;h=(s*.02+gr*.035)*fd;}
  else if(id==4){vec2 f=fract(q/vec2(3.,1.5));float s=smoothstep(0.,.012,f.x)*smoothstep(0.,.02,f.y);c*=mix(.6,1.,s)*(.65+.5*fine)*(.7+.6*gr);h=(s*.012+fine*.012)*fd;ro=.9;}
  else if(id==5){gl_FragColor=vec4(fog(c*(uGlow+.03),vW),1.);return;}
  else if(id==6){vec4 t=texture2D(uFrond,q);c*=t.g/max(t.a,.2)*2.2;n=normalize(n+vec3(0.,.5,0.));float s=sunShade(vW,n);vec3 v=normalize(vW-cameraPosition);vec3 o=lit(c,.7,0.,n,vW,s,.42);o+=c*uSunCol*s*pow(max(dot(v,uSun),0.),3.)*.4;gl_FragColor=vec4(fog(o,vW),1.);return;}
  else if(id==7){vec2 f=fract(q/.62),e=smoothstep(vec2(0.),vec2(.05),f)*smoothstep(vec2(1.),vec2(.95),f);float s=e.x*e.y;c=mix(vec3(.3),vec3(.012,.022,.06)*(1.+nz(floor(q/.62)+.5).r),s);ro=mix(.4,.13,s);if(uMars>.5)c=mix(c,vec3(.34,.17,.09),.12+.35*smoothstep(.45,.7,gr));}
  else if(id==8){float r=smoothstep(.38,.62,fb(q*.8+vW.xz*.3)+fine*.12-.05);c=mix(c,mix(vec3(.2,.085,.035),vec3(.09,.04,.025),fine),r*.7);ro=.55+.35*r;me=.35*(1.-r);h=(fine*.012+r*.01)*fd;}
  else if(id==9){vec2 f=fract(q/vec2(2.,1.4)),e=smoothstep(vec2(0.),vec2(.05,.07),f)*smoothstep(vec2(1.),vec2(.95,.93),f);float s=e.x*e.y,pl=fb(vec2(q.x*1.6,q.y*1.8));vec3 in_=mix(vec3(.95,.42,.75),vec3(.18,.6,.14),smoothstep(.4,.6,pl))*(.35+1.1*pl);
    vec3 o=lit(mix(vec3(.4),vec3(.03),s),.14,0.,n,vW,sunShade(vW,n),.9)+in_*s*(uGlow*.5+.05);gl_FragColor=vec4(fog(o,vW),1.);return;}
  else if(id==10){c*=.75+.4*step(.5,fract(q.x*.9))*.5+.2*gr;ro=.95;h=sin(q.x*5.+gr*4.)*.03*fd;}
  else if(id==11){c=vec3(.012,.015,.018);ro=.07;}
  n=bmp(vW,n,h);float ao=mix(.55,1.,smoothstep(0.,2.2,vW.y-texture2D(uHt,wuv(vW.xz)).r));
  gl_FragColor=vec4(fog(lit(c,ro,me,n,vW,sunShade(vW,n),ao),vW),1.);}`,{side:THREE.DoubleSide});

/* palm frond picture, drawn stroke by stroke */
{const c=document.createElement('canvas');c.width=1024;c.height=512;const x=c.getContext('2d');x.scale(4,4);x.lineCap='round';for(let i=0;i<54;i++){const t=i/54,px=6+t*236,l=60*Math.pow(Math.sin(Math.PI*(.12+t*.84)),.7);for(const s of[-1,1]){const v=95+rnd()*110|0;x.strokeStyle=`rgb(${v*.7|0},${v},${v*.42|0})`;x.lineWidth=2.5;x.beginPath();x.moveTo(px,64);x.quadraticCurveTo(px+l*.3,64+s*l*.5,px+l*.55+rnd()*4,64+s*l*(.9+rnd()*.1));x.stroke()}}x.strokeStyle='#8a7a48';x.lineWidth=4;x.beginPath();x.moveTo(0,64);x.lineTo(248,64);x.stroke();const t=new THREE.CanvasTexture(c);t.anisotropy=8;U.uFrond.value=t}
function palm(b,x,y,z,h){const lean=(rnd()-.5)*.32,dir=rnd()*6.28,P=t=>[x+Math.cos(dir)*lean*h*t*t,y+h*t,z+Math.sin(dir)*lean*h*t*t];b.at(0,0,0);
  for(let i=0;i<14;i++){const a=P(i/14),c=P((i+1)/14);b.rod(a,c,.2-.006*i,M.wood,[.2,.15,.1],8);b.cyl(.25-.006*i,.19-.006*i,.16,...c,M.wood,[.17,.12,.08],8)}
  const T=P(1),k=34;for(let i=0;i<k;i++){const a=i*2.4+rnd()*.3,up=1.15-1.6*(i/k),L=2.9+rnd()*1.1,w=.5,ca=Math.cos(a),sa=Math.sin(a),S=7,pos=[],nor=[],uv=[];
    const pt=(t,s)=>{const r=L*t*(.55+.45*Math.cos(t*.9)),yy=up*L*t*.8-L*t*t*(.62+.2*(i/k));return[ca*r-sa*w*s,yy-Math.abs(s)*w*.35,sa*r+ca*w*s]};
    for(let j=0;j<S;j++)for(const s of[-1,1])for(const[t,e]of[[j,0],[j+1,0],[j+1,s],[j,0],[j+1,s],[j,s]]){pos.push(...pt(t/S,e));nor.push(ca*.4-sa*e*.4,.8,sa*.4+ca*e*.4);uv.push(t/S,.5+e*.5)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));b.add(g,...T,M.leaf,[.1,.115,.035],0,0,0,.3)}
  for(let i=0;i<9;i++)b.ball(.17,T[0]+(rnd()-.5)*.8,T[1]-.35-rnd()*.5,T[2]+(rnd()-.5)*.8,M.wood,[.3,.12,.03],6)}

/* land mesh */
function land(fs){const g=new THREE.BufferGeometry(),p=new Float32Array(N*N*3),n=new Float32Array(N*N*3),ix=new Uint32Array((N-1)*(N-1)*6),X=new Float32Array(N);for(let i=0;i<N;i++)X[i]=wrap(i/(N-1)*2-1);let q=0;
  for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*N+i,i0=Math.max(i-1,0),i1=Math.min(i+1,N-1),j0=Math.max(j-1,0),j1=Math.min(j+1,N-1),a=-(H[j*N+i1]-H[j*N+i0])/(X[i1]-X[i0]),b=-(H[j1*N+i]-H[j0*N+i])/(X[j1]-X[j0]),m=1/Math.hypot(a,1,b);p[k*3]=X[i];p[k*3+1]=H[k];p[k*3+2]=X[j];n[k*3]=a*m;n[k*3+1]=m;n[k*3+2]=b*m;if(i<N-1&&j<N-1){ix[q++]=k;ix[q++]=k+N;ix[q++]=k+1;ix[q++]=k+1;ix[q++]=k+N;ix[q++]=k+N+1}}
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(n,3));g.setIndex(new THREE.BufferAttribute(ix,1));
  const m=new THREE.Mesh(g,mat(`varying vec3 vW,vN;void main(){vW=position;vN=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`varying vec3 vW,vN;void main(){PASS vec3 n=normalize(vN),c;vec2 p=vW.xz;float D=distance(vW,cameraPosition),fd=1./(1.+D*.02),fp=length(fwidth(p)),ro=.95,h=0.,big=fb(p*.012),med=fb(p*.09),steep=1.-n.y,ao=texture2D(uShade,wuv(p)).g;${fs}}`));m.frustumCulled=false;return m}
function heightTex(){const d=new Uint16Array(N*N*4),t=THREE.DataUtils.toHalfFloat;for(let i=0;i<N*N;i++)d[i*4]=t(H[i]);const x=new THREE.DataTexture(d,N,N,THREE.RGBAFormat,HF);x.magFilter=x.minFilter=THREE.LinearFilter;x.needsUpdate=true;return x}
const fillH=f=>{H=new Float32Array(N*N);for(let j=0;j<N;j++)for(let i=0;i<N;i++)H[j*N+i]=f(wrap(i/(N-1)*2-1),wrap(j/(N-1)*2-1))};
/* rocks are cut by random planes, the way real stone breaks */
function rocks(list,detail,color){const G=[];for(let s=0;s<3;s++){const g=new THREE.IcosahedronGeometry(1,detail),p=g.attributes.position,F=[];for(let i=0;i<13;i++){const a=rnd()*6.28,y=rnd()*2-1,r=Math.sqrt(1-y*y);F.push([Math.cos(a)*r,y,Math.sin(a)*r,.5+rnd()*.4])}
    for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);let r=1.05;for(const f of F){const d=x*f[0]+y*f[1]+z*f[2];if(d>.01)r=Math.min(r,f[3]/d)}r*=.93+.16*fbm(x*2.2+z+s*9,y*2.2-z,3);p.setXYZ(i,x*r,y*r*.82,z*r)}g.computeVertexNormals();
    const I=new THREE.InstancedBufferGeometry();I.setAttribute('position',p);I.setAttribute('normal',g.attributes.normal);const o=[];for(let i=s*4;i<list.length;i+=12)o.push(list[i],list[i+1],list[i+2],list[i+3]);I.setAttribute('ip',new THREE.InstancedBufferAttribute(new Float32Array(o),4));I.instanceCount=o.length/4;
    const m=new THREE.Mesh(I,mat(`attribute vec4 ip;varying vec3 vW,vN,vL;void main(){float r=fract(ip.x*.71+ip.z*.37)*6.283;mat2 m=mat2(cos(r),sin(r),-sin(r),cos(r));vec3 p=position*vec3(1.2,.9,1.);vN=normal;p.xz=m*p.xz;vN.xz=m*vN.xz;vL=position*ip.w+ip.w*7.;vW=p*ip.w+ip.xyz;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
      `varying vec3 vW,vN,vL;void main(){PASS vec3 n=normalize(vN);float a=fb(vL.xz*1.5+vL.y*1.3),b=snz(vL.xy*8.+vL.z*6.).g,l=snz(vec2(vL.y*5.+a*2.,1.)).r;vec3 c=${color}*(.55+.55*a+.35*b)*mix(.8,1.1,l);c=mix(c,${color}*vec3(1.25,1.05,.95),smoothstep(.5,1.,n.y)*.5);n=bmp(vW,n,(a*.12+b*.03+l*.02)/(1.+distance(vW,cameraPosition)*.03));
      gl_FragColor=vec4(fog(lit(c,.92,0.,n,vW,sunShade(vW,n),.6+.4*smoothstep(-.6,.5,n.y)),vW),1.);}`));m.frustumCulled=false;m.userData.cast=1;G.push(m)}return G}

/* lamps: list each 8 m square's six strongest, so hundreds of lights stay cheap */
function lampTex(L){const n=Math.max(L.length,1),a=new Float32Array(n*8),g=new Float32Array(128*64*4).fill(-1);L.forEach((l,i)=>{a.set(l.slice(0,4),i*4);a.set([l[4],l[5],l[6],l[7]],(n+i)*4)});
  for(let j=0;j<64;j++)for(let i=0;i<64;i++){const x=(i-31.5)*8,z=(j-31.5)*8,c=[];L.forEach((l,k)=>{const d=Math.max(0,Math.hypot(l[0]-x,l[2]-z)-4);if(d<l[3])c.push([(l[4]+l[5]+l[6])/(d*d+l[1]*l[1]*.25+6)*(1-d/l[3]),k])});c.sort((p,q)=>q[0]-p[0]);for(let k=0;k<Math.min(6,c.length);k++)g[(j*128+i*2+(k>>2))*4+(k&3)]=c[k][1]}
  const t=(d,w,h)=>{const x=new THREE.DataTexture(d,w,h,THREE.RGBAFormat,THREE.FloatType);x.needsUpdate=true;return x};return[t(a,n,2),t(g,128,64)]}
const spriteGeo=a=>{const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);for(const k in a){g.setAttribute(k,new THREE.InstancedBufferAttribute(new Float32Array(a[k]),4));g.instanceCount=a[k].length/4}return g};
const BB='vec3 X=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),Y=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);';
function halos(L){const a=[],b=[];for(const l of L)if(l[8]){a.push(l[0],l[1],l[2],l[8]);const m=Math.max(l[4],l[5],l[6]);b.push(l[4]/m,l[5]/m,l[6]/m,rnd())}const m=new THREE.Mesh(spriteGeo({ip:a,ic:b}),mat(`attribute vec4 ip,ic;varying vec2 vQ;varying vec3 vK;void main(){${BB}vec3 c=ip.xyz;vec3 t=cameraPosition-c;float d=length(t);c+=t/d*.35;float r=ip.w*(.55+d*.011);vQ=position.xy;vK=ic.rgb*exp(-d*.0035*(1.+uMist*.5));gl_Position=projectionMatrix*viewMatrix*vec4(c+(X*position.x+Y*position.y)*r,1.);}`,
  `varying vec2 vQ;varying vec3 vK;void main(){float d=length(vQ);float a=exp(-d*d*42.)*2.2+exp(-d*5.)*.3*(1.-smoothstep(.6,1.,d));gl_FragColor=vec4(vK*a*uGlow,1.);}`,{transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.frustumCulled=false;m.renderOrder=11;return m}
/* steam and smoke: [x,y,z, size, rise, puffs, warmth] */
function plumes(E){const a=[],b=[];for(const e of E)for(let i=0;i<e[5];i++){a.push(e[0],e[1],e[2],e[3]);b.push(i/e[5]+rnd()*.02,rnd(),e[4],e[6])}const m=new THREE.Mesh(spriteGeo({ip:a,ic:b}),mat(`attribute vec4 ip,ic;varying vec2 vQ;varying float vA,vH,vS;varying vec3 vW;void main(){${BB}float t=fract(ic.x+uT*.03);vQ=position.xy;vS=ic.y*50.;vH=ic.w*(1.-t*.7);vA=smoothstep(0.,.05,t)*pow(1.-t,1.5);vec3 c=ip.xyz+vec3(t*t*ic.z*.75+sin(t*6.+ic.y*6.)*ip.w*.5*t,(t*1.3-t*t*.35)*ic.z,sin(t*5.+ic.y*9.)*ip.w*.6*t-t*ic.z*.12);float r=ip.w*(.7+t*4.2);vW=c+(X*position.x+Y*position.y)*r;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
  `varying vec2 vQ;varying float vA,vH,vS;varying vec3 vW;void main(){float d=length(vQ),k=fb(vQ*1.6+vS+vec2(0.,-uT*.12)),a=smoothstep(1.,.1,d+(.5-k)*.9)*vA;vec3 c=sky(vec3(0.,1.,0.))*.7+sky(normalize(vec3(uSun.x,.2,uSun.z)))*.3+uSunCol*.055*(.5+k)+vec3(1.,.52,.2)*vH*uLampI*.05*(1.3-k);gl_FragColor=vec4(fog(c*(.7+.6*k),vW),a*.42);}`,{transparent:true,depthWrite:false}));m.frustumCulled=false;m.renderOrder=9;return m}
function flame(x,y,z,s){const m=new THREE.Mesh(new THREE.PlaneGeometry(2,2),mat(`varying vec2 vQ;void main(){vec3 c=vec3(${x.toFixed(1)},${y.toFixed(1)},${z.toFixed(1)});vec3 t=normalize(vec3(cameraPosition.x-c.x,0.,cameraPosition.z-c.z)),X=vec3(t.z,0.,-t.x);vQ=position.xy;vec3 w=c+X*position.x*${s.toFixed(1)}+vec3(0.,(position.y+.86)*${(s*1.35).toFixed(1)},0.);gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
  `varying vec2 vQ;void main(){vec2 p=vQ;float y=(p.y+.86)*.54;p.x+=(fb(vec2(y*2.6-uT*1.7,uT*.35))-.48)*1.5*y+y*y*.55;float n=fb(vec2(p.x*4.,y*3.2-uT*2.3))*.6+fb(vec2(p.x*9.,y*7.-uT*4.1)+7.)*.4;float w=.06+.42*pow(max(y,0.),.6)*(1.-y*.75);float f=1.-abs(p.x)/w;f=f*1.1-y*.75+(n-.5)*2.3*(.25+y);f=clamp(f,0.,1.)*smoothstep(0.,.04,y)*smoothstep(1.,.8,length(vQ));vec3 c=mix(vec3(1.,.16,.02),vec3(1.,.62,.2),smoothstep(.1,.6,f));c=mix(c,vec3(1.,.9,.62),smoothstep(.6,1.,f));gl_FragColor=vec4(c*f*f*(uGlow*2.6+2.),1.);}`,{transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));m.frustumCulled=false;m.renderOrder=10;return m}
function dome(){const m=new THREE.Mesh(new THREE.SphereGeometry(8000,48,24),mat(`varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);gl_Position=p.xyww;}`,`
 varying vec3 vD;float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float cl(vec2 p){return fb(p)+fb(p*3.1+uT*.01)*.28;}
 void main(){vec3 d=normalize(vD);if(d.y<0.)d.y*=.2;vec3 c=sky(d);float mu=dot(d,uSun0);
  if(uNight>.01&&d.y>0.){vec3 q=d*170.,i=floor(q);float r=h31(i);vec3 f=fract(q)-.5-(vec3(h31(i+7.),h31(i+13.),h31(i+23.))-.5)*.6;float s=smoothstep(.13,.0,length(f))*step(.88,r)*pow(fract(r*917.),3.)*2.4;float band=exp(-pow(dot(d,normalize(vec3(.75,.35,.45)))*3.2,2.));
   c+=uNight*smoothstep(0.,.25,d.y)*(s*mix(vec3(1.,.8,.6),vec3(.7,.85,1.),fract(r*77.))*.5+band*pow(fb(d.xy*9.+d.z*7.),2.)*mix(.05,.02,uMars)*vec3(.8,.85,1.))*(1.-uCloud*.5);
   if(uMars<.5){float mm=dot(d,uMoon);c+=uNight*(smoothstep(.99978,.99984,mm)*vec3(1.,.95,.85)*(.35+.6*fb(d.xy*160.))+pow(max(mm,0.),700.)*.04);}}
  float k=mix(.99988,.99994,uMars);c+=uSunCol*step(0.,uSun0.y+.03)*(1.-uNight)*smoothstep(k,k+.00004,mu)*22.;
  if(d.y>.005&&uCloud>.01){vec2 p=d.xz/(d.y+.1)*1.5+vec2(uT*.006,uT*.002);float a=cl(p),cv=smoothstep(.95-uCloud*.4,1.2-uCloud*.36,a);vec2 sd=normalize(uSun.xz+1e-4)*.16;float sh=smoothstep(.5,1.,cl(p+sd));
   vec3 am=sky(vec3(0.,1.,0.))*1.1+sky(normalize(vec3(uSun.x,.18,uSun.z)))*.32+uCity*.9;float m2=max(dot(d,uSun),0.);vec3 lc=am*(1.-.35*cv)+uSunCol*(.09+.35*pow(m2,10.)*(1.-cv*.55))*mix(1.15,.22,sh);
   float ci=smoothstep(.45,.95,fb(p*vec2(.6,2.4)+9.))*.4;c=mix(c,am*.8+uSunCol*(.1+.3*pow(m2,8.)),ci*smoothstep(.02,.25,d.y));c=mix(c,lc,cv*.92*smoothstep(.01,.16,d.y));}
  gl_FragColor=vec4(c,1.);}`,{side:THREE.BackSide,depthWrite:false}));m.frustumCulled=false;m.renderOrder=5;return m}
function pool(x,z,s){const g=new THREE.PlaneGeometry(s,s).rotateX(-Math.PI/2);g.translate(x,0,z);const m=new THREE.Mesh(g,mat(`varying vec3 vW;void main(){vW=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`varying vec3 vW;
 void main(){float dep=-texture2D(uHt,wuv(vW.xz)).r;vec3 Q=vW-cameraPosition;float D=length(Q);Q/=D;vec2 p=vW.xz;vec2 s=(snz(p*1.1+uT*vec2(.5,.3)).rg-.5)*.6+(snz(p*2.9-uT*vec2(.6,-.8)).gb-.5)*.4+(snz(p*7.+uT).rb-.5)*.2;s*=mix(.012,.05,smoothstep(.35,.65,fb(p*.06+uT*.04)));
  vec3 n=normalize(vec3(s.x,1.,s.y));float f=.02+.98*pow(1.-max(dot(-Q,n),0.),5.);vec4 q=uMV*vec4(vW,1.);vec2 u=q.xy/q.w*.5+.5;u+=vec2(s.x,abs(s.y)*1.5)*.6/(1.+D*.02);vec3 re=texture2D(uRe,clamp(u,.002,.998)).rgb;
  float sh=sunShade(vW,vec3(0.,1.,0.));vec3 L0=uSunCol*max(uSun.y,.05)*sh*.32+sky(vec3(0.,1.,0.))*1.1;float w=max(dep,0.)/max(-Q.y,.18);vec3 T=exp(-w*vec3(.75,.42,.5));vec3 c=vec3(.2,.13,.07)*T*L0+vec3(.012,.03,.022)*(1.-T)*L0*1.6;c=mix(c,re,clamp(f+.03,0.,1.));
  c+=uSunCol*sh*pow(max(dot(n,normalize(uSun-Q)),0.),900.)*f*20.;gl_FragColor=vec4(fog(c,vW),smoothstep(-.02,.12,dep));}`,{transparent:true}));m.frustumCulled=false;m.renderOrder=6;m.userData.water=1;return m}
