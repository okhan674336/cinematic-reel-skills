/* ---------- materials: carbon weave, blades, cases; cut plane; bulging case; the released blade ---------- */
const mm=()=>V(new THREE.Matrix4());
Object.assign(U,{uCut:V(new THREE.Vector4(0,0,0,0)),uFL:V(new THREE.Vector4(0,0,0,0)),uFC:V(new THREE.Vector3(1,.6,.3)),uBg:V(new THREE.Vector4(0,0,.3,0)),uRel:V(new THREE.Vector4(0,0,0,0)),uHot:V(0),uGloP:V(0),uGloB:V(0),uBlink:V(0)});
const objV=`uniform vec4 uBg,uRel;attribute vec4 col;uniform mat4 uM;uniform float uK;varying vec3 vW,vN,vR,vE;varying vec4 vC;varying vec2 vU;
void main(){vec3 p=position,nn=normal;vR=p;float r=length(p.xz),a=atan(p.z,p.x);
 if(uK>.5&&uK<1.5){float d=a-uBg.x;d-=6.2831853*floor(d/6.2831853+.5);float e=exp(-d*d/(uBg.z*uBg.z)-p.y*p.y/.05);float rp=.35*sin(d*9.-uBg.w)*exp(-d*d*.9)*exp(-p.y*p.y/.16);float A=uBg.y*(e+rp*.35);vec2 q=vec2(cos(a),sin(a));p.xz+=q*A;nn.xz+=vec2(-q.y,q.x)*uBg.y*2.*d/(uBg.z*uBg.z)*e*1.0;nn=normalize(nn);}
 if(uK>1.5&&uK<2.5){float rr=r+uRel.x;float lim=.985+uRel.z;float ex=max(0.,rr-lim);float a2=a+ex*uRel.y*1.35/.98+uRel.w*smoothstep(.55,1.,r)*.12*sin(r*40.);rr=min(rr,lim-ex*.12);p=vec3(rr*cos(a2),p.y+ex*.35*sin(p.y*12.),rr*sin(a2));}
 vec4 e=uM*vec4(p,1.);vE=e.xyz;vW=e.xyz+vec3(0.,${EY.toFixed(1)},0.);vN=mat3(uM)*nn;vC=col;vU=uv;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`;
