"""Ep15: static vs instance fields. Old Ep 1-3 look with Instagram safe margins (text y 250..1560).
Times = Om's word times in eps/ep15/voice.mp3.
Real data (IDE-Lab/verification/ep15, JDK 21): Counter.java prints 'total = 3' and 'a.mine = 1, b.mine = 1, c.mine = 1';
StaticThis.java -> 'error: non-static variable this cannot be referenced from a static context';
AccessViaInstance.java: a.total compiles (javac -Xlint:static warns 'static variable should be qualified by type name')."""
import math
from base import *

DUR = 39.8
SFX = []
HDY = 230            # header pushed into the safe area
CAP_Y = 1500         # caption pill inside the safe area

K1 = [('static', KW2), (' int', KW), (' total ', ID), ('=', OP), (' 0', NUM), (';', PUN), ('  // shared', MUTED)]
K2 = [('int', KW), (' mine ', ID), ('=', OP), (' 0', NUM), (';', PUN), ('         // per object', MUTED)]
K3 = [('Counter', KW), ('() { ', PUN), ('total', ID), ('++', OP), ('; ', PUN), ('mine', ID), ('++', OP), ('; }', PUN)]
HR = [(0.05, 0.35), (0.35, 0.6), (0.6, 1.2)]
CR = [(6.7, 7.0), (7.0, 7.25), (7.25, 7.6)]
for toks, r in zip((K1, K2, K3), HR): type_ev(SFX, r, txt(toks))

CAPS = [
    (8.6, 15.25, [('mine', ID), (': every object gets ', TXT), ('its own copy', HEAP)]),
    (15.3, 23.85, [('static', KW2), (': ', TXT), ('one copy', POOL), (', on the class', TXT)]),
    (23.9, 27.45, [('Write ', TXT), ('Counter.total', POOL), (', not ', TXT), ('a.total', STACK)]),
    (27.5, 31.4, [('static', KW2), (' methods have ', TXT), ('no this', FALSEC)]),
]
SFX += [(0.37, 'pop'), (1.58, 'tick'), (1.81, 'tick'), (2.44, 'pop2'), (3.43, 'ding'), (5.09, 'ding'), (5.84, 'boom'),
        (6.3, 'whoosh'), (6.6, 'swell'), (7.69, 'found'), (9.43, 'pop'), (12.77, 'pop2'), (13.15, 'pop2'), (13.63, 'pop2'),
        (14.8, 'ding'), (15.91, 'found'), (17.69, 'whoosh'), (18.67, 'pop2'), (21.07, 'whoosh'), (21.35, 'whoosh'),
        (21.57, 'whoosh'), (23.52, 'ding'), (25.08, 'ding'), (26.57, 'buzz'), (28.95, 'buzz'), (30.55, 'tick'),
        (31.5, 'swell'), (31.8, 'pop'), (33.53, 'pop')]
BEAT = (6.7, 31.3)

def box(c, r, col, label, a):
    if a <= 0: return
    l, tp, rr, b = r
    rrect(c, l, tp, rr, b, 24, P('#0A1222', .88 * a)); rrect(c, l, tp, rr, b, 24, P(col, .55 * a, stroke=2))
    fw = F(INTER_BLK, 21).measureText(label) + 28
    rrect(c, l + 18, tp - 17, l + 18 + fw, tp + 17, 17, P('#0A0F1C', a)); rrect(c, l + 18, tp - 17, l + 18 + fw, tp + 17, 17, P(col, a, stroke=2))
    text(c, label, l + 32, tp + 8, F(INTER_BLK, 21), col, a)

