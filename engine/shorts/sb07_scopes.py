"""Spring Boot 07: Bean scopes, singleton vs prototype (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb07/voice.mp3 (voice atempo 1.015 to fit 50 s).
Sources: Spring Framework reference, Bean Scopes (quotes in IDE-Lab/verification/sb07/docs_quotes.md);
ConfigurableBeanFactory.java v6.2.1 lines 59/66 SCOPE_SINGLETON = "singleton", SCOPE_PROTOTYPE = "prototype"."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
PROTO = [[('@Component', SPRING)], [('@Scope', SPRING), ('(', PUN), ('"prototype"', STR), (')', PUN)], [('public', KW2), (' class', KW2), (' Cart', KW), (' { ... }', PUN)]]
TRAP = [[('@Service', SPRING), ('  // singleton', MUTED)], [('public', KW2), (' class', KW2), (' OrderService', KW), (' {', PUN)],
        [('  private', KW2), (' final', KW2), (' Cart', KW), (' cart;', ID), ('  // injected ONCE', FALSEC)], [('}', PUN)]]
FIX = [[('private', KW2), (' final', KW2), (' ObjectProvider<Cart>', KW), (' carts;', ID)], [('Cart', KW), (' cart = carts.', PUN), ('getObject', FN), ('();', PUN), ('  // new', TRUEC)]]
CAPS = [
    (5.76, 14.8, [('singleton', SPRING), (': one shared instance', TXT)]),
    (14.98, 20.8, [('prototype', STACK), (': new instance per request', TXT)]),
    (20.94, 33.9, [('prototype in a singleton = ', TXT), ('injected once', FALSEC)]),
    (34.24, 39.7, [('prototype: ', TXT), ('destroy callbacks not called', FALSEC)]),
]
SFX += [(0.2, 'pop'), (2.22, 'pop2'), (2.93, 'ding'), (4.81, 'boom'), (5.6, 'whoosh'), (5.76, 'swell'), (6.61, 'pop'), (8.67, 'scan'), (10.45, 'ding'),
        (12.58, 'buzz'), (14.98, 'whoosh'), (16.15, 'pop2'), (18.07, 'pop'), (18.6, 'pop'), (19.1, 'pop'), (20.94, 'whoosh'), (21.89, 'pop'), (24.53, 'buzz'),
        (25.64, 'scan'), (30.05, 'whoosh'), (31.8, 'found'), (33.23, 'ding'), (34.24, 'whoosh'), (35.45, 'pop'), (37.66, 'buzz'), (39.89, 'swell'), (40.2, 'pop'), (43.69, 'pop')]
BEAT = (5.76, 39.6)

def box(c, cx, cy, w, h, s, col, a, fs=32):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def line(c, x1, y1, x2, y2, col, a):
    c.drawLine(x1, y1, x2, y2, P(col, a, stroke=3))
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): c.drawLine(x2, y2, x2 + 16 * math.cos(ang + d), y2 + 16 * math.sin(ang + d), P(col, a, stroke=3))

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.3, 5.75))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        text(c, 'every bean is a', W / 2, 520, F(INTER_B, 46), TXT, ho * eout(prog(t, 1.35, 1.6)), 'c')
        slam(c, 'singleton', W / 2, 660, 120, SPRING, eback(prog(t, 2.22, 2.55)), ho, 14)
        if t > 2.93: badge(c, 'by default', W / 2, 760, SPRING, eback(prog(t, 2.93, 3.2)) * ho, 38)
        if t > 3.67: text(c, 'so what changes with', W / 2, 930, F(INTER_B, 44), TXT, ho * eout(prog(t, 3.67, 3.9)), 'c')
        if t > 4.81: slam(c, 'prototype?', W / 2, 1090, 110, STACK, eback(prog(t, 4.81, 5.1), 2.4), ho, 16)
        c.restore()
    if t < 5.6: return

    # ================= MAIN =================
    header(c, t, 5.65, 'singleton', SPRING, 'vs prototype', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: singleton
    aa = eout(prog(t, 5.76, 6.05)) * (1 - prog(t, 14.75, 15.0))
    if aa > 0:
        y = S0 + 90
        rrect(c, 120, y - 60, 960, y + 360, 26, P(SPRING, .05 * aa)); rrect(c, 120, y - 60, 960, y + 360, 26, P(SPRING, .6 * aa, stroke=2))
        text(c, 'Spring container', 150, y - 18, F(INTER_B, 28), SPRING, aa * eout(prog(t, 7.91, 8.2)))
        box(c, W / 2, y + 260, 420, 100, 'OrderService', SPRING, aa * eback(prog(t, 6.61, 6.95)), 36)
        for j, x in enumerate((240, 540, 840)):
            k = eout(prog(t, 8.67 + j * .2, 8.95 + j * .2))
            if k <= 0: continue
            box(c, x, y + 60, 220, 76, f'client {j + 1}', POOL, aa * k, 28)
            line(c, x, y + 100, W / 2 + (x - W / 2) * .3, y + 205, POOL, aa * k)
        if t > 10.02: badge(c, 'the SAME object', W / 2, y + 450, SPRING, eback(prog(t, 10.02, 10.3)) * aa, 38)
        if t > 11.79: badge(c, 'never keep request data in fields', W / 2, y + 560, FALSEC, eback(prog(t, 12.58, 12.85)) * aa, 32)
    # B: prototype
    ba = eout(prog(t, 14.98, 15.25)) * (1 - prog(t, 20.8, 21.05))
    if ba > 0:
        b = panel(c, S0, 'Cart.java', PROTO, ba, fs=32, lh=58, hl=(1, '', '@Scope') if t > 16.02 else None, hl_col=STACK)
        for j, x in enumerate((240, 540, 840)):
            at = 18.07 + j * .5
            k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            text(c, f'request {j + 1}', x, b + 80, F(INTER_B, 28), MUTED, ba * k, 'c')
            line(c, x, b + 100, x, b + 170, STACK, ba * k)
            c.save(); c.translate(x, b + 225); c.scale(k, k); box(c, 0, 0, 240, 90, f'Cart #{j + 1}', STACK, ba, 32); c.restore()
        if t > 19.0: badge(c, 'new instance every time', W / 2, b + 360, STACK, eback(prog(t, 19.33, 19.6)) * ba, 36)
    # C: the trap
    ca = eout(prog(t, 20.94, 21.2)) * (1 - prog(t, 33.85, 34.1))
    if ca > 0:
        badge(c, 'THE TRAP', W / 2, S0 + 10, FALSEC, eback(prog(t, 21.11, 21.4)) * ca, 34)
        b = panel(c, S0 + 70, 'OrderService.java', TRAP, ca * eout(prog(t, 21.89, 22.15)), fs=25, lh=50, hl=(2, '  private final', ' Cart') if t > 24.18 else None, hl_col=FALSEC)
        qa = eout(prog(t, 25.47, 25.75)) * (1 - prog(t, 29.9, 30.1))
        if qa > 0:
            rows = [('"...that injection occurs only once,', TXT, eout(prog(t, 26.54, 26.8))), ('when the Spring container', TXT, eout(prog(t, 28.52, 28.7))),
                    ('instantiates the singleton bean"', FALSEC, eout(prog(t, 28.71, 28.9)))]
            console(c, b + 30, 'Spring docs · Bean Scopes', rows, ca * qa, SPRING, fs=32, lh=52)
        if t > 30.05:
            bb = panel(c, b + 40, 'the fix', FIX, ca * eout(prog(t, 30.05, 30.35)), fs=25, lh=52, hl=(0, 'private final', ' ObjectProvider<Cart>') if t < 32.9 else (1, 'Cart cart = carts.', 'getObject'), hl_col=TRUEC)
            if t > 33.23: badge(c, 'fresh Cart every call', W / 2, bb + 60, TRUEC, eback(prog(t, 33.23, 33.5)) * ca, 32)
    # D: lifecycle
    da = eout(prog(t, 34.24, 34.5)) * (1 - prog(t, 39.65, 39.9))
    if da > 0:
        slam(c, 'Spring does NOT manage', W / 2, S0 + 80, 62, STACK, eback(prog(t, 35.11, 35.4)), da, 10)
        text(c, 'the full lifecycle of a prototype', W / 2, S0 + 170, F(INTER_B, 40), TXT, da * eout(prog(t, 35.85, 36.1)), 'c')
        box(c, W / 2, S0 + 320, 760, 100, 'init callbacks: called', TRUEC, da * eback(prog(t, 36.5, 36.8)), 34)
        box(c, W / 2, S0 + 460, 760, 100, 'destroy callbacks: NOT called', FALSEC, da * eback(prog(t, 37.66, 37.95)), 34)
        if t > 38.76: text(c, 'you clean it up', W / 2, S0 + 600, F(INTER_BLK, 44), STACK, da * eout(prog(t, 38.76, 39.0)), 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 39.89, [('singleton', SPRING, 'one shared · default', 40.2), ('prototype', STACK, 'new per request', 43.69)], None, None, None, 47.28, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
