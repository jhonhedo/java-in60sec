"""Spring Boot 03: @Component vs @Bean (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb03/voice.mp3.
Real source (Spring Framework v6.2.1 on GitHub): Component.java line 66 '@Target(ElementType.TYPE)';
Bean.java line 215 '@Target({ElementType.METHOD, ElementType.ANNOTATION_TYPE})'."""
import math
from oldsafe import *

DUR = 48.7
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
COMP = [[('@Component', SPRING)], [('public', KW2), (' class', KW2), (' OrderService', KW), (' {', PUN)], [('  ...', MUTED)], [('}', PUN)]]
BEAN = [[('@Configuration', SPRING)], [('public', KW2), (' class', KW2), (' AppConfig', KW), (' {', PUN)], [('  @Bean', SPRING)],
        [('  public', KW2), (' ObjectMapper', KW), (' objectMapper', FN), ('() {', PUN)], [('    return', KW2), (' new', KW2), (' ObjectMapper', KW), ('();', PUN)],
        [('  }', PUN)], [('}', PUN)]]
CAPS = [
    (6.3, 16.5, [('@Component', SPRING), (': on your class, found by scanning', TXT)]),
    (16.56, 24.7, [('@Bean', SPRING), (': on a method, you create the object', TXT)]),
    (24.77, 32.5, [('@Bean', SPRING), (' for code you can\'t annotate', TXT)]),
    (32.6, 37.05, [('Component', SPRING), (' → TYPE · ', TXT), ('Bean', SPRING), (' → METHOD', TXT)]),
]
SFX += [(0.2, 'pop'), (1.47, 'pop2'), (2.52, 'pop2'), (3.32, 'pop'), (4.63, 'boom'), (5.9, 'whoosh'), (6.3, 'swell'), (8.52, 'scan'),
        (11.02, 'ding'), (12.36, 'pop'), (13.19, 'pop'), (14.29, 'pop'), (15.45, 'found'), (16.56, 'whoosh'), (19.02, 'pop2'),
        (20.66, 'pop'), (22.95, 'ding'), (24.77, 'whoosh'), (26.41, 'pop'), (27.63, 'pop'), (28.91, 'pop'), (31.28, 'pop'),
        (32.6, 'swell'), (34.71, 'ding'), (36.39, 'ding'), (37.1, 'swell'), (38.3, 'pop'), (41.4, 'pop')]
