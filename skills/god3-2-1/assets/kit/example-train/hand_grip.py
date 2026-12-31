"""Right hand of the driver, closed round an upright brake grip. MakeHuman base (CC0). Folder with base.obj, default.mhskel, default_weights.mhw: set MAKEHUMAN. Writes tmp/hand_mesh.npz and prints every contact and joint measure.
Hand frame: origin = middle of the grip on the bar, Y = along the bar to the thumb side (up), X = from the palm to the fingers' far side, metres."""
import json, os, sys, time
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
os.makedirs('tmp', exist_ok=True); T0 = time.time(); E = os.environ.get('MAKEHUMAN', 'makehuman'); R = .0165; SC = .1 * 1.05
V = []; F = []; g = None
for l in open(E + '/base.obj', encoding='utf8'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g = l.split()[1]
    elif l.startswith('f ') and g == 'body': F.append([int(p.split('/')[0]) - 1 for p in l.split()[1:]])
V = np.array(V) * SC; S = json.load(open(E + '/default.mhskel')); J = S['joints']; B = S['bones']
hd = lambda b: V[J[B[b]['head']]].mean(0); tl = lambda b: V[J[B[b]['tail']]].mean(0)
W = json.load(open(E + '/default_weights.mhw'))['weights']
GR = {'arm': ['lowerarm01.R', 'lowerarm02.R', 'upperarm02.R', 'upperarm01.R'], 'hand': ['wrist.R'] + [f'metacarpal{i}.R' for i in range(1, 5)]}
for f in range(1, 6):
    for j in range(1, 4): GR[f'{f}{j}'] = [f'finger{f}-{j}.R']
N_ = list(GR); w = np.zeros((len(V), len(N_)))
for i, n in enumerate(N_):
    for b in GR[n]:
        for v, x in W.get(b, []): w[v, i] += x
sel = w.sum(1) > .5; F = [f for f in F if all(sel[v] for v in f) and len(f) == 4]
up = np.zeros(len(V));
for v, x in W['upperarm02.R'] + W['upperarm01.R']: up[v] += x
F = np.array([f for f in F if up[f].max() < .3]); ids = np.unique(F); mp = -np.ones(len(V), int); mp[ids] = np.arange(len(ids)); F = mp[F]; P = V[ids]; w = w[ids]; w /= w.sum(1, keepdims=True)
print(len(P), 'points', len(F), 'faces')
# --- hand directions
un = lambda a: a / max(np.linalg.norm(a), 1e-12)
wr = hd('wrist.R'); kn = np.array([hd(f'finger{f}-1.R') for f in range(2, 6)]); X = un(kn.mean(0) - wr); K = kn[3] - kn[0]; K = un(K - X * (K @ X)); Nn = np.cross(X, K); Nn *= np.sign(Nn[0])
print('palm', Nn.round(2), 'fingers', X.round(2), 'width', round(np.linalg.norm(kn[3] - kn[0]) * 1000), 'mm')
# --- Catmull-Clark as a matrix
def cc(F, n):
    ed = {}; fa = [[] for _ in range(n)]
    for i, f in enumerate(F):
        for a, b in zip(f, np.roll(f, -1)): ed.setdefault((min(a, b), max(a, b)), []).append(i)
    ei = {e: i for i, e in enumerate(ed)}; nf = len(F); ne = len(ed); r = []; c = []; d = []
    def add(i, L):
        for j, x in L: r.append(i); c.append(j); d.append(x)
    fp = lambda i, x: [(v, x / 4) for v in F[i]]
    for i in range(nf): add(n + i, fp(i, 1))
    bo = {}; ve = [[] for _ in range(n)]
    for (a, b), L in ed.items():
        ve[a].append(b); ve[b].append(a); k = n + nf + ei[(a, b)]
        if len(L) == 1: add(k, [(a, .5), (b, .5)]); bo.setdefault(a, []).append(b); bo.setdefault(b, []).append(a)
        else: add(k, [(a, .25), (b, .25)] + fp(L[0], .25) + fp(L[1], .25))
    for i, f in enumerate(F):
        for v in f: fa[v].append(i)
    for v in range(n):
        if v in bo: add(v, [(v, .75)] + [(q, .125) for q in bo[v][:2]]); continue
        m = len(ve[v]); L = [(v, (m - 3) / m + 1 / m)]
        for q in ve[v]: L.append((q, 1 / m / m))
        for i in fa[v]: L += fp(i, 1 / m / m)
        add(v, L)
    G = []
    for i, f in enumerate(F):
        for k in range(4):
            a, b, z = f[k], f[(k + 1) % 4], f[k - 1]; G.append([a, n + nf + ei[(min(a, b), max(a, b))], n + i, n + nf + ei[(min(a, z), max(a, z))]])
    return csr_matrix((d, (r, c)), shape=(n + nf + ne, n)), np.array(G)
A1, F1 = cc(F, len(P)); A2, F2 = cc(F1, A1.shape[0]); A3, F3 = cc(F2, A2.shape[0]); S1 = A1; S3 = A3 @ A2 @ A1; w1 = S1 @ w; dom = np.array(N_)[w1.argmax(1)]
def norm(p, f):
    n = np.cross(p[f[:, 2]] - p[f[:, 0]], p[f[:, 3]] - p[f[:, 1]]); o = np.zeros_like(p)
    for k in range(4): np.add.at(o, f[:, k], n)
    return o / (np.linalg.norm(o, axis=1, keepdims=True) + 1e-12)
# --- real finger thickness: the resting model is slim
np0 = norm(P, F); fing = sum(w[:, N_.index(f'{f}{j}')] for f in range(2, 6) for j in (1, 2, 3)); thu = sum(w[:, N_.index(f'1{j}')] for j in (1, 2, 3)); INF = float(os.environ.get('INF', '.0016'))
r0 = S1 @ P; P = P + np0 * (fing * INF + thu * INF * .6)[:, None]
for f in range(2, 6):
    for a_, k_ in ((r0, 'before'), (S1 @ P, 'now')):
        s_ = np.where(dom == f'{f}2')[0]; y = (a_[s_] @ K) ; x_ = un(tl(f'finger{f}-3.R') - hd(f'finger{f}-1.R')); l_ = un(np.cross(x_, Nn)); print('finger', f, k_, 'wide mm', round(np.ptp(a_[s_] @ l_) * 1000, 1), end='  ')
print()
# --- pose
def rot(ax, a, c):
    ax = un(ax); q = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); m = np.eye(4); m[:3, :3] = np.eye(3) + np.sin(a) * q + (1 - np.cos(a)) * q @ q; m[:3, 3] = c - m[:3, :3] @ c; return m
