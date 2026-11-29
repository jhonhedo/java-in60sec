"""Ep10: race condition on count++ (story-led trial), Ep1-3 look. Times = Om's word times in eps/ep10/voice.mp3.
Real data (IDE-Lab/verification/ep10, JDK 21): Race.java five runs 173191, 200000, 164344, 140219, 156329;
RaceFixed.java (AtomicInteger) five runs all 200000. javap: count++ = getstatic / iconst_1 / iadd / putstatic."""
import math
from base import *

DUR = 49.1
SFX = []
SH, RV = POOL, STACK            # Shanaya teal, Ravi amber
SX, RX, BODY_Y = 250, 830, 1180
NB = (540, 760)                 # notebook centre
IVORY = '#EFE6D2'
RUNS = [173_191, 200_000, 164_344, 140_219, 156_329]
RUN_T = [29.3, 29.98, 30.46, 30.8, 31.41]

C1 = [('static', KW2), (' int', KW), (' count ', ID), ('=', OP), (' 0', NUM), (';', PUN)]
C2 = [('for', KW2), (' (', PUN), ('int', KW), (' i ', ID), ('=', OP), (' 0', NUM), ('; i ', ID), ('<', OP), (' 100_000', NUM), ('; i', ID), ('++', OP), (')', PUN)]
C3 = [('    count', ID), ('++', OP), (';', PUN)]
C1F = [('static', KW2), (' AtomicInteger', KW), (' count ', ID), ('=', OP), (' new', KW2), (' AtomicInteger', KW), ('();', PUN)]
C3F = [('    count', ID), ('.incrementAndGet', FN), ('();', PUN)]
CR = [(18.4, 18.9), (18.9, 19.6), (19.6, 19.9)]
R1F, R3F = (36.8, 37.9), (38.0, 38.8)
for toks, r in ((C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C1F, R1F), (C3F, R3F)): type_ev(SFX, r, txt(toks))

CAPS = [
    (5.2, 9.15, [('Both read ', TXT), ('10', TXT)]),
    (9.2, 12.2, [('Both write ', TXT), ('11', FALSEC)]),
    (12.25, 16.55, [('2 sales → total only ', TXT), ('+1', FALSEC)]),
    (19.1, 24.1, [('count++', OP), (' = ', TXT), ('read', POOL), (' + ', TXT), ('add', STACK), (' + ', TXT), ('write', HEAP)]),
    (24.15, 28.3, [('2 threads × 100,000 = ', TXT), ('200,000', TRUEC)]),
    (28.33, 36.45, [('5 real runs → ', TXT), ('different answers', FALSEC)]),
    (36.5, 41.8, [('AtomicInteger', TRUEC), (' → one unbreakable step', TXT)]),
    (41.85, 44.5, [('200,000', TRUEC), (', every time', TXT)]),
]
SFX += [(0.1, 'pop'), (0.3, 'pop'), (1.4, 'pop2'), (3.22, 'ding'), (3.3, 'ding'), (4.49, 'boom'),
        (5.71, 'whoosh'), (6.77, 'tick'), (7.7, 'whoosh'), (8.63, 'tick'), (9.71, 'whoosh'), (10.03, 'pop2'),
        (11.14, 'whoosh'), (11.48, 'buzz'), (14.44, 'tick'), (15.83, 'down'), (16.2, 'buzz'), (17.29, 'boom'),
        (18.2, 'whoosh'), (18.35, 'swell'), (19.3, 'pop2'), (20.62, 'tick'), (22.39, 'pop'), (22.99, 'pop'), (23.48, 'pop'),
        (24.36, 'whoosh'), (27.2, 'ding'), (28.4, 'whoosh'), (32.45, 'found'), (34.0, 'buzz'), (36.54, 'swell'),
        (39.3, 'whoosh'), (40.7, 'boom'), (41.89, 'ding'), (44.6, 'swell'), (44.9, 'pop'), (45.2, 'pop')]
SFX += [(t_, 'buzz' if v != 200_000 else 'tick') for t_, v in zip(RUN_T, RUNS)]
SFX += [(43.31 + i * .2, 'blip') for i in range(5)]
BEAT = (18.4, 44.4)

