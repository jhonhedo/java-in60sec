"""Spring Boot 05: @RestController vs @Controller (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb05/voice.mp3 (voice sped up 8% with atempo to fit 50 s).
Real source (Spring Framework v6.2.1, RestController.java lines 48-50): @Controller / @ResponseBody / public @interface RestController."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
CTRL = [[('@Controller', SPRING)], [('public', KW2), (' class', KW2), (' HomeController', KW), (' {', PUN)], [('  @GetMapping', SPRING), ('("/")', STR)],
        [('  public', KW2), (' String', KW), (' home', FN), ('() {', PUN)], [('    return', KW2), (' "home"', STR), (';', PUN)], [('  }', PUN)], [('}', PUN)]]
RB = [[('@Controller', SPRING)], [('public', KW2), (' class', KW2), (' UserController', KW), (' {', PUN)], [('  @GetMapping', SPRING), ('("/user")', STR)],
      [('  @ResponseBody', SPRING)], [('  public', KW2), (' User', KW), (' user', FN), ('() { ', PUN), ('return', KW2), (' new', KW2), (' User(..); }', PUN)], [('}', PUN)]]
SRC = [[('@Controller', SPRING)], [('@ResponseBody', SPRING)], [('public', KW2), (' @interface', KW2), (' RestController', KW), (' {', PUN)]]
BUG = [[('@Controller', FALSEC)], [('public', KW2), (' class', KW2), (' UserApi', KW), (' {', PUN)], [('  @GetMapping', SPRING), ('("/api/users")', STR)],
       [('  public', KW2), (' List<User>', KW), (' users', FN), ('() {..}', PUN)], [('}', PUN)]]
CAPS = [
    (7.41, 15.0, [('@Controller', SPRING), (' → returns a ', TXT), ('view name', STACK)]),
    (15.19, 24.0, [('@ResponseBody', SPRING), (' → value goes in the body', TXT)]),
    (24.23, 32.7, [('Source: ', TXT), ('@Controller', SPRING), (' + ', TXT), ('@ResponseBody', SPRING)]),
    (32.91, 38.5, [('@Controller', FALSEC), (' for an API → looks for a view', TXT)]),
]
SFX += [(0.2, 'pop'), (1.27, 'pop2'), (2.22, 'pop2'), (3.55, 'pop'), (5.18, 'ding'), (6.71, 'ding'), (7.2, 'whoosh'), (7.41, 'swell'),
        (10.62, 'pop'), (12.36, 'scan'), (13.74, 'found'), (15.19, 'whoosh'), (16.93, 'pop2'), (18.57, 'scan'), (21.93, 'pop'), (23.48, 'ding'),
        (24.23, 'whoosh'), (26.6, 'scan'), (29.56, 'ding'), (30.69, 'ding'), (32.91, 'whoosh'), (34.03, 'pop'), (36.54, 'buzz'), (37.94, 'buzz'),
        (38.71, 'swell'), (39.0, 'pop'), (44.03, 'pop'), (45.92, 'pop')]
BEAT = (7.41, 38.5)

def box(c, cx, cy, w, h, s, col, a, fs=32):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, a, stroke=2.5))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def down(c, x, y1, y2, col, a):
    c.drawLine(x, y1, x, y2, P(col, a, stroke=3)); c.drawLine(x, y2, x - 14, y2 - 16, P(col, a, stroke=3)); c.drawLine(x, y2, x + 14, y2 - 16, P(col, a, stroke=3))

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.95, 7.4))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        slam(c, '@Controller', W / 2, 560, 100, SPRING, eback(prog(t, 1.27, 1.6)), ho, 14)
        slam(c, '@RestController', W / 2, 720, 100, SPRING, eback(prog(t, 2.22, 2.55)), ho, 14)
        if t > 3.55: text(c, 'look almost the same…', W / 2, 850, F(INTER_B, 44), TXT, ho * eout(prog(t, 3.55, 3.8)), 'c')
        if t > 4.53:
            box(c, 300, 1020, 380, 100, 'web page', STACK, ho * eback(prog(t, 5.18, 5.45)), 40)
            box(c, 780, 1020, 380, 100, 'JSON', TRUEC, ho * eback(prog(t, 6.71, 6.95)), 40)
        c.restore()
    if t < 7.2: return

    # ================= MAIN =================
    header(c, t, 7.25, '@RestController', SPRING, 'vs @Controller', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: @Controller -> view
    aa = eout(prog(t, 7.41, 7.7)) * (1 - prog(t, 14.95, 15.2))
    if aa > 0:
        hl = (0, '', '@Controller') if t < 9.9 else (4, '    return ', '"home"')
        b = panel(c, S0, 'HomeController.java', CTRL, aa, fs=28, lh=50, hl=hl, hl_col=SPRING if t < 9.9 else STACK)
        if t > 11.28:
            down(c, W / 2, b + 30, b + 120, STACK, aa * eout(prog(t, 11.28, 11.6)))
            text(c, 'Spring looks for a view', W / 2, b + 170, F(INTER_B, 36), TXT, aa * eout(prog(t, 11.68, 11.95)), 'c')
        if t > 13.49: box(c, W / 2, b + 270, 600, 90, 'templates/home.html', STACK, aa * eback(prog(t, 13.74, 14.0)), 36)
    # B: @ResponseBody
    ba = eout(prog(t, 15.19, 15.5)) * (1 - prog(t, 23.95, 24.2))
    if ba > 0:
        b = panel(c, S0, 'UserController.java', RB, ba, fs=26, lh=48, hl=(3, '  ', '@ResponseBody') if t > 16.93 else None, hl_col=SPRING)
        if t > 18.57:
            down(c, W / 2, b + 25, b + 110, SPRING, ba * eout(prog(t, 18.57, 18.85)))
            box(c, W / 2, b + 170, 640, 90, 'HTTP response body', SPRING, ba * eback(prog(t, 20.37, 20.65)), 34)
        if t > 21.93:
            y = b + 320
            box(c, 230, y, 300, 86, 'User', POOL, ba * eout(prog(t, 22.84, 23.1)), 34)
            text(c, 'Jackson →', W / 2, y + 12, F(INTER_B, 34), TXT, ba * eout(prog(t, 21.93, 22.2)), 'c')
            box(c, 850, y, 300, 86, 'JSON', TRUEC, ba * eback(prog(t, 23.48, 23.75)), 34)
    # C: source
    ca = eout(prog(t, 24.23, 24.5)) * (1 - prog(t, 32.65, 32.9))
    if ca > 0:
        slam(c, 'saves you that step', W / 2, S0 + 60, 60, SPRING, eback(prog(t, 25.14, 25.45)), ca, 10)
        if t > 26.31:
            hl = (0, '', '@Controller') if 29.56 < t < 30.6 else ((1, '', '@ResponseBody') if t > 30.69 else None)
            b = panel(c, S0 + 150, 'RestController.java · Spring 6.2.1', SRC, ca * eout(prog(t, 26.31, 26.6)), fs=34, lh=62, start_line=48, hl=hl, hl_col=SPRING)
            if t > 31.64: slam(c, "that's all it is", W / 2, b + 140, 76, STACK, eback(prog(t, 31.64, 31.95), 2.4), ca, 14)
    # D: common bug
    da = eout(prog(t, 32.91, 33.2)) * (1 - prog(t, 38.55, 38.8))
    if da > 0:
        badge(c, 'COMMON BUG', W / 2, S0 + 10, FALSEC, eback(prog(t, 32.91, 33.25)) * da, 34)
        b = panel(c, S0 + 70, 'UserApi.java', BUG, da, fs=28, lh=50, hl=(0, '', '@Controller') if t > 34.03 else None, hl_col=FALSEC)
        if t > 35.81:
            box(c, W / 2, b + 90, 620, 90, 'looks for a view', FALSEC, da * eback(prog(t, 36.54, 36.8)), 34)
        if t > 37.6: badge(c, 'no JSON', W / 2, b + 220, FALSEC, eback(prog(t, 37.94, 38.2)) * da, 40)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 38.71, [('Rest =', SPRING, '@Controller + @ResponseBody', 39.0), ('@Controller', STACK, 'pages / views', 44.03), ('@RestController', SPRING, 'REST APIs', 45.92)],
             None, None, None, 47.58, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