D = np.pi / 180; ang = {f: [0., 0., 0., 0.] for f in range(2, 6)}; th = np.zeros(6)
def mats():
    M = {'arm': np.eye(4), 'hand': np.eye(4)}
    for f in range(2, 6):
        a = ang[f]; h = [hd(f'finger{f}-{j}.R') for j in (1, 2, 3)]; x = un(tl(f'finger{f}-3.R') - h[0]); ax = np.cross(x, Nn)
        m = rot(ax, a[1] * D, h[0]) if 0 else rot(ax, a[1] * D, h[0]) @ rot(Nn, a[0] * D, h[0]); M[f'{f}1'] = m; m = m @ rot(ax, a[2] * D, h[1]); M[f'{f}2'] = m; M[f'{f}3'] = m @ rot(ax, a[3] * D, h[2])
    h = [hd(f'finger1-{j}.R') for j in (1, 2, 3)]; x = un(tl('finger1-3.R') - h[0]); r = th[:3] + 1e-7; l = np.linalg.norm(r); m = rot(r / l, l * D, h[0]); ax = un(np.cross(x, un(np.cross(np.cross(x, Nn * .5 + K * .85), x))))
    M['11'] = m; m = m @ rot(ax, th[3] * D, h[1]); M['12'] = m; M['13'] = m @ rot(ax, th[4] * D, h[2]); return M
