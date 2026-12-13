"""Bonus reel GH01: change one word in the GitHub URL. Old look + safe margins. Times = Om's word times in eps/gh01/voice.mp3.
Sources (checked 2026-12-14, IDE-Lab/verification/gh01/sources.md): gitdiagram.com (hub→diagram, /video), gitingest.com (hub→ingest),
deepwiki.com (github→deepwiki), github.dev (press "." on a repo, must be signed in). Mock-ups are generic drawings, not screenshots."""
import math
from oldsafe import *

DUR = 52.0
SFX = []
REPO = '/spring-projects/spring-boot'
CAPS = [
    (6.01, 17.3, [('hub', FALSEC), (' → ', TXT), ('diagram', POOL), (': architecture diagram', TXT)]),
    (17.51, 23.6, [('+ /video', POOL), (': 1-minute narrated explainer', TXT)]),
    (23.81, 32.6, [('hub', FALSEC), (' → ', TXT), ('ingest', TRUEC), (': repo as one text file', TXT)]),
    (32.78, 38.9, [('github', FALSEC), (' → ', TXT), ('deepwiki', STACK), (': AI docs + chat', TXT)]),
    (39.15, 45.3, [('Press ', TXT), ('.', POOL), (' → VS Code in your browser', TXT)]),
]
SFX += [(1.88, 'pop'), (2.64, 'buzz'), (3.79, 'boom'), (5.8, 'whoosh'), (6.01, 'swell'), (7.06, 'buzz'), (7.84, 'pop2'), (12.16, 'scan'), (15.3, 'ding'),
        (17.51, 'whoosh'), (18.65, 'pop2'), (20.91, 'ding'), (23.81, 'whoosh'), (24.82, 'buzz'), (25.59, 'pop2'), (27.53, 'scan'), (30.9, 'pop'), (31.94, 'pop'),
        (32.78, 'whoosh'), (33.77, 'buzz'), (34.62, 'pop2'), (35.88, 'scan'), (38.15, 'ding'), (39.15, 'boom'), (41.55, 'key'), (42.43, 'found'),
        (45.4, 'swell'), (45.6, 'pop'), (45.95, 'pop'), (46.3, 'pop')]
BEAT = (6.01, 45.3)

def mw(s, f): return f.measureText(s)

def urlbar(c, y, before, old, new, after, swap_k, a, col):
    """Browser bar; old word fades/strikes as swap_k goes 0→1 and new word grows in its place."""
    rrect(c, 60, y - 46, 1020, y + 46, 46, P('#0B1220', .95 * a)); rrect(c, 60, y - 46, 1020, y + 46, 46, P(col, .7 * a, stroke=2.5))
    f = F(MONO_B, 30); x = 110
    text(c, before, x, y + 11, f, TXT, a); x += mw(before, f)
    if swap_k < 0.5:
        k = swap_k * 2; text(c, old, x, y + 11, f, FALSEC, a)
        if k > 0: c.drawLine(x - 4, y + 1, x - 4 + (mw(old, f) + 8) * k, y + 1, P(FALSEC, a, stroke=4))
        x += mw(old, f)
    else:
        k = eback((swap_k - .5) * 2); c.save(); c.translate(x, y); c.scale(1, k); text(c, new, 0, 11, f, col, a, glow=10); c.restore(); x += mw(new, f)
    text(c, after, x, y + 11, f, MUTED, a)

def box(c, cx, cy, w, h, s, col, a, fs=28):
    rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, .12 * a)); rrect(c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, P(col, a, stroke=2.5))
    text(c, s, cx, cy + fs * .36, F(MONO_B, fs), col, a, 'c')

def num(c, n, a, col):
    badge(c, n, W / 2, S0 + 40, col, a, 36)

