"""Ep14: Garbage Collection young/old, Look 2. Times = Om's word times in eps/ep14/voice.mp3 (sentence at 22.9-25.9 re-voiced).
Real data (IDE-Lab/verification/ep14, JDK 21, G1, -Xmx256m -Xlog:gc): 10,000,000 strings -> 7 Pause Young, 0 Pause Full,
pauses 1.517 0.709 1.386 0.716 1.773 1.536 1.375 ms; heap after every pause: 1M (before: 7M, 18M, then 57M x5)."""
import math, random
from look2 import *

DUR = 43.4
SFX = []
PAUSES = [1.517, 0.709, 1.386, 0.716, 1.773, 1.536, 1.375]
BEFORE = [7, 18, 57, 57, 57, 57, 57]
YO, YOY = 330, 1070     # young floor origin
OO, OOY = 730, 1120     # old floor origin
GREY = '#64748B'

SECS = [
    dict(t0=0.0, acc=C_AMBER, eyebrow='JAVA IN 60s · GC', head=[('Who deletes ', TXT), ('them?', C_AMBER)],
         card=dict(label='THE LOOP', title='String s = "item-" + i;', title_font=MONO_B, title_size=42,
                   lines=[('× 10,000,000 times', MUTED, 0.5)], h=220)),
    dict(t0=4.36, acc=C_BLUE, eyebrow='STEP 01 · GENERATIONS', head=[('Young ', C_TEAL), ('and ', TXT), ('old.', C_VIOLET)],
         card=dict(label='01 · HEAP', title='Split in two', lines=[('young gen · every new object', C_TEAL, 5.59), ('old gen   · long-lived objects', C_VIOLET, 6.93)])),
    dict(t0=10.13, acc=C_ORANGE, eyebrow='STEP 02 · DIE YOUNG', head=[('Most objects ', TXT), ('die young.', C_ORANGE)],
         card=dict(label='02 · DIE YOUNG', title='Used once', lines=[('"item-" + i is used once', TXT, 11.97), ('then nothing points to it', MUTED, 12.81)])),
    dict(t0=17.54, acc=C_GREEN, eyebrow='STEP 03 · REAL RUN', head=[('7 young GCs. ', TXT), ('0 full.', C_GREEN)],
         card=dict(label='java -Xlog:gc · JDK 21 · G1', title='Pause Young', lines=[('0.7 – 1.8 ms each', TXT, 21.09), ('heap after each: 1 MB', MUTED, 23.6)])),
    dict(t0=27.97, acc=C_VIOLET, eyebrow='STEP 04 · PROMOTION', head=[('Survivors get ', TXT), ('promoted.', C_VIOLET)],
         card=dict(label='04 · OLD GEN', title='Old generation', lines=[('cleaned rarely', TXT, 32.05), ('but each clean takes longer', MUTED, 33.33)])),
    dict(t0=34.33, acc=C_AMBER, eyebrow='', head=[], t1=DUR),
]
SFX += [(0.1, 'pop'), (0.5, 'scan'), (2.07, 'boom'), (3.13, 'ding'), (4.36, 'swell'), (5.59, 'pop2'), (6.93, 'pop2'),
        (9.18, 'pop'), (10.13, 'swell'), (10.91, 'down'), (14.31, 'whoosh'), (15.0, 'scan'), (16.72, 'ding'),
        (17.54, 'swell'), (21.09, 'tick'), (23.6, 'tick'), (26.19, 'found'), (27.97, 'swell'), (28.52, 'pop'),
        (30.06, 'whoosh'), (30.6, 'pop2'), (32.05, 'tick'), (33.33, 'buzz'), (34.33, 'swell'), (34.6, 'pop'), (35.4, 'pop')]
SFX += [(19.7 + i * .17, 'blip') for i in range(7)]
BEAT = (4.4, 34.0)

random.seed(7)
YOUNG_CUBES = [(random.uniform(10, 300), random.uniform(10, 230), random.uniform(0, .6)) for _ in range(14)]

def mini(c, x, y, col, ox, oy, a, z=0, s=46):
    block(c, x, y, z, s, s, s, cube_cols(col), ox, oy, a)

