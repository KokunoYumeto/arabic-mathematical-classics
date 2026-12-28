# -*- coding: utf-8 -*-
"""figs.json, upright.json -> drawn.json: every figure in millimetres, upright, with a place for each letter. The same drawing carries the Arabic and the Latin letters.
  PY313 -B -X utf8 tusi/fig/label.py [UNIT ...]        Claude Opus 5.6 at effort max, 28 December 2026"""
import json, math, sys; from pathlib import Path; import numpy as np
from concurrent.futures import ProcessPoolExecutor
R = Path(__file__).resolve().parent; COL = 80.0; SMALL = {'T020', 'T021', 'T022', 'T023', 'T024', 'T025', 'T026', 'T027', 'T035', 'T036'}; WIDE = {'T018': .085}
def bez(p, step=.35):
    p = np.array(p, float)
    if len(p) == 2: n = max(2, int(np.linalg.norm(p[1] - p[0]) / step)); t = np.linspace(0, 1, n)[:, None]; return p[0] + t * (p[1] - p[0])
    out = []
    for i in range(0, len(p) - 1, 3):
        a, b, c, d = p[i:i + 4]; n = max(4, int(np.linalg.norm(d - a) / step)); t = np.linspace(0, 1, n)[:, None]; s = 1 - t; out.append(s ** 3 * a + 3 * s * s * t * b + 3 * s * t * t * c + t ** 3 * d)
    return np.concatenate(out)
def turn(f):
    """the slant of the figure: the longest straight line decides, when it is nearly level or upright"""
    L = [np.array(s['path'], float) for s in f['strokes'] if len(s['path']) == 2]
    if not L: return 0.
    d = max((p[1] - p[0] for p in L), key=lambda v: np.linalg.norm(v)); a = math.degrees(math.atan2(d[1], d[0])); r = min((a - k * 90 for k in range(-2, 3)), key=abs); return r if abs(r) < 4 else 0.
def place(P, S, a, b, names):
    """P: point of each letter, S: samples of all lines, a b: half width and height of a letter"""
    cen = np.mean(list(P.values()), 0); D = np.array([1.75, 2.05, 2.4, 2.8, 3.3, 3.9, 4.6]) * (a / 1.45); TH = np.arange(0, 360, 12) * math.pi / 180; C, K = {}, {}
    for n in names:
        p = P[n]; o = p - cen; o = o / max(np.linalg.norm(o), 1e-6); c = np.array([p + d * np.array([math.cos(t), math.sin(t)]) for d in D for t in TH]); dd = np.repeat(D, len(TH)); q = np.sqrt((((c[:, None] - S[None]) / np.array([a + .3, b + .3])) ** 2).sum(2)); m = q.min(1); k = np.where(m < 1, 30 * (1 - m) + 10 + 1.2 * (q < 1).sum(1), 0) - 2.2 * np.clip(m - 1, 0, .8)
        k += 1.3 * (dd - D[0]) / (a / 1.45) - 1.1 * ((c - p) @ o) / dd
        for r in P:
            if r != n: g = np.linalg.norm(c - P[r], axis=1); k += np.where(g < dd + .5, 14, 0) + np.where(g < dd + 1.3, 3, 0)
        for t in (.45, .6, .75, .9):                                      # a line between the letter and its point
            w = p + t * (c - p); k += 5 * (np.linalg.norm(w[:, None] - S[None], axis=2).min(1) < .22)
        C[n], K[n] = c, k
    pick = {n: int(K[n].argmin()) for n in names}
    for _ in range(12):
        same = True
        for n in names:
            k = K[n].copy()
            for r in names:
                if r != n: e = np.abs(C[n] - C[r][pick[r]]); k += np.where((e[:, 0] < 2 * a + .25) & (e[:, 1] < 2 * b + .25), 26, 0)
            i = int(k.argmin()); same &= i == pick[n]; pick[n] = i
        if same: break
    bad = []
    for n in names:
        k = K[n][pick[n]]; e = [r for r in names if r != n and abs(C[n][pick[n]][0] - C[r][pick[r]][0]) < 2 * a and abs(C[n][pick[n]][1] - C[r][pick[r]][1]) < 2 * b]
        if k > 9 or e: bad.append((n, round(float(k), 1), ''.join(e)))
    return {n: C[n][pick[n]] for n in names}, bad
def square(f):
    """pages 22 to 27: the text begins with two lines that cross at right angles in A; where the print shows them nearly level and upright, they are made so (an affine map, so that all meetings stay)"""
    if not ('T022' <= f['page'] <= 'T027') or f.get('solid'): return
    P = f['pts']; ln = [t['path'] for t in f['strokes'] if len(t['path']) == 2 and 'A' in t['name']]
    if len(ln) != 2: return
    d = [np.array(q[1], float) - q[0] for q in ln]; d.sort(key=lambda v: abs(v[1]) / max(abs(v[0]), 1e-9)); a, b = d; u, v = abs(math.degrees(math.atan2(a[1], a[0]))), abs(math.degrees(math.atan2(b[0], b[1])))
    if min(u, 180 - u) > 9 or min(v, 180 - v) > 9: return
    M = np.linalg.solve(np.array([a, b]), np.array([[math.copysign(np.linalg.norm(a), a[0]), 0], [0, math.copysign(np.linalg.norm(b), b[1])]])); o = np.array(P['A'], float); g = lambda p: ((np.array(p, float) - o) @ M + o).tolist()
    f['pts'] = {k: g(p) for k, p in P.items()}
    for t in f['strokes']: t['path'] = [g(p) for p in t['path']]
