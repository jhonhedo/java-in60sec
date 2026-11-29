"""Ep9: StringBuilder vs + in a loop, Ep1-3 look. Times = Om's word times in eps/ep09/voice.mp3.
Real numbers (IDE-Lab/verification/ep09, OpenJDK 21): 999 ms with +=, 5 ms with StringBuilder (batch 1);
50,000 Strings; final length 238,890; chars copied = sum of lengths = 5,745,124,495."""
import math
from base import *

DUR = 35.5
SFX = []
HL = [[('String', KW), (' s ', ID), ('=', OP), (' ""', STR), (';', PUN)],
      [('for', KW2), (' (', PUN), ('int', KW), (' i ', ID), ('=', OP), (' 0', NUM), ('; i ', ID), ('<', OP), (' 50_000', NUM), ('; i', ID), ('++', OP), (')', PUN)],
      [('    s ', ID), ('+=', OP), (' i', ID), (';', PUN)]]
HR = [(0.1, 0.7), (0.8, 2.3), (2.6, 3.4)]
for toks, r in zip(HL, HR): type_ev(SFX, r, txt(toks))

C1 = [('String', KW), (' s ', ID), ('=', OP), (' ""', STR), (';', PUN)]
C2 = [('for', KW2), (' (', PUN), ('int', KW), (' i ', ID), ('=', OP), (' 0', NUM), ('; i ', ID), ('<', OP), (' 50_000', NUM), ('; i', ID), ('++', OP), (') {', PUN)]
C3 = [('  s ', ID), ('+=', OP), (' i', ID), (';', PUN)]
C4 = [('}', PUN)]
C1F = [('StringBuilder', KW), (' sb ', ID), ('=', OP), (' new', KW2), (' StringBuilder', KW), ('();', PUN)]
C3F = [('  sb', ID), ('.append', FN), ('(', PUN), ('i', ID), (');', PUN)]
CR = [(7.85, 8.2), (8.2, 8.9), (8.9, 9.2), (9.2, 9.3)]
R1F, R3F = (19.4, 20.4), (20.5, 21.1)
for toks, r in ((C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C1F, R1F), (C3F, R3F)): type_ev(SFX, r, txt(toks))

CAPS = [
    (7.85, 9.4, [('Strings are ', TXT), ('immutable', STACK)]),
    (9.45, 13.9, [('Every ', TXT), ('+=', OP), (' builds a ', TXT), ('brand new String', HEAP)]),
    (13.95, 18.45, [('50,000', FALSEC), (' Strings · ', TXT), ('5.7 billion', FALSEC), (' chars copied', TXT)]),
    (18.5, 22.5, [('StringBuilder', TRUEC), (' → one growing buffer', TXT)]),
    (22.55, 26.9, [('999 ms', FALSEC), ('  →  ', MUTED), ('5 ms', TRUEC), ('  on this run', MUTED)]),
]
ITER = [9.7, 10.5, 11.16, 11.76, 12.34, 12.82]   # card k appears (s = "0", "01", ...)
SFX += [(0.82, 'pop'), (1.7, 'tick'), (4.47, 'pop2'), (5.55, 'buzz'), (5.95, 'boom'), (7.33, 'boom'), (7.65, 'whoosh'),
        (7.85, 'swell'), (8.66, 'pop2'), (13.99, 'swell'), (15.29, 'buzz'), (16.36, 'scan'), (17.86, 'boom'),
        (18.54, 'whoosh'), (21.6, 'pop2'), (22.6, 'pop2'), (23.41, 'ding'), (24.2, 'whoosh'), (25.46, 'found'),
        (26.96, 'swell'), (27.2, 'pop'), (29.3, 'pop')]
for x in ITER: SFX += [(x, 'pop'), (x + .15, 'scan')]
for i in range(40): SFX.append((20.6 + i * .04, 'key'))
SFX += [(4.6 + i * .05, 'tick') for i in range(0, 26, 2)]
BEAT = (8.0, 26.6)

def strcard(c, s, x, y, col, a=1.0, k=1.0, dim=0.0, lock=False):
    if a <= 0 or k <= 0: return
    fm = F(MONO_B, 34); w = max(120, fm.measureText(f'"{s}"') + 60)
    c.save(); c.translate(x, y); c.scale(k, k)
    colx = MUTED if dim > .5 else col
    rrect(c, -w / 2, -36, w / 2, 36, 16, P('#0D1730', .97 * a)); rrect(c, -w / 2, -36, w / 2, 36, 16, P(colx, a * (1 - .5 * dim), stroke=3))
    text(c, f'"{s}"', 0, 12, fm, STR if dim < .5 else MUTED, a * (1 - .45 * dim), 'c')
    c.restore()
    if lock: padlock(c, x + w / 2 * k + 30, y - 4, 44 * k, STACK, 1, a)
    return w

def counter(c, label, val, x, y, col, a, size=56):
    if a <= 0: return
    text(c, label, x, y - size - 4, F(INTER_SB, 28), MUTED, a, 'c')
    text(c, f'{val:,}', x, y, F(MONO_B, size), col, a, 'c', glow=8)

