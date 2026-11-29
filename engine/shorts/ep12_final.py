"""Ep12: final vs immutable, Ep1-3 look. Times = Om's word times in eps/ep12/voice.mp3.
Real data (IDE-Lab/verification/ep12, JDK 21): FinalList prints [Om, John] and java.lang.UnsupportedOperationException;
Reassign.java -> 'error: cannot assign a value to final variable names'."""
import math
from base import *

DUR = 43.0
SFX = []
GOOD, BAD = TRUEC, FALSEC
VAR_R = (70, 640, 400, 820)
OBJ_R = (500, 600, 1010, 880)
NEW_R = (500, 1010, 1010, 1180)

H1 = [('final', KW2), (' List', KW), ('<', PUN), ('String', KW), ('> ', PUN), ('names', ID), (' =', OP)]
H2 = [('    new', KW2), (' ArrayList', KW), ('<>();', PUN)]
H3 = [('names', ID), ('.add', FN), ('(', PUN), ('"Om"', STR), (');', PUN)]
H4 = [('names', ID), ('.add', FN), ('(', PUN), ('"John"', STR), (');', PUN)]
HR = [(0.1, 0.7), (0.7, 1.15), (4.03, 5.2), (5.82, 6.95)]
for toks, r in zip((H1, H2, H3, H4), HR): type_ev(SFX, r, txt(toks))

C1 = [('final', KW2), (' List', KW), ('<', PUN), ('String', KW), ('> ', PUN), ('names ', ID), ('=', OP), (' new', KW2), (' ArrayList', KW), ('<>();', PUN)]
C2 = [('names', ID), ('.add', FN), ('(', PUN), ('"Om"', STR), (');', PUN)]
C3 = [('names', ID), ('.add', FN), ('(', PUN), ('"John"', STR), (');', PUN), ('   // works', GOOD)]
C4 = [('names ', ID), ('=', OP), (' new', KW2), (' ArrayList', KW), ('<>();', PUN), (' // error', BAD)]
C1F = [('List', KW), ('<', PUN), ('String', KW), ('> ', PUN), ('names ', ID), ('=', OP), (' List', KW), ('.of', FN), ('(', PUN), ('"Om"', STR), (', ', PUN), ('"John"', STR), (');', PUN)]
C2F = [('names', ID), ('.add', FN), ('(', PUN), ('"Ravi"', STR), (');', PUN), ('  // throws', BAD)]
EMPTY = [('', PUN)]
CR = [(10.75, 11.3), (11.3, 11.5), (11.5, 11.75), (17.6, 18.7)]
R1F, R2F = (29.4, 30.5), (31.0, 31.7)
for toks, r in ((C1, CR[0]), (C4, CR[3]), (C1F, R1F), (C2F, R2F)): type_ev(SFX, r, txt(toks))

CAPS = [
    (10.7, 14.35, [('final', KW2), (' locks the ', TXT), ('variable', STACK), (', not the ', TXT), ('object', HEAP)]),
    (14.4, 22.9, [('Reassign it? ', TXT), ('Compile error', BAD)]),
    (23.0, 27.6, [('The ArrayList itself: ', TXT), ('add, remove, anything', GOOD)]),
    (27.67, 33.95, [('List.of', FN), (' → truly ', TXT), ('immutable', GOOD)]),
]
SFX += [(0.26, 'boom'), (1.6, 'pop'), (5.14, 'pop2'), (6.84, 'pop2'), (7.82, 'ding'), (8.62, 'boom'), (10.4, 'whoosh'),
        (10.7, 'swell'), (12.01, 'boom'), (13.72, 'pop'), (14.96, 'scan'), (18.37, 'whoosh'), (19.66, 'buzz'),
        (20.5, 'buzz'), (23.0, 'whoosh'), (25.88, 'pop2'), (26.3, 'pop'), (26.86, 'ding'), (27.67, 'swell'),
        (30.42, 'boom'), (31.27, 'whoosh'), (31.71, 'buzz'), (32.06, 'buzz'), (34.08, 'swell'), (34.3, 'pop'), (36.29, 'pop')]
BEAT = (10.8, 33.9)

