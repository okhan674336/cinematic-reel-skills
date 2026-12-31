"""TEMPLATE (warm white + neon 3D). Copy into the Short's work folder with kit.py, keep the infrastructure
(palette, background, 3D/neon helpers, captions, frame(), render loop) and replace the sc_* scene
functions + SCENES dict with the new topic's scenes. SCENES keys must equal the ids in short.json.
"""
"""Short 03 - 'Lohe ka jahaaz doobta kyun nahi?'  1080x1920 @30fps.
Warm-white studio + neon glow, 3D-shaded objects.

python3 s03.py stills | still <t> | scenes | scene <id>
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
rng = np.random.default_rng(303)

# ------------------------------------------------------------------ warm white + neon palette
WW = (255, 250, 242)
WW2 = (246, 234, 218)
INK = (34, 28, 42)
PINK = (255, 46, 136)
CYAN = (0, 206, 255)
LIME = (120, 232, 40)
ORANGE = (255, 146, 30)
VIOLET = (140, 92, 255)
STEEL = (150, 158, 172)
IRON = (78, 82, 96)
WHITE = (255, 255, 255)


def lighten(c, k):
    return tuple(int(v + (255 - v) * k) for v in c)


def darken(c, k):
    return tuple(int(v * (1 - k)) for v in c)


def mix(c1, c2, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))


def img_from_rgba(arr):
    return skia.Image.fromarray(np.ascontiguousarray(np.clip(arr, 0, 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType)


def radial(cx, cy, r, colors, pos, alphas=None):
    cs = [col(c, 255 if alphas is None else alphas[i]) for i, c in enumerate(colors)]
    return skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(r, 1), cs, pos)


def linear(x0, y0, x1, y1, colors, pos, alphas=None):
    cs = [col(c, 255 if alphas is None else alphas[i]) for i, c in enumerate(colors)]
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cs, pos)


# ------------------------------------------------------------------ background
def build_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = yy / H
    rgb = np.array(WW, np.float32) * (1 - v[..., None]) + np.array(WW2, np.float32) * v[..., None]
    for (cx, cy, r, c, k) in [(120, 380, 520, PINK, 0.10), (980, 1250, 560, CYAN, 0.10), (900, 300, 380, ORANGE, 0.06),
                              (160, 1500, 420, VIOLET, 0.05)]:
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
        g = np.exp(-d ** 2 * 2.2)[..., None] * k
        rgb = rgb * (1 - g) + np.array(c, np.float32) * g
    grid = ((np.abs((xx % 90) - 45) > 44.2) | (np.abs((yy % 90) - 45) > 44.2)).astype(np.float32)
    fade = np.clip(1 - np.abs(v - 0.55) * 1.6, 0, 1)
    rgb = rgb - grid[..., None] * 9 * fade[..., None]
    n = gaussian_filter(rng.standard_normal((H, W)), 0.7) * 3.0
    rgb = rgb + n[..., None]
    a = np.full((H, W, 1), 255, np.float32)
    return img_from_rgba(np.concatenate([rgb, a], 2))


def build_vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H / 2) / (H * 0.66)) ** 2)
    a = np.clip((d - 0.6) / 0.6, 0, 1) ** 1.7 * 90
    arr = np.zeros((H, W, 4), np.float32)
    arr[..., 0], arr[..., 1], arr[..., 2] = 120, 80, 60
    arr[..., 3] = a
    return img_from_rgba(arr)


BG = build_bg()
VIG = build_vignette()
DUST = [(float(rng.uniform(0, W)), float(rng.uniform(300, 1300)), float(rng.uniform(2, 5)), float(rng.uniform(0, 6.28)),
         [PINK, CYAN, ORANGE, VIOLET][int(rng.integers(0, 4))]) for _ in range(26)]


def draw_bg(cv, T):
    cv.drawImage(BG, 0, 0)
    for (x, y, r, ph, c) in DUST:
        yy = y - (T * 12 + ph * 40) % 260 + 130
        a = 70 + 60 * math.sin(T * 1.3 + ph)
        cv.drawCircle(x + 10 * math.sin(T * 0.7 + ph), yy, r, paint(c, a, blur=r * 0.8))


def post(cv):
    cv.drawImage(VIG, 0, 0)


# ------------------------------------------------------------------ neon + 3D helpers
def neon_line(cv, x0, y0, x1, y1, c, a=255, w=8):
    cv.drawLine(x0, y0, x1, y1, paint(c, a * 0.45, stroke=w * 3.2, blur=w * 1.6))
    cv.drawLine(x0, y0, x1, y1, paint(c, a, stroke=w))
    cv.drawLine(x0, y0, x1, y1, paint(WHITE, a * 0.8, stroke=max(1.5, w * 0.3)))


def neon_arrow(cv, x0, y0, x1, y1, c, a=255, w=16):
    if a <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = w * 2.0
    hx, hy = x1 - math.cos(ang) * hl, y1 - math.sin(ang) * hl
    head = skia.Path()
    head.moveTo(x1, y1)
    head.lineTo(hx + math.cos(ang + 1.57) * w * 1.5, hy + math.sin(ang + 1.57) * w * 1.5)
    head.lineTo(hx + math.cos(ang - 1.57) * w * 1.5, hy + math.sin(ang - 1.57) * w * 1.5)
    head.close()
    cv.drawLine(x0, y0, hx, hy, paint(c, a * 0.4, stroke=w * 2.6, blur=w * 1.3))
    cv.drawPath(head, paint(c, a * 0.4, blur=w * 1.3))
    cv.drawLine(x0 + 4, y0 + 6, hx + 4, hy + 6, paint(darken(c, 0.45), a, stroke=w))
    shp = skia.Path(head)
    shp.offset(4, 6)
    cv.drawPath(shp, paint(darken(c, 0.45), a))
    cv.drawLine(x0, y0, hx, hy, paint(c, a, stroke=w))
    cv.drawPath(head, paint(c, a))
    cv.drawLine(x0, y0, hx, hy, paint(lighten(c, 0.7), a * 0.85, stroke=max(2, w * 0.28)))


def text3d(cv, s, x, y, size, face=INK, side=PINK, depth=None, a=255, p=1.0, glow=None, rot=0.0, outline=INK):
    if a <= 0 or p <= 0:
        return 0
    f = skia.Font(POP_B, size)
    w = f.measureText(s)
    depth = depth if depth is not None else max(4, int(size * 0.1))
    sc = 1.5 - 0.5 * ease_back(p) if p < 1 else 1.0
    aa = a * clamp(p * 3)
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(sc, sc)
    x0 = -w / 2
    g = glow if glow is not None else side
    cv.drawString(s, x0, depth * 0.5, f, paint(g, aa * 0.55, blur=size * 0.16))
    cv.drawString(s, x0 + depth * 0.5, depth + 12, f, paint((80, 50, 40), aa * 0.25, blur=size * 0.08))
    for k in range(depth, 0, -1):
        cv.drawString(s, x0, k, f, paint(darken(side, 0.3 * k / depth), aa))
    cv.drawString(s, x0, 0, f, paint(outline, aa, stroke=size * 0.07))
    cv.drawString(s, x0, 0, f, paint(face, aa, shader=linear(0, -size * 0.75, 0, 0, [lighten(face, 0.35), face, darken(face, 0.1)], [0, 0.6, 1])))
    cv.restore()
    return w


def chip3d(cv, x, y, w, h, text, sub, a, c=CYAN, tc=WHITE, p=1.0):
    if a <= 0 or p <= 0:
        return
    sc = 0.6 + 0.4 * ease_back(clamp(p))
    aa = a * clamp(p * 3)
    cv.save()
    cv.translate(x, y)
    cv.scale(sc, sc)
    d = h * 0.12
    rr = lambda dy: skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2 + dy, w / 2, h / 2 + dy), h / 2.4, h / 2.4)
    cv.drawRRect(rr(0), paint(c, aa * 0.45, blur=18))
    cv.drawRRect(rr(d + 10), paint((90, 60, 50), aa * 0.25, blur=12))
    cv.drawRRect(rr(d), paint(darken(c, 0.4), aa))
    cv.drawRRect(rr(0), paint(c, aa, shader=linear(0, -h / 2, 0, h / 2, [lighten(c, 0.35), c, darken(c, 0.1)], [0, 0.5, 1])))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 8, -h / 2 + 5, w / 2 - 8, -h / 2 + 12), 6, 6), paint(WHITE, aa * 0.45, blur=2))
    f1 = skia.Font(POP_B, h * (0.38 if sub else 0.46))
    cv.save()
    R.text_center(cv, text, 1, (h * -0.02 if sub else h * 0.16) + 2, f1, paint(darken(c, 0.55), aa * 0.6))
    R.text_center(cv, text, 0, (h * -0.02 if sub else h * 0.16), f1, paint(tc, aa))
    cv.restore()
    if sub:
        R.text_center(cv, sub, 0, h * 0.3, skia.Font(POP_M, h * 0.22), paint(tc, aa * 0.9))
    cv.restore()


def stamp3d(cv, s, x, y, p, c=PINK, size=110, rot=-7):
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
    cv.drawRRect(skia.RRect.MakeRectXY(rect, 26, 26), paint(c, aa * 0.5, blur=26))
    cv.drawRRect(skia.RRect.MakeRectXY(rect.makeOffset(0, 12), 26, 26), paint(darken(c, 0.45), aa))
    cv.drawRRect(skia.RRect.MakeRectXY(rect, 26, 26), paint(WHITE, aa))
    cv.drawRRect(skia.RRect.MakeRectXY(rect, 26, 26), paint(c, aa, stroke=14))
    for k in range(6, 0, -1):
        cv.drawString(s, -w / 2, k, f, paint(darken(c, 0.45), aa))
    cv.drawString(s, -w / 2, 0, f, paint(c, aa))
    cv.restore()


def shake(t, t0, amp=16, dur=0.35):
    if t < t0 or t > t0 + dur:
        return 0.0, 0.0
    k = 1 - (t - t0) / dur
    return amp * k * math.sin(t * 90), amp * k * math.cos(t * 73)


def flash(cv, t, t0, dur=0.2, c=WHITE, amax=160):
    if t0 <= t <= t0 + dur:
        cv.drawRect(skia.Rect(0, 0, W, H), paint(c, amax * (1 - (t - t0) / dur)))


def floor_shadow(cv, x, y, rx, ry, a=255):
    cv.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), paint((110, 70, 50), a * 0.28, blur=ry * 0.9))


# ------------------------------------------------------------------ glass tank + water
def tank_back(cv, x0, y0, x1, y1, a=255):
    floor_shadow(cv, (x0 + x1) / 2, y1 + 18, (x1 - x0) * 0.56, 26, a)
    rr = skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 26, 26)
    cv.drawRRect(rr, paint((228, 244, 250), a * 0.55, shader=linear(x0, 0, x1, 0, [(236, 250, 255), (214, 236, 246)], [0, 1])))
    cv.drawLine(x0 + 30, y0 + 22, x1 - 30, y0 + 22, paint((190, 220, 232), a * 0.6, stroke=3))


def wave_y(x, level, t, amp=7.0):
    return level + amp * math.sin(x * 0.018 + t * 2.6) + amp * 0.5 * math.sin(x * 0.041 - t * 3.3)


def tank_water(cv, x0, y0, x1, y1, level, t, a=255, amp=7.0, glow=1.0):
    xs = list(np.arange(x0 + 8, x1 - 7, 18)) + [x1 - 8]
    body = skia.Path()
    body.moveTo(xs[0], wave_y(xs[0], level, t, amp))
    for x in xs[1:]:
        body.lineTo(x, wave_y(x, level, t, amp))
    body.lineTo(x1 - 8, y1 - 16)
    body.lineTo(x0 + 8, y1 - 16)
    body.close()
    cv.drawPath(body, paint(CYAN, a, shader=linear(0, level, 0, y1, [(150, 232, 255), (40, 180, 240), (10, 120, 210)], [0, 0.5, 1],
                                                    [int(a * 0.55), int(a * 0.66), int(a * 0.78)])))
    # caustic shimmer
    for k in range(7):
        cx = x0 + 60 + ((k * 137 + t * 40) % max(1, (x1 - x0 - 120)))
        cy = level + 60 + (k * 71) % max(1, (y1 - level - 100))
        cv.drawOval(skia.Rect(cx - 40, cy - 6, cx + 40, cy + 6), paint(WHITE, a * 0.12, blur=6))
    # 3D surface: thin lighter top face + neon edge
    top = skia.Path()
    top.moveTo(xs[0], wave_y(xs[0], level, t, amp))
    for x in xs[1:]:
        top.lineTo(x, wave_y(x, level, t, amp))
    for x in reversed(xs):
        top.lineTo(x, wave_y(x, level, t + 0.4, amp) - 16)
    top.close()
    cv.drawPath(top, paint((190, 245, 255), a * 0.7))
    edge = skia.Path()
    edge.moveTo(xs[0], wave_y(xs[0], level, t, amp))
    for x in xs[1:]:
        edge.lineTo(x, wave_y(x, level, t, amp))
    cv.drawPath(edge, paint(CYAN, a * 0.5 * glow, stroke=12, blur=8))
    cv.drawPath(edge, paint(CYAN, a, stroke=4))
    cv.drawPath(edge, paint(WHITE, a * 0.8, stroke=1.5))


def tank_front(cv, x0, y0, x1, y1, a=255):
    rr = skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 26, 26)
    cv.drawRRect(rr, paint((150, 200, 220), a * 0.9, stroke=6))
    cv.drawRRect(rr, paint(CYAN, a * 0.35, stroke=14, blur=10))
    cv.drawRect(skia.Rect(x0 + 22, y0 + 30, x0 + 40, y1 - 40), paint(WHITE, a * 0.55, blur=3))
    cv.drawRect(skia.Rect(x0 + 52, y0 + 30, x0 + 58, y1 - 40), paint(WHITE, a * 0.35, blur=2))
    cv.drawRect(skia.Rect(x1 - 34, y0 + 30, x1 - 28, y1 - 40), paint(WHITE, a * 0.35, blur=2))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 4, y1 - 22, x1 - 4, y1 - 2), 10, 10), paint((180, 220, 235), a * 0.8))


def splash(cv, x, level, t, t0, a=255, n=14, size=1.0):
    if t < t0 or t > t0 + 0.9:
        return
    k = (t - t0) / 0.9
    rr = np.random.default_rng(int(x) + 7)
    for i in range(n):
        ang = math.radians(rr.uniform(-160, -20))
        sp = rr.uniform(160, 420) * size
        dx = math.cos(ang) * sp * k
        dy = math.sin(ang) * sp * k + 900 * k * k * 0.5
        cv.drawCircle(x + dx, level + dy, rr.uniform(4, 9) * size * (1 - k * 0.5), paint(CYAN, a * (1 - k)))
    cv.drawOval(skia.Rect(x - 90 * k * size - 20, level - 10, x + 90 * k * size + 20, level + 10), paint(WHITE, a * (1 - k), stroke=5))


def bubbles(cv, x0, x1, ybot, ytop, t, a=255, n=10, seed=1, c=WHITE):
    rr = np.random.default_rng(seed)
    for i in range(n):
        bx = rr.uniform(x0, x1)
        sp = rr.uniform(80, 180)
        ph = rr.uniform(0, 10)
        y = ybot - ((t * sp + ph * 60) % max(1, (ybot - ytop)))
        r = rr.uniform(5, 12)
        cv.drawCircle(bx + 8 * math.sin(t * 3 + ph), y, r, paint(c, a * 0.55, stroke=2.5))
        cv.drawCircle(bx + 8 * math.sin(t * 3 + ph) - r * 0.3, y - r * 0.3, r * 0.25, paint(WHITE, a * 0.8))


# ------------------------------------------------------------------ 3D objects
def nail3d(cv, x, y, L, a=255, s=1.0):
    """Vertical iron nail, head at (x, y)."""
    if a <= 0:
        return
    w = 16 * s
    body = skia.Rect(x - w / 2, y, x + w / 2, y + L)
    cv.drawRect(body, paint(IRON, a, shader=linear(x - w / 2, 0, x + w / 2, 0, [lighten(IRON, 0.25), lighten(IRON, 0.55), IRON, darken(IRON, 0.5)], [0, 0.3, 0.6, 1])))
    tip = skia.Path()
    tip.moveTo(x - w / 2, y + L)
    tip.lineTo(x + w / 2, y + L)
    tip.lineTo(x, y + L + 34 * s)
    tip.close()
    cv.drawPath(tip, paint(IRON, a, shader=linear(x - w / 2, 0, x + w / 2, 0, [lighten(IRON, 0.4), darken(IRON, 0.5)], [0, 1])))
    hw, hh = 30 * s, 10 * s
    cv.drawOval(skia.Rect(x - hw, y - hh + 6 * s, x + hw, y + hh + 6 * s), paint(darken(IRON, 0.45), a))
    cv.drawOval(skia.Rect(x - hw, y - hh, x + hw, y + hh), paint(IRON, a, shader=radial(x - hw * 0.3, y - hh * 0.4, hw * 1.4, [lighten(IRON, 0.6), IRON, darken(IRON, 0.3)], [0, 0.6, 1])))


def block3d(cv, cx, cy, s, a=255, c=IRON):
    if a <= 0:
        return
    d = s * 0.42
    front = skia.Rect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)
    floor_shadow(cv, cx + d * 0.4, cy + s / 2 + 10, s * 0.7, 18, a)
    topp = skia.Path()
    topp.moveTo(cx - s / 2, cy - s / 2)
    topp.lineTo(cx - s / 2 + d, cy - s / 2 - d * 0.6)
    topp.lineTo(cx + s / 2 + d, cy - s / 2 - d * 0.6)
    topp.lineTo(cx + s / 2, cy - s / 2)
    topp.close()
    side = skia.Path()
    side.moveTo(cx + s / 2, cy - s / 2)
    side.lineTo(cx + s / 2 + d, cy - s / 2 - d * 0.6)
    side.lineTo(cx + s / 2 + d, cy + s / 2 - d * 0.6)
    side.lineTo(cx + s / 2, cy + s / 2)
    side.close()
    cv.drawPath(topp, paint(lighten(c, 0.45), a))
    cv.drawPath(side, paint(darken(c, 0.35), a))
    cv.drawRect(front, paint(c, a, shader=linear(0, cy - s / 2, 0, cy + s / 2, [lighten(c, 0.2), c, darken(c, 0.2)], [0, 0.5, 1])))
    cv.drawLine(cx - s / 2, cy - s / 2, cx + s / 2, cy - s / 2, paint(lighten(c, 0.7), a * 0.8, stroke=2))


def hull_path(cx, deck, w, h):
    p = skia.Path()
    x0, x1 = cx - w / 2, cx + w / 2
    p.moveTo(x0, deck)
    p.lineTo(x1 + w * 0.06, deck - h * 0.12)          # bow rises a little
    p.cubicTo(x1, deck + h * 0.35, x1 - w * 0.04, deck + h * 0.85, x1 - w * 0.12, deck + h)
    p.lineTo(x0 + w * 0.08, deck + h)
    p.cubicTo(x0 + w * 0.02, deck + h, x0 - w * 0.01, deck + h * 0.6, x0, deck)
    p.close()
    return p


def ship3d(cv, cx, deck, s=1.0, a=255, cut=0.0, flood=0.0, tilt=0.0, t=0.0):
    """Side-view steel ship. deck = y of deck line.  cut: 0 normal, 1 cut-away showing hollow interior.
    flood: 0..1 water inside (cut-away only)."""
    if a <= 0:
        return
    w, h = 560 * s, 150 * s
    cv.save()
    cv.translate(cx, deck)
    cv.rotate(tilt)
    cv.translate(-cx, -deck)
    hp = hull_path(cx, deck, w, h)
    # superstructure
    sup = skia.Rect(cx - w * 0.30, deck - h * 0.62, cx + w * 0.02, deck)
    cv.drawRRect(skia.RRect.MakeRectXY(sup.makeOffset(6, 8), 10, 10), paint((90, 60, 50), a * 0.2, blur=8))
    cv.drawRRect(skia.RRect.MakeRectXY(sup, 10 * s, 10 * s), paint(WHITE, a, shader=linear(sup.left(), 0, sup.right(), 0, [WHITE, (226, 230, 238)], [0.4, 1])))
    sup2 = skia.Rect(cx - w * 0.24, deck - h * 1.05, cx - w * 0.04, deck - h * 0.62)
    cv.drawRRect(skia.RRect.MakeRectXY(sup2, 8 * s, 8 * s), paint(WHITE, a, shader=linear(sup2.left(), 0, sup2.right(), 0, [WHITE, (222, 226, 236)], [0.4, 1])))
    for k in range(5):
        wx = sup.left() + 18 * s + k * (sup.width() - 30 * s) / 5
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(wx, deck - h * 0.45, wx + 22 * s, deck - h * 0.3), 4, 4), paint(CYAN, a))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(wx, deck - h * 0.45, wx + 22 * s, deck - h * 0.3), 4, 4), paint(CYAN, a * 0.5, blur=6))
    for k in range(3):
        wx = sup2.left() + 14 * s + k * 34 * s
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(wx, deck - h * 0.92, wx + 20 * s, deck - h * 0.8), 4, 4), paint(PINK, a))
    fun = skia.Rect(cx + w * 0.06, deck - h * 0.85, cx + w * 0.16, deck)
    cv.drawRect(fun, paint(INK, a, shader=linear(fun.left(), 0, fun.right(), 0, [lighten(INK, 0.3), INK], [0, 1])))
    cv.drawRect(skia.Rect(fun.left(), fun.top() + 10 * s, fun.right(), fun.top() + 22 * s), paint(PINK, a))
    cv.drawLine(cx - w * 0.14, deck - h * 1.05, cx - w * 0.14, deck - h * 1.5, paint(INK, a, stroke=5 * s))
    cv.drawCircle(cx - w * 0.14, deck - h * 1.5, 7 * s, paint(LIME, a))
    cv.drawCircle(cx - w * 0.14, deck - h * 1.5, 7 * s, paint(LIME, a * 0.6, blur=8))
    # hull
    cv.drawPath(hp, paint((90, 60, 50), a * 0.25, blur=12))
    if cut < 0.5:
        cv.save()
        cv.clipPath(hp, doAntiAlias=True)
        cv.drawRect(skia.Rect(cx - w, deck - h, cx + w, deck + h * 2), paint(STEEL, a, shader=linear(0, deck, 0, deck + h,
                    [(238, 240, 246), (200, 206, 218), (160, 168, 184)], [0, 0.5, 1])))
        cv.drawRect(skia.Rect(cx - w, deck + h * 0.62, cx + w, deck + h * 2), paint(PINK, a, shader=linear(0, deck + h * 0.62, 0, deck + h,
                    [PINK, darken(PINK, 0.35)], [0, 1])))
        cv.drawRect(skia.Rect(cx - w, deck + h * 0.2, cx + w, deck + h * 0.3), paint(CYAN, a))
        cv.drawRect(skia.Rect(cx - w, deck + h * 0.2, cx + w, deck + h * 0.3), paint(CYAN, a * 0.6, blur=6))
        for k in range(8):
            px = cx - w * 0.4 + k * w * 0.1
            cv.drawCircle(px, deck + h * 0.42, 5 * s, paint(INK, a * 0.6))
        cv.restore()
        cv.drawPath(hp, paint(INK, a, stroke=4 * s))
    else:
        # cut-away: hollow hull, thin steel walls, air inside
        inner = hull_path(cx, deck + 14 * s, w - 40 * s, h - 30 * s)
        cv.save()
        cv.clipPath(hp, doAntiAlias=True)
        cv.drawRect(skia.Rect(cx - w, deck - h, cx + w, deck + h * 2), paint(STEEL, a))
        cv.restore()
        cv.drawPath(inner, paint((232, 250, 255), a))
        cv.drawPath(inner, paint(CYAN, a * 0.25, blur=14))
        if flood > 0:
            cv.save()
            cv.clipPath(inner, doAntiAlias=True)
            fy = deck + h - (h + 10) * flood
            wv = skia.Path()
            wv.moveTo(cx - w, fy)
            for k in range(0, 41):
                xx = cx - w / 2 + k * w / 40
                wv.lineTo(xx, fy + 5 * math.sin(k * 0.8 + t * 6))
            wv.lineTo(cx + w, deck + h * 2)
            wv.lineTo(cx - w, deck + h * 2)
            wv.close()
            cv.drawPath(wv, paint(CYAN, a * 0.85, shader=linear(0, fy, 0, deck + h, [(120, 220, 255), (20, 150, 230)], [0, 1])))
            cv.restore()
        # bulkheads
        for k in (-0.2, 0.1, 0.32):
            cv.drawLine(cx + w * k, deck + 10 * s, cx + w * k, deck + h - 12 * s, paint(STEEL, a, stroke=6 * s))
        cv.drawPath(hp, paint(INK, a, stroke=4 * s))
        cv.drawPath(inner, paint(darken(STEEL, 0.3), a, stroke=2))
    cv.restore()


def bowl3d(cv, cx, rim, w, a=255, fill=0.0, t=0.0):
    """Steel katori, rim at y=rim.  fill: 0..1 water inside."""
    if a <= 0:
        return
    d = w * 0.42
    ry = w * 0.13
    body = skia.Path()
    body.addArc(skia.Rect(cx - w / 2, rim - d, cx + w / 2, rim + d), 0, 180)
    body.close()
    cv.drawPath(body, paint(STEEL, a, shader=linear(cx - w / 2, 0, cx + w / 2, 0,
                [darken(STEEL, 0.35), lighten(STEEL, 0.7), STEEL, darken(STEEL, 0.45)], [0, 0.32, 0.6, 1])))
    cv.drawOval(skia.Rect(cx - w / 2, rim - ry, cx + w / 2, rim + ry), paint(darken(STEEL, 0.25), a))
    cv.drawOval(skia.Rect(cx - w / 2 + 8, rim - ry + 4, cx + w / 2 - 8, rim + ry - 2), paint(STEEL, a, shader=linear(0, rim - ry, 0, rim + ry,
                [darken(STEEL, 0.4), lighten(STEEL, 0.3)], [0, 1])))
    if fill > 0:
        fw = (w - 16) * (0.55 + 0.45 * fill)
        cv.drawOval(skia.Rect(cx - fw / 2, rim - ry * fill * 0.6, cx + fw / 2, rim + ry * (0.6 + 0.3 * fill)), paint(CYAN, a * 0.85))
    cv.drawOval(skia.Rect(cx - w / 2, rim - ry, cx + w / 2, rim + ry), paint(lighten(STEEL, 0.6), a, stroke=4))


def bar3d(cv, x, base, bw, hgt, c, a=255, label=None):
    if a <= 0:
        return
    d = bw * 0.35
    top = base - hgt
    cv.drawRect(skia.Rect(x - bw / 2, top, x + bw / 2, base), paint(c, a, shader=linear(x - bw / 2, 0, x + bw / 2, 0, [lighten(c, 0.3), c, darken(c, 0.15)], [0, 0.5, 1])))
    side = skia.Path()
    side.moveTo(x + bw / 2, top)
    side.lineTo(x + bw / 2 + d, top - d * 0.6)
    side.lineTo(x + bw / 2 + d, base - d * 0.6)
    side.lineTo(x + bw / 2, base)
    side.close()
    cv.drawPath(side, paint(darken(c, 0.4), a))
    tp = skia.Path()
    tp.moveTo(x - bw / 2, top)
    tp.lineTo(x - bw / 2 + d, top - d * 0.6)
    tp.lineTo(x + bw / 2 + d, top - d * 0.6)
    tp.lineTo(x + bw / 2, top)
    tp.close()
    cv.drawPath(tp, paint(lighten(c, 0.45), a))
    cv.drawRect(skia.Rect(x - bw / 2, top, x + bw / 2, base), paint(c, a * 0.4, blur=14))
    if label:
        R.text_center(cv, label, x + d / 2, base + 48, skia.Font(POP_B, 34), paint(INK, a))


def wordmark(cv, a):
    f = skia.Font(POP_B, 40)
    w1 = f.measureText("KYUN")
    w2 = f.measureText("LOGY")
    x0 = W / 2 - (40 + w1 + w2) / 2
    y = 248
    fq = skia.Font(POP_B, 46)
    cv.drawString("?", x0, y, fq, paint(PINK, a * 0.6, blur=8))
    cv.drawString("?", x0, y, fq, paint(PINK, a))
    cv.drawString("KYUN", x0 + 40, y, f, paint(INK, a * 0.9))
    cv.drawString("LOGY", x0 + 40 + w1, y, f, paint(PINK, a * 0.95))


# ------------------------------------------------------------------ scenes
TK = (110.0, 560.0, 970.0, 1210.0)     # main tank rect
LEVEL0 = 760.0


def scene_tank(cv, t, a, level, objects, amp=7.0):
    x0, y0, x1, y1 = TK
    tank_back(cv, x0, y0, x1, y1, a)
    objects()
    tank_water(cv, x0, y0, x1, y1, level, t, a, amp)
    tank_front(cv, x0, y0, x1, y1, a)


def nail_y(t, t0, level, bottom, L=150):
    """Nail top y: falls from above, splashes, sinks to bottom."""
    if t < t0:
        return None
    k = t - t0
    start = level - 380
    hit = 0.32
    if k < hit:
        return start + (level - 40 - start) * (k / hit) ** 2
    y = level - 40 + 260 * (k - hit)
    return min(y, bottom - L - 40)


def sc_hook(cv, t, d, m):
    sh, ks = m.get("ship", 3.1), m.get("kaise", 6.6)
    x0, y0, x1, y1 = TK
    ny = nail_y(t, 0.15, LEVEL0, y1)
    sp = prog(t, sh, 0.7)
    bob = 6 * math.sin(t * 2.2)

    def objs():
        if ny is not None:
            nail3d(cv, 300, ny, 150, 255)
        if sp > 0:
            deck = LEVEL0 - 40 + bob - 480 * (1 - ease_out(sp))
            ship3d(cv, 640, deck, 0.78, 255)
    scene_tank(cv, t, 255, LEVEL0, objs)
    splash(cv, 300, LEVEL0, t, 0.47, 255, 12, 0.7)
    splash(cv, 640, LEVEL0, t, sh + 0.55, 255, 18, 1.2)
    text3d(cv, "KEEL", 300, 440, 84, INK, PINK, p=prog(t, 0.3, 0.3))
    if ny is not None and t > 1.5:
        chip3d(cv, 300, 1100, 230, 76, "DOOBI!", None, 255, PINK, p=prog(t, 1.6, 0.3))
    if sp > 0:
        chip3d(cv, 700, 440, 400, 110, "45,000 TON", "lohe ka jahaaz", 255, CYAN, p=prog(t, sh + 0.2, 0.35))
    kp = prog(t, ks, 0.25)
    if kp > 0:
        dx, dy = shake(t, ks)
        stamp3d(cv, "TAIRTA HAI!", W / 2 + dx, 1135 + dy, kp, PINK, 96, -5)
    flash(cv, t, ks, 0.15, WHITE, 120)


def sc_push(cv, t, d, m):
    up = m.get("upar", 3.5)
    x0, y0, x1, y1 = TK
    bx, by = 540.0, 930.0
    lift = 0.0

    def objs():
        block3d(cv, bx, by - lift, 170, 255, (232, 120, 60))
    scene_tank(cv, t, 255, LEVEL0, objs)
    ap = prog(t, 0.3, 0.4)
    for k in range(5):
        ax = bx - 120 + k * 60
        ph = (t * 1.4 + k * 0.2) % 1.0
        yb = y1 - 40 - ph * 60
        neon_arrow(cv, ax, yb, ax, yb - 120, CYAN, 255 * ap * (1 - ph * 0.6), 13)
    for sx in (-1, 1):
        neon_arrow(cv, bx + sx * 220, by, bx + sx * 130, by, CYAN, 140 * ap, 9)
    text3d(cv, "PAANI KA", W / 2, 400, 80, INK, CYAN, p=prog(t, 0.2, 0.35))
    text3d(cv, "DHAKKA", W / 2, 500, 104, CYAN, darken(CYAN, 0.3), outline=INK, p=prog(t, 0.45, 0.35))
    upp = prog(t, up, 0.3)
    if upp > 0:
        k = 0.5 + 0.5 * math.sin((t - up) * 8)
        neon_arrow(cv, bx, y1 - 60, bx, by - 130 - 30 * k, LIME, 255 * upp, 26)
        chip3d(cv, 830, by - 140, 220, 84, "UPAR!", None, 255, LIME, INK, p=upp)


def sc_archimedes(cv, t, d, m):
    ht, ar = m.get("hatega", 0.9), m.get("arch", 4.6)
    x0, y0, x1, y1 = 90.0, 600.0, 700.0, 1210.0
    sx = x1 - 20
    lvl0 = 700.0
    lower = ease_in_out(prog(t, 0.3, 2.2))
    bx = 395.0
    by = 560 + 230 * lower
    sub = clamp((by + 90 - lvl0) / 180)
    lvl = lvl0 - 10 * sub
    # beaker
    bx0, by0, bx1, by1 = 760.0, 900.0, 1010.0, 1210.0
    fill = ease_out(prog(t, 0.9, 2.2))
    blev = by1 - 30 - 200 * fill
    tank_back(cv, bx0, by0, bx1, by1)
    if fill > 0.01:
        tank_water(cv, bx0, by0, bx1, by1, blev, t, 255, 3)
    tank_front(cv, bx0, by0, bx1, by1)
    R.text_center(cv, "HATA PAANI", (bx0 + bx1) / 2, by1 + 56, skia.Font(POP_B, 36), paint(INK, 255))
    # spout + stream
    cv.drawLine(sx, lvl0 + 6, sx + 90, lvl0 + 40, paint(STEEL, 255, stroke=22))
    cv.drawLine(sx, lvl0 + 6, sx + 90, lvl0 + 40, paint(lighten(STEEL, 0.5), 255, stroke=6))
    if 0.8 < t < 3.4:
        neon_line(cv, sx + 92, lvl0 + 44, sx + 105, blev, CYAN, 220, 9)

    tank_back(cv, x0, y0, x1, y1)
    cv.drawLine(bx, 470, bx, by - 85, paint(INK, 255, stroke=4))
    cv.drawCircle(bx, 470, 10, paint(INK, 255))
    block3d(cv, bx, by, 170, 255, (232, 120, 60))
    tank_water(cv, x0, y0, x1, y1, lvl, t, 255, 4)
    tank_front(cv, x0, y0, x1, y1)
    if sub > 0.2:
        neon_arrow(cv, bx, by + 170, bx, by + 30, CYAN, 255 * sub, 18)
    chip3d(cv, 380, 1290 - 60, 600, 90, "DHAKKA = HATA PAANI", None, 255, CYAN, p=prog(t, ht + 1.6, 0.35))
    ap = prog(t, ar, 0.35)
    if ap > 0:
        text3d(cv, "ARCHIMEDES", W / 2, 420, 104, PINK, darken(PINK, 0.35), outline=INK, p=ap)
        chip3d(cv, 760, 520, 300, 70, "KA SIDDHANT", None, 255, INK, WHITE, p=prog(t, ar + 0.2, 0.3))


def sc_nail(cv, t, d, m):
    db = m.get("doob", 4.5)
    x0, y0, x1, y1 = 300.0, 520.0, 780.0, 1220.0
    lvl = 640.0
    sink = ease_in_out(prog(t, db - 0.3, 0.9))
    ny = 700 + 300 * sink

    def objs():
        nail3d(cv, 540, ny, 170, 255, 1.2)
    tank_back(cv, x0, y0, x1, y1)
    objs()
    tank_water(cv, x0, y0, x1, y1, lvl, t, 255, 4)
    tank_front(cv, x0, y0, x1, y1)
    text3d(cv, "THOS LOHA", W / 2, 420, 90, INK, PINK, p=prog(t, 0.1, 0.35))
    hp = prog(t, 1.0, 0.4)
    if hp > 0:
        cv.drawRect(skia.Rect(520, ny + 20, 560, ny + 190), paint(CYAN, 120 * hp, blur=6))
        chip3d(cv, 860, 640, 260, 76, "THODA PAANI", None, 255, CYAN, p=hp)
    wp = prog(t, 2.6, 0.35)
    if wp > 0:
        R.text_center(cv, "WAZAN", 190, 690, skia.Font(POP_B, 40), paint(PINK, 255 * wp))
        neon_arrow(cv, 190, 720, 190, 1040, PINK, 255 * wp, 24)
        R.text_center(cv, "DHAKKA", 890, 900, skia.Font(POP_B, 36), paint(darken(CYAN, 0.2), 255 * wp))
        neon_arrow(cv, 890, 1040, 890, 940, CYAN, 255 * wp, 16)
    dp = prog(t, db, 0.3)
    if dp > 0:
        stamp3d(cv, "DOOB GAYI!", W / 2, 1150, dp, PINK, 96, -6)


def sc_hollow(cv, t, d, m):
    pt = m.get("pet", 3.5)
    x0, y0, x1, y1 = TK
    mp = ease_in_out(prog(t, 0.6, 1.2))
    text3d(cv, "KHOKHLA", W / 2, 420, 110, INK, PINK, p=prog(t, 0.05, 0.35))
    chip3d(cv, W / 2, 520, 340, 70, "katori jaisa", None, 255, PINK, p=prog(t, 1.4, 0.3))
    if t < pt - 0.2:
        block3d(cv, 300, 820, 160 * (1 - 0.3 * mp), 255 * (1 - mp * 0.4))
        R.text_center(cv, "SAME LOHA", 300, 970, skia.Font(POP_B, 36), paint(INK, 255))
        neon_arrow(cv, 430, 820, 560, 820, PINK, 255 * prog(t, 0.6, 0.3), 14)
        cv.save()
        cv.translate(780, 860)
        s = 0.3 + 0.7 * mp
        cv.scale(s, s)
        cv.translate(-780, -860)
        ship3d(cv, 780, 780, 0.5, 255 * mp, cut=1.0)
        cv.restore()
    else:
        sp = ease_out(prog(t, pt - 0.2, 0.6))
        deck = LEVEL0 - 50 - 300 * (1 - sp) + 5 * math.sin(t * 2.2)

        def objs():
            ship3d(cv, 540, deck, 0.95, 255, cut=1.0)
        scene_tank(cv, t, 255, LEVEL0, objs)
        hp = prog(t, pt + 0.4, 0.4)
        if hp > 0:
            w, h = 560 * 0.95, 150 * 0.95
            hpth = hull_path(540, deck, w, h)
            cv.save()
            cv.clipPath(hpth, doAntiAlias=True)
            cv.drawRect(skia.Rect(0, LEVEL0, W, deck + h + 10), paint(LIME, 110 * hp))
            for k in range(-20, 30):
                xx = 200 + k * 22
                cv.drawLine(xx, LEVEL0, xx + 60, deck + h, paint(LIME, 160 * hp, stroke=3))
            cv.restore()
            chip3d(cv, 540, 1110, 520, 90, "DHER SAARA PAANI HATA", None, 255, LIME, INK, p=hp)


def sc_balance(cv, t, d, m):
    jt = m.get("jitna", 5.2)
    x0, y0, x1, y1 = 110.0, 560.0, 760.0, 1210.0
    lvl = 800.0
    k = ease_in_out(prog(t, 0.4, jt - 0.6))
    draft = 115 * 0.75 * k
    deck = lvl - 20 - (115 * 0.75 - draft) * 0 - 100 * (1 - k) + 4 * math.sin(t * 2.2) * prog(t, jt, 0.3)
    deck = lvl - 18 - 150 * (1 - k)

    def objs():
        ship3d(cv, 435, deck + 4 * math.sin(t * 2.2) * prog(t, jt, 0.3), 0.75, 255)
    tank_back(cv, x0, y0, x1, y1)
    objs()
    tank_water(cv, x0, y0, x1, y1, lvl, t, 255, 5)
    tank_front(cv, x0, y0, x1, y1)
    base = 1150.0
    bar3d(cv, 860, base, 70, 330, PINK, 255, None)
    bar3d(cv, 980, base, 70, 30 + 300 * k, CYAN, 255, None)
    R.text_center(cv, "WAZAN", 870, base + 48, skia.Font(POP_B, 30), paint(PINK, 255))
    R.text_center(cv, "PAANI", 990, base + 48, skia.Font(POP_B, 30), paint(darken(CYAN, 0.2), 255))
    text3d(cv, "KITNA DOOBEGA?", W / 2, 420, 84, INK, CYAN, p=prog(t, 0.1, 0.35))
    jp = prog(t, jt, 0.3)
    if jp > 0:
        chip3d(cv, 920, 720, 280, 90, "BARABAR!", None, 255, LIME, INK, p=jp)
        neon_line(cv, 820, base - 330, 1020, base - 330, LIME, 255 * jp, 5)


def sc_average(cv, t, d, m):
    hw, hl = m.get("hawa", 3.3), m.get("halka", 5.3)
    deck = 760 + 5 * math.sin(t * 1.8)
    cv.save()
    cv.translate(540, 820)
    s = 1.0 + 0.04 * prog(t, 0, d)
    cv.scale(s, s)
    cv.translate(-540, -820)
    ship3d(cv, 540, deck, 1.45, 255, cut=1.0)
    cv.restore()
    hp = prog(t, hw, 0.4)
    bubbles(cv, 300, 800, deck + 190, deck + 30, t, 255 * hp, 14, 4, CYAN)
    chip3d(cv, 230, 1120, 250, 86, "LOHA", None, 255 * (1 - prog(t, hl, 0.2)), IRON, WHITE, p=prog(t, 1.0, 0.3))
    neon_arrow(cv, 240, 1070, 200, deck + 120, IRON, 255 * prog(t, 1.0, 0.3) * (1 - prog(t, hl, 0.2)), 10)
    chip3d(cv, 700, 1120, 250, 86, "HAWA", None, 255 * (1 - prog(t, hl, 0.2)), CYAN, p=hp)
    text3d(cv, "LOHA + HAWA", W / 2, 420, 100, INK, PINK, p=prog(t, 0.6, 0.35))
    lp = prog(t, hl, 0.35)
    if lp > 0:
        stamp3d(cv, "PAANI SE HALKA!", W / 2, 1180, lp, LIME, 76, -4)


def sc_flood(cv, t, d, m):
    db, tt = m.get("dooba", 3.5), m.get("titanic", 4.0)
    x0, y0, x1, y1 = TK
    fl = ease_in_out(prog(t, 0.5, db - 0.5))
    sink = ease_in_out(prog(t, db - 0.9, 1.6))
    deck = LEVEL0 - 50 + 60 * fl + 275 * sink + 4 * math.sin(t * 2) * (1 - sink)
    tilt = 4 * fl + 10 * sink

    def objs():
        ship3d(cv, 540, deck, 0.95, 255, cut=1.0, flood=fl, tilt=tilt, t=t)
    scene_tank(cv, t, 255, LEVEL0, objs)
    if fl < 0.95:
        bubbles(cv, 380, 700, LEVEL0, LEVEL0 - 160, t, 255 * (fl > 0.05), 10, 9, CYAN)
        neon_arrow(cv, 170, 470, 360, deck + 40, PINK, 255 * prog(t, 0.4, 0.3), 12)
        chip3d(cv, 220, 420, 300, 80, "PAANI ANDAR", None, 255, PINK, p=prog(t, 0.4, 0.3))
    text3d(cv, "HAWA BAHAR", 700, 430, 76, INK, CYAN, p=prog(t, 1.9, 0.3))
    stamp3d(cv, "DOOBA!", W / 2, 1150, prog(t, db, 0.3), PINK, 100, -6)
    chip3d(cv, 540, 540, 330, 76, "TITANIC 1912", None, 255, INK, WHITE, p=prog(t, tt, 0.3))
    flash(cv, t, db, 0.15, WHITE, 90)


def sc_cta(cv, t, d, m):
    c0, c1, c2 = m.get("chips", [1.3, 3.3, 4.9])
    x0, y0, x1, y1 = 160.0, 700.0, 920.0, 1210.0
    lvl = 850.0
    text3d(cv, "GHAR PE", W / 2, 400, 96, INK, PINK, p=prog(t, 0.05, 0.35))
    text3d(cv, "TEST KARO!", W / 2, 510, 104, PINK, darken(PINK, 0.35), outline=INK, p=prog(t, 0.25, 0.35))
    bp = prog(t, c0, 0.5)
    fill = ease_in_out(prog(t, c1 + 0.6, c2 - c1 - 0.6))
    sink = ease_in_out(prog(t, c2 - 0.2, 0.8))
    rim = lvl - 40 + 70 * fill + 260 * sink - 300 * (1 - ease_out(bp)) + 4 * math.sin(t * 2.4)
    tank_back(cv, x0, y0, x1, y1)
    if bp > 0:
        bowl3d(cv, 540, rim, 300, 255, fill, t)
    tank_water(cv, x0, y0, x1, y1, lvl, t, 255, 5)
    tank_front(cv, x0, y0, x1, y1)
    if bp > 0:
        chip3d(cv, 820, 640, 300, 84, "KATORI", "steel", 255, STEEL, INK, p=bp)
    chip3d(cv, 280, 640, 280, 84, "TAIREGI", None, 255, LIME, INK, p=prog(t, c1, 0.3) * (1 - prog(t, c2, 0.2)))
    if c1 + 0.4 < t < c2 + 0.2:
        neon_line(cv, 600, 600, 560, rim - 10, CYAN, 230, 10)
    if t > c2 - 0.1:
        stamp3d(cv, "DOOBEGI!", W / 2, 1150, prog(t, c2, 0.3), PINK, 96, -6)


def sc_loop(cv, t, d, m):
    lh = m.get("loha", 1.8)
    bob = 6 * math.sin(t * 2.2)

    def objs():
        ship3d(cv, 640, LEVEL0 - 40 + bob, 0.78, 255)
    scene_tank(cv, t, 255, LEVEL0, objs)
    lp = prog(t, lh, 0.35)
    text3d(cv, "LOHA TOH", W / 2, 400, 96, INK, PINK, p=lp)
    text3d(cv, "DOOBTA HAI?", W / 2, 510, 104, PINK, darken(PINK, 0.35), outline=INK, p=prog(t, lh + 0.2, 0.35))


SCENES = {"hook": sc_hook, "push": sc_push, "archimedes": sc_archimedes, "nail": sc_nail, "hollow": sc_hollow,
          "balance": sc_balance, "average": sc_average, "flood": sc_flood, "cta": sc_cta, "loop": sc_loop}


# ------------------------------------------------------------------ captions (light theme)
CAPF = skia.Font(POP_B, 66)
CAP_Y = 1370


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
                cv.drawRRect(rr, paint(PINK, a * 0.6, blur=16))
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 12, y - 51, x + ww + 12, y + 25), 16, 16), paint(darken(PINK, 0.45), a))
                cv.drawRRect(rr, paint(PINK, a, shader=linear(0, y - 58, 0, y + 18, [lighten(PINK, 0.25), PINK], [0, 1])))
                cv.drawString(wd["w"], x, y, CAPF, paint(WHITE, a))
            else:
                cv.drawString(wd["w"], x + 2, y + 5, CAPF, paint((120, 80, 60), a * 0.35, blur=6))
                cv.drawString(wd["w"], x, y, CAPF, paint(WHITE, a, stroke=14))
                cv.drawString(wd["w"], x, y, CAPF, paint((210, 20, 110) if hot else INK, a))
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
    draw_bg(cv, T)

    def run(sc, tt, dd, alpha):
        cv.saveLayerAlpha(None, int(255 * alpha))
        SCENES[sc["id"]](cv, tt, dd, sc.get("marks", {}))
        cv.restore()

    if i > 0 and lt < XF:
        pv = scenes[i - 1]
        pd = pv["end"] - pv["start"]
        x = lt / XF
        run(pv, pd + lt, pd, 1 - x)
        run(s, lt, d, x)
    else:
        run(s, lt, d, 1.0)
    wordmark(cv, 240.0)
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
        cv.clear(skia.ColorWHITE)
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
            for frac in (0.4, 0.92):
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
