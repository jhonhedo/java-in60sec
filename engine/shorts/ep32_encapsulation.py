"""Ep32: Java Encapsulation (first reel with the 'Java <Topic>:' hook rule).
Layout (John, 14 Dec 2026): code editor on TOP, real-world visual BELOW.
Analogy: public field = open cash box anyone can grab; private field = locked safe; methods = the ATM in front of it.
Times = Om's word times in eps/ep32/voice.mp3.
Real data (IDE-Lab/verification/ep32, JDK 21): Bank.java -> "public field:  balance = -1000000", "private field: balance = 70",
"rejected: invalid amount: 1000000", "private field: balance = 70"; bad/Hack.java -> "error: balance has private access in Account"."""
import math
from oldsafe import *

DUR = 45.0
SFX = []
OPEN = [[('class', KW2), (' OpenAccount', KW), (' {', PUN)], [('  public', FALSEC), (' int', KW), (' balance = ', ID), ('100', NUM), ('; }', PUN)]]
HACK = [[('open.balance = ', ID), ('-1_000_000', NUM), (';', PUN), ('  // from outside', MUTED)]]
PRIV = [[('class', KW2), (' Account', KW), (' {', PUN)], [('  private', TRUEC), (' int', KW), (' balance = ', ID), ('100', NUM), ('; }', PUN)]]
HACK2 = [[('acc.balance = ', ID), ('-1_000_000', NUM), (';', PUN)]]
METH = [[('private', TRUEC), (' int', KW), (' balance = ', ID), ('100', NUM), (';', PUN)], [('public void', KW2), (' withdraw', FN), ('(int amount) {', PUN)],
        [('  if', KW2), (' (amount <= 0 || amount > balance)', PUN)], [('    throw new', KW2), (' IllegalArgumentException', KW), ('(...);', PUN)],
        [('  balance -= amount;', ID)], [('}', PUN)]]
CAPS = [
    (6.73, 15.6, [('public', FALSEC), (' field = an open cash box', TXT)]),
    (15.79, 22.0, [('private', TRUEC), (' = a locked safe', TXT)]),
    (22.24, 32.0, [('Methods', POOL), (' = the ATM: it checks requests', TXT)]),
    (32.19, 37.4, [('Encapsulation', TRUEC), (' = hide · expose · validate', TXT)]),
]
SFX += [(0.0, 'boom'), (1.57, 'pop'), (3.7, 'pop2'), (4.52, 'buzz'), (5.86, 'pop'), (6.55, 'whoosh'), (6.73, 'swell'), (7.62, 'pop'), (9.01, 'pop2'),
        (11.01, 'buzz'), (12.27, 'scan'), (13.18, 'ding'), (14.33, 'pop'), (14.97, 'pop'), (15.79, 'whoosh'), (16.31, 'pop2'), (17.48, 'pop'), (18.24, 'buzz'),
        (19.07, 'scan'), (20.01, 'buzz'), (22.24, 'whoosh'), (23.73, 'pop'), (25.22, 'pop'), (26.33, 'ding'), (27.6, 'pop'), (28.81, 'buzz'), (31.11, 'ding'),
        (32.19, 'whoosh'), (33.75, 'pop'), (34.7, 'pop'), (35.96, 'pop'), (37.59, 'swell'), (38.0, 'pop'), (39.26, 'pop')]
BEAT = (6.73, 37.4)

GOLD = '#F2C14E'

def person(c, x, y, col, a, label=None):
    if a <= 0: return
    c.drawCircle(x, y - 70, 30, P(col, a))
    rrect(c, x - 42, y - 30, x + 42, y + 60, 30, P(col, .85 * a))
    if label: text(c, label, x, y + 105, F(INTER_B, 26), MUTED, a, 'c')

def arrow(c, x1, y1, x2, y2, col, a, w=5):
    if a <= 0: return
    c.drawLine(x1, y1, x2, y2, P(col, a, stroke=w))
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): c.drawLine(x2, y2, x2 + 22 * math.cos(ang + d), y2 + 22 * math.sin(ang + d), P(col, a, stroke=w))

def cash_box(c, x, y, a, value, vcol):
    if a <= 0: return
    rrect(c, x - 170, y - 40, x + 170, y + 110, 18, P('#3A2A12', a)); rrect(c, x - 170, y - 40, x + 170, y + 110, 18, P(GOLD, a, stroke=4))
    c.save(); c.translate(x - 170, y - 40); c.rotate(-28)
    rrect(c, 0, -26, 340, 0, 10, P('#3A2A12', a)); rrect(c, 0, -26, 340, 0, 10, P(GOLD, a, stroke=4)); c.restore()
    for j in range(5): c.drawCircle(x - 110 + j * 55, y - 30, 22, P(GOLD, a))
    text(c, 'balance', x, y + 40, F(INTER_B, 28), MUTED, a, 'c')
    text(c, value, x, y + 90, F(MONO_B, 40), vcol, a, 'c')

