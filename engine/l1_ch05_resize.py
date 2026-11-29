"""L1 ch05: Resizing. Verified on JDK 21: after 12 entries capacity 16 / threshold 12; after 13, 32 / 24.
Split demo with real Integer keys 5, 21, 37 (all bucket 5 at 16): at 32, 5 and 37 stay in 5 (hash & 16 = 0),
21 moves to 21 (hash & 16 = 16). HashMap.newHashMap(1000) -> table 2048, threshold 1536 (JDK 19+)."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch05.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    resizing=w('resizing'), thr=w('threshold'), lf=w('load'), x16=w('sixteen'), put12=w('put'), still16=w('sixteen', 2),
    put13=w('thirteenth'), doubles=w('doubles'), t24=w('twenty'), every=w('every'), clever=w('clever'),
    stays=w('stays'), moves=w('moves'), bit=w('bit'), fast=w('fast'), thousand=w('thousand'), initial=w('initial'),
)
L = [
    ([('for', KW2), (' (', PUN), ('int', KW2), (' i = ', ID), ('1', NUM), ('; i <= ', ID), ('13', NUM), ('; i++)', ID)], (T['put12'] - 0.6, T['put12'] + 0.6)),
    ([('    m.', ID), ('put', FN), ('(i, i);', PUN)], (T['put12'] + 0.6, T['put12'] + 1.0)),
    ([('', ID)], (T['thousand'], T['thousand'])),
    ([('// JDK 19+', MUTED)], (T['thousand'] + 0.2, T['thousand'] + 0.6)),
    ([('HashMap.', KW), ('newHashMap', FN), ('(', PUN), ('1000', NUM), (');', PUN)], (T['initial'] - 0.2, T['initial'] + 0.8)),
]
CONS = [(T['still16'], [('12 entries: ', MUTED), ('cap 16', NUM), ('  thr 12', MUTED)]),
        (T['t24'], [('13 entries: ', MUTED), ('cap 32', TRUEC), ('  thr 24', MUTED)]),
        (T['initial'] + 0.9, [('newHashMap(1000): ', MUTED), ('cap 2048', TRUEC)])]
SFX = [(0.1, 'swell'), (T['x16'], 'tick'), (T['put13'], 'pop'), (T['doubles'], 'boom'), (T['t24'], 'ding'),
       (T['every'], 'whoosh'), (T['stays'], 'pop'), (T['moves'], 'pop2'), (T['bit'], 'blip'), (T['initial'], 'found')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ' and b > a: SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
SFX += [(lerp(T['put12'], T['still16'], i / 12), 'tick') for i in range(12)]
CAPS = [
    (T['resizing'], T['put13'] - 0.2, [('threshold = capacity ', TXT), ('× 0.75', STACK)]),
    (T['put13'], T['every'] - 0.2, [('13th entry: the table ', TXT), ('doubles', TRUEC)]),
    (T['every'], T['fast'] - 0.2, [('Each Node: ', TXT), ('same index', POOL), (' or ', TXT), ('index + 16', STACK)]),
    (T['fast'], DUR - 0.4, [('Know the size? ', TXT), ('Set it up front', TRUEC)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]

def grid(c, n, a, filled, y0=330):
    """n buckets in rows of 16 (cell 46). filled = how many show an entry dot."""
    for i in range(n):
        r, k = divmod(i, 16); x = SX0 + 20 + k * 52; y = y0 + r * 70
        on = i < filled
        rrect(c, x, y, x + 46, y + 46, 9, P(POOL if on else '#1A2442', (0.45 if on else 0.9) * a))
        rrect(c, x, y, x + 46, y + 46, 9, P(POOL if on else '#33406A', a, stroke=2))

def draw_stage(c, t):
    chapter_card(c, t, 5, 'Resizing', 'Threshold 12, then double', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    code_panel(c, t, L, a0, 'Resize.java')
    console_panel(c, t, CONS, a0, run_at=T['put12'])

    # threshold + fill + double
    ga = a0 * (1 - prog(t, T['every'] - 0.4, T['every']))
    if ga > 0:
        fa = ga * prog(t, T['thr'], T['thr'] + 0.4)
        rich(c, [('16', STACK), (' × ', TXT), ('0.75', STACK), (' = ', TXT), ('12', TRUEC)], (SX0 + SX1) / 2, 250, F(INTER_BLK, 64), fa, 'c')
        filled = int(12 * prog(t, T['put12'], T['still16'])) + (1 if t >= T['put13'] else 0)
        dbl = eio(prog(t, T['doubles'], T['doubles'] + 0.6))
        n = 16 + int(16 * dbl)
        grid(c, n, ga * prog(t, T['thr'], T['thr'] + 0.4), filled)
        cap = 32 if t >= T['doubles'] else 16; thr = 24 if t >= T['t24'] else 12
        text(c, f'entries {filled}', SX0 + 20, 520, F(MONO_B, 34), TXT, ga * prog(t, T['put12'], T['put12'] + 0.3))
        text(c, f'capacity {cap}   threshold {thr}', SX1 - 20, 520, F(MONO_B, 34), TRUEC if cap == 32 else STACK,
             ga * prog(t, T['lf'], T['lf'] + 0.4), 'r')
        if T['put13'] <= t < T['doubles'] + 0.6:
            text(c, '13 > 12', (SX0 + SX1) / 2, 640, F(INTER_BLK, 72), FALSEC, ga * eback(prog(t, T['put13'], T['put13'] + 0.4)), 'c', glow=14)

    # the split: bucket 5 -> 5 or 21
    sa = a0 * prog(t, T['every'], T['every'] + 0.4) * (1 - prog(t, T['fast'] - 0.3, T['fast'] + 0.1))
    if sa > 0:
        eyebrow(c, 'OLD: 16 BUCKETS', SX0, 220, MUTED, sa)
        rrect(c, SX0, 250, SX0 + 110, 330, 14, P(STACK, 0.3 * sa)); text(c, '5', SX0 + 55, 302, F(MONO_B, 30), STACK, sa, 'c')
        eyebrow(c, 'NEW: 32 BUCKETS', SX0, 520, TRUEC, sa)
        for lab, x in (('5', SX0), ('21', SX0 + 430)):
            rrect(c, x, 550, x + 110, 630, 14, P(TRUEC, 0.25 * sa)); text(c, lab, x + 55, 602, F(MONO_B, 30), TRUEC, sa, 'c')
        keys = [(5, False, SX0 + 130), (21, True, SX0 + 450), (37, False, SX0 + 230)]
        for i, (k, move, nx) in enumerate(keys):
            go = T['moves'] if move else T['stays']
            p = eio(prog(t, go, go + 0.8))
            x = lerp(SX0 + 140 + i * 120, nx + (0 if move else 0), p) + (130 if move else 0) * 0
            if move: x = lerp(SX0 + 140 + i * 120, SX0 + 560, p)
            elif k == 37: x = lerp(SX0 + 140 + i * 120, SX0 + 250, p)
            else: x = lerp(SX0 + 140 + i * 120, SX0 + 140, p)
            y = lerp(290, 590, p)
            c.drawCircle(x + 40, y, 40, P(PANEL, sa)); c.drawCircle(x + 40, y, 40, P(TRUEC if move and p > 0.99 else POOL, sa, stroke=3))
            text(c, str(k), x + 40, y + 11, F(MONO_B, 30), TXT, sa, 'c')
            ba = sa * prog(t, T['bit'], T['bit'] + 0.4)
            if ba > 0:
                bv = k & 16
                text(c, f'{k} & 16 = {bv}', SX0 + 20 + i * 290, 760, F(MONO_B, 30), TRUEC if bv else POOL, ba)
                text(c, 'move +16' if bv else 'stay', SX0 + 20 + i * 290, 806, F(INTER_SB, 26), TRUEC if bv else MUTED, ba)

    # tip: size it up front
    ta = a0 * prog(t, T['fast'], T['fast'] + 0.4)
    if ta > 0:
        text(c, 'Resizing is fast,', (SX0 + SX1) / 2, 320, F(INTER_BLK, 60), TXT, ta, 'c')
        text(c, 'but it is still work', (SX0 + SX1) / 2, 400, F(INTER_BLK, 60), STACK, ta, 'c')
        ka = ta * prog(t, T['thousand'], T['thousand'] + 0.4)
        if ka > 0:
            rrect(c, SX0 + 40, 500, SX1 - 40, 760, 22, P(PANEL, ka)); rrect(c, SX0 + 40, 500, SX1 - 40, 760, 22, P(TRUEC, ka, stroke=3))
            text(c, 'HashMap.newHashMap(1000)', (SX0 + SX1) / 2, 590, F(MONO_B, 40), TRUEC, ka, 'c')
            text(c, 'table 2048, threshold 1536: no resizes', (SX0 + SX1) / 2, 660, F(INTER_SB, 30), TXT, ka, 'c')
            text(c, 'Java 19+', (SX0 + SX1) / 2, 720, F(MONO_R, 24), MUTED, ka, 'c')

finish(draw_stage, DUR, chapter_label='05 · RESIZING', caps=CAPS)
