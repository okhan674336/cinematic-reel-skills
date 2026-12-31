// Deterministic stage: SHOTS[id](p,d,t) returns a plain state; draw(state) renders it.
import * as THREE from 'three';
import { build, SUN, M, R as RD, GY } from './world.js';
import { SHOTS } from './shots.js';
const W = +(new URLSearchParams(location.search).get('w') || 1080), H = W * 16 / 9;
const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false);
R.toneMapping = THREE.ACESFilmicToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap;
const w = await build(R), cam = new THREE.PerspectiveCamera(50, 9 / 16, .1, 3000), { I, X, Lb, D } = w;
const v3 = (a) => new THREE.Vector3(...a), on = (o, v) => { o.visible = !!v; };
const cache = {}; async function wtex(u) { if (cache[u]) return cache[u]; const t = await new THREE.TextureLoader().loadAsync(u); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; const ks = Object.keys(cache); if (ks.length > 4) { cache[ks[0]].dispose(); delete cache[ks[0]]; } cache[u] = t; return t; }
const pad = (n) => String(n).padStart(3, '0');
function light(l, s) { if (!s) { l.intensity = 0; return; } l.position.set(...s.p); if (s.c) l.color.set(s.c); l.intensity = s.i; if (l.target && s.to) { l.target.position.set(...s.to); l.target.updateMatrixWorld(); } if (s.a) l.angle = s.a; }
function at(o, a, r, face, y = GY) { o.position.set(Math.cos(a) * r, y, Math.sin(a) * r); o.rotation.y = face; }
async function interior(s) {
  light(I.key, s.key); light(I.p1, s.p1); light(I.p2, s.p2); light(I.wl, s.wl); I.hemi.intensity = s.amb ?? .35; I.S.fog.density = s.fog ?? .0045; I.S.environmentIntensity = s.env ?? .05;
  M.day2.color.setRGB(3.2, 2.2, 1.25).multiplyScalar(s.doors ?? 1); M.day.color.setRGB(2.6, 2.9, 3.6).multiplyScalar(s.wins ?? 1);
  I.shafts.forEach((m, i) => { const k = Array.isArray(s.shaft) ? s.shaft[i] || 0 : s.shaft || 0; m.visible = k > 0; m.material.uniforms.k.value = k; m.material.uniforms.t.value = s.t; });
  I.low.forEach((m, i) => { const k = Array.isArray(s.low) ? s.low[i] || 0 : s.low || 0; m.visible = k > 0; m.material.uniforms.k.value = k; m.material.uniforms.t.value = s.t; m.material.uniforms.c.value.setRGB(.62, .78, 1); });
  I.dust.visible = s.dust !== 0; I.dust.material.uniforms.t.value = s.t; I.dust.material.uniforms.k.value = s.dust ?? .5; I.dust.material.uniforms.h.value = H;
  // whisperer at angle pi facing along the wall (towards -z), listener at angle 0
  on(I.pw, !s.noW); on(I.pm, !s.noM); at(I.pw, s.wa ?? Math.PI, RD - (s.wr ?? .62), s.wf ?? Math.PI + .12); at(I.pm, s.ma ?? 0, RD - (s.mr ?? .62), s.mf ?? Math.PI - .1);
  on(I.pc, s.clap !== undefined); if (s.clap !== undefined) { at(I.pc, s.wa ?? Math.PI, RD - .85, s.wf ?? Math.PI + .12); I.pc.userData.arms.forEach((m, i) => { m.rotation.y = (i ? 1 : -1) * s.clap; }); }
  on(I.disc, s.disc !== undefined); if (s.disc !== undefined) { I.disc.material.uniforms.m.value = await wtex(`tex/wg/${pad(Math.max(0, Math.min(199, Math.round(s.disc))))}.jpg`); I.disc.material.uniforms.k.value = s.discK ?? 1; }
  const c = I.curtain.material.uniforms; on(I.curtain, s.head !== undefined); if (s.head !== undefined) { c.h.value = s.head; c.len.value = s.len ?? 5; c.k.value = s.curK ?? 1; c.two.value = s.two ? 1 : 0; c.g.value = s.trail ?? 0; c.wl.value = s.wl_ ?? .42; }
  const q = I.ring.material.uniforms; on(I.ring, s.ringK); q.k.value = s.ringK || 0; q.d.value = s.ringD || 0; if (s.ringO) q.o.value.set(...s.ringO);
  for (const [m, a] of [[I.straight, s.str], [I.curve, s.crv]]) { on(m, a); if (a) { m.material.uniforms.k.value = a.k; m.material.uniforms.e.value = a.e ?? 1; m.material.uniforms.dash.value = a.dash || 0; if (a.c) m.material.uniforms.c.value.set(a.c); } }
  return I.S;
}
function exterior(s) {
  const a = s.sunRot || 0, d = SUN.clone().applyAxisAngle(new THREE.Vector3(0, 1, 0), a); if (s.sunEl) { d.y = Math.sin(s.sunEl); d.normalize(); } X.S.backgroundRotation.y = a; X.S.environmentRotation.y = a;
  const f = v3(s.focus || [0, 20, 0]), r = s.sh || 62; X.sun.target.position.copy(f); X.sun.position.copy(f).addScaledVector(d, 300); X.sun.target.updateMatrixWorld(); const c = X.sun.shadow.camera; c.left = c.bottom = -r; c.right = c.top = r; c.near = 20; c.far = 700; c.updateProjectionMatrix();
  X.sun.intensity = s.sunI ?? 4.4; X.sun.color.set(s.sunC || 0xffb878); X.S.backgroundIntensity = s.bg ?? 1.25; X.S.environmentIntensity = s.env ?? .75; X.S.fog.density = s.fog ?? .0016; X.S.fog.color.set(s.fogC || 0xd99a6a); X.hemi.intensity = s.amb ?? .55;
  on(X.mon, !s.field); on(X.gd, !s.field); on(X.hedge, !s.field); on(X.fld, s.field); X.shells.forEach((m, i) => { const h = s.shells?.[i]; m.visible = !!h && h[1] > .001; if (h) { m.scale.setScalar(Math.max(.01, h[0])); m.material.uniforms.k.value = h[1]; } });
  X.birds.forEach(g => { const u = g.userData, q = u.p + s.t * u.s * 2; g.position.set(Math.cos(q) * u.r, u.h + Math.sin(q * 2) * 2, Math.sin(q) * u.r + 6); g.rotation.y = -q; const f2 = Math.sin(s.t * 9 + u.p) * .5; u.x.rotation.z = f2; u.y.rotation.z = -f2; g.visible = !s.noBirds && !s.field; });
  R.clippingPlanes = s.clip !== undefined ? [new THREE.Plane(new THREE.Vector3(0, -1, 0), s.clip)] : [];
  return X.S;
}
async function labset(s) { on(Lb.block, s.block !== undefined); if (s.block !== undefined) Lb.block.position.set(0, .26 + s.block, 0); on(Lb.lath, s.lath !== undefined); if (s.lath !== undefined) Lb.lath.position.set(0, .32 + s.lath, -(1.1643 - .0254));
  on(Lb.sheet, s.wave); if (s.wave) { Lb.sheet.material.uniforms.m.value = await wtex(`tex/w${s.wave[0]}/${pad(Math.max(0, Math.min(149, Math.round(s.wave[1]))))}.jpg`); Lb.sheet.material.uniforms.k.value = s.wave[2] ?? 1; }
  const u = Lb.flame.material.uniforms; u.t.value = s.t; u.f.value = s.flare || 0; u.a.value = s.flameA ?? 1; Lb.fl.intensity = (1.2 + .5 * (s.flare || 0) + (s.flare || 0) * .5 * Math.sin(s.t * 31) * Math.sin(s.t * 17)) * (s.flameA ?? 1); Lb.key.intensity = s.kI ?? 26; return Lb.S; }
