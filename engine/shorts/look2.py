"""Look 2 (approved 29 Nov 2026): one colour per step, eyebrow + two-tone headline + one card, isometric scene.
Instagram safe area: text only between y=250 and y=1560; lower-right (x>940, y>980) kept clear for the like/share icons."""
import math
from base import *

SAFE_TOP, SAFE_BOT, SAFE_RIGHT = 250, 1560, 940
C_BLUE, C_VIOLET, C_GREEN, C_RED, C_AMBER, C_TEAL, C_ORANGE = '#60A5FA', '#C084FC', '#34D399', '#F87171', '#FBBF24', '#2DD4BF', '#FB923C'

def hx(h, a=1.0):
    h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), max(0, min(255, int(255 * a))))

_DOTS = None
def dots():
    global _DOTS
    if _DOTS is None:
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(hx('#000000', 0))
        for gx in range(30, W, 44):
            for gy in range(30, H, 44): c.drawCircle(gx, gy, 1.6, P('#FFFFFF', .05))
        _DOTS = s.makeImageSnapshot()
    return _DOTS

def glow_bg(c, acc, k=1.0, t=0.0):
    for (x, y, r, a) in ((540 + 40 * math.sin(t * .4), 380, 900, .55), (540, 1250 + 40 * math.cos(t * .3), 720, .18)):
        p = skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [hx(acc, a * k), hx(acc, 0)]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)

def background2(c, t, secs):
    c.drawRect(skia.Rect.MakeWH(W, H), P('#070B16'))
    cur = max([s for s in secs if t >= s['t0'] - .25] or [secs[0]], key=lambda s: s['t0'])
    prev = [s for s in secs if s['t0'] < cur['t0']]
    k = eio(prog(t, cur['t0'] - .25, cur['t0'] + .25))
    if prev and k < 1: glow_bg(c, prev[-1]['acc'], 1 - k, t)
    glow_bg(c, cur['acc'], k if prev else 1, t)
    c.drawImage(dots(), 0, 0)

def eyebrow(c, s, col, a, y=300):
    if a <= 0: return
    f = F(MONO_B, 30); sp = 7
    w = sum(f.measureText(ch) + sp for ch in s) + 30
    x = W / 2 - w / 2
    c.drawCircle(x + 6, y - 10, 7, P(col, a)); x += 30
    for ch in s: text(c, ch, x, y, f, col, a); x += f.measureText(ch) + sp

def headline(c, parts, a, k, y=410, size=86):
    if a <= 0: return
    f = F(INTER_BLK, size); w = sum(f.measureText(s) for s, _ in parts)
    while w > 900: size -= 2; f = F(INTER_BLK, size); w = sum(f.measureText(s) for s, _ in parts)
    x = W / 2 - w / 2
    c.save(); c.translate(0, 30 * (1 - k))
    for s, col in parts: x += text(c, s, x, y, f, col, a, glow=12 if col != TXT else 0)
    c.restore()

def card(c, t, cd, col, a, t0, top=470):
    """cd = dict(label, title, lines=[(text, colour, appear_t)], h)"""
    if a <= 0 or not cd: return
    h = cd.get('h', 250); l, r = 90, 990
    k = eback(prog(t, t0 + .1, t0 + .45))
    c.save(); c.translate(0, 40 * (1 - k))
    rrect(c, l - 6, top - 6, r + 6, top + h + 6, 34, P(col, .35 * a, blur=22))
    rrect(c, l, top, r, top + h, 30, P('#0B1020', .96 * a)); rrect(c, l, top, r, top + h, 30, P(col, .9 * a, stroke=3))
    text(c, cd['label'], l + 44, top + 62, F(MONO_B, 28), col, a)
    text(c, cd['title'], l + 44, top + 132, F(cd.get('title_font', INTER_BLK), cd.get('title_size', 56)), cd.get('title_col', TXT), a)
    for i, ln in enumerate(cd.get('lines', [])):
        s, lc, at = ln
        la = a * eout(prog(t, at, at + .3))
        text(c, s, l + 44, top + 192 + i * 46, F(MONO_B, 31), lc, la)
    c.restore()

def section_text(c, t, secs):
    for i, s in enumerate(secs):
        t1 = secs[i + 1]['t0'] if i + 1 < len(secs) else s.get('t1', 1e9)
        if not (s['t0'] - .05 <= t < t1 + .05): continue
        a = eout(prog(t, s['t0'], s['t0'] + .3)) * (1 - prog(t, t1 - .2, t1))
        k = eback(prog(t, s['t0'], s['t0'] + .4))
        eyebrow(c, s['eyebrow'], s['acc'], a)
        headline(c, s['head'], a, k)
        card(c, t, s.get('card'), s['acc'], a, s['t0'])