def pose(w, P, M=None):
    M = M or mats(); o = np.zeros_like(P); H = np.c_[P, np.ones(len(P))]
    for i, n in enumerate(N_):
        k = w[:, i] > 0
        if k.any(): o[k] += w[k, i:i + 1] * (H[k] @ M[n].T)[:, :3]
    return o
low = lambda: S1 @ pose(w, P)
# --- the bar: lies across the palm just under the finger roots, a little oblique
d = un(-K * np.cos(10 * D) - X * np.sin(10 * D)); d = un(d - Nn * (d @ Nn)); c0 = kn[:4].mean(0) - X * .010 + K * .000
q0 = low(); hk = np.isin(dom, ['hand'])
ax_d = lambda p, c, d_=None: np.linalg.norm((p - c) - ((p - c) @ (d if d_ is None else d_))[:, None] * (d if d_ is None else d_), axis=1)
SOFT = .0045; best = None; root = [np.where(hk & (np.linalg.norm(S1 @ P - (kn[f] + Nn * .012 - X * .004), axis=1) < .014))[0] for f in range(4)]
SHS = [float(sys.argv[1])] if len(sys.argv) > 1 else [.012, .016, .020]
for SH in SHS:
    for a_ in (0, 6, 12, 18, 24):
        for b_ in (-12, -6, 0, 6, 12):
            dd = un(-K * np.cos(a_ * D) - X * np.sin(a_ * D) + Nn * np.tan(b_ * D)); cc_ = kn[:4].mean(0) - X * SH; lo, hi = 0., .08; k = hk & (abs((q0 - cc_) @ dd) < .055)
            for _ in range(24):
                m = (lo + hi) / 2; b0 = ax_d(q0[k], cc_ + Nn * m, dd) - R; lo, hi = (lo, m) if b0.min() > -SOFT else (m, hi)
            cx = cc_ + Nn * hi; g_ = [max(0, (ax_d(q0[z], cx, dd) - R).min()) * 1000 for z in root]; s_ = max(g_) + .5 * sum(g_) + .03 * abs(a_ - 10) + 40 * abs(SH - .016)
            if best is None or s_ < best[0]: best = (s_, SH, a_, b_, dd, cx, g_)
_, SH, a_, b_, d, c, g_ = best; bd = lambda p: ax_d(p, c) - R; print('seat: behind the knuckles', SH, 'slant', a_, 'lean', b_, 'palm to bar below each finger mm', [round(x, 1) for x in g_])
seg = {n: np.where(dom == n)[0] for n in N_}
# bend that the resting model already has, so that limits are true human angles
RB = {}
for f in range(1, 6):
    h = [hd(f'finger{f}-{k}.R') for k in (1, 2, 3)] + [tl(f'finger{f}-3.R')]; b0 = un(h[1] - h[0]); b1 = un(h[2] - h[1]); b2 = un(h[3] - h[2]); a = lambda p, r: np.degrees(np.arccos(np.clip(p @ r, -1, 1)))
    RB[f] = [np.degrees(np.arcsin(np.clip(b0 @ Nn, -1, 1))), a(b0, b1), a(b1, b2)]
print('bend at rest', {k: [round(x) for x in v] for k, v in RB.items()})
# far half of the first bone, so that the web between the roots does not count as closeness
far = {}
for f in range(2, 6):
    h0, h1 = hd(f'finger{f}-1.R'), hd(f'finger{f}-2.R'); x = un(h1 - h0); s = (S1 @ P - h0) @ x / np.linalg.norm(h1 - h0); far[f] = np.where((dom == f'{f}1') & (s > .55))[0]
part = lambda f: [far[f], seg[f'{f}2'], seg[f'{f}3']]
def sgap(a, p, n, tr, idx):
    e, i = tr.query(p[a]); s = ((p[a] - p[idx][i]) * n[idx][i]).sum(1); return np.where((s < 0) & (e < .012), -np.minimum(e, -s + 1e-5), e)
