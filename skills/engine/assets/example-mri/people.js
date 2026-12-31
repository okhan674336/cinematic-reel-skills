/* ---------- real people: rigged, textured human models, posed by pointing their bones; pose may change every frame ---------- */
const {FBXLoader}=await import('three/addons/loaders/FBXLoader.js');
const _px='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
const pplMat=(maps,kind)=>mat(`uniform mat4 uM;varying vec3 vW,vN,vE;varying vec2 vT;void main(){vT=uv;vec4 e=uM*vec4(position,1.);vE=e.xyz;vW=e.xyz+vec3(0.,${EY.toFixed(2)},0.);vN=mat3(uM)*normal;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
`uniform sampler2D tC,tN,tS;uniform vec4 uCut,uFL;uniform vec3 uFC;uniform float uCutD,uClip,uPw_,uCutOut,uHead;varying vec3 vW,vN,vE;varying vec2 vT;
void main(){if(uClip>.5&&uCut.x>.5&&dot(vE,uCut.yzw)>uCutD)discard;vec4 t=texture2D(tC,vT);if(uCutOut>.5&&t.a<.42)discard;PASS vec3 v=normalize(cameraPosition-vW),n=normalize(vN);bool bk=dot(n,v)<0.;if(bk)n=-n;
 if(uClip>.5&&uCut.x>.5&&bk&&uCutOut<.5){gl_FragColor=vec4(fog(lit(vec3(.17,.36,.46),.6,0.,normalize(uCut.yzw),vW,1.,1.),vW),1.);return;}
 vec3 c=t.rgb;float D=distance(vW,cameraPosition);
 float skin=uCutOut>.5?0.:smoothstep(.02,.10,c.r-c.b)*smoothstep(.0,.04,c.r-c.g)*smoothstep(.02,.08,c.r);
 if(uCutOut<.5){vec3 m=texture2D(tN,vT).xyz*2.-1.;vec3 q0=dFdx(vW),q1=dFdy(vW);vec2 s0=dFdx(vT),s1=dFdy(vT);vec3 p1=cross(q1,n),p0=cross(n,q0),T=p1*s0.x+p0*s1.x,B=p1*s0.y+p0*s1.y;float k=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-12));
  float pv=1./(1.+D*D*1.6);vec2 hp=vT*vec2(1500.);float h0=snz(hp).r,hx=snz(hp+vec2(.6,0.)).r-h0,hy=snz(hp+vec2(0.,.6)).r-h0;m.xy+=vec2(hx,hy)*mix(.5,.32,skin)*pv;   /* pores and weave up close */
  n=normalize(T*m.x*k*.8+B*m.y*k*.8+n*max(m.z,.35));c*=mix(1.,.93+.14*h0,pv);}
 float s=texture2D(tS,vT).g,sh=sunShade(vW,n);float ro=mix(mix(.92,.7,s),clamp(.84-.16*s,.68,.86),skin);
 vec3 o=lit(c,ro,0.,n,vW,sh,1.);
 if(uFL.w>.0005){vec3 l=uFL.xyz-vW;float d2=dot(l,l);l/=sqrt(d2);float w=dot(n,l);o+=uFC*uFL.w/(d2+.02)*(c*(max(w,0.)*.9+.08)+skin*c*vec3(.7,.2,.12)*smoothstep(-.4,.1,w)*(1.-smoothstep(.1,.6,w))*.5+vec3(.02)*(.5+s)*ggx(n,v,l,.5));}
 /* skin: light bleeds red past the shadow edge, thin edges glow, a second soft oil highlight */
 float nl=dot(n,uSun);o+=skin*c*vec3(.62,.13,.05)*uSunCol*.318*smoothstep(-.4,.05,nl)*(1.-smoothstep(.05,.55,nl))*.55*(.35+.65*sh);
 o+=skin*uSunCol*sh*.02*(.5+s)*ggx(n,v,uSun,.5);
 for(int i=0;i<4;i++){vec3 a=uNP[i*2]-vW,b=uNP[i*2+1]-vW,d=b-a;vec3 p=a+d*clamp(-dot(a,d)/max(dot(d,d),1e-5),0.,1.);float d2=dot(p,p),l=dot(n,p)/sqrt(d2);float back=pow(clamp(dot(-v,p/sqrt(d2)),0.,1.),3.)*pow(1.-max(dot(n,v),0.),2.);o+=uNI*uNC[i]/(d2+.35)*(skin*c*vec3(.8,.3,.22)*smoothstep(-.45,.1,l)*(1.-smoothstep(.1,.6,l))*.5+(skin*.5+.12)*c*back*1.4);}
 gl_FragColor=vec4(fog(o,vW),1.);}`,{side:THREE.DoubleSide},{uM:V(new THREE.Matrix4()),tC:V(maps.c),tN:V(maps.n),tS:V(maps.s),uClip:V(0),uCutOut:V(kind==='opacity'?1:0),uHead:V(kind==='head'?1:0),uPw_:U.uPw});
const clips={};const clip=async n=>{const g=await new FBXLoader().loadAsync('/people/anim/'+n+'.fbx'),c=g.animations[0];c.tracks=c.tracks.filter(t=>/\.quaternion$/.test(t.name)&&!/Footsteps/.test(t.name)||t.name==='Bip01.position');clips[n]=c;return c};
async function person(name){const mg=new THREE.LoadingManager();mg.setURLModifier(u=>/fbx$/.test(u)?u:_px);const root=await new FBXLoader(mg).loadAsync(`/people/${name}/model.fbx`),TL_=new THREE.TextureLoader();
 const tx=async(f,srgb)=>{const t=await TL_.loadAsync(`/people/${name}/${f}`);t.anisotropy=8;t.wrapS=t.wrapT=THREE.RepeatWrapping;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t};
 let sk;root.traverse(o=>{if(o.isSkinnedMesh)sk=o});root.updateMatrixWorld(true);const kinds=[].concat(sk.material).map(m=>m.name.replace(/^.*_/,'')),mats=[];
 for(const k of kinds){const op=k==='opacity';mats.push(pplMat({c:await tx(op?'opacity_color.png':k+'_color.jpg',1),n:op?null:await tx(k+'_normal.jpg'),s:await tx((op?'head':k)+'_specular.jpg')},k))}
 const n=sk.geometry.attributes.position.count,P=new Float32Array(n*3),N=new Float32Array(n*3);
 /* every triangle becomes nine, curved to follow its normals, so silhouettes and fingers are round */
 const g=new THREE.BufferGeometry(),SB=[];{const q=(i,j)=>[1-(i+j)/3,i/3,j/3];for(let i=0;i<3;i++)for(let j=0;j<3-i;j++){SB.push(q(i,j),q(i+1,j),q(i,j+1));if(i+j<2)SB.push(q(i+1,j),q(i+1,j+1),q(i,j+1))}}
 const nt=n/3,m27=nt*SB.length,P2=new Float32Array(m27*3),N2=new Float32Array(m27*3),T2=new Float32Array(m27*2),uv0=sk.geometry.attributes.uv;for(let t=0;t<nt;t++)SB.forEach((w,k)=>{const o=(t*SB.length+k)*2;for(let c=0;c<3;c++){T2[o]+=w[c]*uv0.getX(t*3+c);T2[o+1]+=w[c]*uv0.getY(t*3+c)}});
 const tess=()=>{for(let t=0;t<nt;t++){const b=t*9;for(let k=0;k<SB.length;k++){const[w0,w1,w2]=SB[k],o=(t*SB.length+k)*3;const x=w0*P[b]+w1*P[b+3]+w2*P[b+6],y=w0*P[b+1]+w1*P[b+4]+w2*P[b+7],z=w0*P[b+2]+w1*P[b+5]+w2*P[b+8];let dx=0,dy=0,dz=0,nx=0,ny=0,nz=0;for(let c=0;c<3;c++){const w=c===0?w0:c===1?w1:w2;if(!w)continue;const a=N[b+c*3],d=N[b+c*3+1],e=N[b+c*3+2],s=(x-P[b+c*3])*a+(y-P[b+c*3+1])*d+(z-P[b+c*3+2])*e;dx-=w*s*a;dy-=w*s*d;dz-=w*s*e;nx+=w*a;ny+=w*d;nz+=w*e}const l=Math.hypot(nx,ny,nz)||1;P2[o]=x+dx*.62;P2[o+1]=y+dy*.62;P2[o+2]=z+dz*.62;N2[o]=nx/l;N2[o+1]=ny/l;N2[o+2]=nz/l}}};
 g.setAttribute('position',new THREE.BufferAttribute(P2,3));g.setAttribute('normal',new THREE.BufferAttribute(N2,3));g.setAttribute('uv',new THREE.BufferAttribute(T2,2));for(const q of sk.geometry.groups)g.addGroup(q.start*SB.length/3,q.count*SB.length/3,q.materialIndex);
 const mesh=new THREE.Mesh(g,mats);mesh.frustumCulled=false;mesh.userData.cast=1;scene.add(mesh);const B={};root.traverse(o=>{if(o.isBone)B[o.name.replace('Bip01_','').replace('Bip01','Root')]=o});const rest={},restP={};for(const k in B){rest[k]=B[k].quaternion.clone();restP[k]=B[k].position.clone()}const mixer=new THREE.AnimationMixer(root);
 const S0=.01,wp=k=>B[k].getWorldPosition(new THREE.Vector3()),wq=k=>B[k].getWorldQuaternion(new THREE.Quaternion());
 const turn=(k,q)=>{const p=B[k].parent.getWorldQuaternion(new THREE.Quaternion()),w=wq(k).premultiply(q);B[k].quaternion.copy(p.invert().multiply(w));root.updateMatrixWorld(true)};
 const api={palm:{L:-1,R:1},mesh,B,reset(){mixer.stopAllAction();for(const k in B){B[k].quaternion.copy(rest[k]);B[k].position.copy(restP[k])}root.updateMatrixWorld(true);return api},
  play(n,t){api.reset();const c=clips[n];mixer.clipAction(c).reset().play();mixer.setTime(((t%c.duration)+c.duration)%c.duration);root.updateMatrixWorld(true);return api},                    // captured motion at a moment
  move(k,d){const p=B[k].parent,w=wp(k).add(new THREE.Vector3(...d).multiplyScalar(100));B[k].position.copy(p.worldToLocal(w));root.updateMatrixWorld(true);return api},
  blink(a){for(const s of['L','R']){api.move(s+'EyeBlinkTop',[0,-.0085*a,.0005*a]);api.move(s+'EyeBlinkBottom',[0,.0016*a,0])}return api},
  look(x,y){for(const s of['LEye','REye'])api.spin(s,[0,1,0],x).spin(s,[1,0,0],y);return api},
  orient(s,dir,across){const h=s+'_Hand';api.aim(h,s+'_Finger2',dir);const d=new THREE.Vector3(...dir).normalize(),A=wp(s+'_Finger1').sub(wp(s+'_Finger4')),T=new THREE.Vector3(...across);A.addScaledVector(d,-A.dot(d)).normalize();T.addScaledVector(d,-T.dot(d)).normalize();const an=Math.atan2(new THREE.Vector3().crossVectors(A,T).dot(d),A.dot(T));api.spin(s+'_Forearm',d.toArray(),an*.45);api.aim(h,s+'_Finger2',dir);const A2=wp(s+'_Finger1').sub(wp(s+'_Finger4'));A2.addScaledVector(d,-A2.dot(d)).normalize();return api.spin(h,d.toArray(),Math.atan2(new THREE.Vector3().crossVectors(A2,T).dot(d),A2.dot(T)))},   // point the hand, then roll it so index-to-little lies along `across`
  hands0(){for(const k in B)if(/Finger/.test(k)){B[k].quaternion.copy(rest[k]);B[k].position.copy(restP[k])}root.updateMatrixWorld(true);return api},
  jaw(a){return api.spin('MJaw',[1,0,0],a)},
  curl(s,A,th=.3){const f=wp(s+'_Finger2').sub(wp(s+'_Hand')).normalize(),ac=wp(s+'_Finger1').sub(wp(s+'_Finger4')).normalize();const ax=ac.clone().multiplyScalar(s==='L'?1:-1);                          // bend the fingers: A = [index, middle, ring, little], radians per joint
   const pn=new THREE.Vector3().crossVectors(ac,f).normalize();const tm=wp(s+'_Finger01').sub(wp(s+'_Finger0'));const sg=api.palm?.[s]??1;A.forEach((a,i)=>{const n='_Finger'+(i+1);api.spin(s+n,ac.toArray(),sg*a).spin(s+n+'1',ac.toArray(),sg*a*1.15).spin(s+n+'2',ac.toArray(),sg*a*.75)});api.spin(s+'_Finger01',f.toArray(),sg*th*.6).spin(s+'_Finger02',f.toArray(),sg*th);return api},
  aim(k,child,d){const a=wp(child).sub(wp(k)).normalize();turn(k,new THREE.Quaternion().setFromUnitVectors(a,new THREE.Vector3(...d).normalize()));return api},      // point a bone
  spin(k,axis,a){turn(k,new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(...axis).normalize(),a));return api},                                              // turn a bone about a world axis
  at:k=>wp(k).multiplyScalar(S0).toArray(),
  bake(){const sp=sk.geometry.attributes.position,sn=sk.geometry.attributes.normal,si=sk.geometry.attributes.skinIndex,sw=sk.geometry.attributes.skinWeight,M=sk.skeleton.bones.map((b,i)=>new THREE.Matrix4().multiplyMatrices(b.matrixWorld,sk.skeleton.boneInverses[i]).multiply(sk.bindMatrix).elements);
   for(let i=0;i<n;i++){const x=sp.getX(i),y=sp.getY(i),z=sp.getZ(i),a=sn.getX(i),b=sn.getY(i),c=sn.getZ(i);let X_=0,Y_=0,Z_=0,A=0,B_=0,C=0;for(let k=0;k<4;k++){const w=sw.getComponent(i,k);if(!w)continue;const e=M[si.getComponent(i,k)];X_+=w*(e[0]*x+e[4]*y+e[8]*z+e[12]);Y_+=w*(e[1]*x+e[5]*y+e[9]*z+e[13]);Z_+=w*(e[2]*x+e[6]*y+e[10]*z+e[14]);A+=w*(e[0]*a+e[4]*b+e[8]*c);B_+=w*(e[1]*a+e[5]*b+e[9]*c);C+=w*(e[2]*a+e[6]*b+e[10]*c)}const l=Math.hypot(A,B_,C)||1;P[i*3]=X_*S0;P[i*3+1]=Y_*S0;P[i*3+2]=Z_*S0;N[i*3]=A/l;N[i*3+1]=B_/l;N[i*3+2]=C/l}tess();g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true;return api},
  place(m,cl){for(const q of mats){q.uniforms.uM.value.copy(m);q.uniforms.uClip.value=cl?1:0}return api}};
 return api}
