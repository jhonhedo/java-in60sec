"""Ep13: Stack vs Heap, Look 2. Times = Om's word times in eps/ep13/voice.mp3.
Real data (IDE-Lab/verification/ep13/Deep.java, JDK 21): StackOverflowError after 48,572 / 10,732 / 23,306 calls (3 runs)."""
import math
from look2 import *

DUR = 47.2
SFX = []
SO, SOY = 300, 1060      # stack floor origin
HO, HOY = 700, 1110      # heap floor origin
TRAY = ('#334A7A', '#1E2C4D', '#26385F')

SECS = [
    dict(t0=0.0, acc=C_AMBER, eyebrow='JAVA IN 60s · MEMORY', head=[('Where do variables ', TXT), ('live?', C_AMBER)],
         card=dict(label='2 PLACES', title='Stack  &  Heap', lines=[('every variable lives in one of them', MUTED, 2.6)], h=220)),
    dict(t0=5.18, acc=C_BLUE, eyebrow='STEP 01 · STACK', head=[('Every call gets ', TXT), ('a frame.', C_BLUE)],
         card=dict(label='01 · STACK', title='main() is called', lines=[('a stack frame is pushed', MUTED, 6.8), ('int age = 25;   // inside the frame', TXT, 9.04)])),
    dict(t0=11.37, acc=C_VIOLET, eyebrow='STEP 02 · HEAP', head=[('Objects live on ', TXT), ('the heap.', C_VIOLET)],
         card=dict(label='02 · HEAP', title='new String("Om")', title_font=MONO_B, title_size=50,
                   lines=[('the object goes to the heap', MUTED, 12.56), ('name holds only a reference', TXT, 15.66)])),
    dict(t0=19.24, acc=C_GREEN, eyebrow='STEP 03 · RETURN', head=[('Frame gone. ', TXT), ('Object stays.', C_GREEN)],
         card=dict(label='03 · RETURN', title='main() returns', lines=[('frame popped · age is gone', MUTED, 21.04), ('object waits for the GC', TXT, 23.63)])),
    dict(t0=28.54, acc=C_RED, eyebrow='STEP 04 · OVERFLOW', head=[('The stack is ', TXT), ('small.', C_RED)],
         card=dict(label='04 · OVERFLOW', title='StackOverflowError', title_font=MONO_B, title_size=48, title_col=C_RED,
                   lines=[('3 real runs · JDK 21', MUTED, 32.3), ('48,572 · 10,732 · 23,306 calls', TXT, 34.33)])),
    dict(t0=38.2, acc=C_AMBER, eyebrow='', head=[], t1=DUR),
]
SFX += [(0.1, 'pop'), (3.53, 'pop2'), (4.43, 'pop2'), (5.18, 'swell'), (6.83, 'boom'), (9.39, 'pop'), (11.37, 'swell'),
        (12.56, 'boom'), (17.8, 'whoosh'), (19.24, 'swell'), (21.04, 'whoosh'), (22.27, 'down'), (24.06, 'ding'),
        (25.19, 'buzz'), (27.38, 'scan'), (27.73, 'down'), (28.54, 'swell'), (31.72, 'boom'), (32.3, 'buzz'),
        (34.33, 'tick'), (34.85, 'tick'), (35.3, 'tick'), (37.06, 'buzz'), (38.2, 'swell'), (38.33, 'pop'), (41.16, 'pop')]
SFX += [(30.6 + i * .1, 'key') for i in range(11)]
BEAT = (5.2, 38.0)

def tray(c, i, name, col, a, ox=SO, oy=SOY, lift=0.0):
    z = i * 64 + lift
    block(c, 0, 0, z, 260, 200, 52, TRAY, ox, oy, a, outline=col)
    cx, cy = iso(130, 100, z + 52, ox, oy)
    text(c, name, cx, cy + 12, F(MONO_B, 32), col, a, 'c')
    return cx, cy

