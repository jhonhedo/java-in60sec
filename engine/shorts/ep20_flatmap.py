"""Ep20: map vs flatMap. Old look + safe margins. Times = Om's word times in eps/ep20/voice.mp3.
Real data (IDE-Lab/verification/ep20/FlatMap.java, JDK 21):
'map:     [[om, john], [ravi, sam]]  size = 2' and 'flatMap: [om, john, ravi, sam]  size = 4'."""
import math
from oldsafe import *

DUR = 41.3
SFX = []
M1 = [('teams', ID), ('.stream', FN), ('().', PUN), ('map', FN), ('(t -> t)', PUN), ('.toList', FN), ('()', PUN)]
M2 = [('teams', ID), ('.stream', FN), ('().', PUN), ('flatMap', FN), ('(List::stream)', PUN), ('.toList', FN), ('()', PUN)]
HR = [(0.85, 1.6), (2.93, 3.7)]
for toks, r in zip((M1, M2), HR): type_ev(SFX, r, txt(toks))
NAMES = [('om', 7.46), ('john', 8.0), ('ravi', 8.61), ('sam', 9.14)]

CAPS = [
    (9.84, 16.1, [('map', POOL), (': one element → ', TXT), ('one result', POOL)]),
    (16.15, 24.5, [('flatMap', HEAP), (': one element → ', TXT), ('many', HEAP), (', flattened', TXT)]),
    (24.56, 34.0, [('1 → 1: ', TXT), ('map', POOL), ('   1 → many: ', TXT), ('flatMap', HEAP)]),
]
SFX += [(2.33, 'pop'), (4.81, 'ding'), (5.45, 'boom'), (6.2, 'whoosh'), (6.5, 'swell'), (9.84, 'whoosh'), (14.25, 'pop2'),
        (15.61, 'ding'), (16.15, 'whoosh'), (19.13, 'scan'), (22.3, 'pop2'), (23.86, 'ding'), (24.56, 'swell'),
        (25.4, 'pop'), (27.04, 'pop'), (30.12, 'pop'), (31.39, 'pop'), (32.63, 'pop'), (34.02, 'swell'), (34.41, 'pop'), (35.49, 'pop')]
SFX += [(19.4 + i * .3, 'blip') for i in range(4)]
BEAT = (6.6, 33.9)

def chip(c, s, x, y, col, a, k=1.0, fs=30):
    if a <= 0 or k <= 0: return 0
    f = F(MONO_B, fs); w = f.measureText(s) + 28
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -26, w / 2, 26, 12, P('#0B1424', .96 * a)); rrect(c, -w / 2, -26, w / 2, 26, 12, P(col, a, stroke=2.5))
    text(c, s, 0, 11, f, STR, a, 'c'); c.restore()
    return w

