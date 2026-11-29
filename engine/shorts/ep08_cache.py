"""Ep8: Integer cache (127 == 127 but 128 != 128), Ep1-3 look. Times = Om's word times in eps/ep08/voice.mp3.
Real values: IntegerCache.java prints true/false; Identities.java: a=b=Integer@659e0bfd, c=Integer@2a139a55, d=Integer@15db9742.
Cache range from OpenJDK 21 Integer.valueOf: IntegerCache.low=-128 .. high=127 (256 objects)."""
import math
from base import *

DUR = 48.6
SFX = []
ADDR = {'a': '@659e0bfd', 'b': '@659e0bfd', 'c': '@2a139a55', 'd': '@15db9742'}

# hook lines
H1 = [('127', NUM), (' == ', OP), ('127', NUM)]
H2 = [('128', NUM), (' == ', OP), ('128', NUM)]
HR1, HR2 = (1.95, 4.95), (5.5, 8.35)
type_ev(SFX, HR1, txt(H1)); type_ev(SFX, HR2, txt(H2))

C1 = [('Integer', KW), (' a ', ID), ('=', OP), (' 127', NUM), (', b ', ID), ('=', OP), (' 127', NUM), (';', PUN)]
C2 = [('println', FN), ('(', PUN), ('a ', ID), ('==', OP), (' b', ID), (');', PUN), ('  // true', TRUEC)]
C3 = [('Integer', KW), (' c ', ID), ('=', OP), (' 128', NUM), (', d ', ID), ('=', OP), (' 128', NUM), (';', PUN)]
C4 = [('println', FN), ('(', PUN), ('c ', ID), ('==', OP), (' d', ID), (');', PUN), ('  // false', FALSEC)]
C4F = [('println', FN), ('(', PUN), ('c', ID), ('.equals', FN), ('(', PUN), ('d', ID), ('));', PUN), (' // true', TRUEC)]
CR = [(12.5, 13.2), (13.2, 13.8), (13.8, 14.5), (14.5, 15.1)]
CRF = (36.05, 37.7)
for toks, r in zip((C1, C2, C3, C4), CR): type_ev(SFX, r, txt(toks))
type_ev(SFX, CRF, txt(C4F))

CAPS = [
    (12.45, 16.7, [('Autoboxing', TXT), (' → ', MUTED), ('Integer.valueOf()', FN)]),
    (16.75, 21.05, [('valueOf caches ', TXT), ('-128 … 127', POOL)]),
    (21.1, 23.9, [('Inside the range → ', TXT), ('same object', TRUEC)]),
    (23.95, 27.05, [('Outside → a ', TXT), ('new Integer', HEAP), (' every time', TXT)]),
    (27.1, 31.8, [('a, b', POOL), (': 1 object   ', TXT), ('c, d', HEAP), (': 2 objects', TXT)]),
    (31.85, 35.2, [('==', STACK), (' compares ', TXT), ('references', STACK), (', not values', TXT)]),
    (35.25, 39.9, [('Fix: ', TXT), ('.equals()', TRUEC), (' compares values', TXT)]),
]
SFX += [(0.2, 'pop'), (8.7, 'pop2'), (9.54, 'ding'), (10.29, 'buzz'), (11.88, 'boom'), (12.2, 'whoosh'), (12.45, 'swell'),
        (13.16, 'whoosh'), (15.84, 'found'), (16.79, 'swell'), (19.08, 'tick'), (20.47, 'tick'), (20.8, 'buzz'),
        (22.08, 'whoosh'), (22.44, 'whoosh'), (22.93, 'ding'), (24.0, 'down'), (25.33, 'pop2'), (26.24, 'pop2'),
        (28.22, 'found'), (30.28, 'buzz'), (32.33, 'scan'), (33.23, 'ding'), (33.6, 'buzz'), (34.06, 'tick'),
        (35.37, 'whoosh'), (38.31, 'ding'), (39.42, 'ding'), (39.97, 'swell'), (40.29, 'pop'), (42.49, 'pop'), (43.3, 'pop2')]
SFX += [(17.0 + i * .045, 'key') for i in range(32)]
BEAT = (12.6, 39.6)

# geometry
VAR_R = (50, 590, 330, 1440)
CACHE_R = (360, 590, 1030, 1000)
HEAP_R = (360, 1030, 1030, 1440)
SLOT = {'a': 690, 'b': 830, 'c': 1150, 'd': 1290}
OBJ = {'a': (720, 925), 'c': (720, 1140), 'd': (720, 1300)}   # card centre x, top y
CW, CH = 400, 100
GX0, GY0, CS = 400, 676, 18   # cache grid 32x8 cells of 19px + 1px gap

