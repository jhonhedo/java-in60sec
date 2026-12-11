"""Spring Boot 09: @ControllerAdvice / global exception handling (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb09/voice.mp3.
Sources: Spring Framework reference, Controller Advice (quotes in IDE-Lab/verification/sb09/docs_quotes.md);
RestControllerAdvice.java v6.2.1 lines 51-53: @ControllerAdvice / @ResponseBody / public @interface RestControllerAdvice."""
import math
from oldsafe import *

DUR = 48.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
TRY = [[('try', KW2), (' { ... } ', PUN), ('catch', KW2), (' (Exception e) { ... }', PUN)]]
LOCAL = [[('@RestController', SPRING)], [('public', KW2), (' class', KW2), (' UserController', KW), (' {', PUN)], [('  @ExceptionHandler', SPRING), ('(...)', PUN)],
         [('  ResponseEntity', KW), ('<?> handle', FN), ('(...) {..}', PUN)], [('}', PUN)]]
GLOBAL = [[('@RestControllerAdvice', SPRING)], [('public', KW2), (' class', KW2), (' GlobalErrors', KW), (' {', PUN)],
          [('  @ExceptionHandler', SPRING), ('(UserNotFoundException.class)', PUN)], [('  ResponseEntity', KW), ('<Error> notFound', FN), ('(...) {', PUN)],
          [('    return', KW2), (' ResponseEntity.', PUN), ('status', FN), ('(', PUN), ('404', NUM), (')', PUN)], [('        .body', FN), ('(new Error(e.getMessage()));', PUN)], [('  }', PUN)], [('}', PUN)]]
SRC = [[('@ControllerAdvice', SPRING)], [('@ResponseBody', SPRING)], [('public', KW2), (' @interface', KW2), (' RestControllerAdvice', KW), (' {', PUN)]]
CAPS = [
    (6.61, 16.9, [('@ExceptionHandler', SPRING), (' in a controller: ', TXT), ('that one only', FALSEC)]),
    (17.11, 28.1, [('One ', TXT), ('@RestControllerAdvice', SPRING), (' for every controller', TXT)]),
    (28.3, 36.7, [('Source: ', TXT), ('@ControllerAdvice', SPRING), (' + ', TXT), ('@ResponseBody', SPRING)]),
]
SFX += [(0.2, 'pop'), (1.8, 'pop'), (2.1, 'pop'), (2.4, 'pop'), (3.2, 'buzz'), (4.36, 'whoosh'), (5.03, 'boom'), (6.4, 'whoosh'), (6.61, 'swell'),
        (7.08, 'pop2'), (9.58, 'buzz'), (11.56, 'scan'), (15.42, 'ding'), (17.11, 'whoosh'), (18.69, 'pop2'), (20.65, 'pop'), (24.0, 'pop2'),
        (25.4, 'found'), (26.34, 'pop'), (27.6, 'ding'), (28.3, 'whoosh'), (30.26, 'boom'), (32.48, 'scan'), (33.69, 'ding'), (35.48, 'ding'),
        (36.85, 'swell'), (37.1, 'pop'), (39.99, 'pop'), (42.36, 'pop')]
BEAT = (6.61, 36.7)

def box(c, cx, cy, w, h, s, col, a, fs=30):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.15, 6.6))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        for j, (nm, at) in enumerate((('UserController', 1.8), ('OrderController', 2.1), ('PaymentController', 2.4))):
            k = eout(prog(t, at, at + .25))
            if k > 0:
                text(c, nm, 120, 460 + j * 150, F(MONO_B, 30), MUTED, ho * k)
                panel(c, 475 + j * 150, None, TRY, ho * k, fs=26, lh=50) if False else text(c, 'try { ... } catch (Exception e) { ... }', 120, 510 + j * 150, F(MONO_B, 28), FALSEC, ho * k)
        if t > 3.2: badge(c, 'in EVERY controller?', W / 2, 960, FALSEC, eback(prog(t, 3.2, 3.45)) * ho, 40)
        if t > 4.36: text(c, "there's a better way", W / 2, 1090, F(INTER_B, 44), TXT, ho * eout(prog(t, 4.36, 4.6)), 'c')
        if t > 5.03: slam(c, '@ControllerAdvice', W / 2, 1230, 96, SPRING, eback(prog(t, 5.03, 5.35), 2.4), ho, 16)
        c.restore()
    if t < 6.4: return

    # ================= MAIN =================
    header(c, t, 6.45, '@ControllerAdvice', SPRING, 'global errors', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: local handler
    aa = eout(prog(t, 6.61, 6.9)) * (1 - prog(t, 16.9, 17.15))
    if aa > 0:
        b = panel(c, S0, 'UserController.java', LOCAL, aa, fs=28, lh=50, hl=(2, '', '  @ExceptionHandler') if t > 7.08 else None, hl_col=SPRING)
        if t > 9.58: badge(c, 'handles THIS controller only', W / 2, b + 60, FALSEC, eback(prog(t, 9.58, 9.85)) * aa, 34)
        if t > 11.56:
            rows = [('"If, instead, they are declared in an', TXT, eout(prog(t, 12.79, 13.0))), ('@ControllerAdvice or @RestControllerAdvice', SPRING, eout(prog(t, 13.66, 13.9))),
                    ('class, then they apply to any controller."', TRUEC, eout(prog(t, 15.42, 15.65)))]
            console(c, b + 140, 'Spring docs · Controller Advice', rows, aa * eout(prog(t, 11.56, 11.8)), SPRING, fs=27, lh=48)
    # B: global handler
    ba = eout(prog(t, 17.11, 17.4)) * (1 - prog(t, 28.15, 28.4))
    if ba > 0:
        hl = None
        if 18.69 < t < 20.5: hl = (0, '', '@RestControllerAdvice')
        elif 20.65 < t < 23.8: hl = (2, '', '  @ExceptionHandler')
        elif 24.0 < t < 25.3: hl = (4, '    return ResponseEntity.', 'status(404)')
        elif t > 25.4: hl = (5, '        ', '.body')
        b = panel(c, S0, 'GlobalErrors.java', GLOBAL, ba, fs=23, lh=46, hl=hl, hl_col=SPRING)
        if t > 26.34:
            for j, nm in enumerate(('UserController', 'OrderController')):
                box(c, 290 + j * 500, b + 80, 440, 76, nm, POOL, ba * eout(prog(t, 26.34 + j * .2, 26.6 + j * .2)), 26)
            if t > 27.36: badge(c, 'just throw', W / 2, b + 190, TRUEC, eback(prog(t, 27.6, 27.85)) * ba, 36)
    # C: source
    ca = eout(prog(t, 28.3, 28.55)) * (1 - prog(t, 36.7, 36.95))
    if ca > 0:
        slam(c, 'same trick as @RestController', W / 2, S0 + 70, 54, SPRING, eback(prog(t, 30.26, 30.6)), ca, 10)
        if t > 32.48:
            hl = (0, '', '@ControllerAdvice') if 33.69 < t < 35.3 else ((1, '', '@ResponseBody') if t > 35.48 else None)
            panel(c, S0 + 170, 'RestControllerAdvice.java · Spring 6.2.1', SRC, ca * eout(prog(t, 32.48, 32.75)), fs=32, lh=60, start_line=51, hl=hl, hl_col=SPRING)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 36.85, [('handler', SPRING, 'handles the error', 37.1), ('advice', SPRING, 'makes it global', 39.99), ('rest', SPRING, 'returns JSON', 42.36)],
             None, None, None, 45.0, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
