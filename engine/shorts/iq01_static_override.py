"""Interview Q 01: Can you override a static method? Old look + safe margins. Times = Om's word times in eps/iq01/voice.mp3.
Real data (IDE-Lab/verification/iq01, JDK 21): StaticHide.java prints 'Parent';
StaticOverride.java -> 'StaticOverride.java:5: error: static methods cannot be annotated with @Override'."""
import math
from oldsafe import *

DUR = 31.0
SFX = []
TAG, TAGC = 'INTERVIEW Q', STACK
C = [
    [('class', KW2), (' Parent', KW), (' {', PUN)],
    [('  static', KW2), (' String', KW), (' who', FN), ('() { ', PUN), ('return', KW2), (' "Parent"', STR), ('; }', PUN)],
    [('}', PUN)],
    [('class', KW2), (' Child', KW), (' extends', KW2), (' Parent', KW), (' {', PUN)],
    [('  static', KW2), (' String', KW), (' who', FN), ('() { ', PUN), ('return', KW2), (' "Child"', STR), ('; }', PUN)],
    [('}', PUN)],
    [('Parent', KW), (' p ', ID), ('=', OP), (' new', KW2), (' Child', KW), ('();', PUN)],
    [('System', KW), ('.out', ID), ('.println', FN), ('(', PUN), ('p', ID), ('.who', FN), ('());', PUN)],
]
OV = [('  @Override', KW2)]

CAPS = [
    (5.7, 11.3, [('Parent p = new Child()', TXT), (' → prints ', MUTED), ('Parent', STACK)]),
    (11.41, 18.95, [('static', KW2), (' = picked by ', TXT), ('reference type', STACK), (' at compile time', TXT)]),
    (19.0, 24.15, [('@Override', KW2), (' on static → ', TXT), ('compile error', FALSEC)]),
]
SFX += [(0.2, 'pop'), (1.48, 'boom'), (4.43, 'pop2'), (5.13, 'whoosh'), (5.5, 'swell'), (6.3, 'pop'), (8.59, 'scan'),
        (9.7, 'ding'), (10.67, 'buzz'), (14.54, 'found'), (17.19, 'boom'), (19.38, 'pop2'), (21.28, 'buzz'),
        (24.23, 'swell'), (24.81, 'boom'), (26.34, 'pop')]
BEAT = (5.8, 24.0)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 5.6) =================
    ho = 1 - eio(prog(t, 5.25, 5.7))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · INTERVIEW Q', W / 2, 340, STACK, eback(prog(t, 0.0, 0.35)), 36)
        slam(c, 'Can you override', W / 2, 620, 96, TXT, eback(prog(t, 1.48, 1.8)), ho, 10)
        slam(c, 'a static method?', W / 2, 740, 96, KW2, eback(prog(t, 2.42, 2.75)), ho, 14)
        if t > 3.55:
            text(c, 'most people say', W / 2, 960, F(INTER_SB, 40), MUTED, ho * eout(prog(t, 3.55, 3.85)), 'c')
            slam(c, 'YES', W / 2, 1130, 170, TRUEC, eback(prog(t, 4.43, 4.7), 2.4), ho, 20)
        if t > 5.13: text(c, 'watch.', W / 2, 1300, F(INTER_BLK, 60), TXT, ho * eout(prog(t, 5.13, 5.3)), 'c')
        c.restore()
    if t < 5.6: return

    # ================= MAIN =================
    header(c, t, 5.6, 'static', KW2, 'override?', dy=HDY, tag=TAG, tag_col=TAGC)
    lines = [l[:] for l in C]
    if t > 19.06: lines = C[:4] + [OV] + C[4:]
    hl = None
    if 8.14 < t < 11.3: hl = (7, 'System.out.println(', 'p.who')
    if 13.8 < t < 18.9: hl = (6, '', 'Parent')
    bot = panel(c, S0, 'StaticHide.java', lines, 1, fs=25, lh=42, hl=hl, hl_col=STACK)
    if t > 19.06:
        k = .5 + .5 * math.sin((t - 19.06) * 8)
        fm = F(MONO_B, 25); y = S0 + 100 + 4 * 42
        rrect(c, 132 - 4, y - 29, 132 + fm.measureText('  @Override') + 6, y + 10, 8, P(FALSEC, (.4 + .5 * k), stroke=3))
    y1 = bot + 30
    # console: Parent, not Child
    ca = eout(prog(t, 9.24, 9.5)) * (1 - prog(t, 18.9, 19.2))
    if ca > 0:
        console(c, y1, '▶ real output', [('Parent', STACK, 1)], ca, STACK, fs=44, lh=60, min_rows=1)
        if t > 10.41:
            text(c, 'not', 420, y1 + 108, F(INTER_B, 34), MUTED, ca * eout(prog(t, 10.41, 10.6)))
            text(c, 'Child', 500, y1 + 110, F(MONO_B, 44), FALSEC, ca * eout(prog(t, 10.67, 10.9)))
            strike(c, 496, 500 + F(MONO_B, 44).measureText('Child') + 4, y1 + 96, eio(prog(t, 10.75, 11.1)), FALSEC, ca)
    # explanation
    ea = eout(prog(t, 11.41, 11.7)) * (1 - prog(t, 18.9, 19.2))
    if ea > 0:
        y2 = y1 + 180
        badge(c, 'static → belongs to the class', W / 2, y2, KW2, eback(prog(t, 11.84, 12.1)) * ea, 30)
        if t > 14.54: badge(c, 'chosen by reference type: Parent', W / 2, y2 + 90, STACK, eback(prog(t, 14.54, 14.8)) * ea, 30)
        if t > 15.59: text(c, 'at compile time', W / 2, y2 + 170, F(INTER_B, 34), TXT, ea * eout(prog(t, 15.59, 15.9)), 'c')
        if t > 17.19:
            slam(c, 'METHOD HIDING', W / 2, y2 + 280, 80, STACK, eback(prog(t, 17.19, 17.5)), ea, 14)
            text(c, '≠ overriding', W / 2, y2 + 350, F(INTER_BLK, 44), FALSEC, ea * eout(prog(t, 18.09, 18.3)), 'c')
    # compiler error
    if t > 21.28:
        k = eout(prog(t, 21.28, 21.55)) * (1 - prog(t, 24.0, 24.3))
        console(c, y1 + 40, 'javac · compile error', [('StaticOverride.java:5: error:', FALSEC, 1), ('static methods cannot be', FALSEC, 1), ('annotated with @Override', FALSEC, 1)], k, FALSEC, fs=30, lh=46)

    end_card(c, t, 24.23, [('Answer', FALSEC, 'NO', 24.81), ('static', STACK, 'hidden, never overridden', 26.34)],
             None, None, None, 28.26, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
