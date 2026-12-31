"""Join the kit, the model, the film and the shots into film.html. usage (inside a project): asm.py WIDTH HEIGHT MSAA [shots.js]"""
import sys,os,cine
P=os.getcwd();ROOT=os.path.dirname(P);NAME=os.path.basename(P);K=ROOT+"/kit/"
v=open(K+'base.html').read();r=open(K+'run.js').read();flm=open(K+'puffs.js').read()
def cut(t,a,b): i=t.index(a); return t[i:t.index(b,i)]
eng=open(K+'engine.js').read().replace('@@NOISE@@',cut(v,"/* noise texture */","\n\n/* ---------- 3. atm")).replace('@@SCAT@@',cut(v,"const float RE=6371e3","void main(){float a=(vUv.x")).replace('@@OPTICAL@@',cut(v,"const optical=","\nlet expo=1")).replace('small?400:640','240').replace('w+n*.09','w+n*.015').replace('uniform mat4 uSMat,uMV;','uniform mat4 uSMat,uMV;uniform float uRm;uniform vec3 uA0,uA1;').replace('uSky:V(null),','uSky:V(null),uRm:V(0),uA0:V(new THREE.Vector3()),uA1:V(new THREE.Vector3()),').replace('a=mix(a,(uSunCol*.05','if(uRm>.5)a=mix(uA0,uA1,smoothstep(-1.,1.,n.y));else a=mix(a,(uSunCol*.05').replace('float gr=fb(vW.xz*.7+vW.y*.6)','if(id==4&&abs(vN.y)>.7)q=vW.xz;float gr=fb(vW.xz*.7+vW.y*.6)')
eng=cine.engine(eng)
post=cut(v,"const mDown=qm(","let top=Math.min").replace("uniform sampler2D t,g1,g2;","uniform sampler2D t,g1,g2,ao;").replace("g2:tex(),sp:","g2:tex(),ao:tex(),sp:").replace("vec3 c=texture2D(t,u).rgb;vec3 bl","vec3 c=texture2D(t,u).rgb*mix(1.,texture2D(ao,u).r,.8);vec3 bl")
post=cine.post(post)
ao=cut(r,"const mAO=qm(","const reRT=").replace('float R=.9+z*.022','float R=.035+z*.03')
puff=cut(flm,"/* smoke picture","/* ---------- crowds")+"const h01=n=>{const s=Math.sin(n*127.1+3.3)*43758.5453;return s-Math.floor(s)};\n"+cut(flm,"const PN=700","/* foot dust trailing")
puff=puff.replace('smoothstep(.8,5.,distance(vW,cameraPosition))','smoothstep(.12,.7,distance(vW,cameraPosition))')
s=open('film.js').read().replace('@@PEOPLE@@',open('people.js').read()).replace('@@PUFF@@',puff).replace('@@POST@@',post).replace('@@AO@@',ao).replace('@@OVERLAY@@',open('overlay.js').read() if os.path.exists('overlay.js') else '').replace('@@SHOTS@@',open(sys.argv[4] if len(sys.argv)>4 else 'shots.js').read())
W,H,MS=sys.argv[1:4];s=s.replace('@W@',W).replace('@H@',H).replace('@MS@',MS)
m=cut(v,"/* ---------- maths helpers","/* ---------- 1. land")
open('film.html','w').write('''<!DOCTYPE html><meta charset=utf-8><title>film</title><style>@font-face{font-family:Poppins;font-weight:700;src:url(Poppins-Bold.ttf)}@font-face{font-family:Poppins;font-weight:500;src:url(Poppins-Medium.ttf)}body{margin:0;background:#000}canvas{display:block}</style><canvas id="c"></canvas><div id=msg></div>
<script type="importmap">{"imports":{"three":"/lib/package/build/three.module.js","three/addons/":"/lib/package/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';
const $=i=>document.getElementById(i),small=false;
'''+m+eng+(open('model.js').read() if os.path.exists('model.js') else '')+s+'</script>')
