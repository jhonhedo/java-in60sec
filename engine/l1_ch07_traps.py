"""L1 ch07: Three traps. Verified on JDK 21: null key spreads to 0, get(null) = "x".
List key: [1].hashCode() = 32 -> bucket 0; after add(2), [1, 2].hashCode() = 994 -> bucket 2;
get = null, containsKey = false, size = 1, entry still stored in bucket 0."""
from wide import *

LEAD = 2.0
w = Words('l1_text/ch07.json', LEAD)
DUR = round(w.end + 1.2, 2)
BEAT = (LEAD, DUR - 1)

T = dict(
    t1=w('trap'), null=w('null'), zero=w('zero'), z2=w('zero', 2), t2=w('trap', 2), lst=w('list'), added=w('added'),
    changed=w('changed'), get=w('get'), cnull=w('null', 3), ck=w('containskey'), size=w('size'), lost=w('lost'),
    immut=w('immutable'), t3=w('trap', 3), notsafe=w('thread'), two=w('two', after=w('safe')), lose=w('lose'),
    loop=w('loop'), cpu=w('cpu'), fixed=w('fixed'), chm=w('concurrenthashmap'), ep7=w('episode'),
)
L1 = [([('m.', ID), ('put', FN), ('(', PUN), ('null', KW2), (', ', PUN), ('"x"', STR), (');', PUN)], (T['null'], T['null'] + 0.8)),
      ([('m.', ID), ('get', FN), ('(', PUN), ('null', KW2), (');', PUN)], (T['zero'], T['zero'] + 0.6))]
L2 = [([('var', KW2), (' key = ', ID), ('new', KW2), (' ArrayList', KW), ('<>(', PUN)], (T['lst'], T['lst'] + 0.6)),
      ([('    List.', KW), ('of', FN), ('(', PUN), ('1', NUM), ('));', PUN)], (T['lst'] + 0.6, T['lst'] + 0.9)),
      ([('m.', ID), ('put', FN), ('(key, ', PUN), ('"found"', STR), (');', PUN)], (T['lst'] + 0.9, T['added'] - 0.1)),
      ([('key.', ID), ('add', FN), ('(', PUN), ('2', NUM), (');', PUN)], (T['added'], T['added'] + 0.6)),
      ([('m.', ID), ('get', FN), ('(key);', PUN)], (T['get'], T['get'] + 0.4))]
L3 = [([('// two threads, one HashMap', MUTED)], (T['two'], T['two'] + 0.8)),
      ([('t1: m.', ID), ('put', FN), ('(', PUN), ('"a"', STR), (', ', PUN), ('1', NUM), (');', PUN)], (T['two'] + 0.8, T['two'] + 1.4)),
      ([('t2: m.', ID), ('put', FN), ('(', PUN), ('"b"', STR), (', ', PUN), ('2', NUM), (');', PUN)], (T['two'] + 1.4, T['two'] + 2.0)),
      ([('', ID)], (T['chm'], T['chm'])),
      ([('new', KW2), (' ConcurrentHashMap', KW), ('<>()', PUN)], (T['chm'], T['chm'] + 0.9))]
C1 = [(T['z2'], [('get(null) = ', MUTED), ('"x"', STR)]), (T['z2'] + 0.3, [('bucket ', MUTED), ('0', NUM)])]
C2 = [(T['cnull'], [('get = ', MUTED), ('null', FALSEC)]), (T['ck'], [('containsKey = ', MUTED), ('false', FALSEC)]),
      (T['size'], [('size = ', MUTED), ('1', NUM)])]
SFX = [(0.1, 'swell'), (T['t1'], 'pop'), (T['z2'], 'blip'), (T['t2'], 'pop'), (T['changed'], 'whoosh'), (T['cnull'], 'buzz'),
       (T['ck'], 'buzz'), (T['size'], 'tick'), (T['lost'], 'down'), (T['t3'], 'pop'), (T['lose'], 'buzz'), (T['loop'], 'scan'),
       (T['chm'], 'ding'), (T['ep7'], 'tick')]
for lines in (L1, L2, L3):
    for toks, (a, b) in lines:
        s = ''.join(x for x, _ in toks)
        for i, ch in enumerate(s):
            if ch != ' ' and b > a: SFX.append((a + (i + 1) / len(s) * (b - a), 'key'))
CAPS = [
    (T['t1'], T['t2'] - 0.2, [('Trap 1: ', FALSEC), ('null', KW2), (' key lives in ', TXT), ('bucket 0', STACK)]),
    (T['t2'], T['t3'] - 0.2, [('Trap 2: ', FALSEC), ('mutable keys', TXT), (' get lost', FALSEC)]),
    (T['t3'], T['chm'] - 0.2, [('Trap 3: HashMap is ', FALSEC), ('not thread-safe', TXT)]),
    (T['chm'], DUR - 0.4, [('Shared map? ', TXT), ('ConcurrentHashMap', TRUEC)]),
]

SX0, SX1 = STAGE_R[0], STAGE_R[2]

def trap_title(c, n, s, a):
    pill(c, f'TRAP {n}', SX0, 190, F(INTER_BLK, 28), '#2A0A0A', FALSEC, a, h=54)
    text(c, s, SX0 + 160, 228, F(INTER_B, 40), TXT, a)

