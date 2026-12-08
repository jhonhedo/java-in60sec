"""Spring Boot 06: application.properties vs application.yml + profiles (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb06/voice.mp3 (voice sped up 8% with atempo to fit 50 s).
Source: Spring Boot reference docs, Externalized Configuration (quotes in IDE-Lab/verification/sb06/docs_quotes.md)."""
import math
from oldsafe import *

DUR = 50.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
PROPS = [[('server.port', ID), ('=', PUN), ('8080', NUM)]]
YML = [[('server', ID), (':', PUN)], [('  port', ID), (': ', PUN), ('8080', NUM)]]
ACTIVE = [[('spring.profiles.active', ID), ('=', PUN), ('prod', STR)]]
CAPS = [
    (8.56, 19.5, [('properties', POOL), (' = flat · ', TXT), ('yml', STACK), (' = nested', TXT)]),
    (19.67, 27.2, [('Both in one place? ', TXT), ('.properties', POOL), (' wins', TXT)]),
    (27.46, 39.5, [('application-', TXT), ('{profile}', SPRING), (' overrides the default', TXT)]),
]
SFX += [(0.2, 'pop'), (2.06, 'pop2'), (3.85, 'pop2'), (4.67, 'pop'), (7.03, 'boom'), (8.3, 'whoosh'), (8.56, 'swell'), (9.27, 'pop'), (12.48, 'pop'),
        (13.11, 'pop'), (15.86, 'scan'), (18.17, 'buzz'), (19.67, 'whoosh'), (21.07, 'scan'), (24.31, 'ding'), (25.37, 'boom'), (27.46, 'whoosh'),
        (28.67, 'pop'), (29.58, 'pop'), (30.97, 'pop'), (31.54, 'pop2'), (34.65, 'scan'), (35.8, 'found'), (38.07, 'ding'), (39.71, 'swell'),
        (40.0, 'pop'), (42.5, 'pop'), (44.18, 'pop')]
BEAT = (8.56, 39.5)

def box(c, cx, cy, w, h, s, col, a, fs=30):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, a, stroke=2.5))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 8.05, 8.5))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        box(c, W / 2, 520, 760, 110, 'application.properties', POOL, ho * eback(prog(t, 1.34, 1.65)), 46)
        text(c, 'or', W / 2, 650, F(INTER_BLK, 54), MUTED, ho * eout(prog(t, 2.75, 2.95)), 'c')
        box(c, W / 2, 770, 760, 110, 'application.yml', STACK, ho * eback(prog(t, 3.1, 3.4)), 46)
        if t > 4.67: text(c, 'same settings, different format', W / 2, 930, F(INTER_B, 42), TXT, ho * eout(prog(t, 4.67, 4.95)), 'c')
        if t > 6.68: slam(c, 'one rule most people miss', W / 2, 1100, 66, SPRING, eback(prog(t, 7.03, 7.35), 2.4), ho, 14)
        c.restore()
    if t < 8.3: return

    # ================= MAIN =================
    header(c, t, 8.35, 'properties', POOL, 'vs yml + profiles', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: formats
    aa = eout(prog(t, 8.56, 8.85)) * (1 - prog(t, 19.45, 19.7))
    if aa > 0:
        b = panel(c, S0, 'application.properties', PROPS, aa, fs=36, lh=64, hl=(0, '', 'server.port') if 9.84 < t < 12.3 else None, hl_col=POOL)
        if t > 9.27: badge(c, 'flat', 900, S0 + 18, POOL, eback(prog(t, 9.27, 9.55)) * aa, 30)
        if t > 12.48:
            b2 = panel(c, b + 50, 'application.yml', YML, aa * eout(prog(t, 12.48, 12.75)), fs=36, lh=64, hl=(1, '', '  port') if t > 15.86 else None, hl_col=STACK)
            if t > 13.11: badge(c, 'nested', 900, b + 68, STACK, eback(prog(t, 13.11, 13.4)) * aa, 30)
            if t > 16.75: text(c, 'less repetition', W / 2, b2 + 70, F(INTER_B, 38), TRUEC, aa * eout(prog(t, 16.75, 17.0)), 'c')
            if t > 17.85: badge(c, 'one wrong space breaks it', W / 2, b2 + 170, FALSEC, eback(prog(t, 18.17, 18.45)) * aa, 38)
    # B: precedence rule
    ba = eout(prog(t, 19.67, 19.95)) * (1 - prog(t, 27.2, 27.45))
    if ba > 0:
        rows = [('If you have configuration files', TXT, eout(prog(t, 21.67, 21.9))), ('with both .properties and YAML', TXT, eout(prog(t, 22.1, 22.35))),
                ('in the same location,', TXT, eout(prog(t, 22.77, 23.0))), ('.properties takes precedence.', TRUEC, eout(prog(t, 23.65, 23.9)))]
        b = console(c, S0, 'Spring Boot docs · Externalized Configuration', rows, ba * eout(prog(t, 20.59, 20.85)), SPRING, fs=36, lh=58)
        if t > 25.24: slam(c, 'pick ONE format', W / 2, b + 160, 84, STACK, eback(prog(t, 25.37, 25.7), 2.4), ba, 14)
    # C: profiles
    ca = eout(prog(t, 27.46, 27.75)) * (1 - prog(t, 39.5, 39.75))
    if ca > 0:
        files = [('application.properties', TXT, 27.7), ('application-dev.properties', POOL, 29.58), ('application-prod.properties', SPRING, 30.97)]
        for j, (s, col, at) in enumerate(files):
            text(c, s, 90, S0 + 30 + j * 56, F(MONO_B, 32), col, ca * eout(prog(t, at, at + .3)))
        b = S0 + 170
        if t > 31.54:
            b = panel(c, b + 20, 'application.properties', ACTIVE, ca * eout(prog(t, 31.54, 31.8)), fs=32, lh=60, hl=(0, 'spring.profiles.active=', 'prod') if t > 33.61 else None, hl_col=SPRING)
        if t > 34.35:
            y = b + 90
            box(c, W / 2, y + 150, 700, 90, 'application.properties (default)', TXT, ca * eout(prog(t, 34.35, 34.6)), 28)
            k = eout(prog(t, 35.65, 36.0))
            box(c, W / 2, y + 150 - 110 * k, 700, 90, 'application-prod.properties', SPRING, ca * k, 28)
            if t > 35.8: text(c, 'loaded on top', W / 2, y - 40, F(INTER_B, 32), MUTED, ca * eout(prog(t, 35.8, 36.05)), 'c')
            if t > 36.85: badge(c, 'profile-specific always overrides', W / 2, y + 290, SPRING, eback(prog(t, 38.07, 38.35)) * ca, 32)

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 39.71, [('format', POOL, 'same config, pick one', 40.0), ('both?', STACK, '.properties wins', 42.5), ('profiles', SPRING, 'per environment', 44.18)],
             None, None, None, 47.66, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