function deskset(s) { D.key.intensity = s.kI ?? 9; if (s.kp) D.key.position.set(...s.kp); D.fork.rotation.z = Math.sin(s.t * 140) * .012; return D.S; }
async function draw(s) {
  R.clippingPlanes = []; const S = s.set === 'x' ? exterior(s) : s.set === 'lab' ? await labset(s) : s.set === 'desk' ? deskset(s) : await interior(s);
  cam.fov = s.fov || 45; cam.near = s.near || .15; cam.up.set(...(s.up || [0, 1, 0])); cam.position.set(...s.pos); cam.lookAt(v3(s.look)); if (s.roll) cam.rotateZ(s.roll); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  if (s.set === 'lab') Lb.flame.quaternion.setFromEuler(new THREE.Euler(0, Math.atan2(cam.position.x - Lb.flame.position.x, cam.position.z - Lb.flame.position.z), 0));
  R.toneMappingExposure = s.exp || 1; R.render(S, cam); R.clippingPlanes = [];
  const out = {}; for (const [k, p] of Object.entries(s.mark || {})) { const v = v3(p).project(cam); out[k] = [v.x * .5 + .5, .5 - v.y * .5, v.z]; } if (s.data) out._d = s.data; return out;
}
const acc = document.createElement('canvas'); acc.width = W; acc.height = H; const ax = acc.getContext('2d'); let useAcc = false;
const st = (id, a, b, f) => { const s = SHOTS[id]((f - a) / Math.max(1, b - a - 1), (b - a) / 30, (f - a) / 30, f / 30); s.t = f / 30; return s; };
window.renderShot = async (id, a, b, f) => { const s0 = st(id, a, b, f), n = s0.mb || 1; useAcc = n > 1; if (n === 1) return draw(s0); let out; for (let i = 0; i < n; i++) { const s = st(id, a, b, Math.min(b - 1, Math.max(a, f + (i / n - .5 + .5 / n) * .6))); const o = await draw(s); if (i === Math.floor(n / 2)) out = o; ax.globalAlpha = 1 / (i + 1); ax.drawImage(cv, 0, 0); } ax.globalAlpha = 1; return out; };
window.setCues = (c) => Object.assign(window.CUES, c);
window.drawState = async (js) => { const s = eval('(' + js + ')'); s.t = s.t || 3; return draw(s); };
window.grab = (q = .93) => (useAcc ? acc : cv).toDataURL('image/jpeg', q); window.stats = () => JSON.stringify(R.info.render); window.ready = true;