def draw(c, t):
    background(c, t)
    # ================= HOOK =================
    ho = 1 - eio(prog(t, 5.5, 5.95))
    if ho > 0:
        c.save(); sc = 1 + .08 * (1 - ho); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
        badge(c, 'JAVA · GITHUB TRICK', W / 2, 330, POOL, eback(prog(t, 0, .35)), 36)
        text(c, 'a HUGE Java repo…', W / 2, 500, F(INTER_BLK, 56), TXT, ho * eout(prog(t, 0.52, 0.8)), 'c')
        if t > 1.7: urlbar(c, 640, 'github.com', '', '', REPO, 0, ho * eout(prog(t, 1.7, 1.95)), MUTED)
        if t > 2.64: slam(c, "don't read it", W / 2, 820, 90, FALSEC, eback(prog(t, 2.64, 2.95), 2.4), ho, 16)
        if t > 3.79: slam(c, 'change ONE word', W / 2, 1000, 96, POOL, eback(prog(t, 3.79, 4.1), 2.4), ho, 16)
        c.restore()
    if t < 5.8: return

    # ================= MAIN =================
    header(c, t, 5.85, 'GitHub', POOL, 'change one word in the URL', dy=HDY, tag='GITHUB TRICK', tag_col=POOL)
    y_url = S0 + 150; y_mock = S0 + 280
    # 1: gitdiagram
    a1 = eout(prog(t, 6.01, 6.3)) * (1 - prog(t, 17.3, 17.5))
    if a1 > 0:
        num(c, '1 · gitdiagram', a1, POOL)
        urlbar(c, y_url, 'git', 'hub', 'diagram', '.com' + REPO, prog(t, 6.9, 8.1), a1, POOL)
        if t > 12.16:
            k = eout(prog(t, 12.16, 12.5)); cx = W / 2
            nodes = [(cx, y_mock + 70, 'App'), (cx - 280, y_mock + 260, 'Web'), (cx, y_mock + 260, 'Service'), (cx + 280, y_mock + 260, 'Data'), (cx, y_mock + 450, 'Config')]
            for i, (x, y, s) in enumerate(nodes[1:4]):
                c.drawLine(nodes[0][0], nodes[0][1] + 40, x, y - 40, P(POOL, .7 * a1 * k, stroke=2.5))
            c.drawLine(nodes[2][0], nodes[2][1] + 40, nodes[4][0], nodes[4][1] - 40, P(POOL, .7 * a1 * k, stroke=2.5))
            for i, (x, y, s) in enumerate(nodes):
                kk = eback(prog(t, 12.16 + i * .12, 12.45 + i * .12))
                if kk > 0: c.save(); c.translate(x, y); c.scale(kk, kk); box(c, 0, 0, 220, 80, s, POOL, a1, 30); c.restore()
            text(c, 'example diagram', W / 2, y_mock + 560, F(INTER_B, 24), MUTED, a1 * k, 'c')
        if t > 15.3: badge(c, 'every box → its source file', W / 2, y_mock + 640, TRUEC, eback(prog(t, 15.3, 15.6)) * a1, 34)
    # 2: /video
    a2 = eout(prog(t, 17.51, 17.8)) * (1 - prog(t, 23.6, 23.8))
    if a2 > 0:
        num(c, '2 · + /video', a2, POOL)
        k = eout(prog(t, 18.3, 18.8))
        urlbar(c, y_url, 'gitdiagram.com', '', '', '/spring-.../spring-boot' + ('/video' if t > 18.4 else ''), 0, a2, POOL)
        if t > 19.87:
            kk = eback(prog(t, 19.87, 20.2)); cy = y_mock + 260
            c.save(); c.translate(W / 2, cy); c.scale(kk, kk)
            rrect(c, -260, -330, 260, 330, 28, P('#0B1220', .95 * a2)); rrect(c, -260, -330, 260, 330, 28, P(POOL, a2, stroke=3))
            path = skia.Path(); path.moveTo(-50, -70); path.lineTo(80, 0); path.lineTo(-50, 70); path.close()
            c.drawPath(path, P(POOL, a2))
            text(c, '1:00', 0, 200, F(MONO_B, 34), TXT, a2, 'c'); c.restore()
        if t > 21.59: badge(c, 'narrated explainer of the repo', W / 2, y_mock + 660, POOL, eback(prog(t, 21.59, 21.9)) * a2, 34)
    # 3: gitingest
    a3 = eout(prog(t, 23.81, 24.1)) * (1 - prog(t, 32.6, 32.8))
    if a3 > 0:
        num(c, '3 · gitingest', a3, TRUEC)
        urlbar(c, y_url, 'git', 'hub', 'ingest', '.com' + REPO, prog(t, 24.6, 25.8), a3, TRUEC)
        if t > 27.53:
            k = eback(prog(t, 27.53, 27.85)); cy = y_mock + 170
            c.save(); c.translate(W / 2, cy); c.scale(k, k)
            rrect(c, -170, -150, 170, 150, 18, P('#0B1220', .95 * a3)); rrect(c, -170, -150, 170, 150, 18, P(TRUEC, a3, stroke=3))
            for j in range(6): rrect(c, -120, -100 + j * 36, -120 + (240 if j % 3 else 160), -88 + j * 36, 6, P(TRUEC, .5 * a3))
            text(c, 'digest.txt', 0, 200, F(MONO_B, 32), TRUEC, a3, 'c'); c.restore()
            if t > 29.87: text(c, 'whole repo · one text file', W / 2, cy + 260, F(INTER_B, 34), TXT, a3 * eout(prog(t, 29.87, 30.1)), 'c')
            box(c, 300, cy + 380, 340, 80, 'ChatGPT', TXT, a3 * eback(prog(t, 30.9, 31.2)), 32)
            box(c, 780, cy + 380, 340, 80, 'Claude', TXT, a3 * eback(prog(t, 31.94, 32.2)), 32)
            text(c, 'paste into', W / 2, cy + 320, F(INTER_B, 28), MUTED, a3 * eout(prog(t, 30.39, 30.6)), 'c')
    # 4: deepwiki
    a4 = eout(prog(t, 32.78, 33.05)) * (1 - prog(t, 38.9, 39.1))
    if a4 > 0:
        num(c, '4 · deepwiki', a4, STACK)
        urlbar(c, y_url, '', 'github', 'deepwiki', '.com' + REPO, prog(t, 33.5, 34.9), a4, STACK)
        if t > 35.5:
            k = eout(prog(t, 35.5, 35.85)); cy = y_mock + 40
            rrect(c, 120, cy, 960, cy + 360, 22, P('#0B1220', .95 * a4 * k)); rrect(c, 120, cy, 960, cy + 360, 22, P(STACK, a4 * k, stroke=2.5))
            text(c, 'Overview', 160, cy + 60, F(INTER_BLK, 40), STACK, a4 * k)
            for j in range(5): rrect(c, 160, cy + 100 + j * 44, 160 + (700 if j % 2 else 560), cy + 116 + j * 44, 6, P(TXT, .25 * a4 * k))
            text(c, 'AI-written docs', W / 2, cy + 410, F(INTER_B, 32), TXT, a4 * k, 'c')
        if t > 38.0:
            k = eback(prog(t, 38.15, 38.45)); cy = y_mock + 520
            rrect(c, 260, cy - 50, 820, cy + 50, 50, P(STACK, .15 * a4 * k)); rrect(c, 260, cy - 50, 820, cy + 50, 50, P(STACK, a4 * k, stroke=2.5))
            text(c, 'ask the repo anything…', W / 2, cy + 12, F(INTER_B, 32), STACK, a4 * k, 'c')
    # 5: dot key
    a5 = eout(prog(t, 39.15, 39.4)) * (1 - prog(t, 45.3, 45.5))
    if a5 > 0:
        slam(c, 'BONUS', W / 2, S0 + 60, 60, STACK, eback(prog(t, 39.15, 39.45)), a5, 10)
        if t > 39.94: text(c, 'on any repo page, press', W / 2, S0 + 150, F(INTER_B, 40), TXT, a5 * eout(prog(t, 39.94, 40.2)), 'c')
        if t > 41.3:
            k = eback(prog(t, 41.55, 41.85), 2.4)
            c.save(); c.translate(W / 2, S0 + 300); c.scale(k, k)
            rrect(c, -90, -90, 90, 90, 22, P('#1A2236', a5)); rrect(c, -90, -90, 90, 90, 22, P(POOL, a5, stroke=4))
            text(c, '.', 0, 40, F(MONO_B, 220), POOL, a5, 'c', glow=14); c.restore()
        if t > 42.43:
            k = eout(prog(t, 42.43, 42.8)); y = S0 + 440
            rrect(c, 90, y, 990, y + 420, 18, P('#0B1220', .95 * a5 * k)); rrect(c, 90, y, 990, y + 420, 18, P(POOL, a5 * k, stroke=2.5))
            rrect(c, 90, y, 250, y + 420, 18, P(POOL, .10 * a5 * k))
            for j in range(6): rrect(c, 110, y + 40 + j * 50, 230, y + 56 + j * 50, 6, P(TXT, .25 * a5 * k))
            for j in range(7): rrect(c, 280, y + 40 + j * 50, 280 + (560 if j % 2 else 420), y + 56 + j * 50, 6, P(POOL if j % 3 == 0 else TXT, .3 * a5 * k))
            text(c, 'github.dev · VS Code in the browser', W / 2, y + 470, F(INTER_B, 32), TXT, a5 * k, 'c')
            text(c, '(sign in to GitHub first)', W / 2, y + 520, F(INTER_B, 26), MUTED, a5 * k, 'c')

    captions(c, t, CAPS, y=CAP_Y)
    end_card(c, t, 45.4, [('diagram', POOL, 'diagram + /video', 45.6), ('ingest', TRUEC, 'repo → text for AI', 45.95), ('deepwiki', STACK, 'AI docs + chat', 46.3)],
             None, None, None, 47.69, follow_y=1380, top_y=440)

frame = make_frame(draw, DUR)
