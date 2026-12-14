"""Spring Boot 12: @Async traps (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb12/voice.mp3.
Source: Spring Framework reference, Task Execution and Scheduling > @Async (quotes in IDE-Lab/verification/sb12/docs_quotes.md)."""
import math
from oldsafe import *

DUR = 47.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
MAIL = [[('@Service', SPRING)], [('public', KW2), (' class', KW2), (' MailService', KW), (' {', PUN)], [('  @Async', SPRING)],
        [('  public', KW2), (' void', KW), (' sendEmail', FN), ('(String to) {..}', PUN)], [('}', PUN)]]
CFG = [[('@Configuration', SPRING)], [('@EnableAsync', SPRING)], [('public', KW2), (' class', KW2), (' AsyncConfig', KW), (' { }', PUN)]]
SELF = [[('public', KW2), (' void', KW), (' placeOrder', FN), ('() {', PUN)], [('  this.sendEmail', ID), ('(to);', PUN), ('   // same class', MUTED)], [('}', PUN)],
        [('@Async', SPRING), (' public', KW2), (' void', KW), (' sendEmail', FN), ('(..) {..}', PUN)]]
RET = [[('@Async', SPRING), (' public', KW2), (' void', TRUEC), (' sendEmail', FN), ('(..)', PUN)], [('@Async', SPRING), (' public', KW2), (' CompletableFuture<Report>', TRUEC), (' build', FN), ('()', PUN)]]
CAPS = [
    (6.75, 14.4, [('@Async', SPRING), (': caller returns immediately', TXT)]),
    (14.64, 19.9, [('Trap 1: no ', TXT), ('@EnableAsync', FALSEC), (' = nothing happens', TXT)]),
    (20.09, 31.2, [('Trap 2: ', TXT), ('this.method()', FALSEC), (' skips the proxy', TXT)]),
    (31.43, 37.5, [('Trap 3: return ', TXT), ('void', TRUEC), (' or ', TXT), ('CompletableFuture', TRUEC)]),
]
SFX += [(0.2, 'pop'), (1.6, 'pop2'), (3.27, 'ding'), (4.79, 'buzz'), (5.68, 'boom'), (6.55, 'whoosh'), (6.75, 'swell'), (7.51, 'pop'), (8.84, 'scan'),
        (10.38, 'ding'), (13.68, 'pop'), (14.64, 'whoosh'), (15.61, 'buzz'), (17.59, 'found'), (20.09, 'whoosh'), (21.38, 'pop'), (23.37, 'pop'),
        (24.21, 'scan'), (27.33, 'buzz'), (28.62, 'pop2'), (30.28, 'buzz'), (31.43, 'whoosh'), (33.74, 'pop'), (35.27, 'pop'), (37.68, 'swell'),
        (38.0, 'pop'), (39.49, 'pop'), (40.81, 'pop')]
BEAT = (6.75, 37.5)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.25, 6.7))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        slam(c, '@Async', W / 2, 560, 130, SPRING, eback(prog(t, 1.6, 1.9)), ho, 16)
        if t > 2.42: text(c, 'runs your method in the background', W / 2, 690, F(INTER_B, 40), TXT, ho * eout(prog(t, 2.42, 2.7)), 'c')
        if t > 4.43: slam(c, 'fails SILENTLY', W / 2, 880, 100, FALSEC, eback(prog(t, 4.79, 5.1), 2.4), ho, 16)
        if t > 5.55: badge(c, '3 ways', W / 2, 1030, STACK, eback(prog(t, 5.68, 5.95)) * ho, 44)
        c.restore()
    if t < 6.55: return

    # ================= MAIN =================
    header(c, t, 6.6, '@Async', SPRING, 'the 3 silent traps', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: what it does
    aa = eout(prog(t, 6.75, 7.0)) * (1 - prog(t, 14.4, 14.65))
    if aa > 0:
        b = panel(c, S0, 'MailService.java', MAIL, aa, fs=28, lh=50, hl=(2, '', '  @Async') if t > 7.51 else None, hl_col=SPRING)
        if t > 8.84:
            rows = [('"the caller returns immediately', TRUEC, eout(prog(t, 9.54, 9.8))), ('upon invocation, while the actual', TXT, eout(prog(t, 11.22, 11.45))),
                    ('execution ... occurs in a task', TXT, eout(prog(t, 12.19, 12.4))), ('submitted to a Spring TaskExecutor"', SPRING, eout(prog(t, 12.97, 13.2)))]
            console(c, b + 30, 'Spring docs · @Async', rows, aa * eout(prog(t, 8.84, 9.1)), SPRING, fs=30, lh=50)
    # B: trap 1
    ba = eout(prog(t, 14.64, 14.9)) * (1 - prog(t, 19.9, 20.15))
    if ba > 0:
        badge(c, 'TRAP 1', W / 2, S0 + 30, FALSEC, eback(prog(t, 14.64, 14.95)) * ba, 36)
        if t > 15.61: slam(c, 'nothing happens…', W / 2, S0 + 160, 72, FALSEC, eback(prog(t, 15.61, 15.9)), ba, 12)
        if t > 16.88:
            panel(c, S0 + 260, 'AsyncConfig.java', CFG, ba * eout(prog(t, 16.88, 17.15)), fs=32, lh=60, hl=(1, '', '@EnableAsync') if t > 17.59 else None, hl_col=SPRING)
    # C: trap 2
    ca = eout(prog(t, 20.09, 20.35)) * (1 - prog(t, 31.2, 31.45))
    if ca > 0:
        badge(c, 'TRAP 2 · self-invocation', W / 2, S0 + 30, FALSEC, eback(prog(t, 20.09, 20.4)) * ca, 34)
        b = panel(c, S0 + 90, 'MailService.java', SELF, ca, fs=26, lh=50, hl=(1, '', '  this.sendEmail') if t > 28.31 else None, hl_col=FALSEC)
        if t > 23.37:
            rows = [('"Local calls within the same class', TXT, eout(prog(t, 24.84, 25.1))), ('cannot get intercepted that way."', FALSEC, eout(prog(t, 26.71, 26.95)))]
            b = console(c, b + 30, 'Spring docs · default mode: proxy', rows, ca * eout(prog(t, 23.37, 23.6)), SPRING, fs=32, lh=52)
        if t > 29.72: badge(c, 'runs on the SAME thread', W / 2, b + 70, FALSEC, eback(prog(t, 30.28, 30.55)) * ca, 36)
    # D: trap 3
    da = eout(prog(t, 31.43, 31.7)) * (1 - prog(t, 37.5, 37.75))
    if da > 0:
        badge(c, 'TRAP 3 · return type', W / 2, S0 + 30, FALSEC, eback(prog(t, 31.43, 31.75)) * da, 34)
        rows = [RET[0]] + ([RET[1]] if t > 34.9 else [])
        b = panel(c, S0 + 90, 'allowed', rows, da * eout(prog(t, 33.45, 33.7)), fs=24, lh=56, hl=(0, '@Async public', ' void') if t < 34.9 else (1, '@Async public', ' CompletableFuture<Report>'), hl_col=TRUEC)
        if t > 36.32: badge(c, 'need the result? CompletableFuture', W / 2, b + 70, TRUEC, eback(prog(t, 36.32, 36.6)) * da, 32)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 37.68, [('enable', SPRING, '@EnableAsync', 38.0), ('call', SPRING, 'from another bean', 39.49), ('return', SPRING, 'void · CompletableFuture', 40.81)],
             None, None, None, 42.97, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
