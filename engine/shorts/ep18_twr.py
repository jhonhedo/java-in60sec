"""Ep18: try-with-resources. Old Ep 1-3 look, safe margins. Times = Om's word times in eps/ep18/voice.mp3.
Real data (IDE-Lab/verification/ep18, JDK 21): Leak.java -> 'open db', 'working...', 'caught boom' (close never runs);
Twr.java -> 'open db', 'open file', 'working...', 'close file', 'close db', 'caught boom'."""
import math
from oldsafe import *

DUR = 48.4
SFX = []
G1 = [('Conn', KW), (' db ', ID), ('=', OP), (' new', KW2), (' Conn', KW), ('();', PUN)]
G2 = [('work', FN), ('();', PUN), ('          // throws!', MUTED)]
G3 = [('db', ID), ('.close', FN), ('();', PUN), ('        // skipped', MUTED)]
HR = [(0.2, 1.0), (1.0, 1.5), (1.5, 2.1)]
for toks, r in zip((G1, G2, G3), HR): type_ev(SFX, r, txt(toks))
F1 = [('try', KW2), (' (', PUN), ('Conn', KW), (' db ', ID), ('=', OP), (' new', KW2), (' Conn', KW), ('(', PUN), ('"db"', STR), (');', PUN)]
F2 = [('     Conn', KW), (' file ', ID), ('=', OP), (' new', KW2), (' Conn', KW), ('(', PUN), ('"file"', STR), (')) {', PUN)]
F3 = [('    work', FN), ('();', PUN)]
F4 = [('}', PUN)]
FR = [(12.09, 13.3), (13.3, 14.4), (14.4, 14.8), (14.8, 14.9)]
for toks, r in zip((F1, F2, F3), FR): type_ev(SFX, r, txt(toks))

CAPS = [
    (5.8, 11.2, [('One exception → ', TXT), ('close() never runs', FALSEC)]),
    (11.24, 20.9, [('try-with-resources', TRUEC), (' calls close() for you', TXT)]),
    (20.98, 31.2, [('Closed ', TXT), ('before', TRUEC), (' the catch block runs', TXT)]),
    (31.24, 36.25, [('Close order: ', TXT), ('reverse', STACK), (' (last opened, first closed)', TXT)]),
    (36.29, 41.15, [('Works with any ', TXT), ('AutoCloseable', KW)]),
]
SFX += [(2.69, 'buzz'), (3.58, 'boom'), (5.0, 'buzz'), (5.5, 'whoosh'), (5.81, 'swell'), (7.07, 'pop'), (8.06, 'pop'),
        (8.87, 'pop'), (10.18, 'buzz'), (11.24, 'swell'), (14.45, 'scan'), (18.24, 'found'), (19.7, 'tick'),
        (21.92, 'pop'), (22.87, 'pop'), (23.8, 'pop'), (24.6, 'ding'), (25.52, 'ding'), (27.46, 'pop2'), (29.1, 'found'),
        (31.24, 'whoosh'), (33.54, 'scan'), (34.31, 'pop'), (35.22, 'pop'), (37.46, 'pop2'), (38.93, 'pop'),
        (39.66, 'pop'), (40.37, 'pop'), (41.21, 'swell'), (41.5, 'pop'), (42.85, 'pop')]