def obj(c, x, y, name, col, a, k, mine=None, glow=0.0, w=280, h=110):
    if a <= 0 or k <= 0: return
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2)
    if glow > 0: rrect(c, -8, -8, w + 8, h + 8, 24, P(col, .6 * glow * a, blur=14))
    rrect(c, 0, 0, w, h, 20, P('#0D1730', .97 * a)); rrect(c, 0, 0, w, h, 20, P(col, a, stroke=3))
    if mine is None:
        text(c, name, w / 2, h / 2 + 18, F(MONO_B, 50), TXT, a, 'c')
    else:
        text(c, f'Counter {name}', 22, 40, F(INTER_SB, 24), MUTED, a)
        text(c, f'mine = {mine}', 22, 88, F(MONO_B, 36), col, a, glow=6)
    c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.6) =================
    ho = 1 - eio(prog(t, 6.2, 6.65))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        c.save(); c.scale(1, 1)
        bot = code_panel(c, t, 0.0, [(K1, HR[0]), (K2, HR[1]), (K3, HR[2])], 370, 'Counter.java', fs=30, lh=56, active=2 if t > 0.37 else -1)
        c.restore()
        # glow the two ++ (same constructor, same plus plus)
        if t > 1.58:
            g = math.exp(-(t - 1.58) * 1.5)
            fm = F(MONO_B, 30); y = 370 + 100 + 2 * 56
            x1 = 132 + fm.measureText('Counter() { total'); x2 = 132 + fm.measureText('Counter() { total++; mine')
            for x in (x1, x2): rrect(c, x - 4, y - 32, x + fm.measureText('++') + 4, y + 10, 8, P(OP, (.3 + .6 * g) * ho, stroke=3))
        if t > 2.44:
            k = eout(prog(t, 2.44, 2.7))
            cb = bot + 30
            rrect(c, 50, cb, 1030, cb + 200, 24, P('#06101C', .95 * ho * k)); rrect(c, 50, cb, 1030, cb + 200, 24, P(TRUEC, .7 * ho * k, stroke=2))
            text(c, '▶ Run · console', 84, cb + 44, F(INTER_SB, 24), MUTED, ho * k)
            if t > 2.67: text(c, 'total = 3', 84, cb + 108, F(MONO_B, 46), STACK, ho * eout(prog(t, 3.43, 3.7)) if t > 3.43 else ho * .25, glow=10 if t > 3.43 else 0)
            if t > 4.52: text(c, 'a.mine = 1, b.mine = 1, c.mine = 1', 84, cb + 170, F(MONO_B, 34), HEAP, ho * eout(prog(t, 5.09, 5.35)) if t > 5.09 else ho * .25)
        if t > 5.84:
            slam(c, '3 vs 1?', W / 2, 1180, 170, STACK, eback(prog(t, 5.84, 6.1), 2.6), ho)
            text(c, 'WHY?', W / 2, 1330, F(INTER_BLK, 80), TXT, ho * eout(prog(t, 5.9, 6.1)), 'c')
        c.restore()
    if t < 6.55: return

    # ================= MAIN =================
    header(c, t, 6.6, 'static', KW2, 'vs instance', dy=HDY)
    act = 0 if (7.69 < t < 8.6 or 15.3 < t < 27.4) else (1 if 8.6 < t < 15.3 else -1)
    if t > 27.4: act = -1
    bot = code_panel(c, t, 6.62, [(K1, CR[0]), (K2, CR[1]), (K3, CR[2])], 470, 'Counter.java', fs=30, lh=52, active=act, cursor=False)
    # bot = 470 + 76 + 156 = 702
    if 7.69 < t < 8.7:
        g = math.exp(-(t - 7.69) * 3)
        rrect(c, 128, 470 + 100 - 34, 132 + F(MONO_B, 30).measureText('static') + 6, 470 + 100 + 12, 8, P(KW2, (.3 + .7 * g), stroke=3))
    S0 = 770

    # --- A: instance field, one copy per object ---
    aa = eout(prog(t, 9.0, 9.4)) * (1 - prog(t, 15.1, 15.5))
    if aa > 0:
        box(c, (50, S0, 1030, 1410), HEAP, 'heap · one copy per object', aa)
        pos = [(100, S0 + 70), (580, S0 + 70), (340, S0 + 250)]
        for (x, y), n, at in zip(pos, 'abc', (12.77, 13.15, 13.63)):
            m = 1 if t > 14.8 else 0
            obj(c, x, y, n, HEAP, aa, eback(prog(t, at, at + .3)), m, math.exp(-(t - 14.8) * 2) if t > 14.8 else 0)
        if t > 11.47: text(c, 'new Counter()  ×3', W / 2, S0 + 470 + 120, F(MONO_B, 30), MUTED, aa * eout(prog(t, 11.47, 11.8)), 'c')

    # --- B: static field, one copy on the class ---
    ba = eout(prog(t, 15.4, 15.8)) * (1 - prog(t, 23.8, 24.2))
    if ba > 0:
        box(c, (50, S0, 1030, S0 + 250), POOL, 'class · one copy', ba * eout(prog(t, 18.29, 18.6)))
        n_tot = 0
        for j, at in enumerate((21.07, 21.35, 21.57)):
            if t > at + .3: n_tot = j + 1
        if t > 23.52: n_tot = 3
        k = eback(prog(t, 18.67, 19.0))
        c.save(); c.translate(W / 2, S0 + 125); c.scale(k, k)
        rrect(c, -230, -90, 230, 90, 24, P('#0D1730', .97 * ba)); rrect(c, -230, -90, 230, 90, 24, P(POOL, ba, stroke=3))
        text(c, 'Counter.class', -200, -42, F(INTER_SB, 26), MUTED, ba * eout(prog(t, 19.8, 20.1)))
        text(c, f'total = {n_tot}', -200, 44, F(MONO_B, 60), POOL, ba, glow=12 if n_tot == 3 else 4)
        c.restore()
        box(c, (50, S0 + 310, 1030, 1410), HEAP, 'objects', ba)
        for i, n in enumerate('abc'):
            x = 100 + i * 310; y = S0 + 420
            obj(c, x, y, n, HEAP, ba, eout(prog(t, 15.5, 15.8)), None, 0, 260, 120)
            at = (21.07, 21.35, 21.57)[i]
            if t > at:
                arrow(c, (x + 130, y - 4), (W / 2 - 120 + i * 120, S0 + 216), POOL, eio(prog(t, at, at + .3)), ba, w=5)
                if t < at + .8:
                    text(c, 'total++', x + 130, y - 30, F(MONO_B, 26), POOL, ba * (1 - prog(t, at + .5, at + .8)), 'c')

    # --- C: Counter.total vs a.total ---
    ca = eout(prog(t, 23.95, 24.3)) * (1 - prog(t, 27.3, 27.6))
    if ca > 0:
        for j, (code_, col, note, at, ok) in enumerate((('Counter.total', POOL, 'belongs to the class', 25.08, True),
                                                       ('a.total', STACK, 'works, but javac -Xlint warns', 26.57, False))):
            y = S0 + 90 + j * 230; k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            rrect(c, -440, -70, 440, 70, 26, P(col, .10 * ca)); rrect(c, -440, -70, 440, 70, 26, P(col, ca, stroke=3))
            text(c, code_, -400, 18, F(MONO_B, 52), col, ca, glow=6)
            text(c, '✓' if ok else '!', 395, 20, F(INTER_BLK, 52), TRUEC if ok else STACK, ca, 'r')
            c.restore()
            text(c, note, W / 2, y + 110, F(INTER_SB, 28), MUTED, ca * k, 'c')

    # --- D: static method has no this (real javac error) ---
    da = eout(prog(t, 27.5, 27.85)) * (1 - prog(t, 31.3, 31.6))
    if da > 0:
        rrect(c, 50, S0, 1030, S0 + 250, 24, P(PANEL, .92 * da)); rrect(c, 50, S0, 1030, S0 + 250, 24, P('#2A3654', da, stroke=2))
        fm = F(MONO_B, 32)
        tokens_draw(c, [('static', KW2), (' void', KW), (' reset', FN), ('() {', PUN)], 99, 90, S0 + 70, fm, da)
        tokens_draw(c, [('    this', KW2), ('.mine ', ID), ('=', OP), (' 0', NUM), (';', PUN)], 99, 90, S0 + 130, fm, da)
        tokens_draw(c, [('}', PUN)], 99, 90, S0 + 190, fm, da)
        if t > 28.95:
            g = .5 + .5 * math.sin((t - 28.95) * 8)
            x0 = 90 + fm.measureText('    ')
            rrect(c, x0 - 6, S0 + 96, x0 + fm.measureText('this') + 6, S0 + 142, 8, P(FALSEC, (.4 + .5 * g) * da, stroke=3))
            k = eout(prog(t, 28.95, 29.25))
            rrect(c, 50, S0 + 290, 1030, S0 + 520, 24, P('#1C0A0E', .95 * da * k)); rrect(c, 50, S0 + 290, 1030, S0 + 520, 24, P(FALSEC, da * k, stroke=2.5))
            text(c, 'javac · compile error', 84, S0 + 336, F(INTER_SB, 24), MUTED, da * k)
            text(c, 'error: non-static variable this', 84, S0 + 400, F(MONO_B, 32), FALSEC, da * k)
            text(c, 'cannot be referenced from a', 84, S0 + 446, F(MONO_B, 32), FALSEC, da * k)
            text(c, 'static context', 84, S0 + 492, F(MONO_B, 32), FALSEC, da * k)
        if t > 30.55: badge(c, 'no object → no this', W / 2, S0 + 600, FALSEC, eback(prog(t, 30.55, 30.85)) * da, 30)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 31.5, [('instance', HEAP, 'one per object', 31.8), ('static', POOL, 'one per class', 33.53)],
             None, None, None, 35.57, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