def draw_stage(c, t):
    chapter_card(c, t, 7, 'Three traps', 'null keys, mutable keys, threads', rng=(0, LEAD + 0.3))
    if t < LEAD - 0.2: return
    a0 = prog(t, LEAD - 0.2, LEAD + 0.2)
    p1 = a0 * fade(t, LEAD - 0.2, T['t2'], 0.4, 0.4)
    p2 = a0 * fade(t, T['t2'], T['t3'], 0.4, 0.4)
    p3 = a0 * fade(t, T['t3'], DUR + 1, 0.4, 0.4)
    for lines, cons, pa, ttl, run in ((L1, C1, p1, 'NullKey.java', T['z2'] - 0.3), (L2, C2, p2, 'MutableKey.java', T['cnull'] - 0.3),
                                      (L3, [], p3, 'Threads.java', None)):
        if pa > 0:
            code_panel(c, t, lines, pa, ttl)
            console_panel(c, t, cons, pa, run_at=run)

    if p1 > 0:
        trap_title(c, 1, 'null keys', p1)
        xs = buckets(c, SX0 + 20, 360, 8, cell=88, gap=16, a=p1, hi={0} if t >= T['z2'] else None)
        na = p1 * eback(prog(t, T['zero'], T['zero'] + 0.5))
        if na > 0: node_card(c, xs[0] - 44, 520, 'null', '"x"', KW2, min(1, na), w=230, hash_txt='hash 0')
        if t >= T['zero']: arrow(c, (xs[0], 516), (xs[0], 452), STACK, eio(prog(t, T['zero'], T['zero'] + 0.4)), p1, w=4)

    if p2 > 0:
        trap_title(c, 2, 'mutable keys', p2)
        xs = buckets(c, SX0 + 20, 360, 8, cell=88, gap=16, a=p2, hi={0, 2} if t >= T['get'] else {0})
        ch = t >= T['changed']
        text(c, '[1].hashCode() = 32  ->  bucket 0', SX0 + 20, 300, F(MONO_B, 28), TXT, p2 * (1 - prog(t, T['changed'], T['changed'] + 0.3)))
        if ch: text(c, '[1, 2].hashCode() = 994  ->  bucket 2', SX0 + 20, 300, F(MONO_B, 28), FALSEC, p2 * prog(t, T['changed'], T['changed'] + 0.3))
        node_card(c, xs[0] - 44, 520, '[1, 2]' if t >= T['added'] else '[1]', '"found"', POOL, p2 * prog(t, T['lst'] + 0.9, T['lst'] + 1.3),
                  w=230, dim=t >= T['lost'])
        if t >= T['get']:
            ga = p2 * prog(t, T['get'], T['get'] + 0.4)
            arrow(c, (xs[2], 300 + 20), (xs[2], 356), FALSEC, eio(prog(t, T['get'], T['get'] + 0.4)), p2, w=4)
            text(c, 'get() looks here: empty', xs[2] + 30, 575, F(INTER_SB, 28), FALSEC, ga, 'l')
        if t >= T['lost']:
            la = p2 * prog(t, T['lost'], T['lost'] + 0.4)
            text(c, 'still here, never found', xs[0] - 44, 660, F(INTER_B, 30), FALSEC, la)
        ia = p2 * prog(t, T['immut'], T['immut'] + 0.4)
        if ia > 0: pill(c, 'Use immutable keys: String, Integer, records', SX0 + 20, 760, F(INTER_SB, 30), '#04201C', TRUEC, ia, h=62)

    if p3 > 0:
        trap_title(c, 3, 'threads', p3)
        xs = buckets(c, SX0 + 20, 560, 8, cell=88, gap=16, a=p3, hi={3} if t >= T['lose'] else None, hi_col=FALSEC)
        for k, (nm, col, x0) in enumerate((('T1', BLUE, SX0 + 120), ('T2', HEAP, SX0 + 560))):
            ta = p3 * prog(t, T['two'] + 0.2 * k, T['two'] + 0.4 + 0.2 * k)
            pill(c, nm, x0, 320, F(MONO_B, 34), '#0A0F1E', col, ta, h=60)
            arrow(c, (x0 + 40, 384), (xs[3], 552), col, eio(prog(t, T['two'] + 0.6, T['lose'])), ta, w=5, bend=0.1 if k else -0.1)
        if T['lose'] <= t < T['loop']:
            la = p3 * eback(prog(t, T['lose'], T['lose'] + 0.4))
            text(c, 'lost update', xs[3], 700, F(INTER_BLK, 40), FALSEC, min(1, la), 'c', glow=10)
        oa = p3 * fade(t, T['loop'], T['chm'], 0.3, 0.3)
        if oa > 0:
            text(c, 'Java 7: resize loop, CPU at 100%', SX0 + 20, 780, F(INTER_B, 32), FALSEC, oa)
            text(c, 'Java 8+: no loop, still not safe', SX0 + 20, 830, F(INTER_B, 32), STACK, oa * prog(t, T['fixed'], T['fixed'] + 0.3))
        ca = p3 * prog(t, T['chm'], T['chm'] + 0.4)
        if ca > 0:
            pill(c, 'ConcurrentHashMap', SX0 + 20, 740, F(MONO_B, 40), '#04201C', TRUEC, ca, h=72, padx=30)
            ea = p3 * prog(t, T['ep7'], T['ep7'] + 0.3)
            text(c, 'Why: Episode 7 Short', SX0 + 20, 850, F(INTER_SB, 30), MUTED, ea)

finish(draw_stage, DUR, chapter_label='07 · THREE TRAPS', caps=CAPS)
