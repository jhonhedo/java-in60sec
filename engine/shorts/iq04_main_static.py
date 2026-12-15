"""Interview Q 04: Why is main static? (≤30 s). Code editor on top, real-world visual below.
Times = Om's word times in eps/iq04/voice.mp3.
Real data (IDE-Lab/verification/iq04, JDK 21.0.12): non-static main compiles with javac, then `java App` prints
"Error: Main method is not static in class App, please define the main method as:" / "   public static void main(String[] args)"."""
import math
from oldsafe import *

DUR = 27.0
SFX = []
TAG, TAGC = 'INTERVIEW Q', STACK
GOOD = [[('public', KW2), (' static', TRUEC), (' void', KW), (' main', FN), ('(String[] args)', PUN)]]
BAD = [[('public', KW2), (' void', KW), (' main', FN), ('(String[] args)', PUN), ('  // no static', FALSEC)]]
CAPS = [
    (3.34, 11.5, [('static', TRUEC), (' = belongs to the class, no object needed', TXT)]),
    (11.6, 18.1, [('No static → ', TXT), ('JVM refuses to start', FALSEC)]),
]
SFX += [(0.2, 'pop'), (1.54, 'boom'), (3.2, 'whoosh'), (3.34, 'swell'), (3.73, 'pop'), (5.83, 'pop2'), (7.03, 'pop'), (8.04, 'pop'), (10.2, 'found'),
        (11.6, 'whoosh'), (13.61, 'ding'), (14.87, 'buzz'), (16.63, 'buzz'), (18.27, 'swell'), (18.95, 'pop')]
BEAT = (3.34, 18.1)

def box(c, cx, cy, w, h, s, col, a, fs=30, dashed=False, sub=None):
    if a <= 0: return
    if dashed:
        p = P(col, a, stroke=4); p.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 20, 20), p)
    else:
        rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 20, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 20, P(col, a, stroke=4))
    text(c, s, cx, cy + (fs * .36 if not sub else -6), F(INTER_BLK, fs), col, a, 'c')
    if sub: text(c, sub, cx, cy + 34, F(MONO_B, 24), MUTED, a, 'c')

def arrow(c, x1, y1, x2, y2, col, a, w=6):
    if a <= 0: return
    c.drawLine(x1, y1, x2, y2, P(col, a, stroke=w))
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): c.drawLine(x2, y2, x2 + 24 * math.cos(ang + d), y2 + 24 * math.sin(ang + d), P(col, a, stroke=w))

def scene(c, t, a, bad):
    """JVM on the left, the App class (blueprint) in the middle, a not-yet-created object on the right."""
    y = 1150
    box(c, 170, y, 220, 150, 'JVM', POOL, a * eout(prog(t, 3.73, 4.0)), 44, sub='starts first')
    box(c, 840, y - 130, 300, 140, 'App object', MUTED, a * eout(prog(t, 5.83, 6.1)), 30, dashed=True, sub="doesn't exist yet")
    ka = a * eout(prog(t, 8.04, 8.35))
    if ka > 0:
        rrect(c, 640, y + 20, 1040, y + 220, 20, P(STACK, .10 * ka)); rrect(c, 640, y + 20, 1040, y + 220, 20, P(STACK, ka, stroke=4))
        text(c, 'App class (blueprint)', 840, y + 62, F(INTER_B, 26), STACK, ka, 'c')
        chip = 'void main()' if bad else 'static main()'
        col = MUTED if bad else TRUEC
        rrect(c, 690, y + 100, 990, y + 180, 16, P(col, .18 * ka)); rrect(c, 690, y + 100, 990, y + 180, 16, P(col, ka, stroke=3))
        text(c, chip, 840, y + 152, F(MONO_B, 32), col, ka, 'c')
    if not bad:
        if t > 10.2:
            k = eout(prog(t, 10.2, 10.5)); arrow(c, 285, y + 20, 285 + (395 * k), y + 120, TRUEC, a)
            if t > 10.6: badge(c, 'no "new" needed', 420, y - 150, TRUEC, eback(prog(t, 10.6, 10.9)) * a, 32)
    else:
        if t > 14.87:
            k = eout(prog(t, 14.87, 15.15)); arrow(c, 285, y - 20, 285 + 380 * k, y - 110, FALSEC, a)
            if t > 15.43:
                kk = eback(prog(t, 15.43, 15.7)); cx, cy = 690, y - 125
                c.drawLine(cx - 30 * kk, cy - 30 * kk, cx + 30 * kk, cy + 30 * kk, P(FALSEC, a, stroke=8))
                c.drawLine(cx - 30 * kk, cy + 30 * kk, cx + 30 * kk, cy - 30 * kk, P(FALSEC, a, stroke=8))
                badge(c, 'nothing to call it on', 420, y + 140, FALSEC, kk * a, 30)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 3.0, 3.35))
    if ho > 0:
        badge(c, 'JAVA · INTERVIEW Q', W / 2, 380, STACK, eback(prog(t, 0.0, 0.35)) * ho, 38)
        slam(c, 'why is', W / 2, 640, 110, TXT, eback(prog(t, 1.54, 1.85)), ho, 12)
        slam(c, 'main', W / 2, 800, 150, POOL, eback(prog(t, 2.02, 2.3)), ho, 16)
        slam(c, 'static?', W / 2, 960, 150, TRUEC, eback(prog(t, 2.42, 2.7), 2.4), ho, 18)
    if t < 3.2: return

    header(c, t, 3.25, 'Java main()', POOL, 'why static?', dy=HDY, tag=TAG, tag_col=TAGC)
    # A: why
    aa = eout(prog(t, 3.34, 3.6)) * (1 - prog(t, 11.45, 11.7))
    if aa > 0:
        b = panel(c, S0, 'App2.java', GOOD, aa, fs=30, lh=60, hl=(0, 'public', ' static') if t > 7.03 else None, hl_col=TRUEC)
        if t > 7.03: text(c, 'static = belongs to the CLASS', W / 2, b + 70, F(INTER_B, 38), TRUEC, aa * eout(prog(t, 7.03, 7.3)), 'c')
        scene(c, t, aa, False)
    # B: remove static → real error
    ba = eout(prog(t, 11.6, 11.85)) * (1 - prog(t, 18.1, 18.35))
    if ba > 0:
        b = panel(c, S0, 'App.java', BAD, ba, fs=28, lh=60)
        if t > 13.33: b = console(c, b + 20, 'javac App.java', [('compiles fine', TRUEC, eout(prog(t, 13.61, 13.85)))], ba * eout(prog(t, 13.33, 13.55)), TRUEC, fs=30, lh=48)
        if t > 14.25:
            rows = [('Error: Main method is not', FALSEC, eout(prog(t, 15.43, 15.65))), ('static in class App', FALSEC, eout(prog(t, 16.63, 16.85)))]
            console(c, b + 20, 'java App · real error · JDK 21', rows, ba * eout(prog(t, 14.25, 14.5)), FALSEC, fs=32, lh=50)
        tt = t + (6.0 if t < 17.0 else 6.0)
        scene(c, t, ba, True)
    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 18.27, [('main', TRUEC, 'static: JVM calls it', 18.6), ('why', POOL, 'no object exists yet', 20.29)], None, None, None, 22.94, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
