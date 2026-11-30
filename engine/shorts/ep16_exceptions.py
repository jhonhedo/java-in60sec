"""Ep16: checked vs unchecked exceptions. Old Ep 1-3 look with Instagram safe margins (text y 250..1560).
Times = Om's word times in eps/ep16/voice.mp3.
Real data (IDE-Lab/verification/ep16, JDK 21): Checked.java -> 'Checked.java:4: error: unreported exception IOException;
must be caught or declared to be thrown'. Unchecked.java compiles, then: 'Exception in thread "main"
java.lang.NullPointerException: Cannot invoke "String.length()" because "name" is null'."""
import math
from base import *

DUR = 44.5
SFX = []
HDY = 230
CAP_Y = 1500
S0 = 470

A1 = [('Files', KW), ('.readString', FN), ('(', PUN), ('Path', KW), ('.of', FN), ('(', PUN), ('"config.txt"', STR), ('));', PUN)]
B1 = [('String', KW), (' name ', ID), ('=', OP), (' null', KW2), (';', PUN)]
B2 = [('name', ID), ('.length', FN), ('();', PUN)]
HA, HB1, HB2 = (0.05, 0.8), (2.0, 2.4), (2.4, 2.9)
for toks, r in ((A1, HA), (B1, HB1), (B2, HB2)): type_ev(SFX, r, txt(toks))

CAPS = [
    (6.6, 12.95, [('Checked', STACK), (': the compiler forces you to handle it', TXT)]),
    (13.0, 20.45, [('Unchecked', FALSEC), (': compiles fine, crashes at runtime', TXT)]),
    (20.5, 24.4, [('extends RuntimeException', FALSEC), (' → unchecked', TXT)]),
    (24.45, 31.4, [('Checked', STACK), (' = outside your control', TXT)]),
    (31.44, 35.85, [('Unchecked', FALSEC), (' = bugs. Fix them.', TXT)]),
]
SFX += [(0.99, 'buzz'), (3.0, 'ding'), (4.42, 'boom'), (5.88, 'boom'), (6.3, 'whoosh'), (6.6, 'swell'), (7.27, 'scan'),
        (7.86, 'pop2'), (9.79, 'found'), (11.45, 'buzz'), (13.13, 'whoosh'), (14.67, 'pop2'), (16.37, 'found'),
        (17.72, 'ding'), (19.64, 'boom'), (20.54, 'swell'), (21.59, 'pop'), (22.14, 'found'), (23.5, 'tick'),
        (24.46, 'whoosh'), (27.27, 'pop'), (28.29, 'pop'), (29.38, 'pop2'), (30.21, 'pop2'), (31.44, 'whoosh'),
        (34.05, 'buzz'), (34.97, 'ding'), (35.89, 'swell'), (36.1, 'pop'), (38.3, 'pop')]
BEAT = (6.7, 35.7)

def panel(c, top, fname, lines, a, fs=30, lh=56, hl=None, hl_col=None):
    """static code panel; lines = list of tokens; hl = (line, start_text, word) to box."""
    if a <= 0: return top
    bot = top + 76 + lh * len(lines)
    rrect(c, 50, top, 1030, bot, 28, P(PANEL, .92 * a)); rrect(c, 50, top, 1030, bot, 28, P('#2A3654', a, stroke=2))
    for i, col in enumerate(['#FF5F57', '#FEBC2E', '#28C840']): c.drawCircle(88 + i * 30, top + 36, 9, P(col, a))
    text(c, fname, 540, top + 45, F(INTER_SB, 24), MUTED, a, 'c')
    fm = F(MONO_B, fs)
    for i, toks in enumerate(lines):
        y = top + 100 + i * lh
        text(c, str(i + 1), 104, y, F(MONO_R, fs - 5), MUTED, a, 'r')
        tokens_draw(c, toks, 999, 132, y, fm, a)
    if hl:
        i, pre, word = hl; y = top + 100 + i * lh
        x0 = 132 + fm.measureText(pre)
        rrect(c, x0 - 4, y - fs - 4, x0 + fm.measureText(word) + 4, y + 12, 8, P(hl_col, a, stroke=3))
    return bot

def errbox(c, top, title, lines, col, a, fs=30):
    if a <= 0: return
    h = 70 + len(lines) * (fs + 16)
    rrect(c, 50, top, 1030, top + h, 24, P('#1C0A0E' if col == FALSEC else '#06101C', .95 * a)); rrect(c, 50, top, 1030, top + h, 24, P(col, a, stroke=2.5))
    text(c, title, 84, top + 44, F(INTER_SB, 24), MUTED, a)
    for i, s in enumerate(lines): text(c, s, 84, top + 96 + i * (fs + 16), F(MONO_B, fs), col, a)

