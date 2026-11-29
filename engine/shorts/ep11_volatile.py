"""Ep11: volatile (visibility), Ep1-3 look. Times = Om's word times in eps/ep11/voice.mp3.
Real data (IDE-Lab/verification/ep11, JDK 21): Stop.java without volatile -> 'worker STILL RUNNING after 5 s' in 3/3 runs;
StopFixed.java with volatile -> 'worker stopped' in 3/3 runs."""
import math
from base import *

DUR = 44.5
SFX = []
GOOD, BAD = TRUEC, FALSEC
MEM = (330, 640, 750, 800)
MAIN_B = (60, 1000, 500, 1310)
WORK_B = (580, 1000, 1020, 1310)

H1 = [('static', KW2), (' boolean', KW), (' running ', ID), ('=', OP), (' true', KW2), (';', PUN)]
H2 = [('while', KW2), (' (', PUN), ('running', ID), (') ', PUN), ('n', ID), ('++', OP), (';', PUN)]
H3 = [('running ', ID), ('=', OP), (' false', KW2), (';', PUN)]
HR = [(0.1, 0.8), (0.85, 1.4), (1.45, 2.0)]
for toks, r in zip((H1, H2, H3), HR): type_ev(SFX, r, txt(toks))

C1 = H1
C1F = [('static', KW2), (' volatile', KW2), (' boolean', KW), (' running ', ID), ('=', OP), (' true', KW2), (';', PUN)]
C2 = [('// worker thread', MUTED)]
C3 = [('while', KW2), (' (', PUN), ('running', ID), (') { ', PUN), ('n', ID), ('++', OP), ('; }', PUN)]
C4 = [('// main thread, after 1 s', MUTED)]
C5 = H3
CR = [(9.95, 10.3), (10.3, 10.5), (10.5, 10.9), (10.9, 11.1), (11.1, 11.4)]
R1F = (24.3, 25.3)
for toks, r in ((C1, CR[0]), (C3, CR[2]), (C5, CR[4]), (C1F, R1F)): type_ev(SFX, r, txt(toks))

CAPS = [
    (10.0, 14.35, [('Without ', TXT), ('volatile', KW2), (': no promise the change is ', TXT), ('seen', BAD)]),
    (14.4, 20.7, [('JIT reads ', TXT), ('running', ID), (' once → reuses ', TXT), ('true', BAD)]),
    (20.77, 23.1, [("Main's write ", TXT), ('never arrives', BAD)]),
    (23.19, 30.8, [('volatile', KW2), (' → every read from ', TXT), ('main memory', GOOD)]),
    (30.88, 37.15, [('volatile', KW2), (' = ', TXT), ('visibility', GOOD), (', not ', TXT), ('atomicity', BAD)]),
]
SFX += [(1.81, 'tick'), (3.28, 'boom'), (4.16, 'pop2'), (5.13, 'ding'), (6.3, 'scan'), (8.16, 'buzz'), (9.35, 'boom'),
        (9.7, 'whoosh'), (9.9, 'swell'), (10.5, 'pop'), (11.0, 'pop'), (13.67, 'whoosh'), (14.0, 'pop2'), (14.49, 'pop'),
        (18.5, 'found'), (19.43, 'scan'), (21.17, 'whoosh'), (21.62, 'buzz'), (23.28, 'swell'), (25.04, 'boom'),
        (26.3, 'whoosh'), (28.89, 'ding'), (29.53, 'found'), (30.88, 'whoosh'), (32.5, 'ding'), (33.72, 'buzz'),
        (36.1, 'pop2'), (37.24, 'swell'), (37.5, 'pop'), (38.5, 'pop')]
BEAT = (10.0, 37.0)

def bx(c, r, col, label, a, glow=0.0):
    if a <= 0: return
    l, tp, rr, b = r
    if glow > 0: rrect(c, l - 8, tp - 8, rr + 8, b + 8, 30, P(col, .6 * glow * a, blur=18))
    rrect(c, l, tp, rr, b, 24, P('#0A1222', .92 * a)); rrect(c, l, tp, rr, b, 24, P(col, .8 * a, stroke=3))
    fw = F(INTER_BLK, 22).measureText(label) + 28
    rrect(c, l + 18, tp - 18, l + 18 + fw, tp + 18, 18, P('#0A0F1C', a)); rrect(c, l + 18, tp - 18, l + 18 + fw, tp + 18, 18, P(col, a, stroke=2))
    text(c, label, l + 32, tp + 8, F(INTER_BLK, 22), col, a)

