"""Ep24: Parallel streams, when they make it slower. Old look + safe margins. Times = Om's word times in eps/ep24/voice.mp3.
Real data (IDE-Lab/verification/ep24/Par.java, JDK 21, 2-core machine, median of 21 timed runs after warm-up; 3 runs, same direction):
run 1: 1,000 items seq 35 us / par 49 us; iterate 1M seq 8,775 us / par 25,506 us; range 20M seq 18,842 us / par 10,814 us."""
from oldsafe import *

DUR = 50.3
SFX = []
SEQ = [[('Stream.', PUN), ('iterate', FN), ('(1L, x -> x + 1)', PUN)], [('  .limit', FN), ('(', PUN), ('1_000_000', NUM), (')', PUN)], [('  .mapToLong', FN), ('(x -> x).', PUN), ('sum', FN), ('()', PUN)]]
PAR = [[('Stream.', PUN), ('iterate', FN), ('(1L, x -> x + 1)', PUN)], [('  .limit', FN), ('(', PUN), ('1_000_000', NUM), (')', PUN)], [('  .parallel', FALSEC), ('()', PUN)],
       [('  .mapToLong', FN), ('(x -> x).', PUN), ('sum', FN), ('()', PUN)]]
SMALL = [[('small', ID), ('.parallelStream', FN), ('()', PUN)], [('  .mapToLong', FN), ('(x -> x).', PUN), ('sum', FN), ('()', PUN), ('   // 1,000 items', MUTED)]]
RANGE = [[('LongStream.', PUN), ('rangeClosed', FN), ('(1, ', PUN), ('20_000_000', NUM), (')', PUN)], [('  .parallel', TRUEC), ('()', PUN)],
         [('  .map', FN), ('(x -> x * x % 7).', PUN), ('sum', FN), ('()', PUN)]]
NOTE = '2 cores · median of 21 runs · JDK 21'
CAPS = [
    (5.87, 17.5, [('iterate', FN), (" can't be split → ", TXT), ('3× slower', FALSEC)]),
    (17.68, 27.8, [('Small data: ', TXT), ('overhead', FALSEC), (' > the work', TXT)]),
    (28.0, 37.7, [('Big + splittable: ', TXT), ('parallel wins', TRUEC)]),
    (37.9, 44.2, [('Big data · ', TXT), ('easy split', TRUEC), (' · no shared state', TXT)]),
]
SFX += [(0.84, 'pop'), (2.13, 'pop2'), (3.69, 'buzz'), (4.31, 'boom'), (5.6, 'whoosh'), (5.87, 'swell'), (6.47, 'pop'), (10.44, 'ding'),
        (12.64, 'buzz'), (13.76, 'whoosh'), (14.65, 'pop'), (15.43, 'pop'), (16.13, 'pop'), (17.68, 'whoosh'), (20.55, 'ding'), (22.38, 'buzz'),
        (24.09, 'scan'), (25.95, 'pop2'), (28.0, 'whoosh'), (28.74, 'pop'), (32.18, 'ding'), (34.22, 'found'), (35.43, 'scan'), (36.98, 'ding'),
        (37.9, 'whoosh'), (39.35, 'pop'), (40.28, 'pop'), (43.07, 'pop'), (44.3, 'swell'), (44.6, 'pop'), (45.68, 'pop')]
BEAT = (5.87, 44.1)

def box(c, cx, cy, w, h, s, col, a, fs=34, font=None):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, a, stroke=2.5))
    text(c, s, cx, cy + fs * .36, font or F(MONO_B, fs), col, a, 'c')

def arrow(c, x1, y1, x2, y2, col, a):
    c.drawLine(x1, y1, x2, y2, P(col, a, stroke=3))
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6):
        c.drawLine(x2, y2, x2 + 16 * math.cos(ang + d), y2 + 16 * math.sin(ang + d), P(col, a, stroke=3))

