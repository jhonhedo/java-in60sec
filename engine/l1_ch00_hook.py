"""Long-form L1 HashMap Internals, chapter 0: Hook (16:9).
Beats are keyed to Om's word times (l1_text/ch00.json from align_json.py).
Every number shown is real: "Aa".hashCode() and "BB".hashCode() are both 2112 on JDK 21.
"""
from wide import *

w = Words('l1_text/ch00.json', 0.0)
DUR = round(w.end + 1.0, 2)
BEAT = (w('by'), DUR - 1)

_ev = [lerp(w('every'), w('trees'), i / 6) for i in range(7)]
T = dict(
    chipA=w('capital'), chipB=w('capital', 2),
    l1=(w('ask'), w('hashcode')), l2=(w('hashcode'), w('same')), run=w('same') - 0.2, out1=w('number'), out2=w('two', 2),
    merge=(w('two', 2), w('twelve')), slam=w('twelve'),
    bk=(w('how'), w('how') + 0.8), drop=(w('apart'), w('apart') + 1.0), q=w('apart') + 1.0,
    title=(w('by'), w('everything') - 0.2), items=_ev,
    badge=(w('everything'), DUR - 0.2),
)

SFX = []
def type_ev(rng, s):
    n = len(s)
    for i in range(n):
        if s[i] != ' ': SFX.append((rng[0] + (i + 1) / n * (rng[1] - rng[0]), 'key'))

L1 = [('"Aa"', STR), ('.', PUN), ('hashCode', FN), ('()', PUN)]
L2 = [('"BB"', STR), ('.', PUN), ('hashCode', FN), ('()', PUN)]
LINES = [(L1, T['l1']), (L2, T['l2'])]
for toks, rng in LINES: type_ev(rng, ''.join(s for s, _ in toks))
SFX += [(T['chipA'], 'pop'), (T['chipB'], 'pop2'), (T['run'], 'tick'), (T['out1'], 'blip'), (T['out2'], 'blip'),
        (T['merge'][0], 'whoosh'), (T['slam'], 'boom'), (T['bk'][0], 'swell'), (T['drop'][0], 'whoosh'),
        (T['q'], 'buzz'), (T['title'][0], 'swell'), (T['badge'][0], 'ding')]
SFX += [(x, 'tick') for x in T['items']]

CAPS = [
    (0.2, w('ask') - 0.1, [('Two ', TXT), ('different', POOL), (' keys', TXT)]),
    (w('ask'), w('two', 2) - 0.1, [('Ask Java for their ', TXT), ('hashCode()', FN)]),
    (w('two', 2), w('so') - 0.1, [('Same number. ', TXT), ('2112', STACK), ('. Both.', TXT)]),
    (w('so'), w('by') - 0.3, [('So how does HashMap ', TXT), ('keep them apart', FALSEC), ('?', TXT)]),
    (w('everything'), DUR - 0.2, [('Every output: a real run on ', TXT), ('OpenJDK 21', TRUEC)]),
]

CHAPTERS = ['Why HashMap is fast', 'From key to bucket', 'What put() really does', 'Collisions',
            'Resizing', 'Treeify: chain to tree', 'Three traps']

SX0, SX1 = STAGE_R[0], STAGE_R[2]
SCX = (SX0 + SX1) / 2
A_POS, B_POS = (SCX - 190, 330), (SCX + 190, 330)

