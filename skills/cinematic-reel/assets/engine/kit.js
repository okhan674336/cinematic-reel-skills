// Reusable geometry + material kit (3D reel engine). Metres, Y up.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
const L = new THREE.TextureLoader();
export const load = (u) => new Promise((r, j) => L.load(u, r, undefined, j));
let seed = 11; export const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
export const G = { grime: null };
// weathered standard material: triplanar photo-like tint (tri) + grime; no UVs needed
export function std(color, rough = .8, metal = 0, o = {}) {
  const { dirt = .2, tri = null, ts = .1, ...rest } = o;
  const m = new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, ...rest });
  m.onBeforeCompile = (s) => {
    s.uniforms.uG = { value: G.grime }; s.uniforms.uT = { value: tri };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vLP;varying vec3 vLN;').replace('#include <begin_vertex>', `#include <begin_vertex>
      #ifdef USE_INSTANCING
      vLP=(instanceMatrix*vec4(position,1.)).xyz;
      #else
      vLP=position;
      #endif
      vLN=normal;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vLP;varying vec3 vLN;uniform sampler2D uG,uT;')
      .replace('#include <map_fragment>', `#include <map_fragment>
      vec3 tw=pow(abs(normalize(vLN)),vec3(4.));tw/=tw.x+tw.y+tw.z;
      ${tri ? `vec3 tc=texture2D(uT,vLP.zy*${ts.toFixed(4)}).rgb*tw.x+texture2D(uT,vLP.xz*${ts.toFixed(4)}).rgb*tw.y+texture2D(uT,vLP.xy*${ts.toFixed(4)}).rgb*tw.z; tc=pow(tc,vec3(2.2)); diffuseColor.rgb*=tc*1.6;` : ''}
      float gA=texture2D(uG,vLP.xy*.045+vLP.zz*.031).b, gS=mix(texture2D(uG,vec2((vLP.x+vLP.z)*.19,vLP.y*.018)).g,texture2D(uG,vLP.xz*.11).b,smoothstep(.4,.7,tw.y)), gF=texture2D(uG,vLP.xz*.33+vLP.yy*.41).r;
      float gg=gA*.4+gS*.42+gF*.18; diffuseColor.rgb*=mix(vec3(${(1 - dirt * 1.5).toFixed(3)},${(1 - dirt * 1.62).toFixed(3)},${(1 - dirt * 1.8).toFixed(3)}),vec3(1.04),smoothstep(.18,.62,gg));`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor*mix(1.2,.86,gg),.05,1.);');
  };
  m.customProgramCacheKey = () => 'g' + dirt + '_' + (tri ? ts : 0); return m;
}
export class Bag {
  constructor() { this.m = new Map(); }
  add(mat, g, mx) { if (g.index) g = g.toNonIndexed(); else g = g.clone(); if (mx) g.applyMatrix4(mx); for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k); if (!this.m.has(mat)) this.m.set(mat, []); this.m.get(mat).push(g); return this; }
  box(mat, x, y, z, w, h, d, ry = 0) { return this.add(mat, new THREE.BoxGeometry(w, h, d), new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z)); }
  cyl(mat, x, y, z, r, h, axis = 'y', seg = 14, r2 = r) { const g = new THREE.CylinderGeometry(r2, r, h, seg); if (axis === 'z') g.rotateX(Math.PI / 2); if (axis === 'x') g.rotateZ(Math.PI / 2); g.translate(x, y, z); return this.add(mat, g); }
  beam(mat, a, b, w, h) { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), l = d.length(); return this.add(mat, new THREE.BoxGeometry(l, h, w), new THREE.Matrix4().compose(A.add(B).multiplyScalar(.5), new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), d.normalize()), new THREE.Vector3(1, 1, 1))); }
  cap(mat, a, b, r, r2 = r) { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), l = d.length(), g = new THREE.CylinderGeometry(r2, r, l, 16, 1); this.add(mat, g, new THREE.Matrix4().compose(A.clone().add(B).multiplyScalar(.5), new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()), new THREE.Vector3(1, 1, 1))); this.ball(mat, a, r); return this.ball(mat, b, r2); }
  ball(mat, p, r, sx = 1, sy = 1, sz = 1, seg = 18) { const g = new THREE.SphereGeometry(r, seg, Math.round(seg * .75)); return this.add(mat, g, new THREE.Matrix4().makeScale(sx, sy, sz).setPosition(...p)); }
  lathe(mat, pts, seg = 32, mx) { return this.add(mat, new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(...p)), seg), mx); }
  prism(mat, pts, z, th, holes = [], mx = null, bevel = 0) { const s = new THREE.Shape(pts.map(p => new THREE.Vector2(...p))); for (const h of holes) s.holes.push(new THREE.Path(h.map(p => new THREE.Vector2(...p)))); const g = new THREE.ExtrudeGeometry(s, { depth: th - 2 * bevel, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelOffset: -bevel, bevelSegments: 2, curveSegments: 12 }); g.translate(0, 0, z - th / 2 + bevel); return this.add(mat, g, mx); }
  merge(o, mx) { for (const [mat, arr] of o.m) for (const g of arr) this.add(mat, g, mx); return this; }
  build(shadow = true) { const g = new THREE.Group(); for (const [mat, arr] of this.m) { const me = new THREE.Mesh(mergeGeometries(arr), mat); me.castShadow = shadow; me.receiveShadow = true; g.add(me); } return g; }
}
// pointed (four-centred look) arch outline, counter-clockwise from left foot; w=span, hs=springing height, ht=crown height above base
export function arch(w, hs, ht, x0 = 0, y0 = 0, n = 14, foot = true) {
  const p = [], r = ht - hs, h = w / 2; if (foot) p.push([x0 - h, y0]);
  const c = (t) => [Math.cos(t * Math.PI / 2 * .93) , Math.pow(Math.sin(t * Math.PI / 2), .92)];
  for (let i = 0; i <= n; i++) { const [a, b] = c(i / n); p.push([x0 - h * (a * (1 - i / n) + (1 - i / n) * .0 + a * (i / n) * (1 - Math.pow(i / n, 6))), y0 + hs + r * b]); }
  for (let i = n - 1; i >= 0; i--) { const q = p[(foot ? 1 : 0) + i]; p.push([2 * x0 - q[0], q[1]]); }
  if (foot) p.push([x0 + h, y0]); return p.reverse();
}
export const rot = (a) => new THREE.Matrix4().makeRotationY(a);
export function inst(geo, mat, mats, cols) { const m = new THREE.InstancedMesh(geo, mat, mats.length); mats.forEach((x, i) => { m.setMatrixAt(i, x); if (cols) m.setColorAt(i, cols[i]); }); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; return m; }
export const blob = () => { const g = new THREE.SphereGeometry(1, 28, 18), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const k = .84 + .16 * Math.abs(Math.sin(x * 6 + y * 4) * Math.sin(y * 6 + z * 7)) + .07 * Math.sin(z * 17 + x * 13) * Math.sin(y * 15); p.setXYZ(i, x * k, y * k, z * k); } g.computeVertexNormals(); return g; };