import math

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.3, 5.75))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        code = [[('list', ID), ('.stream', FN), ('()', PUN), ('.parallel', FALSEC if t > 2.13 else PUN), ('()' if t > 2.13 else '', PUN)], [('    .map', FN), ('(...).', PUN), ('sum', FN), ('()', PUN)]]
        b = panel(c, 400, 'Par.java', code, ho * eout(prog(t, 0.84, 1.1)), fs=36, lh=64, hl=(0, 'list.stream()', '.parallel') if t > 2.13 else None, hl_col=FALSEC)
        if t > 2.13: badge(c, '+ one word', W / 2, b + 70, STACK, eback(prog(t, 2.13, 2.4)) * ho, 40)
        if t > 3.69: slam(c, '3× slower', W / 2, b + 290, 150, FALSEC, eback(prog(t, 3.69, 4.0), 2.4), ho, 20)
        if t > 4.99: text(c, "here's why", W / 2, b + 420, F(INTER_B, 44), TXT, ho * eout(prog(t, 4.99, 5.2)), 'c')
        c.restore()
    if t < 5.6: return

    # ================= MAIN =================
    header(c, t, 5.65, 'parallel()', FALSEC, 'when it makes it slower', dy=HDY)
    # A: iterate
    aa = eout(prog(t, 5.87, 6.15)) * (1 - prog(t, 17.4, 17.65))
    if aa > 0:
        if t < 13.6:
            b = panel(c, S0, 'Par.java', PAR, aa, fs=28, lh=50, hl=(0, 'Stream.', 'iterate') if t > 6.47 and t < 9.2 else ((2, '  ', '.parallel') if t > 11.65 else None), hl_col=FALSEC)
            if t > 9.32:
                rows = [('sequential:  8,775 µs', TRUEC, eout(prog(t, 10.44, 10.7))), ('parallel:   25,506 µs', FALSEC, eout(prog(t, 12.64, 12.9)))]
                b = console(c, b + 30, '▶ real output · ' + NOTE, rows, aa * eout(prog(t, 9.32, 9.6)), FALSEC if t > 12.64 else TRUEC, fs=36, lh=54)
        else:
            k = eout(prog(t, 13.76, 14.05))
            slam(c, "iterate can't be split", W / 2, S0 + 80, 64, FALSEC, eback(prog(t, 13.76, 14.1)), aa, 10)
            y = S0 + 330
            for j in range(4):
                kk = eback(prog(t, 14.65 + j * .25, 14.95 + j * .25))
                if kk <= 0: continue
                c.save(); c.translate(150 + j * 260, y); c.scale(kk, kk); box(c, 0, 0, 160, 110, str(j + 1), POOL, aa, 52); c.restore()
                if j: arrow(c, 150 + (j - 1) * 260 + 85, y, 150 + j * 260 - 85, y, FALSEC, aa * kk)
            if t > 15.43: text(c, 'each value needs the one before it', W / 2, y + 160, F(INTER_B, 36), TXT, aa * eout(prog(t, 15.43, 15.7)), 'c')
            if t > 16.13: badge(c, 'so threads just wait', W / 2, y + 260, FALSEC, eback(prog(t, 16.13, 16.4)) * aa, 34)
    # B: small data
    ba = eout(prog(t, 17.68, 17.95)) * (1 - prog(t, 27.7, 27.95))
    if ba > 0:
        b = panel(c, S0, 'Par.java', SMALL, ba, fs=28, lh=52)
        rows = [('sequential: 35 µs', TRUEC, eout(prog(t, 20.55, 20.8))), ('parallel:   49 µs', FALSEC, eout(prog(t, 22.38, 22.6)))]
        b = console(c, b + 30, '▶ real output · 1,000 items', rows, ba * eout(prog(t, 19.39, 19.65)), FALSEC if t > 22.38 else TRUEC, fs=40, lh=58)
        if t > 24.09:
            y = b + 80; k = eout(prog(t, 24.09, 24.4))
            box(c, W / 2, y, 300, 80, 'split', STACK, ba * k, 34)
            for j, x in enumerate((300, 780)):
                kk = eout(prog(t, 24.6 + j * .15, 24.9 + j * .15))
                arrow(c, W / 2, y + 42, x, y + 120, STACK, ba * kk); box(c, x, y + 150, 280, 76, f'thread {j + 1}', POOL, ba * kk, 30)
                kj = eout(prog(t, 25.13, 25.4)); arrow(c, x, y + 190, W / 2, y + 255, STACK, ba * kj)
            box(c, W / 2, y + 295, 300, 76, 'join', STACK, ba * eout(prog(t, 25.13, 25.4)), 34)
            if t > 25.95: badge(c, 'overhead > the work', W / 2, y + 395, FALSEC, eback(prog(t, 25.95, 26.25)) * ba, 38)
    # C: big range
    ca = eout(prog(t, 28.0, 28.3)) * (1 - prog(t, 37.75, 38.0))
    if ca > 0:
        b = panel(c, S0, 'Par.java', RANGE, ca, fs=27, lh=50, hl=(0, 'LongStream.', 'rangeClosed') if t > 28.36 and t < 29.5 else ((2, '  ', '.map') if 29.79 < t < 31.2 else None), hl_col=TRUEC)
        rows = [('sequential: 18,842 µs', TXT, eout(prog(t, 32.18, 32.45))), ('parallel:   10,814 µs', TRUEC, eout(prog(t, 34.22, 34.45)))]
        b = console(c, b + 30, '▶ real output · ' + NOTE, rows, ca * eout(prog(t, 31.36, 31.6)), TRUEC, fs=36, lh=54)
        if t > 35.12:
            y = b + 100
            box(c, W / 2, y, 520, 76, '1 … 20,000,000', POOL, ca * eout(prog(t, 35.12, 35.4)), 32)
            for j, (lab, x) in enumerate((('1 … 10M', 300), ('10M … 20M', 780))):
                kk = eout(prog(t, 35.43 + j * .15, 35.75 + j * .15))
                arrow(c, W / 2, y + 40, x, y + 110, TRUEC, ca * kk); box(c, x, y + 150, 300, 76, lab, TRUEC, ca * kk, 28)
                text(c, f'core {j + 1}', x, y + 230, F(INTER_B, 30), MUTED, ca * kk, 'c')
            if t > 36.98: badge(c, 'both cores help', W / 2, y + 320, TRUEC, eback(prog(t, 36.98, 37.25)) * ca, 36)
    # D: checklist
    da = eout(prog(t, 37.9, 38.2)) * (1 - prog(t, 44.15, 44.4))
    if da > 0:
        slam(c, 'parallel pays off only with', W / 2, S0 + 80, 52, STACK, eback(prog(t, 37.95, 38.3)), da, 8)
        for j, (s, at) in enumerate((('big data', 39.35), ('a splittable source: array, range', 40.28), ('no shared state', 43.07))):
            k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            y = S0 + 240 + j * 150
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            rrect(c, -460, -56, 460, 56, 24, P(TRUEC, .10 * da)); rrect(c, -460, -56, 460, 56, 24, P(TRUEC, da, stroke=2.5))
            text(c, '✓  ' + s if False else s, 0, 14, F(INTER_B, 38), TXT, da, 'c'); c.restore()

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 44.3, [('measure', STACK, 'first', 44.6), ('then', TRUEC, 'go parallel', 45.68)], None, None, None, 46.57, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