def draw(c, t):
    background2(c, t, SECS)
    section_text(c, t, SECS)

    # ---- hook: objects raining onto the heap ----
    if t < 4.6:
        ha = 1 - prog(t, 4.2, 4.6)
        floor(c, 0, 0, 420, 320, C_AMBER, ha, 540, 1060, 'HEAP')
        random.seed(3)
        for i in range(40):
            x, y = random.uniform(0, 380), random.uniform(0, 280); at = .4 + i * .04
            if t < at: continue
            z = max(0, 500 * (1 - eout(prog(t, at, at + .3))))
            mini(c, x, y, C_AMBER, 540, 1060, ha, z, 40)
        n = int(10_000_000 * eio(prog(t, .4, 2.0)))
        text(c, f'{n:,} objects', 540, 1560 - 60, F(MONO_B, 44), TXT, ha, 'c', glow=8)
        if t > 3.02: badge(c, 'the garbage collector', 540, 900, C_AMBER, eback(prog(t, 3.02, 3.3)) * ha, 32)

    # ---- generations / die young ----
    if 4.4 < t < 17.7:
        ga = eout(prog(t, 4.4, 4.8)) * (1 - prog(t, 17.3, 17.7))
        floor(c, -20, -20, 340, 280, C_TEAL, ga * eout(prog(t, 5.5, 5.9)), YO, YOY, 'YOUNG')
        floor(c, 0, 0, 300, 260, C_VIOLET, ga * eout(prog(t, 6.9, 7.3)), OO, OOY, 'OLD')
        sweep = prog(t, 14.31, 15.4)
        for i, (x, y, d) in enumerate(YOUNG_CUBES):
            at = 9.18 + d
            if t < at: continue
            z = 300 * (1 - eout(prog(t, at, at + .3)))
            dead = prog(t, 10.91 + d * .5, 11.3 + d * .5)
            col = C_TEAL if dead < .5 else GREY
            gone = sweep * 340 > x
            if gone: continue
            mini(c, x, y, col, YO, YOY, ga * (1 - .4 * dead), z)
        if 14.31 < t < 15.6:
            sx, sy = iso(sweep * 340, -20, 0, YO, YOY); ex, ey = iso(sweep * 340, 260, 0, YO, YOY)
            c.drawLine(sx, sy - 160, ex, ey, P(C_GREEN, .9 * ga, stroke=8, blur=4)); c.drawLine(sx, sy - 160, ex, ey, P('#FFFFFF', .8 * ga, stroke=3))
        if t > 10.91 and t < 14.3:
            badge(c, 'garbage', YO, YOY - 120, GREY, eback(prog(t, 10.91, 11.2)) * ga, 26)
        if t > 16.72:
            badge(c, 'FAST', YO, YOY - 120, C_GREEN, eback(prog(t, 16.72, 17.0)) * ga, 40)

    # ---- real run: 7 pauses ----
    if 17.5 < t < 28.1:
        ra = eout(prog(t, 17.6, 18.0)) * (1 - prog(t, 27.7, 28.1))
        l, b, top = 140, 1420, 860
        rrect(c, 100, 790, 980, 1540, 26, P('#0B1020', .85 * ra)); rrect(c, 100, 790, 980, 1540, 26, P(C_GREEN, .5 * ra, stroke=2))
        text(c, 'pause (ms)', 130, 840, F(INTER_SB, 26), MUTED, ra)
        for v in (1, 2):
            y = b - v / 2 * (b - top)
            c.drawLine(l, y, 900, y, P('#FFFFFF', .12 * ra, stroke=2)); text(c, f'{v}', 125, y + 10, F(MONO_B, 24), MUTED, ra, 'r')
        for i, (ms, bf) in enumerate(zip(PAUSES, BEFORE)):
            at = 19.7 + i * .17; k = eout(prog(t, at, at + .35))
            if k <= 0: continue
            x = l + 20 + i * 105; hh = ms / 2 * (b - top) * k
            rrect(c, x, b - hh, x + 72, b, 10, P(C_GREEN, .85 * ra))
            text(c, f'{ms:.1f}', x + 36, b - hh - 14, F(MONO_B, 24), TXT, ra * k, 'c')
            mb = bf if t < 23.6 + i * .12 else 1
            text(c, f'{mb}M', x + 36, b + 40, F(MONO_B, 24), C_GREEN if mb == 1 else MUTED, ra * k, 'c')
        text(c, 'heap before → after each pause', W / 2 - 20, b + 90, F(INTER_SB, 24), MUTED, ra * eout(prog(t, 23.6, 23.9)), 'c')
        if t > 26.19: badge(c, 'Full GC: 0', 720, 860, C_GREEN, eback(prog(t, 26.19, 26.5)) * ra, 30)

    # ---- promotion ----
    if t > 27.9:
        pa = eout(prog(t, 28.0, 28.4)) * (1 - prog(t, 34.1, 34.4))
        floor(c, -20, -20, 340, 280, C_TEAL, pa, YO, YOY, 'YOUNG')
        floor(c, 0, 0, 300, 260, C_VIOLET, pa, OO, OOY, 'OLD')
        mv = eio(prog(t, 30.06, 30.8))
        # survivor cube: hops from young to old
        x0, y0 = iso(150, 120, 0, YO, YOY); x1, y1 = iso(120, 110, 0, OO, OOY)
        cx, cy = lerp(x0, x1, mv), lerp(y0, y1, mv) - math.sin(mv * math.pi) * 140
        c.save(); c.translate(cx - x0, cy - y0)
        block(c, 150, 120, 0, 70, 70, 70, cube_cols(C_VIOLET if mv > .5 else C_TEAL), YO, YOY, pa)
        c.restore()
        if t > 28.52:
            badge(c, 'survived 3 GCs', x0, y0 - 150, C_TEAL, eback(prog(t, 28.52, 28.8)) * (1 - prog(t, 29.9, 30.1)) * pa, 26)
        if t > 30.6: badge(c, 'promoted', x1, y1 - 170, C_VIOLET, eback(prog(t, 30.6, 30.9)) * pa, 30)
        if t > 32.05:
            text(c, 'cleaned rarely', OO + 40, OOY + 260, F(INTER_B, 30), C_VIOLET, pa * eout(prog(t, 32.05, 32.3)), 'c')

    end_card2(c, t, 34.33, [('Young', C_TEAL, 'cleaned often · fast', 34.6), ('Old', C_VIOLET, 'cleaned rarely · slower', 35.4)],
              ('Most objects die young.', 35.09, C_ORANGE), 39.07)

frame = make_frame2(draw, DUR)
