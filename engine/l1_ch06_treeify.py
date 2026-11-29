"""L1 ch06: Treeify. Verified on JDK 21 with 16 keys built from "Aa"/"BB" blocks (all hashCode -540425984):
default map: 8 entries -> cap 16, Node; 9 entries -> cap 32, Node (no tree below 64 buckets).
new HashMap<>(64): 9 entries -> TreeNode. Constants from OpenJDK 21: TREEIFY_THRESHOLD 8,
UNTREEIFY_THRESHOLD 6, MIN_TREEIFY_CAPACITY 64."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch06.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    past=w('past'), redblack=w('red'), log=w('logarithmic'), catch=w('catch'), built=w('built'), default=w('default'),
    e8=w('eight', after=w('default')), plain=w('plain'), e9=w('nine'), tree=w('tree', 2), instead=w('instead'),
    j32=w('thirty'), still=w('still', 2), why=w('why'), least=w('least'), s64=w('sixty'), resizes=w('resizes'),
    start=w('start'), c64=w('sixty', 2), ninth=w('ninth'), treenode=w('treenode'), shrinks=w('shrinks'),
    six=w('six', after=w('shrinks')), lst=w('list'), protects=w('protects'),
)
L = [
    ([('// 16 keys, one hashCode', MUTED)], (T['built'], T['built'] + 0.8)),
    ([('// AaAaAaAa, AaAaAaBB, ...', MUTED)], (T['built'] + 0.8, T['built'] + 1.6)),
    ([('var', KW2), (' m = ', ID), ('new', KW2), (' HashMap', KW), ('<>();', PUN)], (T['default'] - 0.5, T['default'] + 0.5)),
    ([('for', KW2), (' (i = ', ID), ('0', NUM), ('; i < ', ID), ('9', NUM), ('; i++)', ID)], (T['default'] + 0.6, T['default'] + 1.2)),
    ([('    m.', ID), ('put', FN), ('(keys[i], i);', PUN)], (T['default'] + 1.2, T['default'] + 1.6)),
    ([('var', KW2), (' t = ', ID), ('new', KW2), (' HashMap', KW), ('<>(', PUN), ('64', NUM), (');', PUN)], (T['start'], T['start'] + 0.9)),
]
CONS = [(T['e8'], [('8 keys: ', MUTED), ('cap 16  ', NUM), ('Node', TXT)]),
        (T['j32'], [('9 keys: ', MUTED), ('cap 32  ', NUM), ('Node', FALSEC)]),
        (T['treenode'], [('cap 64, 9 keys: ', MUTED), ('TreeNode', TRUEC)])]
SFX = [(0.1, 'swell'), (T['redblack'], 'pop2'), (T['catch'], 'tick'), (T['e8'], 'blip'), (T['e9'], 'pop'),
       (T['instead'], 'buzz'), (T['j32'], 'boom'), (T['s64'], 'ding'), (T['ninth'], 'pop'), (T['treenode'], 'found'),
       (T['six'], 'down')]
for toks, (a, b) in L:
    s = ''.join(x for x, _ in toks)
    for i, ch in enumerate(s):
        if ch != ' ': SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
CAPS = [
    (T['past'], T['catch'] - 0.2, [('Long chain -> ', TXT), ('red-black tree', FALSEC), (': O(log n)', TXT)]),
    (T['catch'], T['why'] - 0.2, [('9 colliding keys in a default map: ', TXT), ('still a chain', FALSEC)]),
    (T['why'], T['start'] - 0.2, [('Trees only from ', TXT), ('64 buckets', STACK), ('. Below that: resize', TXT)]),
    (T['start'], T['shrinks'] - 0.2, [('Capacity 64 + 9 keys = ', TXT), ('TreeNode', TRUEC)]),
    (T['shrinks'], DUR - 0.4, [('6 or fewer: ', TXT), ('back to a list', POOL)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]
# tree layout for 9 nodes (balanced), colours red/black like a red-black tree
TREE = [(0, 0, 'B'), (-1, 1, 'R'), (1, 1, 'R'), (-1.5, 2, 'B'), (-0.5, 2, 'B'), (0.5, 2, 'B'), (1.5, 2, 'B'), (-1.75, 3, 'R'), (-1.25, 3, 'R')]
PARENT = [None, 0, 0, 1, 1, 2, 2, 3, 3]

def chain_pos(i): return (SX0 + 70 + i * 88, 380)
def tree_pos(i):
    x, d, _ = TREE[i]; return ((SX0 + SX1) / 2 + x * 190, 260 + d * 120)

def draw_stage(c, t):
    chapter_card(c, t, 6, 'Treeify', 'When a chain becomes a tree', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    code_panel(c, t, L, a0, 'Treeify.java')
    console_panel(c, t, CONS, a0, run_at=T['e8'] - 0.3)

    # how many nodes are in the bucket, and are they a tree?
    if t < T['catch']:
        n = 8 if t < T['redblack'] else 9; morph = eio(prog(t, T['redblack'], T['redblack'] + 0.9)); cap = None
    elif t < T['start']:
        n = 2 + int(6 * prog(t, T['default'], T['e8'])) + (1 if t >= T['e9'] else 0); morph = 0.0
        cap = 32 if t >= T['j32'] else 16
    else:
        n = 9 if t >= T['ninth'] else 8; morph = eio(prog(t, T['treenode'], T['treenode'] + 0.9)); cap = 64
        if t >= T['six']: morph = 1 - eio(prog(t, T['six'], T['lst'] + 0.4)); n = int(lerp(9, 6, prog(t, T['shrinks'], T['six'])))
    sa = a0
    if t < T['catch']: sa *= 1 - prog(t, T['catch'] - 0.4, T['catch'])
    if T['catch'] <= t < T['start']: sa *= prog(t, T['built'], T['built'] + 0.4)

    rrect(c, SX0, 340, SX0 + 60, 420, 12, P(STACK, 0.35 * sa)); text(c, 'b', SX0 + 30, 390, F(MONO_B, 26), STACK, sa, 'c')
    pos = [(lerp(chain_pos(i)[0], tree_pos(i)[0], morph), lerp(chain_pos(i)[1], tree_pos(i)[1], morph)) for i in range(n)]
    for i in range(n):
        j = PARENT[i] if morph > 0.5 else (i - 1 if i else None)
        if j is not None and j < n:
            c.drawLine(pos[j][0] + 36, pos[j][1], pos[i][0] + 36, pos[i][1], P(HEAP, sa * 0.8, stroke=3))
    for i in range(n):
        col = (FALSEC if TREE[i][2] == 'R' else '#2A3656') if morph > 0.5 else PANEL
        c.drawCircle(pos[i][0] + 36, pos[i][1], 34, P(col, sa)); c.drawCircle(pos[i][0] + 36, pos[i][1], 34, P(HEAP, sa, stroke=3))
        text(c, str(i + 1), pos[i][0] + 36, pos[i][1] + 10, F(MONO_B, 28), TXT, sa, 'c')
    if t < T['catch']:
        la = sa * prog(t, T['log'], T['log'] + 0.4)
        pill(c, 'O(n)  ->  O(log n)', (SX0 + SX1) / 2, 760, F(MONO_B, 44), '#04201C', TRUEC, la, 'c', h=72, padx=30)
    if cap:
        pill(c, f'capacity {cap}', SX1, 220, F(MONO_B, 34), '#1B1300' if cap < 64 else '#04201C', STACK if cap < 64 else TRUEC, sa, 'r', h=60)
        if T['instead'] <= t < T['start']:
            text(c, 'resized, not a tree', SX1, 320, F(INTER_B, 34), FALSEC, sa * prog(t, T['instead'], T['instead'] + 0.3), 'r')
    # the constants card
    ka = a0 * fade(t, T['why'], T['start'], 0.4, 0.4)
    if ka > 0:
        rrect(c, SX0, 520, SX1, 860, 22, P(PANEL, ka)); rrect(c, SX0, 520, SX1, 860, 22, P(STACK, ka, stroke=3))
        text(c, 'OpenJDK 21  java.util.HashMap', SX0 + 30, 570, F(MONO_R, 24), MUTED, ka)
        for i, (name, v, at) in enumerate([('TREEIFY_THRESHOLD', '8', T['why']), ('MIN_TREEIFY_CAPACITY', '64', T['least']),
                                           ('UNTREEIFY_THRESHOLD', '6', T['resizes'])]):
            ia = ka * prog(t, at, at + 0.3)
            text(c, name, SX0 + 30, 640 + i * 70, F(MONO_B, 34), TXT, ia); text(c, v, SX1 - 40, 640 + i * 70, F(MONO_B, 34), STACK, ia, 'r')
    pa = a0 * prog(t, T['protects'], T['protects'] + 0.4)
    if pa > 0: text(c, 'Defence against keys built to collide', (SX0 + SX1) / 2, 820, F(INTER_B, 34), TRUEC, pa, 'c')

finish(draw_stage, DUR, chapter_label='06 · TREEIFY', caps=CAPS)
