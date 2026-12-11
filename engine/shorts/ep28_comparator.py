"""Ep28: Comparator.comparing().thenComparing(). Old look + safe margins. Times = Om's word times in eps/ep28/voice.mp3.
Real data (IDE-Lab/verification/ep28/Sort.java, JDK 21): thenComparing(salary, reverseOrder()) → HR 70 Asha, HR 40 Meera, IT 90 Kiran, IT 50 Ravi;
.reversed() on the chain → IT 90 Kiran, IT 50 Ravi, HR 70 Asha, HR 40 Meera; null dept → NullPointerException; nullsLast → Dev is last."""
from oldsafe import *

DUR = 43.0
SFX = []
GOOD = [[('emps.sort', FN), ('(', PUN), ('comparing', FN), ('(Emp::dept)', PUN)], [('  .thenComparing', FN), ('(Emp::salary, ', PUN), ('reverseOrder', TRUEC), ('()));', PUN)]]
BAD = [[('emps.sort', FN), ('(', PUN), ('comparing', FN), ('(Emp::dept)', PUN)], [('  .thenComparing', FN), ('(Emp::salary)', PUN)], [('  .reversed', FALSEC), ('());', PUN)]]
NUL = [[('comparing', FN), ('(Emp::dept, ', PUN), ('nullsLast', TRUEC), ('(naturalOrder()))', PUN)]]
OUT_GOOD = [('HR 70 Asha', TXT, 14.72), ('HR 40 Meera', TXT, 15.1), ('IT 90 Kiran', TXT, 16.18), ('IT 50 Ravi', TXT, 16.51)]
OUT_BAD = [('IT 90 Kiran', FALSEC, 24.01), ('IT 50 Ravi', FALSEC, 24.2), ('HR 70 Asha', TXT, 24.4), ('HR 40 Meera', TXT, 24.6)]
CAPS = [
    (7.08, 18.6, [('dept', POOL), (', then ', TXT), ('salary high-first', TRUEC)]),
    (18.75, 28.6, [('.reversed()', FALSEC), (' flips the WHOLE chain', TXT)]),
    (28.75, 35.5, [('null key → NPE · use ', TXT), ('nullsLast', TRUEC)]),
]
SFX += [(0.82, 'pop'), (1.63, 'pop2'), (3.36, 'buzz'), (3.79, 'boom'), (6.9, 'whoosh'), (7.08, 'swell'), (7.9, 'pop'), (9.45, 'pop'), (10.6, 'pop'),
        (13.17, 'pop2'), (14.08, 'scan'), (17.25, 'ding'), (18.75, 'whoosh'), (20.37, 'pop'), (23.3, 'pop2'), (24.01, 'buzz'), (26.26, 'boom'),
        (28.75, 'whoosh'), (30.92, 'buzz'), (32.36, 'pop'), (33.07, 'found'), (34.31, 'ding'), (35.67, 'swell'), (36.0, 'pop'), (38.72, 'pop')]
BEAT = (7.08, 35.5)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.6, 7.05))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        b = panel(c, 400, 'Sort.java', BAD, ho * eout(prog(t, 0.82, 1.1)), fs=32, lh=60, hl=(2, '  ', '.reversed') if t > 1.63 else None, hl_col=FALSEC)
        if t > 3.36: text(c, 'it flipped the', W / 2, b + 110, F(INTER_B, 48), TXT, ho * eout(prog(t, 3.36, 3.6)), 'c')
        if t > 3.79: slam(c, 'WRONG thing', W / 2, b + 260, 120, FALSEC, eback(prog(t, 3.79, 4.1), 2.4), ho, 18)
        if t > 4.94: text(c, 'how sorting chains really work', W / 2, b + 400, F(INTER_B, 40), MUTED, ho * eout(prog(t, 4.94, 5.2)), 'c')
        c.restore()
    if t < 6.9: return

    # ================= MAIN =================
    header(c, t, 6.95, 'Comparator', POOL, 'comparing · thenComparing', dy=HDY)
    # A: good chain
    aa = eout(prog(t, 7.08, 7.35)) * (1 - prog(t, 18.6, 18.85))
    if aa > 0:
        hl = None
        if 9.2 < t < 10.5: hl = (0, 'emps.sort(comparing', '(Emp::dept)')
        elif 10.6 < t < 13.1: hl = (1, '  ', '.thenComparing')
        elif t > 13.17: hl = (1, '  .thenComparing(Emp::salary, ', 'reverseOrder')
        b = panel(c, S0, 'Sort.java', GOOD, aa, fs=28, lh=56, hl=hl, hl_col=TRUEC if t > 13.17 else POOL)
        if t > 8.55: badge(c, 'key 1: dept', 300, b + 60, POOL, eback(prog(t, 8.55, 8.85)) * aa, 32)
        if t > 11.52: badge(c, 'tie-breaker: salary', 760, b + 60, TRUEC, eback(prog(t, 11.52, 11.8)) * aa, 32)
        if t > 14.08:
            rows = [(s, col, eout(prog(t, at, at + .2))) for s, col, at in OUT_GOOD]
            console(c, b + 130, '▶ real output', rows, aa * eout(prog(t, 14.08, 14.3)), TRUEC, fs=40, lh=58)
    # B: reversed at the end
    ba = eout(prog(t, 18.75, 19.0)) * (1 - prog(t, 28.6, 28.85))
    if ba > 0:
        b = panel(c, S0, 'Sort.java', BAD, ba, fs=28, lh=52, hl=(2, '  ', '.reversed') if t > 23.3 else None, hl_col=FALSEC)
        if t > 24.01:
            rows = [(s, col, eout(prog(t, at, at + .2))) for s, col, at in OUT_BAD]
            b = console(c, b + 30, '▶ real output', rows, ba * eout(prog(t, 24.01, 24.2)), FALSEC, fs=40, lh=58)
        if t > 26.26: badge(c, 'IT first: the WHOLE chain flipped', W / 2, b + 60, FALSEC, eback(prog(t, 26.26, 26.55)) * ba, 32)
    # C: nulls
    ca = eout(prog(t, 28.75, 29.0)) * (1 - prog(t, 35.5, 35.75))
    if ca > 0:
        badge(c, 'one more trap', W / 2, S0 + 10, STACK, eback(prog(t, 28.75, 29.05)) * ca, 32)
        b = S0 + 60
        if t > 29.7:
            b = console(c, b, '▶ real output · a null dept', [('NullPointerException', FALSEC, eout(prog(t, 30.92, 31.15)))], ca * eout(prog(t, 29.7, 29.95)), FALSEC, fs=40, lh=58)
        if t > 32.36:
            b = panel(c, b + 40, 'the fix', NUL, ca * eout(prog(t, 32.36, 32.6)), fs=27, lh=58, hl=(0, 'comparing(Emp::dept, ', 'nullsLast') if t > 33.07 else None, hl_col=TRUEC)
        if t > 34.09:
            console(c, b + 30, '▶ real output', [('nullsLast: Dev is last', TRUEC, eout(prog(t, 34.31, 34.5)))], ca * eout(prog(t, 34.09, 34.3)), TRUEC, fs=40, lh=58)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 35.67, [('reverse', TRUEC, 'one key, in thenComparing', 36.0), ('not', FALSEC, '.reversed() on the chain', 38.72)], None, None, None, 39.86, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