def listbox(c, x0, x1, y, col, a, label=None):
    if a <= 0: return
    rrect(c, x0, y - 50, x1, y + 50, 22, P(col, .08 * a)); rrect(c, x0, y - 50, x1, y + 50, 22, P(col, a, stroke=3))
    if label: text(c, label, x0 + 14, y - 62, F(INTER_SB, 24), MUTED, a)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.4) =================
    ho = 1 - eio(prog(t, 6.05, 6.5))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 370, 'FlatMap.java', [M1, M2], ho, fs=26, lh=56, typed=HR, t=t)
        rows = [('[[om, john], [ravi, sam]]', POOL, eout(prog(t, 2.0, 2.3))), ('[om, john, ravi, sam]', HEAP, eout(prog(t, 4.38, 4.6)))]
        if t > 2.0: console(c, bot + 30, '▶ real output', rows, ho * eout(prog(t, 2.0, 2.2)), TRUEC, fs=34, lh=52, min_rows=2)
        if t > 2.2: text(c, 'list of lists', 990, bot + 30 + 96, F(INTER_B, 26), MUTED, ho * eout(prog(t, 2.33, 2.6)), 'r')
        if t > 4.6: text(c, 'one clean list', 990, bot + 30 + 148, F(INTER_B, 26), MUTED, ho * eout(prog(t, 4.81, 5.0)), 'r')
        if t > 5.45: slam(c, 'map vs flatMap?', W / 2, 1300, 110, STACK, eback(prog(t, 5.45, 5.75), 2.4), ho, 18)
        c.restore()
    if t < 6.45: return

    # ================= MAIN =================
    header(c, t, 6.5, 'map', POOL, 'vs flatMap', dy=HDY)
    act = 0 if 9.84 < t < 16.1 else (1 if 16.15 < t < 24.5 else -1)
    bot = panel(c, S0, 'FlatMap.java', [M1, M2], 1, fs=26, lh=50,
                hl=(0, 'teams.stream().', 'map') if act == 0 else ((1, 'teams.stream().', 'flatMap') if act == 1 else None),
                hl_col=POOL if act == 0 else HEAP)
    YI, YO = bot + 120, bot + 470          # input row, output row
    da = eout(prog(t, 6.6, 7.0)) * (1 - prog(t, 24.3, 24.6))
    if da > 0:
        text(c, 'teams', 70, YI - 100, F(INTER_BLK, 30), TXT, da)
        listbox(c, 120, 500, YI, POOL, da, 'team 1'); listbox(c, 580, 960, YI, POOL, da, 'team 2')
        xs = [220, 400, 680, 860]
        for (n, at), x in zip(NAMES, xs):
            chip(c, f'"{n}"', x, YI, POOL, da, eback(prog(t, at, at + .3)))
        # ---- map: two lists out ----
        if 9.84 < t < 16.1:
            ma = eout(prog(t, 9.84, 10.2)) * (1 - prog(t, 15.85, 16.1))
            for x0 in (120, 580):
                arrow(c, (x0 + 190, YI + 56), (x0 + 190, YO - 60), POOL, eio(prog(t, 13.33, 13.8)), ma, w=5)
            text(c, 'map', 70, (YI + YO) / 2 + 10, F(MONO_B, 34), POOL, ma)
            if t > 14.25:
                k = eout(prog(t, 14.25, 14.6)) * ma
                rrect(c, 90, YO - 70, 990, YO + 70, 26, P(POOL, .9 * k, stroke=2))
                text(c, '[', 70, YO + 22, F(MONO_B, 70), POOL, k); text(c, ']', 1000, YO + 22, F(MONO_B, 70), POOL, k, 'r')
                listbox(c, 120, 500, YO, POOL, k); listbox(c, 580, 960, YO, POOL, k)
                for (n, _), x in zip(NAMES, xs): chip(c, f'"{n}"', x, YO, POOL, k)
            if t > 15.61: badge(c, 'size = 2', W / 2, YO + 130, POOL, eback(prog(t, 15.61, 15.85)) * ma, 32)
        # ---- flatMap: one flat list ----
        if t > 16.15:
            fa = eout(prog(t, 16.15, 16.5)) * (1 - prog(t, 24.3, 24.6))
            text(c, 'flatMap', 70, (YI + YO) / 2 + 10, F(MONO_B, 34), HEAP, fa)
            if t > 17.96:
                k = eout(prog(t, 18.0, 18.3))
                for x0 in (120, 580):
                    pth = P(HEAP, .9 * k * fa, stroke=4); pth.setPathEffect(skia.DashPathEffect.Make([14, 10], -t * 40))
                    rrect(c, x0 - 6, YI - 56, x0 + 386, YI + 56, 24, pth)
                text(c, 'each team → a stream', W / 2, YI + 100, F(INTER_SB, 28), HEAP, fa * k, 'c')
            if t > 19.13:
                rrect(c, 90, YO - 50, 990, YO + 50, 26, P(HEAP, fa * eout(prog(t, 19.13, 19.5)), stroke=3))
                text(c, '[ one list ]', W / 2, YO - 66, F(MONO_B, 26), HEAP, fa * eout(prog(t, 19.13, 19.5)), 'c')
                outx = [210, 400, 610, 820]
                for i, ((n, _), x) in enumerate(zip(NAMES, xs)):
                    p_ = eio(prog(t, 19.4 + i * .3, 19.9 + i * .3))
                    if p_ <= 0: continue
                    chip(c, f'"{n}"', lerp(x, outx[i], p_), lerp(YI, YO, p_) - math.sin(p_ * math.pi) * 60, HEAP, fa)
            if t > 23.86: badge(c, 'size = 4', W / 2, YO + 120, HEAP, eback(prog(t, 23.86, 24.1)) * fa, 32)

    # ---- rule of thumb + classic uses ----
    ra = eout(prog(t, 24.56, 24.9)) * (1 - prog(t, 33.9, 34.2))
    if ra > 0:
        for j, (l, r_, col, at) in enumerate((('1 → 1', 'map', POOL, 25.4), ('1 → many', 'flatMap', HEAP, 27.04))):
            y = bot + 110 + j * 170; k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            rrect(c, -440, -64, 440, 64, 28, P(col, .10 * ra)); rrect(c, -440, -64, 440, 64, 28, P(col, ra, stroke=3))
            text(c, l, -400, 18, F(INTER_BLK, 52), TXT, ra)
            text(c, r_, 400, 18, F(MONO_B, 52), col, ra, 'r', glow=8); c.restore()
        if t > 29.1: text(c, 'classic flatMap uses', W / 2, bot + 470, F(INTER_SB, 28), MUTED, ra * eout(prog(t, 29.1, 29.4)), 'c')
        for j, (s, at) in enumerate((('orders → items', 30.12), ('users → roles', 31.39), ('lines → words', 32.63))):
            badge(c, s, W / 2, bot + 550 + j * 90, HEAP, eback(prog(t, at, at + .3)) * ra, 30)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 34.02, [('map', POOL, 'keeps the shape', 34.41), ('flatMap', HEAP, 'flattens it', 35.49)],
             None, None, None, 37.09, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
