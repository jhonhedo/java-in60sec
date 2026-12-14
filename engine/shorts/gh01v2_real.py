"""Bonus reel GH01 v2: same voice and timings as gh01_url_tricks.py, but every site is shown with REAL browser
screenshots captured on 14 Dec 2026 in the Claude desktop built-in browser (375x812 mobile viewport).
Findings while capturing: spring-boot has no free GitDiagram video yet ($3 to make one), so the /video part shows
spring-projects/spring-petclinic, which has one; gitingest of spring-boot = 10,000 files, ~6.8M tokens;
github.dev redirected to vscode.dev and asked to sign in with GitHub."""
import os
from oldsafe import *
from gh01_url_tricks import urlbar, num, CAPS, SFX, BEAT, REPO

DUR = 52.0
SHOTS = os.environ.get('GH01_SHOTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gh01', 'shots'))
_IMG = {}
def img(name):
    if name not in _IMG:
        _IMG[name] = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(SHOTS, name + '.jpg')))
    return _IMG[name]

CX0, CX1, CY0, CY1 = 170, 910, 580, 1445
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

def card(c, name, a, pan=0.0, zoom=1.0, col=MUTED):
    """Draw a real screenshot in a phone-like card; pan 0..1 scrolls through the page."""
    if a <= 0: return
    im = img(name); w = (CX1 - CX0) * zoom; s = w / im.width(); h = im.height() * s
    off = max(0.0, h - (CY1 - CY0)) * pan
    x = CX0 - (w - (CX1 - CX0)) / 2
    r = skia.RRect.MakeRectXY(skia.Rect(CX0, CY0, CX1, CY1), 30, 30)
    c.save(); c.clipRRect(r, True)
    p = skia.Paint(); p.setAlphaf(a)
    c.drawImageRect(im, skia.Rect(x, CY0 - off, x + w, CY0 - off + h), SAMP, p)
    c.restore()
    c.drawRRect(r, P(col, .9 * a, stroke=4))

def xfade(c, seq, t, a, col, pan_fn=None):
    """seq: list of (start_time, name, pan0, pan1, end_time)."""
    for i, (t0, name, p0, p1, t1) in enumerate(seq):
        fin = eout(prog(t, t0, t0 + .35)) if i else 1.0
        fout = 1 - eout(prog(t, t1 - .1, t1 + .25)) if i < len(seq) - 1 else 1.0
        k = fin * fout
        if k > 0: card(c, name, a * k, lerp(p0, p1, eio(prog(t, t0, t1))), 1.0, col)

def note(c, s, y, col, a):
    if a <= 0: return
    f = F(INTER_B, 28); w = f.measureText(s) + 50
    rrect(c, W / 2 - w / 2, y - 30, W / 2 + w / 2, y + 22, 26, P('#0B1220', .92 * a)); rrect(c, W / 2 - w / 2, y - 30, W / 2 + w / 2, y + 22, 26, P(col, .8 * a, stroke=2))
    text(c, s, W / 2, y + 5, f, col, a, 'c')

