"""TEMPLATE (warm earthy 3D). Copy into the Short's work folder with kit.py, keep the infrastructure
(palette, background, 3D/neon helpers, captions, frame(), render loop) and replace the sc_* scene
functions + SCENES dict with the new topic's scenes. SCENES keys must equal the ids in short.json.
"""
"""Short 02 - 'Taare tim-timaate kyun hain, par planet nahi?'  1080x1920 @30fps.
Warm earthy palette, 3D-shaded objects.

python3 s02.py stills            # test stills
python3 s02.py still <t>         # one still at time t
python3 s02.py scenes            # render all scene files to scenes/
python3 s02.py scene <id>        # re-render one scene
"""
import json, math, os, subprocess, sys
import numpy as np
import skia
from scipy.ndimage import gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as R  # fonts, paint, easing (copy scripts/kit.py next to this file)

W, H, FPS = 1080, 1920, 30
XF = 0.25
paint, col, clamp, prog = R.paint, R.col, R.clamp, R.prog
ease_out, ease_in_out, ease_back = R.ease_out, R.ease_in_out, R.ease_back
POP_B, POP_M = R.POP_B, R.POP_M
rng = np.random.default_rng(2027)

# ------------------------------------------------------------------ earthy warm palette
CREAM = (252, 240, 220)
SAND = (236, 212, 172)
OCHRE = (222, 164, 70)
AMBER = (246, 178, 62)
ORANGE = (230, 118, 48)
TERRA = (204, 90, 60)
RUST = (150, 60, 38)
CLAY = (182, 118, 84)
BROWN = (78, 46, 30)
DARK = (28, 16, 11)
OLIVE = (132, 146, 78)
SAGE = (168, 182, 128)
MOSS = (88, 104, 60)
ROSE = (232, 140, 120)


def lighten(c, k):
    return tuple(int(v + (255 - v) * k) for v in c)


def darken(c, k):
    return tuple(int(v * (1 - k)) for v in c)


def mix(c1, c2, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))