def node(c, x, y, s, col, a, k=1.0, glow=0.0, w=None):
    if a <= 0 or k <= 0: return
    f = F(MONO_B, 30); w = w or f.measureText(s) + 50
    c.save(); c.translate(x, y); c.scale(k, k)
    if glow > 0: rrect(c, -w / 2 - 8, -38, w / 2 + 8, 38, 22, P(col, .6 * glow * a, blur=14))
    rrect(c, -w / 2, -32, w / 2, 32, 18, P('#0D1730', .97 * a)); rrect(c, -w / 2, -32, w / 2, 32, 18, P(col, a, stroke=3))
    text(c, s, 0, 11, f, col, a, 'c'); c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.5) =================
    ho = 1 - eio(prog(t, 6.15, 6.6))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = code_panel(c, t, 0.0, [(A1, HA)], 360, 'Checked.java', fs=30, lh=56, active=0 if t < 1.9 else -1)
        if t > 0.99:
            badge(c, "✗  won't compile", W / 2, bot + 50, FALSEC, eback(prog(t, 0.99, 1.3)), 32)
        if t > 1.95:
            bot2 = code_panel(c, t, 1.95, [(B1, HB1), (B2, HB2)], bot + 120, 'Unchecked.java', fs=30, lh=56, active=1 if t < 4.4 else -1)
            if t > 3.0: badge(c, '✓  compiles', 300, bot2 + 50, TRUEC, eback(prog(t, 3.0, 3.3)), 32)
            if t > 4.42:
                badge(c, '…then crashes at runtime', 690, bot2 + 50, FALSEC, eback(prog(t, 4.42, 4.7)), 28)
                c.drawRect(skia.Rect.MakeWH(W, H), P(FALSEC, .14 * math.exp(-(t - 4.42) * 4) * ho))
        if t > 5.88: slam(c, 'WHY?', W / 2, 1380, 200, STACK, eback(prog(t, 5.88, 6.15), 2.6), ho)
        c.restore()
    if t < 6.5: return

    # ================= MAIN =================
    header(c, t, 6.55, 'checked', STACK, 'vs unchecked', dy=HDY)

    # --- A: checked ---
    aa = eout(prog(t, 6.6, 6.95)) * (1 - prog(t, 12.8, 13.1))
    if aa > 0:
        bot = panel(c, S0, 'Checked.java', [A1], aa, hl=(0, 'Files', '.readString') if t > 7.27 else None, hl_col=STACK)
        if t > 7.86: badge(c, 'throws IOException', W / 2, bot + 60, STACK, eback(prog(t, 7.86, 8.15)) * aa, 30)
        if t > 9.79: slam(c, 'CHECKED', W / 2, bot + 220, 110, STACK, eback(prog(t, 9.79, 10.1), 2.4), aa, 14)
        if t > 11.45:
            errbox(c, bot + 290, 'javac · compile error', ['Checked.java:4: error:', 'unreported exception IOException;', 'must be caught or declared', 'to be thrown'], FALSEC, aa * eout(prog(t, 11.45, 11.75)), 28)

    # --- B: unchecked ---
    ba = eout(prog(t, 13.0, 13.35)) * (1 - prog(t, 20.3, 20.6))
    if ba > 0:
        bot = panel(c, S0, 'Unchecked.java', [B1, B2], ba, hl=(1, 'name', '.length') if t > 13.67 else None, hl_col=FALSEC)
        if t > 14.67: badge(c, 'can throw NullPointerException', W / 2, bot + 60, FALSEC, eback(prog(t, 14.67, 14.95)) * ba, 28)
        if t > 16.37: slam(c, 'UNCHECKED', W / 2, bot + 220, 100, FALSEC, eback(prog(t, 16.37, 16.7), 2.4), ba * (1 - prog(t, 19.4, 19.65)), 14)
        if t > 17.72 and t < 19.65:
            badge(c, '✓  javac: no error', W / 2, bot + 340, TRUEC, eback(prog(t, 17.72, 18.0)) * ba, 30)
        if t > 19.64:
            k = eout(prog(t, 19.64, 19.9))
            c.drawRect(skia.Rect.MakeWH(W, H), P(FALSEC, .12 * math.exp(-(t - 19.64) * 4) * ba))
            errbox(c, bot + 150, 'java · runtime crash', ['Exception in thread "main"', 'java.lang.NullPointerException:', 'Cannot invoke "String.length()"', 'because "name" is null'], FALSEC, ba * k, 28)

    # --- C: hierarchy ---
    ca = eout(prog(t, 20.54, 20.9)) * (1 - prog(t, 24.3, 24.6))
    if ca > 0:
        hi = eout(prog(t, 22.14, 22.5))
        P_ = {'Throwable': (540, 560), 'Exception': (540, 700), 'IOException': (300, 860), 'RuntimeException': (760, 860), 'NullPointerException': (760, 1020)}
        def edge(a_, b_, col, al):
            (x1, y1), (x2, y2) = P_[a_], P_[b_]; c.drawLine(x1, y1 + 32, x2, y2 - 32, P(col, al, stroke=3))
        edge('Throwable', 'Exception', MUTED, ca); edge('Exception', 'IOException', STACK, ca)
        edge('Exception', 'RuntimeException', FALSEC if hi > .5 else MUTED, ca); edge('RuntimeException', 'NullPointerException', FALSEC if hi > .5 else MUTED, ca)
        node(c, *P_['Throwable'], 'Throwable', MUTED, ca, eback(prog(t, 20.54, 20.8)))
        node(c, *P_['Exception'], 'Exception', TXT, ca, eback(prog(t, 20.7, 21.0)))
        node(c, *P_['IOException'], 'IOException', STACK, ca, eback(prog(t, 20.9, 21.2)))
        node(c, *P_['RuntimeException'], 'RuntimeException', FALSEC, ca, eback(prog(t, 21.59, 21.9)), hi * (.5 + .3 * math.sin(t * 6)))
        node(c, *P_['NullPointerException'], 'NullPointerException', FALSEC, ca, eback(prog(t, 21.8, 22.1)), hi * (.5 + .3 * math.sin(t * 6)))
        text(c, 'checked', 300, 940, F(INTER_BLK, 34), STACK, ca * eout(prog(t, 21.0, 21.3)), 'c')
        if t > 23.3:
            rrect(c, 520, 800, 1000, 1130, 26, P(FALSEC, .9 * ca * eout(prog(t, 23.3, 23.6)), stroke=3))
            text(c, 'unchecked', 760, 1180, F(INTER_BLK, 40), FALSEC, ca * eout(prog(t, 23.3, 23.6)), 'c', glow=8)

    # --- D: checked = outside your control -> catch or throws ---
    da = eout(prog(t, 24.46, 24.8)) * (1 - prog(t, 31.3, 31.6))
    if da > 0:
        slam(c, 'outside your control', W / 2, S0 + 80, 64, STACK, eback(prog(t, 25.85, 26.2)), da, 10)
        for j, (s, at) in enumerate((('missing file', 27.27), ('network failure', 28.29))):
            badge(c, s, 300 + j * 480, S0 + 190, STACK, eback(prog(t, at, at + .3)) * da, 30)
        if t > 29.38:
            k = eout(prog(t, 29.38, 29.65))
            panel(c, S0 + 280, 'option 1 · catch it', [[('try', KW2), (' { ', PUN), ('load', FN), ('(); }', PUN)],
                                                     [('catch', KW2), (' (', PUN), ('IOException', KW), (' e', ID), (') { ', PUN), ('...', MUTED), (' }', PUN)]], da * k, lh=54)
        if t > 30.21:
            k = eout(prog(t, 30.21, 30.5))
            panel(c, S0 + 580, 'option 2 · declare it', [[('void', KW), (' load', FN), ('() ', PUN), ('throws', KW2), (' IOException', KW)]], da * k, lh=54)

    # --- E: unchecked = bugs -> fix them ---
    ea = eout(prog(t, 31.44, 31.8)) * (1 - prog(t, 35.7, 36.0))
    if ea > 0:
        slam(c, 'bugs in your code', W / 2, S0 + 80, 70, FALSEC, eback(prog(t, 32.6, 32.95)), ea, 10)
        if t > 34.05:
            k = eout(prog(t, 34.05, 34.3))
            bot = panel(c, S0 + 180, "don't", [[('catch', KW2), (' (', PUN), ('NullPointerException', KW), (' e', ID), (')', PUN)]], ea * k, lh=54)
            c.drawLine(110, S0 + 180 + 88, 110 + 820 * eio(prog(t, 34.2, 34.6)), S0 + 180 + 88, P(FALSEC, ea * k, stroke=6))
        if t > 34.97:
            k = eout(prog(t, 34.97, 35.25))
            panel(c, S0 + 400, 'fix the bug', [[('if', KW2), (' (', PUN), ('name', ID), (' != ', OP), ('null', KW2), (') ', PUN), ('name', ID), ('.length', FN), ('();', PUN)]], ea * k, lh=54)
            badge(c, '✓', 960, S0 + 400 + 110, TRUEC, eback(prog(t, 34.97, 35.25)) * ea, 30)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 35.89, [('checked', STACK, 'compiler makes you', 36.1), ('unchecked', FALSEC, 'production does', 38.3)],
             None, None, None, 40.09, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
