"""L1 ch08: Interview corner. Three question cards, each answer revealed on Om's first answer word."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch08.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

Q = [
    (w('one'), w('because'), w('two', after=w('modulo')),
     'Why is HashMap capacity always a power of two?',
     [[('index = hash ', TXT), ('& (n - 1)', OP)], [('equals ', TXT), ('hash % n', OP), (' only when n is a power of two', TXT)]]),
    (w('two', after=w('modulo')), w('they'), w('three', after=w('tree')),
     'Two keys, same hashCode. What happens?',
     [[('Same bucket, ', TXT), ('linked list', HEAP), (', ', TXT), ('equals()', POOL), (' picks the key', TXT)],
      [('8+ Nodes and 64+ buckets: ', TXT), ('red-black tree', FALSEC)]]),
    (w('three', after=w('tree')), w('its'), DUR + 1,
     'What is the load factor?',
     [[('0.75', STACK), (' by default', TXT)], [('size > capacity × 0.75: ', TXT), ('table doubles', TRUEC)]]),
]
SFX = [(0.1, 'swell'), (w('pause'), 'tick')] + [(q, 'pop') for q, *_ in Q] + [(a, 'ding') for _, a, *_ in Q]
CAPS = [(w('pause'), Q[0][0] - 0.1, [('Pause', STACK), (' and answer before I do', TXT)])]

def draw_stage(c, t):
    chapter_card(c, t, 8, 'Interview corner', 'Three questions they love', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    for i, (qs, ans, qe, qtext, lines) in enumerate(Q):
        a = fade(t, qs, qe, 0.4, 0.4)
        if a <= 0: continue
        s = eback(prog(t, qs, qs + 0.5))
        c.save(); c.translate(W / 2, 520); c.scale(lerp(0.92, 1, s), lerp(0.92, 1, s))
        rrect(c, -760, -330, 760, 330, 34, P(PANEL, a)); rrect(c, -760, -330, 760, 330, 34, P(STACK, a, stroke=3))
        pill(c, f'Q{i + 1}', -700, -280, F(INTER_BLK, 34), '#1B1300', STACK, a, h=60, padx=24)
        text(c, qtext, -700, -120, F(INTER_BLK, 50), TXT, a)
        if t < ans:   # thinking ring until the answer starts
            p = prog(t, qs, ans)
            r = skia.Rect.MakeXYWH(600, -300, 90, 90)
            c.drawArc(r, -90, 360 * (1 - p), False, P(STACK, a, stroke=8))
            text(c, 'think', 645, -150, F(INTER_SB, 26), MUTED, a, 'c')
        aa = a * prog(t, ans, ans + 0.4)
        if aa > 0:
            c.drawLine(-700, -40, 700, -40, P('#2A3656', aa, stroke=2))
            pill(c, 'ANSWER', -700, 10, F(INTER_BLK, 26), '#04201C', TRUEC, aa, h=50)
            for k, parts in enumerate(lines):
                la = a * prog(t, ans + 0.5 + 1.6 * k, ans + 0.9 + 1.6 * k)
                rich(c, parts, -700, 140 + k * 90, F(INTER_B, 44), la)
        c.restore()
    if t < Q[0][0]:
        pa = prog(t, LEAD + 0.2, LEAD + 0.6)
        text(c, 'INTERVIEW CORNER', W / 2, 450, F(INTER_BLK, 110), STACK, pa, 'c', glow=20)
        text(c, 'Pause the video. Answer first.', W / 2, 560, F(INTER_SB, 44), TXT, pa * prog(t, w('pause'), w('pause') + 0.4), 'c')

finish(draw_stage, DUR, chapter_label='08 · INTERVIEW CORNER', caps=CAPS)
