"""Landscape (16:9) base for Java.in60sec long-form videos.

New file: the reel modules (anim.py, hm.py, al.py) and their 1080x1920 frame are untouched.
A long-form chapter module does `from wide import *`, sets DUR / T / SFX / CAPS / WARP,
defines draw_stage(c, t) and calls finish(). render.py, sound.py and make_episode.sh then
work on it exactly as they do on a reel module (they only read W, H, FPS, DUR, SFX, BEAT,
frame() and to_audio()).

Layout on the 1920x1080 frame (title-safe margin 96 px left/right, 54 px top/bottom):
  header   y  54-118   pill "JAVA IN 60s · DEEP DIVE" left, chapter label right
  code     x  96-900,  y 150-610   editor panel (left column)
  console  x  96-900,  y 640-900   Run console (left column)
  stage    x 960-1824, y 150-900   diagram / animation (right column)
  caption  centred,    y 950-1026  dark pill, one line
Same Ep 1-3 palette, fonts and motion language as the reels.
"""
import math, os
import numpy as np
import skia

W, H, FPS = 1920, 1080, 30
DUR = 30.0
BEAT = (0.0, 0.0)          # soft pulse range for sound.py; (0, 0) = no pulse
SAFE_X, SAFE_Y = 96, 54

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts') + '/'
MONO_B = skia.Typeface.MakeFromFile(FD + 'jetbrains-mono-latin-700-normal.woff')
MONO_R = skia.Typeface.MakeFromFile(FD + 'jetbrains-mono-latin-400-normal.woff')
INTER_BLK = skia.Typeface.MakeFromFile(FD + 'Inter-Black.otf')
INTER_B = skia.Typeface.MakeFromFile(FD + 'Inter-Bold.otf')
INTER_SB = skia.Typeface.MakeFromFile(FD + 'Inter-SemiBold.otf')

def F(tf, size):
    f = skia.Font(tf, size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f

def hexc(h, a=1.0):
    h = h.lstrip('#'); r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.ColorSetARGB(int(max(0, min(1, a)) * 255), r, g, b)

# ---------- palette (same as the reels) ----------
BG1, BG2 = '#070B16', '#101A33'
STACK, POOL, HEAP = '#FFB547', '#2DD4BF', '#A78BFA'
TRUEC, FALSEC = '#4ADE80', '#F87171'
TXT, MUTED, PANEL = '#E8ECF4', '#6B7894', '#0D1426'
BLUE = '#60A5FA'
KW, KW2, STR, OP, PUN, ID, FN, NUM = '#7DD3FC', '#F472B6', '#A5E075', '#89DDFF', '#94A3B8', '#E8ECF4', '#FCD34D', '#FFB547'

# ---------- easing ----------
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eio(x): x = cl(x); return 4*x*x*x if x < .5 else 1 - (-2*x + 2)**3 / 2
def eout(x): x = cl(x); return 1 - (1 - x)**3
def eback(x, s=1.9): x = cl(x); x -= 1; return x*x*((s+1)*x + s) + 1
def lerp(a, b, x): return a + (b - a) * x
def fade(t, a, b, fi=0.35, fo=0.35): return min(prog(t, a, a + fi), 1 - prog(t, b - fo, b))

# ---------- drawing helpers ----------
def P(color, a=1.0, stroke=0, blur=0):
    p = skia.Paint(AntiAlias=True, Color=hexc(color, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

def rrect(c, l, t, r, b, rad, paint): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rad, rad), paint)

def text(c, s, x, y, font, color, a=1.0, align='l', glow=0):
    w = font.measureText(s)
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    if glow: c.drawString(s, x, y, font, P(color, a * 0.7, blur=glow))
    c.drawString(s, x, y, font, P(color, a))
    return w

def rich(c, parts, x, y, font, a=1.0, align='l', glow=0):
    """parts = [(text, colour), ...] on one line."""
    w = sum(font.measureText(s) for s, _ in parts)
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    for s, col in parts: x += text(c, s, x, y, font, col, a, glow=glow)
    return w

def tokens_draw(c, toks, n, x, y, font, a=1.0):
    for s, col in toks:
        if n <= 0: break
        part = s[:n]; n -= len(s)
        x += text(c, part, x, y, font, col, a)
    return x

def toks_len(toks): return sum(len(s) for s, _ in toks)

def arrow(c, p0, p1, color, p, a=1.0, w=5, bend=0.0):
    """Arrow drawn on from p0 to p1 (p = 0..1), optional sideways bend."""
    if p <= 0: return
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    nx, ny = -(p1[1] - p0[1]), (p1[0] - p0[0])
    cx, cy = mx + nx * bend, my + ny * bend
    pts = [((1-u)**2*p0[0] + 2*(1-u)*u*cx + u*u*p1[0], (1-u)**2*p0[1] + 2*(1-u)*u*cy + u*u*p1[1])
           for u in np.linspace(0, p, 40)]
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    c.drawPath(path, P(color, a, stroke=w))
    if p > 0.92:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0); s = 16 + w
        head = skia.Path(); head.moveTo(x1, y1)
        head.lineTo(x1 - s * math.cos(ang - 0.45), y1 - s * math.sin(ang - 0.45))
        head.lineTo(x1 - s * math.cos(ang + 0.45), y1 - s * math.sin(ang + 0.45)); head.close()
        c.drawPath(head, P(color, a))

