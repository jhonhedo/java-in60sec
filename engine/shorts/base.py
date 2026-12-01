"""Shared pieces for Ep7-9 in the Ep1-3 look. Imports the production engine read-only (no edits to it).
All times here are AUDIO seconds (no warp): every beat is placed straight on Om's word times."""
import sys, math
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, skia
from anim import (W, H, FPS, F, hexc, P, rrect, text, tokens_draw, eio, eout, eback, prog, lerp, cl, arrow, glowblob,
                  BG, VIG, MONO_B, MONO_R, INTER_BLK, INTER_B, INTER_SB, STACK, POOL, HEAP, TRUEC, FALSEC, TXT, MUTED,
                  PANEL, KW, KW2, STR, OP, PUN, ID, FN)
NUM, VBLUE, INK = '#F78C6C', '#60A5FA', '#050812'

def txt(toks): return ''.join(s for s, _ in toks)

def type_ev(sfx, rng, s):
    s = s.rstrip()
    for i, ch in enumerate(s):
        if ch != ' ': sfx.append((rng[0] + (i + 1) / len(s) * (rng[1] - rng[0]), 'key'))

def background(c, t):
    c.drawImage(BG, 0, -(t * 1.6) % 40)
    glowblob(c, 160 + 60 * math.sin(t * 0.3), 420, 520, POOL, 0.10)
    glowblob(c, 930 + 50 * math.cos(t * 0.25), 1400, 600, HEAP, 0.10)

def slam(c, s, x, y, size, col, k, a=1.0, glow=30):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); text(c, s, 0, 0, F(INTER_BLK, size), col, a, 'c', glow=glow); c.restore()

def badge(c, s, x, y, col, k, size=34, font=None, a=1.0, fill=0.18):
    """Rounded outlined pill centred at x,y, scaled by k."""
    if k <= 0: return
    f = font or F(INTER_BLK, size); w = f.measureText(s) + size * 1.6; h = size * 1.75
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, h / 2, P(INK, .9 * a)); rrect(c, -w / 2, -h / 2, w / 2, h / 2, h / 2, P(col, fill * a))
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, h / 2, P(col, a, stroke=3))
    text(c, s, 0, size * .36, f, col, a, 'c', glow=6); c.restore()

def header(c, t, t0, title, title_col, sub, a=1.0, dy=0, tag='JAVA IN 60s', tag_col=None):
    tag_col = tag_col or POOL
    ha = eout(prog(t, t0, t0 + .6)) * a
    c.save(); c.translate(0, dy - 30 * (1 - ha))
    fw = F(INTER_B, 26).measureText(tag) + 40
    rrect(c, 60, 72, 60 + fw, 116, 22, P(tag_col, .15 * ha)); rrect(c, 60, 72, 60 + fw, 116, 22, P(tag_col, .8 * ha, stroke=2))
    text(c, tag, 80, 103, F(INTER_B, 26), tag_col, ha)
    x = 60 + text(c, title, 60, 196, F(MONO_B, 60), title_col, ha)
    if sub: text(c, sub, x + 16, 196, F(INTER_B, 42), MUTED, ha)
    c.restore()

def code_panel(c, t, t0, lines, top, fname='Main.java', fs=31, lh=56, active=-1, cursor=True, swaps=None):
    """lines: list of (tokens, (type_start, type_end)). swaps: {i: (t_swap, new_tokens, (ts, te))} retypes a line."""
    ca = eout(prog(t, t0, t0 + .7))
    if ca <= 0: return top
    bot = top + 76 + lh * len(lines)
    c.save(); c.translate(0, 40 * (1 - ca))
    rrect(c, 50, top, 1030, bot, 28, P(PANEL, .92 * ca)); rrect(c, 50, top, 1030, bot, 28, P('#2A3654', ca, stroke=2))
    for i, col in enumerate(['#FF5F57', '#FEBC2E', '#28C840']): c.drawCircle(88 + i * 30, top + 36, 9, P(col, ca))
    text(c, fname, 540, top + 45, F(INTER_SB, 24), MUTED, ca, 'c')
    fm = F(MONO_B, fs)
    for i, (toks, rng) in enumerate(lines):
        y = top + 100 + i * lh
        if swaps and i in swaps and t >= swaps[i][0]: toks, rng = swaps[i][1], swaps[i][2]
        if i == active:
            hk = eout(prog(t, rng[0] - .15, rng[0] + .15))
            rrect(c, 62, y - fs - 8, 1018, y + 16, 12, P('#1C2847', .9 * hk * ca)); rrect(c, 62, y - fs - 8, 68, y + 16, 3, P(POOL, hk * ca))
        text(c, str(i + 1), 104, y, F(MONO_R, fs - 5), MUTED, ca * (1 if t >= rng[0] else .35), 'r')
        if t >= rng[0]:
            s_ = txt(toks); n = int(len(s_) * prog(t, *rng) + 1e-6)
            x = tokens_draw(c, toks, n, 132, y, fm, ca)
            if cursor and i == active and (n < len(s_) or int(t * 2.2) % 2 == 0):
                rrect(c, x + 3, y - fs + 2, x + 7, y + 8, 2, P(POOL, ca))
    c.restore()
    return bot