def img_from_rgba(arr):
    return skia.Image.fromarray(np.ascontiguousarray(np.clip(arr, 0, 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType)


def flick(T, seed, speed=1.0):
    """Irregular 0..1 flicker used for twinkling."""
    s = seed * 1.7
    v = (0.45 * math.sin(T * 13.1 * speed + s) + 0.3 * math.sin(T * 7.3 * speed + s * 2.1)
         + 0.25 * math.sin(T * 23.7 * speed + s * 0.7))
    return clamp(0.5 + 0.5 * v)


# ------------------------------------------------------------------ sky (warm)
SKY_W, SKY_H = 1240, 2120


def build_sky():
    yy, xx = np.mgrid[0:SKY_H, 0:SKY_W].astype(np.float32)
    v = yy / SKY_H
    top = np.array([13, 8, 7], np.float32)
    mid = np.array([33, 19, 14], np.float32)
    low = np.array([84, 44, 28], np.float32)
    rgb = np.where(v[..., None] < 0.6, top + (mid - top) * (v[..., None] / 0.6),
                   mid + (low - mid) * ((v[..., None] - 0.6) / 0.4))
    d = (xx * 0.62 - yy * 0.38 + 420) / 270.0
    band = np.exp(-d ** 2)
    n1 = gaussian_filter(rng.standard_normal((SKY_H // 4, SKY_W // 4)), 6)
    n2 = gaussian_filter(rng.standard_normal((SKY_H // 4, SKY_W // 4)), 2)
    n1 = np.kron(n1, np.ones((4, 4)))[:SKY_H, :SKY_W]
    n2 = np.kron(n2, np.ones((4, 4)))[:SKY_H, :SKY_W]
    n1 = (n1 - n1.min()) / (np.ptp(n1) + 1e-9)
    n2 = (n2 - n2.min()) / (np.ptp(n2) + 1e-9)
    glow = band * (0.45 + 0.75 * n1)
    dust = band * np.clip(n2 - 0.55, 0, 1) * 2.2
    mw = np.array([196, 150, 108], np.float32)
    rose = np.array([170, 96, 76], np.float32)
    rgb = rgb + glow[..., None] * mw * 0.5 + (glow * n2)[..., None] * rose * 0.3
    rgb = rgb * (1 - 0.6 * np.clip(dust, 0, 1))[..., None]
    hz = np.clip((v - 0.76) / 0.24, 0, 1) ** 2
    rgb = rgb + hz[..., None] * np.array([96, 50, 26], np.float32)
    out = np.clip(rgb, 0, 255)
    n = 3800
    sx = rng.uniform(0, SKY_W, n)
    sy = rng.uniform(0, SKY_H * 0.9, n)
    keep = rng.uniform(0, 1, n) < (0.35 + 0.65 * np.exp(-((sx * 0.62 - sy * 0.38 + 420) / 300.0) ** 2))
    sx, sy = sx[keep], sy[keep]
    mags = rng.uniform(0, 1, len(sx)) ** 3
    tints = np.array([[255, 246, 228], [255, 222, 176], [255, 204, 170], [226, 236, 200]], np.float32)
    for x, y, m in zip(sx, sy, mags):
        xi, yi = int(x), int(y)
        c = tints[rng.integers(0, 4)] * (0.35 + 0.65 * m)
        r = 1 if m < 0.6 else 2
        y0, y1, x0, x1 = max(0, yi - r), min(SKY_H, yi + r), max(0, xi - r), min(SKY_W, xi + r)
        out[y0:y1, x0:x1] = np.maximum(out[y0:y1, x0:x1], c * (0.6 if r == 2 else 1.0))
        out[yi:yi + 1, xi:xi + 1] = np.maximum(out[yi:yi + 1, xi:xi + 1], c)
    a = np.full((SKY_H, SKY_W, 1), 255, np.float32)
    return img_from_rgba(np.concatenate([out, a], 2))


def build_vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    a = np.clip((d - 0.55) / 0.6, 0, 1) ** 1.6 * 190
    arr = np.zeros((H, W, 4), np.float32)
    arr[..., 0], arr[..., 1], arr[..., 2] = 18, 8, 4
    arr[..., 3] = a
    return img_from_rgba(arr)


def build_grain():
    g = rng.normal(0, 1, (H // 2, W // 2))
    g = np.kron(g, np.ones((2, 2)))
    arr = np.zeros((H, W, 4), np.float32)
    v = np.clip(128 + g * 60, 0, 255)
    arr[..., 0] = v
    arr[..., 1] = v * 0.96
    arr[..., 2] = v * 0.9
    arr[..., 3] = 10
    return img_from_rgba(arr)


SKY = build_sky()
VIG = build_vignette()
GRAIN = build_grain()
TW = [(float(rng.uniform(0, W)), float(rng.uniform(0, H * 0.75)), float(rng.uniform(1.6, 3.2)),
       float(rng.uniform(0, 6.28)), float(rng.uniform(1.5, 4.0))) for _ in range(80)]
STEADY = {"flag": False}


def draw_sky(cv, T, zoom=1.0):
    cv.save()
    cv.translate(W / 2, H / 2)
    cv.scale(zoom, zoom)
    cv.drawImage(SKY, -SKY_W / 2 - 40 * math.sin(T * 0.05), -SKY_H / 2 - 30 + 18 * math.sin(T * 0.04))
    cv.restore()
    for (x, y, r, ph, sp) in TW:
        tw = 0.75 if STEADY["flag"] else 0.5 + 0.5 * math.sin(ph + sp * T)
        cv.drawCircle(x, y, r * (0.7 + 0.3 * tw), paint(CREAM, 120 + 135 * tw))


def post(cv):
    cv.drawImage(VIG, 0, 0)
    cv.drawImage(GRAIN, 0, 0)


# ------------------------------------------------------------------ 3D helpers
def radial(cx, cy, r, colors, pos, alphas=None):
    cs = [col(c, 255 if alphas is None else alphas[i]) for i, c in enumerate(colors)]
    return skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(r, 1), cs, pos)


def linear(x0, y0, x1, y1, colors, pos, alphas=None):
    cs = [col(c, 255 if alphas is None else alphas[i]) for i, c in enumerate(colors)]
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cs, pos)


def shadow(cv, x, y, rx, ry, a=255):
    cv.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), paint((0, 0, 0), a * 0.45, blur=ry * 0.8))


def sphere(cv, x, y, r, base, a=255, light=(-0.42, -0.5), rim=AMBER, spec=0.55, clip_extra=None):
    lx, ly = x + light[0] * r * 0.75, y + light[1] * r * 0.75
    p = paint(base, a, shader=radial(lx, ly, r * 1.75, [lighten(base, 0.42), base, darken(base, 0.55), darken(base, 0.8)],
                                         [0.0, 0.32, 0.78, 1.0]))
    cv.drawCircle(x, y, r, p)
    if clip_extra:
        clip_extra()
    if rim is not None:
        rp = paint(rim, a, stroke=max(2.0, r * 0.07), blur=r * 0.03,
                   shader=linear(x + light[0] * r, y + light[1] * r, x - light[0] * r, y - light[1] * r,
                                 [rim, rim], [0.55, 1.0], [0, 200]))
        cv.drawCircle(x, y, r * 0.97, rp)
    if spec > 0:
        sr = r * 0.28
        cv.drawOval(skia.Rect(lx - sr, ly - sr * 0.7, lx + sr, ly + sr * 0.7), paint(CREAM, a * spec, blur=sr * 0.6))


def text3d(cv, s, x, y, size, face=CREAM, side=RUST, depth=None, a=255, p=1.0, font=None, rot=0.0):
    if a <= 0 or p <= 0:
        return 0
    f = skia.Font(font or POP_B, size)
    w = f.measureText(s)
    depth = depth if depth is not None else max(4, int(size * 0.09))
    sc = 1.5 - 0.5 * ease_back(p) if p < 1 else 1.0
    aa = a * clamp(p * 3)
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(sc, sc)
    x0 = -w / 2
    cv.drawString(s, x0 + depth * 0.6, depth + 10, f, paint((0, 0, 0), aa * 0.55, blur=size * 0.08))
    for k in range(depth, 0, -1):
        cv.drawString(s, x0, k, f, paint(darken(side, 0.35 * k / depth), aa))
    cv.drawString(s, x0, 0, f, paint(DARK, aa, stroke=size * 0.06))
    cv.drawString(s, x0, 0, f, paint(face, aa, shader=linear(0, -size * 0.75, 0, 0, [lighten(face, 0.5), face, darken(face, 0.12)], [0, 0.55, 1])))
    cv.restore()
    return w


def chip3d(cv, x, y, w, h, text, sub, a, c=AMBER, tc=DARK, p=1.0):
    if a <= 0 or p <= 0:
        return
    sc = 0.6 + 0.4 * ease_back(clamp(p))
    aa = a * clamp(p * 3)
    cv.save()
    cv.translate(x, y)
    cv.scale(sc, sc)
    d = h * 0.12
    rr = lambda dy: skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2 + dy, w / 2, h / 2 + dy), h / 2.4, h / 2.4)
    cv.drawRRect(rr(d + 8), paint((0, 0, 0), aa * 0.5, blur=10))
    cv.drawRRect(rr(d), paint(darken(c, 0.45), aa))
    cv.drawRRect(rr(0), paint(c, aa, shader=linear(0, -h / 2, 0, h / 2, [lighten(c, 0.35), c, darken(c, 0.12)], [0, 0.5, 1])))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 6, -h / 2 + 4, w / 2 - 6, -h / 2 + 10), 6, 6), paint(CREAM, aa * 0.35, blur=2))
    f1 = skia.Font(POP_B, h * (0.38 if sub else 0.46))
    R.text_center(cv, text, 0, (h * -0.02 if sub else h * 0.16), f1, paint(tc, aa))
    if sub:
        f2 = skia.Font(POP_M, h * 0.22)
        R.text_center(cv, sub, 0, h * 0.3, f2, paint(darken(tc, 0) if tc != DARK else BROWN, aa))
    cv.restore()


def stamp3d(cv, s, x, y, p, c=TERRA, size=120, rot=-7):
    if p <= 0:
        return
    sc = 2.0 - 1.0 * ease_out(p)
    aa = 255 * clamp(p * 4)
    f = skia.Font(POP_B, size)
    w = f.measureText(s)
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(sc, sc)
    rect = skia.Rect(-w / 2 - 40, -size * 0.95, w / 2 + 40, size * 0.35)
    d = 12
    cv.drawRRect(skia.RRect.MakeRectXY(rect.makeOffset(6, d + 10), 26, 26), paint((0, 0, 0), aa * 0.5, blur=14))
    cv.drawRRect(skia.RRect.MakeRectXY(rect.makeOffset(0, d), 26, 26), paint(darken(c, 0.5), aa))
    cv.drawRRect(skia.RRect.MakeRectXY(rect, 26, 26), paint(lighten(c, 0.82), aa))
    cv.drawRRect(skia.RRect.MakeRectXY(rect, 26, 26), paint(c, aa, stroke=14))
    for k in range(6, 0, -1):
        cv.drawString(s, -w / 2, k, f, paint(darken(c, 0.5), aa))
    cv.drawString(s, -w / 2, 0, f, paint(c, aa))
    cv.restore()


def arrow3d(cv, x0, y0, x1, y1, c, a, wdt=16):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - math.cos(ang) * wdt * 1.6, y1 - math.sin(ang) * wdt * 1.6
    for dy, cc, aa in [(wdt * 0.5 + 6, (0, 0, 0), a * 0.4), (wdt * 0.35, darken(c, 0.45), a), (0, c, a)]:
        cv.drawLine(x0, y0 + dy, hx, hy + dy, paint(cc, aa, stroke=wdt, blur=6 if cc == (0, 0, 0) else None))
        pth = skia.Path()
        pth.moveTo(x1, y1 + dy)
        pth.lineTo(hx + math.cos(ang + 1.57) * wdt * 1.4, hy + dy + math.sin(ang + 1.57) * wdt * 1.4)
        pth.lineTo(hx + math.cos(ang - 1.57) * wdt * 1.4, hy + dy + math.sin(ang - 1.57) * wdt * 1.4)
        pth.close()
        cv.drawPath(pth, paint(cc, aa, blur=6 if cc == (0, 0, 0) else None))


def star3d(cv, x, y, r, a=255, tw=1.0, c=CREAM, spikes=1.0):
    """Glowing star: bloom + spikes + small shaded core.  tw = brightness factor (0..1.3)."""
    if a <= 0:
        return
    b = clamp(tw, 0, 1.4)
    cv.drawCircle(x, y, r * (2.6 + 2.2 * b), paint(c, a * 0.22 * b, blur=r * 2.2))
    cv.drawCircle(x, y, r * (1.2 + 0.8 * b), paint(lighten(c, 0.4), a * 0.55 * min(b, 1), blur=r * 0.8))
    L = r * (3.0 + 4.5 * b) * spikes
    for ang, k in [(0, 1.0), (90, 1.0), (45, 0.45), (135, 0.45)]:
        rad = math.radians(ang)
        dx, dy = math.cos(rad) * L * k, math.sin(rad) * L * k
        sh = linear(x - dx, y - dy, x + dx, y + dy, [c, lighten(c, 0.6), c], [0, 0.5, 1], [0, int(a * 0.9 * min(b, 1)), 0])
        cv.drawLine(x - dx, y - dy, x + dx, y + dy, paint(c, a, stroke=r * 0.28, shader=sh))
    core = r * (0.55 + 0.25 * b)
    cv.drawCircle(x, y, core, paint(CREAM, a, shader=radial(x - core * 0.3, y - core * 0.3, core * 1.4, [(255, 255, 250), lighten(c, 0.3), c], [0, 0.5, 1])))


SIRIUS_COLS = [CREAM, (255, 190, 120), ROSE, (210, 226, 170), (255, 224, 160)]


def twinkle_color(T, seed=1.0):
    k = (T * 6.0 + seed) % len(SIRIUS_COLS)
    i = int(k)
    return mix(SIRIUS_COLS[i], SIRIUS_COLS[(i + 1) % len(SIRIUS_COLS)], k - i)


# ------------------------------------------------------------------ earth (precomputed shaded renders)
def earth_texture():
    tw, th = 1024, 512
    n = gaussian_filter(rng.standard_normal((th, tw)), 24, mode="wrap")
    n = (n - n.min()) / np.ptp(n)
    n2 = gaussian_filter(rng.standard_normal((th, tw)), 16, mode="wrap")
    n2 = (n2 - n2.min()) / np.ptp(n2)
    n3 = gaussian_filter(rng.standard_normal((th, tw)), 3, mode="wrap")
    n3 = (n3 - n3.min()) / np.ptp(n3)
    cl = gaussian_filter(rng.standard_normal((th, tw)), 7, mode="wrap")
    cl = (cl - cl.min()) / np.ptp(cl)
    land = np.clip((n - 0.57) / 0.02, 0, 1)
    ocean = np.array([26, 50, 54], np.float32) * (0.8 + 0.4 * n[..., None])
    k = n2[..., None]
    olive, ochre, clay = (np.array(c, np.float32) for c in (OLIVE, OCHRE, CLAY))
    lc = np.where(k < 0.5, olive + (ochre - olive) * (k / 0.5), ochre + (clay - ochre) * ((k - 0.5) / 0.5))
    lc = lc * (0.72 + 0.18 * n3[..., None])
    tex = ocean * (1 - land[..., None]) + lc * land[..., None]
    cloud = np.clip((cl - 0.64) / 0.18, 0, 1) * 0.55
    tex = tex * (1 - cloud[..., None]) + np.array(SAND, np.float32) * cloud[..., None]
    return tex.astype(np.float32)


TEX = earth_texture()


def earth_render(cx, cy, Rr, x0, y0, x1, y1, lon0=0.6, tilt=0.35, light=(-0.35, -0.8, 0.5)):
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx = (xx - cx) / Rr
    dy = (yy - cy) / Rr
    rr = dx * dx + dy * dy
    inside = rr < 1
    dz = np.sqrt(np.clip(1 - rr, 0, 1))
    ny = dy * math.cos(tilt) - dz * math.sin(tilt)
    nz = dy * math.sin(tilt) + dz * math.cos(tilt)
    lat = np.arcsin(np.clip(-ny, -1, 1))
    lon = np.arctan2(dx, nz) + lon0
    th, tw = TEX.shape[:2]
    u = ((lon / (2 * math.pi)) % 1.0) * (tw - 1)
    v = (0.5 - lat / math.pi) * (th - 1)
    c = TEX[v.astype(np.int32).clip(0, th - 1), u.astype(np.int32).clip(0, tw - 1)]
    L = np.array(light, np.float32)
    L = L / np.linalg.norm(L)
    lam = np.clip(dx * L[0] + dy * L[1] + dz * L[2], 0, 1)
    shade = 0.12 + 0.95 * lam
    rgb = c * shade[..., None]
    fres = np.clip(1 - dz, 0, 1) ** 3
    rgb = rgb + fres[..., None] * np.array([255, 170, 90], np.float32) * 0.8 * (0.3 + 0.7 * lam[..., None])
    spec = np.clip(lam, 0, 1) ** 40 * 120
    rgb = rgb + spec[..., None]
    a = np.where(inside, 255.0, 0.0)
    edge = np.clip((1 - np.sqrt(rr)) * Rr / 1.5, 0, 1)
    a = a * edge
    return img_from_rgba(np.concatenate([rgb, a[..., None]], 2))


LIMB = dict(cx=540.0, cy=2400.0, R=1350.0)
LIMB_IMG = earth_render(LIMB["cx"], LIMB["cy"], LIMB["R"], 0, 1000, W, H, lon0=0.2, tilt=-0.95, light=(-0.3, -0.85, 0.45))
EARTH_S = dict(cx=540.0, cy=1180.0, R=300.0)
EARTH_S_IMG = earth_render(EARTH_S["cx"], EARTH_S["cy"], EARTH_S["R"], 230, 870, 850, 1490, lon0=1.4, tilt=-0.15,
                           light=(-0.6, -0.55, 0.6))


def draw_limb(cv, T, a=255, glow=1.0, shimmer=0.0):
    cx, cy, Rr = LIMB["cx"], LIMB["cy"], LIMB["R"]
    top = cy - Rr
    # atmosphere haze
    cv.drawCircle(cx, cy, Rr + 110, paint(AMBER, a, shader=radial(cx, cy, Rr + 110, [ORANGE, AMBER, AMBER],
                                                                   [Rr / (Rr + 110), (Rr + 30) / (Rr + 110), 1.0],
                                                                   [int(150 * glow * a / 255), int(70 * glow * a / 255), 0])))
    cv.saveLayerAlpha(None, int(a))
    cv.drawImage(LIMB_IMG, 0, 1000)
    cv.restore()
    # turbulent shimmer lines in the air
    if shimmer > 0:
        for k in range(6):
            rr = Rr + 14 + k * 15
            pth = skia.Path()
            for j in range(0, 61):
                ang = math.radians(-90 - 38 + j * 76 / 60)
                wob = 6 * math.sin(j * 0.55 + T * (3 + k) + k) * shimmer
                px, py = cx + (rr + wob) * math.cos(ang), cy + (rr + wob) * math.sin(ang)
                if j == 0:
                    pth.moveTo(px, py)
                else:
                    pth.lineTo(px, py)
            cv.drawPath(pth, paint(SAND if k % 2 else TERRA, a * 0.35 * shimmer, stroke=3))
    return top


# ------------------------------------------------------------------ skyline (warm silhouettes)
def build_skyline():
    p = skia.Path()
    p.moveTo(-10, H)
    x = -10
    r2 = np.random.default_rng(5)
    tops = []
    while x < W + 40:
        w = float(r2.integers(70, 170))
        h = float(r2.integers(150, 430))
        top = H - 330 - h * 0.55 + float(r2.integers(-40, 40))
        p.lineTo(x, top)
        if r2.uniform() < 0.45:
            p.lineTo(x + w * 0.2, top)
            p.lineTo(x + w * 0.2, top - 34)
            p.lineTo(x + w * 0.5, top - 34)
            p.lineTo(x + w * 0.5, top)
        elif r2.uniform() < 0.35:
            p.lineTo(x + w * 0.6, top)
            p.lineTo(x + w * 0.6, top - 90)
            p.lineTo(x + w * 0.64, top - 90)
            p.lineTo(x + w * 0.64, top)
        p.lineTo(x + w, top)
        tops.append((x, top, w))
        x += w
    p.lineTo(W + 40, H)
    p.close()
    roof = skia.Path()
    roof.addRect(skia.Rect(120, H - 420, 560, H))
    p.addPath(roof)
    tree = skia.Path()
    for (cx, cy, rr) in [(860, H - 520, 90), (930, H - 560, 80), (990, H - 500, 85), (900, H - 470, 90)]:
        tree.addCircle(cx, cy, rr)
    tree.addRect(skia.Rect(915, H - 470, 935, H - 300))
    p.addPath(tree)
    return p, tops


SKYLINE, TOPS = build_skyline()
WINDOWS = []
_r3 = np.random.default_rng(9)
for (x, top, w) in TOPS:
    for wy in np.arange(top + 30, H - 40, 42):
        for wx in np.arange(x + 14, x + w - 20, 30):
            if _r3.uniform() < 0.16:
                WINDOWS.append((float(wx), float(wy), float(_r3.uniform(0, 6.28))))
SIL = (22, 12, 9)


def person_path(px, py, s=1.0):
    p = skia.Path()
    p.addCircle(px, py - 150 * s, 22 * s)
    body = skia.Path()
    body.moveTo(px - 26 * s, py - 122 * s)
    body.lineTo(px + 26 * s, py - 122 * s)
    body.lineTo(px + 22 * s, py - 40 * s)
    body.lineTo(px + 18 * s, py)
    body.lineTo(px + 4 * s, py)
    body.lineTo(px, py - 38 * s)
    body.lineTo(px - 4 * s, py)
    body.lineTo(px - 18 * s, py)
    body.lineTo(px - 22 * s, py - 40 * s)
    body.close()
    p.addPath(body)
    return p


def draw_city(cv, T, a=255, target=None):
    if a <= 0:
        return
    cv.drawRect(skia.Rect(0, H - 600, W, H), paint((140, 70, 34), 45 * a / 255, blur=70))
    cv.drawPath(SKYLINE, paint(SIL, a))
    # warm rim light on roof edges
    for (x, top, w) in TOPS:
        cv.drawLine(x, top + 1, x + w, top + 1, paint((150, 82, 44), a * 0.5, stroke=2))
    for (wx, wy, ph) in WINDOWS:
        on = 0.6 + 0.4 * math.sin(ph + T * 0.3)
        cv.drawRect(skia.Rect(wx, wy, wx + 12, wy + 16), paint((255, 186, 96), a * 0.55 * on))
    px, py = 330, H - 420
    cv.drawPath(person_path(px, py), paint(SIL, a))
    sx, sy = px + 20, py - 116
    tx, ty = target if target else (sx + 60, sy - 100)
    ang = math.atan2(ty - sy, tx - sx)
    cv.drawLine(sx, sy, sx + 110 * math.cos(ang), sy + 110 * math.sin(ang), paint(SIL, a, stroke=17))
    cv.drawLine(px - 20, py - 116, px - 48, py - 60, paint(SIL, a, stroke=17))


# ------------------------------------------------------------------ more 3D objects
def saturn3d(cv, x, y, r, a=255, tilt=-14):
    if a <= 0:
        return
    cv.save()
    cv.translate(x, y)
    cv.rotate(tilt)
    ring = skia.Rect(-r * 2.1, -r * 0.5, r * 2.1, r * 0.5)
    ring_in = skia.Rect(-r * 1.35, -r * 0.3, r * 1.35, r * 0.3)

    def rings(front):
        cv.save()
        clip = skia.Path()
        if front:
            clip.addRect(skia.Rect(-r * 2.3, 0, r * 2.3, r))
        else:
            clip.addRect(skia.Rect(-r * 2.3, -r, r * 2.3, 0))
        cv.clipPath(clip, doAntiAlias=True)
        for k, (rr, cc) in enumerate([(1.0, SAND), (0.86, OCHRE), (0.74, CLAY)]):
            rect = skia.Rect(-r * 2.1 * rr, -r * 0.5 * rr, r * 2.1 * rr, r * 0.5 * rr)
            cv.drawOval(rect, paint(cc, a * (0.95 if front else 0.7), stroke=r * 0.12))
        cv.restore()

    rings(False)
    cv.rotate(-tilt)
    sphere(cv, 0, 0, r, OCHRE, a, rim=ORANGE)
    # bands
    cv.save()
    cp = skia.Path()
    cp.addCircle(0, 0, r)
    cv.clipPath(cp, doAntiAlias=True)
    cv.rotate(tilt)
    for k, (yy, hh, cc) in enumerate([(-0.55, 0.12, SAND), (-0.2, 0.1, CLAY), (0.15, 0.14, SAND), (0.48, 0.1, RUST)]):
        cv.drawRect(skia.Rect(-r, yy * r, r, (yy + hh) * r), paint(cc, a * 0.35, blur=r * 0.03))
    cv.restore()
    cv.drawCircle(0, 0, r, paint((0, 0, 0), a, shader=radial(-r * 0.4, -r * 0.45, r * 1.9, [(0, 0, 0), (0, 0, 0)], [0.55, 1.0], [0, 170])))
    cv.rotate(tilt)
    rings(True)
    cv.restore()


def eye3d(cv, x, y, r, a=255, look=0.0, dil=1.0):
    if a <= 0:
        return
    shadow(cv, x + 10, y + r * 1.05, r * 0.9, r * 0.18, a)
    sphere(cv, x, y, r, (240, 228, 210), a, rim=SAND, spec=0.0)
    ix = x + look * r * 0.18
    ir = r * 0.46
    cv.drawCircle(ix, y, ir, paint(OCHRE, a, shader=radial(ix, y, ir, [darken(OCHRE, 0.1), (168, 110, 52), BROWN, (40, 24, 16)],
                                                          [0.2, 0.55, 0.9, 1.0])))
    for k in range(18):
        ang = k * math.pi * 2 / 18
        cv.drawLine(ix + math.cos(ang) * ir * 0.4, y + math.sin(ang) * ir * 0.4, ix + math.cos(ang) * ir * 0.9,
                    y + math.sin(ang) * ir * 0.9, paint(lighten(OCHRE, 0.2), a * 0.35, stroke=2))
    cv.drawCircle(ix, y, ir * 0.42 * dil, paint((12, 8, 6), a))
    cv.drawOval(skia.Rect(ix - ir * 0.55, y - ir * 0.62, ix - ir * 0.15, y - ir * 0.32), paint((255, 255, 250), a * 0.85, blur=3))
    cv.drawCircle(x, y, r, paint((0, 0, 0), a, shader=radial(x - r * 0.35, y - r * 0.4, r * 1.8, [(0, 0, 0), (0, 0, 0)], [0.6, 1.0], [0, 150])))


def lens3d(cv, x, y, r, a=255):
    """Brass magnifier ring + handle (drawn over contents)."""
    if a <= 0:
        return
    hx0, hy0 = x + r * 0.72, y + r * 0.72
    hx1, hy1 = x + r * 1.35, y + r * 1.35
    cv.drawLine(hx0 + 8, hy0 + 14, hx1 + 8, hy1 + 14, paint((0, 0, 0), a * 0.5, stroke=r * 0.2, blur=10))
    cv.drawLine(hx0, hy0, hx1, hy1, paint(BROWN, a, stroke=r * 0.2, shader=linear(hx0 - 30, hy0 + 30, hx0 + 30, hy0 - 30,
                                                                               [darken(BROWN, 0.4), lighten(BROWN, 0.35), BROWN], [0, 0.5, 1])))
    cv.drawCircle(x + 6, y + 12, r, paint((0, 0, 0), a * 0.5, stroke=r * 0.14, blur=10))
    cv.drawCircle(x, y, r, paint(OCHRE, a, stroke=r * 0.14, shader=linear(x - r, y - r, x + r, y + r,
                                                                        [lighten(OCHRE, 0.55), OCHRE, darken(OCHRE, 0.5)], [0, 0.45, 1])))
    cv.drawCircle(x, y, r - r * 0.07, paint(darken(OCHRE, 0.6), a, stroke=3))
    cv.drawCircle(x, y, r + r * 0.07, paint(lighten(OCHRE, 0.4), a * 0.6, stroke=2))
    # glass glare
    gl = skia.Path()
    gl.addArc(skia.Rect(x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8), 200, 50)
    cv.drawPath(gl, paint(CREAM, a * 0.25, stroke=r * 0.06))


def satellite3d(cv, x, y, s, a=255, rot=0.0):
    if a <= 0:
        return
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    for sx in (-1, 1):
        x0 = sx * 70 * s
        x1 = sx * 250 * s
        rect = skia.Rect(min(x0, x1), -46 * s, max(x0, x1), 46 * s)
        cv.drawRect(rect.makeOffset(6, 10), paint((0, 0, 0), a * 0.4, blur=8))
        cv.drawRect(rect, paint(MOSS, a, shader=linear(0, -46 * s, 0, 46 * s, [lighten(MOSS, 0.25), darken(MOSS, 0.35)], [0, 1])))
        for k in range(1, 5):
            gx = min(x0, x1) + (abs(x1 - x0)) * k / 5
            cv.drawLine(gx, -46 * s, gx, 46 * s, paint(AMBER, a * 0.6, stroke=2))
        cv.drawLine(min(x0, x1), 0, max(x0, x1), 0, paint(AMBER, a * 0.6, stroke=2))
        cv.drawLine(sx * 46 * s, 0, x0, 0, paint(SAND, a, stroke=8 * s))
    body = skia.Rect(-56 * s, -80 * s, 56 * s, 80 * s)
    cv.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(8, 12), 14, 14), paint((0, 0, 0), a * 0.45, blur=10))
    cv.drawRRect(skia.RRect.MakeRectXY(body, 14 * s, 14 * s), paint(AMBER, a, shader=linear(-56 * s, 0, 56 * s, 0,
                                                                                         [lighten(AMBER, 0.5), AMBER, darken(AMBER, 0.45)], [0, 0.4, 1])))
    for k in range(5):
        yy = -60 * s + k * 30 * s
        cv.drawLine(-50 * s, yy, 50 * s, yy + 6 * s, paint(darken(AMBER, 0.35), a * 0.5, stroke=2))
    cv.drawOval(skia.Rect(-40 * s, -110 * s, 40 * s, -70 * s), paint(SAND, a, shader=linear(-40 * s, 0, 40 * s, 0, [CREAM, darken(SAND, 0.4)], [0, 1])))
    cv.restore()