def glowblob(c, x, y, r, col, a):
    c.drawCircle(x, y, r, skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [hexc(col, a), hexc(col, 0)])))

def pill(c, s, x, y, font, fg, bg, a=1.0, align='l', padx=22, h=52):
    w = font.measureText(s) + 2 * padx
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    rrect(c, x, y, x + w, y + h, h / 2, P(bg, a))
    text(c, s, x + padx, y + h * 0.68, font, fg, a)
    return w

# ---------- background ----------
def _make_bg():
    s = skia.Surface(W, H + 40); c = s.getCanvas()
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, H)], [hexc(BG1), hexc(BG2)]))
    c.drawRect(skia.Rect.MakeWH(W, H + 40), p)
    dp = P('#8AA0D0', 0.10)
    for gy in range(0, H + 40, 40):
        for gx in range(20, W, 40): c.drawCircle(gx, gy, 1.6, dp)
    return s.makeImageSnapshot()
BG = _make_bg()
VIG = skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.62,
                 [hexc('#000000', 0), hexc('#000000', 0.55)]))

def background(c, t):
    c.drawImage(BG, 0, -(t * 1.6) % 40)
    glowblob(c, 360 + 70 * math.sin(t * 0.3), 300, 620, POOL, 0.09)
    glowblob(c, 1560 + 60 * math.cos(t * 0.25), 820, 680, HEAP, 0.09)

# ---------- layout blocks ----------
CODE_R = (96, 150, 900, 610)
CONS_R = (96, 640, 900, 900)
STAGE_R = (960, 150, 1824, 900)
CODE_FONT = F(MONO_B, 34)
CODE_LH = 54

def header(c, chapter_label, a=1.0):
    w = pill(c, 'JAVA IN 60s', SAFE_X, SAFE_Y, F(INTER_BLK, 26), '#04201C', POOL, a)
    text(c, 'DEEP DIVE', SAFE_X + w + 18, SAFE_Y + 36, F(MONO_B, 24), MUTED, a)
    if chapter_label: text(c, chapter_label, W - SAFE_X, SAFE_Y + 36, F(MONO_B, 26), TXT, a * 0.85, 'r')

def panel(c, rect, a=1.0, title=None):
    l, t_, r, b = rect
    rrect(c, l, t_, r, b, 22, P('#000000', 0.35 * a, blur=24))
    rrect(c, l, t_, r, b, 22, P(PANEL, 0.92 * a))
    rrect(c, l, t_, r, b, 22, P('#2A3656', 0.9 * a, stroke=2))
    for i, col in enumerate(['#FF5F57', '#FEBC2E', '#28C840']):
        c.drawCircle(l + 34 + i * 28, t_ + 32, 8, P(col, a))
    if title: text(c, title, r - 28, t_ + 41, F(MONO_R, 22), MUTED, a, 'r')

def code_panel(c, t, lines, a=1.0, title='Main.java', focus=None):
    """lines = [(tokens, (type_start, type_end)), ...]; focus = index of a line to highlight."""
    if a <= 0: return
    panel(c, CODE_R, a, title)
    x0, y0 = CODE_R[0] + 92, CODE_R[1] + 110
    caret = None
    for i, (toks, (s, e)) in enumerate(lines):
        n = int(round(toks_len(toks) * prog(t, s, e)))
        if t < s: continue
        y = y0 + i * CODE_LH
        dim = 0.35 if (focus is not None and focus != i) else 1.0
        if focus == i:
            rrect(c, CODE_R[0] + 14, y - 40, CODE_R[2] - 14, y + 14, 10, P(STACK, 0.10 * a))
        text(c, str(i + 1), CODE_R[0] + 62, y, F(MONO_R, 26), MUTED, a * 0.7, 'r')
        xe = tokens_draw(c, toks, n, x0, y, CODE_FONT, a * dim)
        if s <= t < e + 0.6: caret = (xe, y)
    if caret and (t * 2.2) % 1 < 0.6:
        c.drawRect(skia.Rect.MakeLTRB(caret[0] + 2, caret[1] - 34, caret[0] + 6, caret[1] + 8), P(POOL, a))

