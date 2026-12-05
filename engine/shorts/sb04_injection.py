"""Spring Boot 04: @Autowired field vs constructor injection (up to 50 s). Old look + safe margins, no running code.
Times = Om's word times in eps/sb04/voice.mp3.
Real source (Spring Framework v6.2.1, Autowired.java lines 42-43): 'If a class only declares a single constructor to begin with,
it will always be used, even if not annotated.' Line 100: @Target includes CONSTRUCTOR, METHOD, PARAMETER, FIELD."""
from oldsafe import *

DUR = 47.0
SFX = []
SPRING = '#6DB33F'
TAG = 'SPRING BOOT'
FIELD = [[('@Service', SPRING)], [('public', KW2), (' class', KW2), (' OrderService', KW), (' {', PUN)], [('  @Autowired', SPRING)],
         [('  private', KW2), (' OrderRepo', KW), (' repo;', ID)], [('}', PUN)]]
CTOR = [[('@Service', SPRING)], [('public', KW2), (' class', KW2), (' OrderService', KW), (' {', PUN)], [('  private', KW2), (' final', KW2), (' OrderRepo', KW), (' repo;', ID)],
        [('  public', KW2), (' OrderService', FN), ('(OrderRepo repo) {', PUN)], [('    this', KW2), ('.repo = repo;', PUN)], [('  }', PUN)], [('}', PUN)]]
TEST_F = [[('new', KW2), (' OrderService', KW), ('()', PUN), ('  // repo stays null', FALSEC)]]
TEST_C = [[('new', KW2), (' OrderService', KW), ('(', PUN), ('mockRepo', ID), (')', PUN)]]
CAPS = [
    (7.32, 16.7, [('Field injection', FALSEC), (': set by reflection, not final', TXT)]),
    (16.77, 24.6, [('Constructor injection', TRUEC), (': final, never half-built', TXT)]),
    (24.71, 33.1, [('One constructor = ', TXT), ('no @Autowired needed', SPRING)]),
    (33.18, 37.1, [('Too many params = ', TXT), ('class does too much', STACK)]),
]
SFX += [(0.2, 'pop'), (1.81, 'pop2'), (2.93, 'ding'), (3.79, 'whoosh'), (6.19, 'boom'), (7.32, 'swell'), (8.81, 'scan'), (12.37, 'buzz'),
        (14.71, 'pop'), (16.0, 'buzz'), (16.77, 'whoosh'), (18.1, 'pop'), (20.12, 'ding'), (21.77, 'ding'), (23.04, 'pop'), (24.1, 'found'),
        (24.71, 'whoosh'), (26.79, 'scan'), (28.03, 'pop'), (31.72, 'ding'), (33.18, 'whoosh'), (35.1, 'boom'), (37.24, 'swell'),
        (39.91, 'pop'), (40.9, 'pop'), (41.83, 'pop')]