def draw(c, t):
    background(c, t)
    # ================= HOOK (real GitHub page) =================
    ho = 1 - eio(prog(t, 5.5, 5.95))
    if ho > 0:
        badge(c, 'JAVA · GITHUB TRICK', W / 2, 330, POOL, eback(prog(t, 0, .35)) * ho, 36)
        urlbar(c, 470, 'github.com', '', '', REPO, 0, ho * eout(prog(t, 0.3, 0.6)), MUTED)
        card(c, 'github', ho * eout(prog(t, 0.4, 0.8)), lerp(0, .25, prog(t, 0.5, 5.5)))
        if t > 2.4:
            k = eout(prog(t, 2.4, 2.7)) * ho
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(CX0, CY0, CX1, CY1), 30, 30), P('#050912', .78 * k))
        if t > 2.64: slam(c, "don't read it", W / 2, 900, 96, FALSEC, eback(prog(t, 2.64, 2.95), 2.4), ho, 18)
        if t > 3.79: slam(c, 'change ONE word', W / 2, 1080, 100, POOL, eback(prog(t, 3.79, 4.1), 2.4), ho, 18)
    if t < 5.8:
        captions(c, t, CAPS, y=CAP_Y); return

    header(c, t, 5.85, 'GitHub', POOL, 'change one word in the URL', dy=HDY, tag='GITHUB TRICK', tag_col=POOL)
    yu = S0 + 30
    # 1: gitdiagram (real)
    a1 = eout(prog(t, 6.01, 6.3)) * (1 - prog(t, 17.3, 17.5))
    if a1 > 0:
        urlbar(c, yu, 'git', 'hub', 'diagram', '.com' + REPO, prog(t, 6.9, 8.1), a1, POOL)
        card(c, 'github', a1 * (1 - eout(prog(t, 8.6, 9.2))), .25)
        if t > 8.6: card(c, 'diagram1', a1 * eout(prog(t, 8.6, 9.2)), lerp(0, .6, eio(prog(t, 9.5, 16.0))), 1.0, POOL)
        if t > 15.3: note(c, 'every box links to its source file', CY1 - 60, POOL, a1 * eout(prog(t, 15.3, 15.6)))
    # 2: /video (real, spring-petclinic)
    a2 = eout(prog(t, 17.51, 17.8)) * (1 - prog(t, 23.6, 23.8))
    if a2 > 0:
        urlbar(c, yu, 'gitdiagram.com', '', '', '/spring-petclinic' + ('/video' if t > 18.5 else ''), 0, a2, POOL)
        xfade(c, [(17.51, 'video1', .05, .05, 20.0), (20.0, 'video2', .05, .05, 22.0), (22.0, 'video3', .05, .05, 23.8)], t, a2, POOL)
        if t > 20.9: note(c, 'not every repo has a free video yet', CY1 - 60, STACK, a2 * eout(prog(t, 20.9, 21.2)))
    # 3: gitingest (real)
    a3 = eout(prog(t, 23.81, 24.1)) * (1 - prog(t, 32.6, 32.8))
    if a3 > 0:
        urlbar(c, yu, 'git', 'hub', 'ingest', '.com' + REPO, prog(t, 24.6, 25.8), a3, TRUEC)
        xfade(c, [(23.81, 'ingest_proc', 0, 0, 27.4), (27.4, 'ingest1', 0, .2, 29.8), (29.8, 'ingest2', 0, .2, 32.8)], t, a3, TRUEC)
        if t > 31.0: note(c, 'spring-boot: 10,000 files · ~6.8M tokens', CY1 - 60, STACK, a3 * eout(prog(t, 31.0, 31.3)))
    # 4: deepwiki (real)
    a4 = eout(prog(t, 32.78, 33.05)) * (1 - prog(t, 38.9, 39.1))
    if a4 > 0:
        urlbar(c, yu, '', 'github', 'deepwiki', '.com' + REPO, prog(t, 33.5, 34.9), a4, STACK)
        xfade(c, [(32.78, 'deepwiki1', 0, .3, 36.8), (36.8, 'deepwiki2', .3, .9, 39.1)], t, a4, STACK)
    # 5: dot key → github.dev (real vscode.dev)
    a5 = eout(prog(t, 39.15, 39.4)) * (1 - prog(t, 45.3, 45.5))
    if a5 > 0:
        slam(c, 'BONUS', W / 2, S0 + 40, 60, STACK, eback(prog(t, 39.15, 39.45)), a5, 10)
        if t < 42.43:
            if t > 39.94: text(c, 'on any repo page, press', W / 2, S0 + 160, F(INTER_B, 40), TXT, a5 * eout(prog(t, 39.94, 40.2)), 'c')
            if t > 41.3:
                k = eback(prog(t, 41.55, 41.85), 2.4)
                c.save(); c.translate(W / 2, S0 + 380); c.scale(k, k)
                rrect(c, -110, -110, 110, 110, 26, P('#1A2236', a5)); rrect(c, -110, -110, 110, 110, 26, P(POOL, a5, stroke=4))
                text(c, '.', 0, 50, F(MONO_B, 260), POOL, a5, 'c', glow=14); c.restore()
        else:
            card(c, 'vscode', a5 * eout(prog(t, 42.43, 42.8)), lerp(0, .25, prog(t, 42.43, 45.3)), 1.0, POOL)
            note(c, 'VS Code in the browser · sign in to GitHub first', CY1 - 60, POOL, a5 * eout(prog(t, 43.0, 43.3)))

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 45.4, [('diagram', POOL, 'diagram + /video', 45.6), ('ingest', TRUEC, 'repo → text for AI', 45.95), ('deepwiki', STACK, 'AI docs + chat', 46.3)],
             None, None, None, 47.69, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