def person(c, x, name, col, a, k, bob=0.0):
    if a <= 0 or k <= 0: return
    c.save(); c.translate(x, BODY_Y + bob); c.scale(k, k)
    rrect(c, -95, -40, 95, 120, 60, P(col, .9 * a))                       # body
    c.drawCircle(0, -105, 58, P('#F2C9A0', a))                            # head
    pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(-60, -168, 60, -50), 180, 180); c.drawPath(pth, P('#1F1A17', a))  # hair
    c.drawCircle(-20, -100, 6, P(INK, a)); c.drawCircle(20, -100, 6, P(INK, a))
    sm = skia.Path(); sm.moveTo(-16, -78); sm.quadTo(0, -66, 16, -78); c.drawPath(sm, P(INK, a, stroke=4))
    c.restore()
    # counter desk + name plate
    rrect(c, x - 150, BODY_Y + 90, x + 150, BODY_Y + 200, 16, P('#1B2540', .98 * a)); rrect(c, x - 150, BODY_Y + 90, x + 150, BODY_Y + 200, 16, P(col, .8 * a, stroke=3))
    text(c, name, x, BODY_Y + 160, F(INTER_BLK, 40), col, a, 'c', glow=6)

def notebook(c, val, a, k, flash=0.0, flash_col=FALSEC, ghost=None):
    if a <= 0 or k <= 0: return
    x, y = NB
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -170, -190, 170, 190, 22, P(IVORY, a))
    for i in range(6): c.drawLine(-140, -80 + i * 50, 140, -80 + i * 50, P('#C9BEA6', a, stroke=2))
    c.drawLine(-110, -190, -110, 190, P('#D88A7A', .8 * a, stroke=3))
    text(c, 'TOTAL', 0, -120, F(INTER_BLK, 34), '#0E3B43', a, 'c')
    text(c, str(val), 0, 70, F(INTER_BLK, 170), '#0E3B43', a, 'c')
    if ghost: text(c, ghost, 0, 150, F(INTER_SB, 30), '#7A6F5C', a, 'c')
    if flash > 0: rrect(c, -170, -190, 170, 190, 22, P(flash_col, .5 * flash * a, stroke=10))
    c.restore()

def bubble(c, x, val, col, k, a=1.0):
    if k <= 0: return
    by = BODY_Y - 300
    c.save(); c.translate(x, by); c.scale(k, k)
    c.drawCircle(0, 0, 70, P('#0B1424', .96 * a)); c.drawCircle(0, 0, 70, P(col, a, stroke=4))
    c.drawCircle(18, 92, 14, P(col, .8 * a)); c.drawCircle(30, 124, 8, P(col, .8 * a))
    text(c, str(val), 0, 26, F(INTER_BLK, 76), TXT, a, 'c'); c.restore()

def flow(c, p0, p1, col, p, a=1.0):
    if p <= 0: return
    arrow(c, p0, p1, col, p, a, w=6)

def step_block(c, x, y, w, label, sub, col, k, a=1.0):
    if k <= 0 or a <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -70, w / 2, 70, 22, P('#0B1424', .96 * a)); rrect(c, -w / 2, -70, w / 2, 70, 22, P(col, .18 * a))
    rrect(c, -w / 2, -70, w / 2, 70, 22, P(col, a, stroke=3))
    text(c, label, 0, 6, F(INTER_BLK, 46), col, a, 'c', glow=6)
    text(c, sub, 0, 46, F(MONO_B, 22), MUTED, a, 'c'); c.restore()

