"""Ep31: Composition over inheritance. Old look + safe margins. Times = Om's word times in eps/ep31/voice.mp3.
Real data (IDE-Lab/verification/ep31/Counting.java, JDK 21, 3 runs identical): "inheritance: added = 6", "composition: added = 3"."""
from oldsafe import *

DUR = 43.0
SFX = []
INH = [[('class', KW2), (' CountingSet<E>', KW), (' extends', KW2), (' HashSet<E>', KW), (' {', PUN)], [('  int', KW), (' added = ', PUN), ('0', NUM), (';', PUN)],
       [('  public boolean', KW2), (' add', FN), ('(E e) { added++; ', PUN), ('return super', KW2), ('.add(e); }', PUN)],
       [('  public boolean', KW2), (' addAll', FN), ('(Collection<? extends E> c) {', PUN)], [('    added += c.size(); ', PUN), ('return super', KW2), ('.addAll(c); }', PUN)], [('}', PUN)]]
CALL = [[('s.', PUN), ('addAll', FN), ('(List.of(', PUN), ('"a"', STR), (', ', PUN), ('"b"', STR), (', ', PUN), ('"c"', STR), ('));', PUN)]]
COMP = [[('class', KW2), (' CountingSet2<E>', KW), (' {', PUN)], [('  private final', KW2), (' Set<E> set = ', PUN), ('new', KW2), (' HashSet<>();', KW)],
        [('  public boolean', KW2), (' add', FN), ('(E e) { added++; ', PUN), ('return', KW2), (' set.add(e); }', PUN)],
        [('  public boolean', KW2), (' addAll', FN), ('(...) { added += c.size();', PUN)], [('    return', KW2), (' set.addAll(c); }', PUN)], [('}', PUN)]]
CAPS = [
    (5.83, 17.0, [('extends HashSet', FALSEC), (' → counter says ', TXT), ('6', FALSEC)]),
    (17.2, 25.0, [('HashSet.addAll', STACK), (' calls ', TXT), ('add', STACK), (' → counted twice', TXT)]),
    (25.27, 33.4, [('Composition', TRUEC), (': wrap + forward → ', TXT), ('3', TRUEC)]),
]
SFX += [(0.91, 'pop'), (1.31, 'pop'), (3.59, 'buzz'), (4.37, 'boom'), (5.6, 'whoosh'), (5.83, 'swell'), (6.53, 'pop2'), (8.08, 'pop'), (10.05, 'pop'),
        (12.6, 'pop'), (14.66, 'scan'), (16.4, 'buzz'), (17.2, 'whoosh'), (18.13, 'pop'), (19.6, 'pop'), (20.14, 'pop'), (20.53, 'pop'), (23.43, 'boom'),
        (25.27, 'whoosh'), (28.23, 'pop2'), (29.55, 'pop'), (31.46, 'scan'), (33.02, 'ding'), (33.63, 'swell'), (33.9, 'pop'), (37.04, 'pop')]
BEAT = (5.83, 33.4)

