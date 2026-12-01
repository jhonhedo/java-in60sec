"""Spring Boot 01: @SpringBootApplication is 3 annotations. Old look + safe margins. Times = Om's word times in eps/sb01/voice.mp3.
Real source (Spring Boot v3.4.1 on GitHub): SpringBootApplication.java lines 55-59 carry @SpringBootConfiguration,
@EnableAutoConfiguration, @ComponentScan(...); SpringBootConfiguration.java line 47 is @Configuration."""
import math
from oldsafe import *

DUR = 28.5
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
A1 = [('@SpringBootApplication', SPRING)]
A2 = [('public', KW2), (' class', KW2), (' App', KW), (' {', PUN)]
A3 = [('  public', KW2), (' static', KW2), (' void', KW), (' main', FN), ('(String[] args) {', PUN)]
A4 = [('    SpringApplication', KW), ('.run', FN), ('(App.', PUN), ('class', KW2), (', args);', PUN)]
A5 = [('  }', PUN)]
A6 = [('}', PUN)]
SRC = [[('@SpringBootConfiguration', SPRING)], [('@EnableAutoConfiguration', SPRING)],
       [('@ComponentScan', SPRING), ('(excludeFilters = { ... })', PUN)], [('...', MUTED)],
       [('public', KW2), (' @interface', KW2), (' SpringBootApplication', KW), (' {', PUN)]]
HR = [(0.2, 0.9), (0.9, 1.2), (1.2, 1.6), (1.6, 2.1), (2.1, 2.2), (2.2, 2.3)]
for toks, r in zip((A1, A2, A3, A4), HR): type_ev(SFX, r, txt(toks))

CAPS = [
    (5.55, 11.9, [('@SpringBootConfiguration', SPRING), (' = ', TXT), ('@Configuration', SPRING)]),
    (11.94, 15.8, [('@EnableAutoConfiguration', SPRING), (': beans from your classpath', TXT)]),
    (15.84, 22.8, [('@ComponentScan', SPRING), (': this package + below', TXT)]),
]
SFX += [(2.62, 'found'), (3.99, 'pop'), (4.78, 'boom'), (5.3, 'whoosh'), (5.5, 'swell'), (6.41, 'scan'), (8.5, 'pop2'),
        (10.65, 'ding'), (11.94, 'pop2'), (14.99, 'ding'), (16.14, 'pop2'), (19.34, 'ding'), (19.89, 'whoosh'),
        (22.12, 'found'), (22.88, 'swell'), (23.11, 'pop'), (23.5, 'pop'), (23.9, 'pop')]
BEAT = (5.6, 22.7)

def card(c, y, title, desc, col, a, k, src=None):
    if a <= 0 or k <= 0: return
    c.save(); c.translate(0, 40 * (1 - k))
    rrect(c, 50, y, 1030, y + 140, 24, P(col, .10 * a * k)); rrect(c, 50, y, 1030, y + 140, 24, P(col, a * k, stroke=3))
    text(c, title, 84, y + 56, F(MONO_B, 36), col, a * k)
    text(c, desc, 84, y + 112, F(INTER_B, 32), TXT, a * k)
    c.restore()

def draw(c, t):
    background(c, t)
    # ================= HOOK (0 - 5.5) =================
    ho = 1 - eio(prog(t, 5.1, 5.55))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        bot = panel(c, 420, 'App.java', [A1, A2, A3, A4, A5, A6], ho, fs=29, lh=50, typed=HR, t=t,
                    hl=(0, '', '@SpringBootApplication') if t > 2.62 else None, hl_col=SPRING)
        if t > 3.03: text(c, 'one annotation…', W / 2, bot + 110, F(INTER_B, 48), TXT, ho * eout(prog(t, 3.03, 3.3)), 'c')
        if t > 4.78: slam(c, '= 3 annotations', W / 2, bot + 290, 110, SPRING, eback(prog(t, 4.78, 5.05), 2.4), ho, 20)
        c.restore()
    if t < 5.5: return

    # ================= MAIN =================
    header(c, t, 5.5, '@SpringBootApplication', SPRING, None, dy=HDY, tag=TAG, tag_col=SPRING)
    hl = None
    if 8.5 < t < 11.9: hl = (0, '', '@SpringBootConfiguration')
    elif 11.94 < t < 15.8: hl = (1, '', '@EnableAutoConfiguration')
    elif 16.14 < t < 22.8: hl = (2, '', '@ComponentScan')
    bot = panel(c, S0, 'SpringBootApplication.java · Spring Boot 3.4.1', SRC, eout(prog(t, 5.55, 5.9)), fs=28, lh=48, start_line=55,
                hl=hl, hl_col=SPRING)
    y = bot + 30
    ka = 1 - prog(t, 19.7, 20.0)
    card(c, y, '1  @SpringBootConfiguration', '= @Configuration (line 47 of its source)', SPRING, ka, eout(prog(t, 8.5, 8.8)) if t < 10.6 else 1)
    card(c, y + 160, '2  @EnableAutoConfiguration', 'sets up beans from your classpath', SPRING, ka, eout(prog(t, 11.94, 12.25)))
    card(c, y + 320, '3  @ComponentScan', 'finds @Component, @Service, … in this package + below', SPRING, ka, eout(prog(t, 16.14, 16.45)))
    # package tree
    if t > 19.89:
        ta = eout(prog(t, 19.95, 20.3)) * (1 - prog(t, 22.7, 22.9))
        rows = [('com.example', TXT, 0, None), ('App.java   @SpringBootApplication', SPRING, 1, None), ('web/', TXT, 1, '✓ scanned'),
                ('service/', TXT, 1, '✓ scanned'), ('com.other/', MUTED, 0, '✗ not scanned')]
        for i, (s, col, ind, note) in enumerate(rows):
            yy = y + 50 + i * 76
            text(c, ('  ' if ind else '') + s, 90 + ind * 50, yy, F(MONO_B, 32), col, ta)
            if note: text(c, note, 1000, yy, F(INTER_B, 30), TRUEC if note.startswith('✓') else FALSEC, ta * eout(prog(t, 20.5 + i * .2, 20.8 + i * .2)), 'r')
        if t > 22.12: badge(c, 'main class → root package', W / 2, y + 470, SPRING, eback(prog(t, 22.12, 22.4)) * ta, 30)

    end_card(c, t, 22.88, [('1', SPRING, '@SpringBootConfiguration', 23.11), ('2', SPRING, '@EnableAutoConfiguration', 23.5), ('3', SPRING, '@ComponentScan', 23.9)],
             None, None, None, 24.8, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
