"""Ep7: ConcurrentHashMap vs synchronizedMap, Ep1-3 look. Times = Om's word times in eps/ep07/voice.mp3.
Real numbers (VerifyLocks.java, JDK 21, bucket 11 held 600 ms): synchronizedMap put("olive") into free bucket 5 waited 601 ms,
CHM 0 ms. Keys: fig/olive -> bucket 5, grape/tomato/tulip -> bucket 11."""
import math
from base import *

DUR = 38.6
SFX = []
TCOL = {'T1': POOL, 'T2': STACK, 'T3': HEAP}
TKEY = {'T1': 'olive', 'T2': 'tomato', 'T3': 'tulip'}
HOME = {'T1': 230, 'T2': 540, 'T3': 850}
CHIP_Y = 1580

# grid
TS, TG = 170, 18
GX0, GY0 = (W - (4 * TS + 3 * TG)) / 2, 600
def tile_c(i): return GX0 + (i % 4) * (TS + TG) + TS / 2, GY0 + (i // 4) * (TS + TG) + TS / 2
GRID_R = (GX0 - 30, GY0 - 30, GX0 + 4 * TS + 3 * TG + 30, GY0 + 4 * TS + 3 * TG + 30)
BAR_Y = 1462

L1 = [('Map', KW), ('<', PUN), ('String', KW), (', ', PUN), ('Integer', KW), ('> ', PUN), ('map', ID), (' =', OP)]
L2A = [('  Collections', KW), ('.', PUN), ('synchronizedMap', FN), ('(', PUN), ('new', KW2), (' HashMap', KW), ('<>());', PUN)]
L2B = [('  new', KW2), (' ConcurrentHashMap', KW), ('<>();', PUN)]
R1, R2A, R2B = (3.75, 4.3), (4.35, 5.5), (16.0, 17.1)
type_ev(SFX, R1, txt(L1)); type_ev(SFX, R2A, txt(L2A)); type_ev(SFX, R2B, txt(L2B))

PB = 15.84  # phase B start ("Now")
CAPS = [
    (3.65, 7.55, [('synchronizedMap', FN), (' = ', TXT), ('ONE lock', FALSEC), (' for the whole map', TXT)]),
    (7.6, 9.8, [('T2', STACK), (' is writing to ', TXT), ('bucket 11', STACK)]),
    (9.85, 12.2, [('T1', POOL), (' and ', TXT), ('T3', HEAP), (' just ', TXT), ('wait', FALSEC)]),
    (12.25, 14.45, [('Even ', TXT), ('T1', POOL), (' — its bucket is ', TXT), ('free', TRUEC)]),
    (14.5, 15.8, [('One thread ', TXT), ('at a time', FALSEC)]),
    (15.84, 19.85, [('ConcurrentHashMap', TRUEC), (' = a lock ', TXT), ('per bucket', TRUEC)]),
    (19.9, 22.7, [('T1', POOL), (' + ', TXT), ('T2', STACK), (' write at the ', TXT), ('same time', TRUEC)]),
    (22.75, 27.4, [('Same bucket? Only ', TXT), ('T3', HEAP), (' waits', FALSEC)]),
    (27.45, 30.95, [('get()', TRUEC), (' never takes a lock', TXT)]),
]
SFX += [(0.05, 'pop'), (0.3, 'pop'), (0.55, 'pop'), (1.45, 'pop2'), (2.6, 'boom'), (3.3, 'whoosh'), (3.6, 'swell'),
        (6.22, 'boom'), (6.68, 'tick'), (7.7, 'whoosh'), (8.5, 'pop2'), (9.19, 'found'),
        (10.05, 'whoosh'), (10.4, 'buzz'), (10.85, 'whoosh'), (11.2, 'buzz'), (11.69, 'tick'),
        (12.65, 'whoosh'), (13.25, 'buzz'), (13.94, 'ding'), (14.54, 'blip'), (14.91, 'blip'), (15.12, 'blip'),
        (15.84, 'swell'), (16.36, 'whoosh'), (19.95, 'whoosh'), (20.9, 'pop2'), (20.95, 'pop2'), (21.32, 'ding'),
        (22.8, 'whoosh'), (23.65, 'buzz'), (25.11, 'tick'), (26.36, 'scan'), (27.6, 'whoosh'), (28.3, 'found'),
        (28.89, 'ding'), (30.04, 'tick'), (31.03, 'swell'), (31.3, 'pop'), (32.8, 'pop'), (33.4, 'pop')]
SFX += [(17.75 + i * .05, 'key') for i in range(16)]
BEAT = (3.8, 30.9)

def chip(c, name, x, y, s=1.0, a=1.0, glow=0.0, sub=None, col=None):
    if a <= .01 or s <= 0: return
    col = col or TCOL[name]
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: rrect(c, -118, -52, 118, 52, 26, P(col, .6 * glow * a, blur=16))
    rrect(c, -110, -46, 110, 46, 24, P('#0B1424', .96 * a)); rrect(c, -110, -46, 110, 46, 24, P(col, .2 * a))
    rrect(c, -110, -46, 110, 46, 24, P(col, a, stroke=3))
    text(c, name, 0, 18, F(INTER_BLK, 50), col, a, 'c', glow=6)
    c.restore()
    if sub: text(c, sub, x, y + 46 * s + 34, F(MONO_B, 24), MUTED, a, 'c')

def shake(t, t0, amp=14):
    return amp * math.sin((t - t0) * 55) * math.exp(-(t - t0) * 7) if t > t0 else 0

def chip_pos(name, t):
    """returns x, y, scale for each thread in the main layout"""
    x, y, s = HOME[name], CHIP_Y, 1.0
    if t < PB:
        if name == 'T2':
            k = eio(prog(t, 7.7, 8.5)); cx, cy = tile_c(11)
            x, y, s = lerp(x, cx, k), lerp(y, cy + 40, k), lerp(1, .55, k)
        else:
            t0 = 10.05 if name == 'T1' else 10.85
            up = eout(prog(t, t0, t0 + .3)); back = eio(prog(t, t0 + .3, t0 + .6))
            y = CHIP_Y - 120 * up + 70 * back; x += shake(t, t0 + .3)
            if name == 'T1': x += shake(t, 13.25, 10)
        if t > 15.3:  # reset for phase B
            k = eio(prog(t, 15.5, 16.2)); x, y, s = lerp(x, HOME[name], k), lerp(y, CHIP_Y, k), lerp(s, 1, k)
    else:
        if name in ('T1', 'T2'):
            k = eio(prog(t, 19.95, 20.85)); cx, cy = tile_c(5 if name == 'T1' else 11)
            x, y, s = lerp(x, cx, k), lerp(y, cy + 40, k), lerp(1, .55, k)
        else:
            k = eio(prog(t, 22.8, 23.6)); cx, _ = tile_c(11)
            x, y = lerp(x, cx, k), lerp(y, 1450, k); x += shake(t, 23.65, 10)
    return x, y, s

def grid(c, t, a):
    l, tp, r, b = GRID_R
    phaseA = t < PB
    lockA = eback(prog(t, 6.22, 6.6)) * (1 - eio(prog(t, 15.9, 16.5)))
    whole = math.exp(-max(0, t - 6.68) * 2.5) if t > 6.68 else 0
    framecol = FALSEC if (phaseA and lockA > .5) else (TRUEC if t > 17.7 else '#33416A')
    rrect(c, l, tp, r, b, 30, P('#0A1222', .9 * a))
    rrect(c, l, tp, r, b, 30, P(framecol, (.55 + .45 * whole) * a, stroke=3 + 4 * whole))
    if whole > 0: rrect(c, l, tp, r, b, 30, P(FALSEC, .35 * whole * a, blur=24))
    text(c, 'map  ·  16 buckets', l + 4, b + 44, F(MONO_B, 26), MUTED, a)
    for i in range(16):
        k = eout(prog(t, 3.8 + i * .04, 4.2 + i * .04))
        if k <= 0: continue
        cx, cy = tile_c(i); x0, y0 = cx - TS / 2, cy - TS / 2
        fill, outline, glow = '#FFFFFF', '#2A3654', 0.0
        fa = .04
        if phaseA:
            if i == 11 and t > 8.5: fill, outline, fa, glow = STACK, STACK, .22, math.exp(-(t - 8.5) * 2)
            if i == 5 and t > 13.9: fill, outline, fa, glow = TRUEC, TRUEC, .2, math.exp(-(t - 13.94) * 2)
        else:
            if i == 5 and t > 20.85: fill, outline, fa, glow = POOL, POOL, .22, math.exp(-(t - 20.85) * 2)
            if i == 11 and t > 20.85: fill, outline, fa, glow = STACK, STACK, .22, math.exp(-(t - 20.85) * 2)
            fr = prog(t, 25.99, 26.4) * (1 - prog(t, 27.2, 27.5))
            if fr > 0 and i != 11 and i != 5: fill, outline, fa = TRUEC, TRUEC, .04 + .14 * fr
            if fr > 0 and i == 11: glow = max(glow, .7 * fr); outline = FALSEC
        aa = a * k
        if glow > 0: rrect(c, x0 - 6, y0 - 6, x0 + TS + 6, y0 + TS + 6, 20, P(outline, .6 * glow * aa, blur=14))
        rrect(c, x0, y0, x0 + TS, y0 + TS, 18, P(fill, fa * aa)); rrect(c, x0, y0, x0 + TS, y0 + TS, 18, P(outline, .9 * aa, stroke=2.5))
        occ = (i == 11 and (8.45 < t < 15.6 or t > 20.8)) or (i == 5 and t > 20.8)
        if occ: text(c, str(i), x0 + 16, y0 + 38, F(MONO_B, 30), TXT, aa)
        else: text(c, str(i), cx, cy + 18 if not (i == 5 and 13.9 < t < PB) else cy - 4, F(MONO_B, 50), TXT if outline != '#2A3654' else MUTED, aa, 'c')
        # phase B: one padlock per bucket
        if not phaseA:
            pk = eback(prog(t, 17.75 + i * .05, 18.15 + i * .05))
            closed = 0.0; lc = '#3B4A6B'; lab = None
            if i == 5 and t > 20.85: closed, lc = eout(prog(t, 20.85, 21.0)) * (1 - eout(prog(t, 24.2, 24.4))), POOL
            if i == 11 and t > 20.9: closed, lc = eout(prog(t, 20.9, 21.05)), STACK
            padlock(c, x0 + TS - 24, y0 + 28, 36 * pk, lc, closed, aa)
    # big single lock (phase A)
    if lockA > 0:
        cx = (l + r) / 2; drop = lerp(-260, tp, eout(prog(t, 6.22, 6.5)))
        own = 'T2' if t > 8.5 else None
        padlock(c, cx, drop, 118 * lockA, FALSEC, 1.0, a, glow=.6 + .4 * whole, label=own, label_col=INK)
        if t > 6.4: badge(c, 'ONE LOCK', cx + 190, drop + 4, FALSEC, eback(prog(t, 6.4, 6.75)) * (1 - prog(t, 7.5, 7.8)), 26)

def draw(c, t):
    background(c, t)
    # ===== HOOK =====
    ho = 1 - eio(prog(t, 3.3, 3.75))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 330, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        slam(c, '3 THREADS', W / 2, 560, 110, TXT, eback(prog(t, 0, .35)), ho, 14)
        for i, n in enumerate(('T1', 'T2', 'T3')):
            chip(c, n, 230 + i * 310, 730, eback(prog(t, .05 + i * .25, .4 + i * .25)), ho, glow=.5)
        if t > 1.07:
            slam(c, '1 SHARED MAP', W / 2, 950, 86, POOL, eback(prog(t, 1.07, 1.4)), ho, 14)
            k = eback(prog(t, 1.45, 1.85))
            for i in range(16):
                x0 = 540 - 4 * 62 / 2 + (i % 4) * 62; y0 = 1010 + (i // 4) * 62
                c.save(); c.translate(x0 + 27, y0 + 27); c.scale(k, k)
                rrect(c, -27, -27, 27, 27, 9, P(POOL, .14 * ho)); rrect(c, -27, -27, 27, 27, 9, P(POOL, .7 * ho, stroke=2)); c.restore()
        if t > 2.46:
            slam(c, 'WHO WAITS?', W / 2, 1560, 150, STACK, eback(prog(t, 2.5, 2.9), 2.6), ho)
        c.restore()
    if t < 3.55: return

    # ===== MAIN =====
    endk = eio(prog(t, 31.03, 31.6))
    hA = 1 - prog(t, PB - .1, PB + .2); hB = prog(t, PB + .1, PB + .4)
    if hA > 0:
        header(c, t, 3.6, 'synchronizedMap', FN, None, hA)
    if hB > 0:
        header(c, t, PB + .1, 'ConcurrentHashMap', TRUEC, None, hB)
    code_panel(c, t, 3.65, [(L1, R1), (L2A, R2A)], 232, fname='Main.java', fs=30, active=1,
               swaps={1: (R2B[0], L2B, R2B)})

    a = eout(prog(t, 3.75, 4.3))
    grid(c, t, a)

    # barrier (phase A)
    ba = eout(prog(t, 9.85, 10.15)) * (1 - prog(t, 15.4, 15.8))
    if ba > 0:
        l, _, r, _ = GRID_R; w = (r - l) * ba
        p = P(FALSEC, ba, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([26, 16], -t * 60))
        c.drawLine(l, BAR_Y, l + w, BAR_Y, p)
        c.drawLine(l, BAR_Y, l + w, BAR_Y, P(FALSEC, .35 * ba, stroke=14, blur=8))
        padlock(c, (l + r) / 2, BAR_Y, 44 * ba, FALSEC, 1, ba)

    # T1 -> bucket 5 dashed path with X (phase A)
    if 12.59 < t < 15.4:
        p_ = eio(prog(t, 12.65, 13.2)); fa = 1 - prog(t, 14.9, 15.3)
        x5, y5 = tile_c(5); sx, sy = HOME['T1'], CHIP_Y - 56
        p = P(POOL, .9 * fa, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
        ex, ey = lerp(sx, x5, p_), lerp(sy, y5 + TS / 2 + 8, p_)
        c.drawLine(sx, sy, ex, ey, p)
        if t > 13.23:
            k = eback(prog(t, 13.23, 13.5)) * fa
            mx, my = lerp(sx, x5, .5), BAR_Y
            c.save(); c.translate(lerp(sx, x5, (sy - BAR_Y) / (sy - (y5 + TS / 2 + 8))), BAR_Y); c.scale(k, k)
            c.drawCircle(0, 0, 30, P(FALSEC)); c.drawLine(-11, -11, 11, 11, P(INK, 1, stroke=6)); c.drawLine(11, -11, -11, 11, P(INK, 1, stroke=6)); c.restore()
        if t > 13.94:
            badge(c, 'FREE', x5, y5 + 46, TRUEC, eback(prog(t, 13.94, 14.25)) * fa, 26)

    # threads
    for n in ('T1', 'T3', 'T2'):
        x, y, s = chip_pos(n, t)
        glow = 0
        if t < PB and n == 'T2' and t > 8.5: glow = .5 + .3 * math.sin(t * 6)
        if t >= PB and n in ('T1', 'T2') and 20.85 < t < 25: glow = .5 + .3 * math.sin(t * 6)
        sub = f'put("{TKEY[n]}")' if (s > .9 and not (n == 'T3' and t > 22.8)) else None
        chip(c, n, x, y, s, a, glow, sub)
        if s < .9:  # writing label next to chip on the tile
            wk = eout(prog(t, 8.5 if t < PB else 20.85, (8.5 if t < PB else 20.85) + .3)) * (1 - prog(t, 15.2, 15.5) if t < PB else 1)
            if n == 'T1' and t > 24.2: wk *= 1 - prog(t, 24.2, 24.5)
            text(c, f'"{TKEY[n]}"', x, y - 46, F(MONO_B, 26), STR, a * wk, 'c')
            for d in range(3):
                c.drawCircle(x - 16 + d * 16, y + 50, 4, P(TCOL[n], a * wk * (.3 + .7 * (int(t * 6) % 3 == d))))

    # waiting status (phase A)
    if 11.69 < t < 15.4:
        k = eback(prog(t, 11.69, 12.0)) * (1 - prog(t, 15.0, 15.4))
        for n in ('T1', 'T3'):
            badge(c, 'WAITING', HOME[n], CHIP_Y + 106, FALSEC, k, 26)
        ms = int(601 * prog(t, 11.7, 13.6))
        text(c, f'T1 waited {ms} ms', W / 2, CHIP_Y + 4, F(MONO_B, 34), FALSEC, k, 'c', glow=6)
        text(c, 'measured · JDK 21', W / 2, CHIP_Y + 48, F(INTER_SB, 24), MUTED, k * prog(t, 13.6, 13.9), 'c')
    # one at a time queue numbers
    if 14.54 < t < 15.5:
        fa = 1 - prog(t, 15.2, 15.5)
        for j, (n, at) in enumerate((('T2', 14.54), ('T1', 14.91), ('T3', 15.12))):
            x, y, s = chip_pos(n, t)
            k = eback(prog(t, at, at + .25)) * fa
            c.save(); c.translate(x + 92 * s, y - 50 * s); c.scale(k, k)
            c.drawCircle(0, 0, 26, P(TXT)); text(c, str(j + 1), 0, 11, F(INTER_BLK, 32), INK, 1, 'c'); c.restore()

    # phase B: same time + T3 waits + get()
    if 21.57 < t < 31.2:
        k = eback(prog(t, 21.57, 21.9)) * (1 - prog(t, 22.6, 22.9))
        badge(c, 'SAME TIME', W / 2, 1480, TRUEC, k, 34)
        k2 = eout(prog(t, 22.16, 22.4)) * (1 - prog(t, 22.6, 22.9))
        text(c, 'T1 waited 0 ms', W / 2, 1570, F(MONO_B, 34), TRUEC, k2, 'c', glow=6)
    if 25.11 < t < 31.2:
        x, y, _ = chip_pos('T3', t)
        badge(c, 'WAITING', x - 20, y + 104, FALSEC, eback(prog(t, 25.11, 25.4)), 24)
        text(c, 'only for bucket 11', x - 20, y + 170, F(INTER_SB, 26), MUTED, eout(prog(t, 26.0, 26.3)), 'c')
    if t > 27.6:
        kf = eio(prog(t, 27.74, 28.35)); cx, cy = tile_c(11)
        gx, gy = lerp(1180, cx - 20, kf), lerp(1700, cy - 10, kf) - math.sin(kf * math.pi) * 140
        k = eout(prog(t, 27.6, 27.8))
        c.save(); c.translate(gx, gy)
        rrect(c, -116, -30, 116, 30, 30, P('#062016', .95 * k)); rrect(c, -116, -30, 116, 30, 30, P(TRUEC, k, stroke=3))
        text(c, 'get("grape")', 0, 9, F(MONO_B, 26), TRUEC, k, 'c', glow=6); c.restore()
        if t > 28.89:
            badge(c, 'NO LOCK', 330, 1460, TRUEC, eback(prog(t, 28.89, 29.2)), 34)
            text(c, 'get("grape") = read, 0 ms wait', 330, 1540, F(MONO_B, 24), MUTED, eout(prog(t, 29.1, 29.4)), 'c')
        if t > 30.04:
            pulse = .5 + .5 * math.sin((t - 30.04) * 10)
            l, tp, r, b = cx - TS / 2, cy - TS / 2, cx + TS / 2, cy + TS / 2
            rrect(c, l - 8, tp - 8, r + 8, b + 8, 22, P(FALSEC, .7 * pulse, stroke=4))
            text(c, 'locked bucket · read anyway', W / 2, 1740, F(INTER_B, 38), TXT, eout(prog(t, 30.04, 30.35)), 'c')

    captions(c, t, CAPS)
    end_card(c, t, 31.03, [('synchronizedMap', FALSEC, '1 lock, whole map', 31.3),
                            ('ConcurrentHashMap', TRUEC, '1 lock / bucket', 32.8),
                            ('get()', POOL, 'no lock at all', 33.4)], None, None, None, 34.36)

frame = make_frame(draw, DUR)