def chip(c, s, x, y, col, k, a=1.0, strike=0.0):
    if k <= 0 or a <= 0: return
    f = F(MONO_B, 30); w = f.measureText(s) + 36
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -30, w / 2, 30, 14, P(col, .18 * a)); rrect(c, -w / 2, -30, w / 2, 30, 14, P(col, a, stroke=2.5))
    text(c, s, 0, 11, f, STR, a, 'c')
    if strike > 0: c.drawLine(-w / 2 - 6, 0, -w / 2 - 6 + (w + 12) * strike, 0, P(BAD, a, stroke=5))
    c.restore()

def objbox(c, r, col, title, a, glow=0.0):
    if a <= 0: return
    l, tp, rr, b = r
    if glow > 0: rrect(c, l - 8, tp - 8, rr + 8, b + 8, 28, P(col, .6 * glow * a, blur=18))
    rrect(c, l, tp, rr, b, 24, P('#0D1730', .95 * a)); rrect(c, l, tp, rr, b, 24, P(col, a, stroke=3))
    text(c, title, l + 26, tp + 46, F(MONO_B, 30), col, a)

def draw(c, t):
    background(c, t)
    # ===================== HOOK (0 - 10.7) =====================
    ho = 1 - eio(prog(t, 10.3, 10.75))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 300, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        pa = eout(prog(t, 0, .3)) * ho
        rrect(c, 60, 400, 1020, 860, 28, P(PANEL, .92 * pa)); rrect(c, 60, 400, 1020, 860, 28, P('#2A3654', pa, stroke=2))
        fm = F(MONO_B, 44)
        for i, (toks, r) in enumerate(zip((H1, H2, H3, H4), HR)):
            if t < r[0]: continue
            y = 500 + i * 100 + (30 if i >= 2 else 0); s_ = txt(toks); n = int(len(s_) * prog(t, *r) + 1e-6)
            x = tokens_draw(c, toks, n, 100, y, fm, ho)
            if n < len(s_) and int(t * 4) % 2 == 0: rrect(c, x + 3, y - 38, x + 9, y + 8, 2, P(TXT, ho))
        if t > .26:
            g = math.exp(-(t - .26) * 1.5)
            rrect(c, 92, 456, 92 + fm.measureText('final') + 16, 516, 12, P(KW2, (.3 + .6 * g) * ho * eout(prog(t, .26, .5)), stroke=3))
            padlock(c, 100 + fm.measureText('final') / 2, 420, 40 * eback(prog(t, .26, .55)), STACK, 1, ho)
        if 1.6 < t < 4.0:
            badge(c, "can't change… right?", W / 2, 960, TXT, eback(prog(t, 1.6, 1.9)) * (1 - prog(t, 3.6, 4.0)), 38)
        if t > 7.82:
            k = eout(prog(t, 7.82, 8.1))
            rrect(c, 60, 900, 1020, 1060, 24, P('#06101C', .95 * ho * k)); rrect(c, 60, 900, 1020, 1060, 24, P(GOOD, .7 * ho * k, stroke=2))
            text(c, 'console', 90, 940, F(INTER_SB, 24), MUTED, ho * k)
            text(c, '[Om, John]', 90, 1015, F(MONO_B, 52), GOOD, ho * k, glow=10)
            badge(c, 'it worked', 820, 990, GOOD, eback(prog(t, 7.82, 8.1)), 26)
        if t > 8.62:
            slam(c, 'FINAL…', W / 2, 1260, 120, KW2, eback(prog(t, 8.62, 8.95), 2.4), ho, 16)
            slam(c, 'BUT IT CHANGED?', W / 2, 1420, 100, BAD, eback(prog(t, 9.81, 10.1), 2.4), ho, 18)
        c.restore()
    if t < 10.65: return

    # ===================== MAIN =====================
    header(c, t, 10.7, 'final', KW2, 'vs immutable')
    code_panel(c, t, 10.72, [(C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C4, CR[3])], 232, 'FinalList.java', fs=27, lh=52,
               active=(3 if 17.4 < t < 29.2 else (0 if t < 31.0 else 1)) if t > 17.4 else -1,
               swaps={0: (R1F[0], C1F, R1F), 1: (R2F[0], C2F, R2F), 2: (R1F[0], EMPTY, (R1F[0], R1F[0] + .01)), 3: (R1F[0], EMPTY, (R1F[0], R1F[0] + .01))})
    # panel bottom = 232 + 76 + 208 = 516
    phaseB = t > 27.67
    sa = eout(prog(t, 11.0, 11.4))
    swapk = eio(prog(t, 27.7, 28.3))          # crossfade to List.of
    a1 = sa * (1 - swapk); a2 = sa * eout(prog(t, 28.3, 28.8))

    # --- phase A: final ArrayList ---
    if a1 > 0:
        lockk = eback(prog(t, 12.01, 12.35))
        shakex = 12 * math.sin((t - 19.66) * 50) * math.exp(-(t - 19.66) * 6) if t > 19.66 else 0
        l, tp, r, b = VAR_R
        rrect(c, l + shakex, tp, r + shakex, b, 24, P('#0B1424', .95 * a1)); rrect(c, l + shakex, tp, r + shakex, b, 24, P(STACK, a1, stroke=3))
        text(c, 'variable', l + 24 + shakex, tp + 42, F(INTER_SB, 24), MUTED, a1)
        text(c, 'names', l + 24 + shakex, tp + 120, F(MONO_B, 52), TXT, a1)
        padlock(c, r - 50 + shakex, tp + 4, 56 * lockk, STACK, 1, a1, glow=math.exp(-max(0, t - 12.01) * 2) if t > 12.01 else 0, )
        if t > 12.01: badge(c, 'final', r - 50 + shakex, tp + 70, KW2, lockk * (1 - prog(t, 16.5, 16.8)), 20)
        og = math.exp(-(t - 13.72) * 2) if t > 13.72 else 0
        objbox(c, OBJ_R, HEAP, 'ArrayList', a1, og)
        if t > 13.72: badge(c, 'no lock', OBJ_R[2] - 100, OBJ_R[1] + 36, GOOD, eback(prog(t, 13.72, 14.0)) * (1 - prog(t, 22.6, 23.0)), 22)
        # reference arrow (pulses at "always point to the same list")
        pulse = .5 + .5 * math.sin((t - 14.96) * 8) if 14.96 < t < 17.4 else 0
        arrow(c, (r + 8, tp + 90), (OBJ_R[0] - 8, OBJ_R[1] + 140), STACK, eio(prog(t, 11.2, 11.7)), a1 * (.75 + .25 * pulse), w=5 + 3 * pulse)
        # items: Om, John, (Ravi added, Om removed)
        items = [('"Om"', 11.2), ('"John"', 11.4)]
        xs = [OBJ_R[0] + 95, OBJ_R[0] + 255, OBJ_R[0] + 415]
        rm = eio(prog(t, 26.3, 26.7))
        for i, (s, at) in enumerate(items):
            x = xs[i] if i == 0 else lerp(xs[1], xs[0], rm)
            if i == 0: chip(c, s, x, 790 + 60 * rm, HEAP, eback(prog(t, at, at + .3)), a1 * (1 - rm))
            else: chip(c, s, x, 790, HEAP, eback(prog(t, at, at + .3)), a1)
        if t > 25.88:
            x = lerp(xs[2], xs[1], rm)
            chip(c, '"Ravi"', x, lerp(700, 790, eout(prog(t, 25.88, 26.2))), GOOD, eback(prog(t, 25.88, 26.15)), a1)
        if t > 25.88 and t < 27.6:
            text(c, 'add ✓', 640, 980, F(INTER_BLK, 34), GOOD, a1 * eout(prog(t, 25.88, 26.1)), 'c')
            if t > 26.3: text(c, 'remove ✓', 860, 980, F(INTER_BLK, 34), GOOD, a1 * eout(prog(t, 26.3, 26.5)), 'c')
        if t > 26.86: badge(c, 'anything ✓', W / 2, 1300, GOOD, eback(prog(t, 26.86, 27.15)) * a1, 32)
        # reassign attempt
        if 17.58 < t < 23.0:
            na = eout(prog(t, 18.37, 18.7)) * (1 - prog(t, 22.6, 23.0))
            objbox(c, NEW_R, MUTED, 'new ArrayList', na)
            swing = eio(prog(t, 18.66, 19.3)) * (1 - eback(prog(t, 19.66, 20.0)))
            if swing > 0.02:
                arrow(c, (VAR_R[2] + 8, VAR_R[1] + 130), (lerp(OBJ_R[0] - 8, NEW_R[0] - 8, swing), lerp(OBJ_R[1] + 200, NEW_R[1] + 80, swing)), BAD, 1, na, w=5)
            if t > 19.66:
                k = eback(prog(t, 19.66, 19.95))
                c.save(); c.translate(450, 960); c.scale(k * na, k * na); c.drawCircle(0, 0, 32, P(BAD))
                c.drawLine(-12, -12, 12, 12, P(INK, 1, stroke=7)); c.drawLine(12, -12, -12, 12, P(INK, 1, stroke=7)); c.restore()
            if t > 20.5:
                k = eout(prog(t, 20.5, 20.8)) * (1 - prog(t, 22.6, 23.0))
                rrect(c, 60, 1240, 1020, 1420, 24, P('#1C0A0E', .95 * k)); rrect(c, 60, 1240, 1020, 1420, 24, P(BAD, k, stroke=2.5))
                text(c, 'javac · compile error', 90, 1285, F(INTER_SB, 24), MUTED, k)
                text(c, 'error: cannot assign a value', 90, 1340, F(MONO_B, 32), BAD, k)
                text(c, 'to final variable names', 90, 1390, F(MONO_B, 32), BAD, k)

    # --- phase B: List.of ---
    if a2 > 0:
        l, tp, r, b = VAR_R
        rrect(c, l, tp, r, b, 24, P('#0B1424', .95 * a2)); rrect(c, l, tp, r, b, 24, P(STACK, a2, stroke=3))
        text(c, 'variable', l + 24, tp + 42, F(INTER_SB, 24), MUTED, a2)
        text(c, 'names', l + 24, tp + 120, F(MONO_B, 52), TXT, a2)
        og = math.exp(-(t - 30.42) * 2) if t > 30.42 else 0
        shake = 12 * math.sin((t - 31.71) * 50) * math.exp(-(t - 31.71) * 6) if t > 31.71 else 0
        c.save(); c.translate(shake, 0)
        objbox(c, OBJ_R, GOOD, 'List.of (immutable)', a2, og)
        arrow(c, (r + 8, tp + 90), (OBJ_R[0] - 8, OBJ_R[1] + 140), STACK, eio(prog(t, 28.6, 29.0)), a2, w=5)
        chip(c, '"Om"', OBJ_R[0] + 95, 790, GOOD, eback(prog(t, 28.8, 29.1)), a2)
        chip(c, '"John"', OBJ_R[0] + 255, 790, GOOD, eback(prog(t, 29.0, 29.3)), a2)
        padlock(c, OBJ_R[2] - 60, OBJ_R[1] + 4, 64 * eback(prog(t, 30.42, 30.75)), GOOD, 1, a2, glow=og)
        c.restore()
        if t > 31.27:
            fl = eio(prog(t, 31.27, 31.71)); bk = eback(prog(t, 31.71, 32.1))
            x = lerp(760, 880, fl) - 60 * (bk if t > 31.71 else 0); y = lerp(1150, 900, fl) + 90 * (bk if t > 31.71 else 0)
            chip(c, 'add("Ravi")', x, y, BAD, eout(prog(t, 31.27, 31.4)), a2 * (1 - prog(t, 33.6, 33.95)))
        if t > 32.06:
            k = eout(prog(t, 32.06, 32.35))
            rrect(c, 60, 1240, 1020, 1420, 24, P('#1C0A0E', .95 * k * a2)); rrect(c, 60, 1240, 1020, 1420, 24, P(BAD, k * a2, stroke=2.5))
            text(c, 'runtime exception', 90, 1285, F(INTER_SB, 24), MUTED, k * a2)
            text(c, 'java.lang.', 90, 1340, F(MONO_B, 32), MUTED, k * a2)
            text(c, 'UnsupportedOperationException', 90, 1390, F(MONO_B, 34), BAD, k * a2, glow=6)

    captions(c, t, CAPS)
    end_card(c, t, 34.08, [('final', STACK, "reference can't move", 34.3), ('immutable', GOOD, "object can't change", 36.29)],
             None, None, None, 38.84)

frame = make_frame(draw, DUR)