def draw(c, t):
    background(c, t)
    # ===== HOOK =====
    ho = 1 - eio(prog(t, 7.6, 8.0))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 330, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        fm = F(MONO_B, 44)
        rrect(c, 60, 520, 1020, 900, 28, P(PANEL, .9 * ho * eout(prog(t, 0, .3)))); rrect(c, 60, 520, 1020, 900, 28, P('#2A3654', ho * eout(prog(t, 0, .3)), stroke=2))
        for i, (toks, r) in enumerate(zip(HL, HR)):
            if t < r[0]: continue
            y = 620 + i * 110; s_ = txt(toks); n = int(len(s_) * prog(t, *r) + 1e-6)
            x = tokens_draw(c, toks, n, 100, y, fm, ho)
            if n < len(s_) and int(t * 4) % 2 == 0: rrect(c, x + 3, y - 38, x + 9, y + 8, 2, P(TXT, ho))
        if t > 1.7 and t < 4.4:
            k = math.exp(-(t - 1.7) * 1.2)
            x0 = 100 + fm.measureText('for (int i = 0; i <'); w = fm.measureText(' 50_000')
            rrect(c, x0 + 8, 690, x0 + w + 6, 750, 12, P(NUM, (.25 + .5 * k) * ho, stroke=4))
            text(c, '50,000 times', x0 + w / 2, 670, F(INTER_B, 30), NUM, ho * eout(prog(t, 1.7, 2.0)) * (1 - prog(t, 4.0, 4.4)), 'c')
        if t > .82: badge(c, 'looks harmless', W / 2, 440, TRUEC, eback(prog(t, .82, 1.15)) * (1 - prog(t, 4.3, 4.6)), 30)
        if t > 4.47:
            k = eback(prog(t, 4.47, 4.75))
            c.save(); c.translate(W / 2, 1010); c.scale(k, k)
            rrect(c, -110, -40, 110, 40, 40, P(TRUEC, .2 * ho)); rrect(c, -110, -40, 110, 40, 40, P(TRUEC, ho, stroke=3))
            pth = skia.Path(); pth.moveTo(-60, -16); pth.lineTo(-34, 0); pth.lineTo(-60, 16); pth.close()
            c.drawPath(pth, P(TRUEC, ho)); text(c, 'Run', 18, 14, F(INTER_BLK, 38), TRUEC, ho, 'c'); c.restore()
            ms = int(999 * prog(t, 4.6, 5.6))
            col = TXT if ms < 999 else FALSEC
            text(c, f'{ms} ms', W / 2, 1230, F(MONO_B, 120), col, ho, 'c', glow=20 if ms == 999 else 0)
        if t > 5.55: slam(c, '1 FULL SECOND', W / 2, 1400, 92, FALSEC, eback(prog(t, 5.55, 5.9), 2.4), ho, 20)
        if t > 7.33: slam(c, 'WHY?', W / 2, 1640, 200, STACK, eback(prog(t, 7.33, 7.6), 2.6), ho)
        c.restore()
    if t < 7.8: return

    # ===== MAIN =====
    header(c, t, 7.8, 'String', KW, '+= in a loop')
    code_panel(c, t, 7.82, [(C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C4, CR[3])], 232, 'Concat.java', fs=29, lh=52,
               active=2 if t < 18.5 else (0 if t < R3F[0] else 2), swaps={0: (R1F[0], C1F, R1F), 2: (R3F[0], C3F, R3F)})

    # A: immutable
    ia = eout(prog(t, 7.9, 8.3)) * (1 - prog(t, 9.3, 9.6))
    if ia > 0:
        strcard(c, '0123', W / 2 - 40, 760, STACK, ia, eback(prog(t, 7.9, 8.25)), lock=t > 8.66)
        if t > 8.66: text(c, 'can never change', W / 2, 870, F(INTER_B, 38), STACK, ia * eout(prog(t, 8.66, 9.0)), 'c')

    # B: every += builds a new String and copies everything
    ba = eout(prog(t, 9.4, 9.7)) * (1 - prog(t, 18.3, 18.6))
    if ba > 0:
        rrect(c, 50, 580, 640, 1500, 24, P('#0A1222', .85 * ba)); rrect(c, 50, 580, 640, 1500, 24, P(HEAP, .5 * ba, stroke=2))
        text(c, 'heap', 80, 620, F(INTER_BLK, 22), HEAP, ba)
        strs = ['0', '01', '012', '0123', '01234', '012345']
        fast = prog(t, 13.99, 14.6)
        for k, at in enumerate(ITER):
            if t < at: continue
            y = 690 + k * 128
            kk = eback(prog(t, at, at + .3))
            nxt = ITER[k + 1] if k + 1 < len(ITER) else 13.4
            dim = prog(t, nxt, nxt + .3)
            strcard(c, strs[k], 345, y - 30 * fast * k, HEAP, ba * (1 - fast * .7), kk, dim)
            if dim > .5 and fast < .5: text(c, 'garbage', 560, y + 10, F(MONO_B, 20), MUTED, ba * (1 - fast), 'c')
            # copy dots from previous card
            if k > 0 and at < t < at + .55:
                pk = eio(prog(t, at, at + .5))
                for d in range(len(strs[k - 1])):
                    sx = 345 - 30 + d * 20; sy = y - 128; ex = 345 - 30 + d * 20; ey = y
                    c.drawCircle(lerp(sx, ex, pk), lerp(sy, ey, pk), 9, P(POOL, .9 * ba))
        if 12.0 < t < 14.3:
            badge(c, 'copies everything so far', 345, 1450, POOL, eback(prog(t, 12.34, 12.7)) * (1 - prog(t, 13.9, 14.2)), 24)
        # counters (right column)
        n_new = sum(1 for x in ITER if t >= x); copied = sum(len(s) for s, x in zip(strs, ITER) if t >= x)
        if t > 13.99:
            n_new = int(lerp(n_new, 50_000, eio(prog(t, 14.0, 15.3)) ** 2))
            copied = int(lerp(copied, 5_745_124_495, eio(prog(t, 14.6, 17.86)) ** 3))
        if t > 9.7:
            counter(c, 'new Strings', n_new, 850, 800, HEAP if n_new < 50_000 else FALSEC, ba, 64)
            counter(c, 'chars copied', copied, 850, 1050, POOL if t < 16.0 else FALSEC, ba, 44 if copied < 10**8 else 40)
        if t > 16.36:
            slam(c, '≈ 6 BILLION', 850, 1260, 60, FALSEC, eback(prog(t, 16.36, 16.7)), ba, 16)
            text(c, 'characters copied', 850, 1320, F(INTER_B, 30), TXT, ba * eout(prog(t, 17.37, 17.7)), 'c')

    # D: StringBuilder buffer
    da = eout(prog(t, 18.6, 19.0)) * (1 - prog(t, 22.45, 22.75))
    if da > 0:
        text(c, 'one StringBuilder', W / 2, 650, F(INTER_B, 40), TRUEC, da, 'c')
        stream = ''.join(str(i) for i in range(30))
        filled = int(len(stream[:50]) * prog(t, 20.6, 22.2)) if t > 20.6 else 0
        cap = 16 if filled <= 16 else (34 if filled <= 34 else 70)
        grow = eback(prog(t, 21.54, 21.9)) if filled > 16 else 0
        cw = 56; per = 16
        rows = math.ceil(cap / per)
        x0 = W / 2 - per * cw / 2
        for i in range(cap):
            r, col_ = divmod(i, per); x = x0 + col_ * cw; y = 710 + r * 64
            k = 1 if i < 16 else grow
            if k <= 0: continue
            on = i < filled
            rrect(c, x, y, x + cw - 6, y + 56, 8, P(TRUEC, (.12 + .5 * on) * da * k))
            rrect(c, x, y, x + cw - 6, y + 56, 8, P(TRUEC, .6 * da * k, stroke=1.5))
            if on: text(c, stream[i], x + (cw - 6) / 2, y + 40, F(MONO_B, 34), INK, da, 'c')
        text(c, f'capacity {cap}', W / 2, 710 + rows * 64 + 50, F(MONO_B, 28), MUTED, da, 'c')
        if t > 21.6: badge(c, 'grows when full', W / 2, 710 + rows * 64 + 124, TRUEC, eback(prog(t, 21.6, 21.9)), 26)
        text(c, 'no copy per +=', W / 2, 1420, F(INTER_B, 36), TXT, da * eout(prog(t, 20.9, 21.2)), 'c')

    # E: run again -> 5 ms
    ea = eout(prog(t, 22.6, 22.9))
    if ea > 0 and t < 27.3:
        ms = int(5 * prog(t, 23.0, 23.4))
        text(c, f'{ms} ms', W / 2, 840, F(MONO_B, 140), TRUEC if ms == 5 else TXT, ea, 'c', glow=20 if ms == 5 else 0)
        text(c, 'StringBuilder · on this run (JDK 21)', W / 2, 910, F(INTER_SB, 28), MUTED, ea, 'c')
        bk = eio(prog(t, 24.0, 24.9))
        for j, (lab, ms_, col) in enumerate((('s += i', 999, FALSEC), ('sb.append(i)', 5, TRUEC))):
            y = 1060 + j * 130
            text(c, lab, 90, y, F(MONO_B, 32), col, ea * bk)
            wbar = 900 * ms_ / 999 * bk
            rrect(c, 90, y + 20, 90 + max(8, wbar), y + 66, 12, P(col, .85 * ea * (bk > 0)))
            text(c, f'{ms_} ms', 990, y, F(MONO_B, 32), col, ea * bk, 'r')
        if t > 25.46: slam(c, '≈ 200× FASTER', W / 2, 1480, 92, TRUEC, eback(prog(t, 25.46, 25.8), 2.4), ea, 20)

    captions(c, t, CAPS)
    end_card(c, t, 26.96, [('a + b + c', POOL, 'a few: fine', 27.2), ('loop +=', FALSEC, '→ StringBuilder', 29.3)],
             ('In a loop, use StringBuilder', 30.1), None, None, 31.29)

frame = make_frame(draw, DUR)
