"""L1 ch01: Why HashMap is fast. Beats keyed to Om's word times (l1_text/ch01.json), 2 s chapter card first.
Code shown is the real field and Node class from OpenJDK 21 java.util.HashMap."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch01.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    scan=(w('list'), w('worst', end=True)), promise=w('promise'), jump=w('straight'),
    arr=w('array'), slot=w('slot'), bucket=w('bucket'), node=w('node'), four=w('four'),
    f_hash=w('hash'), f_key=w('key', 2), f_val=w('value'), f_next=w('next'), matters=w('matters'),
)
L = [
    ([('transient', KW2), (' Node', KW), ('<K,V>[] ', PUN), ('table', ID), (';', PUN)], (T['arr'], T['arr'] + 1.4)),
    ([('static class', KW2), (' Node', KW), ('<K,V> {', PUN)], (T['node'], T['node'] + 1.0)),
    ([('  final int', KW2), (' hash', ID), (';', PUN)], (T['f_hash'], T['f_hash'] + 0.5)),
    ([('  final', KW2), (' K', KW), (' key', ID), (';', PUN)], (T['f_key'], T['f_key'] + 0.5)),
    ([('  V', KW), (' value', ID), (';', PUN)], (T['f_val'], T['f_val'] + 0.5)),
    ([('  Node', KW), ('<K,V> ', PUN), ('next', STACK), (';', PUN)], (T['f_next'], T['f_next'] + 0.6)),
    ([('}', PUN)], (T['f_next'] + 0.6, T['f_next'] + 0.7)),
]
SFX = [(0.1, 'swell'), (T['scan'][0], 'scan'), (T['jump'], 'whoosh'), (T['jump'] + 0.5, 'ding'), (T['arr'], 'pop'),
       (T['bucket'], 'tick'), (T['node'], 'pop2'), (T['f_hash'], 'blip'), (T['f_key'], 'blip'), (T['f_val'], 'blip'),
       (T['f_next'], 'blip'), (T['matters'], 'found')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ' and b > a: SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))

CAPS = [
    (T['scan'][0], T['promise'] - 0.2, [('A list checks ', TXT), ('one by one', FALSEC)]),
    (T['promise'], T['arr'] - 0.3, [('HashMap: ', TXT), ('jump straight to the key', POOL)]),
    (T['arr'], T['node'] - 0.2, [('Inside: a plain ', TXT), ('array of buckets', STACK)]),
    (T['node'], T['matters'] - 0.2, [('Each entry is a ', TXT), ('Node', POOL)]),
    (T['matters'], DUR - 0.4, [('Remember ', TXT), ('next', STACK), ('. We\'ll need it.', TXT)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]

def draw_stage(c, t):
    chapter_card(c, t, 1, 'Why HashMap is fast', 'One jump, not a search', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)

    # 1. list scan vs one jump (top half of the stage)
    ta = a0 * (1 - prog(t, T['arr'] - 0.5, T['arr']))
    if ta > 0:
        eyebrow(c, 'LIST  ·  O(n)', SX0, 210, FALSEC, ta)
        sp = prog(t, *T['scan'])
        for i in range(8):
            l = SX0 + i * 104
            on = int(sp * 8) == i and sp < 1
            rrect(c, l, 240, l + 92, 320, 12, P(FALSEC if on else '#1A2442', (0.5 if on else 0.9) * ta))
            text(c, str(i), l + 46, 292, F(MONO_R, 26), TXT if on else MUTED, ta, 'c')
        cnt = int(lerp(0, 1_000_000, eio(sp)))
        text(c, f'checks: {cnt:,}', SX1, 210, F(MONO_B, 28), FALSEC, ta, 'r')
        pa = ta * prog(t, T['promise'] - 0.2, T['promise'] + 0.3)
        if pa > 0:
            eyebrow(c, 'HASHMAP  ·  O(1)', SX0, 470, TRUEC, pa)
            xs = buckets(c, SX0, 500, 8, cell=92, gap=12, a=pa, hi={5} if t > T['jump'] + 0.5 else None, hi_col=TRUEC)
            key_chip(c, '"apple"', SX0 + 110, 700, POOL, pa, 0.8)
            arrow(c, (SX0 + 180, 680), (xs[5], 600), TRUEC, eio(prog(t, T['jump'], T['jump'] + 0.5)), pa, w=6, bend=0.25)

    # 2. the table array + Node card
    aa = prog(t, T['arr'] - 0.2, T['arr'] + 0.3)
    if aa > 0:
        code_panel(c, t, L, aa, 'HashMap.java  (OpenJDK 21)')
        eyebrow(c, 'table[ ]', SX0, 210, STACK, aa)
        hi = {3} if t > T['bucket'] else None
        for row in range(2):
            buckets(c, SX0, 240 + row * 130, 8, cell=92, gap=12, a=aa * eout(prog(t, T['arr'] + row * 0.15, T['arr'] + 0.5 + row * 0.15)),
                    hi={i - row * 8 for i in (hi or set()) if row * 8 <= i < row * 8 + 8} or None, label=False)
            for i in range(8):
                text(c, str(i + row * 8), SX0 + 46 + i * 104, 240 + row * 130 + 118, F(MONO_R, 22), MUTED, aa, 'c')
        if t > T['bucket']: text(c, 'bucket', SX0 + 3 * 104 + 46, 220, F(INTER_B, 26), STACK, aa * prog(t, T['bucket'], T['bucket'] + 0.3), 'c')
        na = eback(prog(t, T['node'], T['node'] + 0.5))
        if na > 0:
            x, y = SX0 + 40, 560; wcard = 780
            rrect(c, x, y, x + wcard, y + 180, 20, P(PANEL, min(1, na))); rrect(c, x, y, x + wcard, y + 180, 20, P(POOL, min(1, na), stroke=3))
            text(c, 'Node', x + 24, y - 16, F(INTER_B, 30), POOL, min(1, na))
            fields = [('hash', T['f_hash'], BLUE), ('key', T['f_key'], POOL), ('value', T['f_val'], TXT), ('next', T['f_next'], STACK)]
            for i, (name, at, col) in enumerate(fields):
                fa = eback(prog(t, at, at + 0.4))
                if fa <= 0: continue
                fx = x + 20 + i * 190
                glow = 0.6 + 0.4 * math.sin(t * 6) if (name == 'next' and t > T['matters']) else 0
                rrect(c, fx, y + 30, fx + 172, y + 150, 14, P(col, (0.14 + 0.3 * glow) * min(1, fa)))
                rrect(c, fx, y + 30, fx + 172, y + 150, 14, P(col, min(1, fa), stroke=3))
                text(c, name, fx + 86, y + 102, F(MONO_B, 36), col, min(1, fa), 'c')
            if t > T['matters']:
                ga = eout(prog(t, T['matters'], T['matters'] + 0.6))
                arrow(c, (x + 20 + 3 * 190 + 86, y + 150), (x + 20 + 3 * 190 + 86, y + 300), STACK, ga, 1, w=6)
                text(c, 'another Node?', x + 20 + 3 * 190 + 86, y + 340, F(INTER_SB, 28), STACK, ga, 'c')

finish(draw_stage, DUR, chapter_label='01 · WHY HASHMAP IS FAST', caps=CAPS)
