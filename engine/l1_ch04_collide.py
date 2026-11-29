"""L1 ch04: Collisions. Verified on JDK 21: "Aa" and "BB" both hash to 2112, both index 0 in 16 buckets,
get("Aa") = 1 and get("BB") = 2."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch04.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    keys=w('keys'), h2112=w('two', 2), same=w('same'), zero=w('zero'), coll=w('collision'), second=w('second'),
    linked=w('linked'), nxt=w('next'), lst=w('list'), get=w('get'), bz=w('zero', 3), hashes=w('hashes'),
    equals=w('equals'), right=w('right'), one=w('one', after=w('value')), two=w('two', after=w('value')),
    agree=w('agree'), wrong=w('wrong'), reel=w('reel'), problem=w('problem'), collide=w('collide'),
    long=w('long'), linear=w('linear'),
)
L = [
    ([('m.', ID), ('put', FN), ('(', PUN), ('"Aa"', STR), (', ', PUN), ('1', NUM), (');', PUN)], (T['keys'], T['keys'] + 0.8)),
    ([('m.', ID), ('put', FN), ('(', PUN), ('"BB"', STR), (', ', PUN), ('2', NUM), (');', PUN)], (T['keys'] + 0.9, T['keys'] + 1.7)),
    ([('m.', ID), ('get', FN), ('(', PUN), ('"Aa"', STR), (');', PUN)], (T['get'] - 0.4, T['get'] + 0.3)),
    ([('m.', ID), ('get', FN), ('(', PUN), ('"BB"', STR), (');', PUN)], (T['get'] + 0.4, T['get'] + 1.1)),
]
CONS = [(T['h2112'], [('hash ', MUTED), ('2112', NUM), (' / ', MUTED), ('2112', NUM)]),
        (T['zero'], [('index ', MUTED), ('0', NUM), (' / ', MUTED), ('0', NUM)]),
        (T['one'], [('get(Aa) = ', MUTED), ('1', TRUEC)]),
        (T['two'], [('get(BB) = ', MUTED), ('2', TRUEC)])]
SFX = [(0.1, 'swell'), (T['h2112'], 'blip'), (T['zero'], 'pop'), (T['coll'], 'buzz'), (T['second'], 'pop2'),
       (T['linked'], 'whoosh'), (T['get'], 'tick'), (T['hashes'], 'blip'), (T['equals'], 'buzz'), (T['right'], 'ding'),
       (T['agree'], 'pop'), (T['wrong'], 'buzz'), (T['problem'], 'swell'), (T['linear'], 'down')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ': SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
CAPS = [
    (T['keys'], T['coll'] - 0.2, [('Same hash = ', TXT), ('same bucket', STACK)]),
    (T['coll'], T['get'] - 0.2, [('A collision: the Nodes form a ', TXT), ('linked list', HEAP)]),
    (T['get'], T['agree'] - 0.2, [('Same hash first, then ', TXT), ('equals()', POOL), (' picks the key', TXT)]),
    (T['agree'], T['problem'] - 0.2, [('equals()', POOL), (' and ', TXT), ('hashCode()', FN), (' must agree', TXT)]),
    (T['problem'], DUR - 0.4, [('Long chain = ', TXT), ('slow linear scan', FALSEC)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]
BXL, BY0, CELL = SX0 + 10, 190, 78
N1X, N2X, NY, NW = SX0 + 140, SX0 + 470, 190, 270

def draw_stage(c, t):
    chapter_card(c, t, 4, 'Collisions', 'Same bucket, different keys', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    code_panel(c, t, L, a0, 'Collide.java')
    console_panel(c, t, CONS, a0, run_at=T['h2112'] - 0.3)

    ca = a0 * (1 - prog(t, T['problem'] - 0.4, T['problem']))
    if ca > 0:
        # vertical bucket column 0..7
        for i in range(8):
            y = BY0 + i * (CELL + 8); on = i == 0 and t >= T['zero']
            rrect(c, BXL, y, BXL + CELL, y + CELL, 12, P(STACK if on else '#1A2442', (0.35 if on else 0.9) * ca))
            rrect(c, BXL, y, BXL + CELL, y + CELL, 12, P(STACK if on else '#33406A', ca, stroke=3 if on else 2))
            text(c, str(i), BXL + CELL / 2, y + 50, F(MONO_R, 26), STACK if on else MUTED, ca, 'c')
        cy = NY + 38
        n1 = ca * eback(prog(t, T['zero'], T['zero'] + 0.5))
        if n1 > 0:
            arrow(c, (BXL + CELL, cy), (N1X - 4, cy), STACK, min(1, n1), ca, w=4)
            node_card(c, N1X, NY - 4, '"Aa"', 1, POOL, min(1, n1), w=NW, h=86, hash_txt='hash 2112',
                      next_glow=1.0 if T['nxt'] <= t < T['lst'] else 0.0)
        n2 = ca * eback(prog(t, T['second'], T['second'] + 0.5))
        if n2 > 0:
            node_card(c, N2X, NY - 4, '"BB"', 2, BLUE, min(1, n2), w=NW, h=86, hash_txt='hash 2112')
            arrow(c, (N1X + NW - 30, cy), (N2X - 4, cy), STACK, eio(prog(t, T['linked'], T['linked'] + 0.5)), ca, w=4)
        if t >= T['coll']:
            text(c, 'COLLISION', N1X, NY + 150, F(INTER_BLK, 44), FALSEC, ca * fade(t, T['coll'], T['get'], 0.3, 0.3), glow=12)
        # get("BB"): check each node
        if t >= T['get']:
            ga = ca * prog(t, T['get'], T['get'] + 0.3)
            text(c, 'get("BB")', N1X, NY + 220, F(MONO_B, 34), TXT, ga)
            rows = [(N1X, T['hashes'], True, T['equals'], False), (N2X, T['right'] - 0.6, True, T['right'], True)]
            for x, th, hok, te, eok in rows:
                if t >= th:
                    k = eback(prog(t, th, th + 0.3))
                    text(c, 'hash', x + 20, NY + 150, F(MONO_B, 28), TXT, ga)
                    (check if hok else cross)(c, x + 120, NY + 140, 30 * min(1, k), TRUEC if hok else FALSEC, ga)
                if t >= te:
                    k = eback(prog(t, te, te + 0.3))
                    text(c, 'equals', x + 150, NY + 150, F(MONO_B, 28), TXT, ga)
                    (check if eok else cross)(c, x + 270, NY + 140, 30 * min(1, k), TRUEC if eok else FALSEC, ga)
        # contract card
        ka = ca * prog(t, T['agree'], T['agree'] + 0.4)
        if ka > 0:
            x0, y0 = N1X, 560
            rrect(c, x0, y0, SX1, y0 + 290, 22, P(PANEL, ka)); rrect(c, x0, y0, SX1, y0 + 290, 22, P(POOL, ka, stroke=3))
            text(c, 'THE CONTRACT', x0 + 30, y0 + 54, F(MONO_B, 26), POOL, ka)
            text(c, 'a.equals(b)  ->  same hashCode()', x0 + 30, y0 + 116, F(MONO_B, 32), TXT, ka)
            wa = ka * prog(t, T['wrong'], T['wrong'] + 0.4)
            text(c, 'Break it: wrong bucket, key never found', x0 + 30, y0 + 180, F(INTER_SB, 30), FALSEC, wa)
            ra = ka * prog(t, T['reel'], T['reel'] + 0.4)
            if ra > 0: pill(c, 'Short: equals() & hashCode()', x0 + 30, y0 + 210, F(INTER_SB, 26), '#04201C', POOL, ra, h=54)

    # long chain -> linear scan
    la = a0 * prog(t, T['problem'], T['problem'] + 0.4)
    if la > 0:
        eyebrow(c, 'ONE BUCKET, MANY KEYS', SX0, 240, FALSEC, la)
        n = 2 + int(6 * eio(prog(t, T['collide'], T['long'] + 0.4)))
        rrect(c, SX0, 300, SX0 + 80, 380, 12, P(STACK, 0.35 * la)); text(c, '0', SX0 + 40, 352, F(MONO_R, 26), STACK, la, 'c')
        scan = prog(t, T['linear'] - 0.8, T['linear'] + 0.6)
        for i in range(n):
            x = SX0 + 110 + i * 92
            on = 0 < scan < 1 and int(scan * n) == i
            c.drawCircle(x + 36, 340, 34, P(FALSEC if on else PANEL, la))
            c.drawCircle(x + 36, 340, 34, P(FALSEC if on else HEAP, la, stroke=3))
            text(c, str(i + 1), x + 36, 350, F(MONO_B, 28), TXT, la, 'c')
            if i < n - 1: arrow(c, (x + 70, 340), (x + 90, 340), HEAP, 1, la, w=3)
        if t >= T['linear']:
            ba = la * eback(prog(t, T['linear'], T['linear'] + 0.4))
            pill(c, 'O(1)  ->  O(n)', (SX0 + SX1) / 2, 520, F(MONO_B, 52), '#2A0A0A', FALSEC, min(1, ba), 'c', h=84, padx=34)

finish(draw_stage, DUR, chapter_label='04 · COLLISIONS', caps=CAPS)
