"""Ep22: reduce vs sum vs collect. Old look + safe margins. Times = Om's word times in eps/ep22/voice.mp3.
Real data (IDE-Lab/verification/ep22/Reduce.java, JDK 21, 3 runs, same every run): reduce/sum/collect = 15;
reduce(10, Integer::sum): sequential 25, parallel 65."""
import math
from oldsafe import *

DUR = 47.0
SFX = []
R0 = [('nums', ID), ('.stream', FN), ('().', PUN), ('reduce', FN), ('(', PUN), ('10', NUM), (', Integer::sum)', PUN)]
R1 = [('nums', ID), ('.parallelStream', FN), ('().', PUN), ('reduce', FN), ('(', PUN), ('10', NUM), (', Integer::sum)', PUN)]
W1 = [('nums', ID), ('.stream', FN), ('().', PUN), ('reduce', FN), ('(', PUN), ('0', NUM), (', Integer::sum)', PUN)]
W2 = [('nums', ID), ('.stream', FN), ('().', PUN), ('mapToInt', FN), ('(Integer::intValue).', PUN), ('sum', FN), ('()', PUN)]
W3 = [('nums', ID), ('.stream', FN), ('().', PUN), ('collect', FN), ('(', PUN), ('summingInt', FN), ('(Integer::intValue))', PUN)]
CAPS = [
    (6.8, 16.9, [('3 ways', TXT), (' to sum 1..5 → all ', TXT), ('15', TRUEC)]),
    (16.95, 22.0, [('Numbers? ', TXT), ('mapToInt().sum()', FN), (' · no boxing', TXT)]),
    (22.04, 33.1, [('Wrong identity', FALSEC), (' + parallel = wrong answer', TXT)]),
    (33.13, 37.55, [('Identity must change nothing: ', TXT), ('0', NUM), (' for +, ', TXT), ('1', NUM), (' for ×', TXT)]),
]
SFX += [(2.11, 'ding'), (3.51, 'buzz'), (6.05, 'boom'), (6.6, 'whoosh'), (6.8, 'swell'), (9.43, 'pop'), (11.68, 'pop'), (13.91, 'pop'),
        (16.14, 'ding'), (17.99, 'found'), (21.3, 'pop2'), (22.04, 'whoosh'), (23.87, 'pop'), (26.24, 'boom'), (28.46, 'ding'),
        (29.98, 'buzz'), (31.54, 'scan'), (35.31, 'pop'), (36.37, 'pop'), (37.62, 'swell'), (37.87, 'pop'), (39.1, 'pop'), (40.6, 'pop')]
BEAT = (6.8, 37.4)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.6) =================
    ho = 1 - eio(prog(t, 6.25, 6.7))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 370, 'Reduce.java', [R0, R1], ho, fs=26, lh=56, hl=(1, 'nums', '.parallelStream') if t > 6.05 else None, hl_col=FALSEC)
        rows = [('25', TRUEC, eout(prog(t, 2.11, 2.35))), ('65', FALSEC, eout(prog(t, 3.51, 3.75)))]
        console(c, bot + 30, '▶ real output', rows, ho * eout(prog(t, 1.8, 2.0)), FALSEC if t > 3.51 else TRUEC, fs=60, lh=74)
        if t > 4.44: text(c, 'only one word changed', W / 2, bot + 340, F(INTER_B, 44), TXT, ho * eout(prog(t, 4.44, 4.7)), 'c')
        if t > 6.05: slam(c, 'parallel', W / 2, bot + 480, 120, FALSEC, eback(prog(t, 6.05, 6.3), 2.4), ho, 18)
        c.restore()
    if t < 6.65: return

    # ================= MAIN =================
    header(c, t, 6.7, 'reduce', FN, 'vs sum vs collect', dy=HDY)
    # A/B: three ways
    aa = eout(prog(t, 6.8, 7.1)) * (1 - prog(t, 21.8, 22.1))
    if aa > 0:
        for i, (code, at, lab) in enumerate(((W1, 9.43, 'reduce'), (W2, 11.68, 'sum'), (W3, 13.91, 'collect'))):
            top = S0 + i * 250; k = eout(prog(t, at, at + .3))
            if k <= 0: continue
            best = (i == 1 and t > 17.99)
            panel(c, top, lab, [code], aa * k, fs=23, lh=50, hl=(0, 'nums.stream().', 'mapToInt') if best else None, hl_col=TRUEC)
            if t > 16.14: badge(c, '= 15', 940, top + 120, TRUEC, eback(prog(t, 16.14 + i * .1, 16.4 + i * .1)) * aa, 30)
        if t > 17.99: badge(c, 'cleanest for numbers', W / 2, S0 + 780, TRUEC, eback(prog(t, 17.99, 18.3)) * aa, 32)
        if t > 21.3: text(c, 'IntStream → no Integer boxing', W / 2, S0 + 870, F(INTER_B, 32), TXT, aa * eout(prog(t, 21.3, 21.6)), 'c')
    # C: the identity trap
    ca = eout(prog(t, 22.04, 22.4)) * (1 - prog(t, 33.0, 33.3))
    if ca > 0:
        bot = panel(c, S0, 'Reduce.java', [R0, R1], ca, fs=26, lh=52, hl=(0, 'nums.stream().reduce(', '10') if t > 26.24 else None, hl_col=FALSEC)
        if t > 23.87: badge(c, 'identity = starting value', 760, S0 + 20, STACK, eback(prog(t, 23.87, 24.1)) * ca * (1 - prog(t, 26.0, 26.3)), 24)
        rows = [('sequential: 25', TRUEC, eout(prog(t, 28.46, 28.7))), ('parallel:   65', FALSEC, eout(prog(t, 29.98, 30.2)))]
        console(c, bot + 30, '▶ real output · 3 of 3 runs', rows, ca, FALSEC, fs=40, lh=56)
        if t > 31.17:
            y = bot + 330
            for j in range(5):
                k = eback(prog(t, 31.17 + j * .15, 31.45 + j * .15))
                x = 140 + j * 200
                c.save(); c.translate(x, y); c.scale(k, k)
                rrect(c, -84, -40, 84, 40, 16, P('#1C0A0E', .95 * ca)); rrect(c, -84, -40, 84, 40, 16, P(FALSEC, ca, stroke=2.5))
                text(c, f'10+{j + 1}', 0, 14, F(MONO_B, 36), FALSEC, ca, 'c'); c.restore()
            if t > 31.84: text(c, 'every chunk starts from 10 → 50 + 15 = 65', W / 2, y + 100, F(INTER_B, 32), TXT, ca * eout(prog(t, 31.84, 32.1)), 'c')
    # D: identity rule
    da = eout(prog(t, 33.13, 33.4)) * (1 - prog(t, 37.45, 37.7))
    if da > 0:
        slam(c, 'identity changes nothing', W / 2, S0 + 120, 64, STACK, eback(prog(t, 33.25, 33.6)), da, 10)
        for j, (op, idv, at) in enumerate((('sum', '0', 35.31), ('multiply', '1', 36.37))):
            badge(c, f'{op} → identity {idv}', W / 2, S0 + 300 + j * 120, TRUEC, eback(prog(t, at, at + .3)) * da, 40)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 37.62, [('numbers', POOL, 'mapToInt().sum()', 37.87), ('collections', TRUEC, 'collect(...)', 39.1), ('reduce', STACK, 'only with a true identity', 40.6)],
             None, None, None, 42.91, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
