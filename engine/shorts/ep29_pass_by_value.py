"""Ep29: Pass-by-value, Java never passes by reference. Old look + safe margins. Times = Om's word times in eps/ep29/voice.mp3.
Real data (IDE-Lab/verification/ep29/Pass.java, JDK 21): "int after addInt: 5", "cup after fill: 500", "cup after replace: 500", "string after concat: hi"."""
import math
from oldsafe import *

DUR = 47.0
SFX = []
CODE = [[('static void', KW2), (' addInt', FN), ('(int n)  { n = n + ', PUN), ('10', NUM), ('; }', PUN)],
        [('static void', KW2), (' fill', FN), ('(Cup c)    { c.ml = ', PUN), ('500', NUM), ('; }', PUN)],
        [('static void', KW2), (' replace', FN), ('(Cup c) { c = ', PUN), ('new', KW2), (' Cup(', PUN), ('999', NUM), ('); }', PUN)]]
STR_ = [[('String', KW), (' s = ', PUN), ('"hi"', STR), (';', PUN)], [('s.', PUN), ('concat', FN), ('(', PUN), ('"!"', STR), (');', PUN), ('   // result ignored', MUTED)]]
CAPS = [
    (6.89, 15.3, [('Java passes ', TXT), ('a copy of the value', POOL)]),
    (15.45, 24.6, [('Object: the value is ', TXT), ('a reference', STACK)]),
    (24.72, 31.3, [('New object in the copy: ', TXT), ('main unchanged', FALSEC)]),
    (31.43, 37.9, [('String is ', TXT), ('immutable', STACK), (', not "by reference"', TXT)]),
]
SFX += [(0.9, 'pop'), (1.43, 'ding'), (2.88, 'buzz'), (4.06, 'pop'), (6.7, 'whoosh'), (6.89, 'swell'), (7.88, 'boom'), (9.59, 'pop'), (11.4, 'pop'),
        (12.32, 'pop2'), (14.43, 'ding'), (15.45, 'whoosh'), (17.34, 'pop'), (18.15, 'scan'), (21.24, 'pop'), (22.34, 'pop2'), (23.18, 'ding'),
        (24.72, 'whoosh'), (26.52, 'pop2'), (28.4, 'pop'), (30.2, 'ding'), (31.43, 'whoosh'), (33.82, 'pop'), (35.56, 'pop'), (37.13, 'ding'),
        (38.0, 'swell'), (38.3, 'pop'), (41.26, 'pop')]
BEAT = (6.89, 37.9)

def vbox(c, cx, cy, w, h, label, val, col, a, vfs=40):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, label, cx, cy - h / 2 - 14, F(INTER_B, 26), MUTED, a, 'c')
    text(c, val, cx, cy + vfs * .36, F(MONO_B, vfs), col, a, 'c')