def safe(c, x, y, a, value, vcol):
    if a <= 0: return
    rrect(c, x - 190, y - 150, x + 190, y + 150, 26, P('#1A2236', a)); rrect(c, x - 190, y - 150, x + 190, y + 150, 26, P(TRUEC, a, stroke=5))
    c.drawCircle(x + 110, y - 10, 46, P(TRUEC, a, stroke=5)); c.drawLine(x + 110, y - 56, x + 110, y - 30, P(TRUEC, a, stroke=5))
    padlock(c, x - 60, y - 40, 90, TRUEC, 1.0, a)
    text(c, 'balance', x - 60, y + 70, F(INTER_B, 26), MUTED, a, 'c')
    text(c, value, x - 60, y + 115, F(MONO_B, 38), vcol, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.2, 6.65))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        slam(c, 'Java Encapsulation', W / 2, 400, 86, TRUEC, eback(prog(t, 0.0, 0.35)), ho, 14)
        b = panel(c, 490, 'OpenAccount.java', OPEN, ho * eout(prog(t, 1.57, 1.85)), fs=32, lh=60, hl=(1, '', '  public') if t > 2.17 else None, hl_col=FALSEC)
        if t > 3.0:
            k = ho * eout(prog(t, 3.0, 3.3))
            cash_box(c, 650, b + 330, k, '-1,000,000' if t > 4.52 else '100', FALSEC if t > 4.52 else GOLD)
            person(c, 200, b + 330, MUTED, k, 'anyone')
            if t > 3.7: arrow(c, 260, b + 300, 450, b + 300, FALSEC, ho * eout(prog(t, 3.7, 4.0)))
        if t > 5.86: text(c, 'I just did.', W / 2, b + 600, F(INTER_BLK, 50), STACK, ho * eout(prog(t, 5.86, 6.1)), 'c')
        c.restore()
    if t < 6.55: return

    # ================= MAIN: code on top, real-world visual below =================
    header(c, t, 6.6, 'Java Encapsulation', TRUEC, '', dy=HDY)
    VY = 1110
    # A: public field = open cash box
    aa = eout(prog(t, 6.73, 7.0)) * (1 - prog(t, 15.6, 15.85))
    if aa > 0:
        b = panel(c, S0, 'OpenAccount.java', OPEN, aa, fs=28, lh=52, hl=(1, '', '  public') if 7.62 < t < 8.8 else None, hl_col=FALSEC)
        if t > 8.79: b = panel(c, b + 20, 'Bank.java', HACK, aa * eout(prog(t, 8.79, 9.05)), fs=26, lh=52, hl=(0, 'open.balance = ', '-1_000_000') if t > 10.08 else None, hl_col=FALSEC)
        if t > 12.27: console(c, b + 20, '▶ real output', [('public field: balance = -1000000', FALSEC, eout(prog(t, 13.18, 13.4)))], aa * eout(prog(t, 12.27, 12.5)), FALSEC, fs=28, lh=50)
        cash_box(c, 650, VY, aa, '-1,000,000' if t > 11.01 else '100', FALSEC if t > 11.01 else GOLD)
        person(c, 190, VY + 10, MUTED, aa, 'outside code')
        if t > 9.01: arrow(c, 250, VY - 10, 450, VY - 10, FALSEC, aa * eout(prog(t, 9.01, 9.3)))
        if t > 14.33: badge(c, 'no check', 420, VY + 250, FALSEC, eback(prog(t, 14.33, 14.6)) * aa, 34)
        if t > 14.97: badge(c, 'no error', 720, VY + 250, FALSEC, eback(prog(t, 14.97, 15.25)) * aa, 34)
    # B: private = locked safe
    ba = eout(prog(t, 15.79, 16.05)) * (1 - prog(t, 22.0, 22.25))
    if ba > 0:
        b = panel(c, S0, 'Account.java', PRIV, ba, fs=28, lh=52, hl=(1, '', '  private') if t > 16.31 else None, hl_col=TRUEC)
        if t > 17.03: b = panel(c, b + 20, 'Hack.java', HACK2, ba * eout(prog(t, 17.03, 17.3)), fs=28, lh=52, hl=(0, '', 'acc.balance') if t > 18.24 else None, hl_col=FALSEC)
        if t > 19.07:
            rows = [('error: balance has private', FALSEC, eout(prog(t, 20.01, 20.25))), ('access in Account', FALSEC, eout(prog(t, 21.21, 21.45)))]
            console(c, b + 20, 'javac · real error', rows, ba * eout(prog(t, 19.07, 19.3)), FALSEC, fs=30, lh=48)
        safe(c, 700, VY + 60, ba * eout(prog(t, 16.31, 16.6)), '100', GOLD)
        person(c, 190, VY + 70, MUTED, ba, 'outside code')
        if t > 17.48:
            k = eout(prog(t, 17.48, 17.8)); ex = 250 + 200 * k
            arrow(c, 250, VY + 40, ex, VY + 40, FALSEC, ba)
            if t > 18.24:
                kk = eback(prog(t, 18.24, 18.5)); cx, cy = 480, VY + 40
                c.drawLine(cx - 30 * kk, cy - 30 * kk, cx + 30 * kk, cy + 30 * kk, P(FALSEC, ba, stroke=8))
                c.drawLine(cx - 30 * kk, cy + 30 * kk, cx + 30 * kk, cy - 30 * kk, P(FALSEC, ba, stroke=8))
                text(c, 'blocked', cx, cy + 80, F(INTER_BLK, 34), FALSEC, ba * kk, 'c')
    # C: methods = the ATM in front of the safe
    ca = eout(prog(t, 22.24, 22.5)) * (1 - prog(t, 32.0, 32.25))
    if ca > 0:
        hl = (1, 'public void', ' withdraw') if 23.73 < t < 28.6 else ((2, '  if', ' (amount <= 0 || amount > balance)') if t > 28.81 else None)
        panel(c, S0, 'Account.java', METH, ca, fs=22, lh=42, hl=hl, hl_col=POOL)
        y0 = 930
        safe(c, 860, y0 + 200, ca * .55, '70' if t > 26.33 else '100', GOLD)
        rrect(c, 330, y0, 700, y0 + 470, 24, P('#0F1A2B', ca)); rrect(c, 330, y0, 700, y0 + 470, 24, P(POOL, ca, stroke=4))
        text(c, 'ATM = withdraw()', 515, y0 + 44, F(INTER_B, 26), POOL, ca, 'c')
        rrect(c, 355, y0 + 70, 675, y0 + 330, 14, P('#05101A', ca)); text(c, 'real output', 372, y0 + 100, F(INTER_B, 20), MUTED, ca)
        lines = [('withdraw(30)', TXT, 25.22), ('balance = 70', TRUEC, 26.33), ('withdraw(1000000)', TXT, 27.6), ('rejected: invalid', FALSEC, 28.81),
                 ('amount: 1000000', FALSEC, 29.56), ('balance = 70', TRUEC, 31.11)]
        for j, (s, col, at) in enumerate(lines):
            k = eout(prog(t, at, at + .2))
            if k > 0: text(c, s, 372, y0 + 140 + j * 34, F(MONO_B, 24), col, ca * k)
        for j in range(3): rrect(c, 380 + j * 100, y0 + 360, 450 + j * 100, y0 + 420, 10, P(POOL, .35 * ca))
        person(c, 170, y0 + 260, MUTED, ca, 'outside code')
        arrow(c, 225, y0 + 230, 320, y0 + 230, POOL, ca * eout(prog(t, 25.22, 25.5)))
    # D: encapsulation = a capsule around the data
    da = eout(prog(t, 32.19, 32.45)) * (1 - prog(t, 37.45, 37.7))
    if da > 0:
        slam(c, 'encapsulation', W / 2, S0 + 60, 80, TRUEC, eback(prog(t, 32.65, 33.0)), da, 12)
        for j, (s, col, at) in enumerate((('hide the data', TRUEC, 33.75), ('expose behaviour', POOL, 34.7), ('validate every change', STACK, 35.96))):
            badge(c, s, W / 2, S0 + 170 + j * 95, col, eback(prog(t, at, at + .3)) * da, 36)
        k = eout(prog(t, 33.0, 33.4)); cy = 1180
        if k > 0:
            rrect(c, 140, cy - 150, 940, cy + 150, 150, P(POOL, .14 * da * k)); rrect(c, 140, cy - 150, 940, cy + 150, 150, P(POOL, da * k, stroke=5))
            rrect(c, 360, cy - 70, 720, cy + 70, 70, P(TRUEC, .18 * da * k)); rrect(c, 360, cy - 70, 720, cy + 70, 70, P(TRUEC, da * k, stroke=4))
            text(c, 'private balance', 540, cy + 12, F(MONO_B, 32), TRUEC, da * k, 'c')
            text(c, 'getBalance()', 280, cy - 90, F(MONO_B, 26), POOL, da * eout(prog(t, 34.7, 35.0)), 'c')
            text(c, 'withdraw()', 800, cy + 120, F(MONO_B, 26), POOL, da * eout(prog(t, 34.9, 35.2)), 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 37.59, [('fields', TRUEC, 'private', 38.0), ('methods', POOL, 'decide what is allowed', 39.26)], None, None, None, 41.05, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