def console_panel(c, t, rows, a=1.0, run_at=None):
    """rows = [(time, [(text, colour), ...]), ...] printed one by one."""
    if a <= 0: return
    panel(c, CONS_R, a, 'Run')
    if run_at is not None and t >= run_at:
        pr = eout(prog(t, run_at, run_at + 0.3))
        x, y = CONS_R[0] + 150, CONS_R[1] + 33          # play triangle (Inter/JetBrains subsets have no ▶)
        tri = skia.Path(); tri.moveTo(x, y - 9); tri.lineTo(x + 15, y); tri.lineTo(x, y + 9); tri.close()
        c.drawPath(tri, P(TRUEC, a * pr))
        text(c, 'java Main', x + 26, y + 8, F(MONO_R, 22), TRUEC, a * pr)
    y = CONS_R[1] + 98
    for tm, parts in rows:
        if t < tm: continue
        pa = eout(prog(t, tm, tm + 0.25))
        rich(c, parts, CONS_R[0] + 40 - 18 * (1 - pa), y, F(MONO_B, 31), a * pa)
        y += 48

def caption(c, t, caps):
    """caps = [(start, end, [(text, colour), ...]), ...]; one pill at the bottom."""
    for s, e, parts in caps:
        a = fade(t, s, e, 0.25, 0.25)
        if a <= 0: continue
        f = F(INTER_B, 40)
        w = sum(f.measureText(p) for p, _ in parts) + 64
        x = W / 2 - w / 2; y = 950
        rrect(c, x, y, x + w, y + 76, 38, P('#050912', 0.82 * a))
        rrect(c, x, y, x + w, y + 76, 38, P('#2A3656', 0.8 * a, stroke=2))
        rich(c, parts, W / 2, y + 52, f, a, 'c')

def buckets(c, x, y, n, cell=88, gap=10, a=1.0, hi=None, hi_col=STACK, label=True):
    """Row of n buckets starting at (x, y); hi = set of highlighted indexes. Returns centre x of each."""
    xs = []
    for i in range(n):
        l = x + i * (cell + gap); xs.append(l + cell / 2)
        on = hi is not None and i in hi
        rrect(c, l, y, l + cell, y + cell, 14, P(hi_col if on else '#1A2442', (0.35 if on else 0.9) * a))
        rrect(c, l, y, l + cell, y + cell, 14, P(hi_col if on else '#33406A', a, stroke=3 if on else 2))
        if label: text(c, str(i), l + cell / 2, y + cell + 36, F(MONO_R, 24), hi_col if on else MUTED, a, 'c')
    return xs

def key_chip(c, s, cx, cy, col, a=1.0, scale=1.0, font_size=40):
    if a <= 0: return
    f = F(MONO_B, font_size * scale)
    w = f.measureText(s) + 44 * scale; h = 74 * scale
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16 * scale, P(col, 0.16 * a))
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16 * scale, P(col, a, stroke=3))
    text(c, s, cx, cy + 14 * scale, f, col, a, 'c')

def chapter_card(c, t, num, title, sub=None, rng=(0, 3)):
    """Full-frame chapter opener, e.g. chapter_card(c, t, 2, 'From key to bucket', rng=(0, 2.6))."""
    a = fade(t, rng[0], rng[1], 0.3, 0.45)
    if a <= 0: return
    c.drawRect(skia.Rect.MakeWH(W, H), P(BG1, 0.86 * a))
    s = eback(prog(t, rng[0], rng[0] + 0.5))
    c.save(); c.translate(W / 2, H / 2 - 40); c.scale(lerp(0.85, 1, s), lerp(0.85, 1, s))
    text(c, f'{num:02d}', 0, -90, F(MONO_B, 120), STACK, a, 'c', glow=24)
    text(c, title, 0, 40, F(INTER_BLK, 96), TXT, a, 'c')
    if sub: text(c, sub, 0, 110, F(INTER_SB, 36), MUTED, a, 'c')
    c.restore()

def rule_card(c, t, lines, rng):
    """'THE RULE' card; lines = [[(text, colour), ...], ...]."""
    a = fade(t, rng[0], rng[1], 0.4, 0.5)
    if a <= 0: return
    c.drawRect(skia.Rect.MakeWH(W, H), P(BG1, 0.9 * a))
    rrect(c, 360, 170, 1560, 910, 32, P(PANEL, a)); rrect(c, 360, 170, 1560, 910, 32, P(STACK, 0.6 * a, stroke=3))
    text(c, 'THE RULE', W / 2, 270, F(INTER_BLK, 64), STACK, a, 'c', glow=14)
    for i, parts in enumerate(lines):
        la = a * eout(prog(t, rng[0] + 0.5 + 0.45 * i, rng[0] + 0.9 + 0.45 * i))
        rich(c, parts, W / 2, 390 + i * 100, F(INTER_B, 50), la, 'c')