def wordmark(cv, a):
    if a <= 0:
        return
    f = skia.Font(POP_B, 40)
    w1 = f.measureText("KYUN")
    w2 = f.measureText("LOGY")
    tot = 40 + w1 + w2
    x0 = W / 2 - tot / 2
    y = 248
    fq = skia.Font(POP_B, 46)
    cv.drawString("?", x0 + 2, y + 4, fq, paint(darken(AMBER, 0.5), a))
    cv.drawString("?", x0, y, fq, paint(AMBER, a))
    cv.drawString("KYUN", x0 + 40, y, f, paint(CREAM, a * 0.92))
    cv.drawString("LOGY", x0 + 40 + w1, y, f, paint(AMBER, a * 0.92))


# ------------------------------------------------------------------ scenes
HOOK_STAR = (640.0, 600.0)


def sc_hook(cv, t, d, m):
    st = m.get("stamp", 1.9)
    calm = prog(t, st, 0.5)
    fl = flick(t, 1.0, 1.3)
    tw = (1 - calm) * (0.25 + 1.1 * fl) + calm * 0.75
    c = twinkle_color(t, 0.3) if calm < 1 else CREAM
    c = mix(c, CREAM, calm)
    x, y = HOOK_STAR
    jx = (1 - calm) * 6 * math.sin(t * 31)
    star3d(cv, x + jx, y, 22, 255 * prog(t, 0.0, 0.2), tw, c)
    if t < st + 0.1:
        a1 = 255 * (1 - prog(t, st, 0.12))
        text3d(cv, "TIMTIMA", W / 2, 930, 132, CREAM, RUST, a=a1, p=prog(t, 0.15, 0.35))
        text3d(cv, "RAHA HAI?", W / 2, 1080, 104, AMBER, RUST, a=a1, p=prog(t, 0.35, 0.35))
    sp = prog(t, st, 0.28)
    if sp > 0:
        dx, dy = shake(t, st)
        cv.save()
        cv.translate(dx, dy)
        w = text3d(cv, "TIMTIMATA", W / 2, 950, 124, CREAM, RUST)
        stamp3d(cv, "HI NAHI!", W / 2, 1130, sp, TERRA, 104, -6)
        cv.restore()
    flash(cv, t, st, 0.18, CREAM, 110)


