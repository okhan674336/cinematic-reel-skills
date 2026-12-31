/* ---------- engine material, cut-away, frost, heat ---------- */
Object.assign(U,{uC:V(new THREE.Vector4(0,9,-9,9)),uFrost:V(0),uHeat:V(0),uMf:V(0),uJk:V(0),uFireL:V(0),uDim:V(1),uRed:V(0)});
const solidV=`attribute vec4 col;uniform mat4 uM;varying vec3 vW,vN,vE,vR0;varying vec4 vC;varying vec2 vU;void main(){vR0=position;vec4 e=uM*vec4(position,1.);vE=e.xyz;vW=e.xyz+vec3(0.,${EY.toFixed(1)},0.);vN=mat3(uM)*normal;vC=col;vU=uv;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`;
const rapF=`uniform vec4 uC;uniform vec3 uSec;uniform float uClipOn,uFrost,uHeat,uMf,uJk,uFireL,uIsJ,uRed;varying vec3 vW,vN,vE,vR0;varying vec4 vC;varying vec2 vU;
float one(vec2 p){float s=step(abs(p.x),.013)*step(abs(p.y),.068);s=max(s,step(abs(p.x),.036)*step(abs(p.y+.06),.0095));s=max(s,step(-.036,p.x)*step(p.x,.0)*step(abs(p.y-.056),.0115));return s;}
void main(){int id=int(vC.a+.5);bool cl=uClipOn>.5&&uC.x>.5;if(cl&&vE.z>uC.y&&vE.y>uC.z&&vE.y<uC.w)discard;
 float ja=0.;if(uIsJ>.5&&uJk>0.){float q=fb(vec2(atan(vR0.z,vR0.x)*7.,vR0.y*9.))*.5+(1.4-abs(vR0.y-1.45))*.42;ja=q-(1.25-uJk*1.5);if(ja>0.)discard;}
 if(uPass>1.5){gl_FragColor=vec4(1.);return;}
 vec3 n=normalize(gl_FrontFacing?vN:-vN),c=vC.rgb;float ro=.5,me=0.,h=0.,D=distance(vW,cameraPosition),fd=1./(1.+D*.35);vec3 em=vec3(0.);
 if(cl&&!gl_FrontFacing){ /* cut face: painted, as on a real sectioned engine */
  vec3 s=uSec;float ht=smoothstep(.42,.5,abs(fract((vE.x+vE.y)*34.)-.5));s*=mix(1.,.82,ht*fd);float r=length(vE.xz);if(uIsJ<1.5&&uSec.r>.6)em=vec3(1.,.22,.04)*uHeat*.35*exp(-abs(vE.y-1.64)*3.);
  vec3 o=lit(s,.55,0.,vec3(0.,0.,1.),vW,1.,1.);gl_FragColor=vec4(o+em,1.);return;}
 float g1=snz(vR0.xy*90.+vR0.z*70.).r,g2=snz(vR0.xz*210.+vR0.y*180.).g,ang=atan(vR0.z,vR0.x);
 if(id==20||id==21){float sm=fb(vec2(ang*3.,vR0.y*5.));ro=.36+.12*sm;c*=.8+.35*sm;h=g2*.00012*fd;float w=one(vec2((1.15-ang)*.5,vR0.y-1.0));if(uIsJ>.5&&vR0.y<1.12&&vR0.z>0.)c=mix(c,vec3(.62,.63,.62),w*(.8+.2*g1));
  float fr=(id==21?1.:.0)+(id==20?smoothstep(1.5,2.1,vR0.y)*.35+smoothstep(1.02,1.2,vR0.y)*.25:0.);float a=uFrost*fr;if(a>.01){vec2 q1=vec2(ang*4.,vR0.y*16.)+vR0.x*9.;float k=fb(q1)*.6+fb(q1*3.3+4.)*.44;float m=smoothstep(1.02-a*.95,1.12-a*.82,k+.12*n.y);float cr=snz(q1*17.).r;c=mix(c,vec3(.56,.64,.73)*(.72+.36*cr),m);ro=mix(ro,.7,m);h+=m*(.0065*k+.0007*cr)*fd*1.4;}}
 else if(id==22){me=.45;ro=.42+.2*g1;c*=.75+.5*fb(vR0.xy*14.+vR0.z*11.);h=(g1*.0014+g2*.001)*fd;}
 else if(id==23){me=.95;ro=.2+.14*g1;c*=.85+.25*g2;}
 else if(id==24||id==30){me=.9;ro=.3+.16*g1;c*=.8+.35*fb(vec2(ang*9.,vR0.y*22.));float out_=dot(normalize(n.xz),normalize(vR0.xz));
  if(id==24&&out_>.2){float L=ang*150./6.28318,k=fract(L)-.5,id2=floor(L),dir=vR0.y<1.535?1.:-1.;float s=fract((vR0.y*dir)*2.4+uT*1.7+fract(sin(id2*17.3)*43758.5));float st=pow(1.-s,3.)+.35*pow(fract(s*3.),4.);float w=clamp(abs(vR0.y-1.535)/1.4,0.,1.);vec3 q=mix(vec3(.05,.95,.62),vec3(1.,.72,.12),smoothstep(.1,1.,w));em+=q*uMf*(.25+1.5*st)*smoothstep(.5,.3,abs(k));}
  if(id==24&&out_<.0){em+=vec3(1.,.36,.1)*uHeat*(.12+1.3*exp(-abs(vR0.y-1.7)*3.2));}}
 else if(id==27){me=.95;ro=.26+.18*snz(vec2(vR0.y*400.,ang*4.)).r;c*=.85+.3*g1;em+=vec3(1.,.3,.06)*uRed*.0;}
 if(h>0.)n=bmp(vW,n,h);float ao=1.;vec3 o=lit(c,ro,me,n,vW,sunShade(vW,n),ao);
 if(uFireL>.001){vec3 l=vec3(0.,${(EY-.75).toFixed(2)},0.)-vW;float d2=dot(l,l);l/=sqrt(d2);vec3 v=normalize(cameraPosition-vW);vec3 L=vec3(1.,.55,.36)*uFireL/(d2+.5);o+=L*((1.-me)*c*(max(dot(n,l),0.)*.8+.1)+mix(vec3(.05),c,me)*ggx(n,v,l,max(ro,.2))*1.1);}
 if(uIsJ>.5&&uJk>0.&&ja>-.06)o+=mix(vec3(.1,1.,.7),vec3(1.,.8,.3),.3)*smoothstep(-.06,0.,ja)*1.6;
 gl_FragColor=vec4(o+em,1.);}`;
