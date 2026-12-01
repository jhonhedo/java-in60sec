"""Ep17: Java Streams are lazy. Old Ep 1-3 look, safe margins. Times = Om's word times in eps/ep17/voice.mp3.
Real data (IDE-Lab/verification/ep17/Lazy.java, JDK 21): output =
'--- nothing ran yet ---', 'filter om', 'filter john', 'map john', 'result JOHN' (ravi never processed)."""
import math
from oldsafe import *

DUR = 45.0
SFX = []
L1 = [('Stream', KW), ('<', PUN), ('String', KW), ('> s ', ID), ('=', OP), (' names', ID), ('.stream', FN), ('()', PUN)]
L2 = [('  .filter', FN), ('(n -> { ', PUN), ('println', FN), ('(', PUN), ('"filter "', STR), (' + n); ', PUN), ('...', MUTED), (' })', PUN)]
L3 = [('  .map', FN), ('(n -> { ', PUN), ('println', FN), ('(', PUN), ('"map "', STR), (' + n); ', PUN), ('...', MUTED), (' });', PUN)]
L4 = [('s', ID), ('.findFirst', FN), ('();', PUN), ('   // terminal', MUTED)]
HR = [(0.2, 1.0), (1.6, 2.5), (2.33, 3.3)]
for toks, r in zip((L1, L2, L3), HR): type_ev(SFX, r, txt(toks))
type_ev(SFX, (16.06, 16.7), txt(L4))

CAPS = [
    (8.0, 12.95, [('filter', FN), (' and ', TXT), ('map', FN), (' only ', TXT), ('build a recipe', STACK)]),
    (13.0, 18.2, [('A ', TXT), ('terminal operation', TRUEC), (' starts the work', TXT)]),
    (18.23, 30.05, [('One element at a time', TXT), (' · ', MUTED), ('ravi', STR), (' never runs', TXT)]),
    (30.1, 36.6, [('No terminal operation = ', TXT), ('nothing runs', FALSEC)]),
]
SFX += [(3.45, 'scan'), (4.65, 'pop2'), (6.27, 'buzz'), (7.2, 'boom'), (7.6, 'whoosh'), (7.9, 'swell'), (8.8, 'found'),
        (10.77, 'tick'), (12.29, 'pop2'), (14.61, 'whoosh'), (16.06, 'boom'), (17.24, 'pop'), (17.45, 'pop'),
        (19.16, 'found'), (23.45, 'buzz'), (24.87, 'ding'), (25.77, 'pop2'), (27.04, 'ding'), (29.31, 'tick'),
        (32.74, 'buzz'), (35.67, 'ding'), (36.69, 'swell'), (36.9, 'pop'), (38.86, 'pop')]
BEAT = (7.9, 36.4)

ST_Y = 830                 # pipeline row (first element lane)
SX = {'src': 150, 'filter': 390, 'map': 620, 'first': 850}
ELEM = [('"om"', 23.15, 23.45, False), ('"john"', 24.58, 24.87, True), ('"ravi"', 28.15, None, None)]

def station(c, x, y, label, col, a, on=0.0, w=200):
    if a <= 0: return
    if on > 0: rrect(c, x - w / 2 - 8, y - 48, x + w / 2 + 8, y + 48, 22, P(col, .55 * on * a, blur=14))
    rrect(c, x - w / 2, y - 42, x + w / 2, y + 42, 20, P('#0D1730', .97 * a)); rrect(c, x - w / 2, y - 42, x + w / 2, y + 42, 20, P(col, a, stroke=3))
    text(c, label, x, y + 12, F(MONO_B, 30), col, a, 'c')