def valcell(c, x, y, val, a, k=1.0, note=None, col=None):
    if a <= 0 or k <= 0: return
    col = col or (GOOD if val == 'false' else STACK)
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -180, -38, 180, 38, 18, P(col, .12 * a)); rrect(c, -180, -38, 180, 38, 18, P(col, a, stroke=2.5))
    text(c, 'running = ', -150, 12, F(MONO_B, 30), TXT, a)
    text(c, val, 150, 12, F(MONO_B, 32), col, a, 'r', glow=6); c.restore()
    if note: text(c, note, x, y + 66, F(INTER_SB, 24), MUTED, a, 'c')

def spinner(c, x, y, r, col, a, spin_t, stopped=0.0):
    if a <= 0: return
    ang = (spin_t * 720) % 360
    pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), ang, 270)
    c.drawPath(pth, P(col, a * (1 - stopped), stroke=7))
    if stopped > 0:
        c.save(); c.translate(x, y); c.scale(stopped, stopped); c.drawCircle(0, 0, r, P(GOOD, a))
        ck = skia.Path(); ck.moveTo(-r * .45, 0); ck.lineTo(-r * .1, r * .35); ck.lineTo(r * .5, -r * .35)
        c.drawPath(ck, P(INK, a, stroke=7)); c.restore()

def xmark(c, x, y, k, col=BAD):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 0, 30, P(col))
    c.drawLine(-11, -11, 11, 11, P(INK, 1, stroke=7)); c.drawLine(11, -11, -11, 11, P(INK, 1, stroke=7)); c.restore()