const mm=()=>V(new THREE.Matrix4()),scene=new THREE.Scene(),eng=[],P0=parts(),E={};
const SEC={liner:[.8,.3,.12],jacket:[.26,.28,.31],inject:[.5,.47,.42],plate:[.2,.22,.25],ohouse:[.06,.2,.46],fhouse:[.04,.3,.2]};
for(const k in P0){const m=P0[k].mesh(),rot=k==='orot'||k==='frot'||k==='stat';m.material=mat(solidV,rapF,{side:THREE.DoubleSide},{uM:mm(),uSec:V(new THREE.Vector3(...(SEC[k]||[.5,.5,.5]))),uClipOn:V(rot?0:1),uIsJ:V(k==='jacket'?1:rot?0:k==='liner'?1.2:0)});if(k==='liner')m.material.uniforms.uIsJ.value=0;m.userData.cast=1;scene.add(m);eng.push(m);E[k]=m}
/* stand and ground */
fillH((x,z)=>{const t=sstep(-2.45,-2.7,z);let h=mix(.05-.02*z*0,3,t);if(z>-2.6)h=mix(0,3,sstep(9,15,Math.abs(x)));if(z>30)h=mix(h,3,sstep(30,42,z));return h+(z<-6?.25*(fbm(x*.05,z*.05,3)-.45):0)});
const world=[],SB=stand(),sm_=SB.mesh();world.push(sm_);
world.push(land(`float g1=snz(p*9.).r,g2=snz(p*33.).g,near=exp(-D*.03)/(1.+pow(fp*160.,2.));float deck=step(vW.y,2.6);vec3 gr=mix(vec3(.09,.1,.035),vec3(.2,.16,.07),fb(p*.06))*(.7+.4*g1+.3*g2);vec3 co=vec3(.27,.255,.235)*(.7+.35*g1+.2*med)*(.8+.4*fb(p*.5));c=mix(gr,co,deck);c=mix(c,co*1.1,smoothstep(-7.,-6.,p.y)*(1.-deck));h=(g1*.02+g2*.008)*near;ro=mix(.95,.6,deck);n=bmp(vW,n,h);float sc=exp(-dot(p,p)*.35);c*=1.-.6*sc*deck;vec3 o=lit(c,ro,0.,n,vW,sunShade(vW,n),ao);gl_FragColor=vec4(fog(o,vW),1.);`));
{const l=[];for(let i=0;i<260;i++){const a=3.3+rnd()*2.9,r=150+rnd()*260,x=Math.cos(a)*r,z=Math.sin(a)*r;for(let k=0;k<3;k++){const s=1.6+rnd()*2.4;l.push(x+(rnd()-.5)*5,3+s*.7,z+(rnd()-.5)*5,s)}}for(const m of rocks(l,1,'vec3(.045,.06,.025)')){m.userData.cast=0;world.push(m)}}
{const g=world[1].geometry,p=g.attributes.position,n=g.attributes.normal;let a=1e9,b=-1e9;for(let i=0;i<p.count;i++){const z=p.getZ(i);if(z>-2.6)a=Math.min(a,z);else b=Math.max(b,z)}for(let i=0;i<p.count;i++){const z=p.getZ(i);if(z===a&&Math.abs(p.getX(i))<9.9){p.setZ(i,-2.6);n.setXYZ(i,0,1,0)}else if(z===b){p.setZ(i,-2.9);n.setXYZ(i,0,1,0)}}}world.push(dome());for(const m of world)scene.add(m);
/* dark studio backdrop for the inside views */
const back=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:{t:V(0)},vertexShader:QV,fragmentShader:'varying vec2 vUv;void main(){vec2 q=vUv-vec2(.5,.52);float r=length(q*vec2(1.,1.25));vec3 c=mix(vec3(.085,.11,.13),vec3(.008,.011,.016),smoothstep(.0,.75,r));gl_FragColor=vec4(c*1.2,1.);}',depthTest:false,depthWrite:false}));back.frustumCulled=false;back.renderOrder=-10;scene.add(back);
/* hot gas on the cut face: speed and temperature drawn along the flow */
{const s=new THREE.Shape();s.moveTo(0,2.013);for(let i=IN.length-1;i>=0;i--)s.lineTo(IN[i][0]-.002,IN[i][1]);for(let i=0;i<IN.length;i++)s.lineTo(-IN[i][0]+.002,IN[i][1]);s.lineTo(0,2.013);const g=new THREE.ShapeGeometry(s),T=[];for(const y of IN)T.push(y);
 const tx=new Float32Array(256*4);for(let i=0;i<256;i++){const y=i/255*2.02;tx[i*4]=rIn(y)}const t=new THREE.DataTexture(tx,256,1,THREE.RGBAFormat,THREE.FloatType);t.needsUpdate=true;
 const m=new THREE.Mesh(g,mat(`varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+vec3(0.,${EY.toFixed(1)},+.0006),1.);}`,`varying vec3 vP;uniform sampler2D tR;uniform float uG;void main(){float ty=clamp(vP.y/2.02,0.,1.)*255.,t0=floor(ty);float r=mix(texture2D(tR,vec2((t0+.5)/256.,.5)).r,texture2D(tR,vec2((min(t0+1.,255.)+.5)/256.,.5)).r,ty-t0),q=vP.x/r,y=vP.y;float s=y>1.64?(2.02-y)*5.:1.9+(1.64-y)*1.9-.32*(1.-exp(-(1.64-y)*9.));float n1=fb(vec2(q*7.,s-uT*3.8)),n2=fb(vec2(q*22.+3.,s*1.5-uT*6.5));float H=y>1.64?1.:mix(.16,1.,pow(clamp((y-.1)/1.54,0.,1.),1.5));float face=smoothstep(2.013,1.9,y);H*=mix(.55,1.,face);vec3 c=mix(vec3(.4,.13,.26),vec3(1.,.3,.05),smoothstep(.08,.5,H));c=mix(c,vec3(1.,.6,.2),smoothstep(.5,.95,H));c=mix(c,vec3(1.,.9,.66),smoothstep(.62,1.05,H*(.45+.95*n1)));float e=smoothstep(1.,.86,abs(q));gl_FragColor=vec4(c*(.3+.95*H)*(.3+.85*n1+.35*n2)*mix(.45,1.,e)*uG,.92*min(uG*1.3,1.));}`,{transparent:true,side:THREE.DoubleSide,depthWrite:false},{tR:V(t),uG:V(0)}));m.renderOrder=3;m.frustumCulled=false;scene.add(m);E.gas=m}
