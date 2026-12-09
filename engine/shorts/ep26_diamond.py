"""Ep26: default methods and the diamond problem. Old look + safe margins. Times = Om's word times in eps/ep26/voice.mp3.
Real data (IDE-Lab/verification/ep26, JDK 21): bad/Duck.java → "error: types Flyer and Swimmer are incompatible;" /
"class Duck inherits unrelated defaults for move() from types Flyer and Swimmer"; fix/Duck.java → "fly and swim"; classwins/Robot.java → "roll"."""
import math
from oldsafe import *

DUR = 49.5
SFX = []
BAD = [[('interface', KW2), (' Flyer', KW), (' {', PUN)], [('  default', KW2), (' String', KW), (' move', FN), ('() { ', PUN), ('return', KW2), (' "fly"', STR), ('; } }', PUN)],
       [('interface', KW2), (' Swimmer', KW), (' {', PUN)], [('  default', KW2), (' String', KW), (' move', FN), ('() { ', PUN), ('return', KW2), (' "swim"', STR), ('; } }', PUN)],
       [('class', KW2), (' Duck', KW), (' implements', KW2), (' Flyer, Swimmer', KW), (' { }', PUN)]]
FIX = [[('class', KW2), (' Duck', KW), (' implements', KW2), (' Flyer, Swimmer', KW), (' {', PUN)], [('  @Override', STACK), (' public', KW2), (' String', KW), (' move', FN), ('() {', PUN)],
       [('    return', KW2), (' Flyer.super', POOL), ('.move()', FN)], [('      + ', PUN), ('" and "', STR), (' + ', PUN), ('Swimmer.super', POOL), ('.move()', FN), (';', PUN)], [('  }', PUN)], [('}', PUN)]]
ROBOT = [[('interface', KW2), (' Flyer', KW), (' { ', PUN), ('default', KW2), (' ... ', PUN), ('"fly"', STR), (' }', PUN)],
         [('class', KW2), (' Machine', KW), (' { ', PUN), ('public', KW2), (' ... ', PUN), ('"roll"', STR), (' }', PUN)],
         [('class', KW2), (' Robot', KW), (' extends', KW2), (' Machine', KW), (' implements', KW2), (' Flyer', KW), (' { }', PUN)]]
CAPS = [
    (6.8, 14.7, [('Two ', TXT), ('default', POOL), (' methods, same name', TXT)]),
    (14.88, 21.6, [('javac: ', TXT), ('unrelated defaults', FALSEC), (' → no compile', TXT)]),
    (21.8, 31.3, [('Fix: override + ', TXT), ('X.super.move()', POOL)]),
    (31.57, 40.6, [('A ', TXT), ('class', STACK), (' always beats an ', TXT), ('interface', POOL)]),
]
SFX += [(0.87, 'pop'), (1.89, 'buzz'), (2.64, 'pop2'), (3.7, 'pop2'), (5.54, 'boom'), (6.6, 'whoosh'), (6.8, 'swell'), (8.97, 'found'), (11.0, 'pop'),
        (12.39, 'pop'), (13.15, 'pop'), (14.88, 'whoosh'), (16.16, 'buzz'), (19.0, 'buzz'), (21.8, 'whoosh'), (22.59, 'pop'), (25.43, 'pop2'), (27.72, 'pop2'),
        (30.08, 'ding'), (31.57, 'whoosh'), (33.72, 'boom'), (34.36, 'pop'), (37.88, 'pop'), (39.31, 'ding'), (39.9, 'buzz'), (40.75, 'swell'), (41.88, 'pop'), (44.06, 'pop')]
BEAT = (6.8, 40.5)