hu = ((50, 25, 88), (78, 45, 108), (42, 15, 72))
def fcost(x, f, g, out=False):
    ang[f][:] = x; p = low(); E = 0; con = []; gaps = []
    for k, w_ in zip((1, 2, 3), (.25, 1, 1)):
        m = bd(p[seg[f'{f}{k}']]); b = m.min(); con.append(b); E += w_ * max(b - .0004, 0) ** 2 * 4e5 + (np.minimum(m + .0006, 0) ** 2).sum() * 3e6
    for k in range(3):
        t = x[k + 1] + RB[f][k]; T, l, h = hu[k]; E += ((t - T) / 40) ** 2 * .5 + (max(0, l - t) ** 2 + max(0, t - h) ** 2) * .02
    E += (x[0] / 14) ** 2 * .10 + max(0, abs(x[0]) - 20) ** 2 * .05
    if g:
        G = np.r_[tuple(part(g))]; n = NG[0]; tr = NG[1]
        for a, w_ in zip(part(f), (4, 2.5, .5)): s = sgap(a, NG[2], n, tr, G) if 0 else None; e, i = tr.query(p[a]); q = NG[2][G]; sn = ((p[a] - q[i]) * n[G][i]).sum(1); s = np.where((sn < 0) & (e < .012), sn, e); m = s.min(); gaps.append(m); E += w_ * (max(m - .0004, 0) ** 2 * 3e5 + (np.minimum(s + .0005, 0) ** 2).sum() * 2e6)
    return (E, con, gaps) if out else E
for f, g in ((3, 0), (2, 3), (4, 3), (5, 4)):
    if g: p = low(); NG = (norm(p, F1), cKDTree(p[np.r_[tuple(part(g))]]), p)
    best = None
    for s0 in ((0,) if not g else (-14, -5, 5, 14)):
        x0 = np.array([s0, 50 - RB[f][0], 78 - RB[f][1], 42 - RB[f][2]]); r = minimize(fcost, x0, args=(f, g), method='Nelder-Mead', options=dict(maxfev=220, initial_simplex=x0 + np.vstack([np.zeros(4), np.diag([5, 12, 12, 12])])))
        if best is None or r.fun < best.fun: best = r
    r = minimize(fcost, best.x, args=(f, g), method='Nelder-Mead', options=dict(maxfev=260)); E, con, gaps = fcost(r.x, f, g, True)
    print('finger', f, 'spread', round(r.x[0]), 'true bends', [round(r.x[k + 1] + RB[f][k]) for k in range(3)], 'skin to bar mm', [round(x * 1000, 1) for x in con], 'gap to', g, [round(x * 1000, 1) for x in gaps], 'cost', round(E, 2), round(time.time() - T0), 's', flush=True)
# --- thumb: comes round the other side, its pad on the bar, tip beside the index or middle finger
isT = np.array([x[0] == '1' for x in dom]); tip = dom == '13'; isI = np.array([x[0] in '23' for x in dom]); p = low(); nI = norm(p, F1); tr = cKDTree(p[isI]); pI = p[isI]; nI = nI[isI]
h3, t3 = hd('finger1-3.R'), tl('finger1-3.R'); x3 = un(t3 - h3); pv = un(Nn * .5 + K * .85); pv = un(pv - x3 * (pv @ x3)); r1 = S1 @ P; pad = np.where(tip & (((r1 - h3) @ x3) > .35 * np.linalg.norm(t3 - h3)) & (norm(r1, F1) @ pv > .75))[0]; print('pad points', len(pad))
def cost(x, out=False):
    th[:5] = x; M = mats(); q = S1 @ pose(w, P, M); a = q[isT]; b = bd(a); t = bd(q[pad]); e, i = tr.query(a); s = ((a - pI[i]) * nI[i]).sum(1); pen = np.where((s < 0) & (e < .012), -s, 0); near = tr.query(q[tip])[0].min()
    tp = q[tip].mean(0) - c; tn = tp - d * (tp @ d); ro = un((q[hk].mean(0) - c) - d * ((q[hk].mean(0) - c) @ d)); wrap = un(tn) @ ro
    if out: return b.min(), t.min(), t.mean(), pen.max(), near, wrap
    return 3e6 * (np.minimum(b + .0006, 0) ** 2).sum() + 2e6 * (np.maximum(pen - .0006, 0) ** 2).sum() + 4e5 * max(t.min() - .0002, 0) ** 2 + 6e4 * max(t.mean() - .0015, 0) ** 2 + 1.2e5 * max(near - .0012, 0) ** 2 + .6 * max(0, wrap + .15) ** 2 + ((x[:3] / 45) ** 2).sum() * .25 + .02 * (max(0, x[3] - 55) ** 2 + max(0, -5 - x[3]) ** 2 + max(0, x[4] - 70) ** 2 + max(0, -5 - x[4]) ** 2) + ((x[3] - 25) / 40) ** 2 * .2 + ((x[4] - 25) / 40) ** 2 * .2