const glowBox=(x0,x1,y0,y1)=>{const g=new THREE.PlaneGeometry(x1-x0,y1-y0);const m=new THREE.Mesh(g,mat(`varying vec2 vQ;varying vec3 vP;void main(){vQ=uv*2.-1.;vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+vec3(${((x0+x1)/2).toFixed(4)},${(EY+(y0+y1)/2).toFixed(4)},-.006),1.);}`,`varying vec2 vQ;varying vec3 vP;uniform float uG,uDr;void main(){float yy=vQ.y*uDr;float w=(fb(vec2(vP.x*30.,vP.y*16.+uDr*uT*2.6))-.47)*.55;float n=fb(vec2((vP.x+w*.03)*62.,vP.y*17.+uDr*uT*4.5)),n2=fb(vec2(vP.x*150.,vP.y*40.+uDr*uT*9.));float e=smoothstep(1.04,.72,abs(vQ.x)+w*.5)*smoothstep(-1.02,-.7,vQ.y)*smoothstep(1.02,.7,vQ.y);float f=clamp((n*1.25+n2*.55-.42)*1.5+.35*yy+.12,0.,1.);vec3 c=mix(vec3(.9,.2,.02),vec3(1.,.48,.08),smoothstep(0.,.45,f));c=mix(c,vec3(1.,.93,.7),smoothstep(.45,1.,f));gl_FragColor=vec4(c*(.6+.75*f)*e*uG,e*uG*(.55+.35*f));}`,{transparent:true,side:THREE.DoubleSide,depthWrite:false},{uG:V(0),uDr:V(y0>2.2?1:-1)}));m.renderOrder=3;m.frustumCulled=false;scene.add(m);return m};
E.pbo=[glowBox(-.148,-.03,2.37,2.54),glowBox(.03,.148,2.37,2.54)];E.pbf=[glowBox(.436,.564,1.7,1.955)];
/* exhaust: clear pink core with bright blue edges, as in the first Raptor 3 firing photo */
{const m=new THREE.Mesh(new THREE.PlaneGeometry(2,1,1,1),mat(`varying vec2 vQ;varying vec3 vW;void main(){vQ=vec2(position.x,.5-position.y);vec3 t=normalize(vec3(cameraPosition.x,0.,cameraPosition.z)),X=vec3(t.z,0.,-t.x);vW=X*position.x*1.25+vec3(0.,${(EY+.02).toFixed(2)}-vQ.y*3.4,0.);gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,`varying vec2 vQ;varying vec3 vW;uniform float uG;void main(){float s=vQ.y*3.4,x=vQ.x*1.25;float w=.655+.075*sin(min(s,2.4)*1.15)-.05*smoothstep(1.4,3.4,s)+.012*sin(s*9.-uT*30.)*smoothstep(.2,2.,s);float q=abs(x)/w;if(q>1.25)discard;float n=fb(vec2(x*5.,s*1.6-uT*9.)),n2=fb(vec2(x*16.,s*2.2-uT*17.));float ed=exp(-pow((q-.965)/.045,2.))+.45*exp(-pow((q-.9)/.1,2.));float in_=smoothstep(1.02,.9,q);
  float dk=exp(-pow((s-2.35)/.16,2.))*smoothstep(.42,.05,q);float cn=smoothstep(.055,.0,abs(q-(s<2.35?mix(.98,.12,s/2.35):mix(.12,.8,(s-2.35)/1.2))))*.35*smoothstep(.1,.7,s);vec3 c=vec3(.42,.3,.44)*in_*(.38+.5*n)*(1.-.35*exp(-s*2.5))+vec3(.2,.42,1.)*ed*(1.1+.5*n2)*mix(1.2,.6,smoothstep(0.,3.,s))+vec3(1.,.62,.4)*(dk*2.4+cn*.8*in_)+vec3(1.,.55,.42)*in_*.16*smoothstep(1.2,3.2,s);float a=in_*(.2+.12*n);gl_FragColor=vec4(c*uG*1.45*smoothstep(3.35,2.7,s),a*min(uG,1.)*smoothstep(3.35,2.7,s));}`,{transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor},{uG:V(0)}));m.renderOrder=8;m.frustumCulled=false;scene.add(m);E.plume=m;
 const g=new THREE.Mesh(rev(shell(IN.filter(p=>p[1]<1.7).map(([r,y])=>[r*.96,y+.01]),[[.001,.02],[.001,1.7]]),64),mat(`varying vec3 vP,vN,vW;void main(){vP=position;vN=normal;vW=position+vec3(0.,${EY.toFixed(1)},0.);gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,`varying vec3 vP,vN,vW;uniform float uG;void main(){float k=pow(clamp(vP.y/1.6,0.,1.),1.6);vec3 c=mix(vec3(.5,.22,.5),vec3(1.,.75,.5),k)*(.12+2.2*k)*(.8+.4*fb(vec2(atan(vP.z,vP.x)*6.,vP.y*3.+uT*9.)));gl_FragColor=vec4(c*uG*.55,0.);}`,{transparent:true,depthWrite:false,side:THREE.BackSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor},{uG:V(0)}));g.renderOrder=7;g.frustumCulled=false;scene.add(g);E.core=g}
@@PUFF@@
/* ---------- fuel and oxygen, drawn as streams of drops ---------- */
const OX=[.12,.5,1.],OH=[.45,.8,1.],ME=[.05,.95,.55],MW=[.75,.95,.2],MH=[1.,.75,.15];
const seg=(P)=>{let L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(...P[i].map((v,k)=>v-P[i-1][k])));const T=L[L.length-1];return u=>{const d=u*T;let i=1;while(i<L.length-1&&L[i]<d)i++;const k=(d-L[i-1])/(L[i]-L[i-1]||1);return P[i].map((v,j)=>mix(P[i-1][j],v,k))}};
const crv=(c,r,rev_)=>u=>{const p=c.getPointAt(rev_?1-u:u);return[p.x,p.y,p.z,r]};
const wall=y=>rIn(y)+(gapA(y)+gapB(y))/2;
const FL={
 oc:{x:0,n:240,v:.62,c:OX,s:.0098,f:seg([[.05,3.5],[.07,3.0],[.072,2.88],[.078,2.78],[.085,2.735],[.15,2.668],[.178,2.665],[.176,2.61],[.146,2.555],[.12,2.52]])},
 oh:{x:0,n:120,v:1.1,c:OH,s:.0095,f:seg([[.09,2.5],[.115,2.4],[.12,2.33],[.12,2.25],[.12,2.19],[.09,2.155],[.08,2.08],[.08,2.0]])},
 mc:{x:.5,n:180,v:.75,c:ME,s:.0082,f:seg([[.035,3.0],[.042,2.55],[.044,2.4],[.05,2.33],[.1,2.28],[.108,2.27],[.1,2.24],[.05,2.235],[.1,2.21],[.108,2.23]])},
 pa:{n:90,v:.8,c:ME,s:.014,t:crv(PIPE_A,.04)},
 wd:{x:0,n:300,v:.6,c:ME,c2:MH,s:.0072,sec:1,f:u=>{const y=1.535-u*1.515;return[wall(y),y]}},
 wu:{x:0,n:80,v:1.2,c:ME,c2:MW,s:.0072,sec:1,f:u=>{const y=1.535+u*.43;return[wall(y),y]}},
 pb:{n:70,v:1.2,c:MW,s:.016,t:crv(PIPE_B,.05,1)},
 mw:{x:.5,n:50,v:1.4,c:MW,s:.011,f:seg([[.03,1.6],[.03,1.75],[.045,1.93]])},
 mh:{x:.5,n:60,v:1.6,c:MH,s:.0115,f:seg([[.045,1.93],[.077,1.965],[.077,2.02],[.06,2.075]])},
 du:{n:80,v:1.8,c:MH,s:.012,t:(()=>{const f=seg([[.47,2.08,-.01,.03],[.36,2.082,-.01,.03],[.2,2.082,-.01,.025],[.08,2.08,-.02,.03],[-.1,2.08,-.03,.03]]);return u=>f(u)})()},
 pt:{n:26,v:.9,c:MW,s:.009,t:crv(PIPE_T,.006)}};