def box(c, r, col, label, a):
    if a <= 0: return
    l, tp, rr, b = r
    rrect(c, l, tp, rr, b, 24, P('#0A1222', .88 * a)); rrect(c, l, tp, rr, b, 24, P(col, .55 * a, stroke=2))
    fw = F(INTER_BLK, 21).measureText(label) + 28
    rrect(c, l + 18, tp - 17, l + 18 + fw, tp + 17, 17, P('#0A0F1C', a)); rrect(c, l + 18, tp - 17, l + 18 + fw, tp + 17, 17, P(col, a, stroke=2))
    text(c, label, l + 32, tp + 8, F(INTER_BLK, 21), col, a)

def slot(c, name, y, col, a, k, glow=0):
    if a <= 0: return
    c.save(); c.translate(190, y); c.scale(k, k)
    if glow > 0: rrect(c, -126, -54, 126, 54, 20, P(col, .6 * glow * a, blur=14))
    rrect(c, -118, -46, 118, 46, 18, P('#0B1424', .96 * a)); rrect(c, -118, -46, 118, 46, 18, P(col, a, stroke=3))
    text(c, name, -70, 18, F(MONO_B, 48), TXT, a, 'c')
    c.drawLine(-30, -30, -30, 30, P(MUTED, .6 * a, stroke=2))
    text(c, ADDR[name], 45, 10, F(MONO_B, 22), col, a, 'c')
    c.restore()

def obj(c, key, val, col, a, k, glow=0, tag=None):
    if a <= 0 or k <= 0: return
    cx, top = OBJ[key]
    c.save(); c.translate(cx, top + CH / 2); c.scale(k, k)
    if glow > 0: rrect(c, -CW / 2 - 8, -CH / 2 - 8, CW / 2 + 8, CH / 2 + 8, 24, P(col, .7 * glow * a, blur=16))
    rrect(c, -CW / 2, -CH / 2, CW / 2, CH / 2, 20, P('#0D1730', .97 * a)); rrect(c, -CW / 2, -CH / 2, CW / 2, CH / 2, 20, P(col, a, stroke=3))
    text(c, 'Integer', -CW / 2 + 24, -8, F(INTER_SB, 24), MUTED, a)
    text(c, ADDR[key], -CW / 2 + 24, 30, F(MONO_B, 26), col, a)
    text(c, str(val), CW / 2 - 28, 22, F(MONO_B, 56), NUM, a, 'r')
    c.restore()
    if tag: badge(c, tag, cx + CW / 2 - 40, top - 4, col, k, 20)

def link(c, name, target, col, p, a=1.0):
    if p <= 0: return
    sx, sy = 308, SLOT[name]; cx, top = OBJ[target]; ex, ey = cx - CW / 2 - 6, top + CH / 2
    arrow(c, (sx, sy), (ex, ey), col, p, a, w=5)

def mark(c, x, y, ok, k):
    if k <= 0: return
    col = TRUEC if ok else FALSEC
    c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 0, 22, P(col))
    pth = skia.Path()
    if ok: pth.moveTo(-10, 0); pth.lineTo(-3, 8); pth.lineTo(11, -8)
    else: pth.moveTo(-8, -8); pth.lineTo(8, 8); pth.moveTo(8, -8); pth.lineTo(-8, 8)
    c.drawPath(pth, P(INK, 1, stroke=5)); c.restore()

