"""L1 ch02: From key to bucket. All numbers verified on JDK 21:
"apple".hashCode() = 93029210, spread = 93030097, index = 1 (also 93030097 % 16 = 1).
Spread demo: 65536 & 15 = 0 and 131072 & 15 = 0; after spread 65537 & 15 = 1, 131074 & 15 = 2."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch02.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

H_ = 93029210; SH = H_ >> 16; S_ = H_ ^ SH
B = lambda v: format(v, '032b')
T = dict(
    s1=w('step'), hc=w('hashcode'), h=w('ninety'), s2=w('step', 2), xors=w('xors'), shifted=w('shifted'),
    high=w('high'), low=w('low'), res=w('ninety', 2), s3=w('step', 3), andd=w('bitwise'), fifteen=w('fifteen'),
    lowest=w('lowest'), without=w('without'), crash=w('crash'), answer=w('answer'), b1=w('one', after=w('answer')),
    power=w('power'), modulo=w('modulo'),
)
L = [
    ([('int', KW2), (' h = ', ID), ('"apple"', STR), ('.', PUN), ('hashCode', FN), ('();', PUN)], (T['hc'], T['hc'] + 1.2)),
    ([('int', KW2), (' s = h ', ID), ('^', OP), (' (h ', ID), ('>>>', OP), (' 16', NUM), (');', PUN)], (T['xors'], T['xors'] + 1.4)),
    ([('int', KW2), (' i = s ', ID), ('&', OP), (' 15', NUM), (';', PUN)], (T['fifteen'], T['fifteen'] + 0.8)),
]
CONS = [(T['h'], [('h = ', MUTED), ('93029210', NUM)]), (T['res'], [('s = ', MUTED), ('93030097', NUM)]),
        (T['b1'], [('i = ', MUTED), ('1', TRUEC)])]
SFX = [(0.1, 'swell'), (T['s1'], 'pop'), (T['h'], 'blip'), (T['s2'], 'pop'), (T['shifted'], 'whoosh'), (T['res'], 'blip'),
       (T['s3'], 'pop'), (T['fifteen'], 'tick'), (T['lowest'], 'scan'), (T['crash'], 'buzz'), (T['b1'], 'ding'),
       (T['power'], 'pop2'), (T['modulo'], 'found')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ': SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
CAPS = [
    (T['s1'], T['s2'] - 0.2, [('Step 1: ', STACK), ('hashCode()', FN)]),
    (T['s2'], T['s3'] - 0.2, [('Step 2: mix the ', TXT), ('high bits', HEAP), (' into the ', TXT), ('low bits', POOL)]),
    (T['s3'], T['without'] - 0.2, [('Step 3: ', STACK), ('hash & (n - 1)', OP)]),
    (T['without'], T['answer'] - 0.2, [('No mixing? ', TXT), ('Same bucket', FALSEC)]),
    (T['answer'], T['power'] - 0.2, [('"apple" goes to ', TXT), ('bucket 1', TRUEC)]),
    (T['power'], DUR - 0.4, [('Capacity is always a ', TXT), ('power of two', STACK)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]
BX = SX0 + 70   # left edge of the 32 bit cells (32 x 24 = 768 px)

def draw_stage(c, t):
    chapter_card(c, t, 2, 'From key to bucket', 'hashCode, spread, index', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    code_panel(c, t, L, a0, 'Bucket.java')
    console_panel(c, t, CONS, a0, run_at=T['h'] - 0.3)

    # top: the three 32-bit rows
    up = a0 * (1 - prog(t, T['without'] - 0.4, T['without']))
    if up > 0:
        st = 'STEP 01 · HASHCODE' if t < T['s2'] else ('STEP 02 · SPREAD' if t < T['s3'] else 'STEP 03 · INDEX')
        eyebrow(c, st, SX0, 200, STACK, up * prog(t, T['s1'], T['s1'] + 0.3))
        hi_hl = set(range(16, 32)) if T['high'] <= t < T['res'] else (set(range(16)) if T['low'] <= t < T['res'] else None)
        ra = up * prog(t, T['h'], T['h'] + 0.4)
        if ra > 0: bits_row(c, BX, 270, B(H_), TXT, ra, hi=hi_hl, hi_col=HEAP if t < T['low'] else POOL, label='h')
        sa = up * eout(prog(t, T['shifted'], T['shifted'] + 0.6))
        if sa > 0:
            bits_row(c, BX + 16 * 24 * (1 - sa) * 0, 320, B(SH), HEAP, sa, label='h>>>16')
            c.drawLine(BX, 336, BX + 768, 336, P(MUTED, sa * 0.6, stroke=2))
        xa = up * prog(t, T['res'], T['res'] + 0.4)
        if xa > 0:
            low4 = {0, 1, 2, 3} if t >= T['lowest'] else None
            bits_row(c, BX, 376, B(S_), STACK, xa, hi=low4, hi_col=TRUEC, label='s')
        ma = up * prog(t, T['fifteen'], T['fifteen'] + 0.4)
        if ma > 0:
            bits_row(c, BX, 440, B(15), MUTED, ma, hi={0, 1, 2, 3}, hi_col=TRUEC, label='& 15')
            text(c, '= 1', BX + 768, 500, F(MONO_B, 34), TRUEC, up * prog(t, T['lowest'] + 0.5, T['lowest'] + 0.9), 'r')
        # bucket row under it
        ba = up * prog(t, T['andd'], T['andd'] + 0.4)
        if ba > 0:
            buckets(c, SX0 + 20, 600, 8, cell=88, gap=16, a=ba, hi={1} if t > T['lowest'] + 0.5 else None, hi_col=TRUEC)
            text(c, '... 15', SX1, 590, F(MONO_R, 22), MUTED, ba, 'r')

    # without mixing: two keys, same low bits
    da = fade(t, T['without'], T['answer'], 0.4, 0.4)
    if da > 0:
        eyebrow(c, 'WITHOUT THE MIXING STEP', SX0, 220, FALSEC, da)
        rows = [('65536 & 15', '0', FALSEC), ('131072 & 15', '0', FALSEC)]
        for i, (l, r, col) in enumerate(rows):
            y = 310 + i * 80
            text(c, l, SX0 + 40, y, F(MONO_B, 40), TXT, da); text(c, '= ' + r, SX0 + 520, y, F(MONO_B, 40), col, da)
        ca = da * prog(t, T['crash'], T['crash'] + 0.4)
        if ca > 0:
            text(c, 'same bucket: collision', SX0 + 40, 500, F(INTER_B, 36), FALSEC, ca)
            eyebrow(c, 'WITH SPREAD', SX0, 600, TRUEC, ca)
            for i, (l, r) in enumerate([('65537 & 15', '1'), ('131074 & 15', '2')]):
                y = 680 + i * 70
                text(c, l, SX0 + 40, y, F(MONO_B, 36), TXT, ca); text(c, '= ' + r, SX0 + 520, y, F(MONO_B, 36), TRUEC, ca)

    # answer: bucket 1, then power of two
    aa = fade(t, T['answer'], DUR + 1, 0.4, 0.4)
    if aa > 0:
        eyebrow(c, '"apple"  ->  BUCKET 1', SX0, 220, TRUEC, aa)
        xs = buckets(c, SX0 + 20, 260, 8, cell=88, gap=16, a=aa, hi={1}, hi_col=TRUEC)
        key_chip(c, '"apple"', xs[1], 440, POOL, aa * eback(prog(t, T['answer'], T['answer'] + 0.5)), 0.8)
        pa = aa * prog(t, T['power'], T['power'] + 0.4)
        if pa > 0:
            rrect(c, SX0, 520, SX1, 860, 22, P(PANEL, pa)); rrect(c, SX0, 520, SX1, 860, 22, P(STACK, pa, stroke=3))
            text(c, 'n = 16   ->   n - 1 = 1111 (binary)', SX0 + 40, 600, F(MONO_B, 34), STACK, pa)
            ma = pa * prog(t, T['modulo'], T['modulo'] + 0.4)
            text(c, 'hash & (n - 1)  ==  hash % n', SX0 + 40, 690, F(MONO_B, 34), TXT, ma)
            text(c, '93030097 & 15 = 1    93030097 % 16 = 1', SX0 + 40, 770, F(MONO_R, 28), TRUEC, ma)
            text(c, 'only when n is a power of two', SX0 + 40, 830, F(INTER_SB, 26), MUTED, ma)

finish(draw_stage, DUR, chapter_label='02 · FROM KEY TO BUCKET', caps=CAPS)