def shake(t, t0, amp=18, dur=0.35):
    if t < t0 or t > t0 + dur:
        return 0.0, 0.0
    k = 1 - (t - t0) / dur
    return amp * k * math.sin(t * 90), amp * k * math.cos(t * 73)


def flash(cv, t, t0, dur=0.25, c=CREAM, amax=200):
    if t0 <= t <= t0 + dur:
        cv.drawRect(skia.Rect(0, 0, W, H), paint(c, amax * (1 - (t - t0) / dur)))


def sc_air(cv, t, d, m):
    hw = m.get("hawa", 1.8)
    lift = 160 * (1 - ease_out(prog(t, 0, 0.8)))
    cv.save()
    cv.translate(0, lift)
    hp = prog(t, hw, 0.4)
    draw_limb(cv, t, 255, glow=1.0 + 0.8 * hp * (0.6 + 0.4 * math.sin(t * 6)), shimmer=0.4 + 0.6 * hp)
    cv.restore()
    star3d(cv, 540, 420, 20, 255, 0.8, CREAM)
    p0 = prog(t, 0.1, 0.3)
    chip3d(cv, 540, 600, 300, 96, "TARA?", None, 255 * (1 - hp), SAND, p=p0)
    # red X over 'TARA?'
    xp = prog(t, 0.7, 0.25) * (1 - hp)
    if xp > 0:
        for (x0_, y0_, x1_, y1_, aa_) in [(400, 540, 400 + 280 * xp, 670, 255), (680, 540, 680 - 280 * xp, 670, 255 * clamp(xp * 2 - 1))]:
            cv.drawLine(x0_ + 4, y0_ + 8, x1_ + 4, y1_ + 8, paint(darken(TERRA, 0.5), aa_, stroke=16))
            cv.drawLine(x0_, y0_, x1_, y1_, paint(TERRA, aa_, stroke=16))
    if hp > 0:
        text3d(cv, "HAWA!", W / 2, 760, 170, AMBER, RUST, p=hp)
        arrow3d(cv, 540, 800 + 10, 540, 960 + lift, AMBER, 255 * hp, 18)


