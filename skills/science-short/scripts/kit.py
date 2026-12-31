"""Shared drawing kit: fonts, colour/paint, easing, timing helpers. Templates import it as R."""
import os
import skia

_FONT_DIRS = ["/usr/share/fonts/truetype/google-fonts", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")]


def _font(name):
    for d in _FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return skia.Typeface.MakeFromFile(p)
    raise SystemExit(f"Font {name} not found: install Poppins (pip download or Google Fonts) into one of {_FONT_DIRS}")


POP_B = _font("Poppins-Bold.ttf")
POP_M = _font("Poppins-Medium.ttf")
WHITE = (244, 246, 252)


def col(c, a=255):
    return skia.ColorSetARGB(int(max(0, min(255, a))), *c)


def paint(c=WHITE, a=255, stroke=None, cap=True, blur=None, shader=None):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur and blur > 0.05:
        mf = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)
        if mf is not None:
            p.setMaskFilter(mf)
    if shader is not None:
        p.setShader(shader)
        p.setAlphaf(a / 255)
    return p


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 3 * x * x - 2 * x * x * x


def ease_back(x, s=1.7):
    x = clamp(x)
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def bounce(x):
    x = clamp(x)
    n, d = 7.5625, 2.75
    if x < 1 / d:
        return n * x * x
    if x < 2 / d:
        x -= 1.5 / d
        return n * x * x + 0.75
    if x < 2.5 / d:
        x -= 2.25 / d
        return n * x * x + 0.9375
    x -= 2.625 / d
    return n * x * x + 0.984375


def prog(t, start, dur):
    return clamp((t - start) / dur)


def text_center(cv, s, x, y, font, p):
    w = font.measureText(s)
    cv.drawString(s, x - w / 2, y, font, p)
    return w
