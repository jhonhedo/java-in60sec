"""Spring Boot 02: How Spring Boot actually starts. Old look + safe margins, no running code.
Times = Om's word times in eps/sb02/voice.mp3.
Real source: SpringApplication.run(String...) in Spring Boot v3.4.1 (GitHub), lines 313-332:
prepareEnvironment, printBanner, createApplicationContext, prepareContext, refreshContext, callRunners, listeners.ready.
Embedded Tomcat is created and started during refreshContext (ServletWebServerApplicationContext)."""
import math
from oldsafe import *

DUR = 34.5
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
APP = [[('@SpringBootApplication', SPRING)], [('public', KW2), (' class', KW2), (' App', KW), (' {', PUN)],
       [('  public', KW2), (' static', KW2), (' void', KW), (' main', FN), ('(String[] args) {', PUN)],
       [('    SpringApplication', KW), ('.run', FN), ('(App.', PUN), ('class', KW2), (', args);', PUN)], [('  }', PUN)], [('}', PUN)]]
SRC = [[('environment ', ID), ('=', OP), (' prepareEnvironment', FN), ('(...);', PUN)],
       [('printedBanner ', ID), ('=', OP), (' printBanner', FN), ('(environment);', PUN)],
       [('context ', ID), ('=', OP), (' createApplicationContext', FN), ('();', PUN)],
       [('prepareContext', FN), ('(...);', PUN)],
       [('refreshContext', FN), ('(context);', PUN)],
       [('callRunners', FN), ('(context, applicationArguments);', PUN)],
       [('listeners', ID), ('.ready', FN), ('(context, ...);', PUN)]]
NUMS = [313, 314, 315, 317, 318, 325, 332]

CAPS = [
    (6.9, 10.9, [('1 · ', MUTED), ('Environment', SPRING), (': properties + profiles', TXT)]),
    (11.0, 14.4, [('2 · ', MUTED), ('Banner', SPRING), (' + ', TXT), ('ApplicationContext', SPRING)]),
    (14.45, 22.85, [('3 · ', MUTED), ('refresh', SPRING), (': scan, auto-config, beans, Tomcat', TXT)]),
    (22.9, 26.1, [('4 · ', MUTED), ('Runners', SPRING), (' → app ready', TXT)]),
]
SFX += [(2.08, 'found'), (3.79, 'pop'), (5.84, 'boom'), (6.5, 'whoosh'), (6.9, 'swell'), (8.21, 'pop2'), (11.64, 'pop'),
        (13.07, 'pop2'), (15.91, 'boom'), (16.92, 'pop'), (18.64, 'pop'), (19.71, 'pop'), (21.27, 'ding'), (24.13, 'pop2'),
        (25.51, 'found'), (26.21, 'swell'), (27.28, 'pop'), (28.13, 'pop'), (28.87, 'pop'), (29.64, 'pop')]
BEAT = (6.9, 26.0)

STEPS = [  # (title, sub, t0, src_line)
    ('1  Environment', 'application.properties · active profiles', 6.94, 0),
    ('2  Banner + ApplicationContext', 'the container that will hold your beans', 11.1, 2),
    ('3  refresh()', None, 14.45, 4),
    ('4  Runners → ready', 'CommandLineRunner / ApplicationRunner', 22.9, 5),
]
REFRESH = [('scan @Component', 16.92), ('auto-configuration', 18.64), ('create every bean', 19.71), ('start embedded Tomcat', 21.27)]

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 6.8) =================
    ho = 1 - eio(prog(t, 6.45, 6.9))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        bot = panel(c, 420, 'App.java', APP, ho, fs=28, lh=50, hl=(3, '    SpringApplication', '.run') if t > 2.08 else None, hl_col=SPRING)
        if t > 3.79: text(c, 'one line starts everything', W / 2, bot + 100, F(INTER_B, 44), TXT, ho * eout(prog(t, 3.79, 4.1)), 'c')
        if t > 5.84:
            slam(c, 'What actually', W / 2, bot + 260, 96, SPRING, eback(prog(t, 5.84, 6.1), 2.4), ho, 16)
            slam(c, 'happens?', W / 2, bot + 370, 96, SPRING, eback(prog(t, 6.0, 6.25), 2.4), ho, 16)
        c.restore()
    if t < 6.85: return

    # ================= MAIN =================
    header(c, t, 6.9, 'SpringApplication.run()', SPRING, None, dy=HDY, tag=TAG, tag_col=SPRING)
    cur = None
    for i, s in enumerate(STEPS):
        if t >= s[2]: cur = i
    src_hl = None
    if cur is not None and t < 26.1:
        li = STEPS[cur][3]
        if cur == 1 and t < 12.9: li = 1
        if cur == 3 and t > 25.3: li = 6
        name = ''.join(x for x, _ in SRC[li])
        pre = name.split('=')[0] + '= ' if '=' in name and not name.startswith('listeners') else ''
        word = [x for x, col in SRC[li] if col == FN][0]
        src_hl = (li, pre if pre else ('listeners' if li == 6 else ''), word.strip())
    bot = panel(c, S0, 'SpringApplication.java · Boot 3.4.1', SRC, eout(prog(t, 6.9, 7.2)), fs=24, lh=40, numbers=NUMS,
                hl=src_hl, hl_col=SPRING)
    y = bot + 30
    sa = 1 - prog(t, 26.0, 26.25)
    for i, (title, sub, t0, _) in enumerate(STEPS):
        if t < t0: continue
        k = eout(prog(t, t0, t0 + .3)) * sa
        active = (cur == i)
        h = 130 if i != 2 else 250
        col = SPRING if active else MUTED
        rrect(c, 50, y, 1030, y + h - 14, 22, P(SPRING, (.12 if active else .03) * k)); rrect(c, 50, y, 1030, y + h - 14, 22, P(col, k, stroke=3 if active else 1.5))
        text(c, title, 84, y + 50, F(INTER_BLK, 38), TXT if active else MUTED, k)
        if sub: text(c, sub, 84, y + 98, F(INTER_SB, 28), MUTED, k)
        if i == 2:
            for j, (s, at) in enumerate(REFRESH):
                kk = eback(prog(t, at, at + .3))
                if kk <= 0: continue
                bx = 84 + (j % 2) * 470; by = y + 112 + (j // 2) * 64
                c.save(); c.translate(bx, by); c.scale(kk, kk)
                rrect(c, 0, -26, 440, 26, 14, P(SPRING, .16 * k)); rrect(c, 0, -26, 440, 26, 14, P(SPRING, k, stroke=2))
                text(c, ('✓ ' if t > at + .3 else '') + s, 20, 10, F(INTER_B, 28), TXT, k); c.restore()
        y += h
        if i == 3 and t > 25.51:
            badge(c, 'Started App  ✓  ready', 760, y - 80, TRUEC, eback(prog(t, 25.51, 25.8)) * sa, 26)

    end_card(c, t, 26.21, [('1', SPRING, 'environment', 27.28), ('2', SPRING, 'context', 28.13), ('3', SPRING, 'refresh: beans + Tomcat', 28.87), ('4', SPRING, 'runners → ready', 29.64)],
             None, None, None, 30.42, follow_y=1400, top_y=420)

frame = make_frame(draw, DUR)