def sc_journey(cv, t, d, m):
    hit = m.get("hit", 4.0)
    top = draw_limb(cv, t, 255, glow=1.0, shimmer=0.3 + 0.7 * prog(t, hit, 0.4))
    sx, sy = 540.0, 330.0
    star3d(cv, sx, sy, 16, 255, 0.8 + 0.1 * math.sin(t * 2), CREAM)
    atm = top - 90  # top of air
    # beam grows straight down to the air
    gp = ease_in_out(prog(t, 0.2, hit - 0.4))
    by = sy + (atm - sy) * gp
    cv.drawLine(sx, sy, sx, by, paint(AMBER, 120, stroke=18, blur=10))
    cv.drawLine(sx, sy, sx, by, paint(CREAM, 255, stroke=5))
    # travelling photons
    for k in range(8):
        f = ((t * 0.55 + k / 8) % 1.0)
        py = sy + (by - sy) * f
        cv.drawCircle(sx, py, 7, paint(CREAM, 230, blur=2))
    chip3d(cv, 300, 640, 360, 110, "SAALON KA", "safar", 255, SAND, p=prog(t, 0.4, 0.35))
    chip3d(cv, 790, 520, 330, 96, "SEEDHI LINE", None, 255, OCHRE, p=prog(t, 1.6, 0.35))
    hp = prog(t, hit, 0.3)
    if hp > 0:
        # zig-zag inside the air
        pth = skia.Path()
        pth.moveTo(sx, atm)
        yy = atm
        n = 7
        for k in range(1, n + 1):
            yy = atm + (top + 20 - atm) * k / n
            xx = sx + 34 * math.sin(k * 1.7 + t * 9) * hp
            pth.lineTo(xx, yy)
        cv.drawPath(pth, paint(AMBER, 140 * hp, stroke=18, blur=10))
        cv.drawPath(pth, paint(CREAM, 255 * hp, stroke=5))
        cv.drawCircle(sx, atm, 40 + 30 * (1 - hp), paint(CREAM, 200 * (1 - prog(t, hit, 0.6)), blur=16))
        chip3d(cv, 760, atm - 110, 330, 96, "AAKHRI PAL", None, 255, TERRA, CREAM, p=hp)
    flash(cv, t, hit, 0.15, AMBER, 70)