const FN=1500,fg=spriteGeo({ip:new Float32Array(FN*4),ic:new Float32Array(FN*4)});for(const k of['ip','ic'])fg.attributes[k].setUsage(THREE.DynamicDrawUsage);
const fm=new THREE.Mesh(fg,mat(`attribute vec4 ip,ic;varying vec2 vQ;varying vec4 vK;void main(){${BB}vQ=position.xy;vK=ic;gl_Position=projectionMatrix*viewMatrix*vec4(ip.xyz+vec3(0.,${EY.toFixed(1)},0.)+(X*position.x+Y*position.y)*ip.w,1.);}`,`varying vec2 vQ;varying vec4 vK;void main(){float d=length(vQ);if(d>1.)discard;float z=sqrt(1.-d*d);vec3 c=vK.rgb*(.35+.75*z)+vec3(.9)*pow(max(dot(vec3(vQ,z),normalize(vec3(-.4,.6,.7))),0.),18.)*.8;gl_FragColor=vec4(c*1.25,smoothstep(1.,.8,d)*vK.a);}`,{transparent:true,depthWrite:false}));fm.frustumCulled=false;fm.renderOrder=6;scene.add(fm);
function flows(A){let i=0;const p=fg.attributes.ip.array,q=fg.attributes.ic.array;for(const k in A){const F=FL[k],a=A[k];if(a<.01)continue;for(let j=0;j<F.n&&i<FN;j++){const e=h01(j*3.7+F.n),f=h01(j*9.1+F.v*7),g=h01(j*5.3+2),u=((T*F.v*(F.sec?.7:1)*(.85+.3*e)+f)%1);let x,y,z;if(F.t){const r=F.t(u),t=e*6.283,m=Math.sqrt(g)*r[3];x=r[0]+Math.cos(t)*m*.7;y=r[1]+Math.sin(t)*m*.7;z=r[2]+Math.sin(t*2.3)*m}else{const r=F.f(u),sw=F.sec?0:0,ph=(e<.5?0:Math.PI)-(F.sec?g*.05:g*g*1.5)*(e<.5?1:-1)*1.+sw,jr=F.sec?0:(g-.5)*.022;x=F.x+(r[0]+jr)*Math.cos(ph);y=r[1]+(F.sec?0:(f-.5)*.012);z=-Math.abs((r[0]+jr)*Math.sin(ph))+.002}
   p.set([x,y,z,F.s*(.7+.6*g)],i*4);const c=F.c2?F.c.map((v,n)=>mix(v,F.c2[n],u)):F.c;q.set([c[0],c[1],c[2],a*Math.min(1,u*12,(1-u)*12)],i*4);i++}}fg.instanceCount=i;fg.attributes.ip.needsUpdate=fg.attributes.ic.needsUpdate=true}

