/* ================= Panipat, 21 April 1526 : film scene ================= */
const V3=(x,y,z)=>new THREE.Vector3(x,y,z);
fillH((x,z)=>{const r=Math.hypot(x,z);return .9*(fbm(x*.02,z*.02,3)-.45)*sstep(8,60,Math.abs(z)+20)+.12*fbm(x*.16,z*.16,3)+sstep(400,3000,r)*14*fbm(x*.002,z*.002,3)+.05});
const scene=new THREE.Scene(),ground=land(`
  float g1=snz(p*13.).r,g2=snz(p*37.).g,near=exp(-D*.03)/(1.+pow(fp*70.,2.));float gr=smoothstep(.36,.62,fb(p*.11)+.25*(fb(p*.9)-.45));
  vec3 soil=mix(vec3(.25,.17,.1),vec3(.36,.265,.165),med)*(.75+.3*g1+.12*g2),straw=mix(vec3(.3,.235,.105),vec3(.21,.2,.08),snz(p*.05).r)*(.6+.5*g1+.35*snz(p*vec2(3.,22.)).r);
  float track=smoothstep(.42,.6,fb(p*vec2(.35,.12)+3.));c=mix(soil,straw,gr*(1.-track*.7));h=(g1*.03+g2*.012+gr*.03*snz(p*24.).r)*near+med*.12*exp(-D*.02);
  n=bmp(vW,n,h);vec3 o=lit(c,.95,0.,n,vW,sunShade(vW,n),ao);gl_FragColor=vec4(fog(o,vW),1.);`);
scene.add(ground,dome());U.uHt.value=heightTex();U.uLt.value=lampTex([])[0];U.uGr.value=lampTex([])[1];

/* smoke picture: four soft cloud shapes in one tile */
{const n=256,d=new Uint8Array(n*n*4);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const x=i/n,y=j/n,k=(j*n+i)*4,w=(a,b)=>{const u=x*a,v=y*a,f=(p,q)=>fbm(p*1+b,q*1+b*2,5);const sx=x,sy=y;return mix(mix(f(u,v),f(u-a,v),sx),mix(f(u,v-a),f(u-a,v-a),sx),sy)};d[k]=clamp((w(6,3)-.22)*400,0,255);d[k+1]=clamp((w(11,40)-.22)*400,0,255);d[k+3]=255}const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;U.uSmk=V(t)}

/* ---------- crowds: thousands of skinned figures posed on the graphics side ---------- */
const TL=new THREE.TextureLoader(),tx=async u=>{const t=await TL.loadAsync(u);t.anisotropy=8;return t};
const man=await (await fetch('manifest.json')).json(),AS={};
const crowdV=`precision highp float;attribute vec4 aJ,aW,aC,iA,iB,iC;attribute vec2 iD;attribute float aP;uniform sampler2D uBn;varying vec3 vW,vN,vR0;varying vec4 vC,vI;varying vec2 vU;varying float vP;
void bn(float j,float f,float w,inout vec4 a,inout vec4 b,inout vec4 c){ivec2 q=ivec2(int(j)*3,int(f));a+=w*texelFetch(uBn,q,0);b+=w*texelFetch(uBn,q+ivec2(1,0),0);c+=w*texelFetch(uBn,q+ivec2(2,0),0);}
void main(){vP=aP;vC=aC;vU=uv;vI=iC;vR0=position;float n=abs(iD.y),f=iB.z,f0=floor(f),k=f-f0,f1=f0+1.;if(iD.y>0.){f0=mod(f0,n);f1=mod(f1,n);}else{f0=clamp(f0,0.,n-1.);f1=clamp(f1,0.,n-1.);}f0+=iD.x;f1+=iD.x;
 int m=int(iC.y+.5),pt=int(aP+.5);if(pt>0&&((m>>(pt-1))&1)==0){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec4 a=vec4(0.),b=a,c=a;for(int i=0;i<4;i++){float w=aW[i];if(w<.004)continue;bn(aJ[i],f0,w*(1.-k),a,b,c);bn(aJ[i],f1,w*k,a,b,c);}
 vec4 q=vec4(position,1.);vec3 p=vec3(dot(a,q),dot(b,q),dot(c,q))*iA.w,nn=vec3(dot(a.xyz,normal),dot(b.xyz,normal),dot(c.xyz,normal));
 float cp=cos(iB.y),sp=sin(iB.y),cy=cos(iB.x),sy=sin(iB.x);p.yz=mat2(cp,sp,-sp,cp)*p.yz;nn.yz=mat2(cp,sp,-sp,cp)*nn.yz;p.xz=mat2(cy,-sy,sy,cy)*p.xz;nn.xz=mat2(cy,-sy,sy,cy)*nn.xz;
 vW=p+iA.xyz;vN=nn;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`;