const objF=`uniform vec4 uCut,uFL,uBg;uniform vec3 uFC;uniform float uHot,uGloP,uGloB,uBlink;varying vec3 vW,vN,vR,vE;varying vec4 vC;varying vec2 vU;uniform float uClip,uK,uFade;uniform vec3 uSec;
void main(){int id=int(vC.a+.5);bool cl=uClip>.5&&uCut.x>.5;if(cl&&dot(vE,uCut.yzw)>0.)discard;if(uFade<.999&&snz(gl_FragCoord.xy*.37).r>uFade)discard;if(uPass>1.5){gl_FragColor=vec4(1.);return;}
 vec3 v=normalize(cameraPosition-vW),n=normalize(vN);bool bk=dot(n,v)<0.;if(cl&&!gl_FrontFacing&&bk){}if(bk)n=-n;vec3 c=vC.rgb;float ro=.5,me=0.,h=0.,D=distance(vW,cameraPosition),fd=1./(1.+D*.5);vec3 em=vec3(0.);float ang=atan(vR.z,vR.x),r=length(vR.xz);
 float g1=snz(vR.xy*70.+vR.z*60.).r,g2=snz(vR.xz*190.+vR.y*170.).g,big=fb(vR.xz*3.+vR.y*2.3);
 if(id==20){vec2 q=vU*vec2(1.,1.)*42.;vec2 f=fract(q),i=floor(q);float tw=mod(i.x+i.y,4.)<2.?1.:0.;float fb_=tw>.5?abs(f.x-.5):abs(f.y-.5);float vis=1./(1.+D*D*.16);c*=mix(1.,mix(.55,1.75,tw)*(1.15-.9*fb_),vis);h=(.5-fb_)*.0011*vis;ro=mix(.34,.42,tw);c*=.85+.3*big;em+=vec3(1.,.55,.12)*uGloP*(.5+.5*tw)*exp(-pow(length(vec2(sin((ang-uBg.x)*.5)*2.,vR.y))/.5,2.));}
 else if(id==22||id==28){float vv=vU.y*10.,uu=vU.x*10.;float le=smoothstep(.9,.915,vv);le=max(le,smoothstep(.965,.975,uu)*.8);vec2 q=vec2(uu*.7,vv*.36)*60.;float tw=mod(floor(q.x)+floor(q.y),2.);float nr=1./(1.+D*D*.3);if(id==22){c*=mix(1.,.8+.5*tw,nr)*(.8+.4*big);ro=.3+.12*g1;me=.05;}else{c*=.86+.2*big;ro=.32;}c=mix(c,vec3(.6,.61,.63),le);me=mix(me,.92,le);ro=mix(ro,.2+.1*g1,le);}
 else if(id==23){me=.92;ro=.24+.16*g1;c*=.82+.3*big;}
 else if(id==24){me=.96;ro=.12+.1*g1;c*=.9+.12*big;}
 else if(id==25){float s=ang-.9*log(max(r,.012)/.26)*3.6;float w=abs(fract(s/6.2831853)-.5);float k=smoothstep(.115,.1,w)*smoothstep(.235,.225,r)*smoothstep(.018,.03,r);c=mix(c,vec3(.86),k);ro=.3;}
 else if(id==26){float lip=smoothstep(.485,.49,vR.y)*step(.9,r);c*=.93+.08*big;ro=.28;c=mix(c,vec3(.83,.84,.86),lip);me=lip*.96;ro=mix(ro,.13+.08*g1,lip);float ln=min(abs(vR.y-.1),min(abs(vR.y+.72),abs(vR.y+1.2)));if(r>1.09)c*=mix(1.,.45,smoothstep(.006,.002,ln));}
 else if(id==27){me=.75;ro=.36+.2*g1;c*=.75+.4*big;h=g2*.0004*fd;}
 else if(id==29){c*=.85+.25*g1;ro=.85;float d=ang-uBg.x;d-=6.2831853*floor(d/6.2831853+.5);float sc=smoothstep(0.,.1,uBg.y*8.)*smoothstep(1.3,.1,abs(d))*smoothstep(.35,.6,snz(vec2(ang*9.,vR.y*60.)).r);c=mix(c,vec3(.1,.08,.07),sc);}
 else if(id==30){me=.8;ro=.42+.2*g1;c*=.7+.5*big;em+=vec3(1.,.32,.06)*uHot*.55*smoothstep(-2.75,-1.95,vR.y)*step(-2.9,vR.y);}
 else if(id==31){c*=.8+.3*big+.12*g1;ro=.5;c=mix(c,vec3(.12,.08,.05),smoothstep(.62,.8,fb(vW.xy*1.7+vW.z))*.6);}
 else if(id==32){ro=.75;c*=.8+.4*g1;}
 else if(id==33){ro=.06;}
 else if(id==34){ro=.32;c*=.85+.25*big;}
 else if(id==37){c*=.9;ro=.4;em+=vec3(1.,.04,.01)*uBlink*3.;}
 else if(id==35){ro=.95;c*=.6+.5*g1+.3*g2;h=g1*.02*fd;}
 if(h>0.)n=bmp(vW,n,h);if(cl&&bk&&uSec.r>=0.&&id!=22){c=mix(c,uSec,.75);me=0.;ro=.6;n=normalize(uCut.yzw);}
 vec3 o=lit(c,ro,me,n,vW,sunShade(vW,n),1.);
 if(uFL.w>.001){vec3 l=uFL.xyz-vW;float d2=dot(l,l);l/=sqrt(d2);o+=uFC*uFL.w/(d2+.06)*((1.-me)*c*(max(dot(n,l),0.)*.85+.12)+mix(vec3(.05),c,me)*ggx(n,v,l,max(ro,.22)));}
 if(id==28)em+=vec3(1.,.25,.02)*uGloB;
 gl_FragColor=vec4(fog(o+em,vW),1.);}`;
