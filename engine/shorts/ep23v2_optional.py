"""Ep23 v2: same visuals as ep23_optional.py, re-timed to the re-voiced narration (eps/ep23v2/voice.mp3),
where NullPointerException / orElse / orElseGet / ofNullable are spoken as plain words.
Anchors = word-by-word pairs of the two alignments; between anchors time is linear."""
import os, sys, re, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep23_optional as v1
from oldsafe import *

def _words(p):
    out = []
    for tok in open(p).read().split():
        w, t = tok.rsplit('@', 1); out.append((re.sub(r'\(\d\)', '', w), float(t)))
    return out
_root = os.environ.get('EP23_ALIGN_DIR', '/home/claude/eps')
old = _words(f'{_root}/ep23/words.txt'); new = _words(f'{_root}/ep23v2/words.txt')
MERGE = [(('null', 'pointer', 'exception'), 'nullpointerexception'), (('or', 'else', 'get'), 'orelseget'), (('or', 'else'), 'orelse'), (('of', 'nullable'), 'ofnullable')]
merged, i = [], 0
while i < len(new):
    for seq, rep in MERGE:
        if tuple(w for w, _ in new[i:i + len(seq)]) == seq: merged.append((rep, new[i][1])); i += len(seq); break
    else: merged.append(new[i]); i += 1
assert [w for w, _ in merged] == [w for w, _ in old], 'word lists differ'
OA = [0.0] + [t for _, t in old] + [v1.DUR]
NA = [0.0] + [t for _, t in merged] + [41.4 + (v1.DUR - 42.03)]
def _map(t, src, dst):
    k = max(1, min(bisect.bisect_right(src, t), len(src) - 1))
    a, b = src[k - 1], src[k]
    return dst[k - 1] + (dst[k] - dst[k - 1]) * ((t - a) / (b - a) if b > a else 0)
DUR = round(NA[-1], 2)
SFX = [(_map(t, OA, NA), s) for t, s in v1.SFX]
CAPS, BEAT = v1.CAPS, v1.BEAT
def draw(c, t): v1.draw(c, _map(t, NA, OA))
frame = make_frame(draw, DUR)
