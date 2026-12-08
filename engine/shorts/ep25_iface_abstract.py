"""Ep25: Interface vs abstract class. Old look + safe margins. Times = Om's word times in eps/ep25/voice.mp3.
Real data (IDE-Lab/verification/ep25, JDK 21): Shapes.java prints 'Account constructor runs', 'receipt from interface', 'balance = 30', 'LIMIT = 100';
E1.java: 'error: cannot assign a value to static final variable LIMIT'; E2.java (extends Account, Audit): "error: '{' expected"."""
import math
from oldsafe import *

DUR = 50.4
SFX = []
ABS = [[('abstract', KW2), (' class', KW2), (' Account', KW), (' {', PUN)], [('  protected', KW2), (' int', KW), (' balance;', ID)],
       [('  Account', FN), ('(int balance) {..}', PUN)], [('  abstract', KW2), (' void', KW), (' close', FN), ('();', PUN)], [('}', PUN)]]
IFC = [[('interface', KW2), (' Payable', KW), (' {', PUN)], [('  int', KW), (' LIMIT', ID), (' = ', PUN), ('100', NUM), (';', PUN)],
       [('  void', KW), (' pay', FN), ('(int amount);', PUN)], [('}', PUN)]]
DEF = [[('interface', KW2), (' Payable', KW), (' {', PUN)], [('  default', KW2), (' void', KW), (' receipt', FN), ('() {', PUN)],
       [('    println', FN), ('(', PUN), ('"receipt..."', STR), (');', PUN)], [('  }', PUN)], [('}', PUN)]]
OK = [[('class', KW2), (' Wallet', KW), (' extends', KW2), (' Account', KW)], [('  implements', KW2), (' Payable, Refundable', KW), (' {', PUN)]]
BAD = [[('class', KW2), (' Wallet', KW), (' extends', KW2), (' Account, Audit', KW), (' {', PUN)]]
CAPS = [
    (7.78, 17.2, [('abstract class', STACK), (': state + constructor', TXT)]),
    (17.39, 26.8, [('interface', POOL), (': fields are ', TXT), ('static final', FALSEC)]),
    (26.97, 32.3, [('Java 8+: ', TXT), ('default', POOL), (' methods have a body', TXT)]),
    (32.46, 40.9, [('extends ', TXT), ('one', STACK), (' · implements ', TXT), ('many', POOL)]),
]
SFX += [(0.41, 'pop'), (1.61, 'pop2'), (2.54, 'pop2'), (5.12, 'pop'), (6.51, 'buzz'), (6.89, 'boom'), (7.6, 'whoosh'), (7.78, 'swell'),
        (11.26, 'pop'), (12.81, 'pop'), (14.02, 'scan'), (15.65, 'ding'), (17.39, 'whoosh'), (20.21, 'pop'), (22.34, 'pop2'), (23.94, 'buzz'),
        (26.97, 'whoosh'), (29.01, 'found'), (30.82, 'ding'), (32.46, 'whoosh'), (34.12, 'pop'), (35.85, 'pop'), (36.84, 'ding'),
        (37.76, 'pop'), (39.48, 'buzz'), (41.05, 'swell'), (41.7, 'pop'), (44.27, 'pop')]
