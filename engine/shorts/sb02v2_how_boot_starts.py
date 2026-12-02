"""Spring Boot 02 (v2, up to 50 s): How Spring Boot actually starts. Old look + safe margins, no running code.
Times = Om's word times in eps/sb02v2/voice.mp3 (aligned chunk by chunk).
Real source: SpringApplication.run(String...) in Spring Boot v3.4.1 (GitHub), lines 313-332:
prepareEnvironment, printBanner, createApplicationContext, prepareContext, refreshContext, callRunners, listeners.ready.
callRunners runs before listeners.ready (ApplicationReadyEvent), so slow runners delay readiness.
Embedded Tomcat is created and started during refreshContext (ServletWebServerApplicationContext); default port 8080."""
import math
from oldsafe import *

DUR = 52.5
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
HL = {0: ('environment = ', 'prepareEnvironment'), 1: ('printedBanner = ', 'printBanner'), 2: ('context = ', 'createApplicationContext'),
      4: ('', 'refreshContext'), 5: ('', 'callRunners'), 6: ('listeners', '.ready')}

# step: (number, title, t0, t1, src lines in order [(line, t)], items [(text, t)])
STEPS = [
    (1, 'Prepare the environment', 7.12, 16.2, [(0, 7.12)],
     [('application.properties', 10.19), ('environment variables', 11.45), ('command-line arguments', 12.87), ('active profiles', 14.86)]),
    (2, 'Banner + ApplicationContext', 16.26, 22.5, [(1, 17.29), (2, 18.26)],
     [('prints the banner', 17.67), ('creates the ApplicationContext', 18.79), ('= the container for every bean', 20.39)]),
    (3, 'refresh(): the big one', 22.57, 34.7, [(4, 24.39)],
     [('scan @Component classes', 25.68), ('auto-configuration from your classpath', 27.43), ('create every singleton bean', 30.15), ('start embedded Tomcat :8080', 31.57)]),
    (4, 'Runners → ready', 34.84, 39.6, [(5, 35.84), (6, 38.07)],
     [('call CommandLineRunner / ApplicationRunner', 36.28), ('fire ApplicationReadyEvent', 37.68)]),
]

CAPS = [
    (7.1, 16.2, [('1 · ', MUTED), ('Environment', SPRING), (' + profiles', TXT)]),
    (16.26, 22.5, [('2 · ', MUTED), ('ApplicationContext', SPRING), (' created', TXT)]),
    (22.57, 34.7, [('3 · ', MUTED), ('refresh', SPRING), (': beans + Tomcat', TXT)]),
    (34.84, 39.6, [('4 · ', MUTED), ('Runners', SPRING), (' → ready', TXT)]),
    (39.77, 44.0, [('Trap: ', FALSEC), ('slow runner = app not ready', TXT)]),
]
SFX += [(2.07, 'found'), (3.8, 'pop'), (5.68, 'boom'), (6.7, 'whoosh'), (7.1, 'swell'), (16.26, 'whoosh'), (22.57, 'whoosh'),
        (24.39, 'boom'), (33.39, 'ding'), (34.84, 'whoosh'), (38.8, 'found'), (39.77, 'buzz'), (44.15, 'swell'),
        (45.19, 'pop'), (46.04, 'pop'), (46.78, 'pop'), (47.52, 'pop')]
for st in STEPS:
    SFX += [(t_, 'pop2') for _, t_ in st[5]]