def draw(c, t):
    background(c, t)
    # ===================== STORY (0 - 18.3) =====================
    so = 1 - eio(prog(t, 17.9, 18.35))
    if so > 0:
        c.save(); sc = 1 + .08 * (1 - so); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 250, F(INTER_B, 30), POOL, so * eout(prog(t, 0, .4)), 'c')
        if t < 4.4:
            slam(c, 'TWO CASHIERS', W / 2, 400, 88, TXT, eback(prog(t, 0.05, .4)), so * (1 - prog(t, 4.1, 4.4)), 10)
        bob = lambda ph: 6 * math.sin(t * 3 + ph)
        person(c, SX, 'SHANAYA', SH, so, eback(prog(t, .1, .45)), bob(0))
        person(c, RX, 'RAVI', RV, so, eback(prog(t, .3, .65)), bob(1.5))
        # notebook value: 10, then 11 (Shanaya), then 11 again (Ravi overwrites)
        val = 10 if t < 10.03 else 11
        fl = 0.0
        if 10.03 < t: fl = max(fl, math.exp(-(t - 10.03) * 3) * .6)
        if 11.48 < t: fl = max(fl, math.exp(-(t - 11.48) * 2.5))
        ghost = 'should be 12' if t > 14.44 else None
        notebook(c, val, so, eback(prog(t, 1.4, 1.8)), fl, FALSEC if t > 11.48 else TRUEC, ghost)
        if 1.79 < t < 4.3: text(c, 'one shared notebook', NB[0], NB[1] + 250, F(INTER_B, 34), MUTED, so * eout(prog(t, 1.79, 2.1)) * (1 - prog(t, 4.0, 4.3)), 'c')
        # sales chips under desks
        for i, (x, col) in enumerate(((SX, SH), (RX, RV))):
            k = eback(prog(t, 3.22 + i * .08, 3.55 + i * .08))
            if k <= 0: continue
            van = (i == 1) and t > 15.83
            dy = 60 * eio(prog(t, 15.83, 16.5)) if van else 0
            aa = so * (1 - (prog(t, 15.83, 16.6) if van else 0))
            c.save(); c.translate(x, BODY_Y + 300 + dy); c.scale(k, k)
            rrect(c, -110, -40, 110, 40, 40, P(TRUEC, .18 * aa)); rrect(c, -110, -40, 110, 40, 40, P(TRUEC, aa, stroke=3))
            text(c, 'SALE +1', 0, 14, F(INTER_BLK, 36), TRUEC, aa, 'c'); c.restore()
            if van and t > 15.83:
                for j in range(10):
                    ang = j * 0.63; r = 160 * eout(prog(t, 15.83, 16.6))
                    c.drawCircle(x + math.cos(ang) * r, BODY_Y + 300 + math.sin(ang) * r * .6, 6, P(FALSEC, (1 - prog(t, 16.0, 16.7)) * so))
        if 4.49 < t < 5.4:
            k = eback(prog(t, 4.49, 4.8)) * (1 - prog(t, 5.1, 5.4))
            badge(c, 'SAME MOMENT', W / 2, 470, STACK, k, 40)
        # reads
        if 5.71 < t < 12.2:
            flow(c, (NB[0] - 175, NB[1] + 40), (SX + 20, BODY_Y - 380), SH, eio(prog(t, 5.71, 6.3)), so * (1 - prog(t, 9.2, 9.5)))
        if 7.7 < t < 12.2:
            flow(c, (NB[0] + 175, NB[1] + 40), (RX - 20, BODY_Y - 380), RV, eio(prog(t, 7.7, 8.3)), so * (1 - prog(t, 10.6, 10.9)))
        sv = 10 if t < 9.71 else 11; rv = 10 if t < 11.14 else 11
        if t > 6.77: bubble(c, SX, sv, SH, eback(prog(t, 6.77, 7.1)) * (1 - prog(t, 15.0, 15.4)), so)
        if t > 8.63: bubble(c, RX, rv, RV, eback(prog(t, 8.63, 8.95)) * (1 - prog(t, 15.0, 15.4)), so)
        # writes
        if 9.71 < t < 12.5:
            flow(c, (SX + 60, BODY_Y - 330), (NB[0] - 175, NB[1] - 20), SH, eio(prog(t, 9.71, 10.03)), so * (1 - prog(t, 12.0, 12.4)))
        if 11.14 < t < 13.0:
            flow(c, (RX - 60, BODY_Y - 330), (NB[0] + 175, NB[1] - 20), RV, eio(prog(t, 11.14, 11.48)), so * (1 - prog(t, 12.5, 12.9)))
        if 11.48 < t < 12.6:
            badge(c, 'OVERWRITTEN', NB[0], NB[1] - 250, FALSEC, eback(prog(t, 11.5, 11.8)) * (1 - prog(t, 12.3, 12.6)), 32)
        if 12.45 < t < 15.3:
            k = eout(prog(t, 12.45, 12.8)) * (1 - prog(t, 15.0, 15.3))
            text(c, '2 sales', NB[0], 470, F(INTER_BLK, 70), TRUEC, so * k, 'c')
            if t > 14.44: text(c, 'total +1', NB[0], 1640, F(INTER_BLK, 70), FALSEC, so * eback(prog(t, 14.44, 14.75)), 'c')
        if t > 15.83:
            slam(c, '1 SALE VANISHED', W / 2, 470, 82, FALSEC, eback(prog(t, 15.83, 16.2), 2.4), so * (1 - prog(t, 17.0, 17.3)), 20)
        if t > 17.29:
            c.drawRect(skia.Rect.MakeWH(W, H), P(INK, .6 * eout(prog(t, 17.1, 17.4)) * so))
            slam(c, 'RACE', W / 2, 860, 200, STACK, eback(prog(t, 17.29, 17.6), 2.6), so)
            slam(c, 'CONDITION', W / 2, 1060, 150, STACK, eback(prog(t, 17.54, 17.85), 2.6), so)
        c.restore()
    if t < 18.2: return

    # ===================== JAVA (18.3 - 44.6) =====================
    header(c, t, 18.3, 'count++', OP, 'race condition')
    code_panel(c, t, 18.35, [(C1, CR[0]), (C2, CR[1]), (C3, CR[2])], 232, 'Race.java', fs=28, lh=52,
               active=2 if t < R1F[0] - .2 else (0 if t < R3F[0] else 2), swaps={0: (R1F[0], C1F, R1F), 2: (R3F[0], C3F, R3F)})
    # bottom of panel = 232 + 76 + 156 = 464
    # A: count++ looks like one step -> three steps
    aa = eout(prog(t, 19.12, 19.5)) * (1 - prog(t, 28.2, 28.6))
    split = eio(prog(t, 21.3, 21.9))
    if aa > 0:
        if split < 1:
            k = eback(prog(t, 19.3, 19.65))
            c.save(); c.translate(W / 2, 640); c.scale(k * (1 - split), k * (1 - split))
            rrect(c, -230, -80, 230, 80, 28, P('#0B1424', .96 * aa)); rrect(c, -230, -80, 230, 80, 28, P(OP, aa, stroke=4))
            text(c, 'count++', 0, 30, F(MONO_B, 84), OP, aa, 'c', glow=10); c.restore()
            if t > 20.62: text(c, '1 step?', W / 2, 790, F(INTER_BLK, 54), TXT, aa * eout(prog(t, 20.62, 20.9)) * (1 - split), 'c')
        if split > 0:
            for x, lab, sub, col, at in ((210, 'READ', 'getstatic', POOL, 22.39), (540, 'ADD', 'iconst_1 · iadd', STACK, 22.99), (870, 'WRITE', 'putstatic', HEAP, 23.48)):
                step_block(c, lerp(W / 2, x, split), 640, 300, lab, sub, col, eback(prog(t, at - .25, at + .1)), aa)
            if t > 23.6:
                text(c, 'real bytecode (javap)', W / 2, 760, F(INTER_SB, 24), MUTED, aa * eout(prog(t, 23.6, 23.9)), 'c')
    # B: two threads x 100,000 each
    if 24.36 < t < 28.6:
        ka = eout(prog(t, 24.36, 24.7)) * (1 - prog(t, 28.2, 28.6))
        for j, (name, col) in enumerate((('Thread 1', SH), ('Thread 2', RV))):
            y = 900 + j * 150
            k = eback(prog(t, 24.36 + j * .2, 24.7 + j * .2))
            c.save(); c.translate(0, 0)
            rrect(c, 80, y - 55, 1000, y + 55, 26, P('#0B1424', .95 * ka)); rrect(c, 80, y - 55, 1000, y + 55, 26, P(col, ka, stroke=3))
            text(c, name, 120, y + 14, F(INTER_BLK, 40), col, ka * k)
            n = int(100_000 * eio(prog(t, 25.0 + j * .1, 26.0 + j * .1)))
            text(c, f'count++ × {n:,}', 960, y + 14, F(MONO_B, 34), TXT, ka * k, 'r'); c.restore()
        if t > 26.49:
            text(c, 'EXPECTED', W / 2, 1300, F(INTER_BLK, 36), MUTED, ka * eout(prog(t, 26.49, 26.8)), 'c')
            slam(c, '200,000', W / 2, 1430, 120, TRUEC, eback(prog(t, 27.2, 27.5)), ka, 16)
    # C: scoreboard of 5 real runs
    if 28.33 < t < 36.9:
        ka = eout(prog(t, 28.33, 28.7)) * (1 - prog(t, 36.5, 36.9))
        text(c, 'expected  200,000', W / 2, 560, F(MONO_B, 34), TRUEC, ka, 'c')
        text(c, '5 real runs  ·  JDK 21', W / 2, 620, F(INTER_SB, 28), MUTED, ka, 'c')
        for i, (v, at) in enumerate(zip(RUNS, RUN_T)):
            y = 720 + i * 128
            k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            ok = v == 200_000
            col = TRUEC if ok else FALSEC
            hi = ok and t > 32.45
            glow = (.5 + .4 * math.sin(t * 6)) if hi else 0
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            if glow: rrect(c, -440, -52, 440, 52, 26, P(col, .6 * glow * ka, blur=16))
            rrect(c, -430, -48, 430, 48, 24, P('#0B1424', .95 * ka)); rrect(c, -430, -48, 430, 48, 24, P(col, ka * (.6 + .4 * hi), stroke=3))
            text(c, f'run {i + 1}', -390, 14, F(INTER_SB, 32), MUTED, ka)
            text(c, f'count = {v:,}', 120, 16, F(MONO_B, 46), col, ka, 'c', glow=6 if hi else 0)
            c.restore()
            # check / cross
            c.save(); c.translate(W / 2 + 370, y); c.scale(k, k); c.drawCircle(0, 0, 26, P(col, ka))
            pth = skia.Path()
            if ok: pth.moveTo(-12, 0); pth.lineTo(-3, 9); pth.lineTo(13, -9)
            else: pth.moveTo(-9, -9); pth.lineTo(9, 9); pth.moveTo(9, -9); pth.lineTo(-9, 9)
            c.drawPath(pth, P(INK, ka, stroke=6)); c.restore()
        if t > 32.45:
            badge(c, 'once, by luck', W / 2 - 250, 720 + 128 - 66, TRUEC, eback(prog(t, 32.45, 32.75)) * ka, 24)
        if t > 33.98:
            slam(c, 'HARD TO CATCH', W / 2, 1460, 84, FALSEC, eback(prog(t, 33.98, 34.3), 2.4), ka, 18)
            text(c, 'tests may pass… production breaks', W / 2, 1540, F(INTER_B, 34), TXT, ka * eout(prog(t, 34.6, 34.9)), 'c')
    # D: AtomicInteger -> one unbreakable step
    if t > 36.54:
        da = eout(prog(t, 36.54, 36.9)) * (1 - prog(t, 44.5, 44.8))
        join = eio(prog(t, 39.3, 40.2))
        for x, lab, col, at in ((210, 'READ', POOL, 38.47), (540, 'ADD', STACK, 38.88), (870, 'WRITE', HEAP, 39.53)):
            xx = lerp(x, 540 + (x - 540) * .62, join)
            step_block(c, xx, 700, lerp(300, 200, join), lab, '', col, eback(prog(t, at - .2, at + .1)), da)
        if t > 40.2:
            k = eback(prog(t, 40.7, 41.0))
            rrect(c, 120, 600, 960, 800, 34, P(TRUEC, da * min(1, prog(t, 40.2, 40.5)), stroke=7))
            rrect(c, 120, 600, 960, 800, 34, P(TRUEC, .35 * da * math.exp(-max(0, t - 40.7) * 2), blur=24))
            badge(c, 'ONE ATOMIC STEP', W / 2, 600, TRUEC, k * da, 32)
            padlock(c, 960, 700, 70 * k, TRUEC, 1, da)
        if t > 41.89:
            slam(c, 'count = 200,000', W / 2, 1000, 84, TRUEC, eback(prog(t, 41.89, 42.2)), da, 16)
            text(c, 'AtomicInteger · 5 real runs', W / 2, 1080, F(INTER_SB, 28), MUTED, da * eout(prog(t, 42.6, 42.9)), 'c')
            for i in range(5):
                k = eback(prog(t, 43.31 + i * .2, 43.6 + i * .2))
                if k <= 0: continue
                y = 1160 + i * 92
                c.save(); c.translate(W / 2, y); c.scale(k, k)
                rrect(c, -300, -36, 300, 36, 18, P('#06201A', .95 * da)); rrect(c, -300, -36, 300, 36, 18, P(TRUEC, da, stroke=2))
                text(c, f'run {i + 1}', -260, 11, F(INTER_SB, 26), MUTED, da)
                text(c, '200,000', 120, 13, F(MONO_B, 36), TRUEC, da, 'c')
                c.drawCircle(255, 0, 18, P(TRUEC, da))
                pth = skia.Path(); pth.moveTo(246, 0); pth.lineTo(253, 7); pth.lineTo(265, -7); c.drawPath(pth, P(INK, da, stroke=5))
                c.restore()

    captions(c, t, CAPS)
    end_card(c, t, 44.6, [('count++', FALSEC, 'read · add · write', 44.9), ('AtomicInteger', TRUEC, 'one atomic step', 45.2)],
             None, None, None, 45.5)

frame = make_frame(draw, DUR)
