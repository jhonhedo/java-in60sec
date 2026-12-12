"""Spring Boot 10: @ConfigurationProperties vs @Value (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb10/voice.mp3 (atempo 1.064).
Source: Spring Boot reference, Externalized Configuration, "@ConfigurationProperties vs. @Value" (IDE-Lab/verification/sb10/docs_quotes.md)."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
VAL = [[('@Value', STACK), ('("${', PUN), ('app.mail.host', ID), ('}") ', PUN), ('String', KW), (' host;', ID)],
       [('@Value', STACK), ('("${', PUN), ('app.mail.port', ID), ('}") ', PUN), ('int', KW), (' port;', ID)],
       [('@Value', STACK), ('("${', PUN), ('app.mail.from', ID), ('}") ', PUN), ('String', KW), (' from;', ID)]]
PROPS = [[('app.mail.host', ID), ('=', PUN), ('smtp.example.com', STR)], [('app.mail.port', ID), ('=', PUN), ('587', NUM)], [('app.mail.from', ID), ('=', PUN), ('hi@example.com', STR)]]
CP = [[('@ConfigurationProperties', SPRING), ('(prefix = ', PUN), ('"app.mail"', STR), (')', PUN)], [('public', KW2), (' record', KW2), (' MailProps', KW), ('(', PUN)],
      [('  String', KW), (' host, ', ID), ('int', KW), (' port, ', ID), ('String', KW), (' from', ID), (') {}', PUN)]]
CAPS = [
    (6.57, 15.2, [('@Value', STACK), (': one key at a time', TXT)]),
    (15.3, 24.9, [('@ConfigurationProperties', SPRING), (': whole prefix', TXT)]),
    (25.03, 34.9, [('Spring Boot docs: ', TXT), ('the comparison', SPRING)]),
    (35.06, 40.7, [('Own components? ', TXT), ('@ConfigurationProperties', SPRING)]),
]
SFX += [(0.2, 'pop'), (1.28, 'pop2'), (2.32, 'pop2'), (3.79, 'pop'), (5.28, 'boom'), (6.4, 'whoosh'), (6.57, 'swell'), (7.26, 'pop'), (8.88, 'pop'),
        (11.93, 'buzz'), (13.81, 'buzz'), (15.3, 'whoosh'), (16.61, 'pop'), (17.42, 'pop2'), (20.3, 'pop'), (22.53, 'ding'), (22.97, 'ding'), (24.09, 'ding'),
        (25.03, 'whoosh'), (26.68, 'pop'), (28.8, 'ding'), (29.83, 'buzz'), (30.56, 'pop'), (31.59, 'ding'), (32.3, 'buzz'), (32.8, 'pop'), (33.95, 'ding'),
        (35.06, 'whoosh'), (36.08, 'scan'), (39.18, 'found'), (40.86, 'swell'), (41.1, 'pop'), (44.49, 'pop')]
BEAT = (6.57, 40.7)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.1, 6.55))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        slam(c, '@Value', W / 2, 540, 120, STACK, eback(prog(t, 1.28, 1.6)), ho, 14)
        text(c, 'or', W / 2, 650, F(INTER_BLK, 50), MUTED, ho * eout(prog(t, 1.97, 2.2)), 'c')
        slam(c, '@ConfigurationProperties', W / 2, 770, 74, SPRING, eback(prog(t, 2.32, 2.65)), ho, 14)
        if t > 3.79: text(c, 'both read your config', W / 2, 920, F(INTER_B, 44), TXT, ho * eout(prog(t, 3.79, 4.05)), 'c')
        if t > 5.28: slam(c, 'only ONE scales', W / 2, 1080, 96, POOL, eback(prog(t, 5.28, 5.6), 2.4), ho, 16)
        c.restore()
    if t < 6.4: return

    # ================= MAIN =================
    header(c, t, 6.45, '@Value', STACK, 'vs @ConfigurationProperties', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: @Value
    aa = eout(prog(t, 6.57, 6.85)) * (1 - prog(t, 15.15, 15.4))
    if aa > 0:
        rows = [VAL[0]] + ([VAL[1]] if t > 11.93 else []) + ([VAL[2]] if t > 12.5 else [])
        b = panel(c, S0, 'MailService.java', rows, aa, fs=24, lh=52, hl=(0, '@Value("${', 'app.mail.host') if 9.95 < t < 11.9 else None, hl_col=STACK)
        if t > 11.93: badge(c, '10 keys = 10 annotations', W / 2, b + 70, FALSEC, eback(prog(t, 11.93, 12.2)) * aa, 36)
        if t > 13.81: badge(c, 'spread across your classes', W / 2, b + 180, FALSEC, eback(prog(t, 13.81, 14.1)) * aa, 36)
    # B: @ConfigurationProperties
    ba = eout(prog(t, 15.3, 15.55)) * (1 - prog(t, 24.85, 25.1))
    if ba > 0:
        b = panel(c, S0, 'application.properties', PROPS, ba, fs=26, lh=50)
        hl = (0, '@ConfigurationProperties(prefix = ', '"app.mail"') if 17.3 < t < 20.2 else ((2, '', '  String host, int port, String from') if 20.3 < t < 22.4 else None)
        b = panel(c, b + 40, 'MailProps.java', CP, ba * eout(prog(t, 16.61, 16.9)), fs=23, lh=50, hl=hl, hl_col=SPRING)
        for j, (s, at) in enumerate((('typed', 22.53), ('grouped', 22.97), ('+ validation', 24.09))):
            badge(c, s, 200 + j * 340, b + 70, SPRING, eback(prog(t, at, at + .3)) * ba, 34)
    # C: docs table
    ca = eout(prog(t, 25.03, 25.3)) * (1 - prog(t, 34.85, 35.1))
    if ca > 0:
        y = S0
        text(c, 'Spring Boot docs · @ConfigurationProperties vs. @Value', W / 2, y + 20, F(INTER_B, 28), MUTED, ca, 'c')
        text(c, '@ConfigurationProperties', 640, y + 90, F(MONO_B, 22), SPRING, ca, 'c'); text(c, '@Value', 930, y + 90, F(MONO_B, 26), STACK, ca, 'c')
        rows = [('Relaxed binding', 'Yes', 'Limited', 26.68, 28.8, 29.83, TRUEC, STACK), ('Meta-data support', 'Yes', 'No', 30.56, 31.59, 32.3, TRUEC, FALSEC),
                ('SpEL evaluation', 'No', 'Yes', 32.8, 32.95, 33.95, FALSEC, TRUEC)]
        for j, (lab, v1, v2, a0, a1, a2, c1, c2) in enumerate(rows):
            ry = y + 180 + j * 130
            k = eout(prog(t, a0, a0 + .3))
            if k <= 0: continue
            rrect(c, 60, ry - 50, 1020, ry + 50, 18, P(SPRING, .06 * ca * k)); rrect(c, 60, ry - 50, 1020, ry + 50, 18, P(SPRING, .5 * ca * k, stroke=2))
            text(c, lab, 90, ry + 12, F(INTER_B, 34), TXT, ca * k)
            text(c, v1, 640, ry + 14, F(INTER_BLK, 40), c1, ca * eback(prog(t, a1, a1 + .3)), 'c')
            text(c, v2, 930, ry + 14, F(INTER_BLK, 40), c2, ca * eback(prog(t, a2, a2 + .3)), 'c')
    # D: recommendation
    da = eout(prog(t, 35.06, 35.3)) * (1 - prog(t, 40.75, 41.0))
    if da > 0:
        rows = [('"If you define a set of configuration', TXT, eout(prog(t, 35.38, 35.6))), ('keys for your own components,', TXT, eout(prog(t, 36.08, 36.3))),
                ('we recommend you group them in a', TXT, eout(prog(t, 37.2, 37.4))), ('POJO annotated with', TXT, eout(prog(t, 38.46, 38.7))),
                ('@ConfigurationProperties."', SPRING, eout(prog(t, 39.18, 39.4)))]
        console(c, S0, 'Spring Boot docs · recommendation', rows, da, SPRING, fs=34, lh=56)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 40.86, [('@Value', STACK, 'one key · SpEL', 41.1), ('group', SPRING, '@ConfigurationProperties', 44.49)], None, None, None, 47.46, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