const scene=new THREE.Scene(),E={},P0=parts(),SEC={case:[.95,.42,.08],liner:[.75,.7,.5],cowl:[.5,.55,.6],core:[.16,.42,.72],nac:[.7,.72,.75],ogv:[-1,0,0]};
const mk=(b,k,clip)=>{const m=b.mesh();m.material=mat(objV,objF,{side:THREE.DoubleSide},{uM:mm(),uK:V(k||0),uClip:V(clip?1:0),uSec:V(new THREE.Vector3(...(clip&&SEC[clip]||[-1,0,0]))),uFade:V(1)});m.frustumCulled=false;m.userData.cast=1;scene.add(m);return m};
for(const k in P0)E[k]=mk(P0[k],k==='case'||k==='liner'?1:k==='one'?2:0,['case','liner','cowl','core','nac','ogv','trim','bell'].includes(k)?k:0);
E.stand=mk(stand());E.stand.material.uniforms.uM.value.makeTranslation(0,-EY,0);E.mount=mk(mount());E.truck=mk(truck());E.plane=mk(plane());E.plane.userData.cast=1;
const ROT=['chg','fan','hub','spin','one','oned','lp'];
/* outdoor ground */
fillH((x,z)=>sstep(30,120,Math.hypot(x,z))*1.2*fbm(x*.02+3,z*.02,3));
const world=[land(`float g1=snz(p*9.).r,g2=snz(p*33.).g,g3=snz(p*90.).b,near=exp(-D*.03)/(1.+pow(fp*160.,2.));float pad=smoothstep(17.,16.8,max(abs(p.x),abs(p.y+3.)*.9));vec3 gr=mix(vec3(.1,.1,.035),vec3(.23,.18,.08),fb(p*.06))*(.7+.4*g1+.3*g2);vec3 co=vec3(.3,.29,.27)*(.72+.3*g1+.14*g2+.12*g3)*(.8+.4*fb(p*.35));vec2 j=abs(fract(p/3.5)-.5);co*=mix(.5,1.,smoothstep(.497,.488,max(j.x,j.y)));float ye=step(abs(max(abs(p.x)*.78,abs(p.y+2.))-4.4),.07);co=mix(co,vec3(.62,.42,.04)*(.7+.4*g1),ye*.85);co*=1.-.35*exp(-dot(p*vec2(.35,.22),p*vec2(.35,.22)))*fb(p*1.3);c=mix(gr,co,pad);h=(g1*.012+g2*.005)*near;ro=mix(.95,.62,pad);n=bmp(vW,n,h);vec3 o=lit(c,ro,0.,n,vW,sunShade(vW,n),ao);if(uFL.w>.001){vec3 l=uFL.xyz-vW;float d2=dot(l,l);o+=uFC*uFL.w/(d2+.3)*c*max(dot(n,l/sqrt(d2)),0.);}gl_FragColor=vec4(fog(o,vW),1.);`),dome()];
{const l=[];for(let i=0;i<240;i++){const a=3.2+rnd()*3.1,r=95+rnd()*230,x=Math.cos(a)*r,z=Math.sin(a)*r;for(let k=0;k<4;k++){const s=1.2+rnd()*2.4;l.push(x+(rnd()-.5)*6,s*.8+rnd()*2,z+(rnd()-.5)*6,s)}}for(const m of rocks(l,1,'vec3(.045,.06,.025)')){m.userData.cast=0;world.push(m)}}
{const g=world[0].material;g.fragmentShader=g.fragmentShader.replace(/void main\(\)\{(?![\s\S]*void main\(\)\{)/,'uniform vec4 uFL;uniform vec3 uFC;void main(){')}for(const m of world)scene.add(m);
const back=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({vertexShader:QV,fragmentShader:'varying vec2 vUv;void main(){vec2 q=vUv-vec2(.5,.52);float r=length(q*vec2(1.,1.25));vec3 c=mix(vec3(.085,.11,.13),vec3(.008,.011,.016),smoothstep(.0,.75,r));gl_FragColor=vec4(c*1.2,1.);}',depthTest:false,depthWrite:false}));back.frustumCulled=false;back.renderOrder=-10;scene.add(back);
/* smeared fan at real speed */
{const g=new THREE.RingGeometry(.29,.985,160,24).rotateX(-Math.PI/2);E.disc=new THREE.Mesh(g,mat(`uniform mat4 uM;varying vec3 vR,vW;void main(){vR=position;vec4 e=uM*vec4(position,1.);vW=e.xyz+vec3(0.,${EY.toFixed(1)},0.);gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,`varying vec3 vR,vW;uniform float uA,uO;void main(){float r=length(vR.xz),a=atan(vR.z,vR.x);float s=.5+.5*sin(a*18.+uT*37.+r*5.);float s2=.5+.5*sin(a*36.-uT*23.);float n=snz(vec2(r*60.,a*.4+uT*3.)).r;vec3 c=vec3(.075,.08,.088)*(.55+.55*s+.25*s2)*(.75+.5*n);c+=vec3(.5,.52,.55)*smoothstep(.955,.985,r)*.35;c+=vec3(.55,.13,.01)*uO*(.32+.3*sin(a+uT*41.));vec3 L=(uSunCol*.075+sky(vec3(0.,1.,0.))*.9)*mix(1.,.0,step(.5,uLampI))+uLampI*1.1;gl_FragColor=vec4(c*L*1.7,uA*(.8+.12*s));}`,{transparent:true,side:THREE.DoubleSide,depthWrite:false},{uM:mm(),uA:V(0),uO:V(.16)}));E.disc.frustumCulled=false;E.disc.renderOrder=3;scene.add(E.disc)}
/* fragments: q seconds (slow motion) after the hit, kept inside the case */
const NF=230;{const g=new THREE.InstancedBufferGeometry(),t=new THREE.TetrahedronGeometry(1,0);g.setAttribute('position',t.attributes.position);g.setAttribute('normal',t.attributes.normal);const a=new Float32Array(NF*4),b=new Float32Array(NF*4);for(let i=0;i<NF;i++){a.set([rnd(),rnd(),rnd(),rnd()],i*4);b.set([rnd(),rnd(),rnd(),rnd()],i*4)}g.setAttribute('ia',new THREE.InstancedBufferAttribute(a,4));g.setAttribute('ib',new THREE.InstancedBufferAttribute(b,4));g.instanceCount=NF;
 E.frag=new THREE.Mesh(g,mat(`attribute vec4 ia,ib;uniform mat4 uM;uniform float uQ,uTh,uWs;varying vec3 vW,vN,vC3;varying float vHot;mat3 rot(vec3 a,float t){a=normalize(a);float c=cos(t),s=sin(t),o=1.-c;return mat3(o*a.x*a.x+c,o*a.x*a.y-a.z*s,o*a.z*a.x+a.y*s,o*a.x*a.y+a.z*s,o*a.y*a.y+c,o*a.y*a.z-a.x*s,o*a.z*a.x-a.y*s,o*a.y*a.z+a.x*s,o*a.z*a.z+c);}
void main(){float q=max(uQ-ia.x*.35,0.);float on=step(.0001,q);float sp=ib.x<.45?1.:0.;float sz=(sp>.5?.006+.008*ia.y:.012+.05*ia.y*ia.y*ia.y)*on;vec3 ax=ib.xyz-.5;mat3 m=rot(ax+.01,q*(6.+14.*ib.w)+ia.w*6.);vec3 sc=sp>.5?vec3(1.):vec3(1.,.16+.3*ib.y,.7);vec3 p=m*(position*sc)*sz;float w=uWs*(.55+.6*ib.y);float a=uTh-w*(1.-exp(-q*1.3))/1.3-(ia.z-.5)*.25;float r=mix(.93,mix(.55,.975,sqrt(ib.z)),smoothstep(0.,.5,q))-.02;r=min(r,.965)-.35*smoothstep(1.,4.,q)*ia.z*(1.-ib.z);float y=(ia.w-.5)*.12+(ia.z-.42)*1.0*q*(1.-.18*min(q,2.5));float fall=q*q*.18;vec3 c=vec3(cos(a)*r,y,sin(a)*r);vec4 e=uM*vec4(c,1.);e.y-=fall*ia.z;float L=length(e.xy);if(L>.95&&e.z>-.8)e.xy*=.95/L;vW=e.xyz+p+vec3(0.,${EY.toFixed(1)},0.);vN=m*normal;vC3=ib.x<.62?vec3(.045):vec3(.9,.28,.03);vHot=sp*exp(-q*2.2)*on;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,`varying vec3 vW,vN,vC3;varying float vHot;void main(){PASS vec3 v=normalize(cameraPosition-vW),n=normalize(vN);if(dot(n,v)<0.)n=-n;vec3 o=lit(vC3,.4,0.,n,vW,sunShade(vW,n),1.);gl_FragColor=vec4(o+vec3(1.,.55,.15)*vHot*9.,1.);}`,{side:THREE.DoubleSide},{uM:mm(),uQ:V(0),uTh:V(0),uWs:V(0)}));E.frag.frustumCulled=false;scene.add(E.frag)}
/* burner glow on the cut */
@@PUFF@@
const LP=[[-1.9,EY+2.2,3.0,8,9,8.6,8.2,0,0],[2.4,EY+.6,3.2,8,4.4,5.0,5.8,0,0],[-1.2,EY+2.6,-2.6,8,9,10,12,0,0],[2.6,EY+2.4,-1.6,8,7.5,7.6,7.4,0,0],[1.4,EY-2.2,1.6,7,2.6,3.0,3.6,0,0]];{const[a,g]=lampTex(LP);U.uLt.value=a;U.uGr.value=g}U.uHt.value=heightTex();
/* ---------- lens ---------- */
let T=0,expo=1;const tex=()=>V(null);
@@POST@@
@@AO@@
let main,b1,b2,b3,b4,a1,a2,W=0,Hh=0;
function size(w,h,ms){R.setPixelRatio(1);R.setSize(w,h,false);W=w;Hh=h;cam.near=.03;cam.aspect=w/h;main=rt(W,Hh,{depthBuffer:true,samples:ms});main.depthTexture=new THREE.DepthTexture(W,Hh,THREE.UnsignedIntType);const q=k=>[Math.max(1,W/k|0),Math.max(1,Hh/k|0)];b1=rt(...q(4));b2=rt(...q(4));b3=rt(...q(12));b4=rt(...q(12));a1=rt(...q(2));a2=rt(...q(2))}
const blur=(a,b,r)=>{mBlur.uniforms.t.value=a.texture;mBlur.uniforms.d.value.set(r/a.width,0);pass(mBlur,b);mBlur.uniforms.t.value=b.texture;mBlur.uniforms.d.value.set(0,r/a.height);pass(mBlur,a)};

function light(){const az=152*Math.PI/180,el=27*Math.PI/180,c=Math.cos(el);U.uSun.value.set(Math.sin(az)*c,Math.sin(el),-Math.cos(az)*c);U.uSun0.value.copy(U.uSun.value);const t=optical(U.uSun.value);U.uSunCol.value.set(t[0]*20,t[1]*20,t[2]*20);U.uMoon.value.set(0,-1,0);U.uCloud.value=.45;U.uHaze.value=1.6;U.uMist.value=.3;pass(skyM,skyRT);pass(shM,shRT)}
function shadow(s,cx,cy,cz){const u=U.uSun.value;lcam.left=lcam.bottom=-s;lcam.right=lcam.top=s;lcam.near=3;lcam.far=70;lcam.position.set(cx,EY+cy,cz).addScaledVector(u,30);lcam.up.set(0,1,.01);lcam.lookAt(cx,EY+cy,cz);lcam.updateProjectionMatrix();lcam.updateMatrixWorld();U.uSMat.value.multiplyMatrices(lcam.projectionMatrix,lcam.matrixWorldInverse);const v=scene.children.map(m=>m.visible);scene.children.forEach((m,i)=>m.visible=v[i]&&!!m.userData.cast);U.uPass.value=2;U.uSM.value=null;R.setRenderTarget(smRT);R.clear();R.render(scene,lcam);U.uSM.value=smRT.depthTexture;U.uPass.value=0;scene.children.forEach((m,i)=>m.visible=v[i])}
const fwd=V3(0,0,-1),pv=V3(0,0,0);
const ez=t=>{t=clamp(t,0,1);return t*t*(3-2*t)},eo=t=>1-(1-clamp(t,0,1))**3,L3=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)),ramp=(a,b,t)=>sstep(a,b,t);
const TL=await (await fetch('timeline.json')).json(),B=TL.beats,DUR=TL.dur,M_=TL.marks;
let S;const cm=(p,t,f,up=[0,1,0])=>{cam.position.set(p[0],p[1]+EY,p[2]);cam.up.set(...up);cam.lookAt(t[0],t[1]+EY,t[2]);cam.fov=f};
/* world position of a point of the engine: radius, clock angle (0 = right, up = positive), distance forward */
const pt=(r,a,y=0)=>[r*Math.cos(a),r*Math.sin(a),y];
@@SHOTS@@
const DEF=()=>({inside:0,a:0,miss:0,q:-1,th:0,ws:3,bg:[0,0],cut:0,cutN:[1,0,0],nac:0,bell:1,truck:0,blur:0,hot:0,boom:-1,wob:0,quake:0,only:null,fade:{},lab:[],shake:0,big:null,ex:1,simp:null,gloB:0,gloP:0,smoke:0,standOn:1});
function state(t){S=DEF();let i=0;while(i<SH.length-1&&t>=SH[i+1].t)i++;const s=SH[i],e=i<SH.length-1?SH[i+1].t:DUR;s.go(clamp((t-s.t)/(e-s.t),0,1),t-s.t,t);return i}
const EM=new THREE.Matrix4().makeRotationX(Math.PI/2),A_=new THREE.Matrix4(),B_=new THREE.Matrix4(),Q_=new THREE.Matrix4();
function render(t){T=t+3;U.uT.value=T;R.info.reset();PT=[];state(t);const ins=S.inside;world.forEach((m,i)=>m.visible=!ins&&(!S.plane||m===world[1]));back.visible=!!ins;U.uLampI.value=ins?1:0;if(ins){U.uSunCol.value.set(0,0,0);U.uCity.value.set(0,0,0);U.uMist.value=U.uHaze.value=0}else{const q=optical(U.uSun.value);U.uSunCol.value.set(q[0]*20,q[1]*20,q[2]*20);U.uMist.value=.3;U.uHaze.value=1.6}
 expo=(ins?.66:.82)*S.ex;
 /* shake of the whole engine, then the turning parts with their off-centre whirl */
 const qk=S.quake;Q_.makeRotationZ(.006*qk*Math.sin(t*47)).setPosition(.012*qk*Math.sin(t*53),.012*qk*Math.cos(t*53),.004*qk*Math.sin(t*31));Q_.multiply(EM);
 const R_=S.a;for(const k in E){const m=E[k],u=m.material.uniforms;if(!u||!u.uM||k==='stand'||k==='truck'||k==='plane')continue;if(k==='mount'){A_.makeRotationZ(.006*qk*Math.sin(t*47)).setPosition(.012*qk*Math.sin(t*53)*.6,.012*qk*Math.cos(t*53)*.6,0);u.uM.value.copy(A_);continue}if(ROT.includes(k)||k==='disc'){A_.makeRotationY(R_);A_.setPosition(S.wob*Math.cos(R_+S.wobP||0),0,-S.wob*Math.sin(R_+S.wobP||0));if(k==='one'&&S.q>=0){A_.makeRotationY(S.th+S.trav)}u.uM.value.multiplyMatrices(Q_,A_)}else if(k==='hp'){A_.makeRotationY(-R_*1.7);u.uM.value.multiplyMatrices(Q_,A_)}else u.uM.value.copy(Q_)}
 for(const k in E){const u=E[k].material.uniforms;let v=true;if(S.only)v=S.only.includes(k);else v=!['truck','nac','disc','frag','plane'].includes(k);if(k==='plane')v=!!S.plane;if(k==='oned')v=!!S.plane;if(k==='nac')v=v||!!S.nac;if(S.nac&&['bell','trim','case'].includes(k))v=false;if(k==='bell'&&!S.bell)v=false;if(['stand','mount'].includes(k))v=v&&S.standOn&&(!ins||!!S.only);if(k==='chg')v=!!S.chg;if(k==='one')v=v&&(!S.miss||(S.q>=0&&S.q<1.1));if(k==='one'&&S.plane)v=false;if(k==='truck')v=!!S.truck;if(k==='frag')v=S.q>S.hit;if(k==='disc')v=S.blur>.01;if(S.blur>.98&&(k==='fan'||k==='one'))v=false;if(k==='core'||k==='hp'||k==='lp')v=v&&(!!S.cut||!!(S.only&&S.only.includes(k)));E[k].visible=!!v;if(u.uFade)u.uFade.value=S.fade[k]??1}
 E.one.material.uniforms.uFade.value=S.q>=0?1-ramp(.45,1.05,S.q):(S.fade.one??1);
 E.disc.material.uniforms.uA.value=S.blur;E.frag.material.uniforms.uQ.value=Math.max(0,S.q-S.hit);E.frag.material.uniforms.uTh.value=-(S.th||0)+0;E.frag.material.uniforms.uWs.value=S.ws;
 U.uCut.value.set(S.cut?1:0,...S.cutN);U.uBg.value.set(-S.bg[0],S.bg[1],.34,t*22);const sh=S.q>=0?Math.min(.30,Math.max(0,S.q)*.62):(S.stretch||0);U.uRel.value.set(sh,1,S.q>=0?S.bg[1]*.8:9,S.q>=0?ramp(.1,.6,S.q):0);U.uHot.value=S.hot;U.uGloB.value=S.gloB;U.uGloP.value=S.gloP;U.uBlink.value=S.chg?S.blink:0;
 if(S.truck)E.truck.material.uniforms.uM.value.copy(S.truck);
 const bp=S.boomP||[0,0,0],bf=S.boom>=0?Math.exp(-S.boom*7)*1.0:0;U.uFL.value.set(bp[0],bp[1]+EY,bp[2]+.12,bf*2.4);
 if(S.shake){const k=S.shake*.00085,q=S.shake*.0016;cam.rotation.x+=k*Math.sin(t*71)+q*Math.sin(t*6.3+.4);cam.rotation.y+=k*Math.sin(t*59+1)+q*Math.sin(t*4.7+1.9);cam.rotation.z+=k*.8*Math.sin(t*47+2)}cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.getWorldDirection(fwd);
 if(S.boom>=0&&S.boom<2.5){const q=S.boom;for(let i=0;i<46;i++){const e=h01(i*5.3),f=h01(i*3.7),g=h01(i*2.9),a=f*6.283,r=.02+.42*(1-Math.exp(-q*(3+3*g)))*(.3+e);puff(bp[0]+Math.cos(a)*r,bp[1]+EY+Math.sin(a)*r+q*.05,bp[2]+.05+(e-.4)*r*1.2,.035+.17*(1-Math.exp(-q*3)),.85*Math.min(1,q*30)*Math.exp(-q*1.35),e,1,Math.exp(-q*9)*5*(1-r*1.5))}}
 if(S.q>S.hit){const q=S.q-S.hit;for(let i=0;i<60;i++){const e=h01(i*4.1),f=h01(i*6.7),g=h01(i*2.3),d=Math.max(0,q-e*.7);if(d<=0)continue;const a=S.th+S.ws*(1-Math.exp(-d*1.2))/1.2*(.4+.5*g)+(f-.5)*.4,r=.9-.35*e*Math.min(1,d);puff(Math.cos(a)*r,Math.sin(a)*r+EY,.12+(f-.4)*.9*Math.min(1.6,d),.05+.2*Math.min(1,d),.5*Math.min(1,d*9)*Math.exp(-d*1.0),g,.85)}}
 if(S.smoke)for(let i=0;i<80;i++){const e=h01(i*2.3),f=h01(i*5.9),g=h01(i*8.1),u=(t*.16+e)%1,a=f*6.283,r=.5+.35*g;puff(Math.cos(a)*r+u*.5,Math.sin(a)*r*.8+EY+u*1.1,.35+(g-.2)*.7+u*.7,.1+u*.34,.34*S.smoke*Math.min(1,u*6)*(1-u)**1.4,g,1)}
 flushP();if(!ins)shadow(S.plane?13:4.4,S.plane?-2:0,-.4,-.4);
 R.setRenderTarget(main);R.clear();R.render(scene,cam);const tris=R.info.render.triangles;
 const o=mAO.uniforms;o.dT.value=main.depthTexture;o.pI.value.copy(cam.projectionMatrixInverse);o.pj.value=cam.projectionMatrix.elements[5];o.rs.value.set(W,Hh);pass(mAO,a1);blur(a1,a2,1);
 mDown.uniforms.t.value=main.texture;mDown.uniforms.px.value.set(1/W,1/Hh);mDown.uniforms.th.value=.7/expo;pass(mDown,b1);blur(b1,b2,1);mDown.uniforms.t.value=b1.texture;mDown.uniforms.px.value.set(1/b1.width,1/b1.height);mDown.uniforms.th.value=0;pass(mDown,b3);blur(b3,b4,1.3);blur(b3,b4,2.4);
 const q=mOut.uniforms;q.sp.value.set(0,0,0);q.t.value=main.texture;q.g1.value=b1.texture;q.g2.value=b3.texture;q.ao.value=a1.texture;q.ex.value=expo;q.tm.value=T%10;q.wm.value=ins?0:.1;pass(mOut,null);overlay(t);return tris}
@@OVERLAY@@
light();size(@W@,@H@,@MS@);window.film={render,DUR,OC,SH,R,E,S:()=>S};window.ready=1;
