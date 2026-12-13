"""Ep30: Overloading vs overriding, which method runs? Old look + safe margins. Times = Om's word times in eps/ep30/voice.mp3.
Real data (IDE-Lab/verification/ep30/Which.java, JDK 21): "a.sound():   woof", "describe(a): describe(Animal)", "describe((Dog) a): describe(Dog)"."""
from oldsafe import *

DUR = 42.0
SFX = []
CLS = [[('class', KW2), (' Animal', KW), (' { String ', PUN), ('sound', FN), ('() { ', PUN), ('return', KW2), (' "..."', STR), ('; } }', PUN)],
       [('class', KW2), (' Dog', KW), (' extends', KW2), (' Animal', KW), (' {', PUN)], [('  @Override', STACK), (' String ', PUN), ('sound', FN), ('() { ', PUN), ('return', KW2), (' "woof"', STR), ('; } }', PUN)],
       [('Animal', KW), (' a = ', PUN), ('new', KW2), (' Dog', KW), ('();', PUN)]]
OVL = [[('static', KW2), (' String ', PUN), ('describe', FN), ('(', PUN), ('Animal', KW), (' a)', PUN)], [('static', KW2), (' String ', PUN), ('describe', FN), ('(', PUN), ('Dog', KW), (' d)', PUN)],
       [('Animal', KW), (' a = ', PUN), ('new', KW2), (' Dog', KW), ('();', PUN)], [('describe', FN), ('(a);', PUN)]]
CAST = [[('describe', FN), ('((', PUN), ('Dog', KW), (') a);', PUN)]]
CAPS = [
    (6.07, 15.6, [('Overriding', TRUEC), (': decided at ', TXT), ('runtime', TRUEC)]),
    (15.75, 29.4, [('Overloading', STACK), (': decided at ', TXT), ('compile time', STACK)]),
    (29.5, 33.3, [('Cast → the ', TXT), ('Dog', STACK), (' overload runs', TXT)]),
]
SFX += [(0.89, 'pop'), (1.81, 'pop2'), (3.6, 'ding'), (5.37, 'buzz'), (5.9, 'whoosh'), (6.07, 'swell'), (7.54, 'pop'), (8.66, 'pop2'), (11.79, 'ding'),
        (13.8, 'found'), (15.75, 'whoosh'), (16.37, 'pop'), (19.99, 'pop2'), (21.81, 'buzz'), (25.21, 'found'), (27.44, 'scan'), (29.5, 'whoosh'),
        (30.11, 'pop'), (32.16, 'ding'), (33.46, 'swell'), (34.06, 'pop'), (35.93, 'pop')]
BEAT = (6.07, 33.3)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.65, 6.05))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        slam(c, 'one object', W / 2, 500, 96, POOL, eback(prog(t, 0.89, 1.2)), ho, 14)
        if t > 1.81: text(c, 'two calls', W / 2, 620, F(INTER_BLK, 56), TXT, ho * eout(prog(t, 1.81, 2.05)), 'c')
        if t > 3.05: slam(c, 'acted like a Dog', W / 2, 800, 80, TRUEC, eback(prog(t, 3.6, 3.9)), ho, 14)
        if t > 4.77: slam(c, 'acted like an Animal', W / 2, 960, 80, STACK, eback(prog(t, 5.37, 5.65)), ho, 14)
        c.restore()
    if t < 5.9: return

    # ================= MAIN =================
    header(c, t, 5.95, 'overloading', STACK, 'vs overriding', dy=HDY)
    # A: overriding
    aa = eout(prog(t, 6.07, 6.35)) * (1 - prog(t, 15.55, 15.8))
    if aa > 0:
        hl = (3, '', 'Animal a = new Dog()') if 6.07 < t < 8.5 else ((2, '', '  @Override') if 8.66 < t < 11.5 else None)
        b = panel(c, S0, 'Which.java', CLS, aa, fs=23, lh=50, hl=hl, hl_col=TRUEC)
        if t > 9.84:
            b = console(c, b + 30, '▶ real output', [('a.sound():   woof', TRUEC, eout(prog(t, 11.79, 12.0)))], aa * eout(prog(t, 9.84, 10.1)), TRUEC, fs=40, lh=58)
        if t > 12.44: badge(c, 'runtime: the REAL object (Dog)', W / 2, b + 60, TRUEC, eback(prog(t, 13.8, 14.1)) * aa, 34)
    # B: overloading
    ba = eout(prog(t, 15.75, 16.0)) * (1 - prog(t, 29.35, 29.6))
    if ba > 0:
        hl = None
        if 16.37 < t < 19.6: hl = (0, 'static String', ' describe')
        elif 19.72 < t < 26.9: hl = (3, '', 'describe(a)')
        elif t > 27.44: hl = (2, '', 'Animal')
        b = panel(c, S0, 'Which.java', OVL, ba, fs=27, lh=52, hl=hl, hl_col=STACK)
        if t > 21.11:
            b = console(c, b + 30, '▶ real output', [('describe(a): describe(Animal)', STACK, eout(prog(t, 21.81, 22.05)))], ba * eout(prog(t, 21.11, 21.35)), STACK, fs=36, lh=56)
        if t > 22.91: text(c, 'not Dog', W / 2, b + 70, F(INTER_BLK, 44), FALSEC, ba * eout(prog(t, 22.91, 23.15)), 'c')
        if t > 23.9: badge(c, 'compile time: the DECLARED type', W / 2, b + 160, STACK, eback(prog(t, 25.21, 25.5)) * ba, 32)
        if t > 27.44: text(c, 'javac only sees  Animal a', W / 2, b + 270, F(MONO_B, 34), TXT, ba * eout(prog(t, 27.44, 27.7)), 'c')
    # C: cast
    ca = eout(prog(t, 29.5, 29.75)) * (1 - prog(t, 33.3, 33.55))
    if ca > 0:
        b = panel(c, S0, 'Which.java', CAST, ca, fs=34, lh=62, hl=(0, 'describe((', 'Dog') if t > 30.11 else None, hl_col=STACK)
        if t > 31.11:
            console(c, b + 30, '▶ real output', [('describe((Dog) a): describe(Dog)', TRUEC, eout(prog(t, 32.16, 32.4)))], ca * eout(prog(t, 31.11, 31.35)), TRUEC, fs=32, lh=56)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 33.46, [('overriding', TRUEC, 'follows the object', 34.06), ('overloading', STACK, 'follows the variable type', 35.93)], None, None, None, 38.16, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
