# -*- coding: utf-8 -*-
"""best.py: for every column of numbers the readings that make it run evenly: print or manuscript of 1108, chosen for the whole column at once (smallest sum of the k-th differences, large ones capped).
  python -B -X utf8 best.py [FROM TO] [-v]     writes best.tsv (one line for each cell in which the witnesses differ or the calculation asked for another number) and odd.tsv (rows that do not run evenly with either witness)
Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, contextlib, csv, io, itertools, json, math, re, statistics as st, sys; from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parents[2]; sys.path.insert(0, str(B / 'tables')); av = sys.argv; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): import tab, check
sys.argv = av; A = [int(a) for a in sys.argv[1:] if a.isdigit()]; lo, hi = A if len(A) == 2 else (0, 9999); VB = '-v' in sys.argv
cl = lambda s: re.sub(r'\^[0-9,]+|\[\?\]|[؟?*]', '', s).replace('(zero)', '').strip()
U = {u['n']: u for u in json.load(open(B / 'tr/units.json', encoding='utf-8')) if u['kind'] == 't'}; line = {}; back = {}
for n, u in U.items():
    k = 0
    for j, x in enumerate(u['ar']):
        if x.startswith('T:'): k += 1; line[('P%04d' % n, k)] = (u['page'], u['line'] + j); back[(u['page'], u['line'] + j)] = ('P%04d' % n, k)
MS = {}; INFO = {}
for r in list(csv.reader(open(H / 'decided.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]:
    if r[1].isdigit() and r[2].isdigit() and (r[0], int(r[1])) in line: p = line[(r[0], int(r[1]))]; MS[(p[0], p[1], int(r[2]) - 1)] = r[5]; INFO[(p[0], p[1], int(r[2]) - 1)] = r
LOOK = [set(x) for x in ('جحخ', 'ينىب', 'ده', 'وز', 'كل', 'رز', 'دو', 'طظ', 'صض', 'عغ', 'فقو', 'مه', 'سش', 'نز', 'به', 'اب', 'دك', 'زن', 'يل', 'هن')]
def near_letters(s):      # numbers that look like this one: one letter exchanged for one of like shape
    out = set()
    for i, x in enumerate(s):
        for L in LOOK:
            if x in L:
                for y in L - {x}:
                    v = tab.num(s[:i] + y + s[i + 1:])
                    if v is not None: out.add((v, s[:i] + y + s[i + 1:]))
    return out
sign = lambda k: [(-1) ** (k - i) * math.comb(k, i) for i in range(k + 1)]
def dk(V, k, full):
    if full: V = [V[0]] + [None] * k if False else V; D = [(b - a + full / 2) % full - full / 2 for a, b in zip(V, V[1:])]; k -= 1
    else: D = [b - a for a, b in zip(V, V[1:])]; k -= 1
    for _ in range(k): D = [b - a for a, b in zip(D, D[1:])]
    return D
def run(t, g):
    rows = t['rows']; m = len(rows); C = []
    full = 360 * 60 ** (g[1] - 1) if g[2] == 0 else 0
    for p, i, c in rows:
        opt = []; js = range(g[0], g[0] + g[1])
        for j in js:
            a = tab.num(cl(c[j])); o = [(a, 'p')] if a is not None else []
            if (p, i, j) in MS:
                b = tab.num(cl(MS[(p, i, j)]))
                if b is not None and b != a: o.append((b, 'm'))
            opt.append(o)
        if any(not o for o in opt): C.append([]); continue
        L = []
        for q in itertools.product(*opt):
            v = 0
            for x, _ in q: v = v * 60 + x
            L.append((v, ''.join(w for _, w in q)))
        C.append(L)
    ok = [i for i in range(m) if C[i]]
    if len(ok) < 7: return None
    first = [(c[-1][0] if c else None) for c in C]; bestk = None      # the manuscript's numbers
    for k in (2, 3, 4):
        D = [abs(x) for i in range(m - k) if None not in first[i:i + k + 1] for x in dk(first[i:i + k + 1], k, full)]
        if len(D) < 4: continue
        q = st.median(D) / math.sqrt(math.comb(2 * k, k)); 
        if bestk is None or q < bestk[0] * .8: bestk = (q, k, st.median(D))
    if not bestk: return None
    k = bestk[1]; s = max(1.0, bestk[2] * 1.2); cap = 10.0
    cost = lambda V: 0 if None in V else min(abs(dk(V, k, full)[0]) / s, cap)
    S = {(): (0.0, [])}      # state: last k choices -> (cost, choices)
    for i in range(m):
        N = {}; cand = range(len(C[i])) if C[i] else [None]
        for key, (z, path) in S.items():
            for a in cand:
                V = [(C[i - len(key) + q][x][0] if x is not None else None) for q, x in enumerate(key)] + [C[i][a][0] if a is not None else None]
                w = z + (cost(V) if len(V) == k + 1 else 0) + (0 if a is None else .02 * C[i][a][1].count('p') * (len(C[i]) > 1)); nk = (key + (a,))[-k:]
                if nk not in N or w < N[nk][0]: N[nk] = (w, path + [a])
        if len(N) > 400: N = dict(sorted(N.items(), key=lambda x: x[1][0])[:400])
        S = N
    z, path = min(S.values(), key=lambda x: x[0]); Y = [(C[i][a][0] if a is not None else None) for i, a in enumerate(path)]
    def local(V, i): return sum(cost(V[j:j + k + 1]) for j in range(max(0, i - k), min(m - k, i + 1)))
    res = []
    for i in ok:
        p, ln, c = rows[i]; ch = C[i][path[i]][1]
        for q, j in enumerate(range(g[0], g[0] + g[1])):
            if (p, ln, j) not in MS: continue
            a, b = tab.num(cl(c[j])), tab.num(cl(MS[(p, ln, j)]))
            if a is None or b is None or a == b: res.append((p, ln, j, 'same' if a == b else 'only', 0)); continue
            f = (b - a) * 60 ** (g[1] - 1 - q) * (1 if ch[q] == 'p' else -1); W = list(Y); W[i] += f; res.append((p, ln, j, 'print' if ch[q] == 'p' else 'ms', local(W, i) - local(Y, i)))
    odd = []; w_ = sign(k)
    for i in ok:
        num = den = 0; n_ = 0
        for j in range(max(0, i - k), min(m - k, i + 1)):
            V = Y[j:j + k + 1]
            if None in V: continue
            d = dk(V, k, full)[0]; u = w_[i - j]; num += u * d; den += u * u; n_ += 1
        if n_ < 2: continue
        x = Y[i] - num / den; W = list(Y); W[i] = x; gain = local(Y, i) - local(W, i)
        if gain > 3 and abs(Y[i] - x) > 2.5 * max(1, s / math.sqrt(math.comb(2 * k, k))): odd.append((gain, i, Y[i], x))
    return dict(k=k, s=s, cost=z, res=res, odd=odd, Y=Y, full=full, path=path)
def parts(v, g, full):
    v = round(v); v = v % full if full else v; o = []
    for _ in range(g[1] - 1): o.append(v % 60); v //= 60
    return [v] + o[::-1]
if __name__ == '__main__':
    out = []; odd = []; tot = collections.Counter()
    for t in check.T:
        a = back.get((t['rows'][0][0], t['rows'][0][1])) if t['rows'] else None
        if not a or not lo <= int(a[0][1:]) <= hi: continue
        for g in t['G']:
            r = run(t, g) if g else None
            if r is None:
                if g:
                    for p, i, c in t['rows']:
                        for j in range(g[0], g[0] + g[1]):
                            if (p, i, j) in MS: out.append((back[(p, i)], j, 'short', 0)); tot['short'] += 1
                continue
            for p, i, j, w, d in r['res']: out.append((back[(p, i)], j, w, d)); tot[w if w in ('same', 'only') else w + (' clear' if d >= 2 else ' weak')] += 1
            for gain, i, y, x in r['odd']:
                p, ln, c = t['rows'][i]; have = parts(y, g, 0); want = parts(x, g, r['full']); hint = ''
                for q in range(g[1]):      # one letter of like shape that would mend it
                    for w in (cl(c[g[0] + q]), cl(MS.get((p, ln, g[0] + q), ''))):
                        for v, s_ in near_letters(w):
                            nv = y + (v - have[q]) * 60 ** (g[1] - 1 - q)
                            if abs(nv - x) <= max(2, r['s'] * 1.5) and abs(nv - x) < abs(y - x) / 3: hint = 'column %d: %s -> %s' % (g[0] + q + 1, w, s_)
                odd.append((back[(p, ln)], g[0] + 1, g[1], ' '.join(map(str, have)), ' '.join(map(str, want)), round(gain, 1), hint, r['k'], round(r['s'], 1)))
    print(dict(tot)); print('rows that run evenly with neither', len(odd), 'with a like letter', sum(bool(o[6]) for o in odd))
    (H / 'best.tsv').write_text('\n'.join('%s\t%d\t%d\t%s\t%.1f' % (a[0], a[1], j + 1, w, d) for a, j, w, d in out) + '\n', encoding='utf-8', newline='\n')
    (H / 'odd.tsv').write_text('\n'.join('\t'.join(map(str, (a[0], a[1], c, n, h, w, x, y, k, s))) for a, c, n, h, w, x, y, k, s in odd) + '\n', encoding='utf-8', newline='\n')
    if VB: [print(o) for o in odd[:80]]
