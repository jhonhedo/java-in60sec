"""Ep19: 3 rules to use Java streams correctly. Old Ep 1-3 look, safe margins. Times = Om's word times in eps/ep19/voice.mp3.
Real data (IDE-Lab/verification/ep19, JDK 21, 2 CPUs): Reuse.java prints 3 then
'java.lang.IllegalStateException: stream has already been operated upon or closed';
SideEffect.java (parallel forEach(out::add), 100,000 numbers) sizes over 5 runs: 77,173 / 92,859 / 93,969 / 97,864 / 98,742;
toList(): 100,000 in all 5 runs."""
import math
from oldsafe import *

DUR = 52.0
SFX = []
RUNS = [77_173, 92_859, 93_969, 97_864, 98_742]

R1 = [('Stream', KW), ('<', PUN), ('String', KW), ('> s ', ID), ('=', OP), (' names', ID), ('.stream', FN), ('();', PUN)]
R2 = [('println', FN), ('(', PUN), ('s', ID), ('.count', FN), ('());', PUN), ('   // 3', MUTED)]
R3 = [('println', FN), ('(', PUN), ('s', ID), ('.count', FN), ('());', PUN), ('   // again', MUTED)]
HR = [(0.1, 0.85), (0.9, 1.4), (2.22, 2.9)]
for toks, r in zip((R1, R2, R3), HR): type_ev(SFX, r, txt(toks))
S1 = [('List', KW), ('<', PUN), ('Integer', KW), ('> out ', ID), ('=', OP), (' new', KW2), (' ArrayList', KW), ('<>();', PUN)]
S2 = [('IntStream', KW), ('.range', FN), ('(', PUN), ('0', NUM), (', ', PUN), ('100_000', NUM), (')', PUN), ('.parallel', FN), ('()', PUN)]
S3 = [('    .forEach', FN), ('(', PUN), ('out::add', ID), (');', PUN)]
S3F = [('    .boxed', FN), ('()', PUN), ('.toList', FN), ('();', PUN)]
T1 = [('names', ID), ('.stream', FN), ('()', PUN)]
T2 = [('    .filter', FN), ('(n -> n.length() > ', PUN), ('2', NUM), (')', PUN)]
T3 = [('    .map', FN), ('(String::toUpperCase);', PUN), ('  // nothing runs', MUTED)]
T3F = [('    .map', FN), ('(String::toUpperCase)', PUN), ('.toList', FN), ('();', PUN)]

CAPS = [
    (8.69, 19.55, [('Rule 1: ', TXT), ('a stream works only once', STACK)]),
    (19.63, 33.8, [('Rule 2: ', TXT), ("don't", FALSEC), (' add to outside lists', TXT)]),
    (33.88, 38.25, [('Use ', TXT), ('toList()', TRUEC), (' or ', TXT), ('collect()', TRUEC)]),
    (38.3, 43.55, [('Rule 3: end with a ', TXT), ('terminal operation', TRUEC)]),
]
SFX += [(1.85, 'ding'), (4.01, 'boom'), (5.31, 'found'), (8.4, 'whoosh'), (8.69, 'swell'), (10.76, 'pop2'), (12.04, 'scan'),
        (13.03, 'buzz'), (18.34, 'ding'), (19.63, 'swell'), (22.87, 'scan'), (27.16, 'tick'), (32.95, 'buzz'),
        (33.88, 'whoosh'), (36.6, 'ding'), (38.3, 'swell'), (40.66, 'pop2'), (42.23, 'buzz'), (43.61, 'swell'),
        (44.1, 'pop'), (44.98, 'pop'), (46.49, 'pop')]
SFX += [(28.0 + i * .7, 'buzz') for i in range(5)]
BEAT = (8.7, 43.4)

