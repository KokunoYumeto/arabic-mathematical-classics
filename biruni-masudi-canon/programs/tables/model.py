# -*- coding: utf-8 -*-
"""model.py: a column whose numbers follow a formula. fit(): the parameters by least squares, wrong numbers left out step by step; settle(): for every number the reading (print, manuscript, or a mixture of their places) that is
nearest to the formula; where both copies are far from it, the number that the relations to its neighbors give, or the calculated one.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, statistics as st; from rel import split
def fit(V, f, p0, step, rounds=6, cut=4.5):
    """V: {i: [candidate values]}; f(i, *p) -> value; returns p, sigma"""
    import itertools
    p = list(p0); use = None; sig = None
    near = lambda i, q: min(V[i], key=lambda v: abs(v - f(i, *q)))
    for r in range(rounds):
        D = {i: near(i, p) - f(i, *p) for i in V if V[i]}; m = st.median(abs(x) for x in D.values()) or .3; sig = m * 1.483; use = [i for i, x in D.items() if abs(x) <= max(cut * sig, 1.5)]
        # Gauss-Newton with numerical derivatives
        for _ in range(4):
            n = len(p); J = []; y = []
            for i in use:
                b = f(i, *p); J.append([(f(i, *[p[k] + (step[k] if k == q else 0) for k in range(n)]) - b) / step[q] for q in range(n)]); y.append(near(i, p) - b)
            A = [[sum(a[r_] * a[c] for a in J) for c in range(n)] + [sum(a[r_] * t for a, t in zip(J, y))] for r_ in range(n)]
            for c in range(n):
                k = max(range(c, n), key=lambda q: abs(A[q][c]))
                if abs(A[k][c]) < 1e-30: continue
                A[c], A[k] = A[k], A[c]
                for q in range(n):
                    if q != c: z = A[q][c] / A[c][c]; A[q] = [u - z * w for u, w in zip(A[q], A[c])]
            p = [p[c] + (A[c][n] / A[c][c] if abs(A[c][c]) > 1e-30 else 0) for c in range(n)]
    return p, sig, use
def dots(s):      # the same letters with the dots set otherwise: 10 to 19 and 50 to 59 look alike without them
    import itertools
    out = set()
    for v in s.cand:
        P = split(v, s.w); o = [[x] + ([x + 40] if 10 <= x <= 19 else [x - 40] if 50 <= x <= 59 else []) for x in P]
        for q in itertools.product(*o):
            if list(q) != P: z = 0; [z := z * 60 + x for x in q]; out.add((sum(a != b for a, b in zip(q, P)), z))
    return sorted(out)
def settle(N, g, tol, give=None):
    """N: {key: Num}; g(key) -> number of the formula; tol: how far a right number may lie from it; give(key) -> list of numbers that relations to neighbors give"""
    out = []
    for a, s in N.items():
        want = g(a)
        if want is None: continue
        C = sorted(s.cand, key=lambda v: (abs(v - want) > tol, 0 if abs(v - want) <= tol and v == s.mv == s.pv else 1, abs(v - want))); t = tol(a) if callable(tol) else tol
        if C and abs(C[0] - want) <= t: s.v = C[0]; s.src = 'c'; continue
        G = [x for x in (give(a) if give else []) if abs(x - want) <= t]; E = [(sum(abs(z - x) for x in G), k, abs(z - want), z) for k, z in dots(s) if abs(z - want) <= t]
        if E: s.v = min(E)[3]; s.src = 'd'; continue
        s.v = int(round(G[0] if G else want)); s.src = 'r'; out.append((a, s, want, bool(G)))
    return out
def tell(N, out, one=1):
    c = collections.Counter('neither' if s.src == 'r' else 'dots' if s.src == 'd' else 'both' if s.pv == s.mv else 'manuscript' if s.v == s.mv else 'print' if s.v == s.pv else 'mixed' for s in N.values()); print(dict(c))
    for a, s, want, G in out: print('   ', a, 'P%04d row %d col %d: print %s manuscript %s -> %s%s' % (s.n, s.k, s.c, s.pv is not None and split(s.pv, s.w), s.mv is not None and split(s.mv, s.w), split(s.v, s.w), '' if G else ' (calculated)'))