const crowdF=`uniform sampler2D uA,uB;varying vec3 vW,vN,vR0;varying vec4 vC,vI;varying vec2 vU;varying float vP;
vec3 pal(float s,float f){float k=fract(s*7.31)*6.;if(f<.5)return k<1.?vec3(.045,.085,.17):k<2.?vec3(.06,.14,.1):k<3.?vec3(.3,.27,.21):k<4.?vec3(.21,.05,.04):k<5.?vec3(.16,.12,.075):vec3(.09,.1,.12);return k<1.?vec3(.42,.17,.03):k<2.?vec3(.36,.05,.035):k<3.?vec3(.4,.35,.26):k<4.?vec3(.34,.24,.07):k<5.?vec3(.27,.12,.05):vec3(.38,.3,.2);}
void main(){PASS vec3 n=normalize(gl_FrontFacing?vN:-vN),c=vC.rgb;float ro=.85,me=0.,D=distance(vW,cameraPosition),s=vI.x,fc=vI.z,fd=1./(1.+D*.06),h=0.;
 if(vC.a<-2.5&&vC.r>5.){float g=smoothstep(.96,1.02,vR0.z)*(.7+.3*sin(uT*23.));gl_FragColor=vec4(mix(vec3(.03,.025,.02),vec3(5.,1.5,.25),g),1.);return;}
 if(vC.a>-1.5&&vC.a<-.5){
#ifdef MAN
  vec3 t=vC.r<.5?texture2D(uA,vU).rgb:texture2D(uB,vU).rgb;t*=t;float mx=max(t.r,max(t.g,t.b)),mn=min(t.r,min(t.g,t.b)),cl=vC.r<.5?smoothstep(.62,.38,(mx-mn)/max(mx,.01))*smoothstep(.05,.2,mx):0.;
  vec3 coat=pal(s,fc);if(vR0.y<.5)coat=mix(vec3(.36,.32,.26),pal(s+.37,fc),.3);float fo=mx*1.25;c=mix(t*vec3(.86,.8,.74)*(.8+.3*fract(s*3.7)),coat*fo,cl);
  float seam=0.;if(vR0.y>.5){float ed=smoothstep(.03,.012,abs(vR0.x+.03))*step(.0,vR0.z)+smoothstep(.02,.0,abs(vR0.y-.56));c=mix(c,vec3(.4,.28,.1),cl*ed*.6);}
  float ml=mod(floor(vI.y/256.),2.)*smoothstep(.93,.96,vR0.y)*cl;if(ml>.01){vec2 r=vec2(vR0.x+vR0.z,vR0.y)*78.;float w=.5+.5*sin(r.x*3.14+3.14*mod(floor(r.y),2.))*sin(r.y*3.14);w=mix(.5,w,fd*fd);c=mix(c,vec3(.27,.27,.28)*(.45+.8*w),ml);me=.8*ml;ro=mix(ro,.42,ml);h=w*.004*fd*ml;}
  if(vC.r<.5&&vR0.y<.4&&cl<.5)c=vec3(.075,.04,.022)*(.6+mx);h+=mx*.01*fd*cl;ro=mix(.55,ro,max(cl,ml));
  c=mix(c,vec3(.33,.24,.15),smoothstep(.75,.0,vR0.y)*.55);
#else
  vec3 t=vC.r<.5?texture2D(uA,vU).rgb:texture2D(uB,vU).rgb;t*=t;float k=fract(s*5.17);vec3 tn=k<.3?vec3(1.5,1.4,1.3):k<.55?vec3(.62,.58,.6):k<.8?vec3(2.1,1.65,1.2):vec3(3.4,3.5,3.7);c=t*1.9*tn;if(vI.w>.5)c=t*mix(vec3(1.),vec3(2.4,2.6,2.9),step(.4,k))*1.15;ro=.6;
  c=mix(c,vec3(.33,.24,.15),smoothstep(.8,.0,vR0.y)*.4);
#endif
 }
 else if(vC.r<-4.5){vec2 u=vU;vec3 b=fract(s*3.3)<.5?vec3(.34,.035,.03):vec3(.05,.07,.2);float e=min(min(u.x,1.-u.x)*3.2,min(u.y,1.-u.y)*2.4);if(vC.g>.5)e=min(min(u.x,1.-u.x),1.-u.y)*1.6;float bd=smoothstep(.13,.12,e)*smoothstep(.03,.04,e);vec2 g=fract(u*vec2(16.,14.))-.5;float dm=smoothstep(.2,.16,abs(g.x)+abs(g.y));
  c=mix(b*1.15,vec3(.5,.34,.1),max(bd*(.55+.45*step(.0,sin((u.x+u.y)*160.))),dm*step(.17,e)*.75));if(e<.03)c=vec3(.42,.3,.1);c*=.75+.5*snz(vR0.xz*9.+vR0.y*7.).r;h=(snz(vR0.xz*6.+vR0.y*4.).r*.03+fb(vR0.zy*2.4)*.06)*fd;ro=1.;c=mix(c,vec3(.33,.24,.15),smoothstep(1.7,1.,vR0.y)*.35);}
 else if(vC.r<-3.5){vec3 q=vR0;vec3 bl=pow(abs(n),vec3(3.));bl/=bl.x+bl.y+bl.z;
  float a=snz(q.zy*26.).r*.5+snz(q.zy*vec2(11.,34.)).g*.5,b=snz(q.xy*26.).r*.5+snz(q.xy*vec2(12.,36.)).g*.5,w=mix(b,a,bl.x),bg=fb(q.zy*2.6+q.x*3.);float cr=abs(snz(vec2(q.z*9.+bg*3.,q.y*22.)).b-.5)*2.;w=w*.65+.35*smoothstep(0.,.35,cr);
  c=mix(vec3(.085,.075,.068),vec3(.2,.178,.158),w*.7+bg*.35);float pk=smoothstep(.45,.75,fb(q.xy*5.+q.z*4.))*(smoothstep(.55,1.,vC.g)*.6+smoothstep(2.35,2.6,q.z)*.5);c=mix(c,vec3(.27,.17,.14),pk*.6);
  h=w*.022*fd;c=mix(c,vec3(.34,.25,.16),smoothstep(1.3,.1,q.y)*.55+smoothstep(.6,1.,n.y)*.2);ro=.82;}
 else if(vC.r<-1.5){float r=length(vR0-vec3(.51,1.12,.05));c=mix(vec3(.12,.05,.028),vec3(.05,.035,.03),step(.5,fract(s*9.1)));c*=.7+.6*snz(vR0.xy*40.).r;ro=.4;}
 else if(vC.r<-.5){c=(vC.b>.5?pal(s+.61,1.-fc):mix(pal(s+.23,fc),vec3(.44,.4,.32),step(.55,fract(s*4.3))))*vC.g*(.7+.6*snz(vR0.xz*34.+vR0.y*40.).r);h=snz(vec2(atan(vR0.x,vR0.z)*9.,vR0.y*70.)).r*.006*fd;}
 else{me=clamp(vC.a,0.,1.);ro=me>.1?.34+.25*snz(vR0.xy*21.+vR0.z*9.).r:.75;c*=.75+.45*snz(vR0.xz*30.+vR0.y*26.).r;}
 if(h>0.)n=bmp(vW,n,h);float gy=texture2D(uHt,wuv(vW.xz)).r;vec3 o=lit(c,ro,me,n,vW,sunShade(vW,n),mix(.5,1.,smoothstep(0.,1.2,vW.y-gy)));
 vec3 v=normalize(vW-cameraPosition);o+=c*(1.-me)*uSunCol*pow(1.-abs(dot(v,n)),3.)*pow(max(dot(v,uSun),0.),2.)*.12;gl_FragColor=vec4(fog(o,vW),1.);}`;