LAYERS = [(TERRA, "GARAM"), (SAGE, "THANDI"), (ORANGE, None), (OLIVE, None), (CLAY, None), (SAGE, None)]
L_TOP, L_BOT = 360.0, 1220.0


def layer_y(k, x, t):
    n = len(LAYERS)
    base = L_TOP + (L_BOT - L_TOP) * k / n
    return base + 16 * math.sin(x * 0.012 + t * (1.6 + 0.3 * k) + k * 1.3) + 8 * math.sin(x * 0.03 - t * 2.4 + k)


def sc_layers(cv, t, d, m):
    n = len(LAYERS)
    ga, th, md = m.get("garam", 2.9), m.get("thandi", 3.3), m.get("mod", 3.8)
    ap = prog(t, 0, 0.5)
    for k, (cc, _) in enumerate(LAYERS):
        a = 255 * ap * (0.75 if k % 2 else 0.85)
        top = skia.Path()
        bot = []
        xs = list(range(-20, W + 41, 30))
        top.moveTo(xs[0], layer_y(k, xs[0], t))
        for x in xs[1:]:
            top.lineTo(x, layer_y(k, x, t))
        for x in reversed(xs):
            top.lineTo(x, layer_y(k + 1, x, t) - 4)
        top.close()
        y0 = L_TOP + (L_BOT - L_TOP) * k / n
        y1 = L_TOP + (L_BOT - L_TOP) * (k + 1) / n
        cv.drawPath(top, paint(cc, a, shader=linear(0, y0, 0, y1, [lighten(cc, 0.35), cc, darken(cc, 0.45)], [0, 0.35, 1])))
        # 3D lip: bright top edge + dark underside
        edge = skia.Path()
        edge.moveTo(xs[0], layer_y(k, xs[0], t))
        for x in xs[1:]:
            edge.lineTo(x, layer_y(k, x, t))
        cv.drawPath(edge, paint(lighten(cc, 0.6), a * 0.9, stroke=4))
        # boiling bubbles
        for j in range(5):
            bx = (j * 230 + k * 97 + t * 40 * (1 if k % 2 else -1)) % (W + 60) - 30
            by = (y0 + y1) / 2 + 22 * math.sin(t * 3 + j * 2 + k)
            br = 10 + 6 * math.sin(t * 4 + j + k)
            cv.drawCircle(bx, by, br, paint(lighten(cc, 0.5), a * 0.35, stroke=3))
    # light ray refracting at each boundary
    x, y = 540.0, 300.0
    pts = [(x, y)]
    ang = math.radians(90)
    for k in range(n + 1):
        yb = layer_y(k, x, t)
        x = x + (yb - y) / math.tan(ang)
        y = yb
        pts.append((x, y))
        bend = math.radians(9) * math.sin(t * 2.2 + k * 1.9) * (1.0 if t > md - 0.2 else 0.5)
        ang = clamp(ang + bend, math.radians(62), math.radians(118))
    x = x + (1300 - y) / math.tan(ang)
    pts.append((x, 1300.0))
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    rp = prog(t, 0.3, 0.6)
    if rp > 0:
        cv.drawPath(pth, paint(AMBER, 120 * rp, stroke=22, blur=12))
        cv.drawPath(pth, paint(CREAM, 255 * rp, stroke=6))
        if t > md:
            mp = prog(t, md, 0.3)
            for (px, py) in pts[1:-1]:
                cv.drawCircle(px, py, 18 * mp, paint(CREAM, 220 * mp, stroke=4))
            text3d(cv, "MOD!", 820, 1150, 110, CREAM, RUST, p=mp)
    chip3d(cv, 230, layer_y(0, 230, t) + 70, 260, 90, "GARAM", None, 255, TERRA, CREAM, p=prog(t, ga, 0.3))
    chip3d(cv, 840, layer_y(1, 840, t) + 70, 270, 90, "THANDI", None, 255, SAGE, DARK, p=prog(t, th, 0.3))


def sc_dance(cv, t, d, m):
    yh = m.get("yahi", 4.4)
    ex, ey, er = 540.0, 1060.0, 150.0
    sx, sy = 540.0, 360.0
    off = 150 * (0.6 * math.sin(t * 5.3) + 0.4 * math.sin(t * 11.7 + 1))
    hit = clamp(1 - abs(off) / 70)
    bx = ex + off
    by = ey - er * 0.15
    cv.drawLine(sx, sy, bx, by, paint(AMBER, 110, stroke=20, blur=12))
    cv.drawLine(sx, sy, bx, by, paint(CREAM, 255, stroke=5))
    cv.drawCircle(bx, by, 16, paint(CREAM, 230, blur=6))
    star3d(cv, sx, sy, 22, 255, 0.35 + 1.0 * hit, twinkle_color(t, 0.8))
    eye3d(cv, ex, ey, er * ease_back(prog(t, 0, 0.5)) if t < 0.5 else er, 255, look=clamp(off / 150, -1, 1), dil=0.8 + 0.4 * hit)
    # brightness meter (3D tube)
    mx, m0, m1 = 940.0, 520.0, 980.0
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(mx - 34 + 6, m0 + 10, mx + 34 + 6, m1 + 10), 30, 30), paint((0, 0, 0), 110, blur=10))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(mx - 34, m0, mx + 34, m1), 30, 30), paint(BROWN, 255, shader=linear(mx - 34, 0, mx + 34, 0,
                                                                                                   [darken(BROWN, 0.4), lighten(BROWN, 0.25), darken(BROWN, 0.5)], [0, 0.4, 1])))
    lvl = 0.15 + 0.85 * hit
    ly = m1 - 10 - (m1 - m0 - 20) * lvl
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(mx - 22, ly, mx + 22, m1 - 10), 20, 20), paint(AMBER, 255, shader=linear(mx - 22, 0, mx + 22, 0,
                                                                                                   [lighten(AMBER, 0.5), AMBER, darken(AMBER, 0.4)], [0, 0.4, 1])))
    R.text_center(cv, "ROSHNI", mx, m1 + 56, skia.Font(POP_B, 34), paint(SAND, 230))
    yp = prog(t, yh, 0.35)
    if yp > 0:
        text3d(cv, "YAHI HAI", W / 2, 640, 96, CREAM, RUST, p=yp)
        text3d(cv, "TIMTIMANA!", W / 2, 770, 120, AMBER, RUST, p=prog(t, yh + 0.15, 0.35))