def draw(c, t):
    background(c, t)
    # ===================== HOOK (0 - 9.9) =====================
    ho = 1 - eio(prog(t, 9.5, 9.95))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 300, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        pa = eout(prog(t, 0, .3)) * ho
        rrect(c, 60, 400, 1020, 760, 28, P(PANEL, .92 * pa)); rrect(c, 60, 400, 1020, 760, 28, P('#2A3654', pa, stroke=2))
        fm = F(MONO_B, 42)
        for i, (toks, r, tag, tcol) in enumerate(((H1, HR[0], None, None), (H2, HR[1], 'worker', HEAP), (H3, HR[2], 'main · after 1 s', POOL))):
            if t < r[0]: continue
            y = 500 + i * 100; s_ = txt(toks); n = int(len(s_) * prog(t, *r) + 1e-6)
            x = tokens_draw(c, toks, n, 100, y, fm, ho)
            if n < len(s_) and int(t * 4) % 2 == 0: rrect(c, x + 3, y - 36, x + 9, y + 8, 2, P(TXT, ho))
            if tag and n == len(s_):
                k = eback(prog(t, r[1], r[1] + .3)); f_ = F(INTER_BLK, 22); w = f_.measureText(tag) + 30
                c.save(); c.translate(980 - w / 2, y - 14); c.scale(k, k)
                rrect(c, -w / 2, -20, w / 2, 20, 20, P(tcol, .18 * ho)); rrect(c, -w / 2, -20, w / 2, 20, 20, P(tcol, ho, stroke=2))
                text(c, tag, 0, 8, f_, tcol, ho, 'c'); c.restore()
        # timer
        if t > 1.81:
            secs = 1.0 * prog(t, 4.16, 5.13) + 4.0 * eio(prog(t, 6.3, 8.4))
            col = TXT if secs < 1 else (GOOD if secs < 1.01 else BAD)
            text(c, f'{secs:.1f} s', W / 2, 930, F(MONO_B, 110), col, ho * eout(prog(t, 1.81, 2.1)), 'c', glow=16 if secs > 4.9 else 0)
            text(c, 'should stop at 1.0 s', W / 2, 1000, F(INTER_SB, 30), MUTED, ho * eout(prog(t, 1.81, 2.1)), 'c')
        if t > 2.67:
            slam(c, 'NEVER STOPS', W / 2, 1130, 100, BAD, eback(prog(t, 3.28, 3.6), 2.4), ho * (1 - prog(t, 3.9, 4.2)), 18)
        if t > 4.16:
            # main flips the flag, worker keeps spinning
            k = eout(prog(t, 4.16, 4.5))
            valcell(c, 300, 1180, 'true' if t < 5.13 else 'false', ho * k, eback(prog(t, 4.16, 4.5)), 'main sets', POOL if t < 5.13 else GOOD)
            text(c, 'worker', 780, 1110, F(INTER_BLK, 30), HEAP, ho * k, 'c')
            spinner(c, 780, 1185, 44, HEAP, ho * k, t)
            n = int(max(0, t - 4.16) * 7.3e8)
            text(c, f'n = {n:,}', 780, 1285, F(MONO_B, 28), TXT, ho * k, 'c')
        if t > 8.16:
            badge(c, 'STILL RUNNING · 5 s later', W / 2, 1420, BAD, eback(prog(t, 8.16, 8.5)), 34)
            text(c, 'real run · JDK 21 · 3 of 3 runs', W / 2, 1500, F(INTER_SB, 26), MUTED, ho * eout(prog(t, 8.5, 8.8)), 'c')
        if t > 9.19: slam(c, 'WHY?', W / 2, 1700, 200, STACK, eback(prog(t, 9.19, 9.5), 2.6), ho)
        c.restore()
    if t < 9.85: return

    # ===================== MAIN =====================
    header(c, t, 9.9, 'volatile', KW2, 'visibility')
    code_panel(c, t, 9.92, [(C1, CR[0]), (C2, CR[1]), (C3, CR[2]), (C4, CR[3]), (C5, CR[4])], 232, 'Stop.java', fs=28, lh=50,
               active=0 if t > R1F[0] - .3 else (2 if t > 14.4 else -1), swaps={0: (R1F[0], C1F, R1F)})
    # panel bottom = 232 + 76 + 250 = 558
    sa = eout(prog(t, 10.06, 10.5)) * (1 - prog(t, 30.7, 31.1))
    fixed = t > 25.04
    if sa > 0:
        mem_val = 'true' if t < 13.67 else 'false'
        bx(c, MEM, TXT, 'main memory', sa, glow=math.exp(-(t - 13.67) * 2) if t > 13.67 else 0)
        valcell(c, 540, 735, mem_val, sa, 1.0, None, STACK if mem_val == 'true' else GOOD)
        bx(c, MAIN_B, POOL, 'main thread', sa * eout(prog(t, 10.3, 10.7)))
        text(c, 'running = false;', 280, 1090, F(MONO_B, 30), TXT, sa * eout(prog(t, 10.3, 10.7)), 'c')
        valcell(c, 280, 1200, 'true' if t < 12.9 else 'false', sa * eout(prog(t, 10.3, 10.7)), .9, None, POOL if t < 12.9 else GOOD)
        wglow = (.5 + .3 * math.sin(t * 6)) if 19.06 < t < 23.1 else 0
        bx(c, WORK_B, HEAP, 'worker thread', sa * eout(prog(t, 10.5, 10.9)), wglow)
        stopped = eback(prog(t, 29.53, 29.85))
        spinner(c, 650, 1090, 30, HEAP, sa * eout(prog(t, 10.5, 10.9)), t, stopped)
        text(c, 'while (running)', 870, 1100, F(MONO_B, 28), TXT, sa * eout(prog(t, 10.5, 10.9)), 'c')
        wval = 'true' if t < 28.89 else 'false'
        note = 'cached copy' if 19.06 < t < 25.0 else ('fresh read' if t > 26.3 else None)
        valcell(c, 800, 1200, wval, sa * eout(prog(t, 10.5, 10.9)), .9, note, STACK if wval == 'true' else GOOD)
        # main -> memory write
        if t > 13.67:
            arrow(c, (280, 1000), (430, 806), POOL, eio(prog(t, 13.67, 14.1)), sa, w=5)
        # memory -> worker (blocked, then fixed)
        if 13.36 < t < 14.3 or (20.77 < t < 25.0):
            p_ = eio(prog(t, 13.36, 13.7)) if t < 14.3 else eio(prog(t, 20.77, 21.17))
            arrow(c, (650, 806), (800, 1000), BAD, p_, sa * (1 - prog(t, 24.6, 25.0)), w=5)
            if t > 13.67 and t < 14.3: xmark(c, 725, 903, eback(prog(t, 13.67, 13.9)))
            if t > 21.62: xmark(c, 725, 903, eback(prog(t, 21.62, 21.9)) * (1 - prog(t, 24.6, 25.0)))
            if t > 13.36 and t < 14.3: text(c, '?', 870, 980, F(INTER_BLK, 60), BAD, sa * eout(prog(t, 13.36, 13.6)), 'c')
        if fixed and t > 25.96:
            arrow(c, (650, 806), (800, 1000), GOOD, eio(prog(t, 25.96, 26.4)), sa, w=5)
            if t < 29.6:
                for d in range(3):
                    ph = ((t - 26.3) * 1.6 + d / 3) % 1
                    if t > 26.3: c.drawCircle(lerp(650, 800, ph), lerp(806, 1000, ph), 9, P(GOOD, sa))
            if t > 26.3: badge(c, 'every read', 920, 880, GOOD, eback(prog(t, 26.3, 26.6)) * sa, 22)
        if stopped > 0:
            badge(c, 'STOPPED', 800, 1360, GOOD, stopped * sa, 30)
            text(c, 'worker stopped · real run', 800, 1420, F(INTER_SB, 24), MUTED, sa * eout(prog(t, 30.0, 30.3)), 'c')
        # JIT explanation
        ja = eout(prog(t, 14.49, 14.9)) * (1 - prog(t, 22.9, 23.3))
        if ja > 0:
            rrect(c, 60, 1400, 1020, 1680, 24, P('#0A1222', .92 * ja)); rrect(c, 60, 1400, 1020, 1680, 24, P(STACK, .7 * ja, stroke=2.5))
            text(c, 'JIT compiler', 100, 1450, F(INTER_BLK, 30), STACK, ja)
            text(c, 'while (running) n++;', W / 2, 1520, F(MONO_B, 36), TXT, ja * (1 - .6 * prog(t, 18.15, 18.5)), 'c')
            if t > 18.15:
                k = eout(prog(t, 18.15, 18.5))
                text(c, '↓  read once', W / 2, 1570, F(INTER_B, 28), STACK, ja * k, 'c')
                text(c, 'if (running) while (true) n++;', W / 2, 1640, F(MONO_B, 36), BAD, ja * k, 'c', glow=8)
    # volatile: visibility vs atomicity
    if t > 30.88:
        va = eout(prog(t, 30.88, 31.3)) * (1 - prog(t, 37.0, 37.3))
        slam(c, 'careful', W / 2, 720, 70, STACK, eback(prog(t, 31.02, 31.3)), va, 10)
        for j, (lab, ok, at) in enumerate((('visibility', True, 32.5), ('atomicity', False, 33.72))):
            y = 900 + j * 170; k = eback(prog(t, at, at + .3)); col = GOOD if ok else BAD
            if k <= 0: continue
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            rrect(c, -380, -64, 380, 64, 32, P(col, .12 * va)); rrect(c, -380, -64, 380, 64, 32, P(col, va, stroke=3))
            text(c, 'volatile', -330, 16, F(MONO_B, 44), KW2, va)
            text(c, lab, 140, 18, F(INTER_BLK, 52), col, va, 'c', glow=8); c.restore()
            (lambda: None)()
            if ok:
                c.save(); c.translate(W / 2 + 330, y); c.scale(k, k); c.drawCircle(0, 0, 28, P(GOOD, va))
                ck = skia.Path(); ck.moveTo(-12, 0); ck.lineTo(-3, 9); ck.lineTo(13, -9); c.drawPath(ck, P(INK, va, stroke=6)); c.restore()
            else: xmark(c, W / 2 + 330, y, k * va)
        if t > 34.61:
            k = eback(prog(t, 34.61, 34.9))
            text(c, 'count++', W / 2 - 230, 1330, F(MONO_B, 54), BAD, va * k, 'c', glow=6)
            text(c, '→', W / 2 - 60, 1330, F(INTER_BLK, 54), TXT, va * eout(prog(t, 35.8, 36.1)), 'c')
            text(c, 'AtomicInteger', W / 2 + 175, 1330, F(MONO_B, 50), GOOD, va * eout(prog(t, 36.1, 36.4)), 'c', glow=6)
            text(c, 'see Ep 10', W / 2, 1400, F(INTER_SB, 26), MUTED, va * eout(prog(t, 36.5, 36.8)), 'c')

    captions(c, t, CAPS)
    end_card(c, t, 37.24, [('volatile', GOOD, 'latest value, always', 37.5), ('count++', BAD, '→ AtomicInteger', 38.5)],
             None, None, None, 40.32)

frame = make_frame(draw, DUR)
