"""Spring Boot 11: Actuator (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb11/voice.mp3 (atempo 1.065).
Source: Spring Boot reference, Actuator > Endpoints (quotes in IDE-Lab/verification/sb11/docs_quotes.md)."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
DEP = [[('<dependency>', PUN)], [('  <artifactId>', PUN), ('spring-boot-starter-actuator', SPRING), ('</artifactId>', PUN)], [('</dependency>', PUN)]]
YML = [[('management', ID), (':', PUN)], [('  endpoints', ID), (':', PUN)], [('    web', ID), (':', PUN)], [('      exposure', ID), (':', PUN)],
       [('        include', ID), (': ', PUN), ('health,info,metrics', STR)]]
CAPS = [
    (6.34, 16.0, [('starter-actuator', SPRING), (' → ', TXT), ('/actuator/health', SPRING)]),
    (16.13, 22.1, [('Default: ', TXT), ('only health', SPRING), (' is exposed', TXT)]),
    (22.18, 31.9, [('exposure.include', SPRING), (' picks the rest', TXT)]),
    (31.98, 40.4, [('env · beans', FALSEC), (' leak config: ', TXT), ('secure them', STACK)]),
]
SFX += [(0.2, 'pop'), (1.5, 'pop'), (2.69, 'pop2'), (3.57, 'pop2'), (4.21, 'ding'), (5.48, 'boom'), (6.2, 'whoosh'), (6.34, 'swell'), (7.15, 'pop'),
        (9.92, 'pop'), (12.08, 'pop2'), (13.67, 'ding'), (14.46, 'pop'), (16.13, 'whoosh'), (16.84, 'scan'), (19.28, 'ding'), (22.18, 'whoosh'),
        (26.64, 'found'), (27.92, 'pop'), (28.53, 'pop'), (29.19, 'pop'), (30.07, 'pop2'), (31.98, 'whoosh'), (32.99, 'buzz'), (35.88, 'buzz'),
        (36.38, 'buzz'), (39.43, 'found'), (40.5, 'swell'), (40.8, 'pop'), (43.33, 'pop'), (45.7, 'pop')]
BEAT = (6.34, 40.4)

def box(c, cx, cy, w, h, s, col, a, fs=30):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, P(col, a, stroke=3))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.9, 6.3))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        text(c, 'ONE dependency', W / 2, 500, F(INTER_BLK, 60), TXT, ho * eout(prog(t, 1.5, 1.75)), 'c')
        for j, (s, at) in enumerate((('health checks', 2.69), ('metrics', 3.57), ('for free', 4.21))):
            badge(c, s, W / 2, 620 + j * 100, SPRING if j < 2 else POOL, eback(prog(t, at, at + .3)) * ho, 40)
        if t > 5.48: slam(c, 'Actuator', W / 2, 1060, 130, SPRING, eback(prog(t, 5.48, 5.8), 2.4), ho, 18)
        c.restore()
    if t < 6.2: return

    # ================= MAIN =================
    header(c, t, 6.25, 'Actuator', SPRING, 'production endpoints', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: add it
    aa = eout(prog(t, 6.34, 6.6)) * (1 - prog(t, 16.0, 16.25))
    if aa > 0:
        b = panel(c, S0, 'pom.xml', DEP, aa, fs=23, lh=50, hl=(1, '  <artifactId>', 'spring-boot-starter-actuator') if t > 7.15 else None, hl_col=SPRING)
        if t > 9.49: box(c, W / 2, b + 80, 400, 80, '/actuator', SPRING, aa * eback(prog(t, 9.92, 10.2)), 36)
        if t > 11.73: box(c, W / 2, b + 200, 560, 80, 'GET /actuator/health', SPRING, aa * eback(prog(t, 12.08, 12.35)), 34)
        if t > 13.3: badge(c, 'is the app UP?', W / 2, b + 310, TRUEC, eback(prog(t, 13.67, 13.95)) * aa, 38)
        if t > 14.23: text(c, 'for load balancers · monitoring tools', W / 2, b + 410, F(INTER_B, 34), MUTED, aa * eout(prog(t, 14.46, 14.7)), 'c')
    # B: default exposure
    ba = eout(prog(t, 16.13, 16.4)) * (1 - prog(t, 22.05, 22.3))
    if ba > 0:
        names = ['health', 'info', 'metrics', 'env', 'beans']
        for j, n in enumerate(names):
            k = eout(prog(t, 16.84 + j * .12, 17.1 + j * .12))
            if k <= 0: continue
            x = 140 + j * 200; on = (j == 0)
            box(c, x, S0 + 60, 180, 80, n, SPRING if on else MUTED, ba * k * (1 if on else .45), 28)
        if t > 17.17: text(c, 'exposed over HTTP by default:', W / 2, S0 + 170, F(INTER_B, 34), TXT, ba * eout(prog(t, 17.17, 17.4)), 'c')
        if t > 17.62:
            rows = [('"By default, only the health endpoint', TXT, eout(prog(t, 18.54, 18.8))), ('is exposed over HTTP and JMX."', SPRING, eout(prog(t, 20.49, 20.7)))]
            console(c, S0 + 220, 'Spring Boot docs · Endpoints', rows, ba * eout(prog(t, 17.62, 17.9)), SPRING, fs=34, lh=56)
    # C: exposure.include
    ca = eout(prog(t, 22.18, 22.45)) * (1 - prog(t, 31.85, 32.1))
    if ca > 0:
        b = panel(c, S0, 'application.yml', YML, ca, fs=30, lh=54, hl=(4, '', '        include') if t > 26.64 else None, hl_col=SPRING)
        for j, (n, at) in enumerate((('health', 27.92), ('info', 28.53), ('metrics', 29.19))):
            box(c, 220 + j * 320, b + 70, 260, 76, n, SPRING, ca * eback(prog(t, at, at + .3)), 30)
        if t > 29.9:
            box(c, W / 2, b + 190, 340, 80, 'include: "*"', STACK, ca * eback(prog(t, 30.07, 30.35)), 32)
            if t > 30.58: badge(c, 'exposes EVERYTHING', W / 2, b + 300, STACK, eback(prog(t, 31.22, 31.5)) * ca, 34)
    # D: careful
    da = eout(prog(t, 31.98, 32.25)) * (1 - prog(t, 40.4, 40.65))
    if da > 0:
        badge(c, 'CAREFUL', W / 2, S0 + 35, FALSEC, eback(prog(t, 31.98, 32.3)) * da, 36)
        rows = [('"Since Endpoints may contain sensitive', TXT, eout(prog(t, 33.49, 33.7))), ('information, you should carefully', FALSEC, eout(prog(t, 35.11, 35.3))),
                ('consider when to expose them."', TXT, eout(prog(t, 35.3, 35.5)))]
        b = console(c, S0 + 95, 'Spring Boot docs · Endpoints', rows, da * eout(prog(t, 32.66, 32.9)), FALSEC, fs=32, lh=52)
        if t > 35.88:
            box(c, 330, b + 80, 260, 80, 'env', FALSEC, da * eback(prog(t, 35.88, 36.15)), 32); box(c, 750, b + 80, 260, 80, 'beans', FALSEC, da * eback(prog(t, 36.38, 36.65)), 32)
        if t > 36.79: text(c, 'reveal your config', W / 2, b + 190, F(INTER_B, 38), TXT, da * eout(prog(t, 36.79, 37.05)), 'c')
        if t > 37.88: badge(c, 'secure them · e.g. Spring Security', W / 2, b + 290, STACK, eback(prog(t, 39.43, 39.7)) * da, 34)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 40.5, [('actuator', SPRING, 'production endpoints', 40.8), ('default', SPRING, 'only /health', 43.33), ('choose', SPRING, 'exposure.include', 45.7)],
             None, None, None, 47.59, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