def arrow(c, x1, y1, x2, y2, col, a):
    c.drawLine(x1, y1, x2, y2, P(col, a, stroke=4))
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): c.drawLine(x2, y2, x2 + 18 * math.cos(ang + d), y2 + 18 * math.sin(ang + d), P(col, a, stroke=4))

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.4, 6.85))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        b = panel(c, 400, 'Pass.java', CODE[1:], ho * eout(prog(t, 0.9, 1.15)), fs=27, lh=58, hl=(1, 'static void replace(Cup c) { c =', ' new Cup(999)') if t > 2.88 else (0, 'static void fill(Cup c)    {', ' c.ml = 500'), hl_col=FALSEC if t > 2.88 else TRUEC)
        if t > 1.43: badge(c, 'fill: CHANGED the object', W / 2, b + 80, TRUEC, eback(prog(t, 1.43, 1.7)) * ho, 36)
        if t > 2.88: badge(c, "replace: couldn't replace it", W / 2, b + 190, FALSEC, eback(prog(t, 2.88, 3.15)) * ho, 36)
        if t > 4.06: text(c, 'pass by reference? both would work', W / 2, b + 340, F(INTER_B, 38), TXT, ho * eout(prog(t, 4.06, 4.3)), 'c')
        c.restore()
    if t < 6.7: return

    # ================= MAIN =================
    header(c, t, 6.75, 'pass-by-value', POOL, 'always', dy=HDY)
    pa = eout(prog(t, 6.89, 7.15)) * (1 - prog(t, 31.3, 31.55))
    if pa > 0:
        hl = None
        if 9.5 < t < 15.3: hl = (0, 'static void', ' addInt')
        elif 15.45 < t < 24.6: hl = (1, 'static void', ' fill')
        elif t > 24.72: hl = (2, 'static void', ' replace')
        b = panel(c, S0, 'Pass.java', CODE, pa, fs=24, lh=50, hl=hl, hl_col=POOL)
        if 7.6 < t < 9.4: slam(c, 'ALWAYS by value', W / 2, b + 160, 80, POOL, eback(prog(t, 7.88, 8.2)) * (1 - prog(t, 9.1, 9.4)), pa, 14)
        y0 = b + 120
        # A: int
        aa = eout(prog(t, 9.59, 9.85)) * (1 - prog(t, 15.2, 15.45))
        if aa > 0:
            vbox(c, 280, y0 + 60, 340, 110, 'main: n', '5', POOL, pa * aa)
            if t > 11.4:
                k = eout(prog(t, 11.4, 11.7)); arrow(c, 460, y0 + 60, 600, y0 + 60, MUTED, pa * aa * k)
                vbox(c, 810, y0 + 60, 340, 110, 'addInt: n (copy)', '15' if t > 12.32 else '5', STACK, pa * aa * k)
            if t > 13.54:
                console(c, y0 + 180, '▶ real output', [('int after addInt:   5', TRUEC, eout(prog(t, 14.43, 14.65)))], pa * aa * eout(prog(t, 13.54, 13.8)), TRUEC, fs=36, lh=54)
        # B/C: objects
        ba = eout(prog(t, 15.45, 15.7))
        if ba > 0:
            oy = y0 + 60
            vbox(c, 230, oy, 300, 100, 'main: cup', 'ref', POOL, pa * ba, 34)
            vbox(c, 800, oy + 70, 340, 120, 'Cup object', 'ml = ' + ('500' if t > 22.34 else '100'), STACK, pa * eout(prog(t, 17.34, 17.6)), 36)
            arrow(c, 380, oy, 625, oy + 50, POOL, pa * eout(prog(t, 17.34, 17.6)))
            if t > 18.15:
                k = eout(prog(t, 18.15, 18.45)); cy = oy + 170
                vbox(c, 230, cy, 300, 100, 'fill/replace: c (copy)', 'ref', FALSEC if t > 26.52 else TRUEC, pa * k, 34)
                if t < 26.52: arrow(c, 380, cy, 625, oy + 100, TRUEC, pa * k)
                else:
                    k2 = eout(prog(t, 26.52, 26.85))
                    vbox(c, 800, cy + 140, 340, 110, 'new Cup', 'ml = 999', FALSEC, pa * k2, 34)
                    arrow(c, 380, cy + 10, 625, cy + 130, FALSEC, pa * k2)
            if 22.6 < t < 24.6:
                console(c, oy + 290, '▶ real output', [('cup after fill:     500', TRUEC, eout(prog(t, 23.18, 23.4)))], pa * (1 - prog(t, 24.4, 24.6)), TRUEC, fs=36, lh=54)
            if t > 28.4: badge(c, "main's cup never moves", W / 2, oy + 400, POOL, eback(prog(t, 28.4, 28.7)) * pa, 32)
            if t > 29.8:
                console(c, oy + 470, '▶ real output', [('cup after replace:  500', TRUEC, eout(prog(t, 30.2, 30.4)))], pa * eout(prog(t, 29.8, 30.05)), TRUEC, fs=36, lh=54)
    # D: strings
    da = eout(prog(t, 31.43, 31.7)) * (1 - prog(t, 37.85, 38.1))
    if da > 0:
        b = panel(c, S0, 'Pass.java', STR_, da, fs=32, lh=60, hl=(1, 's.', 'concat') if t > 34.67 else None, hl_col=STACK)
        if t > 33.82: badge(c, 'String is immutable', W / 2, b + 70, STACK, eback(prog(t, 33.82, 34.1)) * da, 38)
        if t > 35.56: text(c, 'concat returns a NEW string', W / 2, b + 180, F(INTER_B, 38), TXT, da * eout(prog(t, 35.56, 35.8)), 'c')
        if t > 36.4:
            console(c, b + 240, '▶ real output', [('string after concat: hi', TRUEC, eout(prog(t, 37.13, 37.35)))], da * eout(prog(t, 36.4, 36.65)), TRUEC, fs=36, lh=54)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 38.0, [('java', POOL, 'passes a copy of the value', 38.3), ('objects', STACK, 'the value is a reference', 41.26)], None, None, None, 43.59, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