for(const [k,cap,a,b] of[['man',[90,500,2600],'man_body.jpg','man_head.jpg'],['horse',[40,120,300],'horse.jpg','reins.jpg'],['bull',[14,30,30],'bull.jpg','bull.jpg'],['elephant',[10,24,60],'bull.jpg','bull.jpg']]){
  const M_=man[k],buf=await (await fetch(k+'.bin')).arrayBuffer(),[to,tw,th]=M_.tex,td=new Float32Array(buf,to,tw*th*4),t=new THREE.DataTexture(td,tw,th,THREE.RGBAFormat,THREE.FloatType);t.needsUpdate=true;
  const mt=mat(crowdV,crowdF,{side:THREE.DoubleSide},{uBn:V(t),uA:V(await tx(a)),uB:V(await tx(b))});if(k==='man')mt.defines={MAN:1};
  const L=M_.lods.map((l,i)=>{const g=new THREE.InstancedBufferGeometry(),ib=new THREE.InterleavedBuffer(new Float32Array(buf,l.v[0],l.v[1]*21),21);[['position',3,0],['normal',3,3],['uv',2,6],['aJ',4,8],['aW',4,12],['aC',4,16],['aP',1,20]].forEach(q=>g.setAttribute(q[0],new THREE.InterleavedBufferAttribute(ib,q[1],q[2])));g.setIndex(new THREE.BufferAttribute(new Uint32Array(buf,l.i[0],l.i[1]),1));
    const at={iA:4,iB:4,iC:4,iD:2},A={};for(const n in at){A[n]=new THREE.InstancedBufferAttribute(new Float32Array(cap[i]*at[n]),at[n]);A[n].setUsage(THREE.DynamicDrawUsage);g.setAttribute(n,A[n])}const m=new THREE.Mesh(g,mt);m.frustumCulled=false;m.userData.cast=i<2?1:0;scene.add(m);return{g,A,cap:cap[i],n:0}});
  AS[k]={M:M_,L,td,tw,bi:Object.fromEntries(M_.bones.map((b,i)=>[b[0],i])),nb:M_.bones.length+1}}
const LD={man:[13,42],horse:[22,60],bull:[25,60],elephant:[34,95]},KIT={turban:1,helmet:2,shield:4,spear:8,gun:16,sword:32,match:64,mail:256,cloth:1,howdah:2};
const wrapA=a=>Math.atan2(Math.sin(a),Math.cos(a)),fwd=V3(0,0,-1);let camHalf=1;
function put(k,x,y,z,yaw,clip,ph,o={}){const a=AS[k],dx=x-cam.position.x,dz=z-cam.position.z,d=Math.hypot(dx,dz);if(d>14&&(dx*fwd.x+dz*fwd.z)/d<camHalf)return null;let q=d<LD[k][0]?0:d<LD[k][1]?1:2;if(o.lod!=null)q=Math.max(q,o.lod);const l=a.L[q];if(l.n>=l.cap)return null;const i=l.n++,c=a.M.clips[clip],s=o.scale||1;l.A.iA.array.set([x,y,z,s],i*4);const f=o.once?clamp(ph,0,1)*(c[1]-1):(ph-Math.floor(ph))*c[1];l.A.iB.array.set([yaw,o.pitch||0,f,0],i*4);l.A.iC.array.set([o.seed??.5,o.mask||0,o.side||0,o.tex||0],i*4);l.A.iD.array.set([c[0],o.once?-c[1]:c[1]],i*2);return{a,c,f:Math.min(f|0,c[1]-1),x,y,z,yaw,s,pitch:o.pitch||0,d}}
/* point carried by a bone of a placed animal */
function ride(h,bone,p){const {a,c,f}=h,o=((c[0]+f)*a.tw+a.bi[bone]*3)*4,t=a.td,r=[0,1,2].map(k=>(t[o+k*4]*p[0]+t[o+k*4+1]*p[1]+t[o+k*4+2]*p[2]+t[o+k*4+3])*h.s),cp=Math.cos(h.pitch),sp=Math.sin(h.pitch),y=r[1]*cp-r[2]*sp,z=r[1]*sp+r[2]*cp,cy=Math.cos(h.yaw),sy=Math.sin(h.yaw);return[h.x+r[0]*cy+z*sy,h.y+y,h.z-r[0]*sy+z*cy,Math.atan2(t[o+9],t[o+10])]}
const h01=n=>{const s=Math.sin(n*127.1+3.3)*43758.5453;return s-Math.floor(s)};
function elephant(x,z,yaw,clip,ph,sd,o={}){const y=hAt(x,z)-.02,h=put('elephant',x,y,z,yaw,clip,ph,{seed:sd,mask:3,scale:1.06,...o});if(!h)return;if(h.d>140)return h;const s=h.s,m=ride(h,'Neck',[0,2.2,1.02]);put('man',m[0],m[1],m[2],yaw,'ride',ph*.9+sd,{seed:sd+.1,side:1,mask:KIT.turban,pitch:m[3]*.6});
  for(const[a,b,cl,k]of[[-.28,.12,'march',KIT.turban|KIT.spear|KIT.shield],[.3,-.05,'idle',KIT.helmet|KIT.spear|KIT.mail],[0,-.75,'march',KIT.turban|KIT.spear]]){const q=ride(h,'Spine',[a,3.04,b]);put('man',q[0],q[1],q[2],yaw+(h01(sd+a)-.5)*.5,cl,ph*.0+sd,{seed:sd+a+b,side:1,mask:k,pitch:q[3]*.8,scale:.96})}return h}
function horse(x,z,yaw,clip,ph,sd,o={}){const y=hAt(x,z),h=put('horse',x,y,z,yaw,clip,ph,{seed:sd,scale:1.0,...o});if(!h)return;const q=ride(h,'horse_Spine1',[0,.80,-.06]);put('man',q[0],q[1],q[2],yaw,'ride',ph*.5+sd,{seed:sd+.2,side:o.side||0,mask:o.kit??(KIT.helmet|KIT.sword|KIT.mail|KIT.shield),pitch:clip==='gallop'?.16:0});return h}