BEAT = (7.32, 37.0)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 6.9, 7.35))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · SPRING BOOT', W / 2, 330, SPRING, eback(prog(t, 0, .35)), 36)
        b = panel(c, 420, 'OrderService.java', [[('@Autowired', SPRING)], [('private', KW2), (' OrderRepo', KW), (' repo;', ID)]], ho * eout(prog(t, 1.36, 1.7)), fs=38, lh=66,
                  hl=(0, '', '@Autowired') if t > 1.81 else None, hl_col=SPRING)
        if t > 2.93: badge(c, 'it works…', W / 2, b + 80, TRUEC, eback(prog(t, 2.93, 3.2)) * ho, 44)
        if t > 3.97: text(c, 'so why does every senior dev say', W / 2, b + 230, F(INTER_B, 40), TXT, ho * eout(prog(t, 3.97, 4.25)), 'c')
        if t > 5.83: slam(c, 'use the constructor?', W / 2, b + 400, 84, STACK, eback(prog(t, 5.83, 6.15), 2.4), ho, 16)
        c.restore()
    if t < 7.2: return

    # ================= MAIN =================
    header(c, t, 7.25, '@Autowired', SPRING, 'field vs constructor', dy=HDY, tag=TAG, tag_col=SPRING)
    # A: field injection
    aa = eout(prog(t, 7.32, 7.6)) * (1 - prog(t, 16.55, 16.8))
    if aa > 0:
        hl = (3, '  private OrderRepo', ' repo;') if 8.81 < t < 12.3 else ((3, '  private ', 'OrderRepo') if t > 12.37 else (2, '  ', '@Autowired'))
        b = panel(c, S0, 'OrderService.java', FIELD, aa, fs=30, lh=54, hl=hl, hl_col=FALSEC if t > 12.37 else SPRING)
        for j, (s, at) in enumerate((('1. object is created', 8.41), ('2. Spring sets repo by reflection', 9.63))):
            k = eout(prog(t, at, at + .3))
            if k > 0: text(c, s, 90, b + 60 + (1 - j) * 0 + (0 if j == 0 else 60), F(INTER_B, 34), TXT, aa * k)
        if t > 12.37: badge(c, "can't be final", W / 2, b + 200, FALSEC, eback(prog(t, 12.37, 12.65)) * aa, 36)
        if t > 13.64:
            panel(c, b + 270, 'plain unit test', TEST_F, aa * eout(prog(t, 13.64, 13.95)), fs=28, lh=56, hl=(0, 'new ', 'OrderService()') if t > 15.64 else None, hl_col=FALSEC)
    # B: constructor injection
    ba = eout(prog(t, 16.77, 17.05)) * (1 - prog(t, 24.5, 24.75))
    if ba > 0:
        hl = None
        if 18.1 < t < 20.0: hl = (3, '  public ', 'OrderService')
        elif 20.12 < t < 21.6: hl = (2, '  private ', 'final')
        b = panel(c, S0, 'OrderService.java', CTOR, ba, fs=28, lh=50, hl=hl, hl_col=TRUEC)
        for j, (s, at) in enumerate((('final fields', 20.12), ('never half-built', 21.77))):
            badge(c, s, 300 + j * 480, b + 60, TRUEC, eback(prog(t, at, at + .3)) * ba, 32)
        if t > 23.04:
            panel(c, b + 130, 'unit test', TEST_C, ba * eout(prog(t, 23.04, 23.35)), fs=30, lh=56, hl=(0, 'new OrderService(', 'mockRepo') if t > 24.1 else None, hl_col=TRUEC)
    # C: real source
    ca = eout(prog(t, 24.71, 25.0)) * (1 - prog(t, 33.0, 33.25))
    if ca > 0:
        slam(c, 'no @Autowired needed', W / 2, S0 + 70, 66, SPRING, eback(prog(t, 25.16, 25.5)), ca, 10)
        if t > 26.79:
            rows = [('If a class only declares a', TXT, eout(prog(t, 28.03, 28.3))), ('single constructor, it will', TXT, eout(prog(t, 29.07, 29.3))),
                    ('always be used, even if', TRUEC, eout(prog(t, 30.38, 30.6))), ('not annotated.', TRUEC, eout(prog(t, 31.72, 31.95)))]
            b = console(c, S0 + 180, 'Autowired.java · Spring 6.2.1 · lines 42-43', rows, ca * eout(prog(t, 26.79, 27.05)), SPRING, fs=38, lh=60)
    # D: too many params
    da = eout(prog(t, 33.18, 33.45)) * (1 - prog(t, 37.0, 37.25))
    if da > 0:
        p = [[('public', KW2), (' OrderService', FN), ('(', PUN)], [('  OrderRepo a, PaymentClient b,', PUN)], [('  Mailer c, Audit d, Cache e,', PUN)],
             [('  Pricing f, Stock g, Tax h) {', PUN)]]
        b = panel(c, S0, 'OrderService.java', p, da, fs=29, lh=52)
        if t > 34.76: slam(c, 'class does too much', W / 2, b + 140, 80, STACK, eback(prog(t, 35.1, 35.4), 2.4), da, 14)
        if t > 35.87: text(c, 'split it', W / 2, b + 270, F(INTER_B, 40), TXT, da * eout(prog(t, 35.87, 36.1)), 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 37.24, [('prefer', TRUEC, 'constructor injection', 37.45), ('fields', TRUEC, 'final · easy tests', 39.91), ('deps', TRUEC, 'none hidden', 41.83)],
             None, None, None, 43.32, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