def draw_stage(c, t):
    stage_a = 1 - eio(prog(t, T['title'][0] - 0.4, T['title'][0]))
    if stage_a > 0:
        # left column: real code + real console
        code_panel(c, t, LINES, stage_a, 'HashCodes.java')
        console_panel(c, t, [(T['out1'], [('2112', NUM)]), (T['out2'], [('2112', NUM)])], stage_a, run_at=T['run'])

        # right column: two key chips that collapse onto one hash
        m = eio(prog(t, *T['merge']))
        for (s, pos, at, col) in [('"Aa"', A_POS, T['chipA'], POOL), ('"BB"', B_POS, T['chipB'], BLUE)]:
            ca = eback(prog(t, at, at + 0.45)) * stage_a
            if ca <= 0: continue
            key_chip(c, s, pos[0], pos[1], col, min(1, ca), scale=1.25 * min(1, ca) + 0.0001)
            if m > 0: arrow(c, (pos[0], pos[1] + 50), (SCX, 470), col, m, stage_a, w=5, bend=0.12 if pos is A_POS else -0.12)
        if t >= T['slam']:
            sp = eback(prog(t, T['slam'], T['slam'] + 0.4)); sh = math.sin(t * 60) * 10 * (1 - prog(t, T['slam'], T['slam'] + 0.5))
            c.save(); c.translate(SCX + sh, 545); c.scale(sp, sp)
            text(c, '2112', 0, 40, F(MONO_B, 132), STACK, stage_a, 'c', glow=26)
            c.restore()

        # bucket row: both keys head for bucket 0
        ba = eout(prog(t, *T['bk'])) * stage_a
        if ba > 0:
            xs = buckets(c, SX0 + 18, 760, 8, cell=88, gap=18, a=ba, hi={0} if t >= T['drop'][1] else None, label=True)
            text(c, '... 16 buckets', SX1 - 4, 742, F(MONO_R, 22), MUTED, ba, 'r')
            d = eio(prog(t, *T['drop']))
            if d > 0:
                arrow(c, (SCX - 40, 660), (xs[0] + 10, 752), STACK, d, ba, w=5, bend=-0.18)
                if t >= T['drop'][1]:
                    ia = eout(prog(t, T['drop'][1], T['drop'][1] + 0.3)) * ba
                    text(c, '"Aa"', xs[0], 796, F(MONO_B, 22), POOL, ia, 'c')
                    text(c, '"BB"', xs[0], 822, F(MONO_B, 22), BLUE, ia, 'c')
            if t >= T['q']:
                qa = eback(prog(t, T['q'], T['q'] + 0.4))
                text(c, '?', xs[0] + 150, 712, F(INTER_BLK, 96), FALSEC, ba * min(1, qa), 'c', glow=18)

    # title card with the chapter list
    ta = fade(t, *T['title'], 0.5, 0.6)
    if ta > 0:
        s = eback(prog(t, T['title'][0], T['title'][0] + 0.6))
        c.save(); c.translate(W / 2, 270); c.scale(lerp(0.9, 1, s), lerp(0.9, 1, s))
        text(c, 'HASHMAP', 0, 0, F(INTER_BLK, 150), TXT, ta, 'c')
        text(c, 'INTERNALS', 0, 140, F(INTER_BLK, 150), STACK, ta, 'c', glow=20)
        c.restore()
        f = F(INTER_SB, 34)
        for i, (name, at) in enumerate(zip(CHAPTERS, T['items'])):
            ia = ta * eout(prog(t, at, at + 0.4))
            col, row = i // 4, i % 4
            x = 480 + col * 560; y = 600 + row * 78 - 14 * (1 - ia)
            text(c, f'{i + 1:02d}', x, y, F(MONO_B, 30), POOL, ia)
            text(c, name, x + 56, y, f, TXT, ia)

    # "real output" badge
    ga = fade(t, *T['badge'], 0.4, 0.5)
    if ga > 0:
        s = eback(prog(t, T['badge'][0], T['badge'][0] + 0.5))
        c.save(); c.translate(W / 2, 520); c.scale(s, s)
        rrect(c, -430, -95, 430, 95, 30, P(PANEL, ga)); rrect(c, -430, -95, 430, 95, 30, P(TRUEC, ga, stroke=3))
        text(c, 'javac  +  java  ·  JDK 21', 0, -12, F(MONO_B, 44), TRUEC, ga, 'c', glow=10)
        text(c, 'No fake output. Run it yourself.', 0, 50, F(INTER_SB, 32), TXT, ga, 'c')
        c.restore()

finish(draw_stage, DUR, chapter_label='00 · HOOK', caps=CAPS)