def draw(c, t):
    background(c, t)
    # ===== HOOK =====
    ho = 1 - eio(prog(t, 12.15, 12.6))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 330, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        slam(c, 'BOTH TRUE?', W / 2, 500, 110, TXT, eback(prog(t, .2, .55)), ho, 14)
        fm = F(MONO_B, 96)
        for toks, rng, y, res, rt in ((H1, HR1, 790, True, 9.54), (H2, HR2, 1010, False, 10.29)):
            if t < rng[0] - .3: continue
            s_ = txt(toks); n = int(len(s_) * prog(t, *rng) + 1e-6)
            x0 = W / 2 - fm.measureText(s_) / 2 - 70
            text(c, 'Integer', x0, y - 100, F(INTER_SB, 30), MUTED, ho * eout(prog(t, rng[0] - .3, rng[0])))
            sh = 16 * math.sin((t - rt) * 50) * math.exp(-(t - rt) * 6) if (t > rt and not res) else 0
            x = tokens_draw(c, toks, n, x0 + sh, y, fm, ho)
            if n < len(s_) and int(t * 4) % 2 == 0: rrect(c, x + 4, y - 80, x + 12, y + 12, 2, P(TXT, ho))
            if t > rt:
                k = eback(prog(t, rt, rt + .3))
                col = TRUEC if res else FALSEC
                c.save(); c.translate(x0 + fm.measureText(s_) + 110, y - 34); c.scale(k, k)
                text(c, 'true' if res else 'false', 0, 16, F(MONO_B, 54), col, ho, 'c', glow=14); c.restore()
                if not res: c.drawRect(skia.Rect.MakeWH(W, H), P(FALSEC, .12 * math.exp(-(t - rt) * 4) * ho))
        if t > 8.7:
            k = eback(prog(t, 8.7, 9.0)) * 1.4
            c.save(); c.translate(W / 2, 1190); c.scale(k, k)
            rrect(c, -130, -44, 130, 44, 44, P(TRUEC, .2 * ho)); rrect(c, -130, -44, 130, 44, 44, P(TRUEC, ho, stroke=3))
            pth = skia.Path(); pth.moveTo(-70, -18); pth.lineTo(-40, 0); pth.lineTo(-70, 18); pth.close()
            c.drawPath(pth, P(TRUEC, ho)); text(c, 'Run', 20, 15, F(INTER_BLK, 42), TRUEC, ho, 'c'); c.restore()
        if t > 11.88: slam(c, 'WHY?', W / 2, 1520, 230, STACK, eback(prog(t, 11.88, 12.2), 2.6), ho)
        c.restore()
    if t < 12.4: return

    # ===== MAIN =====
    header(c, t, 12.4, 'Integer', KW, 'cache')
    code_panel(c, t, 12.42, [(C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C4, CR[3])], 232, 'IntegerCache.java', fs=29, lh=52,
               active=3 if t > CRF[0] - .2 else -1, swaps={3: (CRF[0], C4F, CRF)})

    # A: autoboxing (full width)
    aa = eout(prog(t, 12.48, 12.9)) * (1 - prog(t, 16.4, 16.8))
    if aa > 0:
        text(c, 'what you write', W / 2, 700, F(INTER_SB, 30), MUTED, aa, 'c')
        k = eback(prog(t, 12.48, 12.85))
        c.save(); c.translate(W / 2, 800); c.scale(k, k)
        text(c, 'Integer a = 127;', 0, 0, F(MONO_B, 58), TXT, aa, 'c'); c.restore()
        p_ = eio(prog(t, 13.16, 13.9))
        if p_ > 0:
            arrow(c, (W / 2, 850), (W / 2, 1000), STACK, p_, aa, w=6)
            text(c, 'autoboxing', W / 2 + 30, 940, F(INTER_B, 32), STACK, aa * p_)
        if t > 14.36:
            text(c, 'what Java runs', W / 2, 1060, F(INTER_SB, 30), MUTED, aa * eout(prog(t, 14.36, 14.7)), 'c')
            fm = F(MONO_B, 44); s1 = 'Integer a = '; s2 = 'Integer.valueOf(127)'; s3 = ';'
            n = int(len(s2) * prog(t, 15.0, 15.85) + 1e-6)
            w = fm.measureText(s1 + s2 + s3); x = W / 2 - w / 2
            x += text(c, s1, x, 1160, fm, TXT, aa)
            text(c, s2[:n], x, 1160, fm, FN, aa, glow=8 if n == len(s2) else 0)
            if n == len(s2): text(c, s3, x + fm.measureText(s2), 1160, fm, TXT, aa)
            if t > 15.84: badge(c, 'every Integer, every time', W / 2, 1290, FN, eback(prog(t, 15.84, 16.15)) * aa, 28)

    # boxes
    ba = eout(prog(t, 16.79, 17.2))
    box(c, CACHE_R, POOL, 'IntegerCache  ·  made once', ba)
    if t > 21.0: box(c, VAR_R, STACK, 'variables', eout(prog(t, 21.0, 21.4)))
    if t > 23.9: box(c, HEAP_R, HEAP, 'heap  ·  new objects', eout(prog(t, 23.9, 24.3)))

    # B: the cache grid (256 cells)
    if ba > 0:
        for i in range(256):
            k = eout(prog(t, 17.0 + (i // 8) * .045, 17.3 + (i // 8) * .045))
            if k <= 0: continue
            col_, row = i // 8, i % 8
            x = GX0 + col_ * (CS + 1); y = GY0 + row * (CS + 1)
            hi = (i == 255 and t > 20.47)
            rrect(c, x, y, x + CS - 2, y + CS - 2, 4, P(POOL if not hi else TRUEC, (.25 + .6 * hi) * ba * k))
        ka = eout(prog(t, 18.71, 19.1)); kb = eout(prog(t, 19.99, 20.4))
        text(c, '-128', GX0, GY0 + 8 * (CS + 1) + 34, F(MONO_B, 28), POOL, ba * ka)
        text(c, '127', GX0 + 32 * (CS + 1) - 2, GY0 + 8 * (CS + 1) + 34, F(MONO_B, 28), TRUEC, ba * kb, 'r')
        text(c, '256 Integers', W / 2 + 175, GY0 + 8 * (CS + 1) + 34, F(INTER_B, 26), MUTED, ba * kb, 'c')
        if 20.75 < t < 24.5:
            k = eback(prog(t, 20.75, 21.05)) * (1 - prog(t, 24.1, 24.5))
            text(c, '128 → not cached', 700, 960, F(MONO_B, 30), FALSEC, k, 'c', glow=6)

    # C: a, b -> same cached object
    if t > 21.14:
        cobj = eback(prog(t, 21.6, 22.0))
        oneglow = math.exp(-(t - 22.93) * 2) if t > 22.93 else 0
        if 27.12 < t < 31.8: oneglow = max(oneglow, .5 + .3 * math.sin(t * 6))
        obj(c, 'a', 127, TRUEC, 1, cobj, oneglow, 'cached' if t > 22.93 else None)
        slot(c, 'a', SLOT['a'], POOL, 1, eback(prog(t, 21.2, 21.55)), oneglow * .8)
        slot(c, 'b', SLOT['b'], POOL, 1, eback(prog(t, 21.5, 21.85)), oneglow * .8)
        link(c, 'a', 'a', POOL, eio(prog(t, 22.08, 22.5)))
        link(c, 'b', 'a', POOL, eio(prog(t, 22.44, 22.9)))
    # D: c, d -> two new objects
    if t > 23.98:
        twoglow = .5 + .3 * math.sin(t * 6) if 29.15 < t < 31.8 else 0
        slot(c, 'c', SLOT['c'], HEAP, 1, eback(prog(t, 24.0, 24.35)), twoglow)
        slot(c, 'd', SLOT['d'], HEAP, 1, eback(prog(t, 24.3, 24.65)), twoglow)
        obj(c, 'c', 128, HEAP, 1, eback(prog(t, 25.33, 25.7)), max(math.exp(-(t - 25.33) * 2) if t > 25.33 else 0, twoglow), 'new' if t > 25.33 else None)
        obj(c, 'd', 128, HEAP, 1, eback(prog(t, 26.24, 26.6)), max(math.exp(-(t - 26.24) * 2) if t > 26.24 else 0, twoglow), 'new' if t > 26.24 else None)
        link(c, 'c', 'c', HEAP, eio(prog(t, 25.4, 25.8)))
        link(c, 'd', 'd', HEAP, eio(prog(t, 26.3, 26.7)))
    # E: counts
    if t > 28.22:
        badge(c, '1 object', 470, 975, TRUEC, eback(prog(t, 28.22, 28.5)) * (1 - prog(t, 31.6, 31.9)), 24)
    if t > 30.28:
        badge(c, '2 objects', 870, 1460, HEAP, eback(prog(t, 30.28, 30.56)) * (1 - prog(t, 31.6, 31.9)), 24)

    # F/G: comparisons
    if t > 31.87:
        ca = eout(prog(t, 31.87, 32.2))
        rrect(c, 50, 1490, 1030, 1760, 24, P('#0A1222', .92 * ca)); rrect(c, 50, 1490, 1030, 1760, 24, P(STACK, .5 * ca, stroke=2))
        fm = F(MONO_B, 30)
        rows = [('a == b', '@659e0bfd == @659e0bfd', True, 32.75, 33.23), ('c == d', '@2a139a55 == @15db9742', False, 33.23, 33.6)]
        if t > 36.4: rows[1] = ('c.equals(d)', '128  vs  128', True, 36.4, 38.31)
        for j, (expr, how, ok, a0, r0) in enumerate(rows):
            y = 1570 + j * 110
            k = eout(prog(t, a0, a0 + .3)) * ca
            text(c, expr, 90, y, fm, STACK if '==' in expr else TRUEC, k)
            text(c, how, 600, y, F(MONO_B, 27), MUTED if not ok else TXT, k * eout(prog(t, a0 + .2, a0 + .5)), 'c')
            mark(c, 970, y - 10, ok, eback(prog(t, r0, r0 + .3)))
        if 34.06 < t < 36.3:
            text(c, 'values never checked', 600, 1530, F(INTER_SB, 24), FALSEC, eout(prog(t, 34.06, 34.4)) * (1 - prog(t, 36.0, 36.3)), 'c')
        if t > 39.14:
            badge(c, 'both true', 540, 1530, TRUEC, eback(prog(t, 39.14, 39.4)), 24)

    captions(c, t, CAPS)
    end_card(c, t, 39.97, [('==', STACK, 'same object?', 40.29), ('.equals()', TRUEC, 'same value?', 42.49)],
             ('Compare Integers with .equals()', 43.3), None, None, 44.3)

frame = make_frame(draw, DUR)
