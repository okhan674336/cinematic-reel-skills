#!/usr/bin/env python3
"""Where did the photographer stand? Finds the camera of a real photo from named points of our model, and says how far each point is off.
Then the model can be drawn from the same place and laid beside the photo (match.py). New in god3.2.1, used for the ore locomotive.
  photo_cam.py new points.csv                      an empty point sheet
  photo_cam.py points.csv WIDTH HEIGHT [cam.json]  size of the photo in pixels
points.csv: name,x,y,z,px,py   model place in metres (y is up), and the same point in the photo in pixels from the top left.
Take 10 or more points, spread over the whole thing and at different depths, not all on one wall. Needs numpy and scipy."""
import sys, csv, json, pathlib
sys.stdout.reconfigure(encoding="utf-8")

def solve(f, W, H, out=None):
    import numpy as np
    from scipy.optimize import least_squares
    with open(f, encoding="utf-8-sig", newline="") as h: R = [r for r in csv.DictReader(h) if (r.get("px") or "").strip()]
    if len(R) < 6: raise SystemExit("STOP  at least 6 points are needed, 10 or more are better")
    X = np.array([[float(r[k]) for k in "xyz"] for r in R]); U = np.array([[float(r["px"]), float(r["py"])] for r in R]); M = X.mean(0); size = np.ptp(X, axis=0).max()
    def proj(q):
        a, b, r, f = q[3], q[4], q[5], np.exp(q[6]) * W; d = np.array([np.cos(b) * np.cos(a), np.sin(b), np.cos(b) * np.sin(a)]); S = np.cross(d, [0, 1, 0]); S = S / np.linalg.norm(S); u = np.cross(S, d); S, u = S * np.cos(r) + u * np.sin(r), u * np.cos(r) - S * np.sin(r); v = X - q[:3]; z = v @ d; z = np.where(z < .05, .05, z)
        return np.c_[W / 2 + f * (v @ S) / z, H / 2 - f * (v @ u) / z], d, u, z
    best = None
    for D in (.8, 1.6, 4):
        for k in range(12):                                             # all round the thing, near and far: a wrong start finds a wrong place
            a = k * np.pi / 6; p = M + size * D * np.array([np.cos(a), .12, np.sin(a)]); v = M - p; q0 = [*p, np.arctan2(v[2], v[0]), np.arcsin(v[1] / np.linalg.norm(v)), 0, np.log(max(.6, D))]
            s = least_squares(lambda q: (proj(q)[0] - U).ravel(), q0, loss="soft_l1", f_scale=W / 300, max_nfev=300, x_scale=[size] * 3 + [.3] * 4)
            if best is None or s.cost < best.cost: best = s
    q = best.x; Q, d, u, z = proj(q); m = np.exp(q[6]) * W / z; E = np.hypot(*(Q - U).T) / m; fov = float(np.degrees(2 * np.arctan(H / 2 / (np.exp(q[6]) * W))))
    print("camera", q[:3].round(2), "upright angle of view %.1f degrees" % fov)
    for r, e, k, s in zip(R, Q - U, m, E): print(("ok    " if s < .02 * size else "LOOK  ") + f"{r['name'][:30]:30} {e[0] / k * 100:7.1f} cm to the side {-e[1] / k * 100:7.1f} cm up")
    print(f"worst {E.max() * 100:.1f} cm, that is {E.max() / size * 100:.2f}% of the size. One point alone far off: read it again in the photo. A group off together: the model is wrong there.")
    if out: pathlib.Path(out).write_text(json.dumps(dict(p=q[:3].tolist(), t=(q[:3] + d * size).tolist(), up=u.tolist(), fov=fov)), encoding="utf-8"); print("->", out)
    return E.max() / size

def selftest():
    import numpy as np, tempfile
    g = np.random.default_rng(1); X = g.uniform([-11, 0, -1.4], [11, 4.4, 1.4], (14, 3)); C = np.array([24., 2.4, 8.]); d = np.array([0, 2, 0]) - C; d /= np.linalg.norm(d); S = np.cross(d, [0, 1, 0]); S /= np.linalg.norm(S); u = np.cross(S, d); v = X - C; z = v @ d; P = np.c_[960 + 2400 * (v @ S) / z, 640 - 2400 * (v @ u) / z]
    with tempfile.TemporaryDirectory() as t:
        f = pathlib.Path(t) / "p.csv"; f.write_text("name,x,y,z,px,py\n" + "\n".join(f"p{i},{a[0]},{a[1]},{a[2]},{b[0]},{b[1]}" for i, (a, b) in enumerate(zip(X, P)))); e = solve(f, 1920, 1280)
    print("selftest", "ok" if e < .001 else "FAILED"); return e < .001

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["new"] and len(a) == 2:
        if pathlib.Path(a[1]).exists(): raise SystemExit("exists already")
        pathlib.Path(a[1]).write_text("name,x,y,z,px,py\nfront left lamp,10.86,1.97,0.98,,\n", encoding="utf-8"); print("made", a[1])
    elif a == ["selftest"]: sys.exit(0 if selftest() else 1)
    elif len(a) in (3, 4): solve(a[0], int(a[1]), int(a[2]), a[3] if len(a) > 3 else None)
    else: print(__doc__)