/* ---------- dust, smoke and fire ---------- */
const PN=700,pg=spriteGeo({ip:new Float32Array(PN*4),ic:new Float32Array(PN*4)});for(const k of['ip','ic'])pg.attributes[k].setUsage(THREE.DynamicDrawUsage);
const pm=new THREE.Mesh(pg,mat(`attribute vec4 ip,ic;varying vec2 vQ;varying vec4 vK;varying vec3 vW;void main(){${BB}vQ=position.xy;vK=ic;float a=ic.y*6.283,c=cos(a),s=sin(a);vec2 q=mat2(c,s,-s,c)*position.xy;vW=ip.xyz+(X*q.x+Y*q.y*.8)*ip.w;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
 `uniform sampler2D uSmk;varying vec2 vQ;varying vec4 vK;varying vec3 vW;void main(){float r=length(vQ);if(r>1.)discard;vec2 u=vQ*.23+vec2(vK.y*7.1,vK.y*3.3);float k=texture2D(uSmk,u+vec2(0.,uT*.006)).r,k2=texture2D(uSmk,u*1.9-uT*.01).g;float d=mix(k,k2,.38);
  if(vK.z>1.5){float f=smoothstep(1.,.0,r*1.25+(.5-d)*1.1);gl_FragColor=vec4(mix(vec3(1.,.3,.05),vec3(1.,.86,.55),f)*f*f*vK.w,0.);return;}
  float a=smoothstep(1.,.12,r+(.52-d)*1.05)*vK.x;float near=smoothstep(.8,5.,distance(vW,cameraPosition));a*=near;vec3 v=normalize(vW-cameraPosition);float ph=.055+.2*pow(max(dot(v,uSun),0.),5.)+.05*max(dot(v,uSun),0.);
  float lt=texture2D(uSmk,u+uSun.xy*vec2(.05,.05)).r;float sh=clamp(.62+(d-lt)*1.8,.2,1.35);vec3 al=mix(vec3(.8,.62,.44),vec3(.82,.8,.78),vK.z);
  vec3 c=al*(uSunCol*ph*sh+sky(vec3(0.,1.,0.))*.42+sky(normalize(vec3(uSun.x,.15,uSun.z)))*.12)+vec3(1.,.42,.12)*vK.w*(.4+d);gl_FragColor=vec4(fog(c,vW)*a,a);}`,{transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor},{uSmk:U.uSmk}));pm.frustumCulled=false;pm.renderOrder=9;scene.add(pm);
let PT=[];const puff=(x,y,z,s,a,sd,w=0,g=0)=>{if(a>.004)PT.push([x,y,z,s,a,sd,w,g])};
function flushP(){for(const p of PT)p[8]=(p[0]-cam.position.x)*fwd.x+(p[1]-cam.position.y)*fwd.y+(p[2]-cam.position.z)*fwd.z;PT=PT.filter(p=>p[8]>-p[3]).sort((a,b)=>b[8]-a[8]).slice(-PN);PT.forEach((p,i)=>{pg.attributes.ip.array.set(p.slice(0,4),i*4);pg.attributes.ic.array.set(p.slice(4,8),i*4)});pg.instanceCount=PT.length;pg.attributes.ip.needsUpdate=pg.attributes.ic.needsUpdate=true}
/* foot dust trailing something that moves: vx,vz is its speed */
function trail(x,z,vx,vz,sz,al,sd,n=5,life=2.2){for(let i=0;i<n;i++){const ph=(T/life+i/n+h01(sd+i)),k=Math.floor(ph),u=ph-k,e=h01(sd*3+i*7+k),f=h01(sd+i*3+k*5);puff(x-vx*u*life+(e-.5)*sz,hAt(x,z)+.15+u*sz*.75,z-vz*u*life+(f-.5)*sz,sz*(.45+1.1*u),al*Math.sin(Math.min(1,u*5)*1.57)*(1-u)**1.4,e)}}
function haze(cx,cz,w,d,n,sz,al,sd,y=1){for(let i=0;i<n;i++){const u=h01(sd+i*1.7),v=h01(sd+i*2.9),k=h01(sd+i*4.1);puff(cx+(((u+T*.006*(.5+k))%1)-.5)*w,y+k*sz*.5,cz+(v-.5)*d,sz*(.6+k),al*(.5+.5*k),k)}}
function cannonFx(x,y,z,dx,dz,t,sd,big=1){if(t<0)return;if(t<.16){const f=1-t/.16;for(let i=0;i<5;i++)puff(x+dx*(.4+i*.55),y+i*.02,z+dz*(.4+i*.55),(.95-i*.12)*big*(1+t*4),1,h01(sd+i),2,46*f)}
  for(let i=0;i<22;i++){const e=h01(sd+i),f=h01(sd+i*3.3),g=h01(sd+i*5.7),v=(2+9*e)*big,s=1-Math.exp(-t*3.2),l=v*s*.62;puff(x+dx*l+(f-.5)*l*.55+t*.35,y+(g-.35)*l*.35+t*.22*e,z+dz*l+(g-.5)*l*.4,(.3+1.15*s+t*.3)*(.7+.6*f)*big,.5*Math.min(1,t*14)*Math.exp(-t*.42),e,1,t<.35?(1-t/.35)*3.5*(1-e):0)}
  for(let i=0;i<8;i++){const e=h01(sd+i*9.1),s=1-Math.exp(-t*2.5);puff(x+(e-.5)*4*s,.2+s*.4,z+dz*s*2.5*e,(.4+1.1*s),.28*Math.min(1,t*9)*Math.exp(-t*.7),e)}}
function burst(x,z,t,sd,big=1){if(t<0)return;const y=hAt(x,z);if(t<.12)puff(x,y+.4,z,1.6*big,1,.3,2,26*(1-t/.12));for(let i=0;i<34;i++){const e=h01(sd+i*1.3),a=h01(sd+i*2.7)*6.283,g=h01(sd+i*4.9),v=(4+11*e)*big,hs=(1-Math.exp(-t*2.4))/2.4,r=v*(.28+.3*g)*hs;puff(x+Math.cos(a)*r,Math.max(y+.1,y+v*.95*hs*(1.15-g*.7)-1.9*t*t*.55*(1-Math.exp(-t))),z+Math.sin(a)*r,(.35+1.5*(1-Math.exp(-t*2))+t*.35)*(.6+.8*g)*big,.85*Math.min(1,t*16)*Math.exp(-t*(.55+.4*e)),e,g*.12)}}

/* ---------- carts, guns, shields ---------- */
function wheel(b,x,y,z,r,c){for(const k of[0]){const g=new THREE.TorusGeometry(r,.055,7,30);g.su=[6.28*r,.3];b.add(g,x,y,z,M.wood,c,0,Math.PI/2);const g2=new THREE.TorusGeometry(r+.045,.018,5,30);g2.su=[6,1];b.add(g2,x,y,z,M.rust,[.16,.15,.14],0,Math.PI/2)}b.cyl(.12,.12,.3,x,y,z,M.wood,c,12,0,0,Math.PI/2);for(let i=0;i<10;i++){const a=i*.6283;b.rod([x,y,z],[x,y+Math.cos(a)*r,z+Math.sin(a)*r],.028,M.wood,c,6)}}
const lineB=new Build(),Wo=[.2,.125,.07],Wd=[.13,.08,.045],guns=[];
for(let k=-6;k<=6;k++){const x=k*9+(k&1)*.6,y=hAt(x,0);lineB.at(x,y,0,(h01(k)-.5)*.1);
  for(const s of[-1,1])wheel(lineB,s*.95,.72,0,.68,Wo);lineB.box(1.6,.12,3.1,0,.86,.1,M.wood,Wo);for(const s of[-1,1]){lineB.box(.07,.55,3.1,s*.8,1.18,.1,M.wood,Wd);for(let i=0;i<5;i++)lineB.box(.09,.75,.09,s*.84,1.15,-1.3+i*.7,M.wood,Wo)}lineB.box(1.6,.7,.07,0,1.25,-1.45,M.wood,Wd);lineB.rod([-.5,.8,1.6],[-.12,.55,4],.055,M.wood,Wo,8);lineB.rod([.5,.8,1.6],[.12,.55,4],.055,M.wood,Wo,8);
  for(let i=0;i<5;i++)lineB.box(.62+h01(k+i)*.3,.38,.5,(h01(k*3+i)-.5)*.8,1.12+(i>2?.36:0),-.9+i%3*.75,M.cloth,[[.3,.22,.13],[.24,.18,.11],[.33,.27,.18]][i%3],0,h01(i+k)*.8);
  /* hide ropes joining cart to cart */
  if(k<6){lineB.at(0,0,0);const x2=(k+1)*9+((k+1)&1)*.6;for(const[h,o]of[[.75,0],[1.25,-.25]]){let P0=null;for(let i=0;i<=12;i++){const t=i/12,p=[mix(x+.95,x2-.95,t),hAt(mix(x,x2,t),0)+h-.34*4*t*(1-t)*(.7+h01(k)*.5),-.3+o];if(P0)lineB.rod(P0,p,.032,M.cloth,[.24,.17,.1],6);P0=p}}}
  if(k&1)guns.push(x+4.4);else for(const o of[3.1,5.9]){const mx=x+o,my=hAt(mx,-.9);lineB.at(mx,my,-.7,(h01(k+o)-.5)*.2);for(let i=0;i<5;i++)lineB.box(.27,1.32+h01(i+k*2)*.08,.07,-.56+i*.28,.68,0,M.wood,Wo,-.16);lineB.box(1.45,.09,.08,0,.4,.07,M.wood,Wd,-.16);lineB.box(1.45,.09,.08,0,1.05,-.04,M.wood,Wd,-.16);lineB.rod([0,.95,.05],[0,0,.85],.04,M.wood,Wo,6)}}
/* banners behind the line */
for(let k=-5;k<=5;k++){const x=k*11+3,z=9+h01(k)*5,y=hAt(x,z);lineB.at(x,y,z);lineB.rod([0,0,0],[0,5.2,0],.035,M.wood,Wd,7);lineB.ball(.09,0,5.25,0,M.rust,[.5,.38,.12],10);const g=new THREE.PlaneGeometry(1.9,1.15,16,4),p=g.attributes.position;for(let i=0;i<p.count;i++){const u=p.getX(i)+.95;p.setY(i,p.getY(i)*(1-u*.22));p.setZ(i,Math.sin(u*3.4+k)*.17*u);p.setX(i,-u)}g.computeVertexNormals();g.su=[2,1];lineB.add(g,0,4.5,0,M.cloth,[[.05,.2,.1],[.32,.05,.04],[.4,.34,.2]][(k+9)%3])}
scene.add(lineB.mesh());
const gunM=guns.map((x,i)=>{const b=new Build(),Br=[.36,.24,.1];b.at(0,0,0);for(const s of[-1,1])wheel(b,s*.62,.6,0,.56,Wo);b.box(1.3,.12,.14,0,.6,0,M.wood,Wd);for(const s of[-1,1]){b.box(.12,.3,2.3,s*.24,.62,.75,M.wood,Wo,-.17);b.box(.13,.34,.5,s*.24,.82,-.05,M.wood,Wo);b.box(.14,.05,2.2,s*.24,.79,.75,M.rust,[.16,.15,.14],-.17)}b.box(.5,.12,.14,0,.45,1.6,M.wood,Wd);
  const pr=[[.001,-1.28],[.1,-1.28],[.115,-1.24],[.115,-1.12],[.09,-1.1],[.095,-.7],[.112,-.68],[.112,-.62],[.1,-.6],[.112,-.05],[.13,-.03],[.13,.04],[.118,.06],[.128,.5],[.15,.52],[.15,.6],[.125,.63],[.05,.68],[.055,.74],[.001,.79]].map(q=>new THREE.Vector2(q[0],q[1])),g=new THREE.LatheGeometry(pr,26);g.su=[.8,2];b.add(g,0,.98,-.1,M.rust,Br,Math.PI/2+.035);b.cyl(.052,.052,.02,0,1.026,-1.39,M.paint,[.003,.003,.003],16,Math.PI/2);
  const m=b.mesh();const off=V(V3(x,hAt(x,-.6),-.6));m.material=solid.clone();m.material.uniforms={...solid.uniforms,uOff:off};m.material.vertexShader=solid.vertexShader.replace('void main(){vW=position;','uniform vec3 uOff;void main(){vW=position+uOff;').replace('vec4(position,1.)','vec4(vW,1.)');m.userData.off=off;m.userData.x=x;scene.add(m);return m});

/* straw tufts round the camera, and scrub trees on the horizon */
{const g=new THREE.InstancedBufferGeometry(),n=15000,Bl=9;g.setAttribute('position',new THREE.Float32BufferAttribute(Array.from({length:Bl},()=>[[-1,0,0],[1,0,0],[0,1,0]]).flat(2),3));const bl=[];for(let i=0;i<Bl;i++){const v=[rnd()-.5,rnd()-.5,rnd(),.5+rnd()*.6];for(let k=0;k<3;k++)bl.push(...v)}g.setAttribute('bl',new THREE.Float32BufferAttribute(bl,4));const o=new Float32Array(n*4);for(let i=0;i<o.length;i++)o[i]=rnd();g.setAttribute('ip',new THREE.InstancedBufferAttribute(o,4));g.instanceCount=n;
 const m=new THREE.Mesh(g,mat(`attribute vec4 ip,bl;uniform vec3 uEye;varying vec3 vW;varying float vH,vR;void main(){float S=62.;vec2 q=mod(ip.xy*S+bl.xy*.3-uEye.xz,S)-S*.5;float d=length(q);vec2 w=q+uEye.xz;float ht=texture2D(uHt,wuv(w)).r;float k=smoothstep(S*.5,S*.3,d)*smoothstep(.4,.62,fb(w*.11)+.25*(fb(w*.9)-.45)+ip.z*.1);float h=(.12+ip.w*ip.w*.34)*k*bl.w,a=fract(ip.z+bl.z)*6.283;vec3 p=vec3(position.x*(.006+d*.0007),position.y*h,(.3+bl.z*.7)*position.y*h);p.x+=(snz(w*.3+uT*1.3).r-.4)*position.y*h*.5;p.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*p.xz;vH=position.y;vR=ip.w;vW=vec3(w.x,ht-.02,w.y)+p;gl_Position=k<.05?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(vW,1.);}`,
 `varying vec3 vW;varying float vH,vR;void main(){PASS vec3 v=normalize(vW-cameraPosition),n=vec3(0.,1.,0.),a=mix(vec3(.2,.16,.07),vec3(.5,.39,.19),vH)*(.7+.5*vR);float s=sunShade(vW,n);vec3 o=lit(a,.9,0.,n,vW,s,mix(.5,1.,vH));o+=a*uSunCol*s*pow(max(dot(v,uSun),0.),3.)*.3*vH;gl_FragColor=vec4(fog(o,vW),1.);}`,{side:THREE.DoubleSide},{uEye:V(cam.position)}));m.frustumCulled=false;scene.add(m)}
{const l=[];for(let i=0;i<420;i++){const a=rnd()*6.283,r=330+rnd()*900,x=Math.cos(a)*r,z=Math.sin(a)*r,s=2+rnd()*3.6;for(let k=0;k<3;k++)l.push(x+(rnd()-.5)*s*1.6,hAt(x,z)+s*(.8+rnd()*.5),z+(rnd()-.5)*s*1.6,s*(.6+rnd()*.5))}for(const m of rocks(l,2,'vec3(.075,.08,.035)')){m.userData.cast=0;scene.add(m)}}

/* ---------- light and lens ---------- */
let T=0,expo=1;const wm=.5;
@@POST@@
@@AO@@
let main,b1,b2,b3,b4,a1,a2,W=0,Hh=0;
function size(w,h,ms){R.setPixelRatio(1);R.setSize(w,h,false);W=w;Hh=h;cam.aspect=w/h;main=rt(W,Hh,{depthBuffer:true,samples:ms});main.depthTexture=new THREE.DepthTexture(W,Hh,THREE.UnsignedIntType);const q=k=>[Math.max(1,W/k|0),Math.max(1,Hh/k|0)];b1=rt(...q(4));b2=rt(...q(4));b3=rt(...q(12));b4=rt(...q(12));a1=rt(...q(2));a2=rt(...q(2))}
const blur=(a,b,r)=>{mBlur.uniforms.t.value=a.texture;mBlur.uniforms.d.value.set(r/a.width,0);pass(mBlur,b);mBlur.uniforms.t.value=b.texture;mBlur.uniforms.d.value.set(0,r/a.height);pass(mBlur,a)};
let lk='';
function light(az,el,ex,mist){const k=az+','+el;expo=ex;U.uMist.value=mist;if(k===lk)return;lk=k;az*=Math.PI/180;el*=Math.PI/180;const c=Math.cos(el);U.uSun.value.set(Math.sin(az)*c,Math.sin(el),-Math.cos(az)*c);U.uSun0.value.copy(U.uSun.value);const t=optical(U.uSun.value);U.uSunCol.value.set(t[0]*20,t[1]*20,t[2]*20);U.uMoon.value.set(0,-1,0);U.uCloud.value=.3;U.uHaze.value=2.6;pass(skyM,skyRT);pass(shM,shRT)}
function shadow(F,s){const u=U.uSun.value;lcam.left=lcam.bottom=-s;lcam.right=lcam.top=s;lcam.near=10;lcam.far=600;const q=s*2/2048;lcam.position.set(Math.round(F[0]/q)*q,F[1],Math.round(F[2]/q)*q);const c=lcam.position.clone();lcam.position.addScaledVector(u,250);lcam.up.set(0,1,.01);lcam.lookAt(c);lcam.updateProjectionMatrix();lcam.updateMatrixWorld();U.uSMat.value.multiplyMatrices(lcam.projectionMatrix,lcam.matrixWorldInverse);
  const v=scene.children.map(m=>m.visible);scene.children.forEach(m=>m.visible=!!m.userData.cast);U.uPass.value=2;U.uSM.value=null;R.setRenderTarget(smRT);R.clear();R.render(scene,lcam);U.uSM.value=smRT.depthTexture;U.uPass.value=0;scene.children.forEach((m,i)=>m.visible=v[i])}
const tv=V3(0,0,0),pv=V3(0,0,0);

/* ---------- the six shots ---------- */
const ez=t=>t*t*(3-2*t),line3=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
function look(p,t,fov,shake=0){cam.position.set(...p);cam.fov=fov;cam.up.set(0,1,0);cam.lookAt(...t);if(shake){const s=shake*.012;cam.rotation.x+=s*Math.sin(T*61);cam.rotation.y+=s*Math.sin(T*47+1);cam.rotation.z+=s*.7*Math.sin(T*53+2)}cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.getWorldDirection(fwd);camHalf=Math.cos(Math.min(1.5,Math.atan(Math.tan(fov*.00873)*cam.aspect)*1.12+.12))}
function gunsAt(f){for(const m of gunM){const t=f(m.userData.x),r=t>0?.95*(1-Math.exp(-t*9))*Math.exp(-Math.max(0,t-.5)*.5):0;m.userData.off.value.set(m.userData.x,hAt(m.userData.x,-.6),-.6+r)}}
function baburLine(fire,near=999){ /* gun crews, matchlockmen, reserves */
  for(const m of gunM){const x=m.userData.x,i=m.userData.x|0,t=fire(x),y=z=>hAt(x,z);put('man',x+.95,hAt(x+.95,1.35),1.35,Math.PI-.32,'linstock',clamp(.45+t*.4,0,1),{once:1,seed:h01(i),mask:KIT.turban|KIT.match});put('man',x-1.15,hAt(x-1.1,.9),1.0,Math.PI+.5,'idle',h01(i+2)+T*.36,{seed:h01(i+3),mask:KIT.turban});put('man',x-1.5,hAt(x,2.6),2.8,Math.PI+.2,'idle',h01(i+4)+T*.36,{seed:h01(i+5),mask:KIT.helmet|KIT.mail|KIT.sword})}
  for(let k=-6;k<=6;k++){if(k&1)continue;const x=k*9;for(let i=0;i<5;i++){const mx=x+2.3+i*1.12,s=h01(k*7+i),t=fire(mx)-s*.5;put('man',mx,hAt(mx,.35),.32+s*.25,Math.PI+(s-.5)*.12,'fire',t<0?(.1+.05*Math.sin(T*1.3+s*9)):Math.min(.98,.3+t*.5),{once:1,seed:s,mask:s<.5?KIT.turban|KIT.gun:KIT.helmet|KIT.gun|(s>.75?KIT.mail:0)});if(t>0){const px=mx-.1,py=hAt(mx,.3)+1.42,pz=-.95;if(t<.07)puff(px,py,pz,.3,1,s,2,30);for(let j=0;j<5;j++){const e=h01(s*50+j),l=(1-Math.exp(-t*5))*(.5+1.6*e);puff(px+(e-.5)*.5+t*.3,py+.1*e+t*.12,pz-l,.16+.5*(1-Math.exp(-t*2.2))+t*.12,.5*Math.min(1,t*20)*Math.exp(-t*.65),e,1)}}}}
  for(let r=0;r<3;r++)for(let i=-34;i<=34;i++){const s=h01(i*3+r*101),x=i*1.75+(s-.5)*.9,z=6.2+r*2+s*.8;if(Math.abs(z-cam.position.z)<1.6&&Math.abs(x-cam.position.x)<1.8)continue;put('man',x,hAt(x,z),z,Math.PI+(s-.5)*.3,'idle',s+T*.36,{seed:s,mask:(s<.45?KIT.turban:KIT.helmet|(s>.7?KIT.mail:0))|KIT.spear|KIT.shield})}
  for(let i=-7;i<=7;i++){const x=i*8.4+3,z=15+h01(i)*3;horse(x,z,Math.PI+(h01(i+4)-.5)*.5,'idle',h01(i)+T*.3,h01(i*2))}}
function host(z0,v,rows,W_,clip,sp=1.5,sd0=0){ /* the Lodi army */
  for(let r=0;r<rows;r++)for(let i=-W_;i<=W_;i++){const s=h01(i*7.7+r*31.3+sd0),x=i*sp+(s-.5)*1.1,z=z0-r*2.1+(h01(s*99)-.5)*1.3+v*(T-20);put('man',x,hAt(x,z),z,(s-.5)*.25,clip,s*9+T/(clip==='march'?1.2:.733),{seed:s,side:1,mask:(s<.82?KIT.turban:KIT.helmet)|(s>.35?KIT.spear:KIT.sword)|KIT.shield})}}
const SH=[
 {d:4.2,go(t,k){light(38,13,.82,1.5);look(line3([-15.5,2.3,12.6],[-13.5,7.6,16.5],ez(k)),line3([-2,1.7,-20],[1,.2,-34],ez(k)),38);gunsAt(()=>-1);baburLine(()=>-1);const v=1.35;host(-66,v,17,37,'march',1.75);for(let i=-4;i<=4;i++){const x=i*13+5*(h01(i)-.5),z=-56+h01(i+8)*7+v*(T-20);elephant(x,z,0,'walk',h01(i*3)+T/1.55,h01(i*5))}
   haze(0,-84,170,44,34,12,.24,2);haze(0,-125,240,50,34,22,.45,9,4);haze(0,-20,90,40,10,7,.05,5);shadow([-6,0,2],34)}},
 {d:3.8,go(t,k){light(-34,15,.8,1.3);const v=2.0;look(line3([-3.6,1.0,-3.5],[-2.9,1.15,-4.2],k),line3([.2,2.35,-20],[-.2,2.5,-15],k),30,.5+.3*Math.sin(t*4));const L=[[.6,-22.5,0],[-6.6,-29,.3],[7.6,-27,.62],[-15,-38,.1],[15.5,-38,.8],[1.4,-44,.45],[-7,-52,.2],[25,-52,.5]];
   for(const[x,z,p]of L){const zz=z+v*t;elephant(x,zz,.03*(p-.5),'charge',p+T/1.12,p+.07);trail(x,zz+.5,0,v,2.6,.34,p*50,7,2.4)}
   for(let r=0;r<11;r++)for(let i=-15;i<=15;i++){const s=h01(i*5.1+r*17.3),x=i*1.9+(s-.5)*1.2,z=-25-r*2.6+(s-.5)*2+v*1.15*t;if(L.some(q=>Math.abs(q[0]-x)<1.7&&Math.abs(q[1]+v*t-z)<4.2))continue;if(Math.abs(x)<3&&r<2)continue;put('man',x,hAt(x,z),z,(s-.5)*.2,'charge',s*7+T/.733,{seed:s,side:1,mask:(s<.8?KIT.turban:KIT.helmet)|(s>.45?KIT.spear:KIT.sword)|KIT.shield});if(i%4===0)trail(x,z,0,v,1.6,.16,s*90,3,1.8)}
   haze(0,-55,80,40,32,11,.34,3);haze(0,-90,150,30,18,20,.5,7,4);haze(0,-14,24,10,7,3,.07,1,.3);shadow([0,0,-24],34)}},
 {d:2.7,go(t,k){light(46,14,.84,1.1);const gx=gunM[3].userData.x,f=x=>Math.abs(x-gx)<1?t-2.1:-1.2+t*.3;look(line3([gx-1.0,1.52,-2.15],[gx-.75,1.5,-1.75],ez(k)),line3([gx+.75,1.38,1.2],[gx+.8,1.42,1.25],k),30,t>2.1?2.5*Math.exp(-(t-2.1)*3):.12);gunsAt(f);baburLine(f);haze(gx,8,40,10,9,3.5,.12,4,.6);haze(gx,30,90,20,14,12,.3,8,3);cannonFx(gx,1.07,-2.0,0,-1,t-2.1,5,.9);if(t<2.1)for(let i=0;i<5;i++){const u=(T*.8+i/5)%1;puff(gx+.75-u*.1,1.35+u*.55,.05+Math.sin(u*5+i)*.05,.03+u*.14,.28*(1-u),h01(i),1)}shadow([gx,0,1],9)}},
 {d:3.4,go(t,k){light(46,14,.82,1.2);const f=x=>t-.45-Math.abs(x+13)*.032-(h01(x)*.1);let sk=0;for(const m of gunM){const q=f(m.userData.x);if(q>0)sk+=2.6*Math.exp(-q*4)}look(line3([-30,1.9,-7.2],[-29,3.4,-9.5],ez(k)),line3([-12,1.2,-.5],[-8,1.6,-1.5],ez(k)),36,.15+Math.min(sk,4));gunsAt(f);baburLine(f);for(const m of gunM)cannonFx(m.userData.x,1.07+hAt(m.userData.x,-2),-2.0,0,-1,f(m.userData.x),m.userData.x*3.1,1.05);haze(0,22,120,20,16,10,.22,8,3);shadow([-10,0,0],30)}},
 {d:4.4,go(t,k){light(-34,15,.8,1.5);const h=[[4.5,-13,.55],[-6.5,-17,.12],[10,-24,1.45],[-13,-30,1.0],[1,-34,2.0],[16,-14,2.3],[-3,-9.5,2.75]];let sk=.3;for(const q of h)if(t>q[2])sk+=3*Math.exp(-(t-q[2])*3);look(line3([-5.5,1.3,3.5],[-3.6,1.5,2.5],k),line3([.8,2.6,-18],[.5,2.7,-17],k),33,Math.min(sk,4));
   const u=clamp((t-.7)/3.7,0,1);elephant(.6,-15.5,.12-.35*ez(clamp((t-2.2)/2.4,0,1)),'rear',u,.33,{once:1});trail(.6,-14.5,0,.5,3,.3,9,8,2);
   for(const[x,z,p,dr,dl]of[[-9,-22,.2,-1,.5],[9.5,-21,.7,1,.95],[-17,-34,.45,-1,1.1],[18,-33,.9,1,1.5],[3,-38,.1,1,1.8]]){const e=clamp((t-dl)/1.7,0,1),yaw=dr*ez(e)*2.55,sp=2.2+1.6*e;let px=x,pz=z,n=24;for(let i=0;i<n;i++){const tt=t*i/n,e2=clamp((tt-dl)/1.7,0,1),y2=dr*ez(e2)*2.55;px+=Math.sin(y2)*(2.2+1.6*e2)*t/n;pz+=Math.cos(y2)*(2.2+1.6*e2)*t/n*(tt<dl?.6:1)}elephant(px,pz,yaw,'charge',p+T/.95,p+.07);trail(px,pz,Math.sin(yaw)*sp,Math.cos(yaw)*sp,2.8,.36,p*70,8,2)}
   for(let i=0;i<120;i++){const s=h01(i*3.1),q=h01(i*7.3),x=(s-.5)*46,z=-9-q*36,dl=.4+q*1.3+s*.4;if(Math.abs(x)<3.2&&z>-21)continue;const e=clamp((t-dl)/.7,0,1),run=t<dl?t*2.2:dl*2.2-(t-dl)*4.2*e;const yaw=ez(e)*(s<.5?-1:1)*(2.6+q*.5),xx=x+(s-.5)*8*e*(t-dl);const flee=e>.25;put('man',xx,hAt(xx,z),z+run,yaw,flee?'flee':'charge',s*5+T/(flee?.6:.733),{seed:s,side:1,mask:(s<.8?KIT.turban:KIT.helmet)|(flee&&q<.6?0:KIT.shield)|(flee?0:KIT.spear)});if(i%5===0)trail(xx,z+run,0,flee?-4:2,1.5,.18,s*40,3,1.6)}
   for(const q of h)burst(q[0],q[1],t-q[2],q[0]*3+q[2],1+.25*h01(q[0]));haze(0,-50,90,34,34,12,.38,3);haze(0,-90,150,30,18,20,.5,7,4);shadow([0,0,-18],32)}},
 {d:3.6,go(t,k){light(62,12,.82,1.2);const v=11.5,z0=30-v*t;look(line3([113.2,1.15,2],[112.4,1.7,-21],k),line3([119.5,1.7,12],[119.5,1.75,-25],ez(k)),36,.8);for(let i=0;i<34;i++){const s=h01(i*3.7),q=h01(i*9.1),x=117+(i%6)*2.9+s*1.6,z=z0-14+Math.floor(i/6)*4.6+q*3;const zz=z+Math.sin(T*.7+s*9)*.6;horse(x,zz,Math.PI+(s-.5)*.08,'gallop',s*7+T/.5,s,{kit:(q<.6?KIT.helmet|KIT.mail:KIT.turban)|KIT.sword|(s>.4?KIT.shield:0)});trail(x,zz+1.2,0,-v*.62,1.7,.3,i*13,6,1.5)}haze(140,-10,40,120,26,8,.22,6,2);haze(175,-10,60,170,18,18,.36,8,4);shadow([122,0,z0-4],24)}}];
const DUR=SH.reduce((a,s)=>a+s.d,0);
function render(time){
  let t=time,i=0;while(i<SH.length-1&&t>=SH[i].d){t-=SH[i].d;i++}T=time+20;U.uT.value=T;R.info.reset();for(const k in AS)for(const l of AS[k].L)l.n=0;PT=[];const go=SH[i].go;
  /* camera first, so that people behind it are skipped */
  go(t,t/SH[i].d);for(const k in AS)for(const l of AS[k].L)l.n=0;PT=[];const sh=shadow;go(t,t/SH[i].d);
}
