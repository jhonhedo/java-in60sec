"""Ep23: Optional, stop returning null. Old look + safe margins. Times = Om's word times in eps/ep23/voice.mp3.
Real data (IDE-Lab/verification/ep23/Opt.java, JDK 21, 3 runs identical): old way NullPointerException; findUser(9)...orElse("guest") -> guest;
orElse with user found -> 'fallback() called' then john; orElseGet -> john only; Optional.of(null) -> NullPointerException."""
from oldsafe import *

DUR = 43.5
SFX = []
OLD = [[('findUserOld', FN), ('(', PUN), ('9', NUM), (').', PUN), ('name', FN), ('()', PUN)]]
SIG_OLD = [[('User', KW), (' findUser', FN), ('(int id) {', PUN)], [('  return', KW2), (' db.get(id);', PUN), ('  // may be null', MUTED)], [('}', PUN)]]
SIG_NEW = [[('Optional<User>', KW), (' findUser', FN), ('(int id) {', PUN)], [('  return', KW2), (' Optional.', PUN), ('ofNullable', FN), ('(db.get(id));', PUN)], [('}', PUN)]]
CALL = [[('findUser', FN), ('(', PUN), ('9', NUM), (')', PUN)], [('  .map', FN), ('(User::name)', PUN)], [('  .orElse', FN), ('(', PUN), ('"guest"', STR), (')', PUN)]]
T1 = [[('findUser', FN), ('(', PUN), ('1', NUM), (').map(User::name)', PUN)], [('  .orElse', FN), ('(', PUN), ('fallback', FN), ('())', PUN)]]
T2 = [[('findUser', FN), ('(', PUN), ('1', NUM), (').map(User::name)', PUN)], [('  .orElseGet', FN), ('(Opt::', PUN), ('fallback', FN), (')', PUN)]]
OF = [[('Optional.', PUN), ('of', FN), ('(', PUN), ('null', KW2), (')', PUN)]]
OFN = [[('Optional.', PUN), ('ofNullable', FN), ('(', PUN), ('maybeNull', ID), (')', PUN)]]
CAPS = [
    (6.16, 11.4, [('Return ', TXT), ('Optional', POOL), (', not null', TXT)]),
    (11.46, 18.4, [('Caller ', TXT), ("can't forget", TRUEC), (' the empty case', TXT)]),
    (18.52, 27.9, [('orElse', FALSEC), (' runs always · ', TXT), ('orElseGet', TRUEC), (' only if empty', TXT)]),
    (27.96, 34.8, [('of(null)', FALSEC), (' throws · use ', TXT), ('ofNullable', TRUEC)]),
]
SFX += [(0.9, 'pop'), (2.01, 'buzz'), (3.37, 'pop2'), (4.4, 'boom'), (5.9, 'whoosh'), (6.16, 'swell'), (6.52, 'pop'), (8.6, 'found'),
        (11.46, 'whoosh'), (13.12, 'pop'), (14.42, 'pop'), (16.82, 'ding'), (17.45, 'pop2'), (18.52, 'whoosh'), (19.3, 'pop'),
        (22.73, 'buzz'), (24.67, 'pop'), (25.83, 'ding'), (27.96, 'whoosh'), (28.77, 'pop'), (30.77, 'buzz'), (32.5, 'found'),
        (34.88, 'swell'), (35.21, 'pop'), (36.44, 'pop'), (38.01, 'pop')]
