"""Film look for the engine: neon line lights, haze, glossy floor, focus blur, flare, grade. Imported by asm.py."""
GLSL='''
uniform vec3 uNP[8],uNC[4];uniform float uNI,uHz,uRef;
vec3 neonL(vec3 dif,vec3 F0,float ro,vec3 n,vec3 v,vec3 w){vec3 o=vec3(0.),r=reflect(-v,n);float fr=pow(1.-max(dot(n,v),0.),5.);vec3 F=F0+(1.-F0)*fr*(1.-ro*.8);
 for(int i=0;i<4;i++){vec3 a=uNP[i*2]-w,b=uNP[i*2+1]-w,d=b-a;float dd=dot(d,d);if(dd<1e-6)continue;float k=clamp(-dot(a,d)/dd,0.,1.);vec3 p=a+d*k;float d2=dot(p,p);vec3 l=p/sqrt(d2);float at=1./(d2+.35);
  o+=uNC[i]*at*dif*(max(dot(n,l),0.)*.9+.06);
  float rl=dot(r,d),t=clamp((dot(r,a)*rl-dot(a,d))/max(dd-rl*rl,1e-5),0.,1.);vec3 q=a+d*t;float q2=dot(q,q);l=q/sqrt(q2);o+=uNC[i]*F*min(ggx(n,v,l,max(ro,.13)),14.)*1.5/(q2+.35);}
 return o*uNI;}
float segd(vec3 o,vec3 r,float L,vec3 a,vec3 b){vec3 u=r*L,v=b-a,w0=o-a;float A=dot(u,u),B=dot(u,v),C=max(dot(v,v),1e-5),D=dot(u,w0),E=dot(v,w0),de=A*C-B*B,s=clamp((B*E-C*D)/max(de,1e-5),0.,1.),t=clamp((B*s+E)/C,0.,1.);s=clamp((B*t-D)/A,0.,1.);return length(w0+u*s-v*t);}
vec3 hz(vec3 w){if(uHz*uNI<.001)return vec3(0.);vec3 r=w-cameraPosition,o=vec3(0.);float L=length(r);r/=L;for(int i=0;i<4;i++){if(dot(uNC[i],vec3(1.))<.01)continue;float d=segd(cameraPosition,r,L,uNP[i*2],uNP[i*2+1]);o+=uNC[i]*(.0016/(d*d+.004)+.012/(d+.22));}
 float n=.55+.9*fb(w.xy*.9+w.zz*.7+vec2(uT*.05,-uT*.03));return (o*n)*uHz*uNI;}
'''
def engine(e):
    def R(a,b):
        nonlocal e
        assert a in e,a[:70]; e=e.replace(a,b)
    R("uSky:V(null),","uSky:V(null),uNP:V(Array.from({length:8},()=>new THREE.Vector3())),uNC:V(Array.from({length:4},()=>new THREE.Vector3())),uNI:V(0),uHz:V(0),uRef:V(0),uFlr:V(null),uRs:V(new THREE.Vector2(1,1)),")
    R("/* full material lighting",GLSL+"/* full material lighting")
    R("  return c;}\n#define PASS","  if(uNI>.001)c+=neonL(dif,F0,ro,n,v,w);\n  return c;}\n#define PASS")
    R("#define PASS if(uPass>1.5)","#define PASS if(uRef>.5&&vW.y<.004)discard;if(uPass>1.5)")
    R("*vec3(1.05,1.,.93),.5);c+=rs*F*ao","*vec3(1.05,1.,.93),.5);rs=mix(rs,a*.9,smoothstep(.5,.72,ro));c+=rs*F*ao")   # rough things mirror nothing
    R("1.-exp(-od));}\n","1.-exp(-od))+hz(w);}\n"); R("vec3 fog(vec3 c,vec3 w){","vec3 hz(vec3 w);\nvec3 fog(vec3 c,vec3 w){")
    R("#define PASS.*\\n/,'')","#define PASS.*\\n/,'vec3 hz(vec3 w){return vec3(0.);}\\n')")
    return e
def post(p):
    def R(a,b):
        nonlocal p
        assert a in p,a[:70]; p=p.replace(a,b)
    R("uniform sampler2D t,g1,g2,ao;","uniform sampler2D t,g1,g2,ao,fl;uniform float gr;uniform vec3 fc;")
    R("c+=bl*.11;","c+=bl*mix(.11,.17,gr);c+=texture2D(fl,u).rgb*fc*gr*.34;")
    R("c=mix(vec3(l),c,1.1+.04*nt);","c=mix(vec3(l),c,1.1+.04*nt);{vec3 g=mix(c*vec3(.93,1.0,1.06)+vec3(0.,.004,.009)*(1.-l),c*vec3(1.05,1.,.94),smoothstep(.08,.6,l));g=mix(g,g*g*(3.-2.*g),.32);c=mix(c,g,gr);}")
    R("c*=1.-dot(q,q)*.75;","c*=1.-dot(q,q)*mix(.75,1.15,gr);")
    R("g2:tex(),","g2:tex(),fl:tex(),gr:{value:1},fc:{value:new THREE.Vector3(.35,.7,1.)},")
    return p+'''
const mDof=qm(`uniform sampler2D t,dT;uniform mat4 pI;uniform float fz,am;uniform vec2 rs;
 float z(vec2 u){float d=texture2D(dT,u).r;vec4 q=pI*vec4(0.,0.,d*2.-1.,1.);return -q.z/q.w;}
 float coc(float d){return clamp((1./fz-1./d)*am,-1.,1.);}
 void main(){float zc=z(vUv),cc=coc(zc);vec3 s=min(texture2D(t,vUv).rgb,vec3(24.));float W=1.;float R=rs.y*.011,j=fract(sin(dot(gl_FragCoord.xy,vec2(12.99,78.23)))*43758.5)*6.283;
  for(int i=0;i<34;i++){float r=sqrt((float(i)+.5)/34.),a=float(i)*2.39996+j;vec2 o=vec2(cos(a),sin(a))*r;vec2 u=vUv+o*R/rs;float zz=z(u),k=coc(zz);float c2=zz>zc?min(abs(k),abs(cc)*1.05):abs(k);float w=smoothstep(r-.12,r+.02,c2);vec3 c=min(texture2D(t,u).rgb,vec3(24.));s+=c*w;W+=w;}
  gl_FragColor=vec4(s/W,1.);}`,{t:tex(),dT:tex(),pI:{value:new THREE.Matrix4()},fz:{value:3},am:{value:0},rs:{value:new THREE.Vector2()}});
'''
