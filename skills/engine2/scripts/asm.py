"""Join the kit, the model, the film and the shots into film.html. usage (inside a project): asm.py WIDTH HEIGHT MSAA [shots.js]"""
import sys,os,json
import base
from base import read
K='kit/';CFG=json.loads(read('short.json'))
v=read(K+'base.html');r=read(K+'run.js');flm=read(K+'puffs.js')
def cut(t,a,b): i=t.index(a); return t[i:t.index(b,i)]
eng=read(K+'engine.js').replace('@@NOISE@@',cut(v,"/* noise texture */","\n\n/* ---------- 3. atm")).replace('@@SCAT@@',cut(v,"const float RE=6371e3","void main(){float a=(vUv.x")).replace('@@OPTICAL@@',cut(v,"const optical=","\nlet expo=1")).replace('small?400:640','240').replace('float gr=fb(vW.xz*.7+vW.y*.6)','if(id==4&&abs(vN.y)>.7)q=vW.xz;float gr=fb(vW.xz*.7+vW.y*.6)')
def swap(t,a,b):
    assert a in t,a
    return t.replace(a,b)
# indoor scenes: film.js sets U.uRm=1 and the two room colours uA0 (from below) and uA1 (from above). Outdoors nothing changes.
eng=swap(eng,'uniform mat4 uSMat,uMV;','uniform mat4 uSMat,uMV;uniform float uRm;uniform vec3 uA0,uA1;')
eng=swap(eng,'uSky:V(null),','uSky:V(null),uRm:V(0),uA0:V(new THREE.Vector3()),uA1:V(new THREE.Vector3()),')
eng=swap(eng,'a=mix(a,(uSunCol*.05','if(uRm>.5)a=mix(uA0,uA1,smoothstep(-1.,1.,n.y));else a=mix(a,(uSunCol*.05')
# cinema light ("cinema": true in short.json): window pattern on the sun, three film lights that follow the camera, a film grade.
# film.js must then set uGob, uKP, uKC and gr, as the submarine example does.
CINE=bool(CFG.get('cinema'))
if CINE:eng=swap(eng,'uniform float uRm;','uniform float uRm,uGob;uniform vec4 uKP[3];uniform vec3 uKC[3];')
if CINE:eng=swap(eng,'uRm:V(0),','uRm:V(0),uGob:V(0),uKP:V([0,1,2].map(()=>new THREE.Vector4())),uKC:V([0,1,2].map(()=>new THREE.Vector3())),')
if CINE:eng=swap(eng,'float sunShade(vec3 w,vec3 n){','float gobo(vec3 w){if(uGob<.01)return 1.;vec3 d=uSun;float X=d.x<0.?-27.6:33.6,t=(X-w.x)/(abs(d.x)<.02?.02:d.x);vec3 h=w+d*t;float s=.15+abs(t)*.014,z=abs(fract((h.z+78.)/11.5)-.4957)*11.5;float a=smoothstep(4.3+s,4.3-s,z)*smoothstep(13.8-s,13.8+s,h.y)*smoothstep(24.2+s,24.2-s,h.y);return mix(1.,a*1.3+.02,uGob);}\nfloat sunShade(vec3 w,vec3 n){')
if CINE:eng=swap(eng,'s*=m/12.;}','s*=m/12.;}s*=gobo(w);')
if CINE:eng=swap(eng,'\n  return c;}\n#define PASS','\n  for(int i=0;i<3;i++){if(uKC[i].r+uKC[i].g+uKC[i].b<.001)continue;vec3 l=uKP[i].xyz-w;float d2=dot(l,l);l/=sqrt(d2);float wr=uKP[i].w;c+=uKC[i]/(d2+1.)*(dif*max((dot(n,l)+wr)/(1.+wr),0.)*.9+F*ggx(n,v,l,max(ro,.22))*.75);}\n  return c;}\n#define PASS')
eng=swap(eng,'w+n*.09',f"w+n*{float(CFG.get('shadow_offset',.09))}")  # metres; about .015 for a small machine or a room
post=cut(v,"const mDown=qm(","let top=Math.min").replace("uniform sampler2D t,g1,g2;","uniform sampler2D t,g1,g2,ao;").replace("g2:tex(),sp:","g2:tex(),ao:tex(),sp:").replace("vec3 c=texture2D(t,u).rgb;vec3 bl","vec3 c=texture2D(t,u).rgb*mix(1.,texture2D(ao,u).r,.8);vec3 bl")
if CINE:post=swap(post,"c=aces(c);float l=dot(c,vec3(.2126,.7152,.0722));","c=aces(c);float l=dot(c,vec3(.2126,.7152,.0722));c=mix(c,c*vec3(.8,1.,1.14),smoothstep(.42,.0,l)*.75*gr);c=mix(c,c*vec3(1.07,1.,.9),smoothstep(.35,.95,l)*gr);c=mix(c,c*c*(3.-2.*c),.55*gr);{float gy=1.-vUv.y,gb=smoothstep(.02,.11,gy)*(1.-smoothstep(.17,.3,gy));c*=1.-gb*gr*(.3+.42*smoothstep(.2,.8,l));l=dot(c,vec3(.2126,.7152,.0722));}")
if CINE:post=swap(post,"uniform float ex,tm,nt,wm;","uniform float ex,tm,nt,wm,gr;")
if CINE:post=swap(post,"wm:{value:0},rs:","wm:{value:0},gr:{value:1},rs:")
ao=cut(r,"const mAO=qm(","const reRT=").replace('float R=.9+z*.022','float R=.035+z*.03')
puff=cut(flm,"/* smoke picture","/* ---------- crowds")+"const h01=n=>{const s=Math.sin(n*127.1+3.3)*43758.5453;return s-Math.floor(s)};\n"+cut(flm,"const PN=700","/* foot dust trailing")
puff=puff.replace('smoothstep(.8,5.,distance(vW,cameraPosition))','smoothstep(.12,.7,distance(vW,cameraPosition))')
s=read('film.js').replace('@@PUFF@@',puff).replace('@@POST@@',post).replace('@@AO@@',ao).replace('@@OVERLAY@@',read(K+'text.js')+read('overlay.js') if os.path.exists('overlay.js') else '').replace('@@SHOTS@@',read(sys.argv[4] if len(sys.argv)>4 else 'shots.js'))
W,H,MS=sys.argv[1:4];s=swap(s,'window.ready=1;','window.film.text=t=>{T=t+3;PT=[];state(t);cam.updateProjectionMatrix();cam.updateMatrixWorld();overlay(t);return TX};window.ready=1;');s=s.replace('@W@',W).replace('@H@',H).replace('@MS@',MS)
m=cut(v,"/* ---------- maths helpers","/* ---------- 1. land")
base.write('film.html','''<!DOCTYPE html><meta charset=utf-8><title>film</title><style>@font-face{font-family:Poppins;font-weight:700;src:url(Poppins-Bold.ttf)}@font-face{font-family:Poppins;font-weight:500;src:url(Poppins-Medium.ttf)}body{margin:0;background:#000}canvas{display:block}</style><canvas id="c"></canvas><div id=msg></div>
<script type="importmap">{"imports":{"three":"/lib/package/build/three.module.js","three/addons/":"/lib/package/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const $=i=>document.getElementById(i),small=false;
'''+m+eng+(read('model.js') if os.path.exists('model.js') else '')+(read('people.js') if os.path.exists('people.js') else '')+s+'</script>')
