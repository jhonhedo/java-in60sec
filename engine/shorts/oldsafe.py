"""Old Ep 1-3 look, Instagram-safe layout helpers (text between y=250 and y=1560)."""
import math
from base import *

HDY = 230      # header offset into the safe area
CAP_Y = 1500   # caption pill
S0 = 470       # first content row below the header

def panel(c, top, fname, lines, a, fs=30, lh=56, hl=None, hl_col=None, typed=None, t=0.0, start_line=1, numbers=None):
    """Static (or typed) code panel. lines: list of token lists. hl: (line, prefix_text, word).
    typed: list of (t0, t1) per line -> characters appear over that range."""
    if a <= 0: return top
    bot = top + 76 + lh * len(lines)
    rrect(c, 50, top, 1030, bot, 28, P(PANEL, .92 * a)); rrect(c, 50, top, 1030, bot, 28, P('#2A3654', a, stroke=2))
    for i, col in enumerate(['#FF5F57', '#FEBC2E', '#28C840']): c.drawCircle(88 + i * 30, top + 36, 9, P(col, a))
    text(c, fname, 540, top + 45, F(INTER_SB, 24), MUTED, a, 'c')
    fm = F(MONO_B, fs)
    for i, toks in enumerate(lines):
        y = top + 100 + i * lh
        n = 999
        if typed:
            r = typed[i]
            if t < r[0]: continue
            n = int(len(txt(toks)) * prog(t, *r) + 1e-6)
        text(c, str(numbers[i]) if numbers else str(i + start_line), 104 if (start_line < 10 and not numbers) else 116, y, F(MONO_R, fs - 5), MUTED, a, 'r')
        x = tokens_draw(c, toks, n, 132, y, fm, a)
        if typed and n < len(txt(toks)) and int(t * 4) % 2 == 0: rrect(c, x + 3, y - fs + 2, x + 7, y + 8, 2, P(POOL, a))
    if hl:
        i, pre, word = hl; y = top + 100 + i * lh
        x0 = 132 + fm.measureText(pre)
        rrect(c, x0 - 4, y - fs - 4, x0 + fm.measureText(word) + 4, y + 12, 8, P(hl_col, a, stroke=3))
    return bot

def console(c, top, title, rows, a, col=TRUEC, fs=32, lh=48, min_rows=0):
    """rows: list of (text, colour, appear_t, t) ... simplified: (text, colour, alpha)."""
    if a <= 0: return top
    h = 70 + lh * max(len(rows), min_rows)
    rrect(c, 50, top, 1030, top + h, 24, P('#06101C', .95 * a)); rrect(c, 50, top, 1030, top + h, 24, P(col, .7 * a, stroke=2))
    text(c, title, 84, top + 44, F(INTER_SB, 24), MUTED, a)
    for i, (s, cc, al) in enumerate(rows):
        if al > 0: text(c, s, 84, top + 96 + i * lh, F(MONO_B, fs), cc, a * al)
    return top + h

def strike(c, x0, x1, y, p, col, a):
    if p > 0: c.drawLine(x0, y, x0 + (x1 - x0) * p, y, P(col, a, stroke=6))