def one(key, f):
    square(f)
    small = f['page'] in SMALL; g = math.radians(-turn(f)); c, s = math.cos(g), math.sin(g); rot = lambda p: np.array(p, float) @ np.array([[c, s], [-s, c]]); paths = [rot(t['path']) for t in f['strokes']]; pts = {k: rot(v) for k, v in f['pts'].items()}
    allp = np.concatenate([bez(p, 2.) for p in paths]); lo, hi = allp.min(0), allp.max(0); w, h = hi - lo; a, b = (1.15, 1.05) if small else (1.45, 1.3); lab = {k: f.get('label', {}).get(k, k if k.isupper() else None) for k in pts}; names = [k for k in pts if lab[k]]
    z = WIDE.get(f['page'], .1)
    if f.get('solid'): z = .125
    if small and f['page'] in ('T020', 'T025', 'T026', 'T027'): z = min(19 / w, 19 / h, .13)
    elif small and f['page'] in ('T035', 'T036'): z = min(29 / w, 32 / h)
    elif small and f['page'] in ('T023', 'T024'): z = min(29.5 / w, 31 / h, .17)      # two in a row: room for the letters
    elif small: z = min(24 / w, 24 / h, .12)
    if f['unit'] == 690: z = .2
    lim = 110 if f['unit'] == 690 else COL - 8 if not small else 40; z = min(z, lim / w); low = 26 if not small else 0; z = max(z, min(low / max(w, h), .16)); best = None
    for _ in range(8 if not small else 1):
        m = lambda p: (np.asarray(p) - lo) * [z, -z] + [0, h * z]; S = np.concatenate([bez(m(p)) for p in paths]); L, bad = place({k: m(v) for k, v in pts.items() if lab[k]}, S, a, b, names) if names else ({}, [])
        cost = sum(t[1] for t in bad) + 20 * sum(len(t[2]) for t in bad)
        if best is None or cost < best[0] - 1: best = (cost, z, S, L, bad)
        if not bad or z * 1.12 * w > lim or z * 1.12 * h > 95: break
        z *= 1.12
    cost, z, S, L, bad = best; m = lambda p: (np.asarray(p) - lo) * [z, -z] + [0, h * z]; box = np.array([[*S.min(0), *S.max(0)]] + [[v[0] - a, v[1] - b, v[0] + a, v[1] + b] for v in L.values()]); x0, y0, x1, y1 = box[:, 0].min(), box[:, 1].min(), box[:, 2].max(), box[:, 3].max(); off = np.array([x0, y0])
    
    if f['unit'] == 690: x0, y0, x1, y1 = x0 - 9, y0 - 7, x1 + 14, y1 + 3; off = np.array([x0, y0])
    r2 = lambda p: [round(float(t), 2) + 0. for t in p]
    return dict(key=key, page=f['page'], w=round(x1 - x0, 2), h=round(y1 - y0, 2), small=int(small), z=round(z, 4), turned=round(math.degrees(g), 2), strokes=[dict(name=t['name'], w=t['w'], path=[r2(v - off) for v in m(p)]) for t, p in zip(f['strokes'], paths)], labels=[[lab[k], *r2(v - off)] for k, v in L.items()], pts={k: r2(m(v) - off) for k, v in pts.items()}), bad
if __name__ == '__main__':
    F = json.load(open(R / 'figs.json', encoding='utf-8')); U = json.load(open(R / 'upright.json', encoding='utf-8')); j = R / 'drawn.json'; want = sys.argv[1:]; D = json.loads(j.read_text(encoding='utf-8')) if want and j.exists() else {}; N = 0
    T = [(k, f) for k, f in F.items() if not want or str(f['unit']) in want]
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(one, *zip(*T)))
    for (k, f), (d, bad) in zip(T, res):
        D[str(f['unit'])] = d
        if bad: N += 1; print(k, f['unit'], '%.0f x %.0f mm' % (d['w'], d['h']), bad)
    for u, f in U.items():
        n = len(f['lines']); gap = min(10.5, (COL - 10) / n); x = 0; S, L = [], []
        for name, h in reversed(f['lines']): wide = 5 if name == 'one' else 0; H = h * .1; S.append(dict(name=name, w=1, path=[[round(x, 2), round(6.8 - H / 2, 2)], [round(x, 2), round(6.8 + H / 2, 2)]])); L.append([name, round(x + (2.4 if not wide else 5.2), 2), 6.8]); x += gap + wide
        D[u] = dict(key='%s.%s' % (f['page'], u), page=f['page'], w=round(x - gap + 4.5, 2), h=13.7, small=0, strokes=S, labels=L, upright=1)
    j.write_text(json.dumps(D, ensure_ascii=False), encoding='utf-8', newline='\n'); print(len(D), 'figures drawn,', N, 'with a letter in a narrow place', '| widest %.0f, highest %.0f mm' % (max(d['w'] for d in D.values()), max(d['h'] for d in D.values())))
