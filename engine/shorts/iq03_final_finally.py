"""Interview Q 03: final vs finally vs finalize. Old look + safe margins. Times = Om's word times in eps/iq03/voice.mp3.
Real data (IDE-Lab/verification/iq03/Finally.java, JDK 21): output 'finally runs, even after return' then 'result = 1';
javac -Xlint:removal: 'warning: [removal] finalize() in Object has been deprecated and marked for removal'."""
import math
from oldsafe import *

DUR = 32.0
SFX = []
TAG, TAGC = 'INTERVIEW Q', STACK
FIN = [[('static', KW2), (' int', KW), (' test', FN), ('() {', PUN)], [('  try', KW2), (' { ', PUN), ('return', KW2), (' 1', NUM), ('; }', PUN)],
       [('  finally', KW2), (' { ', PUN), ('println', FN), ('(', PUN), ('"finally runs…"', STR), ('); }', PUN)], [('}', PUN)]]
CAPS = [
    (6.2, 14.35, [('final', POOL), (' = keyword: lock it', TXT)]),
    (14.41, 19.1, [('finally', TRUEC), (' = block: always runs', TXT)]),
    (19.17, 25.25, [('finalize', FALSEC), (' = deprecated method', TXT)]),
]
SFX += [(0.2, 'pop'), (1.57, 'pop2'), (2.26, 'pop2'), (2.98, 'pop2'), (3.96, 'boom'), (5.8, 'whoosh'), (6.2, 'swell'),
        (8.74, 'pop'), (10.94, 'pop'), (13.07, 'pop'), (14.41, 'whoosh'), (16.12, 'found'), (18.4, 'ding'), (19.17, 'whoosh'),
        (22.21, 'buzz'), (24.17, 'buzz'), (25.3, 'swell'), (25.95, 'pop'), (26.62, 'pop'), (27.3, 'pop')]
BEAT = (6.2, 25.1)

def card_head(c, top, name, kind, col, a):
    rrect(c, 50, top, 1030, top + 900, 26, P(col, .07 * a)); rrect(c, 50, top, 1030, top + 900, 26, P(col, a, stroke=3))
    text(c, name, 84, top + 72, F(MONO_B, 60), col, a, glow=8)
    badge(c, kind, 880, top + 52, col, a, 28)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.0) =================
    ho = 1 - eio(prog(t, 5.75, 6.2))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · INTERVIEW Q', W / 2, 340, STACK, eback(prog(t, 0.0, 0.35)), 36)
        for j, (n, col, at) in enumerate((('final', POOL, 1.57), ('finally', TRUEC, 2.26), ('finalize', FALSEC, 2.98))):
            slam(c, n, W / 2, 620 + j * 170, 120, col, eback(prog(t, at, at + .3)), ho, 14)
        if t > 3.96: slam(c, '3 different things', W / 2, 1200, 76, STACK, eback(prog(t, 3.96, 4.25), 2.4), ho, 16)
        c.restore()
    if t < 6.0: return

    # ================= MAIN =================
    header(c, t, 6.05, 'final', POOL, '· finally · finalize', dy=HDY, tag=TAG, tag_col=TAGC)
    top = S0
    # final
    a1 = eout(prog(t, 6.22, 6.5)) * (1 - prog(t, 14.2, 14.45))
    if a1 > 0:
        card_head(c, top, 'final', 'keyword', POOL, a1)
        for j, (what, rule, at, code) in enumerate((('variable', "can't be reassigned", 8.28, 'final int x = 5;'), ('method', "can't be overridden", 10.47, 'final void pay()'),
                                                   ('class', "can't be extended", 12.68, 'final class String'))):
            k = eout(prog(t, at, at + .3))
            if k <= 0: continue
            y = top + 190 + j * 220
            text(c, f'final {what}', 100, y, F(INTER_BLK, 44), TXT, a1 * k)
            text(c, rule, 100, y + 56, F(INTER_B, 34), FALSEC, a1 * k)
            text(c, code, 100, y + 112, F(MONO_B, 30), MUTED, a1 * k)
    # finally
    a2 = eout(prog(t, 14.41, 14.7)) * (1 - prog(t, 19.0, 19.25))
    if a2 > 0:
        card_head(c, top, 'finally', 'block', TRUEC, a2)
        b = panel(c, top + 150, 'Finally.java', FIN, a2, fs=27, lh=50, hl=(2, '  ', 'finally') if t > 16.12 else None, hl_col=TRUEC)
        if t > 17.74:
            console(c, b + 30, '▶ real output', [('finally runs, even after return', TRUEC, eout(prog(t, 17.74, 18.0))), ('result = 1', TXT, eout(prog(t, 18.4, 18.6)))], a2, TRUEC, fs=30, lh=50)
    # finalize
    a3 = eout(prog(t, 19.17, 19.45)) * (1 - prog(t, 25.1, 25.35))
    if a3 > 0:
        card_head(c, top, 'finalize()', 'method', FALSEC, a3)
        text(c, 'called by the GC… maybe', 100, top + 190, F(INTER_B, 40), TXT, a3 * eout(prog(t, 20.51, 20.8)))
        if t > 22.21:
            console(c, top + 260, 'javac -Xlint · real warning', [('warning: [removal] finalize() in', STACK, 1), ('Object has been deprecated and', STACK, 1), ('marked for removal', STACK, 1)],
                    a3 * eout(prog(t, 22.21, 22.5)), STACK, fs=30, lh=48)
        if t > 24.17: slam(c, "DON'T USE IT", W / 2, top + 700, 100, FALSEC, eback(prog(t, 24.17, 24.45), 2.4), a3, 18)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 25.3, [('final', POOL, 'keyword', 25.95), ('finally', TRUEC, 'block', 26.62), ('finalize', FALSEC, 'dead method', 27.3)],
             None, None, None, 28.2, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