/* ---------- lamps for the inside views ---------- */
const LP=[[-1.7,EY+2.9,2.3,7,9,8.6,8.2,0,0],[1.9,EY+1.0,2.1,7,3.2,4.2,5.4,0,0],[-.6,EY+3.7,-1.9,7,9,10,12,0,0],[1.6,EY+2.9,-1.3,6,8,6.4,4.6,0,0],[-1.8,EY+.3,1.0,6,2.4,2.8,3.4,0,0]];{const[a,g]=lampTex(LP);U.uLt.value=a;U.uGr.value=g}U.uHt.value=heightTex();
/* ---------- lens ---------- */
let T=0,expo=1;const tex=()=>V(null);
@@POST@@
@@AO@@
let main,b1,b2,b3,b4,a1,a2,W=0,Hh=0;
function size(w,h,ms){R.setPixelRatio(1);R.setSize(w,h,false);W=w;Hh=h;cam.near=.03;cam.aspect=w/h;main=rt(W,Hh,{depthBuffer:true,samples:ms});main.depthTexture=new THREE.DepthTexture(W,Hh,THREE.UnsignedIntType);const q=k=>[Math.max(1,W/k|0),Math.max(1,Hh/k|0)];b1=rt(...q(4));b2=rt(...q(4));b3=rt(...q(12));b4=rt(...q(12));a1=rt(...q(2));a2=rt(...q(2))}
const blur=(a,b,r)=>{mBlur.uniforms.t.value=a.texture;mBlur.uniforms.d.value.set(r/a.width,0);pass(mBlur,b);mBlur.uniforms.t.value=b.texture;mBlur.uniforms.d.value.set(0,r/a.height);pass(mBlur,a)};
function light(){const az=-108*Math.PI/180,el=19*Math.PI/180,c=Math.cos(el);U.uSun.value.set(Math.sin(az)*c,Math.sin(el),-Math.cos(az)*c);U.uSun0.value.copy(U.uSun.value);const t=optical(U.uSun.value);U.uSunCol.value.set(t[0]*20,t[1]*20,t[2]*20);U.uMoon.value.set(0,-1,0);U.uCloud.value=.42;U.uHaze.value=1.5;U.uMist.value=.25;pass(skyM,skyRT);pass(shM,shRT)}
let smKey='';function shadow(s){const u=U.uSun.value;lcam.left=lcam.bottom=-s;lcam.right=lcam.top=s;lcam.near=5;lcam.far=60;lcam.position.set(0,EY+1.2,0).addScaledVector(u,30);lcam.up.set(0,1,.01);lcam.lookAt(0,EY+1.2,0);lcam.updateProjectionMatrix();lcam.updateMatrixWorld();U.uSMat.value.multiplyMatrices(lcam.projectionMatrix,lcam.matrixWorldInverse);const v=scene.children.map(m=>m.visible);scene.children.forEach(m=>m.visible=v[scene.children.indexOf(m)]&&!!m.userData.cast);U.uPass.value=2;U.uSM.value=null;R.setRenderTarget(smRT);R.clear();R.render(scene,lcam);U.uSM.value=smRT.depthTexture;U.uPass.value=0;scene.children.forEach((m,i)=>m.visible=v[i])}
const fwd=V3(0,0,-1),pv=V3(0,0,0);
/* ---------- shots ---------- */
const ez=t=>{t=clamp(t,0,1);return t*t*(3-2*t)},eo=t=>1-(1-clamp(t,0,1))**3,L3=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)),ramp=(a,b,t)=>sstep(a,b,t);
const TL=await (await fetch('timeline.json')).json(),B=TL.beats,DUR=TL.dur,M_=TL.marks;
let S;const cm=(p,t,f)=>{cam.position.set(p[0],p[1]+EY,p[2]);cam.up.set(0,1,0);cam.lookAt(t[0],t[1]+EY,t[2]);cam.fov=f};
const orbit=(a,r,y,c=[0,0])=>[c[0]+Math.sin(a)*r,y,c[1]+Math.cos(a)*r];
@@SHOTS@@
function state(t){S={cut:9,inside:0,fire:0,frost:0,jk:0,mf:0,heat:0,gas:0,pbo:0,pbf:0,spin:0,fl:{},lab:[],shake:0,big:null,ex:1};let i=0;while(i<SH.length-1&&t>=SH[i+1].t)i++;const s=SH[i],e=i<SH.length-1?SH[i+1].t:DUR;s.go(clamp((t-s.t)/(e-s.t),0,1),t-s.t,t);return i}
let ang=0;
function render(t){T=t+3;U.uT.value=T;R.info.reset();PT=[];state(t);const ins=S.inside;for(const m of world)m.visible=!ins;back.visible=!!ins;U.uLampI.value=ins?1:0;
 if(ins){U.uSunCol.value.set(.0,.0,.0);U.uCity.value.set(0,0,0)}else{const q=optical(U.uSun.value);U.uSunCol.value.set(q[0]*20,q[1]*20,q[2]*20)}
 expo=(ins?.62:.8)*S.ex;const C=U.uC.value;C.x=S.cut<3?1:0;C.y=S.cut;U.uFrost.value=S.frost;U.uHeat.value=S.heat;U.uMf.value=S.mf;U.uJk.value=S.jk;const fk=.92+.08*Math.sin(t*61)*Math.sin(t*37);U.uFireL.value=S.fire*(ins?1.2:7)*fk;
 const th=t*S.spin;E.orot.material.uniforms.uM.value.makeRotationY(-th);E.frot.material.uniforms.uM.value.makeRotationY(-th*1.35);{const m=E.frot.material.uniforms.uM.value,a=new THREE.Matrix4().makeTranslation(-.5,0,0),b=new THREE.Matrix4().makeTranslation(.5,0,0);m.premultiply(b).multiply(a)}
 E.gas.visible=S.gas>.01&&S.cut<3;E.gas.material.uniforms.uG.value=S.gas;for(const m of E.pbo){m.visible=S.pbo>.01&&S.cut<3;m.material.uniforms.uG.value=S.pbo*fk}for(const m of E.pbf){m.visible=S.pbf>.01&&S.cut<3;m.material.uniforms.uG.value=S.pbf*fk}
 const pl=S.fire>.01;E.plume.visible=pl&&!(ins&&S.cut<3&&0);E.plume.material.uniforms.uG.value=S.fire*fk;E.core.visible=pl&&S.cut>3;E.core.material.uniforms.uG.value=S.fire*fk;flows(S.fl);
 if(S.shake){const k=S.shake*.00085,q=S.shake*.0016;cam.rotation.x+=k*Math.sin(t*71)+q*Math.sin(t*6.3+.4);cam.rotation.y+=k*Math.sin(t*59+1)+q*Math.sin(t*4.7+1.9);cam.rotation.z+=k*.8*Math.sin(t*47+2)+q*.6*Math.sin(t*3.9)}cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.getWorldDirection(fwd);
 if(!ins&&S.fire>.05){for(let i=0;i<54;i++){const e=h01(i*5.3),f=h01(i*3.7),g=h01(i*2.9),u=(t*.9+e)%1,a=f*6.283,r=.25+u*2.3;puff(Math.cos(a)*r,.12+u*1.0*(.3+g),Math.sin(a)*r,.45+u*.95,.9*S.fire*Math.min(1,u*9)*(1-u)**.7,e,.9,(1-u)**3*1.3*S.fire)}for(let i=0;i<90;i++){const e=h01(i*3.1),f=h01(i*7.7),g=h01(i*1.9),u=(t*.55+e)%1,a=f*6.283,r=.9+u*6.5;let zz=Math.sin(a)*r*.7;if(zz<-1.9)zz=-1.9-(zz+1.9)*.12;puff(Math.cos(a)*r,.3+u*3.4*(.4+g)*(zz>.6?.3:1),zz,.6+u*1.9,.95*S.fire*Math.min(1,u*7)*(1-u)**.8,e,.85,(1-u)**5*1.6*S.fire)}}
 if(S.frost>.3){for(let i=0;i<70;i++){const e=h01(i*2.3),f=h01(i*5.9),g=h01(i*8.1),u=(t*.42+e)%1,c=PIPE_A.getPointAt(f*.98);puff(c.x+(g-.5)*.1,EY+c.y-.04-u*.5,c.z+.06+(e-.5)*.08+u*.07,.04+u*.15,.8*S.frost*Math.min(1,u*6)*(1-u)**1.5,g,1)}for(let i=0;i<34;i++){const e=h01(i*4.3),f=h01(i*6.1),u=(t*.4+e)%1,a=f*6.283;puff(Math.cos(a)*.3,EY+1.5-u*.55,Math.sin(a)*(.32+u*.14),.045+u*.16,.75*S.frost*Math.min(1,u*6)*(1-u)**1.5,f,1)}}
 flushP();if(!ins&&!smKey){smKey='1';shadow(4.2)}
 R.setRenderTarget(main);R.clear();R.render(scene,cam);const tris=R.info.render.triangles;
 const o=mAO.uniforms;o.dT.value=main.depthTexture;o.pI.value.copy(cam.projectionMatrixInverse);o.pj.value=cam.projectionMatrix.elements[5];o.rs.value.set(W,Hh);pass(mAO,a1);blur(a1,a2,1);
 mDown.uniforms.t.value=main.texture;mDown.uniforms.px.value.set(1/W,1/Hh);mDown.uniforms.th.value=.7/expo;pass(mDown,b1);blur(b1,b2,1);mDown.uniforms.t.value=b1.texture;mDown.uniforms.px.value.set(1/b1.width,1/b1.height);mDown.uniforms.th.value=0;pass(mDown,b3);blur(b3,b4,1.3);blur(b3,b4,2.4);
 const q=mOut.uniforms;q.sp.value.set(0,0,0);q.t.value=main.texture;q.g1.value=b1.texture;q.g2.value=b3.texture;q.ao.value=a1.texture;q.ex.value=expo;q.tm.value=T%10;q.wm.value=ins?0:.12;pass(mOut,null);overlay(t);return tris}
@@OVERLAY@@
light();size(@W@,@H@,@MS@);window.film={pm,hAt,PTs:()=>PT,pt:()=>[PT.length,pg.instanceCount,pm.visible,PT[0]],render,DUR,OC,SH,R,S:()=>S};window.ready=1;