def captions(c, t, caps, y=1850):
    for t0, t1, segs in caps:
        if t0 <= t < t1:
            k = eout(prog(t, t0, t0 + .3)) * (1 - prog(t, t1 - .2, t1))
            f = F(INTER_B, 44); w = sum(f.measureText(s) for s, _ in segs)
            x = W / 2 - w / 2; yy = y + 24 * (1 - k)
            rrect(c, x - 28, yy - 52, x + w + 28, yy + 20, 20, P(INK, .82 * k))
            for s, col in segs: x += text(c, s, x, yy, f, col, k)

def end_card(c, t, e0, rows, line1, line2, line2_col, follow_t, follow_y=1600, top_y=560):
    endk = eio(prog(t, e0, e0 + .6))
    if endk <= 0: return
    c.drawRect(skia.Rect.MakeWH(W, H), P(INK, .93 * endk))
    text(c, 'THE RULE', W / 2, top_y, F(INTER_BLK, 40), STACK, eout(prog(t, e0, e0 + .5)), 'c')
    for i, (key, kcol, desc, at) in enumerate(rows):
        y = top_y + 180 + i * 190
        k = eback(prog(t, at, at + .45)); a = eout(prog(t, at, at + .3))
        c.save(); c.translate(-80 * (1 - k), 0)
        rrect(c, 70, y - 74, 1010, y + 62, 30, P(kcol, .10 * a)); rrect(c, 70, y - 74, 1010, y + 62, 30, P(kcol, .8 * a, stroke=3))
        text(c, key, 110, y + 16, F(MONO_B, 50), kcol, a, glow=8)
        text(c, desc, 975, y + 14, F(INTER_B, 38), TXT, a, 'r'); c.restore()
    if line1:
        a2 = eout(prog(t, line1[1], line1[1] + .4))
        text(c, line1[0], W / 2, top_y + 180 + len(rows) * 190 + 40, F(INTER_B, 46), TXT, a2, 'c')
        if line2: text(c, line2, W / 2, top_y + 180 + len(rows) * 190 + 120, F(INTER_BLK, 64), line2_col, a2, 'c', glow=12)
    a3 = eout(prog(t, follow_t, follow_t + .4))
    text(c, 'Save this for your next interview', W / 2, follow_y, F(INTER_SB, 38), MUTED, a3, 'c')
    text(c, 'Follow for more Java in 60s', W / 2, follow_y + 60, F(INTER_B, 40), POOL, a3, 'c')

def overlay(c, real, dur):
    c.drawRect(skia.Rect.MakeWH(W, H), VIG)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 8), P('#FFFFFF', .08))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W * real / dur, 8), P(POOL, .9))
    fa = max(1 - prog(real, 0, .25), prog(real, dur - .6, dur))
    if fa > 0: c.drawRect(skia.Rect.MakeWH(W, H), P('#000000', fa))

def padlock(c, x, y, s, col, closed=1.0, a=1.0, glow=0.0, label=None, label_col=TXT):
    """Padlock centred on body centre x,y; s = body width."""
    if a <= 0.01 or s <= 0: return
    bw, bh = s, s * .78
    c.save(); c.translate(x, y)
    if glow > 0: rrect(c, -bw / 2 - 10, -bh / 2 - 10, bw / 2 + 10, bh / 2 + 10, bw * .2, P(col, .6 * glow * a, blur=18))
    lift = (1 - closed) * s * .28
    sh = skia.Path(); r = bw * .3
    sh.moveTo(-r, -bh / 2 + 2); sh.lineTo(-r, -bh / 2 - r * .6 - lift)
    sh.arcTo(skia.Rect.MakeLTRB(-r, -bh / 2 - r * 1.6 - lift, r, -bh / 2 + r * .4 - lift), 180, 180, False)
    sh.lineTo(r, -bh / 2 - r * .6 - lift + (1 - closed) * r * .9)
    c.drawPath(sh, P('#CBD5E1', a, stroke=max(4, s * .1)))
    rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, bw * .16, P(col, a))
    rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, bw * .16, P('#FFFFFF', .25 * a, stroke=2))
    if label: text(c, label, 0, s * .12, F(INTER_BLK, s * .3), label_col, a, 'c')
    else:
        c.drawCircle(0, -bh * .06, s * .07, P(INK, a)); rrect(c, -s * .03, -bh * .06, s * .03, bh * .2, 2, P(INK, a))
    c.restore()

def make_frame(draw, dur):
    surf = skia.Surface(W, H)
    def frame(u):
        c = surf.getCanvas(); c.clear(hexc('#000000')); draw(c, u); overlay(c, u, dur)
        return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    return frame

def to_audio(t): return t