# ---------- long-form helpers ----------
import json as _json
class Words:
    """Om's word timings for a chapter (from align_json.py), shifted by `lead` seconds.
    w('bucket', 2) = start of the 2nd 'bucket'; w('bucket', after=12) = first 'bucket' after 12 s."""
    def __init__(self, path, lead=0.0):
        here = os.path.dirname(os.path.abspath(__file__))
        self.ws = _json.load(open(os.path.join(here, path))); self.lead = lead
        self.end = self.ws[-1][2] + lead
    def __call__(self, word, n=1, after=0.0, end=False):
        k = 0
        for wd, a, b in self.ws:
            if wd == word and a + self.lead >= after:
                k += 1
                if k == n: return (b if end else a) + self.lead
        raise KeyError(f'{word} #{n} after {after}')

def check(c, x, y, s, col, a=1.0, w=6):
    p = skia.Path(); p.moveTo(x - s * 0.5, y); p.lineTo(x - s * 0.12, y + s * 0.38); p.lineTo(x + s * 0.55, y - s * 0.42)
    c.drawPath(p, P(col, a, stroke=w))

def cross(c, x, y, s, col, a=1.0, w=6):
    c.drawLine(x - s * 0.4, y - s * 0.4, x + s * 0.4, y + s * 0.4, P(col, a, stroke=w))
    c.drawLine(x + s * 0.4, y - s * 0.4, x - s * 0.4, y + s * 0.4, P(col, a, stroke=w))

def node_card(c, x, y, key, val, col, a=1.0, w=210, h=86, hash_txt=None, next_glow=0.0, dim=False):
    """HashMap.Node as a card: key : value, with a small 'next' slot on the right. (x, y) = top-left."""
    if a <= 0: return
    aa = a * (0.4 if dim else 1.0)
    rrect(c, x, y, x + w, y + h, 14, P(PANEL, aa)); rrect(c, x, y, x + w, y + h, 14, P(col, aa, stroke=3))
    text(c, key, x + 16, y + 38, F(MONO_B, 28), col, aa)
    text(c, '= ' + str(val), x + 16, y + 72, F(MONO_R, 24), TXT, aa)
    nx = x + w - 46
    rrect(c, nx, y + 14, nx + 32, y + h - 14, 8, P(STACK, (0.15 + 0.6 * next_glow) * aa))
    rrect(c, nx, y + 14, nx + 32, y + h - 14, 8, P(STACK, aa, stroke=2))
    if hash_txt: text(c, hash_txt, x + w / 2, y - 12, F(MONO_R, 20), MUTED, aa, 'c')

def bits_row(c, x, y, bits, col, a=1.0, cell=24, hi=None, hi_col=STACK, label=None):
    """Draw a binary string as small cells; hi = set of indexes (from the right, 0 = lowest bit)."""
    n = len(bits)
    for i, b in enumerate(bits):
        r = n - 1 - i; on = hi is not None and r in hi
        l = x + i * cell
        if on: rrect(c, l + 1, y - 26, l + cell - 1, y + 8, 5, P(hi_col, 0.25 * a))
        text(c, b, l + cell / 2, y, F(MONO_B, 24), hi_col if on else col, a * (1 if b == '1' else 0.55), 'c')
    if label: text(c, label, x - 16, y, F(MONO_R, 22), MUTED, a, 'r')

def eyebrow(c, s, x, y, col, a=1.0):
    text(c, s, x, y, F(MONO_B, 26), col, a)

# ---------- timing (same WARP scheme as the reels) ----------
WARP = [(0, 0), (1, 1)]
def set_warp(w):
    global WA, WU; WA = np.array([a for a, _ in w]); WU = np.array([u for _, u in w])
set_warp(WARP)
def to_audio(t): return float(np.interp(t, WA, WU))
def to_anim(u): return float(np.interp(u, WU, WA))

SURF = skia.Surface(W, H)
_DRAW = [None, None]
def finish(draw_stage, dur, warp=None, chapter_label='', caps=()):
    """Call at the end of a chapter module with the chapter's DUR. Builds frame(u) around draw_stage(c, t)."""
    global DUR
    DUR = dur
    set_warp(warp or [(0, 0), (dur, dur)])   # identity until Om's word timings are aligned
    _DRAW[0], _DRAW[1] = draw_stage, (chapter_label, caps)

def frame(u):
    t = to_anim(u); label, caps = _DRAW[1]
    c = SURF.getCanvas(); c.clear(hexc('#000000'))
    background(c, t)
    header(c, label)
    _DRAW[0](c, t)
    caption(c, t, caps)
    c.drawPaint(VIG)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W * cl(u / DUR), 6), P(POOL, 0.9))
    fa = max(1 - prog(u, 0, 0.3), prog(u, DUR - 0.5, DUR))
    if fa > 0: c.drawRect(skia.Rect.MakeWH(W, H), P('#000000', fa))
    return SURF.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