def chip(c, s, x, y, col, a, k=1.0):
    if a <= 0 or k <= 0: return
    f = F(MONO_B, 28); w = f.measureText(s) + 30
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -26, w / 2, 26, 14, P('#0B1424', .96 * a)); rrect(c, -w / 2, -26, w / 2, 26, 14, P(col, a, stroke=2.5))
    text(c, s, 0, 10, f, col, a, 'c'); c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 7.7) =================
    ho = 1 - eio(prog(t, 7.4, 7.85))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 360, 'Lazy.java', [L1, L2, L3], ho, fs=27, lh=54, typed=HR, t=t,
                    hl=(1, '  .filter(n -> { ', 'println') if 3.45 < t < 4.6 else None, hl_col=STACK)
        if 3.45 < t < 4.6:
            fm = F(MONO_B, 27); x0 = 132 + fm.measureText('  .map(n -> { ')
            rrect(c, x0 - 4, 360 + 100 + 108 - 31, x0 + fm.measureText('println') + 4, 360 + 100 + 108 + 12, 8, P(STACK, ho, stroke=3))
        if t > 4.65:
            k = eout(prog(t, 4.65, 4.9))
            console(c, bot + 30, '▶ Run · console', [('(no filter / map output)', MUTED, eout(prog(t, 6.27, 6.5)))], ho * k, STACK, min_rows=1)
        if t > 6.27: badge(c, '0 prints', W / 2, bot + 230, FALSEC, eback(prog(t, 6.27, 6.55)), 34)
        if t > 7.2: slam(c, 'WHY?', W / 2, 1350, 200, STACK, eback(prog(t, 7.2, 7.45), 2.6), ho)
        c.restore()
    if t < 7.75: return

    # ================= MAIN =================
    header(c, t, 7.8, 'Streams', KW, 'are lazy', dy=HDY)
    lines = [L1, L2, L3] + ([L4] if t > 16.0 else [])
    typed = [(0, .01)] * 3 + [(16.06, 16.7)]
    bot = panel(c, S0, 'Lazy.java', lines, 1, fs=27, lh=50, typed=typed[:len(lines)], t=t,
                hl=(3, 's', '.findFirst') if 16.7 < t < 30 else None, hl_col=TRUEC)
    y0 = 890
    # pipeline stations
    pa = eout(prog(t, 8.06, 8.5))
    stations = [('src', 'names', MUTED), ('filter', 'filter', STACK), ('map', 'map', HEAP), ('first', 'findFirst', TRUEC)]
    for key, lab, col in stations:
        if key == 'first' and t < 14.6: continue
        on = 0.0
        if key == 'first' and t > 16.06: on = .5 + .3 * math.sin(t * 6)
        if key in ('filter', 'map') and 8.8 < t < 13: on = .3
        station(c, SX[key], y0, lab, col, pa * (eback(prog(t, 14.61, 14.95)) if key == 'first' else 1), on, 190)
    for a_, b_ in (('src', 'filter'), ('filter', 'map'), ('map', 'first')):
        if b_ == 'first' and t < 14.9: continue
        c.drawLine(SX[a_] + 95, y0, SX[b_] - 95, y0, P(MUTED, .6 * pa, stroke=3))
    if 12.29 < t < 18.2:
        k = eback(prog(t, 12.29, 12.6)) * (1 - prog(t, 17.9, 18.2))
        rrect(c, SX['filter'] - 115, y0 - 70, SX['map'] + 115, y0 + 70, 26, P(STACK, .8 * k, stroke=3))
        badge(c, 'just a recipe', (SX['filter'] + SX['map']) / 2, y0 - 100, STACK, k, 26)
    if 10.77 < t < 16.0:
        badge(c, 'nothing runs yet', W / 2, y0 + 120, FALSEC, eback(prog(t, 10.77, 11.05)) * (1 - prog(t, 15.7, 16.0)), 28)
    if t > 17.24 and t < 18.6:
        for j, (s, at) in enumerate((('collect()', 17.24), ('forEach()', 17.45))):
            chip(c, s, 600 + j * 250, y0 + 120, TRUEC, 1 - prog(t, 18.3, 18.6), eback(prog(t, at, at + .25)))

    # elements: om, john, ravi
    if t > 8.06 and t < 36.7:
        ea = pa * (1 - prog(t, 36.4, 36.7))
        for i, (s, t0, tf, ok) in enumerate(ELEM):
            ys = y0 + 110 + i * 55          # waiting lane under the source
            x, y, col, al = SX['src'], ys, STR, ea
            if s == '"om"' and t > t0:
                m = eio(prog(t, t0, t0 + .3)); x, y = lerp(SX['src'], SX['filter'], m), lerp(ys, y0, m)
                if t > tf: y += 140 * eio(prog(t, tf + .1, tf + .5)); col = FALSEC; al = ea * (1 - .5 * prog(t, tf + .1, tf + .5))
            if s == '"john"' and t > t0:
                m1 = eio(prog(t, t0, t0 + .3)); m2 = eio(prog(t, 25.45, 25.77)); m3 = eio(prog(t, 26.54, 26.9))
                x = lerp(SX['src'], SX['filter'], m1); y = lerp(ys, y0, m1)
                x = lerp(x, SX['map'], m2); x = lerp(x, SX['first'], m3)
                if t > 25.77: s = '"JOHN"'
                col = TRUEC if t > tf else STR
            if s == '"ravi"' and t > 28.15: col = MUTED; al = ea * .5
            chip(c, s, x, y - (60 if (s.startswith('"J') or s == '"john"') and t > 24.6 else 0), col, al, eback(prog(t, 8.3 + i * .1, 8.6 + i * .1)))
        if t > 23.45 and t < 30: text(c, '✗', SX['filter'] + 90, y0 + 150, F(INTER_BLK, 44), FALSEC, ea * eout(prog(t, 23.45, 23.7)), 'c')
        if t > 27.04: badge(c, 'answer', SX['first'], y0 - 120, TRUEC, eback(prog(t, 27.04, 27.3)) * ea, 26)
        if t > 29.31: badge(c, 'never touched', SX['src'] + 60, y0 + 280, MUTED, eback(prog(t, 29.31, 29.6)) * ea, 24)
    # real console, in sync
    if 18.3 < t < 30.1:
        ca = eout(prog(t, 18.3, 18.7)) * (1 - prog(t, 29.8, 30.1))
        rows = [('filter om', STACK, eout(prog(t, 23.45, 23.7))), ('filter john', STACK, eout(prog(t, 24.58, 24.8))),
                ('map john', HEAP, eout(prog(t, 25.77, 26.0))), ('result JOHN', TRUEC, eout(prog(t, 27.36, 27.6)))]
        console(c, 1175, '▶ real output', rows, ca, TRUEC, fs=28, lh=40, min_rows=4)
    # takeaways
    if t > 30.1:
        ta = eout(prog(t, 30.1, 30.5)) * (1 - prog(t, 36.4, 36.7))
        for j, (s, col, at) in enumerate((('no terminal op → nothing runs', FALSEC, 32.74), ('findFirst on a huge list → stops early', TRUEC, 35.67))):
            badge(c, s, W / 2, 1270 + j * 110, col, eback(prog(t, at, at + .3)) * ta, 30)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 36.69, [('filter / map', STACK, 'lazy: a recipe', 36.9), ('findFirst()', TRUEC, 'runs the pipeline', 38.86)],
             None, None, None, 40.8, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