# ---------------- isometric helpers ----------------
def iso(x, y, z, ox, oy):
    return ox + (x - y) * .866, oy + (x + y) * .5 - z

def poly(c, pts, paint):
    pth = skia.Path(); pth.moveTo(*pts[0]); [pth.lineTo(*p) for p in pts[1:]]; pth.close(); c.drawPath(pth, paint)

def block(c, x, y, z, w, d, h, cols, ox, oy, a=1.0, outline=None, label=None, lcol=INK, lsize=34):
    top, left, right = cols
    Q = lambda X, Y, Z: iso(X, Y, Z, ox, oy)
    faces = [([Q(x, y, z + h), Q(x + w, y, z + h), Q(x + w, y + d, z + h), Q(x, y + d, z + h)], top),
             ([Q(x, y + d, z), Q(x + w, y + d, z), Q(x + w, y + d, z + h), Q(x, y + d, z + h)], left),
             ([Q(x + w, y, z), Q(x + w, y + d, z), Q(x + w, y + d, z + h), Q(x + w, y, z + h)], right)]
    for pts, col in faces:
        poly(c, pts, P(col, a))
        if outline: poly(c, pts, P(outline, a, stroke=2))
    if label:
        cx, cy = Q(x + w / 2, y + d / 2, z + h)
        text(c, label, cx, cy + lsize * .35, F(MONO_B, lsize), lcol, a, 'c')

def floor(c, x, y, w, d, col, a, ox, oy, label=None, fill=.10):
    pts = [iso(x, y, 0, ox, oy), iso(x + w, y, 0, ox, oy), iso(x + w, y + d, 0, ox, oy), iso(x, y + d, 0, ox, oy)]
    poly(c, pts, P(col, fill * a)); poly(c, pts, P(col, .8 * a, stroke=3))
    if label:
        lx, ly = iso(x, y + d, 0, ox, oy)
        text(c, label, lx, ly + 50, F(MONO_B, 30), col, a, 'c')

def shade(h, f):
    h = h.lstrip('#'); r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return '#%02X%02X%02X' % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

def cube_cols(col):
    return (shade(col, 1.25), shade(col, .75), shade(col, .95))

def end_card2(c, t, e0, rows, line1, follow_t):
    k = eio(prog(t, e0, e0 + .5))
    if k <= 0: return
    c.drawRect(skia.Rect.MakeWH(W, H), P('#070B16', .9 * k))
    eyebrow(c, 'THE RULE', C_AMBER, eout(prog(t, e0, e0 + .4)), y=420)
    for i, (key, kcol, desc, at) in enumerate(rows):
        y = 600 + i * 190
        kk = eback(prog(t, at, at + .45)); a = eout(prog(t, at, at + .3))
        c.save(); c.translate(-80 * (1 - kk), 0)
        rrect(c, 90, y - 74, 990, y + 62, 30, P(kcol, .12 * a)); rrect(c, 90, y - 74, 990, y + 62, 30, P(kcol, .85 * a, stroke=3))
        text(c, key, 130, y + 16, F(INTER_BLK, 50), kcol, a, glow=8)
        text(c, desc, 950, y + 14, F(INTER_B, 36), TXT, a, 'r'); c.restore()
    if line1:
        text(c, line1[0], W / 2, 600 + len(rows) * 190 + 20, F(INTER_BLK, 46), line1[2] if len(line1) > 2 else TXT, eout(prog(t, line1[1], line1[1] + .4)), 'c')
    a3 = eout(prog(t, follow_t, follow_t + .4))
    text(c, 'Save this for your next interview', W / 2, 1400, F(INTER_SB, 36), MUTED, a3, 'c')
    text(c, 'Follow for more Java in 60s', W / 2, 1460, F(INTER_B, 40), POOL, a3, 'c')

def overlay2(c, real, dur):
    c.drawRect(skia.Rect.MakeWH(W, H), VIG)
    fa = max(1 - prog(real, 0, .25), prog(real, dur - .6, dur))
    if fa > 0: c.drawRect(skia.Rect.MakeWH(W, H), P('#000000', fa))

def make_frame2(draw, dur):
    surf = skia.Surface(W, H)
    def frame(u):
        c = surf.getCanvas(); c.clear(hx('#000000')); draw(c, u); overlay2(c, u, dur)
        return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    return frame