LENS = (540.0, 800.0, 300.0)


def lens_inside(cv, fn):
    x, y, r = LENS
    cv.save()
    cp = skia.Path()
    cp.addCircle(x, y, r * 0.93)
    cv.clipPath(cp, doAntiAlias=True)
    cv.drawCircle(x, y, r, paint((20, 12, 9), 255, shader=radial(x, y, r, [(46, 28, 20), (20, 12, 9)], [0, 1])))
    rr = np.random.default_rng(3)
    for k in range(40):
        cv.drawCircle(x + rr.uniform(-r, r), y + rr.uniform(-r, r), rr.uniform(1, 2.4), paint(SAND, 120))
    fn()
    cv.restore()


def sc_point(cv, t, d, m):
    bi, hl = m.get("bindu", 1.5), m.get("hila", 4.6)
    x, y, r = LENS
    lp = ease_back(prog(t, 0, 0.5))
    if lp <= 0:
        return
    cv.save()
    cv.translate(x, y)
    cv.scale(lp, lp)
    cv.translate(-x, -y)
    strong = prog(t, hl, 0.3)
    amp = 18 + 70 * strong
    jx = amp * (0.6 * math.sin(t * 9.1) + 0.4 * math.sin(t * 17.3 + 2))
    jy = amp * 0.6 * (0.6 * math.cos(t * 7.7) + 0.4 * math.sin(t * 14.1))
    vis = 1.0 if strong == 0 else (0.15 + 0.85 * flick(t, 3.0, 1.6))

    def inside():
        for k in range(1, 5):
            tt = t - k * 0.04
            gx = amp * (0.6 * math.sin(tt * 9.1) + 0.4 * math.sin(tt * 17.3 + 2))
            gy = amp * 0.6 * (0.6 * math.cos(tt * 7.7) + 0.4 * math.sin(tt * 14.1))
            cv.drawCircle(x + gx, y + gy, 12, paint(AMBER, 60 * strong / k))
        star3d(cv, x + jx, y + jy, 13, 255 * vis, 0.9 * vis, CREAM, spikes=0.7)
    lens_inside(cv, inside)
    lens3d(cv, x, y, r, 255)
    cv.restore()
    text3d(cv, "TARA =", 330, 410, 92, CREAM, RUST, p=prog(t, bi, 0.35))
    text3d(cv, "1 BINDU", 760, 410, 92, AMBER, RUST, p=prog(t, bi + 0.15, 0.35))
    if strong > 0:
        chip3d(cv, 540, 1200, 520, 100, "POORA TARA HILA!", None, 255, TERRA, CREAM, p=strong)


DISC_PTS = [(dx, dy) for dy in np.arange(-0.9, 0.95, 0.18) for dx in np.arange(-0.9, 0.95, 0.18) if dx * dx + dy * dy < 0.82]


def sc_disc(cv, t, d, m):
    ed, st = m.get("edge", 2.6), m.get("sthir", 5.0)
    x, y, r = LENS
    pr = 150.0
    sp = prog(t, st, 0.5)

    def inside():
        saturn3d(cv, x, y, pr, 255)
        da = 1 - sp
        if da > 0:
            for k, (dx, dy) in enumerate(DISC_PTS):
                jx = 9 * math.sin(t * (8 + k % 5) + k * 1.3)
                jy = 9 * math.cos(t * (7 + k % 4) + k * 0.7)
                cv.drawCircle(x + dx * pr + jx, y + dy * pr + jy, 5, paint(CREAM, 200 * da))
    lens_inside(cv, inside)
    lens3d(cv, x, y, r, 255)
    text3d(cv, "GRAH = THAALI", W / 2, 410, 96, CREAM, RUST, p=prog(t, 0.1, 0.35))
    ep = prog(t, ed, 0.3) * (1 - sp)
    if ep > 0:
        o = 26 * math.sin(t * 7)
        arrow3d(cv, x - pr - 20, y, x - pr - 150 - o, y, AMBER, 255 * ep, 16)
        arrow3d(cv, x + pr + 20, y, x + pr + 150 - o, y, AMBER, 255 * ep, 16)
        R.text_center(cv, "IDHAR", x - pr - 110, y - 40, skia.Font(POP_B, 38), paint(CREAM, 255 * ep))
        R.text_center(cv, "UDHAR", x + pr + 110, y - 40, skia.Font(POP_B, 38), paint(CREAM, 255 * ep))
    stamp3d(cv, "STHIR!", W / 2, 1230, sp, OLIVE, 112, -6)


def sc_space(cv, t, d, m):
    nh = m.get("nohawa", 1.3)
    ep = ease_out(prog(t, 0, 0.6))
    cv.save()
    cv.translate(0, 120 * (1 - ep))
    ex, ey, er = EARTH_S["cx"], EARTH_S["cy"], EARTH_S["R"]
    cv.drawCircle(ex, ey, er + 26, paint(AMBER, 255, shader=radial(ex, ey, er + 26, [AMBER, AMBER], [er / (er + 26), 1.0], [110, 0])))
    cv.drawImage(EARTH_S_IMG, 230, 870)
    cv.restore()
    ang = -0.6 + t * 0.25
    sx = 540 + 330 * math.cos(ang)
    sy = 690 + 70 * math.sin(ang)
    satellite3d(cv, sx, sy, 0.75, 255 * prog(t, 0.2, 0.4), rot=-12 + 6 * math.sin(t))
    for (x, y) in [(200, 470), (880, 420), (760, 640), (300, 760)]:
        star3d(cv, x, y, 10, 230, 0.75, CREAM, spikes=0.8)
    np_ = prog(t, nh, 0.35)
    text3d(cv, "HAWA NAHI =", W / 2, 420, 84, CREAM, RUST, p=np_)
    text3d(cv, "TIMTIM NAHI", W / 2, 530, 96, SAGE, MOSS, p=prog(t, nh + 0.2, 0.35))


SIRIUS_POS = (800.0, 1010.0)
SATURN_POS = (290.0, 720.0)


