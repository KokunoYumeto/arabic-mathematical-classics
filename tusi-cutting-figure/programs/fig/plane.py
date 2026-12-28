# -*- coding: utf-8 -*-
"""The plane quadrilaterals as they are drawn in the edition: fig/quad.json with the corrections made by eye -> fig/plane.json {PAGE.LINE: {pts, str}}
  PY313 -B -X utf8 tusi/fig/plane.py        Claude Opus 5.6 at effort max, 28 December 2026"""
import itertools, json; from pathlib import Path; import numpy as np
import quad as Q
R = Path(__file__).resolve().parent.parent; D = json.load(open(R / 'fig/quad.json', encoding='utf-8'))
# read from the scan where the typed order leaves it open: letter = number of the point on the sheet
EYE = {'T020.11': 'A1 D2 E3', 'T020.16': 'A5 D1 E4', 'T020.18': 'A4 D1 E6', 'T025.7': 'A4 E1 D5', 'T025.22': 'A4 E1 D3', 'T026.2': 'A3 E1 D2'}
out = {}
for k, f in D.items():
    PT = Q.PT1 if k < 'T022' else Q.PT3 if k < 'T028' else Q.PT2; P = {c: v for c, v in f['pts'].items() if c != 'H'}
    if k in EYE:
        want = {w[0]: f['num'][int(w[1]) - 1] for w in EYE[k].split()}; X = [np.array(v) for v in f['num']]
        def col(a, b, c): d = b - a; e = c - a; return abs(d[0] * e[1] - d[1] * e[0]) / max(np.hypot(*d), 1) < 4
        T = [t for t in itertools.combinations(range(6), 3) if col(X[t[0]], X[t[2]], X[t[1]])]; T = [t for t in T]; ok = []
        for perm in itertools.permutations(T, 4):
            S = [set(t) for t in perm]; q = {c: S[i] & S[j] for c, (i, j) in PT.items()}
            if all(len(v) == 1 for v in q.values()):
                q = {c: f['num'][next(iter(v))] for c, v in q.items()}
                if all(q[c] == v for c, v in want.items()): ok.append(q)
        assert ok and all(o == ok[0] for o in ok), (k, len(ok)); P = ok[0]
    lines = []
    for i in range(4):
        L = [c for c, ij in PT.items() if i in ij]; V = np.array([P[c] for c in L]); u = np.linalg.svd(V - V.mean(0))[2][0]; t = (V - V.mean(0)) @ u; lines.append(''.join(L[j] for j in t.argsort()))
    P = dict(P)
    if 'par' in f:
        h = np.array(f['pts']['H']); P['H'] = f['pts']['H']; lines.append(f['par'] + 'H')
        for i, l in enumerate(lines[:4]):                                       # H on a pillar or beyond its end
            a, b = np.array(P[l[0]]), np.array(P[l[-1]]); d = b - a; t = ((h - a) @ d) / (d @ d); g = abs((h - a)[0] * d[1] - (h - a)[1] * d[0]) / np.hypot(*d)
            if g < 1.5 and f['par'] not in l: q = sorted(l + 'H', key=lambda c: (np.array(P[c]) - a) @ d); lines[i] = ''.join(q)
    out[k] = dict(pts=P, str=lines, box=f['box'])
json.dump(out, open(R / 'fig/plane.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(out))