BEAT = (7.1, 43.9)

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 7.0) =================
    ho = 1 - eio(prog(t, 6.65, 7.1))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        bot = panel(c, 420, 'App.java', APP, ho, fs=28, lh=50, hl=(3, '    SpringApplication', '.run') if t > 2.07 else None, hl_col=SPRING)
        if t > 3.8: text(c, 'one line starts everything', W / 2, bot + 100, F(INTER_B, 44), TXT, ho * eout(prog(t, 3.8, 4.1)), 'c')
        if t > 5.45:
            slam(c, 'What actually', W / 2, bot + 260, 96, SPRING, eback(prog(t, 5.68, 5.95), 2.4), ho, 16)
            slam(c, 'happens?', W / 2, bot + 370, 96, SPRING, eback(prog(t, 5.92, 6.2), 2.4), ho, 16)
        c.restore()
    if t < 7.0: return

    # ================= MAIN =================
    header(c, t, 7.05, 'SpringApplication.run()', SPRING, None, dy=HDY, tag=TAG, tag_col=SPRING)
    cur = None
    for i, st in enumerate(STEPS):
        if st[2] <= t < st[3]: cur = i
    hl = None
    if cur is not None:
        lines = [l for l, lt in STEPS[cur][4] if t >= lt]
        if lines: li = lines[-1]; hl = (li, HL[li][0], HL[li][1])
    pa = eout(prog(t, 7.05, 7.4)) * (1 - prog(t, 44.0, 44.2))
    bot = panel(c, S0, 'SpringApplication.java · Boot 3.4.1', SRC, pa, fs=24, lh=40, numbers=NUMS, hl=hl, hl_col=SPRING)
    # progress dots
    y0 = bot + 40
    for i in range(4):
        x = W / 2 - 150 + i * 100
        done = cur is not None and i < cur or t > 39.6
        on = cur == i
        c.drawCircle(x, y0, 18 if on else 12, P(SPRING if (on or done) else '#33416A', pa))
        text(c, str(i + 1), x, y0 + 8, F(INTER_BLK, 20 if on else 14), INK if (on or done) else MUTED, pa, 'c')
        if i < 3: c.drawLine(x + 22, y0, x + 78, y0, P(SPRING if done else '#33416A', pa, stroke=3))
    # active step card
    for i, (n, title, t0, t1, _, items) in enumerate(STEPS):
        if not (t0 - .05 <= t < t1 + .05): continue
        a = eout(prog(t, t0, t0 + .3)) * (1 - prog(t, t1 - .2, t1))
        top = y0 + 50
        h = 120 + 78 * len(items)
        rrect(c, 50, top, 1030, top + h, 26, P(SPRING, .08 * a)); rrect(c, 50, top, 1030, top + h, 26, P(SPRING, a, stroke=3))
        text(c, f'STEP {n}', 84, top + 48, F(MONO_B, 26), SPRING, a)
        text(c, title, 84, top + 96, F(INTER_BLK, 44), TXT, a)
        for j, (s, at) in enumerate(items):
            k = eout(prog(t, at, at + .3))
            if k <= 0: continue
            yy = top + 160 + j * 78
            c.drawCircle(104, yy - 12, 9, P(SPRING, a * k))
            text(c, s, 130, yy, F(INTER_B, 34), TXT, a * k)
            if n == 3 and j == 3 and t > 33.39:
                badge(c, ':8080', 900, yy - 12, TRUEC, eback(prog(t, 33.39, 33.7)) * a, 26)
    # trap
    if 39.6 < t < 44.2:
        ta = eout(prog(t, 39.77, 40.1)) * (1 - prog(t, 43.9, 44.15))
        top = y0 + 50
        rrect(c, 50, top, 1030, top + 420, 26, P('#1C0A0E', .95 * ta)); rrect(c, 50, top, 1030, top + 420, 26, P(FALSEC, ta, stroke=3))
        text(c, 'COMMON TRAP', 84, top + 52, F(MONO_B, 28), FALSEC, ta)
        text(c, 'Heavy work inside a runner', 84, top + 112, F(INTER_BLK, 44), TXT, ta * eout(prog(t, 40.75, 41.0)))
        panel(c, top + 150, 'StartupRunner.java', [[('public', KW2), (' void', KW), (' run', FN), ('(String... args) {', PUN)],
                                                  [('  loadHugeCache', FN), ('();', PUN), ('   // 30 s', MUTED)], [('}', PUN)]], ta * eout(prog(t, 41.33, 41.6)), fs=26, lh=44)
        if t > 42.15: text(c, '→ app is not ready until it finishes', W / 2, top + 400, F(INTER_B, 32), FALSEC, ta * eout(prog(t, 42.15, 42.4)), 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 44.15, [('1', SPRING, 'environment', 44.5), ('2', SPRING, 'context', 46.04), ('3', SPRING, 'refresh: beans + Tomcat', 46.78), ('4', SPRING, 'runners → ready', 47.52)],
             None, None, None, 48.23, follow_y=1400, top_y=420)

frame = make_frame(draw, DUR)
