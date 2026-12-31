"""Does anybody stand inside an object or inside another person? Every person the camera can see, every 6th frame.
Body = a box 30 cm wide from the shoes to the chest. Prints each clash once per shot."""
import base
from pw import page, FILM
JS = """()=>{const T=film.THREE,out=[],tris={},V=()=>new T.Vector3();
const skip=new Set();
function solid(sc){ // triangles of everything that is not a person, in world space, sorted into 1 m cells
 const g=film.SCN[sc],ppl=new Set((g.userData.ppl||[]).map(p=>p.g)),L=[];g.updateMatrixWorld(true);
 g.traverse(m=>{if(!m.isMesh||m.isSkinnedMesh||!m.visible)return;for(let q=m;q;q=q.parent)if(ppl.has(q)||!q.visible)return;if(m.material&&(m.material.isShaderMaterial||m.material.depthWrite===false))return;
  const p=m.geometry.attributes.position;if(!p||m.isInstancedMesh)return;const ix=m.geometry.index,n=(ix?ix.count:p.count)/3|0;L.push([m,p,ix,n])});return L}
const box=new T.Box3(),a=V(),b=V(),c=V(),bb=new T.Box3(),inv=new T.Matrix4(),last={};
function clash(sc,P){ // P: list of world boxes; one pass over the triangles near them
 const L=solid(sc),R=new Set();for(const[m,p,ix,n]of L){m.geometry.boundingBox||m.geometry.computeBoundingBox();const wb=m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld);const Q=P.filter(q=>q.box.intersectsBox(wb));if(!Q.length)continue;
  for(let t=0;t<n;t++){const i=ix?ix.getX(t*3):t*3,j=ix?ix.getX(t*3+1):t*3+1,k=ix?ix.getX(t*3+2):t*3+2;a.fromBufferAttribute(p,i).applyMatrix4(m.matrixWorld);b.fromBufferAttribute(p,j).applyMatrix4(m.matrixWorld);c.fromBufferAttribute(p,k).applyMatrix4(m.matrixWorld);
   const x0=Math.min(a.x,b.x,c.x),x1=Math.max(a.x,b.x,c.x),y0=Math.min(a.y,b.y,c.y),y1=Math.max(a.y,b.y,c.y),z0=Math.min(a.z,b.z,c.z),z1=Math.max(a.z,b.z,c.z);
   for(const q of Q){const B=q.box;if(x1<B.min.x||x0>B.max.x||y1<B.min.y||y0>B.max.y||z1<B.min.z||z0>B.max.z)continue;if(B.intersectsTriangle(new T.Triangle(a.clone(),b.clone(),c.clone())))R.add(q.id+'|'+(m.material.name||m.material.userData.n||'#'+m.material.color.getHexString()))}}}return R}
const jobs={};
for(let i=0;i<Math.floor(film.DUR*30);i+=6){const t=i/30;film.pose(t);const sc=film.sc(),cam=film.cam;cam.updateProjectionMatrix();cam.updateMatrixWorld();const vis=[];
 (film.SCN[sc].userData.ppl||[]).forEach((p,n)=>{if(!p.g.visible)return;const pv=p.bone('Pelvis').getWorldPosition(V()),d=pv.distanceTo(cam.position),nd=pv.clone().project(cam);if(d>16||Math.abs(nd.x)>1.15||Math.abs(nd.y)>1.2||nd.z>1)return;const y=p.g.position.y;vis.push({id:(p.src||p.c)+'#'+n,pv,d,box:new T.Box3(new T.Vector3(pv.x-.13,y+.06,pv.z-.13),new T.Vector3(pv.x+.13,y+1.45,pv.z+.13))})});
 for(let u=0;u<vis.length;u++)for(let v=u+1;v<vis.length;v++){const D=Math.hypot(vis[u].pv.x-vis[v].pv.x,vis[u].pv.z-vis[v].pv.z);if(D<.36&&Math.abs(vis[u].pv.y-vis[v].pv.y)<1){const k=film.shot()+vis[u].id+vis[v].id;if(!skip.has(k)){skip.add(k);out.push([t,film.shot()+1,vis[u].id+' + '+vis[v].id,(D*100).toFixed(0)+' cm apart',vis[u].d.toFixed(0)])}}}
 const todo=vis.filter(q=>{const k=film.shot()+q.id+Math.round(q.pv.x*4)+','+Math.round(q.pv.z*4)+(sc==='mall'&&q.pv.z<-4.4?Math.round(t):'');if(skip.has(k))return false;skip.add(k);return true});
 if(todo.length)for(const r of clash(sc,todo)){const[id,mt]=r.split('|'),k=film.shot()+id+mt;if(skip.has(k))continue;skip.add(k);out.push([t,film.shot()+1,id,'touches '+mt,todo.find(q=>q.id===id).d.toFixed(0)])}}
return out}"""
with page(FILM, raf=False) as pg:
    r = pg.evaluate(JS)
for t, s, who, what, d in r:
    print(f'shot {s:2d}  {t:5.2f} s  {who}: {what}  ({d} m from the camera)')
print(len(r), 'to look at')