def rule_tag(c, n, title, col, a, k):
    if a <= 0: return
    badge(c, f'RULE {n}', 180, S0 + 10, col, k * a, 30)
    text(c, title, 290, S0 + 22, F(INTER_BLK, 44), TXT, a * eout(prog(k, 0, 1)))

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 8.5) =================
    ho = 1 - eio(prog(t, 8.2, 8.65))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 360, 'Reuse.java', [R1, R2, R3], ho, fs=30, lh=56, typed=HR, t=t,
                    hl=(2, 'println(s', '.count') if t > 4.01 else None, hl_col=FALSEC)
        if t > 1.85:
            crash = t > 4.01
            rows = [('3', TXT, 1.0)]
            if crash: rows += [('IllegalStateException', FALSEC, eout(prog(t, 4.01, 4.25)))]
            console(c, bot + 30, '▶ Run · console', rows, ho * eout(prog(t, 1.85, 2.1)), FALSEC if crash else TRUEC, fs=36, lh=52, min_rows=2)
            if crash: c.drawRect(skia.Rect.MakeWH(W, H), P(FALSEC, .15 * math.exp(-(t - 4.01) * 4) * ho))
        if t > 5.31:
            slam(c, '3 RULES', W / 2, 1270, 170, STACK, eback(prog(t, 5.31, 5.6), 2.6), ho)
            text(c, 'to use streams correctly', W / 2, 1360, F(INTER_B, 44), TXT, ho * eout(prog(t, 6.78, 7.1)), 'c')
        c.restore()
    if t < 8.45: return

    # ================= MAIN =================
    header(c, t, 8.5, 'Streams', KW, '3 rules', dy=HDY)
    P0 = S0 + 70

    # --- Rule 1 ---
    a1 = eout(prog(t, 8.69, 9.0)) * (1 - prog(t, 19.4, 19.7))
    if a1 > 0:
        rule_tag(c, 1, 'One stream = one use', STACK, a1, eback(prog(t, 8.98, 9.3)))
        bot = panel(c, P0, 'Reuse.java', [R1, R2, R3], a1, fs=29, lh=52, hl=(2, 'println(s', '.count') if 12.04 < t < 17.4 else None, hl_col=FALSEC)
        if t > 13.03:
            k = eout(prog(t, 13.03, 13.3)) * (1 - prog(t, 17.3, 17.6))
            console(c, bot + 30, 'java · runtime crash', [('java.lang.IllegalStateException:', FALSEC, 1), ('stream has already been', FALSEC, 1), ('operated upon or closed', FALSEC, 1)], a1 * k, FALSEC, fs=30, lh=46)
        if t > 17.47:
            k = eout(prog(t, 17.47, 17.8))
            panel(c, bot + 30, 'fix · a new stream each time', [[('names', ID), ('.stream', FN), ('().', PUN), ('count', FN), ('();', PUN), ('  // 3', MUTED)],
                                                               [('names', ID), ('.stream', FN), ('().', PUN), ('count', FN), ('();', PUN), ('  // 3', MUTED)]], a1 * k, fs=29, lh=52)
            if t > 18.34: badge(c, '✓', 960, bot + 30 + 128, TRUEC, eback(prog(t, 18.34, 18.6)) * a1, 34)

    # --- Rule 2 ---
    a2 = eout(prog(t, 19.63, 19.95)) * (1 - prog(t, 38.1, 38.4))
    if a2 > 0:
        rule_tag(c, 2, "Don't touch outside lists", FALSEC, a2, eback(prog(t, 19.93, 20.25)))
        fixed = t > 33.88
        third = S3F if fixed else S3
        bot = panel(c, P0, 'SideEffect.java', ([S2, third] if fixed else [S1, S2, third]), a2, fs=28, lh=50,
                    hl=(2, '    .forEach(', 'out::add') if (22.87 < t < 33.8) else ((1, '    .boxed()', '.toList') if t > 34.17 else None),
                    hl_col=FALSEC if not fixed else TRUEC)
        if 27.0 < t < 33.9:
            ra = eout(prog(t, 27.0, 27.3)) * (1 - prog(t, 33.6, 33.9))
            text(c, 'parallel · 5 real runs · expected 100,000', W / 2, bot + 60, F(INTER_SB, 26), MUTED, ra, 'c')
            for i, v in enumerate(RUNS):
                at = 28.0 + i * .7; k = eback(prog(t, at, at + .3))
                if k <= 0: continue
                y = bot + 120 + i * 76
                c.save(); c.translate(W / 2, y); c.scale(k, k)
                rrect(c, -330, -32, 330, 32, 16, P('#1C0A0E', .95 * ra)); rrect(c, -330, -32, 330, 32, 16, P(FALSEC, ra, stroke=2))
                text(c, f'run {i + 1}', -300, 11, F(INTER_SB, 26), MUTED, ra)
                text(c, f'size = {v:,}', 60, 13, F(MONO_B, 34), FALSEC, ra, 'c')
                text(c, '✗', 300, 13, F(INTER_BLK, 34), FALSEC, ra, 'r'); c.restore()
            if t > 32.95: badge(c, 'elements lost', 830, bot + 60 + 30, FALSEC, eback(prog(t, 32.95, 33.2)) * ra, 26)
        if fixed:
            fa = eout(prog(t, 34.0, 34.3)) * a2
            if t > 36.06:
                slam(c, 'size = 100,000', W / 2, bot + 160, 80, TRUEC, eback(prog(t, 36.06, 36.4)), fa, 14)
                text(c, 'toList() · 5 of 5 real runs', W / 2, bot + 240, F(INTER_SB, 28), MUTED, fa * eout(prog(t, 37.3, 37.6)), 'c')

    # --- Rule 3 ---
    a3 = eout(prog(t, 38.3, 38.6)) * (1 - prog(t, 43.5, 43.8))
    if a3 > 0:
        rule_tag(c, 3, 'End with a terminal op', TRUEC, a3, eback(prog(t, 38.57, 38.9)))
        done = t > 40.66
        bot = panel(c, P0, 'Pipeline.java', [T1, T2, T3F if done else T3], a3, fs=28, lh=50,
                    hl=(2, '    .map(String::toUpperCase)', '.toList') if done else None, hl_col=TRUEC)
        if t > 40.66: badge(c, '✓ terminal operation: now it runs', W / 2, bot + 70, TRUEC, eback(prog(t, 40.66, 40.95)) * a3, 28)
        if t > 42.23: text(c, 'without it → nothing runs at all', W / 2, bot + 170, F(INTER_B, 34), FALSEC, a3 * eout(prog(t, 42.23, 42.5)), 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 43.61, [('single use', STACK, 'new stream each time', 44.1), ('no side effects', FALSEC, 'toList() / collect()', 44.98),
                            ('terminal op', TRUEC, 'or nothing runs', 46.49)], None, None, None, 47.89, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