BEAT = (6.16, 34.7)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.75, 6.2))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        text(c, 'JAVA  •  60 SECONDS', W / 2, 310, F(INTER_B, 30), POOL, ho * eout(prog(t, 0, .4)), 'c')
        bot = panel(c, 380, 'Opt.java', OLD, ho * eout(prog(t, 0.9, 1.2)), fs=34, lh=62, hl=(0, '', 'findUserOld') if t > 3.37 else None, hl_col=FALSEC)
        if t > 2.01:
            console(c, bot + 30, '▶ real output', [('NullPointerException', FALSEC, eout(prog(t, 2.01, 2.3)))], ho, FALSEC, fs=44, lh=60)
        if t > 3.37: text(c, 'it returned null…', W / 2, bot + 260, F(INTER_B, 46), TXT, ho * eout(prog(t, 3.37, 3.6)), 'c')
        if t > 4.89: slam(c, 'nobody checked', W / 2, bot + 420, 100, FALSEC, eback(prog(t, 4.89, 5.2), 2.4), ho, 18)
        c.restore()
    if t < 6.0: return

    # ================= MAIN =================
    header(c, t, 6.05, 'Optional', POOL, 'stop returning null', dy=HDY)
    # A: signature
    aa = eout(prog(t, 6.16, 6.45)) * (1 - prog(t, 11.25, 11.5))
    if aa > 0:
        b = panel(c, S0, 'before', SIG_OLD, aa * (1 - .5 * prog(t, 7.6, 8.0)), fs=27, lh=50, hl=(0, '', 'User') if t < 7.8 else None, hl_col=FALSEC)
        if t > 6.52:
            panel(c, b + 50, 'after', SIG_NEW, aa * eout(prog(t, 6.52, 6.85)), fs=27, lh=50,
                  hl=(1, '  return Optional.', 'ofNullable') if t > 8.6 else (0, '', 'Optional<User>'), hl_col=TRUEC)
        if t > 9.37: badge(c, 'a value that might be missing', W / 2, S0 + 720, POOL, eback(prog(t, 9.37, 9.7)) * aa, 34)
    # B: caller
    ba = eout(prog(t, 11.46, 11.75)) * (1 - prog(t, 18.3, 18.55))
    if ba > 0:
        hl = (1, '  ', '.map') if 13.12 < t < 14.4 else ((2, '  ', '.orElse') if t > 14.42 else None)
        b = panel(c, S0, 'Opt.java', CALL, ba, fs=34, lh=62, hl=hl, hl_col=TRUEC)
        if t > 15.78:
            console(c, b + 30, '▶ real output · user 9 missing', [('guest', TRUEC, eout(prog(t, 16.82, 17.05)))], ba * eout(prog(t, 15.78, 16.0)), TRUEC, fs=54, lh=70)
        if t > 17.45: slam(c, 'no exception', W / 2, b + 330, 90, TRUEC, eback(prog(t, 17.45, 17.75), 2.4), ba, 14)
    # C: trap 1 orElse vs orElseGet
    ca = eout(prog(t, 18.52, 18.8)) * (1 - prog(t, 27.8, 28.05))
    if ca > 0:
        badge(c, 'TRAP 1', W / 2, S0 + 10, FALSEC, eback(prog(t, 18.52, 18.85)) * ca, 34)
        b = panel(c, S0 + 70, 'orElse · user found', T1, ca, fs=27, lh=50, hl=(1, '  ', '.orElse') if t > 19.3 else None, hl_col=FALSEC)
        if t > 21.5:
            b = console(c, b + 20, '▶ real output', [('fallback() called', FALSEC, eout(prog(t, 22.73, 22.95))), ('john', TXT, eout(prog(t, 21.6, 21.85)))], ca, FALSEC, fs=32, lh=48)
        if t > 24.41:
            b2 = panel(c, b + 40, 'orElseGet · user found', T2, ca * eout(prog(t, 24.41, 24.7)), fs=27, lh=50, hl=(1, '  ', '.orElseGet'), hl_col=TRUEC)
            if t > 25.83:
                console(c, b2 + 20, '▶ real output', [('john', TXT, 1)], ca * eout(prog(t, 25.83, 26.05)), TRUEC, fs=32, lh=48)
    # D: trap 2 of(null)
    da = eout(prog(t, 27.96, 28.25)) * (1 - prog(t, 34.7, 34.95))
    if da > 0:
        badge(c, 'TRAP 2', W / 2, S0 + 10, FALSEC, eback(prog(t, 27.96, 28.3)) * da, 34)
        b = panel(c, S0 + 70, 'Opt.java', OF, da, fs=36, lh=64, hl=(0, 'Optional.of(', 'null') if t > 30.0 else None, hl_col=FALSEC)
        if t > 30.41:
            b = console(c, b + 20, '▶ real output', [('NullPointerException', FALSEC, eout(prog(t, 30.77, 31.0)))], da, FALSEC, fs=40, lh=56)
        if t > 32.09:
            b = panel(c, b + 50, 'value can be null?', OFN, da * eout(prog(t, 32.09, 32.4)), fs=34, lh=64, hl=(0, 'Optional.', 'ofNullable'), hl_col=TRUEC)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 34.88, [('return', TRUEC, 'Optional from methods', 35.21), ('fields', FALSEC, "don't use Optional", 36.44), ('get()', STACK, 'never without checking', 38.01)],
             None, None, None, 39.87, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
