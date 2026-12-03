"""Ep21: groupingBy = SQL GROUP BY in one line. Old look + safe margins. Times = Om's word times in eps/ep21/voice.mp3.
Real data (IDE-Lab/verification/ep21/Group.java, JDK 21):
counting: {Sales=2, HR=1, IT=2}; mapping names: {Sales=[sam, ana], HR=[ravi], IT=[om, john]};
TreeMap::new + averagingInt: {HR=50.0, IT=85.0, Sales=65.0}."""
import math
from oldsafe import *

DUR = 40.6
SFX = []
SQL = [('SELECT', KW2), (' dept, ', ID), ('COUNT', FN), ('(*) ', PUN), ('FROM', KW2), (' emp ', ID), ('GROUP BY', KW2), (' dept;', ID)]
J1 = [('emps', ID), ('.stream', FN), ('().', PUN), ('collect', FN), ('(', PUN), ('groupingBy', FN), ('(Emp::dept, ', PUN), ('counting', FN), ('()));', PUN)]
L1 = [('emps', ID), ('.stream', FN), ('().', PUN), ('collect', FN), ('(', PUN), ('groupingBy', FN), ('(', PUN)]
L2 = {'count': [('    Emp::dept, ', PUN), ('counting', FN), ('()));', PUN)],
      'names': [('    Emp::dept, ', PUN), ('mapping', FN), ('(Emp::name, ', PUN), ('toList', FN), ('())));', PUN)],
      'tree': [('    Emp::dept, ', PUN), ('TreeMap::new', KW), (', ', PUN), ('averagingInt', FN), ('(Emp::salary)));', PUN)]}
OUT = {'count': '{Sales=2, HR=1, IT=2}', 'names': '{Sales=[sam, ana], HR=[ravi], IT=[om, john]}', 'tree': '{HR=50.0, IT=85.0, Sales=65.0}'}
HR = [(1.16, 2.4), (3.79, 5.4)]
type_ev(SFX, HR[0], txt(SQL)); type_ev(SFX, HR[1], txt(J1))
EMPS = [('om', 'IT'), ('john', 'IT'), ('ravi', 'HR'), ('sam', 'Sales'), ('ana', 'Sales')]
BUCKETS = {'Sales': 230, 'HR': 540, 'IT': 850}
BCOL = {'Sales': STACK, 'HR': HEAP, 'IT': POOL}

CAPS = [
    (7.36, 13.05, [('groupingBy', FN), (': key → ', TXT), ('bucket', POOL)]),
    (13.12, 17.4, [('+ ', TXT), ('counting()', FN), (' = COUNT(*)', TXT)]),
    (17.46, 22.9, [('Swap the ', TXT), ('second collector', FN)]),
    (22.95, 28.95, [('TreeMap::new', KW), (' → sorted keys', TXT)]),
    (29.0, 33.9, [('Default = ', TXT), ('HashMap', STACK), (': order not guaranteed', TXT)]),
]
SFX += [(2.78, 'pop'), (5.69, 'pop2'), (6.54, 'ding'), (7.2, 'whoosh'), (7.36, 'swell'), (13.35, 'pop2'), (14.68, 'ding'),
        (15.59, 'ding'), (16.57, 'ding'), (17.46, 'whoosh'), (20.09, 'pop2'), (21.87, 'pop'), (22.95, 'whoosh'),
        (24.53, 'pop2'), (26.29, 'ding'), (29.0, 'buzz'), (31.61, 'pop'), (33.94, 'swell'), (34.59, 'pop'), (35.23, 'pop')]
SFX += [(10.3 + i * .35, 'blip') for i in range(5)]
BEAT = (7.4, 33.8)