def sc_cta(cv, t, d, m):
    c0, c1, c2 = m.get("chips", [1.5, 5.0, 8.2])
    text3d(cv, "AAJ RAAT", W / 2, 420, 100, CREAM, RUST, p=prog(t, 0.05, 0.35))
    text3d(cv, "TEST KARO!", W / 2, 540, 100, AMBER, RUST, p=prog(t, 0.25, 0.35))
    sp = prog(t, c0, 0.4)
    if sp > 0:
        sx, sy = SATURN_POS
        cv.save()
        cv.translate(sx, sy)
        s = ease_back(sp)
        cv.scale(s, s)
        cv.translate(-sx, -sy)
        saturn3d(cv, sx, sy, 80, 255)
        cv.restore()
        chip3d(cv, sx, sy + 135, 300, 110, "SHANI", "dakshin · shaam", 255, SAND, p=sp)
        chip3d(cv, sx, sy + 250, 300, 80, "EKDUM STHIR", None, 255, SAGE, DARK, p=prog(t, c0 + 1.2, 0.3))
    rp = prog(t, c1, 0.4)
    if rp > 0:
        x, y = SIRIUS_POS
        fl = flick(t, 5.0, 1.4)
        star3d(cv, x + 4 * math.sin(t * 29), y, 26, 255 * rp, 0.3 + 1.1 * fl, twinkle_color(t, 0.0))
        chip3d(cv, x - 20, y - 150, 330, 104, "SIRIUS", "poorab · raat 9 ke baad", 255, OCHRE, p=rp)
        chip3d(cv, x - 90, y + 140, 400, 84, "TIMTIM + RANG!", None, 255, TERRA, CREAM, p=prog(t, c2, 0.3))


def sc_loop(cv, t, d, m):
    dk = m.get("dekho", 1.8)
    x, y = HOOK_STAR
    fl = flick(t, 1.0, 1.3)
    star3d(cv, x + 6 * math.sin(t * 31), y, 22, 255, 0.25 + 1.1 * fl, twinkle_color(t, 0.3))
    tp = prog(t, dk, 0.4)
    text3d(cv, "TIMTIMA", W / 2, 930, 132, CREAM, RUST, p=tp)
    text3d(cv, "RAHA HAI?", W / 2, 1080, 104, AMBER, RUST, p=prog(t, dk + 0.2, 0.4))


SCENES = {"hook": sc_hook, "air": sc_air, "journey": sc_journey, "layers": sc_layers, "dance": sc_dance,
          "point": sc_point, "disc": sc_disc, "space": sc_space, "cta": sc_cta, "loop": sc_loop}
CITY_SCENES = {"hook", "cta", "loop"}


# ------------------------------------------------------------------ captions
CAPF = skia.Font(POP_B, 66)
CAP_Y = 1360


def draw_caption(cv, chunk, T):
    words = chunk["words"]
    st, en = chunk["start"], chunk["end"]
    a = 255 * min(prog(T, st, 0.08), 1 - prog(T, en - 0.06, 0.06))
    if a <= 0:
        return
    space = CAPF.measureText(" ") * 1.8 + 6
    lines, cur, wsum = [], [], 0
    for wd in words:
        ww = CAPF.measureText(wd["w"])
        if cur and wsum + space + ww > 900:
            lines.append(cur)
            cur, wsum = [], 0
        cur.append((wd, ww))
        wsum += ww + (space if len(cur) > 1 else 0)
    if cur:
        lines.append(cur)
    lh = 84
    y0 = CAP_Y - (len(lines) - 1) * lh / 2
    pop = ease_back(prog(T, st, 0.18))
    cv.save()
    cv.translate(W / 2, y0)
    s = 0.85 + 0.15 * pop
    cv.scale(s, s)
    for li, ln in enumerate(lines):
        total = sum(ww for _, ww in ln) + space * (len(ln) - 1)
        x = -total / 2
        y = li * lh
        for wd, ww in ln:
            active = wd["start"] <= T < wd["end"]
            hot = wd.get("hot", False)
            if active:
                rr = skia.RRect.MakeRectXY(skia.Rect(x - 12, y - 58, x + ww + 12, y + 18), 16, 16)
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 12, y - 51, x + ww + 12, y + 25), 16, 16), paint(darken(AMBER, 0.5), a))
                cv.drawRRect(rr, paint(AMBER, a, shader=linear(0, y - 58, 0, y + 18, [lighten(AMBER, 0.35), AMBER], [0, 1])))
                cv.drawString(wd["w"], x, y, CAPF, paint(DARK, a))
            else:
                cv.drawString(wd["w"], x + 3, y + 5, CAPF, paint((0, 0, 0), a * 0.8, blur=7))
                cv.drawString(wd["w"], x, y, CAPF, paint(DARK, a, stroke=12))
                cv.drawString(wd["w"], x, y, CAPF, paint(AMBER if hot else CREAM, a))
            x += ww + space
    cv.restore()


# ------------------------------------------------------------------ frame
def load_tl():
    with open(os.path.join(HERE, "timeline.json")) as f:
        return json.load(f)


def frame(cv, TL, T):
    scenes = TL["scenes"]
    i = max(k for k, s in enumerate(scenes) if s["start"] <= T + 1e-9) if T >= scenes[0]["start"] else 0
    s = scenes[i]
    lt = T - s["start"]
    d = s["end"] - s["start"]
    STEADY["flag"] = s["id"] == "space"
    zoom = 1.0 + 0.03 * clamp(lt / max(d, 0.1))
    draw_sky(cv, T, zoom)

    def run(sc, tt, dd, alpha):
        cv.saveLayerAlpha(None, int(255 * alpha))
        SCENES[sc["id"]](cv, tt, dd, sc.get("marks", {}))
        cv.restore()

    if i > 0 and lt < XF:
        pv = scenes[i - 1]
        pd = pv["end"] - pv["start"]
        x = lt / XF
        city_a = (1 - x) * (pv["id"] in CITY_SCENES) + x * (s["id"] in CITY_SCENES)
        run(pv, pd + lt, pd, 1 - x)
        run(s, lt, d, x)
    else:
        city_a = 1.0 if s["id"] in CITY_SCENES else 0.0
        run(s, lt, d, 1.0)
    tgt = SIRIUS_POS if s["id"] == "cta" else HOOK_STAR
    draw_city(cv, T, 255 * city_a, target=tgt)
    wordmark(cv, 230.0)
    for c in TL["captions"]:
        if c["start"] <= T < c["end"]:
            draw_caption(cv, c, T)
    post(cv)


def render_still(TL, T, path):
    surf = skia.Surface(W, H)
    cv = surf.getCanvas()
    frame(cv, TL, T)
    surf.makeImageSnapshot().save(path, skia.kJPEG, 90)


def render_scene(TL, idx):
    sc = TL["scenes"][idx]
    os.makedirs(os.path.join(HERE, "scenes"), exist_ok=True)
    out = os.path.join(HERE, "scenes", f"{idx:02d}_{sc['id']}.mp4")
    tmp = out[:-4] + ".part.mp4"
    n0, n1 = round(sc["start"] * FPS), round(sc["end"] * FPS)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = skia.Surface(W, H)
    cv = surf.getCanvas()
    for n in range(n0, n1):
        cv.clear(skia.ColorBLACK)
        frame(cv, TL, n / FPS)
        proc.stdin.write(surf.makeImageSnapshot().tobytes())
    proc.stdin.close()
    if proc.wait() == 0:
        os.replace(tmp, out)
        return out
    raise SystemExit(f"ffmpeg failed on scene {idx}")


if __name__ == "__main__":
    TL = load_tl()
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
    if mode == "stills":
        for k, sc in enumerate(TL["scenes"]):
            d = sc["end"] - sc["start"]
            for frac in (0.4, 0.9):
                render_still(TL, sc["start"] + d * frac, os.path.join(HERE, "stills", f"{k:02d}_{sc['id']}_{int(frac*100)}.jpg"))
        print("stills ok")
    elif mode == "still":
        render_still(TL, float(sys.argv[2]), os.path.join(HERE, "stills", f"t{sys.argv[2]}.jpg"))
    elif mode == "scenes":
        for k in range(len(TL["scenes"])):
            print(render_scene(TL, k), flush=True)
    elif mode == "scene":
        ids = [s["id"] for s in TL["scenes"]]
        print(render_scene(TL, ids.index(sys.argv[2])))