BEAT = (5.9, 41.0)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 5.8) =================
    ho = 1 - eio(prog(t, 5.45, 5.9))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 360, 'Leak.java', [G1, G2, G3], ho, fs=32, lh=60, typed=HR, t=t,
                    hl=(1, '', 'work();') if t > 3.58 else None, hl_col=FALSEC)
        if t > 3.58: c.drawRect(skia.Rect.MakeWH(W, H), P(FALSEC, .14 * math.exp(-(t - 3.58) * 4) * ho))
        if t > 4.43:
            fm = F(MONO_B, 32); y = 360 + 100 + 2 * 60 - 10
            strike(c, 128, 132 + fm.measureText('db.close();') + 4, y, eio(prog(t, 4.43, 4.9)), FALSEC, ho)
        if t > 2.69: badge(c, 'never closed', W / 2, bot + 70, FALSEC, eback(prog(t, 2.69, 3.0)), 34)
        if t > 5.0: slam(c, 'LEAK', W / 2, 1250, 200, FALSEC, eback(prog(t, 5.0, 5.3), 2.6), ho)
        c.restore()
    if t < 5.85: return

    # ================= MAIN =================
    header(c, t, 5.85, 'try', KW2, 'with resources', dy=HDY)
    # --- A: the leak, real run ---
    aa = eout(prog(t, 5.9, 6.3)) * (1 - prog(t, 11.0, 11.3))
    if aa > 0:
        bot = panel(c, S0, 'Leak.java', [G1, G2, G3], aa, fs=30, lh=54)
        rows = [('open db', TXT, eout(prog(t, 7.07, 7.3))), ('working...', TXT, eout(prog(t, 8.06, 8.3))), ('caught boom', STACK, eout(prog(t, 8.87, 9.1)))]
        cb = console(c, bot + 40, '▶ real run', rows, aa, MUTED, min_rows=4)
        if t > 10.18:
            k = eout(prog(t, 10.18, 10.5))
            text(c, 'close db', 84, bot + 40 + 96 + 3 * 48, F(MONO_B, 32), FALSEC, aa * k * .7)
            strike(c, 80, 84 + F(MONO_B, 32).measureText('close db') + 6, bot + 40 + 96 + 3 * 48 - 10, eio(prog(t, 10.2, 10.6)), FALSEC, aa)
            badge(c, 'no close', 820, bot + 40 + 96 + 3 * 48 - 10, FALSEC, eback(prog(t, 10.18, 10.45)) * aa, 30)

    # --- B: the fix ---
    ba = eout(prog(t, 11.24, 11.6)) * (1 - prog(t, 31.0, 31.3))
    if ba > 0:
        hl = None
        if 14.45 < t < 16.2:
            pass
        bot = panel(c, S0, 'Twr.java', [F1, F2, F3, F4], ba, fs=28, lh=50, typed=FR, t=t)
        if 14.45 < t < 16.3:
            fm = F(MONO_B, 28); g = .5 + .5 * math.sin((t - 14.45) * 8)
            x0 = 132 + fm.measureText('try '); x1 = 132 + fm.measureText('     Conn file = new Conn("file"))')
            rrect(c, x0 - 6, S0 + 100 - 34, x1 + 6, S0 + 150 + 12, 12, P(TRUEC, (.4 + .5 * g) * ba, stroke=3))
            badge(c, 'resources go here', 760, S0 + 30, TRUEC, eback(prog(t, 14.45, 14.75)) * ba, 24)
        if 16.82 < t < 21.0:
            k = (1 - prog(t, 20.7, 21.0))
            badge(c, 'close() called for you', W / 2, bot + 70, TRUEC, eback(prog(t, 18.24, 18.55)) * ba * k, 32)
            if t > 19.7: badge(c, 'even when an exception is thrown', W / 2, bot + 170, STACK, eback(prog(t, 19.7, 20.0)) * ba * k, 28)
        if t > 20.98:
            rows = [('open db', TXT, eout(prog(t, 21.92, 22.15))), ('open file', TXT, eout(prog(t, 22.87, 23.1))),
                    ('working...', TXT, eout(prog(t, 23.8, 24.0))), ('close file', TRUEC, eout(prog(t, 24.6, 24.8))),
                    ('close db', TRUEC, eout(prog(t, 25.52, 25.75))), ('caught boom', STACK, eout(prog(t, 27.46, 27.7)))]
            cb = console(c, bot + 30, '▶ real run', rows, ba * eout(prog(t, 20.98, 21.3)), TRUEC, fs=30, lh=44)
            if t > 29.1: badge(c, 'closed before catch', 800, bot + 30 + 96 + 4 * 44 - 20, TRUEC, eback(prog(t, 29.1, 29.4)) * ba, 26)

    # --- C: reverse order ---
    ca = eout(prog(t, 31.24, 31.6)) * (1 - prog(t, 36.1, 36.4))
    if ca > 0:
        text(c, 'open', 300, S0 + 60, F(INTER_BLK, 44), TXT, ca, 'c'); text(c, 'close', 780, S0 + 60, F(INTER_BLK, 44), TRUEC, ca * eout(prog(t, 32.96, 33.2)), 'c')
        for j, (name, col) in enumerate((('db', POOL), ('file', HEAP))):
            # open order (left): db then file
            y = S0 + 180 + j * 150
            rrect(c, 160, y - 50, 440, y + 50, 20, P('#0D1730', .97 * ca)); rrect(c, 160, y - 50, 440, y + 50, 20, P(col, ca, stroke=3))
            text(c, f'{j + 1}. {name}', 300, y + 14, F(MONO_B, 40), col, ca, 'c')
        for j, (name, col) in enumerate((('file', HEAP), ('db', POOL))):
            y = S0 + 180 + j * 150; k = eback(prog(t, 33.54 + j * .3, 33.85 + j * .3))
            if k <= 0: continue
            c.save(); c.translate(780, y); c.scale(k, k)
            rrect(c, -140, -50, 140, 50, 20, P('#06201A', .97 * ca)); rrect(c, -140, -50, 140, 50, 20, P(TRUEC, ca, stroke=3))
            text(c, f'{j + 1}. {name}', 0, 14, F(MONO_B, 40), TRUEC, ca, 'c'); c.restore()
        if t > 33.54: arrow(c, (450, S0 + 330), (630, S0 + 180), TRUEC, eio(prog(t, 33.54, 34.0)), ca, w=5)
        if t > 34.31:
            slam(c, 'last opened,', W / 2, S0 + 560, 70, STACK, eback(prog(t, 34.31, 34.6)), ca, 10)
            slam(c, 'first closed', W / 2, S0 + 650, 70, TRUEC, eback(prog(t, 35.22, 35.5)), ca, 10)

    # --- D: AutoCloseable ---
    da = eout(prog(t, 36.29, 36.6)) * (1 - prog(t, 41.0, 41.3))
    if da > 0:
        panel(c, S0, 'java.lang', [[('interface', KW2), (' AutoCloseable', KW), (' {', PUN)], [('    void', KW), (' close', FN), ('();', PUN)], [('}', PUN)]], da, fs=34, lh=58,
              hl=(0, 'interface ', 'AutoCloseable') if t > 37.9 else None, hl_col=KW)
        for j, (s, at) in enumerate((('JDBC Connection', 38.93), ('InputStream', 39.66), ('BufferedReader', 40.37))):
            badge(c, s, W / 2, S0 + 360 + j * 100, TRUEC, eback(prog(t, at, at + .3)) * da, 32, font=F(MONO_B, 32))

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 41.21, [('try ( … )', TRUEC, 'closed for sure', 41.5), ('close order', STACK, 'reverse of open', 42.85)],
             None, None, None, 44.2, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
