# -*- coding: utf-8 -*-
"""The figures of the Canon, drawn anew after the print: the definitions (defs/*.txt) and the traced pages (trace/) -> out/PAGE.json {KEY: {unit, pts, strokes, words, change}}
Points are moved as little as possible until every line and every arc passes through all the points that its name contains. The functions that find points are those of al-Tusi's figures (tusi/fig/build.py).
  PY313 -B -X utf8 biruni/fig/build.py [KEY ...]        Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, json, math, re, sys; from pathlib import Path; import numpy as np; from scipy.optimize import least_squares
R = Path(__file__).resolve().parent; RES = {}; CUR = None; PAGES = {}
V = lambda x, y: np.array([x, y], float); vec = V
unit = lambda v: v / max(math.hypot(*v), 1e-12)
rot = lambda v: V(-v[1], v[0])
cosd = lambda a: math.cos(math.radians(a)); sind = lambda a: math.sin(math.radians(a)); tand = lambda a: math.tan(math.radians(a))
dist = lambda a, b: math.hypot(*(a - b)); mid = lambda a, b: (a + b) / 2; at = lambda a, b, t: a + t * (b - a)
def X(a, b, c, d): u, v, w = b - a, d - c, c - a; return a + (w[0] * v[1] - w[1] * v[0]) / (u[0] * v[1] - u[1] * v[0]) * u
def foot(p, a, b): u = b - a; return a + ((p - a) @ u) / (u @ u) * u
def on(a, b, x, y): return foot(V(x, y), a, b)
def onx(a, b, x): return a + (x - a[0]) / (b[0] - a[0]) * (b - a)
def ony(a, b, y): return a + (y - a[1]) / (b[1] - a[1]) * (b - a)
def ray(c, p, r): return c + r * unit(p - c)
def circ(c, a, b): return ray(c, b, dist(a, c))
def ctr(a, b, c):
    u, v = b - a, c - a; d = 2 * (u[0] * v[1] - u[1] * v[0]); d = d if abs(d) > 1e-9 else 1e-9
    return a + V(v[1] * (u @ u) - u[1] * (v @ v), u[0] * (v @ v) - v[0] * (u @ u)) / d
def opp(a, b, c): return 2 * ctr(a, b, c) - a
def refl(p, a, b): return 2 * foot(p, a, b) - p
def cir(a, b, c): o = ctr(a, b, c); return o, dist(o, a)
def rayc(a, b, C):
    u = unit(b - a); w = a - C[0]; h = w @ u; q = h * h - w @ w + C[1] ** 2
    return [] if q < 0 else [a + (-h + s * math.sqrt(q)) * u for s in (1, -1)]
def rc(a, b, C):
    p = [q for q in rayc(a, b, C) if (q - a) @ (b - a) > 0]; return min(p, key=lambda q: dist(q, b)) if p else foot(C[0], a, b)
def ccc(C, D):
    v = D[0] - C[0]; q = math.hypot(*v); a = (C[1] ** 2 - D[1] ** 2 + q * q) / (2 * q); h = math.sqrt(max(C[1] ** 2 - a * a, 0)); m = C[0] + a * v / q; return [m + h * rot(v) / q, m - h * rot(v) / q]
def cc2(a, b, c, C, p): return max(ccc(cir(a, b, c), C), key=lambda q: dist(q, p))
def other(p, a, b, c, d): return cc2(p, a, b, cir(p, c, d), p)
def n(k): return V(*CUR['nodes'][k])
def crc(i): s = CUR['strokes'][i]; return V(*s['c']), s['r']
def rs(a, b, i): return rc(a, b, crc(i))
def fit(*ks):
    p = np.array([CUR['nodes'][k] for k in ks]); m = p.mean(0); q = p - m; s = np.linalg.lstsq(np.c_[2 * q, np.ones(len(q))], (q ** 2).sum(1), rcond=None)[0]; return m + s[:2], math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2)
def angle_in(s, p, tol=.05):
    a = math.atan2(p[1] - s['c'][1], p[0] - s['c'][0]); return any(s['a'][0] - tol <= a + z * 2 * math.pi <= s['a'][1] + tol for z in (-1, 0, 1, 2))
def hit(a, b, x=None, y=None):
    t = b if x is None else V(x, y); P = [q for s in CUR['strokes'] if s['k'] != 'line' for q in rayc(a, b, (V(*s['c']), s['r'])) if (q - a) @ (b - a) > 0 and angle_in(s, q, 20 / s['r']) and (x is not None or dist(q, a) > dist(a, b) + 4)]
    P = [q for q in P if dist(q, t) < 90]; return min(P, key=lambda q: dist(q, t)) if P else foot(t, a, b)
def st(i, j, k=None):
    p = n(k if k is not None else next(q for q in CUR['strokes'][i]['on'] if q in CUR['strokes'][j]['on'])); g, h = CUR['strokes'][i], CUR['strokes'][j]
    if g['k'] == h['k'] == 'line': return X(n(g['on'][0]), n(g['on'][-1]), n(h['on'][0]), n(h['on'][-1]))
    if g['k'] == 'line': g, h = h, g; i, j = j, i
    return min(rayc(n(h['on'][0]), n(h['on'][-1]), crc(i)) if h['k'] == 'line' else ccc(crc(i), crc(j)), key=lambda q: dist(q, p))
def arcs_near(P, tol):
    r = []
    for i, s in enumerate(CUR['strokes']):
        if s['k'] == 'line': continue
        e = max(abs(dist(p, V(*s['c'])) - s['r']) for p in P)
        if e < tol and sum(angle_in(s, p, 30 / s['r']) for p in P) >= len(P) - (len(P) > 2): r.append((e, i))
    return [i for e, i in sorted(r)]
def arcat(p, q, t):
    i = arcs_near([p, q], 25)[0]; c, r = crc(i); f = lambda v: math.atan2(v[1] - c[1], v[0] - c[0]); a, b = f(p), f(q); s = CUR['strokes'][i]; m = (s['a'][0] + s['a'][1]) / 2; b = min((b + z * 2 * math.pi for z in (-1, 0, 1)), key=lambda b: abs((a + b) / 2 - m) if abs(b - a) < 6 else 99)
    if abs(math.remainder((a + b) / 2 - m, 2 * math.pi)) > 1.6: b += 2 * math.pi if b < a else -2 * math.pi
    a += (b - a) * t; return c + r * V(math.cos(a), math.sin(a))
def big():
    s = max((s for s in CUR['strokes'] if s['k'] != 'line'), key=lambda s: s['r'] * (s['a'][1] - s['a'][0])); return V(*s['c']), s['r']
def onc(k): c, r = big(); return ray(c, n(k), r)                         # node k put on the largest circle of the figure
def turn(z, p, g): v = p - z; c, s = cosd(g), sind(g); return z + V(v[0] * c + v[1] * s, -v[0] * s + v[1] * c)   # p turned about z, against the clock as one sees it
def ratio(k, s, t): P = RES[k]['pts']; g = lambda w: dist(V(*P[w[0]]), V(*P[w[1]])); return g(s) / g(t)


def cdist(p, C): return dist(p, C[0]) - C[1]
def ldist(p, a, b): u = b - a; return ((p - a)[0] * u[1] - (p - a)[1] * u[0]) / max(math.hypot(*u), 1e-9)
def circle_of(P):
    """the circle through a list of points in order: three of them, well apart"""
    a, c = P[0], P[-1]; m = P[1:-1] if len(P) > 2 else P; b = max(m, key=lambda p: min(dist(p, a), dist(p, c))); return cir(a, b, c)


def solve(D):
    global CUR
    CUR = D['trace']; spec = []; P0 = {}; lab = {}
    for t in D['points'].split():
        m = re.match(r'^([a-z]):([A-Z])$', t)
        if m: lab[m[1]] = m[2]; continue                                # a second point with the same letter
        m = re.match(r'^([A-Za-z])=(.+)$', t)
        if m: spec.append((m[1], compile(m[2], D['key'], 'eval'))); continue
        m = re.match(r'^([A-Za-z])@(-?[\d.]+),(-?[\d.]+)$', t)
        if m: spec.append((m[1], None)); P0[m[1]] = V(float(m[2]), float(m[3])); continue
        m = re.match(r'^([A-Za-z])(\d+(?:,\d+)*)$', t)
        if not m: raise ValueError((D['key'], t))
        spec.append((m[1], None)); P0[m[1]] = np.mean([CUR['nodes'][int(k)] for k in m[2].split(',')], 0)
    free = [k for k, e in spec if e is None]; x0 = np.concatenate([P0[k] for k in free]) if free else np.zeros(0); S = []
    for t in D['strokes'].split():
        m = re.match(r'^(\*?)([~o]?)([A-Za-z]+)(?:@([A-Za-z]))?(?:/(\d+))?$', t)
        if not m: raise ValueError((D['key'], t))
        S.append(dict(name=m[3], k={'': 'l', '~': 'a', 'o': 'o'}[m[2]], at=m[4], use=m[5], w=1 if m[1] else 0))
    G = globals()
    def points(x):
        P = {k: x[2 * i:2 * i + 2] for i, k in enumerate(free)}
        for k, e in spec:
            if e is not None: P[k] = np.asarray(eval(e, G, P), float) if not k.islower() or True else None
        return P
    P = points(x0); near = {}
    for i, s in enumerate(S):
        if s['k'] == 'a' and not s['at']:
            q = [int(s['use'])] if s['use'] else arcs_near([P[c] for c in s['name']], 14 if len(s['name']) > 2 else 25)
            if q: near[i] = q[0]
    def samples(i, a, b):
        s = CUR['strokes'][near[i]]; c, r = crc(near[i]); t = np.linspace(s['a'][0], s['a'][1], 13); p = np.c_[c[0] + r * np.cos(t), c[1] + r * np.sin(t)]; u = b - a; q = ((p - a) @ u) / (u @ u); return p[(q > .05) & (q < .95)]
    SM = {i: samples(i, P[S[i]['name'][0]], P[S[i]['name'][-1]]) for i in near}
    def hard(P):
        r = []
        for s in S:
            Q = [P[c] for c in s['name']]
            if s['k'] == 'l' and len(Q) > 2:
                a, b = max(((p, q) for i, p in enumerate(Q) for q in Q[i + 1:]), key=lambda t: dist(*t)); r += [ldist(p, a, b) for p in Q]
            elif s['k'] != 'l' and len(Q) > 3 and not s['at']: C = circle_of(Q); r += [cdist(p, C) for p in Q]
        return r
    def soft(P):
        r = []
        for i, p in SM.items():
            Q = [P[c] for c in S[i]['name']]
            if len(Q) > 2 and len(p): C = circle_of(Q); r += [.35 * max(-40, min(40, cdist(v, C))) for v in p]
        return r
    x = x0; h = hard(P)
    if free and (h and max(map(abs, h)) > 1e-7 or SM):
        for w in (1., 10., 100., 1e3, 1e4):
            f = lambda x: np.array(list((x - x0)) + [w * v for v in hard(points(x))] + soft(points(x))); x = least_squares(f, x, method='trf', x_scale=1., max_nfev=60).x
    P = points(x); h = hard(P); out = []
    for i, s in enumerate(S):
        Q = [P[c] for c in s['name']]; d = dict(name=s['name'], k=s['k'], w=s['w'])
        if s['k'] == 'l':
            a, b = max(((p, q) for j, p in enumerate(Q) for q in Q[j + 1:]), key=lambda t: dist(*t)); d['path'] = [a.tolist(), b.tolist()]
        else:
            if s['at']: C = (P[s['at']], dist(P[s['at']], Q[0]))
            elif len(Q) > 2: C = circle_of(Q)
            elif i in near:
                c, r = crc(near[i]); m = mid(*Q); e = dist(*Q) / 2; r = max(r, e * 1.001); k = unit(rot(Q[1] - Q[0])) * math.sqrt(r * r - e * e); C = (min((m + k, m - k), key=lambda q: dist(q, c)), r)
            else: C = None; d['k'] = 'l'; d['path'] = [q.tolist() for q in Q]; print(D['key'], s['name'], 'no arc in the print, drawn straight')
            if C:
                f = lambda p: math.atan2(p[1] - C[0][1], p[0] - C[0][0]); a = f(Q[0])
                if s['k'] == 'o': b = a + 2 * math.pi
                else:
                    b = f(Q[-1]); t = [f(q) for q in Q[1:-1]] or ([f(p) for p in SM.get(i, [])[len(SM.get(i, [])) // 2:][:1]] if i in SM and len(SM[i]) else [])
                    up = (b - a) % (2 * math.pi); g = lambda v: (v - a) % (2 * math.pi); b = a + up if (all(g(v) < up + 1e-6 for v in t) if t else up < math.pi) else a + up - 2 * math.pi
                    if t and not (all(g(v) < up + 1e-6 for v in t) or all(g(v) > up - 1e-6 for v in t)): print(D['key'], s['name'], 'the middle points lie on both sides of the ends')
                N = max(1, math.ceil(abs(b - a) / (math.pi / 6))); path = []; q = 4 / 3 * math.tan((b - a) / N / 4) * C[1]
                for j in range(N + 1):
                    t = a + (b - a) * j / N; p = C[0] + C[1] * V(math.cos(t), math.sin(t)); u = V(-math.sin(t), math.cos(t)) * q
                    if j: path.append((p - u).tolist())
                    path.append(p.tolist())
                    if j < N: path.append((p + u).tolist())
                d['path'] = path; d['c'] = C[0].tolist(); d['r'] = C[1]
        out.append(d)
    mv = max((dist(P[k], P0[k]) for k in free), default=0); used = {c for s in S for c in s['name']} | {c for c, e in spec if c.isupper()}
    W = []
    for t in filter(None, (v.strip() for v in D.get('words', '').split(';'))):
        m = re.match(r'^(.+?)\s*=\s*(.+?)\s*@\s*(\S+)$', t)
        if not m: raise ValueError((D['key'], 'word', t))
        at_ = m[3]; g = re.match(r'^(-?[\d.]+),(-?[\d.]+)(?:\^(-?[\d.]+))?$', at_)
        o_ = re.match(r'^([A-Za-z])>([ea]?)(-?[\d.]+),(-?[\d.]+)(?:\^(-?[\d.]+))?$', at_); l_ = re.match(r'^([A-Za-z])\^(-?[\d.]+)$', at_)
        if g: W.append(dict(ar=m[1], en=m[2], xy=[float(g[1]), float(g[2])], turn=float(g[3] or 0)))
        elif o_: W.append(dict(ar=m[1], en=m[2], point=o_[1], off=[float(o_[3]), float(o_[4])], lang=o_[2], turn=float(o_[5] or 0)))   # @T>12,-3 : the middle of the words 12 mm to the right of T and 3 mm below; @T>e12,-3 only in the English form
        elif l_: W.append(dict(ar=m[1], en=m[2], point=l_[1], slant=float(l_[2])))                                                          # @A^60 : the words begin at A and go up at 60 degrees
        elif at_ == 'title': W.append(dict(ar=m[1], en=m[2], title=1))
        elif re.match(r'^[A-Za-z]$', at_):
            if at_ not in P: raise ValueError((D['key'], 'word at a point that is not there', at_))
            W.append(dict(ar=m[1], en=m[2], point=at_))
        elif re.match(r'^[A-Za-z]{2}$', at_):
            if not any(at_[0] in q['name'] and at_[1] in q['name'] for q in S): raise ValueError((D['key'], 'word along a stroke that is not there', at_))
            W.append(dict(ar=m[1], en=m[2], along=at_))
        else: raise ValueError((D['key'], 'place of a word', at_))
    return dict(words=W, unit=D['unit'], page=D['key'].split('.')[0], pts={c: [round(float(v), 3) for v in P[c]] for c, e in spec if c in used}, strokes=[dict(s, path=[[round(v, 3) for v in p] for p in s['path']]) for s in out], change=D['change'], label=lab, moved=round(mv, 1), left=round(max(map(abs, h), default=0), 5))


def read(f):
    out = []
    for k0, l in enumerate(f.read_text(encoding='utf-8').split('\n'), 1):
        if not re.match(r'P\d{4}\.\d', l): continue
        v = [x.strip() for x in l.split('|')]
        if not 4 <= len(v) <= 6: print(f.name, k0, 'has', len(v), 'fields'); continue
        k, u, p, s = v[:4]; c, w = (v[4:] + ['', ''])[:2]; k, _, src = k.partition('='); k = k.strip(); pg, _, i = (src or k).strip().partition('.')
        F = PAGES.setdefault(pg, json.load(open(R / 'trace' / (pg + '.json')))); out.append(dict(key=k, unit=int(u), points=p, strokes=s, change=c, words=w, trace=F[int(i) - 1] if i.isdigit() and int(i) <= len(F) else dict(nodes=[], strokes=[])))
    return out


def main():                                                                # a function, so that no name here hides a function of the constructions
    import os
    want = sys.argv[1:]; L = [d for f in sorted((R / 'defs').glob('*.txt')) for d in read(f)]; seen = collections.Counter(d['key'] for d in L); O = R / 'out'; O.mkdir(exist_ok=True); done = {}
    for k, n in seen.items():
        if n > 1: print(k, 'is defined', n, 'times')
    for d in L:                                                            # every page has a file of its own, so that several readers can work at the same time
        pg = d['key'].split('.')[0]
        if want and not any(w.split('.')[0] == pg for w in want): continue
        try: done.setdefault(pg, {})[d['key']] = r = solve(d); RES[d['key']] = r
        except Exception as e: print(d['key'], 'ERROR', type(e).__name__, e); continue
        if r['moved'] > 25 or r['left'] > .01: print(d['key'], 'moved', r['moved'], 'left', r['left'])
    for pg, v in done.items(): t = O / (pg + '.tmp%d' % os.getpid()); t.write_text(json.dumps(v, ensure_ascii=False), encoding='utf-8'); os.replace(t, O / (pg + '.json'))
    print(sum(map(len, done.values())), 'drawings built')


if __name__ == '__main__': main()
