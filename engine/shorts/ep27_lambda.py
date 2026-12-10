"""Ep27: Functional interfaces, what a lambda really is. Old look + safe margins. Times = Om's word times in eps/ep27/voice.mp3 (atempo 1.048).
Real data (IDE-Lab/verification/ep27, JDK 21): javac Lam.java creates Discount.class, Lam$1.class, Lam.class;
output "anon:   90  class = Lam$1" / "lambda: 90  class = Lam$$Lambda/0x00007fbcfc000400"; javap -p: "private static int lambda$main$0(int);"
bad/Discount.java: "error: Unexpected @FunctionalInterface annotation" / "Discount is not a functional interface" / "multiple non-overriding abstract methods found in interface Discount"."""
from oldsafe import *

DUR = 50.0
SFX = []
IFACE = [[('@FunctionalInterface', STACK)], [('interface', KW2), (' Discount', KW), (' { ', PUN), ('int', KW), (' apply', FN), ('(int price); }', PUN)]]
ANON = [[('Discount', KW), (' anon = ', PUN), ('new', KW2), (' Discount', KW), ('() {', PUN)], [('  public', KW2), (' int', KW), (' apply', FN), ('(int price) {', PUN)],
        [('    return', KW2), (' price - ', PUN), ('10', NUM), ('; }', PUN)], [('};', PUN)]]
LAMBDA = [[('Discount', KW), (' lambda = ', PUN), ('price -> price - ', FN), ('10', NUM), (';', PUN)]]
BAD = [[('@FunctionalInterface', FALSEC)], [('interface', KW2), (' Discount', KW), (' {', PUN)], [('  int', KW), (' apply', FN), ('(int price);', PUN)], [('  int', KW), (' undo', FN), ('(int price);', PUN)], [('}', PUN)]]
CAPS = [
    (6.41, 11.9, [('Functional interface = ', TXT), ('ONE', POOL), (' abstract method', TXT)]),
    (12.19, 19.8, [('Anonymous class → ', TXT), ('Lam$1.class', STACK), (' on disk', TXT)]),
    (19.9, 34.7, [('Lambda → ', TXT), ('no class file', TRUEC), (' · hidden class at runtime', TXT)]),
    (34.83, 43.2, [('@FunctionalInterface', STACK), (' = compile-time check', TXT)]),
]
SFX += [(0.94, 'pop2'), (2.17, 'pop2'), (3.29, 'pop'), (4.12, 'pop'), (5.52, 'boom'), (6.2, 'whoosh'), (6.41, 'swell'), (8.29, 'found'), (10.48, 'pop'),
        (12.19, 'whoosh'), (13.83, 'scan'), (15.79, 'pop2'), (18.79, 'ding'), (19.9, 'whoosh'), (20.42, 'pop'), (24.03, 'ding'), (25.13, 'pop2'),
        (26.03, 'scan'), (28.35, 'found'), (30.46, 'scan'), (33.12, 'ding'), (34.83, 'whoosh'), (38.08, 'pop'), (39.46, 'buzz'), (40.49, 'buzz'),
        (43.42, 'swell'), (43.66, 'pop'), (45.82, 'pop')]
