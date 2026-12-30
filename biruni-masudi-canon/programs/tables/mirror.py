# -*- coding: utf-8 -*-
"""mirror.py: columns in which every number stands twice or four times, because the table is symmetric (f(a) = f(b), or f(a) + f(b) = a constant). The images are witnesses for each other: a reading that the image has too is right;
where none agree, the evenness of the column decides (g_even.py), and the image tells whether al-Biruni's own table had the number.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, statistics as st; from g_even import *
def settle(name, L, sym, full=0, ring=False, start=True, show=True, quiet=0):
    """sym: functions a -> (b, c): f(a) = f(b) if c is None, f(a) = c - f(b) otherwise (lines counted from 1; b may be None)"""
    n = len(L)
    if start: even(name, L, full, ring, show=False)
    first = [s.v for s in L]; V = lambda b, c, x: x if c is None else c - x; changed = []; open_ = []
    for a in range(1, n + 1):
        s = L[a - 1]; W = collections.Counter(); own = {}
        for x, w in ((s.mv, 1.1), (s.pv, 1.0)):
            if x is not None: W[x] += w; own.setdefault(x, 0)
        for x in s.cand: W[x] += 0
        im = []
        for f in sym:
            b, c = f(a)
            if b is None or not 1 <= b <= n or b == a: continue
            t = L[b - 1]
            for x, w in ((t.mv, 1.1), (t.pv, 1.0)):
                if x is not None: W[V(b, c, x)] += w
            im.append((b, V(b, c, first[b - 1]) if first[b - 1] is not None else None))
        # evenness: the choice of g_even for this line and for its images
        E = collections.Counter([first[a - 1]] + [x for _, x in im]); E.pop(None, None)
        for x, k in E.items(): W[x] += .8 * k
        if not W: continue
        top = W.most_common(); x = max(top, key=lambda q: (q[1], q[0] == s.mv, q[0] == s.pv))[0]; second = max([q[1] for q in top if q[0] != x], default=0)
        if W[x] - second < 1.0 and s.v is not None: open_.append((a, x, dict(W))); x = first[a - 1] if W[first[a - 1]] >= W[x] - .5 else x
        if x != s.v: changed.append((a, s.v, x, dict(W)))
        s.v = x; s.src = 'c' if x in s.cand else 'i' if any(x == V(b, c, y) for f in sym for b, c in [f(a)] if b and 1 <= b <= n for y in (L[b - 1].mv, L[b - 1].pv) if y is not None) else s.src if s.src in 'dl' and x == first[a - 1] else 'r'
    # second pass: images must be equal; if not, list them
    uneq = []
    for a in range(1, n + 1):
        for f in sym:
            b, c = f(a)
            if b and a < b <= n and L[a - 1].v is not None and L[b - 1].v is not None and L[a - 1].v != V(b, c, L[b - 1].v): uneq.append((a, b, L[a - 1].v, V(b, c, L[b - 1].v)))
    c = collections.Counter('both' if s.pv == s.mv == s.v else 'manuscript' if s.v == s.mv else 'print' if s.v == s.pv else 'mixed' if s.v in s.cand else {'i': 'image', 'd': 'dots', 'l': 'letter'}.get(s.src, 'neither') for s in L)
    print('%-26s %4d' % (name, n), dict(c), '| images that differ', len(uneq), '| close votes', len(open_))
    if show:
        w = L[0].w
        for a, s in enumerate(L, 1):
            if s.v not in s.cand: print('     line %d P%04d row %d col %d: print %s manuscript %s -> %s (%s)' % (a, s.n, s.k, s.c, s.pv is not None and split(s.pv, w), s.mv is not None and split(s.mv, w), s.v is not None and split(s.v, w), {'i': 'its image has it', 'd': 'dots', 'l': 'a letter of like shape'}.get(s.src, 'neighbors')))
        for a, b, x, y in uneq[:60]: print('     images differ: line %d %s | line %d %s   evenness %s / %s' % (a, split(x, w), b, split(y, w), [round(z, 2) for z in rough(L, a - 1, full, x)], [round(z, 2) for z in rough(L, a - 1, full, y)]))
    return L
def rough(L, i, full, x):      # how far x lies from what its neighbors predict
    v = {j: (L[(i + j) % len(L)].v if 0 <= i + j < len(L) else None) for j in range(-3, 4)}; o = []
    for f in P.values():
        try: y = f({k: z for k, z in v.items() if z is not None}, 0); o.append(x - y)
        except KeyError: pass
    return o