def box(c, cx, cy, w, h, s, col, a, fs=28):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, a, stroke=2.5))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.35, 5.8))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        for j, s in enumerate(('a', 'b', 'c')):
            box(c, 300 + j * 240, 480, 160, 110, f'"{s}"', POOL, ho * eback(prog(t, 1.31 + j * .2, 1.6 + j * .2)), 44)
        if t > 1.56: text(c, '3 items added', W / 2, 620, F(INTER_B, 44), TXT, ho * eout(prog(t, 1.56, 1.8)), 'c')
        if t > 2.87: text(c, 'counter says', W / 2, 760, F(INTER_B, 44), TXT, ho * eout(prog(t, 2.87, 3.1)), 'c')
        if t > 3.59: slam(c, '6', W / 2, 960, 220, FALSEC, eback(prog(t, 3.59, 3.9), 2.4), ho, 24)
        if t > 4.37: slam(c, 'inheritance did that', W / 2, 1140, 74, STACK, eback(prog(t, 4.37, 4.7)), ho, 14)
        c.restore()
    if t < 5.6: return

    # ================= MAIN =================
    header(c, t, 5.65, 'composition', TRUEC, 'over inheritance', dy=HDY)
    # A: inheritance
    aa = eout(prog(t, 5.83, 6.1)) * (1 - prog(t, 17.0, 17.25))
    if aa > 0:
        hl = None
        if 6.53 < t < 7.9: hl = (0, 'class CountingSet<E>', ' extends')
        elif 8.08 < t < 9.9: hl = (2, '  public boolean', ' add')
        elif 10.05 < t < 12.4: hl = (3, '  public boolean', ' addAll')
        b = panel(c, S0, 'CountingSet.java', INH, aa, fs=22, lh=48, hl=hl, hl_col=STACK)
        if t > 12.6:
            b = panel(c, b + 30, 'Counting.java', CALL, aa * eout(prog(t, 12.6, 12.85)), fs=28, lh=56)
        if t > 14.66:
            console(c, b + 30, '▶ real output · 3 of 3 runs', [('inheritance: added = 6', FALSEC, eout(prog(t, 16.4, 16.6)))], aa * eout(prog(t, 14.66, 14.9)), FALSEC, fs=40, lh=58)
    # B: why
    ba = eout(prog(t, 17.2, 17.45)) * (1 - prog(t, 25.0, 25.25))
    if ba > 0:
        y = S0 + 40
        box(c, W / 2, y, 760, 90, 'your addAll: added += 3', STACK, ba * eback(prog(t, 17.2, 17.5)), 32)
        text(c, '↓  super.addAll(c)', W / 2, y + 110, F(MONO_B, 30), MUTED, ba * eout(prog(t, 18.13, 18.4)), 'c')
        text(c, 'HashSet.addAll calls add() for every item', W / 2, y + 180, F(INTER_B, 32), TXT, ba * eout(prog(t, 19.21, 19.45)), 'c')
        for j, (s, at) in enumerate((('add("a")', 19.6), ('add("b")', 20.14), ('add("c")', 20.53))):
            box(c, 210 + j * 330, y + 290, 290, 84, s + ' +1', FALSEC, ba * eback(prog(t, at, at + .3)), 28)
        if t > 21.05: text(c, 'a parent detail you never wrote', W / 2, y + 410, F(INTER_B, 34), MUTED, ba * eout(prog(t, 21.05, 21.3)), 'c')
        if t > 23.43: slam(c, '3 + 3 = 6', W / 2, y + 560, 100, FALSEC, eback(prog(t, 23.43, 23.75), 2.4), ba, 16)
        if t > 24.17: badge(c, 'every item counted TWICE', W / 2, y + 680, FALSEC, eback(prog(t, 24.17, 24.45)) * ba, 34)
    # C: composition
    ca = eout(prog(t, 25.27, 25.55)) * (1 - prog(t, 33.4, 33.65))
    if ca > 0:
        hl = (1, '  private final', ' Set<E> set') if 27.97 < t < 29.4 else ((4, '    return', ' set.addAll(c)') if 29.55 < t < 31.0 else None)
        b = panel(c, S0, 'CountingSet2.java', COMP, ca, fs=22, lh=48, hl=hl, hl_col=TRUEC)
        if t > 26.69: badge(c, "don't extend · wrap + forward", W / 2, b + 60, TRUEC, eback(prog(t, 26.69, 27.0)) * ca, 32)
        if t > 31.46:
            console(c, b + 130, '▶ real output · same 3 items', [('composition: added = 3', TRUEC, eout(prog(t, 33.02, 33.2)))], ca * eout(prog(t, 31.46, 31.7)), TRUEC, fs=40, lh=58)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 33.63, [('extend', STACK, 'only for a true is-a', 33.9), ('reuse', TRUEC, 'wrap it: composition', 37.04)], None, None, None, 39.04, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