def draw(c, t):
    background2(c, t, SECS)
    section_text(c, t, SECS)
    a_main = 1 - prog(t, 28.3, 28.6)

    # floors
    if t < 28.6:
        fa = eout(prog(t, 3.4, 3.8)) * a_main
        floor(c, -40, -40, 340, 280, C_BLUE, fa, SO, SOY, 'STACK')
        ha = eout(prog(t, 4.3, 4.7)) * a_main
        floor(c, 0, 0, 380, 300, C_VIOLET, ha, HO, HOY, 'HEAP')

    # main() frame on the stack
    if 6.6 < t < 28.6:
        drop = (1 - eout(prog(t, 6.6, 6.95))) * 260
        lift = eio(prog(t, 21.04, 21.6)) * 220
        ta = a_main * (1 - prog(t, 21.2, 21.7))
        cx, cy = tray(c, 0, 'main()', C_BLUE, ta, lift=drop + lift)
        if t > 9.39:
            ga = 1 - eio(prog(t, 22.27, 22.6))
            badge(c, 'age = 25', cx - 40, cy - 70 - lift - drop, C_BLUE, eback(prog(t, 9.39, 9.7)) * ga * ta if t < 22.3 else eback(prog(t, 9.39, 9.7)) * ga, 30)
    # object on the heap
    if 12.4 < t < 28.6:
        drop = (1 - eout(prog(t, 12.4, 12.8))) * 300
        gc = eio(prog(t, 27.73, 28.2))
        oa = a_main * (1 - gc)
        glow = math.exp(-(t - 24.06) * 2) if t > 24.06 else 0
        if glow > 0:
            gx, gy = iso(195, 145, 75, HO, HOY); c.drawCircle(gx, gy - drop, 130, P(C_VIOLET, .35 * glow * oa, blur=40))
        block(c, 120, 70, drop, 150, 150, 150, cube_cols(C_VIOLET), HO, HOY, oa, label='"Om"', lcol=INK, lsize=38)
        # reference arrow from the frame
        if 17.6 < t < 25.3:
            sx, sy = iso(250, 90, 52, SO, SOY)
            ex, ey = iso(120, 110, 120, HO, HOY)
            ra = (1 - prog(t, 25.19, 25.5)) * a_main
            arrow(c, (sx, sy - 10), (ex - 6, ey), C_VIOLET, eio(prog(t, 17.8, 18.3)), ra, w=6)
            text(c, 'name', (sx + ex) / 2, min(sy, ey) - 50, F(MONO_B, 30), C_VIOLET, ra * eout(prog(t, 17.8, 18.1)), 'c')
        if t > 25.19:
            bx_, by_ = iso(195, 145, 150, HO, HOY)
            badge(c, 'no reference', bx_, by_ - 90, C_RED, eback(prog(t, 25.19, 25.5)) * (1 - prog(t, 27.6, 27.9)), 26)
        if t > 26.96:
            sx_ = lerp(HO - 380, HO + 380, eio(prog(t, 26.96, 27.9)))
            c.drawRect(skia.Rect.MakeLTRB(sx_ - 6, 900, sx_ + 6, 1500), P(C_GREEN, .8 * (1 - prog(t, 27.9, 28.2)), blur=6))
            if t > 27.73: badge(c, 'freed by GC', W / 2 + 120, 1500, C_GREEN, eback(prog(t, 27.73, 28.0)) * (1 - prog(t, 28.3, 28.5)), 28)

    # overflow: a tower of frames
    if t > 28.5:
        oa = eout(prog(t, 28.6, 28.9)) * (1 - prog(t, 38.0, 38.3))
        ox, oy = 420, 1380
        floor(c, -40, -40, 340, 280, C_BLUE, oa, ox, oy, 'STACK')
        n = int(1 + 9 * eio(prog(t, 30.6, 31.7))) if t > 30.6 else 1
        crash = t > 31.72
        shakex = 10 * math.sin((t - 31.72) * 60) * math.exp(-(t - 31.72) * 3) if crash else 0
        for i in range(n):
            col = C_RED if crash else C_BLUE
            tray(c, i, 'call()', col, oa, ox + shakex, oy - 0)
        if crash:
            c.drawRect(skia.Rect.MakeWH(W, H), P(C_RED, .18 * math.exp(-(t - 31.72) * 3) * oa))
        cnt = int(48_572 * eio(prog(t, 30.6, 31.72)))
        text(c, f'{cnt:,} calls', 770, 880, F(MONO_B, 40), C_RED if crash else TXT, oa, 'c', glow=8 if crash else 0)
        if t > 37.06: badge(c, 'StackOverflowError', 760, 950, C_RED, eback(prog(t, 37.06, 37.35)) * oa, 30, font=F(MONO_B, 30))

    end_card2(c, t, 38.2, [('Stack', C_BLUE, 'method calls + locals', 38.33), ('Heap', C_VIOLET, 'every object', 41.16)], None, 42.92)

frame = make_frame2(draw, DUR)
