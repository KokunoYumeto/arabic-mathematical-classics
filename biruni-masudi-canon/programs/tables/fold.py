# -*- coding: utf-8 -*-
"""fold.py: columns in which every number stands two or four times, because the table is symmetric: f(a) = f(b), or f(a) + f(b) = a constant. All places of one number are taken together: the readings of print and manuscript at every one
of them are candidates; the right one runs evenly with its neighbors and is attested most often. So a slip of a copyist (it is in one place) and a slip of the author (it is in all) can be told apart.
Works for tables without symmetry too (sym = []).      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, itertools, statistics as st; from pathlib import Path; from g_even import *
DROP = {}      # (name, line): reason, for numbers that must not be used
def fold(name, L, sym=(), full=0, ring=False, show=True, rounds=12, weight=.55, floor=.8, listed=3.0, fix=None, extra=None):
    n = len(L); w = L[0].w; O = {}; orb = []
    for a in range(1, n + 1):      # the places of one number: (line, sign, constant): value there = constant + sign * value here
        if a in O: continue
        k = len(orb); mem = {a: (1, 0)}; todo = [a]
        while todo:
            x = todo.pop(); s, c = mem[x]
            for f in sym:
                b, q = f(x)
                if b is None or not 1 <= b <= n or b in mem: continue
                mem[b] = (s, c) if q is None else (-s, q - c); todo.append(b)      # f(b) = q - f(x)
        orb.append(mem); [O.__setitem__(x, k) for x in mem]
    att = []      # reading -> weight, for the first place of each group
    for mem in orb:
        A = collections.Counter(); weak = {}
        for x, (s, c) in mem.items():
            t = L[x - 1]
            for v, g in ((t.mv, 1.1), (t.pv, 1.0)):
                if v is not None: A[(v - c) * s] += g
            for v in t.cand: A[(v - c) * s] += .1
            for k, v in model.dots(t): weak[(v - c) * s] = max(weak.get((v - c) * s, -9), .55 - .25 * k)
        for v, g in weak.items():
            if v not in A: A[v] = g
            else: A[v] += .3 * max(g, 0)
        att.append(A)
    for a, v, g in (extra or ()):      # what other columns say about a number: (line, value, weight)
        s, c = orb[O[a]][a]; att[O[a]][(v - c) * s] += g
    hold = {}
    for a, v in (fix or {}).items(): s, c = orb[O[a]][a]; hold[O[a]] = (v - c) * s
    cur = [hold.get(k, max(A, key=lambda v: A[v]) if A else None) for k, A in enumerate(att)]
    val = lambda x: None if cur[O[x]] is None else cur[O[x]] * orb[O[x]][x][0] + orb[O[x]][x][1]
    def get(i):
        if ring: i = (i - 1) % n + 1
        return val(i) if 1 <= i <= n else None
    d = (lambda a, b: abs(model_wrap(a - b, full))) if full else (lambda a, b: abs(a - b))
    def preds(a, x=None):
        o = {}; v = {j: get(a + j) for j in range(-3, 4)}
        if x is not None:
            for j in list(v):
                q = a + j
                if ring: q = (q - 1) % n + 1
                if 1 <= q <= n and O[q] == O[a]: s, c = orb[O[a]][q]; s0, c0 = orb[O[a]][a]; v[j] = ((x - c0) * s0) * s + c
        if full:
            b = next((v[j] for j in (-1, 1, -2, 2) if v[j] is not None), None)
            if b is None: return o
            v = {j: None if y is None else b + model_wrap(y - b, full) for j, y in v.items()}
        for k, f in P.items():
            try: o[k] = f(v, 0)
            except TypeError: pass
        return o
    sc = {}
    def scales():
        for k in P:
            E = []
            for a in range(1, n + 1):
                p = preds(a); E.append(d(val(a), p[k]) if k in p and val(a) is not None else None)
            for a in range(1, n + 1):
                r = [E[(i - 1) % n] if ring else (E[i - 1] if 1 <= i <= n else None) for i in range(a - 12, a + 13)]; r = sorted(x for x in r if x is not None); sc[k, a] = max(r[int(len(r) * .5)] * 1.7 if r else 9, floor)
    def m(a, x):
        p = preds(a, x); return min((d(x, y) / sc[k, a] for k, y in p.items()), default=0)
    for r in range(rounds):
        scales(); ch = 0; B = [(m(next(iter(mem)), val(next(iter(mem)))) if cur[k] is not None else 99, k) for k, mem in enumerate(orb)]; touched = set()
        for q, k in sorted(B, reverse=True):
            mem = orb[k]; a = next(iter(mem))
            if any(((a + j - 1) % n + 1 if ring else a + j) in touched for j in range(-3, 4)): continue
            C = [(min(m(a, v), 7) - weight * min(g, 4.4), -g, v) for v, g in att[k].items()]
            if k in hold: continue
            b = min(C) if C else (99, 0, None)
            if b[2] is None or min(m(a, b[2]), 7) > 4.5:      # nobody has a number that fits: one letter of like shape, else the neighbors
                Z = []
                for x, (s, c) in mem.items():
                    for v, _ in lookalike(L[x - 1]): Z.append((m(a, (v - c) * s), (v - c) * s))
                Z = [z for z in Z if z[0] <= 1.5]
                if Z: b = (0, 0, collections.Counter(v for _, v in Z).most_common(1)[0][0] if len(Z) > 1 else Z[0][1])
                elif b[2] is None: p = preds(a); b = (0, 0, int(round(p.get('curve', p.get('middle', next(iter(p.values()), 0)))))) if p else b
            if b[2] is not None and b[2] != cur[k]: cur[k] = b[2]; ch += 1; touched |= set(mem)
        if not ch: break
    scales(); odd = []; cnt = collections.Counter()
    for a in range(1, n + 1):
        s = L[a - 1]; s.v = val(a); at = att[O[a]].get(cur[O[a]], 0); s.src = 'c' if s.v in s.cand else 'i' if at >= .95 else 'd' if at > 0 else 'r'
        cnt['both' if s.pv == s.mv == s.v else 'manuscript' if s.v == s.mv else 'print' if s.v == s.pv else 'mixed' if s.v in s.cand else {'i': 'image', 'd': 'dots'}.get(s.src, 'neither')] += 1
    print('%-28s %4d lines, %d numbers' % (name, n, len(orb)), dict(cnt))
    F = lambda v: '-' if v is None else (';'.join(map(str, split(int(v), w))) if v >= 0 else '-' + ';'.join(map(str, split(int(-v), w))))
    for k, mem in enumerate(orb):
        a = next(iter(mem)); g = att[k].get(cur[k], 0); q = m(a, val(a)) if cur[k] is not None else 99
        rest = sum(z for v, z in att[k].items() if v != cur[k] and z >= .95)
        if show and (g < .95 or q > listed or rest > g): print('   %s%s line %d P%04d row %d: %s attested %.1f, misfit %.1f | readings: %s | before %s after %s' % ('?' if g < .95 or q > listed else ' ', '=' if k in hold else ' ', a, L[a - 1].n, L[a - 1].k, F(cur[k]), g, q, ', '.join('%s (%.1f; %.1f)' % (F(v), z, m(a, v)) for v, z in att[k].most_common(5) if z >= .95 and v != cur[k]), F(get(a - 1)), F(get(a + 1))))
    return L

REM = []
def remark(L, lines, text):      # a remark on lines of a column (for the notes of the book): table, first row, last row, column, text
    lines = [lines] if isinstance(lines, int) else list(lines); G = []
    for i in lines:
        s = L[i - 1]
        if G and G[-1][0] == s.n and G[-1][2] == s.k - 1 and G[-1][3] == s.c: G[-1][2] = s.k
        else: G.append([s.n, s.k, s.k, s.c])
    for n, a, b, c in G: REM.append(('P%04d' % n, str(a), str(b), str(c), text))
def remarks(name):
    (Path(__file__).with_name('groups') / (name + '.remarks')).write_text('\n'.join('\t'.join(r) for r in REM) + '\n', encoding='utf-8', newline='\n'); print('remarks', name, len(REM)); REM.clear()
def shifted(L, a, b, last, text):      # in both copies the numbers a to b stand one line too low: every line gets the number of the next, the last one is given
    for i in range(a, b + 1):
        s = L[i - 1]; t = L[i] if i < b else None; s.v = t.v if t else last; s.src = 's'
    remark(L, range(a, b + 1), text)
