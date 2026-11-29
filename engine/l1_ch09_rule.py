"""L1 ch09: The rule + end screen. Ends with ~6 s of end screen for YouTube end-screen elements."""
from wide import *

LEAD = 0.6
w = Words('l1_text/ch09.json', LEAD)
DUR = round(w.end + 6.5, 2)
BEAT = (LEAD, w('subscribe'))

RULES = [
    (w('hashcode'), [('hashCode()', FN), (' picks the ', TXT), ('bucket', STACK)]),
    (w('equals'), [('equals()', POOL), (' picks the ', TXT), ('key', POOL)]),
    (w('collisions'), [('Collisions form a ', TXT), ('chain', HEAP)]),
    (w('too'), [('Too many entries: ', TXT), ('resize', TRUEC)]),
    (w('long'), [('Long chain + big table: ', TXT), ('tree', FALSEC)]),
]
SUB = w('subscribe'); NEXT = w('next')
SFX = [(LEAD, 'swell')] + [(a, 'pop') for a, _ in RULES] + [(SUB, 'ding'), (NEXT, 'whoosh')]
CAPS = []

def draw_stage(c, t):
    ra = fade(t, 0, SUB, 0.4, 0.5)
    if ra > 0:
        rrect(c, 300, 150, 1620, 900, 32, P(PANEL, ra)); rrect(c, 300, 150, 1620, 900, 32, P(STACK, 0.6 * ra, stroke=3))
        text(c, 'THE RULE', W / 2, 260, F(INTER_BLK, 70), STACK, ra * prog(t, w('rule'), w('rule') + 0.3), 'c', glow=14)
        for i, (at, parts) in enumerate(RULES):
            la = ra * eout(prog(t, at, at + 0.4))
            rich(c, parts, W / 2, 380 + i * 104 - 12 * (1 - la), F(INTER_B, 54), la, 'c')
    ea = prog(t, SUB, SUB + 0.5)
    if ea > 0:
        text(c, 'HashMap, done.', W / 2, 250, F(INTER_BLK, 84), TXT, ea, 'c')
        sa = eback(prog(t, SUB, SUB + 0.5))
        c.save(); c.translate(W / 2, 360); c.scale(sa, sa)
        pill(c, 'SUBSCRIBE', 0, -40, F(INTER_BLK, 40), '#FFFFFF', FALSEC, ea, 'c', h=80, padx=40)
        c.restore()
        text(c, 'Send it to a friend preparing for interviews', W / 2, 470, F(INTER_SB, 34), MUTED, ea * prog(t, SUB + 1.0, SUB + 1.4), 'c')
        na = prog(t, NEXT, NEXT + 0.5)
        if na > 0:   # left: next deep dive card; right half left clear for YouTube end-screen elements
            rrect(c, 160, 560, 900, 900, 26, P(PANEL, na)); rrect(c, 160, 560, 900, 900, 26, P(POOL, na, stroke=3))
            text(c, 'NEXT DEEP DIVE', 200, 620, F(MONO_B, 28), POOL, na)
            text(c, 'Java Concurrency', 200, 720, F(INTER_BLK, 60), TXT, na)
            text(c, 'from zero', 200, 800, F(INTER_BLK, 60), STACK, na)
            text(c, 'Java.in60sec', 1390, 740, F(INTER_BLK, 56), TXT, na, 'c')
            text(c, 'Understand what happens under the hood.', 1390, 800, F(INTER_SB, 28), MUTED, na, 'c')

finish(draw_stage, DUR, chapter_label='09 · THE RULE', caps=CAPS)