BEAT = (6.41, 43.2)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.95, 6.4))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        slam(c, 'lambda', W / 2, 520, 120, TRUEC, eback(prog(t, 0.94, 1.25)), ho, 14)
        if t > 1.58: text(c, 'is NOT an', W / 2, 640, F(INTER_BLK, 50), FALSEC, ho * eout(prog(t, 1.58, 1.8)), 'c')
        slam(c, 'anonymous class', W / 2, 770, 100, STACK, eback(prog(t, 2.17, 2.45)), ho, 14)
        if t > 3.29: text(c, 'same code · same result', W / 2, 900, F(INTER_B, 42), TXT, ho * eout(prog(t, 3.29, 3.55)), 'c')
        if t > 5.2:
            k = ho * eout(prog(t, 5.2, 5.5))
            text(c, 'Lam$1', 300, 1080, F(MONO_B, 54), STACK, k, 'c'); text(c, 'vs', W / 2, 1080, F(INTER_BLK, 40), MUTED, k, 'c')
            text(c, 'Lam$$Lambda', 760, 1080, F(MONO_B, 54), TRUEC, k, 'c')
        c.restore()
    if t < 6.2: return

    # ================= MAIN =================
    header(c, t, 6.25, 'lambda', TRUEC, 'what it really is', dy=HDY)
    # A: functional interface
    aa = eout(prog(t, 6.41, 6.7)) * (1 - prog(t, 11.95, 12.2))
    if aa > 0:
        b = panel(c, S0, 'Lam.java', IFACE, aa, fs=30, lh=56, hl=(1, 'interface Discount { int', ' apply') if t > 10.48 else None, hl_col=POOL)
        if t > 8.29: badge(c, 'exactly ONE abstract method', W / 2, b + 70, POOL, eback(prog(t, 8.29, 8.6)) * aa, 38)
    # B: anonymous class
    ba = eout(prog(t, 12.19, 12.45)) * (1 - prog(t, 19.85, 20.1))
    if ba > 0:
        b = panel(c, S0, 'Lam.java · anonymous class', ANON, ba, fs=28, lh=50)
        if t > 13.83:
            rows = [('Discount.class', MUTED, 1), ('Lam$1.class', STACK, eout(prog(t, 15.79, 16.0))), ('Lam.class', MUTED, 1)]
            b = console(c, b + 30, 'javac Lam.java → ls *.class', rows, ba * eout(prog(t, 13.83, 14.1)), STACK, fs=34, lh=50)
        if t > 17.71:
            console(c, b + 30, '▶ real output · anon.getClass()', [('Lam$1', STACK, eout(prog(t, 18.79, 19.0)))], ba * eout(prog(t, 17.71, 17.95)), STACK, fs=44, lh=60)
    # C: lambda
    ca = eout(prog(t, 19.9, 20.15)) * (1 - prog(t, 34.75, 35.0))
    if ca > 0:
        b = panel(c, S0, 'Lam.java · lambda', LAMBDA, ca * eout(prog(t, 20.42, 20.7)), fs=29, lh=56, hl=(0, 'Discount lambda = ', 'price -> price - ') if t > 21.08 else None, hl_col=TRUEC)
        o1 = eout(prog(t, 23.45, 23.7)) * (1 - prog(t, 29.9, 30.2))
        if o1 > 0:
            bb = console(c, b + 30, '▶ real output', [('anon:   90', TXT, 1), ('lambda: 90', TRUEC, eout(prog(t, 24.03, 24.25)))], ca * o1, TRUEC, fs=36, lh=52)
            if t > 24.79: badge(c, 'no Lam$2.class', W / 2, bb + 60, TRUEC, eback(prog(t, 25.13, 25.4)) * ca * o1, 34)
        if t > 26.03:
            y = b + 30 if t > 30.2 else b + 330
            j = console(c, y, 'javap -p Lam.class', [('private static int', TXT, 1), ('  lambda$main$0(int);', TRUEC, eout(prog(t, 28.35, 28.6)))],
                        ca * eout(prog(t, 26.03, 26.3)), TRUEC, fs=34, lh=52)
            if t > 30.46:
                console(c, j + 30, '▶ real output · lambda.getClass() · JDK 21', [('Lam$$Lambda/0x00007fbcfc000400', TRUEC, eout(prog(t, 33.12, 33.35)))],
                        ca * eout(prog(t, 30.46, 30.7)), TRUEC, fs=30, lh=52)
                if t > 32.06: badge(c, 'hidden class, built at runtime', W / 2, j + 220, POOL, eback(prog(t, 32.06, 32.35)) * ca, 32)
    # D: @FunctionalInterface check
    da = eout(prog(t, 34.83, 35.1)) * (1 - prog(t, 43.25, 43.5))
    if da > 0:
        b = panel(c, S0, 'Discount.java', BAD, da, fs=28, lh=48, hl=(3, '  int', ' undo') if t > 38.08 else ((0, '', '@FunctionalInterface') if t > 34.98 else None), hl_col=FALSEC if t > 38.08 else STACK)
        if t > 39.46:
            rows = [('error: Unexpected', FALSEC, 1), ('@FunctionalInterface annotation', FALSEC, 1), ('multiple non-overriding abstract', TXT, eout(prog(t, 40.49, 40.75))),
                    ('methods found in interface Discount', TXT, eout(prog(t, 42.39, 42.6)))]
            console(c, b + 30, 'javac · real error', rows, da * eout(prog(t, 39.46, 39.7)), FALSEC, fs=32, lh=50)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 43.42, [('lambda', TRUEC, 'no class file · hidden class', 43.66), ('target', POOL, 'ONE abstract method', 45.82)], None, None, None, 47.3, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