def box(c, cx, cy, w, h, s, col, a, fs=36):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def diamond(c, cy, a, t0, hot):
    k1, k2, k3 = (eback(prog(t0, x, x + .3)) for x in (0, .25, .5))
    for (x, nm, col, k) in ((290, 'Flyer', POOL, k1), (790, 'Swimmer', POOL, k2)):
        if k > 0:
            c.save(); c.translate(x, cy); c.scale(k, k); box(c, 0, 0, 300, 100, nm, col, a, 40); c.restore()
    if k3 > 0:
        for x in (290, 790): c.drawLine(x, cy + 52, W / 2, cy + 248, P(FALSEC if hot else MUTED, a * k3, stroke=3))
        c.save(); c.translate(W / 2, cy + 300); c.scale(k3, k3); box(c, 0, 0, 300, 100, 'Duck', FALSEC if hot else STACK, a, 40); c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.3, 6.75))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        if t > 1.89: slam(c, "doesn't compile", W / 2, 440, 90, FALSEC, eback(prog(t, 1.89, 2.2), 2.4), ho, 16)
        if t > 2.64:
            diamond(c, 620, ho, t - 2.64, t > 3.7)
            if t > 3.7: text(c, 'move()  +  move()', W / 2, 1010, F(MONO_B, 36), FALSEC, ho * eout(prog(t, 3.7, 3.95)), 'c')
        if t > 5.37: slam(c, 'the diamond problem', W / 2, 1150, 84, STACK, eback(prog(t, 5.54, 5.85), 2.4), ho, 16)
        c.restore()
    if t < 6.6: return

    # ================= MAIN =================
    header(c, t, 6.65, 'default', POOL, 'methods · the diamond', dy=HDY)
    # A: two defaults
    aa = eout(prog(t, 6.8, 7.1)) * (1 - prog(t, 14.65, 14.9))
    if aa > 0:
        if t > 6.8: badge(c, 'since Java 8: default methods', W / 2, S0 + 20, POOL, eback(prog(t, 7.08, 7.4)) * aa, 32)
        hl = None
        if 10.19 < t < 11.6: hl = (1, '  default String move() { return', ' "fly"')
        elif 11.62 < t < 13.1: hl = (3, '  default String move() { return', ' "swim"')
        elif t > 13.15: hl = (4, 'class Duck implements', ' Flyer, Swimmer')
        b = panel(c, S0 + 90, 'Duck.java', BAD, aa * eout(prog(t, 8.97, 9.25)), fs=25, lh=50, hl=hl, hl_col=FALSEC if t > 13.15 else POOL)
        if t > 13.68: text(c, 'Duck gets two move() methods', W / 2, b + 80, F(INTER_B, 38), TXT, aa * eout(prog(t, 13.68, 13.95)), 'c')
    # B: javac error
    ba = eout(prog(t, 14.88, 15.15)) * (1 - prog(t, 21.6, 21.85))
    if ba > 0:
        rows = [('error: types Flyer and Swimmer', FALSEC, eout(prog(t, 16.16, 16.4))), ('are incompatible;', FALSEC, eout(prog(t, 17.94, 18.2))),
                ('class Duck inherits unrelated', TXT, eout(prog(t, 19.0, 19.25))), ('defaults for move() from types', TXT, eout(prog(t, 20.53, 20.75))), ('Flyer and Swimmer', TXT, eout(prog(t, 20.9, 21.1)))]
        b = console(c, S0, 'javac Duck.java · real error', rows, ba * eout(prog(t, 15.39, 15.65)), FALSEC, fs=34, lh=54)
        diamond(c, b + 70, ba * .9, t - 15.6, True)
    # C: the fix
    ca = eout(prog(t, 21.8, 22.1)) * (1 - prog(t, 31.3, 31.55))
    if ca > 0:
        hl = None
        if 22.59 < t < 24.0: hl = (1, '  ', '@Override')
        elif 25.43 < t < 27.6: hl = (2, '    return', ' Flyer.super')
        elif 27.72 < t < 29.3: hl = (3, '      + " and " +', ' Swimmer.super')
        b = panel(c, S0, 'Duck.java · fixed', FIX, ca, fs=26, lh=50, hl=hl, hl_col=POOL if hl and hl[0] > 1 else STACK)
        if t > 24.17: badge(c, 'pick explicitly', W / 2, b + 60, STACK, eback(prog(t, 24.17, 24.45)) * ca * (1 - prog(t, 29.2, 29.4)), 34)
        if t > 29.41:
            console(c, b + 30, '▶ real output', [('fly and swim', TRUEC, eout(prog(t, 30.08, 30.3)))], ca * eout(prog(t, 29.41, 29.65)), TRUEC, fs=50, lh=66)
    # D: class wins
    da = eout(prog(t, 31.57, 31.85)) * (1 - prog(t, 40.55, 40.8))
    if da > 0:
        slam(c, 'a class always wins', W / 2, S0 + 70, 70, STACK, eback(prog(t, 33.23, 33.55)), da, 12)
        if t > 34.36:
            hl = (1, 'class Machine { public ...', ' "roll"') if t > 37.54 else (2, 'class Robot extends', ' Machine')
            b = panel(c, S0 + 170, 'Robot.java', ROBOT, da * eout(prog(t, 34.36, 34.6)), fs=22, lh=52, hl=hl, hl_col=STACK)
            if t > 38.66:
                b = console(c, b + 30, '▶ real output · new Robot().move()', [('roll', STACK, eout(prog(t, 39.31, 39.5)))], da * eout(prog(t, 38.66, 38.9)), STACK, fs=56, lh=72)
                if t > 39.9:
                    text(c, 'not "fly"', W / 2, b + 90, F(MONO_B, 44), FALSEC, da * eout(prog(t, 39.9, 40.1)), 'c')
                    k = eout(prog(t, 40.0, 40.25)); c.drawLine(W / 2 - 120, b + 76, W / 2 - 120 + 240 * k, b + 76, P(FALSEC, da, stroke=5))

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 40.75, [('class', STACK, 'beats interface', 41.0), ('clash?', FALSEC, 'you must override', 44.06)], None, None, None, 46.08, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
