# -*- coding: utf-8 -*-
"""rel.py: tables whose numbers hang together (a sum, a difference, a multiple, a symmetry): the readings of print and manuscript that satisfy most of the relations; where neither does, the number that the relations give.
Used by the table groups in groups.py.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, itertools; from pathlib import Path
import best; tab, cl, MS, U, line = best.tab, best.cl, best.MS, best.U, best.line
def align_1042():
    """P1042: the print has lost the row of 39 degrees and moved the next fifteen up; the readers' lines for these rows name the manuscript's number of the same degree and of the row below"""
    import csv, re
    R = [r for r in csv.reader(open(Path(__file__).with_name('found_5.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[0] == 'P1042']
    full = [x.strip() for x in re.search(r'Manuscript at لط: (.*)', R[0][6])[1].split('|')][:12]; below = {}
    for r in R[1:]:
        k, c = int(r[1]), int(r[2]); m = re.search(r'row below in the manuscript: (\S+)', r[6])
        if k <= 16: below[(k, c)] = m[1] if m else r[4]
    return full, below
def cells(n):      # rows of table n as (row, page, line, cells)
    out = []; k = 0; u = U[n]
    if n == 1042:
        full, below = align_1042(); L = [[y.strip() for y in x[2:].split('|')] for x in u['ar'] if x.startswith('T:')]; j0 = next(j for j, x in enumerate(u['ar']) if x.startswith('T:')); ln = lambda k: u['line'] + j0 + k - 1
        for q in [q for q in MS if q[0] == u['page'] and ln(1) <= q[1] <= ln(17)]: del MS[q]
        for k in range(1, 22):
            if k == 1: c = L[0][:2] + ['-'] * 12; [MS.__setitem__((u['page'], ln(1), 2 + i), x) for i, x in enumerate(full)]
            elif k <= 17: c = L[k - 1][:2] + L[k - 2][2:]; [MS.__setitem__((u['page'], ln(k), j - 1), v) for (r, j), v in below.items() if r == k - 1 and v != '?']
            else: c = L[k - 1]
            out.append((k, u['page'], ln(k), c))
        return out
    for j, x in enumerate(u['ar']):
        if x.startswith('T:'): k += 1; out.append((k, u['page'], u['line'] + j, [y.strip() for y in x[2:].split('|')]))
    return out
class Num:
    """one number of several places; cand: value -> which witness (p, m, pm; for mixed places one letter for each place)"""
    __slots__ = ('n', 'k', 'c', 'w', 'cand', 'v', 'src', 'pv', 'mv')
    def __init__(s, n, k, page, ln, c, col, w):
        s.n, s.k, s.c, s.w = n, k, col, w; opt = []
        def one(x):
            x = cl(x); v = tab.num(x); return v if v is not None or len(x) < 2 else tab.num(x.replace('خ', 'ح').replace('ر', 'ز'))      # misprints such as لر for لز
        P, M = [], []
        for j in range(col - 1, col - 1 + w):
            a = one(c[j]) if j < len(c) else None; b = one(MS[(page, ln, j)]) if (page, ln, j) in MS else a; P.append(a); M.append(b)
            opt.append([(a, 'p')] if a == b else [(b, 'm'), (a, 'p')])
        s.cand = {}
        for q in itertools.product(*opt):
            if any(x is None for x, _ in q): continue
            v = 0
            for x, _ in q: v = v * 60 + x
            s.cand.setdefault(v, ''.join(y for _, y in q))
        f = lambda L: None if None in L else sum(x * 60 ** (w - 1 - i) for i, x in enumerate(L)); s.pv, s.mv = f(P), f(M)
        s.v = s.mv if s.mv is not None else (s.pv if s.pv is not None else next(iter(s.cand), None)); s.src = 'm'
    def key(s): return 'P%04d' % s.n, s.k, s.c
def solve(N, R, rounds=12, tol=0):
    """N: {name: Num}; R: list of (name, function of the others -> value or None, names used, tolerance). A relation speaks for the value of `name`. Chooses for every number the candidate (or the value given by at least two agreeing relations) with most support."""
    by = collections.defaultdict(list)
    for r in R: by[r[0]].append(r)
    val = lambda x: N[x].v if x in N else None
    for _ in range(rounds):
        ch = 0
        for a, L in by.items():
            s = N[a]; say = []
            for _, f, used, t in L:
                q = [val(x) for x in used]
                if None in q: continue
                say.append((f(*q), t))
            if not say: continue
            sup = lambda v: sum(abs(v - x) <= t for x, t in say)
            C = [(sup(v), 1 + (v == s.mv) * .5, v, 'c') for v in s.cand]; best_ = max(C) if C else (0, 0, None, '')
            if best_[0] < len(say):      # does a value that nobody has fit better?
                cnt = collections.Counter(x for x, t in say)
                for x in cnt:
                    if sup(x) >= max(2, best_[0] + 2): best_ = max(best_, (sup(x), 0, x, 'r'))
            if best_[2] is not None and best_[2] != s.v: s.v, s.src = best_[2], best_[3]; ch += 1
        if not ch: break
    bad = []
    for a, L in by.items():
        s = N[a]
        for _, f, used, t in L:
            q = [val(x) for x in used]
            if None in q or s.v is None: continue
            if abs(s.v - f(*q)) > t: bad.append((a, s.v, f(*q), used))
    return bad
def split(v, w):
    o = []
    for _ in range(w - 1): o.append(v % 60); v //= 60
    return [v] + o[::-1]
def report(N, bad=(), show=30):
    c = collections.Counter(); L = []
    for a, s in N.items():
        z = 'both' if s.pv == s.mv == s.v else 'manuscript' if s.mv == s.v else 'print' if s.pv == s.v else 'mixed' if s.v in s.cand else 'neither' if s.v is not None else 'unread'; c[z] += 1
        if z in ('neither', 'mixed'): L.append('P%04d row %d col %d: print %s manuscript %s -> %s' % (s.n, s.k, s.c, s.pv is not None and split(s.pv, s.w), s.mv is not None and split(s.mv, s.w), split(s.v, s.w)))
    print(dict(c), '| relations that do not hold', len(bad)); [print('    ', x) for x in L[:show]]
    return L
def save(name, L):
    """groups/NAME.tsv: table, row, first column, places, final number, print, manuscript, where it comes from"""
    out = []
    for s in L:
        if s.v is None: continue
        z = 'neither' if s.src == 's' and s.v != s.mv and s.v != s.pv else 'both' if s.pv == s.mv == s.v else 'manuscript' if s.mv == s.v else 'print' if s.pv == s.v else 'mixed' if s.v in s.cand else 'neither'; f = lambda v: ' '.join(map(str, split(v, s.w))) if v is not None else ''
        out.append('\t'.join(('P%04d' % s.n, str(s.k), str(s.c), str(s.w), f(s.v), f(s.pv), f(s.mv), z)))
    (Path(__file__).with_name('groups') / (name + '.tsv')).write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); print('saved', name, len(out))