best = None; rng = np.random.default_rng(3); t1 = time.time()
for s in range(30):
    x0 = np.r_[rng.uniform(-45, 45, 3), 25, 30] if s else np.array([0, 0, 0, 20, 25.]); r = minimize(cost, x0, method='Nelder-Mead', options=dict(maxfev=260, initial_simplex=x0 + np.vstack([np.zeros(5), np.eye(5) * 14])))
    if best is None or r.fun < best.fun: best = r
    if time.time() - t1 > 45: break
r = minimize(cost, best.x, method='Nelder-Mead', options=dict(maxfev=600)); b = cost(r.x, True); print('thumb', r.x.round(0), 'cost', round(r.fun, 3), 'deepest', round(b[0] * 1000, 2), 'pad to bar min/mean', round(b[1] * 1000, 2), round(b[2] * 1000, 2), 'into finger', round(b[3] * 1000, 2), 'tip to finger', round(b[4] * 1000, 2), 'round the bar', round(b[5], 2), round(time.time() - T0), 's')
np.savez('tmp/hand_pose.npz', ang=np.array([ang[f] for f in range(2, 6)]), th=th, c=c, d=d)
# --- final surface in the grip frame
Q = S3 @ pose(w, P); wh3 = (S3 @ w)
# flesh that would be inside the grip is pressed aside, never through it
v_ = (Q - c) - ((Q - c) @ d)[:, None] * d; l_ = np.linalg.norm(v_, axis=1); k_ = l_ < R + .0002; print('pressed skin: deepest mm', round((R - l_.min()) * 1000, 2), 'points', int(k_.sum())); Q[k_] += v_[k_] / l_[k_, None] * (R + .0002 - l_[k_])[:, None]
rest = S3 @ P; ws = S3 @ w
Y = d; X3 = un(Nn - Y * (Nn @ Y)); Z3 = np.cross(X3, Y); BA = np.array([X3, Y, Z3]); loc = lambda p: (p - c) @ BA.T
print('wrist in grip frame', loc(wr[None]).round(4), 'elbow', loc(hd('lowerarm01.R')[None]).round(4), 'points', len(Q))
for f in range(2, 6): print(f, 'bend', [round(x) for x in ang[f]])
u = np.isin(np.array(N_)[ws.argmax(1)], ['arm'], invert=True); print('deepest skin in bar mm', round(bd(Q[u]).min() * 1000, 2))
np.savez('tmp/hand_mesh.npz', Q=loc(Q), rest=rest, ws=ws, F=F3, names=np.array(N_), BA=BA, c=c, X=X, K=K, Nn=Nn, J=np.array([[hd(f'finger{f}-{j}.R') for j in (1, 2, 3)] + [tl(f'finger{f}-3.R')] for f in range(1, 6)]), wr=wr, wrl=loc(wr[None])[0], ell=loc(hd('lowerarm01.R')[None])[0])
print(round(time.time() - T0), 's')