BEAT = (7.78, 40.8)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 7.2, 7.65))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · INTERVIEW FAVOURITE', W / 2, 330, STACK, eback(prog(t, 0.2, 0.55)), 34)
        slam(c, 'interface', W / 2, 560, 110, POOL, eback(prog(t, 1.61, 1.9)), ho, 14)
        text(c, 'or', W / 2, 670, F(INTER_BLK, 54), MUTED, ho * eout(prog(t, 2.25, 2.45)), 'c')
        slam(c, 'abstract class', W / 2, 800, 110, STACK, eback(prog(t, 2.54, 2.85)), ho, 14)
        if t > 5.12:
            a = ho * eout(prog(t, 5.12, 5.4))
            text(c, '"one is fully abstract"', W / 2, 990, F(INTER_B, 48), TXT, a, 'c')
            if t > 6.51:
                k = eout(prog(t, 6.51, 6.8)); c.drawLine(W / 2 - 250, 975, W / 2 - 250 + 500 * k, 975, P(FALSEC, a, stroke=6))
        if t > 6.89: slam(c, 'OUTDATED', W / 2, 1160, 110, FALSEC, eback(prog(t, 6.89, 7.15), 2.4), ho, 18)
        c.restore()
    if t < 7.5: return

    # ================= MAIN =================
    header(c, t, 7.55, 'interface', POOL, 'vs abstract class', dy=HDY)
    # A: abstract class
    aa = eout(prog(t, 7.78, 8.05)) * (1 - prog(t, 17.15, 17.4))
    if aa > 0:
        hl = (1, '  protected int', ' balance;') if 11.0 < t < 12.7 else ((2, '  ', 'Account') if 12.81 < t < 15.5 else None)
        b = panel(c, S0, 'Account.java', ABS, aa, fs=29, lh=52, hl=hl, hl_col=STACK)
        if t > 11.26: badge(c, 'state', 300, b + 60, STACK, eback(prog(t, 11.26, 11.5)) * aa, 34)
        if t > 12.81: badge(c, 'constructor', 760, b + 60, STACK, eback(prog(t, 12.81, 13.05)) * aa, 34)
        if t > 13.66:
            console(c, b + 130, '▶ real output · new Wallet()', [('Account constructor runs', TRUEC, eout(prog(t, 15.65, 15.9)))], aa * eout(prog(t, 13.66, 13.9)), TRUEC, fs=38, lh=56)
    # B: interface
    ba = eout(prog(t, 17.39, 17.65)) * (1 - prog(t, 26.75, 27.0))
    if ba > 0:
        b = panel(c, S0, 'Payable.java', IFC, ba, fs=30, lh=54, hl=(1, '  int', ' LIMIT') if t > 21.78 else None, hl_col=FALSEC)
        if t > 18.1: badge(c, 'no state', W / 2, b + 60, POOL, eback(prog(t, 18.1, 18.35)) * ba, 34)
        if t > 20.21: text(c, 'every field = public static final', W / 2, b + 150, F(MONO_B, 32), FALSEC, ba * eout(prog(t, 20.21, 20.5)), 'c')
        if t > 22.06:
            panel(c, b + 200, 'E1.java', [[('Payable.LIMIT', ID), (' = ', PUN), ('200', NUM), (';', PUN)]], ba * eout(prog(t, 22.06, 22.3)), fs=30, lh=54)
        if t > 22.99:
            console(c, b + 360, 'javac · real error', [('cannot assign a value to', FALSEC, eout(prog(t, 23.94, 24.2))), ('static final variable LIMIT', FALSEC, eout(prog(t, 25.23, 25.5)))],
                    ba * eout(prog(t, 22.99, 23.25)), FALSEC, fs=34, lh=52)
    # C: default methods
    ca = eout(prog(t, 26.97, 27.25)) * (1 - prog(t, 32.3, 32.55))
    if ca > 0:
        badge(c, 'since Java 8', W / 2, S0 + 35, POOL, eback(prog(t, 27.26, 27.6)) * ca, 34)
        b = panel(c, S0 + 95, 'Payable.java', DEF, ca, fs=30, lh=54, hl=(1, '  ', 'default') if t > 29.01 else None, hl_col=POOL)
        if t > 30.68: slam(c, 'both can contain code', W / 2, b + 140, 64, TRUEC, eback(prog(t, 30.68, 31.0)), ca, 10)
    # D: one vs many
    da = eout(prog(t, 32.46, 32.75)) * (1 - prog(t, 40.85, 41.1))
    if da > 0:
        if t > 33.63:
            for j, (s, col, at) in enumerate((('extends ONE class', STACK, 34.12), ('implements MANY interfaces', POOL, 35.85))):
                badge(c, s, W / 2, S0 + 45 + j * 90, col, eback(prog(t, at, at + .3)) * da, 36)
        b = S0 + 170
        if t > 35.85:
            b = panel(c, b, 'Wallet.java · compiles', OK, da * eout(prog(t, 35.85, 36.1)), fs=29, lh=52, hl=(1, '  implements', ' Payable, Refundable') if t > 36.84 else None, hl_col=TRUEC)
        if t > 37.76:
            b = panel(c, b + 40, 'E2.java', BAD, da * eout(prog(t, 37.76, 38.0)), fs=29, lh=52, hl=(0, 'class Wallet extends', ' Account, Audit'), hl_col=FALSEC)
        if t > 39.48:
            console(c, b + 20, 'javac · real error', [("error: '{' expected", FALSEC, 1)], da * eout(prog(t, 39.48, 39.7)), FALSEC, fs=36, lh=54)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 41.05, [('interface', POOL, 'a capability · Payable', 41.7), ('abstract', STACK, 'shared state · Account', 44.27)], None, None, None, 47.0, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