def chip(c, s, x, y, col, a, k=1.0, fs=30):
    if a <= 0 or k <= 0: return
    f = F(MONO_B, fs); w = f.measureText(s) + 28
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -26, w / 2, 26, 12, P('#0B1424', .96 * a)); rrect(c, -w / 2, -26, w / 2, 26, 12, P(col, a, stroke=2.5))
    text(c, s, 0, 11, f, STR, a, 'c'); c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 7.2) =================
    ho = 1 - eio(prog(t, 6.9, 7.35))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        b1 = panel(c, 370, 'query.sql', [SQL], ho * eout(prog(t, .6, .9)), fs=26, lh=56, typed=[HR[0]], t=t)
        if t > 2.78: badge(c, 'one line', 900, 370 + 30, TRUEC, eback(prog(t, 2.78, 3.0)), 24)
        if t > 3.38:
            b2 = panel(c, b1 + 40, 'Group.java', [J1], ho * eout(prog(t, 3.38, 3.7)), fs=23, lh=56, typed=[HR[1]], t=t)
            if t > 5.4: badge(c, 'also one line', 880, b1 + 70, TRUEC, eback(prog(t, 5.4, 5.65)), 24)
            if t > 6.35:
                console(c, b2 + 40, '▶ real output', [(OUT['count'], TRUEC, 1)], ho * eout(prog(t, 6.35, 6.6)), TRUEC, fs=40, lh=56, min_rows=1)
        c.restore()
    if t < 7.3: return

    # ================= MAIN =================
    header(c, t, 7.3, 'groupingBy', FN, '= GROUP BY', dy=HDY)
    mode = 'count' if t < 17.46 else ('names' if t < 22.95 else 'tree')
    if t > 29.0: mode = 'count'
    l2 = L2[mode]
    hl = None
    if mode == 'names' and t > 18.33: hl = (1, '    Emp::dept, ', 'mapping')
    if mode == 'tree' and t > 24.53: hl = (1, '    Emp::dept, ', 'TreeMap::new')
    if mode == 'count' and 13.35 < t < 17.4: hl = (1, '    Emp::dept, ', 'counting')
    bot = panel(c, S0, 'Group.java', [L1, l2], 1, fs=24, lh=46, hl=hl, hl_col=FN if mode != 'tree' else KW)
    # --- buckets (7.36 - 17.4) ---
    ba = eout(prog(t, 7.4, 7.8)) * (1 - prog(t, 17.3, 17.6))
    if ba > 0:
        ye, yb = bot + 70, bot + 400
        for d, x in BUCKETS.items():
            col = BCOL[d]
            rrect(c, x - 140, yb - 110, x + 140, yb + 110, 24, P(col, .08 * ba)); rrect(c, x - 140, yb - 110, x + 140, yb + 110, 24, P(col, ba, stroke=3))
            text(c, d, x, yb + 150, F(INTER_BLK, 36), col, ba, 'c')
        for i, (n, d) in enumerate(EMPS):
            x0 = 140 + i * 200
            at = 10.3 + i * .35
            p_ = eio(prog(t, at, at + .5))
            cnt_before = sum(1 for j in range(i) if EMPS[j][1] == d)
            tx, ty = BUCKETS[d], yb - 50 + cnt_before * 66
            chip(c, f'{n} · {d}', lerp(x0, tx, p_), lerp(ye, ty, p_), BCOL[d], ba, eback(prog(t, 7.6 + i * .12, 7.9 + i * .12)), fs=24)
        if t > 8.34: text(c, 'key = dept', W / 2, ye + 90, F(MONO_B, 28), MUTED, ba * eout(prog(t, 8.34, 8.6)) * (1 - prog(t, 10.2, 10.5)), 'c')
        for d, at in (('Sales', 14.68), ('HR', 15.59), ('IT', 16.57)):
            if t > at:
                n_ = sum(1 for _, dd in EMPS if dd == d)
                badge(c, f'{n_}', BUCKETS[d] + 120, yb - 110, BCOL[d], eback(prog(t, at, at + .3)) * ba, 34)
    # --- real outputs ---
    if t > 17.46:
        oa = eout(prog(t, 17.5, 17.8)) * (1 - prog(t, 33.7, 33.95))
        rows = []
        if mode == 'names': rows = [(OUT['names'], TXT, eout(prog(t, 20.09, 20.35)))]
        if mode == 'tree': rows = [(OUT['tree'], TRUEC, eout(prog(t, 26.0, 26.3)))]
        if t > 29.0: rows = [(OUT['count'], TXT, 1)]
        console(c, bot + 40, '▶ real output', rows, oa, TRUEC if mode == 'tree' else MUTED, fs=30, lh=50, min_rows=1)
        if mode == 'names' and t > 21.87:
            text(c, '…or averagingInt(Emp::salary)', W / 2, bot + 250, F(MONO_B, 30), FN, oa * eout(prog(t, 21.87, 22.1)), 'c')
        if mode == 'tree' and t > 26.29:
            for j, (k_, at) in enumerate((('HR', 26.29), ('IT', 27.05), ('Sales', 27.21))):
                badge(c, f'{j + 1}. {k_}', 260 + j * 280, bot + 260, TRUEC, eback(prog(t, at, at + .3)) * oa, 32)
            if t > 28.37: text(c, 'sorted keys', W / 2, bot + 360, F(INTER_BLK, 44), TRUEC, oa * eout(prog(t, 28.37, 28.6)), 'c')
        if t > 29.0:
            text(c, 'Sales, HR, IT  (not alphabetical)', W / 2, bot + 250, F(MONO_B, 30), STACK, oa * eout(prog(t, 29.47, 29.8)), 'c')
            if t > 31.61: badge(c, 'default = HashMap → order not guaranteed', W / 2, bot + 350, STACK, eback(prog(t, 31.61, 31.9)) * oa, 28)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 33.94, [('groupingBy', POOL, 'GROUP BY for streams', 34.2), ('TreeMap::new', STACK, 'when order matters', 35.23)],
             None, None, None, 36.45, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
