"""Spring Boot 08: @Transactional pitfalls (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb08/voice.mp3 (atempo 1.055).
Sources: Spring Framework reference, Using @Transactional + Rolling Back (quotes in IDE-Lab/verification/sb08/docs_quotes.md)."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
SELF = [[('@Service', SPRING)], [('public', KW2), (' class', KW2), (' OrderService', KW), (' {', PUN)], [('  public', KW2), (' void', KW), (' placeOrder', FN), ('() { ', PUN), ('this.save()', ID), ('; }', PUN)],
        [('  @Transactional', SPRING), (' public', KW2), (' void', KW), (' save', FN), ('() {..}', PUN)], [('}', PUN)]]
CHK = [[('@Transactional', SPRING)], [('public', KW2), (' void', KW), (' importFile', FN), ('() ', PUN), ('throws', KW2), (' IOException', FALSEC), (' {..}', PUN)]]
FIXR = [[('@Transactional', SPRING), ('(', PUN), ('rollbackFor', FN), (' = Exception.class)', PUN)]]
PRIV = [[('@Transactional', SPRING)], [('private', FALSEC), (' void', KW), (' save', FN), ('() {..}', PUN)]]
CAPS = [
    (6.48, 19.8, [('Pitfall 1: ', STACK), ('this.save()', FALSEC), (' skips the proxy', TXT)]),
    (20.01, 31.8, [('Pitfall 2: ', STACK), ('checked', FALSEC), (' exceptions don\'t roll back', TXT)]),
    (31.93, 39.6, [('Pitfall 3: ', STACK), ('private', FALSEC), (' methods aren\'t intercepted', TXT)]),
]
SFX += [(0.2, 'pop'), (1.37, 'pop2'), (2.28, 'buzz'), (3.06, 'boom'), (4.22, 'pop'), (6.3, 'whoosh'), (6.48, 'swell'), (7.46, 'pop'), (10.17, 'scan'),
        (11.71, 'scan'), (14.45, 'ding'), (16.56, 'pop2'), (18.88, 'buzz'), (20.01, 'whoosh'), (23.26, 'pop'), (26.08, 'pop'), (27.16, 'buzz'),
        (27.64, 'pop'), (29.61, 'buzz'), (30.95, 'found'), (31.93, 'whoosh'), (32.94, 'pop'), (35.33, 'buzz'), (36.95, 'buzz'), (38.99, 'ding'),
        (39.8, 'swell'), (40.1, 'pop'), (43.52, 'pop'), (44.78, 'pop')]
BEAT = (6.48, 39.6)

def box(c, cx, cy, w, h, s, col, a, fs=30):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.0, 6.45))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        slam(c, '@Transactional', W / 2, 560, 110, SPRING, eback(prog(t, 1.37, 1.7)), ho, 14)
        if t > 2.07: text(c, 'can silently do', W / 2, 700, F(INTER_B, 48), TXT, ho * eout(prog(t, 2.07, 2.3)), 'c')
        if t > 3.06: slam(c, 'NOTHING', W / 2, 850, 130, FALSEC, eback(prog(t, 3.06, 3.35), 2.4), ho, 18)
        if t > 4.22: badge(c, '3 pitfalls interviewers love', W / 2, 1020, STACK, eback(prog(t, 4.22, 4.5)) * ho, 40)
        c.restore()
    if t < 6.3: return

    # ================= MAIN =================
    header(c, t, 6.35, '@Transactional', SPRING, 'pitfalls', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: self-invocation
    aa = eout(prog(t, 6.48, 6.75)) * (1 - prog(t, 19.85, 20.1))
    if aa > 0:
        badge(c, 'PITFALL 1 · self-invocation', W / 2, S0 + 10, STACK, eback(prog(t, 6.48, 6.8)) * aa, 32)
        hl = (2, '  public void placeOrder() {', ' this.save()') if t > 15.29 else ((3, '', '  @Transactional') if t > 7.46 else None)
        b = panel(c, S0 + 70, 'OrderService.java', SELF, aa, fs=24, lh=48, hl=hl, hl_col=FALSEC if t > 15.29 else SPRING)
        qa = eout(prog(t, 10.89, 11.15)) * (1 - prog(t, 15.1, 15.35))
        if qa > 0:
            rows = [('"only external method calls coming in', TXT, eout(prog(t, 11.71, 11.95))), ('through the proxy are intercepted"', SPRING, eout(prog(t, 13.52, 13.75)))]
            console(c, b + 30, 'Spring docs · Using @Transactional', rows, aa * qa, SPRING, fs=30, lh=50)
        if t > 15.29:
            y = b + 80; k = eout(prog(t, 15.29, 15.6))
            box(c, 250, y, 300, 80, 'proxy', SPRING, aa * k * .5, 32); text(c, 'skipped', 250, y + 80, F(INTER_B, 30), FALSEC, aa * k, 'c')
            box(c, 790, y, 400, 80, 'this.save()', FALSEC, aa * eout(prog(t, 16.56, 16.85)), 32)
            if t > 18.39: badge(c, 'no transaction', W / 2, y + 190, FALSEC, eback(prog(t, 18.88, 19.15)) * aa, 40)
    # B: checked exceptions
    ba = eout(prog(t, 20.01, 20.3)) * (1 - prog(t, 31.85, 32.1))
    if ba > 0:
        badge(c, 'PITFALL 2 · checked exceptions', W / 2, S0 + 10, STACK, eback(prog(t, 20.01, 20.35)) * ba, 32)
        box(c, W / 2, S0 + 120, 880, 84, 'RuntimeException / Error: rollback', TRUEC, ba * eback(prog(t, 23.26, 23.55)), 30)
        box(c, W / 2, S0 + 225, 880, 84, 'checked Exception: NO rollback', FALSEC, ba * eback(prog(t, 26.08, 26.35)), 30)
        if t > 27.64:
            b = panel(c, S0 + 300, 'ImportService.java', CHK, ba * eout(prog(t, 27.64, 27.9)), fs=26, lh=50, hl=(1, 'public void importFile() throws', ' IOException'), hl_col=FALSEC)
            if t > 29.43: badge(c, 'data is committed', W / 2, b + 55, FALSEC, eback(prog(t, 29.61, 29.9)) * ba * (1 - prog(t, 30.6, 30.85)), 36)
            if t > 30.6: panel(c, b + 30, 'the fix', FIXR, ba * eout(prog(t, 30.6, 30.9)), fs=26, lh=56, hl=(0, '@Transactional(', 'rollbackFor') if t > 30.95 else None, hl_col=TRUEC)
    # C: private
    ca = eout(prog(t, 31.93, 32.2)) * (1 - prog(t, 39.55, 39.8))
    if ca > 0:
        badge(c, 'PITFALL 3 · private methods', W / 2, S0 + 10, STACK, eback(prog(t, 31.93, 32.25)) * ca, 32)
        b = panel(c, S0 + 70, 'OrderService.java', PRIV, ca, fs=32, lh=60, hl=(1, '', 'private') if t > 32.94 else None, hl_col=FALSEC)
        for j, (s, col, at) in enumerate((("can't be overridden", FALSEC, 35.33), ("proxy can't intercept it", FALSEC, 36.95), ('keep it public', TRUEC, 38.99))):
            badge(c, s, W / 2, b + 80 + j * 110, col, eback(prog(t, at, at + .3)) * ca, 38)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 39.8, [('proxy', SPRING, 'call through it', 40.1), ('public', TRUEC, 'keep methods public', 43.52), ('checked?', STACK, 'rollbackFor', 44.78)],
             None, None, None, 47.19, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