BEAT = (6.3, 36.9)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.1) =================
    ho = 1 - eio(prog(t, 5.85, 6.3))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        slam(c, '@Component', W / 2, 600, 120, SPRING, eback(prog(t, 1.47, 1.8)), ho, 14)
        text(c, 'vs', W / 2, 720, F(INTER_BLK, 60), MUTED, ho * eout(prog(t, 2.16, 2.4)), 'c')
        slam(c, '@Bean', W / 2, 860, 120, SPRING, eback(prog(t, 2.52, 2.85)), ho, 14)
        if t > 3.32: text(c, 'both create beans…', W / 2, 1010, F(INTER_B, 46), TXT, ho * eout(prog(t, 3.32, 3.6)), 'c')
        if t > 4.63: slam(c, 'when to use which?', W / 2, 1170, 80, STACK, eback(prog(t, 4.63, 4.9), 2.4), ho, 16)
        c.restore()
    if t < 6.1: return

    # ================= MAIN =================
    header(c, t, 6.15, '@Component', SPRING, 'vs @Bean', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: @Component
    aa = eout(prog(t, 6.3, 6.6)) * (1 - prog(t, 16.3, 16.55))
    if aa > 0:
        bot = panel(c, S0, 'OrderService.java', COMP, aa, fs=30, lh=52, hl=(0, '', '@Component') if t > 6.45 else None, hl_col=SPRING)
        y = bot + 60
        steps = [('component scan finds it', 8.52), ('at startup', 9.95), ('creates ONE instance (singleton)', 11.02)]
        for j, (s, at) in enumerate(steps):
            k = eout(prog(t, at, at + .3))
            if k > 0: text(c, ('→ ' if j else '') + s, 90, y + j * 60, F(INTER_B, 36), TXT, aa * k)
        for j, (s, at) in enumerate((('@Service', 12.36), ('@Repository', 13.19), ('@Controller', 14.29))):
            badge(c, s, 220 + j * 320, y + 260, SPRING, eback(prog(t, at, at + .3)) * aa, 30, font=F(MONO_B, 30))
        if t > 15.45: text(c, '= all @Component under the hood', W / 2, y + 360, F(INTER_BLK, 38), SPRING, aa * eout(prog(t, 15.45, 15.7)), 'c')
    # B: @Bean
    ba = eout(prog(t, 16.56, 16.85)) * (1 - prog(t, 24.6, 24.85))
    if ba > 0:
        hl = None
        if 16.8 < t < 18.9: hl = (2, '  ', '@Bean')
        elif 19.02 < t < 20.5: hl = (0, '', '@Configuration')
        elif 20.66 < t < 22.9: hl = (4, '    return ', 'new ObjectMapper()')
        elif t > 22.95: hl = (4, '    ', 'return')
        bot = panel(c, S0, 'AppConfig.java', BEAN, ba, fs=29, lh=50, hl=hl, hl_col=SPRING)
        if t > 20.66: text(c, 'you write the creation code', W / 2, bot + 70, F(INTER_B, 36), TXT, ba * eout(prog(t, 20.66, 20.9)), 'c')
        if t > 22.95: badge(c, 'Spring registers what you return', W / 2, bot + 160, SPRING, eback(prog(t, 22.95, 23.25)) * ba, 32)
    # C: when to use @Bean
    ca = eout(prog(t, 24.77, 25.05)) * (1 - prog(t, 32.4, 32.65))
    if ca > 0:
        slam(c, 'Use @Bean when…', W / 2, S0 + 80, 70, SPRING, eback(prog(t, 24.9, 25.2)), ca, 10)
        items = [("you can't annotate the class", 26.41), ('e.g. ObjectMapper (Jackson)', 27.63), ('e.g. a third-party client', 28.91), ('creation needs custom logic', 31.28)]
        for j, (s, at) in enumerate(items):
            k = eback(prog(t, at, at + .3))
            if k <= 0: continue
            y = S0 + 220 + j * 150
            c.save(); c.translate(W / 2, y); c.scale(k, k)
            rrect(c, -440, -56, 440, 56, 24, P(SPRING, .10 * ca)); rrect(c, -440, -56, 440, 56, 24, P(SPRING, ca, stroke=2.5))
            text(c, s, 0, 14, F(INTER_B, 38), TXT, ca, 'c'); c.restore()
    # D: real source
    da = eout(prog(t, 32.6, 32.9)) * (1 - prog(t, 36.95, 37.2))
    if da > 0:
        b1 = panel(c, S0, 'Component.java · Spring 6.2.1', [[('@Target', SPRING), ('(ElementType.', PUN), ('TYPE', KW), (')', PUN)]], da, fs=30, lh=56, start_line=66,
                   hl=(0, '@Target(ElementType.', 'TYPE') if t > 34.71 else None, hl_col=SPRING)
        if t > 34.71: slam(c, 'TYPE → on a class', W / 2, b1 + 90, 58, SPRING, eback(prog(t, 34.71, 35.0)), da, 10)
        b2 = panel(c, b1 + 180, 'Bean.java · Spring 6.2.1', [[('@Target', SPRING), ('({ElementType.', PUN), ('METHOD', KW), (', ElementType.ANNOTATION_TYPE})', PUN)]], da, fs=24, lh=56, start_line=215,
                   hl=(0, '@Target({ElementType.', 'METHOD') if t > 36.39 else None, hl_col=SPRING)
        if t > 36.39: slam(c, 'METHOD → on a method', W / 2, b2 + 90, 58, SPRING, eback(prog(t, 36.39, 36.65)), da, 10)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 37.1, [('@Component', SPRING, 'your class · auto-detected', 38.3), ('@Bean', SPRING, "method · code you don't own", 41.4)],
             None, None, None, 44.6, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
