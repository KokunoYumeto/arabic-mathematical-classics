# -*- coding: utf-8 -*-
"""draw.py : the figures of defs.py in millimetres, with a place for each letter -> drawn.json {number in the book: {w, h, strokes, labels, key}}; one drawing for both scripts.
  python -B -X utf8 fig/draw.py [NUMBER ...]      The placing of the letters is that of the al-Tusi book (tusi/fig/label.py).   Claude Opus 5.6 at effort max, 2 January 2027"""
import cmath, importlib.util as iu, json, math, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import defs
s = iu.spec_from_file_location('label', H.parent.parent / 'tusi/fig/label.py'); lab = iu.module_from_spec(s); s.loader.exec_module(lab)
PL = [l.split('\t') for l in (H / 'places.tsv').read_text(encoding='utf-8').split('\n') if l and not l.startswith('#')]
SIZE = {'45': (71, 54), '35': (71, 56), '57': (54, 84), '46': (58, 70), '22': (58, 70), '118': (72, 58), '54': (72, 46), '49': (62, 62), '53': (62, 66), '48': (68, 56), '55': (54, 74), '44': (72, 46), '71': (60, 60), '2': (56, 56), '10': (60, 56), '12': (54, 54), '13': (64, 54), '6': (52, 52), '7': (52, 52), '58': (62, 62)}      # largest width and height of the drawing without its letters
def bezier(c, a, b):      # an arc against the clock as cubic curves
    r = abs(a - c); t0, t1 = cmath.phase(a - c), cmath.phase(b - c); t1 += 2 * math.pi if t1 <= t0 + 1e-9 else 0; n = max(1, math.ceil((t1 - t0) / (math.pi / 3))); d = (t1 - t0) / n; k = 4 / 3 * math.tan(d / 4); p = [a]
    for i in range(n):
        u, v = t0 + i * d, t0 + (i + 1) * d; A, B = c + r * cmath.exp(1j * u), c + r * cmath.exp(1j * v); p += [A + 1j * k * (A - c), B - 1j * k * (B - c), B]
    return p
def strokes(P, S):
    out = []
    for q in S:
        if isinstance(q, str): out.append((q, [P[q[0]], P[q[1]]]))
        elif q[0] == 'arc': out.append(('arc', bezier(q[1], q[2], q[3])))
        else: out.append(('circ', bezier(q[1], q[1] + q[2], q[1] + q[2])))
    return out
def one(key, no):
    pc, P, S = defs.F[key]; st = strokes(P, S); xy = lambda z: [z.real, z.imag]; pts = np.array([xy(z) for n, p in st for z in (p if len(p) == 2 else [tuple(v) and complex(*v) for v in lab.bez([xy(q) for q in p], .02)])]); lo, hi = pts.min(0), pts.max(0); w, h = hi - lo; W, Hh = SIZE.get(key, (62, 50)); names = [n for n in P if n.isupper() and n not in defs.HIDE[key]]; best = None
    for f in (1, .94, .88):
        z = min(W / w, Hh / h) * f; z = min(z, 28 if key not in ('45', '44') else 99); m = lambda p: (np.asarray(p, float) - lo) * z; Sm = np.concatenate([lab.bez(m([xy(q) for q in p])) for n, p in st]); dots = [n for n in P if n.isupper() and n not in defs.HIDE[key]]
        L, bad = lab.place({n: m(xy(P[n])) for n in names}, Sm, 1.5, 1.4, names); c = sum(b[1] for b in bad) + 20 * sum(len(b[2]) for b in bad)
        if best is None or c < best[0] - 1: best = (c, z, L, bad, Sm)
        if not bad: break
    c, z, L, bad, Sm = best; m = lambda p: (np.asarray(p, float) - lo) * z; box = np.array([[*Sm.min(0), *Sm.max(0)]] + [[v[0] - 1.6, v[1] - 1.5, v[0] + 1.6, v[1] + 1.5] for v in L.values()]); off = box[:, :2].min(0); top = box[:, 2:].max(0); r2 = lambda p: [round(float(t), 2) + 0. for t in p]
    used = {c for n, p in st if len(n) == 2 for c in n}; free = [n for n in names if n not in used]      # a point on a line, without a line of its own: a small dot
    return dict(key=key, w=round(float(top[0] - off[0]), 2), h=round(float(top[1] - off[1]), 2), small=0, z=round(z, 3), strokes=[dict(name=n, w=0, path=[r2(m(xy(q)) - off) for q in p]) for n, p in st], dots=[r2(m(xy(P[n])) - off) for n in free], labels=[[n, *r2(v - off)] for n, v in L.items()]), bad
if __name__ == '__main__':
    j = H / 'drawn.json'; want = sys.argv[1:]; D = json.loads(j.read_text(encoding='utf-8')) if want and j.exists() else {}
    for key, no, pc in PL:
        if want and no not in want: continue
        D[no], bad = one(key, no)
        if bad: print(no, '(%s)' % key, '%.0f x %.0f' % (D[no]['w'], D[no]['h']), bad)
    j.write_text(json.dumps(D, ensure_ascii=False), encoding='utf-8', newline='\n'); print(len(D), 'figures; widest %.0f, highest %.0f mm' % (max(d['w'] for d in D.values()), max(d['h'] for d in D.values())))
