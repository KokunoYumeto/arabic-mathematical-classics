# -*- coding: utf-8 -*-
"""g_even.py: tables whose columns run evenly (equations, latitudes, stations, velocities). al-Biruni often calculated every sixth or third line and divided the rest evenly, so that the differences stay the same for a few lines.
For every number the neighbors predict it in several ways (the line through the two before, the two after, the middle, two curves); a reading (print, manuscript, a mixture of their places, the letters with the dots set otherwise) is
right when one of these predictions meets it as closely as the predictions meet the rest of the column. Writes groups/NAME.tsv and lists what neither copy has.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, statistics as st, sys; import rel; from rel import *; import model
near_letters = best.near_letters
def seq(tables, col, w, blocks=1, size=0, rows=None):      # the numbers of a column through several tables: first block of all tables, then the next
    L = [(n,) + r for n in tables for r in cells(n) if len(r[3]) >= col - 1 + w]
    return [Num(n, k, p, l, c, col + b * size, w) for b in range(blocks) for n, k, p, l, c in L if not rows or rows(n, k, b)]
P = {'before': lambda v, i: 2 * v[i - 1] - v[i - 2], 'after': lambda v, i: 2 * v[i + 1] - v[i + 2], 'middle': lambda v, i: (v[i - 1] + v[i + 1]) / 2, 'curve': lambda v, i: (-v[i - 2] + 4 * v[i - 1] + 4 * v[i + 1] - v[i + 2]) / 6, 'curve3': lambda v, i: (v[i - 3] - 6 * v[i - 2] + 15 * v[i - 1] + 15 * v[i + 1] - 6 * v[i + 2] + v[i + 3]) / 20}
def even(name, L, full=0, ring=False, show=True, rounds=8, limit=3.6):
    n = len(L); v = {}
    for i, s in enumerate(L): v[i] = s.v if s.v is not None else None
    def get(i): return v.get(i % n if ring else i)
    class V(dict):
        def __missing__(s, i): x = get(i); return x if x is not None else (_ for _ in ()).throw(KeyError(i))
    X = V()
    def preds(i):
        o = {}
        for k, f in P.items():
            try:
                y = f(X, i)
                if full:      # numbers that begin again after 360 degrees
                    b = get(i); q = []
                    class Y(dict):
                        def __missing__(s, j): z = get(j); 
                    vv = {j: get(i + j) for j in range(-3, 4)}
                    if any(vv[j] is None for j in vv if j and abs(j) <= (3 if k == 'curve3' else 2 if k == 'curve' else 1) or (k == 'before' and j in (-1, -2)) or (k == 'after' and j in (1, 2))): continue
                    a = vv[-1] if vv[-1] is not None else vv[1]; W = {i + j: (z if z is None else a + model_wrap(z - a, full)) for j, z in vv.items()}; y = f(W, i) % full
                o[k] = y
            except (KeyError, TypeError): pass
        return o
    d = lambda a, b: abs(model_wrap(a - b, full)) if full else abs(a - b)
    for r in range(rounds):
        PR = [preds(i) for i in range(n)]; E = {k: [d(v[i], PR[i][k]) if v[i] is not None and k in PR[i] else None for i in range(n)] for k in P}; ch = 0; sc = {}
        for k in P:
            for i in range(n):
                w = sorted(x for x in E[k][max(0, i - 14):i + 15] if x is not None); sc[k, i] = max(w[len(w) // 2] * 1.6 if w else 9, .8)
        bad = [(min((d(v[i], y) / sc[k, i] for k, y in PR[i].items()), default=0) if v[i] is not None else 99, i) for i in range(n)]
        order = sorted(range(n), key=lambda i: -bad[i][0]); touched = set()
        for i in order:
            s = L[i]; p_ = preds(i)
            if not p_: continue
            if any(j in touched for j in range(i - 3, i + 4)): continue      # neighbors changed in this round: look again next time
            m = lambda x: min(d(x, y) / sc[k, i] for k, y in p_.items()); C = [(m(x), 0 if x == s.mv == s.pv else .3 if x == s.mv else .35 if x == s.pv else .6, x, 'c') for x in s.cand] + [(m(x), 1.0 + .3 * k, x, 'd') for k, x in model.dots(s)]
            C = [c for c in C if c[0] <= limit]
            if C: b = min(C, key=lambda c: (c[0] + c[1] * 1.0)); x, src = b[2], b[3]
            else:
                y = p_.get('curve', p_.get('middle', next(iter(p_.values())))); x, src = int(round(y)), 'r'
                Z = [(m(q), q) for q, _ in lookalike(s) if m(q) <= 1.6]
                if Z: x = min(Z)[1]; src = 'l'
            if x != v[i]: v[i] = x; s.v = x; ch += 1; touched.add(i)
            s.src = src
        if not ch: break
    c = collections.Counter({'c': 'mixed', 'd': 'dots', 'l': 'letter', 'r': 'neither'}[s.src] if s.v not in (s.mv, s.pv) or s.src in 'dlr' else 'both' if s.mv == s.pv else 'manuscript' if s.v == s.mv else 'print' for s in L)
    print('%-26s %4d' % (name, n), dict(c))
    if show:
        for i, s in enumerate(L):
            if s.src in 'lr' or s.v is None: print('     line %d P%04d row %d col %d: print %s manuscript %s -> %s %s | before %s after %s' % (i + 1, s.n, s.k, s.c, s.pv is not None and split(s.pv, s.w), s.mv is not None and split(s.mv, s.w), s.v is not None and split(s.v, s.w), {'l': 'a letter of like shape', 'r': '(neighbors)'}[s.src] if s.src in 'lr' else '', get(i - 1) is not None and split(get(i - 1), s.w), get(i + 1) is not None and split(get(i + 1), s.w)))
    return L
def model_wrap(x, full): return (x + full / 2) % full - full / 2
PAIRS = ('جح', 'ده', 'وز', 'كل', 'كم', 'دو', 'هو', 'بن', 'طح', 'لن', 'دز', 'هح')      # units and tens that are taken for each other: 3 8, 4 5, 6 7, 20 30, 20 40, 4 6, 5 6, 2 50, 9 8, 30 50, 4 7, 5 8
def lookalike(s, lost=False):
    if hasattr(s, 'raw'): return {(s.conv(z), i) for z, i in lookalike(s.raw, lost)}
    return lookalike_(s, lost)
def lookalike_(s, lost=False):      # one letter of one place exchanged for one of like shape; lost: or one letter of two left out
    out = set()
    for v in s.cand:
        p_ = split(v, s.w)
        for i, x in enumerate(p_):
            Y = {y for y, _ in near_letters(AB(x))}; t_, u_ = x // 10 * 10, x % 10
            for a in PAIRS:
                A_, B_ = (best.tab.num(z) for z in a)
                for q, r in ((A_, B_), (B_, A_)):
                    if q == u_ and r < 10: Y.add(t_ + r)
                    if q == t_ and r >= 10: Y.add(r + u_)
            if lost: Y |= {x + k for k in range(1, 10)} if u_ == 0 and x else set(); Y |= {x + k for k in (10, 20, 30, 40, 50)} if 0 < x < 10 else set()
            if lost and t_ and u_ and x < 100: Y |= {t_, u_}
            for y in Y:
                if i and y >= 60: continue
                z = 0
                for t in p_[:i] + [y] + p_[i + 1:]: z = z * 60 + t
                out.add((z, i))
    return out
def AB(n):
    if n == 0: return '٠'
    if n >= 100: return {1: 'ق', 2: 'ر', 3: 'ش'}[n // 100] + (AB(n % 100) if n % 100 else '')
    return ('' if n < 10 else ' يكلمنسعفص'[n // 10]) + ('' if n % 10 == 0 else ' ابجدهوزحط'[n % 10])
