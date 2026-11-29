"""L1 ch03: What put() really does. Verified on JDK 21: table is null before the first put; after it,
length 16 and threshold 12; put("apple", 1) returns null, put("apple", 2) returns 1; "apple" is in bucket 1."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch03.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    new=w('new'), null=w('null'), first=w('first'), sixteen=w('sixteen'), thr=w('threshold'), walk=w('walk'),
    compute=w('compute'), find=w('find'), empty=w('empty'), drop=w('drop'), chain=w('chain'), hash=w('hash', after=25),
    equal=w('equal'), replace=w('replace'), returns=w('returns'), put1=w('first', 2), null2=w('null', 2),
    again=w('again'), prev=w('previous'),
)
L = [
    ([('Map', KW), ('<String,Integer> m =', ID)], (T['new'], T['new'] + 0.9)),
    ([('    new', KW2), (' HashMap', KW), ('<>();', PUN)], (T['new'] + 0.9, T['new'] + 1.4)),
    ([('m.', ID), ('put', FN), ('(', PUN), ('"apple"', STR), (', ', PUN), ('1', NUM), (');', PUN)], (T['first'] + 0.2, T['first'] + 1.2)),
    ([('m.', ID), ('put', FN), ('(', PUN), ('"apple"', STR), (', ', PUN), ('2', NUM), (');', PUN)], (T['again'] - 0.6, T['again'] + 0.4)),
]
CONS = [(T['null'], [('table = ', MUTED), ('null', FALSEC)]),
        (T['thr'] + 0.5, [('length ', MUTED), ('16', NUM), ('  threshold ', MUTED), ('12', NUM)]),
        (T['null2'], [('put -> ', MUTED), ('null', TRUEC)]),
        (T['prev'], [('put -> ', MUTED), ('1', TRUEC), ('   (old value)', MUTED)])]
SFX = [(0.1, 'swell'), (T['null'], 'buzz'), (T['sixteen'], 'pop2'), (T['thr'], 'tick'), (T['walk'], 'whoosh'),
       (T['compute'], 'tick'), (T['find'], 'tick'), (T['empty'], 'tick'), (T['drop'], 'pop'), (T['chain'], 'tick'),
       (T['hash'], 'blip'), (T['equal'], 'blip'), (T['replace'], 'ding'), (T['null2'], 'blip'), (T['prev'], 'found')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ' and b > a: SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
CAPS = [
    (T['new'], T['first'] - 0.2, [('new HashMap', KW2), ('<>()', PUN), (': table is ', TXT), ('null', FALSEC)]),
    (T['first'], T['walk'] - 0.2, [('First put: ', TXT), ('16 buckets', STACK), (', threshold ', TXT), ('12', STACK)]),
    (T['walk'], T['returns'] - 0.2, [('Match = ', TXT), ('same hash', BLUE), (' AND ', TXT), ('equals()', POOL)]),
    (T['returns'], DUR - 0.4, [('put() returns the ', TXT), ('old value', STACK)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]
FLOW = [('hash(key)', 'compute', BLUE), ('index = hash & (n - 1)', 'find', STACK), ('bucket empty?', 'empty', TXT),
        ('walk the chain', 'chain', HEAP), ('same hash  AND  key.equals()', 'hash', POOL), ('replace value, return old', 'replace', TRUEC)]

def draw_stage(c, t):
    chapter_card(c, t, 3, 'What put() really does', 'Lazy table, hash, equals', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    code_panel(c, t, L, a0, 'Put.java')
    console_panel(c, t, CONS, a0, run_at=T['null'] - 0.3)

    # lazy table
    la = a0 * fade(t, T['new'], T['walk'], 0.3, 0.4)
    if la > 0:
        if t < T['sixteen']:
            na = la * prog(t, T['null'], T['null'] + 0.3)
            p = P(FALSEC, na, stroke=3); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            rrect(c, SX0 + 120, 330, SX1 - 120, 560, 24, p)
            text(c, 'table = null', (SX0 + SX1) / 2, 465, F(MONO_B, 56), FALSEC, na, 'c')
            text(c, 'no array yet', (SX0 + SX1) / 2, 620, F(INTER_SB, 30), MUTED, na, 'c')
        else:
            ga = la * eout(prog(t, T['sixteen'], T['sixteen'] + 0.5))
            eyebrow(c, 'table.length = 16', SX0, 250, STACK, ga)
            for row in range(2):
                buckets(c, SX0, 290 + row * 140, 8, cell=92, gap=12, a=ga, label=False)
                for i in range(8): text(c, str(i + row * 8), SX0 + 46 + i * 104, 290 + row * 140 + 118, F(MONO_R, 22), MUTED, ga, 'c')
            ta = la * eback(prog(t, T['thr'], T['thr'] + 0.5))
            if ta > 0: pill(c, 'threshold = 12', (SX0 + SX1) / 2, 640, F(MONO_B, 34), '#1B1300', STACK, min(1, ta), 'c', h=62)

    # put() flow
    fa = a0 * fade(t, T['walk'], T['returns'], 0.4, 0.4)
    if fa > 0:
        eyebrow(c, 'put(key, value)', SX0, 210, TXT, fa)
        for i, (label, wd, col) in enumerate(FLOW):
            at = T[wd]; on = t >= at
            ba = fa * (0.3 + 0.7 * prog(t, at, at + 0.3))
            y = 240 + i * 106; x = SX0 + 20
            rrect(c, x, y, x + 600, y + 78, 16, P(col, (0.16 if on else 0.04) * ba))
            rrect(c, x, y, x + 600, y + 78, 16, P(col if on else '#33406A', ba, stroke=3))
            text(c, label, x + 300, y + 50, F(MONO_B, 28), col if on else MUTED, ba, 'c')
            if i < len(FLOW) - 1: arrow(c, (x + 300, y + 80), (x + 300, y + 104), MUTED, 1, ba * 0.8, w=3)
        # yes branch: empty -> new Node
        da = fa * eback(prog(t, T['drop'], T['drop'] + 0.4))
        if da > 0:
            y = 240 + 2 * 106
            arrow(c, (SX0 + 622, y + 39), (SX0 + 672, y + 39), TRUEC, 1, min(1, da), w=4)
            text(c, 'yes', SX0 + 646, y + 22, F(INTER_SB, 22), TRUEC, min(1, da), 'c')
            rrect(c, SX0 + 680, y, SX1, y + 78, 16, P(TRUEC, 0.16 * min(1, da))); rrect(c, SX0 + 680, y, SX1, y + 78, 16, P(TRUEC, min(1, da), stroke=3))
            text(c, 'new Node', (SX0 + 680 + SX1) / 2, y + 50, F(MONO_B, 28), TRUEC, min(1, da), 'c')
            text(c, 'no', SX0 + 345, y + 98, F(INTER_SB, 22), FALSEC, min(1, da), 'l')

    # return value: apple = 1 -> 2
    ra = a0 * prog(t, T['returns'], T['returns'] + 0.4)
    if ra > 0:
        eyebrow(c, 'BUCKET 1', SX0, 230, TRUEC, ra)
        xs = buckets(c, SX0, 260, 8, cell=92, gap=12, a=ra, hi={1}, hi_col=TRUEC)
        v = 2 if t >= T['again'] + 0.3 else 1
        na = ra * prog(t, T['put1'], T['put1'] + 0.3)
        if na > 0:
            node_card(c, xs[1] - 60, 430, '"apple"', v, POOL, na, w=300, h=110)
        if t >= T['null2']:
            text(c, 'returns null', xs[1] + 270, 500, F(MONO_B, 34), TRUEC, ra * fade(t, T['null2'], T['again'], 0.3, 0.3))
        if t >= T['again'] + 0.3:
            ba = ra * eback(prog(t, T['again'] + 0.3, T['again'] + 0.7))
            text(c, 'returns 1', xs[1] + 270, 500, F(MONO_B, 34), STACK, min(1, ba), glow=10)
            text(c, '1 -> 2', xs[1] + 270, 560, F(MONO_R, 28), MUTED, min(1, ba))

finish(draw_stage, DUR, chapter_label='03 · WHAT PUT() REALLY DOES', caps=CAPS)
