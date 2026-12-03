"""Interview Q 02: HashMap vs Hashtable vs ConcurrentHashMap. Old look + safe margins. Times = Om's word times in eps/iq02/voice.mp3.
Real data (IDE-Lab/verification/iq02/NullKeys.java, JDK 21): put(null, 1) ->
'HashMap: ok, size = 1', 'Hashtable: NullPointerException', 'ConcurrentHashMap: NullPointerException'."""
import math
from oldsafe import *

DUR = 33.5
SFX = []
TAG, TAGC = 'INTERVIEW Q', STACK
CARDS = [  # name, colour, t0, rows [(text, ok, t)]
    ('HashMap', POOL, 5.59, [('fast', True, 6.36), ('not thread-safe', False, 7.04), ('allows one null key', True, 8.57)]),
    ('Hashtable', MUTED, 9.94, [('thread-safe', True, 10.74), ('locks the WHOLE map on every call', False, 11.76), ('legacy', False, 14.16)]),
    ('ConcurrentHashMap', TRUEC, 14.99, [('thread-safe', True, 16.19), ('locks only the bucket it writes', True, 17.04), ('reads never block', True, 19.16)]),
]
CAPS = [
    (5.55, 9.9, [('HashMap', POOL), (': fast, not thread-safe', TXT)]),
    (9.94, 14.95, [('Hashtable', MUTED), (': one lock for everything', TXT)]),
    (14.99, 20.6, [('ConcurrentHashMap', TRUEC), (': lock per bucket', TXT)]),
    (20.69, 25.85, [('null key', STACK), (' → NullPointerException', FALSEC)]),
]
SFX += [(0.2, 'pop'), (1.47, 'pop2'), (2.17, 'pop2'), (3.14, 'pop2'), (4.42, 'boom'), (5.2, 'whoosh'), (5.5, 'swell'),
        (9.94, 'whoosh'), (11.76, 'boom'), (14.99, 'whoosh'), (17.04, 'pop'), (20.69, 'swell'), (21.3, 'ding'),
        (22.19, 'buzz'), (22.93, 'buzz'), (25.9, 'swell'), (26.51, 'pop'), (28.12, 'pop')]
for _, _, _, rows in CARDS: SFX += [(t_, 'tick') for _, _, t_ in rows]
BEAT = (5.6, 25.7)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 5.4) =================
    ho = 1 - eio(prog(t, 5.0, 5.45))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · INTERVIEW Q', W / 2, 340, STACK, eback(prog(t, 0.0, 0.35)), 36)
        for j, (n, col, at) in enumerate((('HashMap', POOL, 1.47), ('Hashtable', MUTED, 2.17), ('ConcurrentHashMap', TRUEC, 3.14))):
            slam(c, n, W / 2, 600 + j * 150, 86, col, eback(prog(t, at, at + .3)), ho, 12)
        if t > 4.42: slam(c, "What's the difference?", W / 2, 1150, 72, STACK, eback(prog(t, 4.42, 4.7), 2.4), ho, 16)
        c.restore()
    if t < 5.4: return

    # ================= MAIN =================
    header(c, t, 5.45, 'HashMap', POOL, 'vs Hashtable vs CHM', dy=HDY, tag=TAG, tag_col=TAGC)
    ca = 1 - prog(t, 20.5, 20.8)
    for i, (name, col, t0, rows) in enumerate(CARDS):
        if t < t0 or ca <= 0: continue
        top = S0 + i * 300; k = eout(prog(t, t0, t0 + .3)) * ca
        active = (i == 2 and t >= 14.99) or (i == 1 and 9.94 <= t < 14.99) or (i == 0 and t < 9.94)
        rrect(c, 50, top, 1030, top + 270, 26, P(col, (.10 if active else .04) * k)); rrect(c, 50, top, 1030, top + 270, 26, P(col, k * (1 if active else .5), stroke=3 if active else 2))
        text(c, name, 84, top + 58, F(MONO_B, 42), col if col != MUTED else TXT, k)
        for j, (s, ok, at) in enumerate(rows):
            kk = eout(prog(t, at, at + .25))
            if kk <= 0: continue
            y = top + 120 + j * 52
            text(c, '✓' if ok else '✗', 100, y, F(INTER_BLK, 34), TRUEC if ok else FALSEC, k * kk, 'c')
            text(c, s, 140, y, F(INTER_B, 32), TXT, k * kk)
        if i == 1 and t > 11.76:
            padlock(c, 940, top + 60, 60 * eback(prog(t, 11.76, 12.05)), FALSEC, 1, k)
        if i == 2 and t > 17.04:
            for b in range(4):
                padlock(c, 760 + b * 62, top + 60, 30 * eback(prog(t, 17.04 + b * .08, 17.3 + b * .08)), TRUEC if b == 1 else '#3B4A6B', 1 if b == 1 else 0, k)
    # bonus: null keys (real output)
    if t > 20.69:
        ba = eout(prog(t, 20.69, 21.0)) * (1 - prog(t, 25.7, 25.95))
        panel(c, S0, 'NullKeys.java', [[('map', ID), ('.put', FN), ('(', PUN), ('null', KW2), (', ', PUN), ('1', NUM), (');', PUN)]], ba, fs=34, lh=60)
        rows = [('HashMap: ok, size = 1', TRUEC, eout(prog(t, 21.3, 21.55))), ('Hashtable: NullPointerException', FALSEC, eout(prog(t, 22.19, 22.45))),
                ('ConcurrentHashMap: NullPointerException', FALSEC, eout(prog(t, 22.93, 23.2)))]
        console(c, S0 + 200, '▶ real output · JDK 21', rows, ba, FALSEC, fs=30, lh=56)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 25.9, [('1 thread', POOL, 'HashMap', 26.51), ('many threads', TRUEC, 'ConcurrentHashMap', 28.12)],
             None, None, None, 30.31, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
