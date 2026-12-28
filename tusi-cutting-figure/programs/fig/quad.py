# -*- coding: utf-8 -*-
"""Letters for the plane quadrilaterals (pages 20 to 45): the four pillars A B D, A G E, D G Z, B E Z are found among the traced lines; of the 24 ways to letter them the one is taken that agrees with the typed order of the letters from top to bottom.
  PY313 -B -X utf8 tusi/fig/quad.py      writes fig/quad.json {PAGE.LINE: {pts, lines, par}}, reports doubtful ones
Claude Opus 5.6 at effort max, 28 December 2026"""
import itertools, json, math, sys; from pathlib import Path; import numpy as np
R = Path(__file__).resolve().parent.parent; U = json.load(open(R / 'tr/units.json', encoding='utf-8')); PIL = {'ABD': 0, 'AGE': 1, 'DGZ': 2, 'BEZ': 3}
CAP = json.load(open(R / 'fig/caps.json', encoding='utf-8')) if (R / 'fig/caps.json').exists() else {}
LAT = dict(zip('ابجدءهرزحك', 'ABGDDEZZHK')); PT2 = {'A': (0, 1), 'B': (0, 3), 'D': (0, 2), 'G': (1, 2), 'E': (1, 3), 'Z': (2, 3)}; PT1 = {'A': (0, 1), 'B': (0, 3), 'E': (0, 2), 'D': (1, 3), 'G': (1, 2), 'Z': (2, 3)}   # pages 20 and 21: A B E, A D G, G E Z, B D Z
PT3 = {'A': (0, 1), 'B': (0, 2), 'D': (0, 3), 'G': (1, 2), 'E': (1, 3), 'Z': (2, 3)}                                                                                          # pages 25 to 27: A B D, A G E, B G Z, D E Z


def line(f, s): p = np.array([f['nodes'][k] for k in s['on']]); c = p.mean(0); return c, np.linalg.svd(p - c)[2][0], p
def cross(a, b):
    d = a[1][0] * b[1][1] - a[1][1] * b[1][0]
    if abs(d) < .04: return None
    w = b[0] - a[0]; return a[0] + (w[0] * b[1][1] - w[1] * b[1][0]) / d * a[1]
def off(l, p, tol):
    t = (l[2] - l[0]) @ l[1]; u = (p - l[0]) @ l[1]; return max(t.min() - u, u - t.max(), 0)


def solve(f, order, PT):
    L = sorted((line(f, s) for s in f['strokes'] if s['k'] == 'line' and len(s['on']) >= 2), key=lambda l: -np.ptp((l[2] - l[0]) @ l[1]))[:8]; best = []
    for q in itertools.combinations(range(len(L)), 4):
        X = {(i, j): cross(L[q[i]], L[q[j]]) for i, j in itertools.combinations(range(4), 2)}
        if any(v is None for v in X.values()): continue
        o = [max(off(L[q[i]], v, 0), off(L[q[j]], v, 0)) for (i, j), v in X.items()]; P = list(X.values()); near = min(math.hypot(*(a - b)) for a, b in itertools.combinations(P, 2)); ln = [np.ptp((L[k][2] - L[k][0]) @ L[k][1]) for k in q]
        out = sum(max(0, ln[i] - np.ptp([(X[tuple(sorted((i, j)))] - L[q[i]][0]) @ L[q[i]][1] for j in range(4) if j != i])) for i in range(4))   # ends that stick out
        best.append((sum(o) + .5 * out + (60 if near < 9 else 0), q, X))
    if not best: return None
    best.sort(key=lambda b: b[0]); sc, q, X = best[0]; res = []
    for perm in itertools.permutations(range(4)):                         # pillar k is line perm[k]
        P = {c: X[tuple(sorted((perm[i], perm[j])))] for c, (i, j) in PT.items()}; y = [P[c][1] for c in order if c in P]; h = max(np.ptp([v[1] for v in P.values()]), 1)
        res.append((sum(max(0, y[i] - y[j]) for i in range(len(y)) for j in range(i + 1, len(y))) / h, perm, P))
    res.sort(key=lambda r: r[0]); return sc, res, [L[k] for k in q], [L[k] for k in range(len(L)) if k not in q]


if __name__ == '__main__':
    pages = 'T020 T021 T025 T026 T027 T028 T031 T033 T034 T035 T036 T039 T042 T043 T045'.split(); out = {}
    for p in pages:
        F = json.load(open(R / 'fig/trace' / (p + '.json'))); T = [u for u in U if u['kind'] == 'f' and u['page'] == p]
        if len(F) != len(T): print(p, 'figures', len(F), 'lines', len(T)); continue
        for f, u in zip(F, T):
            o = [LAT.get(c, '?') for c in u['ar'].split('|')[-1].split()]; r = solve(f, o, PT1 if p < 'T022' else PT3 if p < 'T028' else PT2); n = '%s.%d' % (p, u['line'])
            if r is None: print(n, 'no four lines'); continue
            sc, res, L, rest = r; flag = [] if sc < 30 else ['lines %.0f' % sc]
            if res[1][0] - res[0][0] < .12: flag.append('two letterings close: %.2f %.2f' % (res[0][0], res[1][0]))
            if res[0][0] > .12: flag.append('order %.2f' % res[0][0])
            out[n] = dict(num=sorted([[round(float(v), 1) for v in x] for x in res[0][2].values()], key=lambda v: v[1]), pts={c: [round(float(v), 1) for v in x] for c, x in res[0][2].items()}, order=''.join(o), box=f['box'], n=F.index(f) + 1, second={c: [round(float(v), 1) for v in x] for c, x in res[1][2].items()}, flag=flag)
            if 'H' in o and rest:                                          # the parallel: from one of the points to H on a pillar
                P = res[0][2]; cand = []
                for l in rest:
                    if np.ptp((l[2] - l[0]) @ l[1]) < 25: continue
                    e = [l[0] + t * l[1] for t in ((l[2] - l[0]) @ l[1]).min(keepdims=True).tolist() + ((l[2] - l[0]) @ l[1]).max(keepdims=True).tolist()]
                    for a, b in (e, e[::-1]):
                        for c, x in P.items():
                            for k, m in enumerate(L):
                                d = math.hypot(*(x - a)); w = b - m[0]; g = abs(w[0] * m[1][1] - w[1] * m[1][0]); cand.append((d + g + (40 if c in 'ABDGEZ' and k in () else 0), c, k, b, x))
                cand = [c for c in cand if min(math.hypot(*(c[3] - x)) for x in P.values()) > 10]
                if cand: c = min(cand, key=lambda c: c[0]); m = L[c[2]]; h = m[0] + ((c[3] - m[0]) @ m[1]) * m[1]; out[n]['par'] = c[1]; out[n]['pts']['H'] = [round(float(v), 1) for v in h]; flag += ['parallel %.0f' % c[0]] if c[0] > 25 else []
                else: flag.append('no parallel found')
            if flag: print(n, ''.join(o), flag)
    json.dump(out, open(R / 'fig/quad.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(out), 'figures', sum(bool(v['flag']) for v in out.values()), 'to look at')
