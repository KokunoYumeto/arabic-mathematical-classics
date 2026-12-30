# -*- coding: utf-8 -*-
"""g_exact.py: tables with a formula and a symmetry: declinations (P0956-60), right ascensions (P0967-77), day arcs at Ghazna (P1040-48), noon shadows (P1060-68), rising times at Ghazna (P1135-42).
For every number: print, manuscript, exact value; the reading chosen is the one nearest to the exact value among the witnesses (all places of the table where the same number stands by symmetry are witnesses for each other).
Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, itertools, math, statistics as st, sys; import rel; from rel import *
rad, deg = math.radians, math.degrees; EPS = 23 + 35 / 60; PHI = 33 + 35 / 60; sd, cd, td = (lambda x: math.sin(rad(x))), (lambda x: math.cos(rad(x))), (lambda x: math.tan(rad(x)))
dec = lambda l: deg(math.asin(sd(l) * sd(EPS))); lat = lambda l: deg(math.atan(sd(l) * td(EPS)))
def ra(l): return deg(math.atan2(sd(l) * cd(EPS), cd(l))) % 360
asd = lambda l: deg(math.asin(td(dec(l)) * td(PHI)))
def group(name, N, EX, same=None, show=12, near=None):
    """same: name -> (key, function to bring the value to the key's value and back); numbers with one key are witnesses for one another"""
    K = collections.defaultdict(list)
    for a in N: K[same(a)[0] if same else a].append(a)
    chosen = {}; own = []
    for key, L in K.items():
        cnt = collections.Counter(); e = None
        for a in L:
            f = same(a)[1] if same else (lambda v: v)
            for v, w in N[a].cand.items(): cnt[f(v)] += 1 + (len(w) == w.count('m')) * .5
            e = f(EX[a]) if e is None else e
        if not cnt: continue
        lim = near(L[0]) if near else 0; m = max(cnt, key=lambda v: (cnt[v] - (abs(v - e) > lim) * 3 if near else 0, -abs(v - e), cnt[v])) if near else min(cnt, key=lambda v: (abs(v - e), -cnt[v]))
        # among readings of nearly the same distance the one with more witnesses
        z = [v for v in cnt if abs(v - e) <= abs(m - e) + max(2, abs(m - e) * .3)]; m = max(z, key=lambda v: (cnt[v], -abs(v - e))); chosen[key] = m; own.append((m - e, key))
        for a in L:
            g = same(a)[2] if same else (lambda v: v); s = N[a]; want = g(m); q = min(s.cand, key=lambda v: (abs(v - want), 'p' in s.cand[v])) if s.cand else None      # what the witnesses have here, if it is near; otherwise what the other places have
            s.v, s.src = (q, 'c') if q is not None and (abs(q - want) <= 3 or len(L) == 1 or (abs(q - want) <= 20 and s.pv == s.mv)) else (want, 'r')
    med = st.median(abs(x) for x, _ in own); print('==', name, 'numbers', len(N), 'kept apart', len(K), 'median distance from the exact value', round(med, 1), 'units'); L = report(N, (), 0)
    far = sorted((x for x in own if abs(x[0]) > max(8 * med, 40)), key=lambda x: -abs(x[0])); print('   far from the exact value:', len(far))
    for d, k in far[:show]: a = K[k][0]; print('      ', k, 'P%04d row %d col %d' % N[a].key()[0:0] if False else ('P%04d row %d col %d' % (N[a].n, N[a].k, N[a].c)), 'chosen', split(N[a].v, N[a].w), 'exact', split(int(round(EX[a])), N[a].w), 'readings', [(N[b].pv is not None and split(N[b].pv, N[b].w), N[b].mv is not None and split(N[b].mv, N[b].w)) for b in K[k]][:4])
    return chosen
def declin():
    N, EX = {}, {}; i = 0
    for n in range(956, 961):
        for k, p, l, c in cells(n):
            i += 1
            if i > 90: break
            N['d', i] = Num(n, k, p, l, c, 5, 4); N['b', i] = Num(n, k, p, l, c, 9, 4); EX['d', i] = dec(i) * 216000; EX['b', i] = lat(i) * 216000
    group('declinations and latitudes', N, EX); return N, EX
def ascen():
    N, EX = {}, {}
    for s0, block in ((0, (967, 968, 969)), (4, (971, 972, 973)), (8, (975, 976, 977))):
        i = 0
        for n in block:
            for k, p, l, c in cells(n):
                i += 1
                for q in range(4): z = 30 * (s0 + q) + i; N[z] = Num(n, k, p, l, c, 2 + 4 * q, 4); EX[z] = (ra(z) if z < 360 else 360) * 216000
    H_ = 180 * 216000
    def same(z):
        if z <= 90: return z, (lambda v: v), (lambda v: v)
        if z <= 180: return 180 - z, (lambda v: H_ - v), (lambda v: H_ - v)
        if z <= 270: return z - 180, (lambda v: v - H_), (lambda v: v + H_)
        return 360 - z, (lambda v: 2 * H_ - v), (lambda v: 2 * H_ - v)
    group('right ascensions', N, EX, same); return N, EX
def daylen():
    N, EX = {}, {}; i = 0
    for n in range(1040, 1049):
        for k, p, l, c in cells(n):
            i += 1
            if i > 180: break
            h = (90 + asd(90 + i)) * 2 / 15
            for a, j, v in (('h', 3, h), ('t', 7, h * 15 / 12), ('a', 11, 90 - PHI + dec(90 + i))): N[a, i] = Num(n, k, p, l, c, j, 4); EX[a, i] = v * 216000
    return N, EX
def day():
    N, EX = daylen(); R = []
    for i in range(1, 181):
        if ('h', i) not in N: continue
        R += [(('t', i), lambda h: (h * 5 + 2) // 4, [('h', i)], 1), (('h', i), lambda t: (t * 4 + 2) // 5, [('t', i)], 1)]
        for a in 'hta': R.append(((a, i), (lambda e: (lambda: e))(EX[a, i]), [], 60 if a == 'a' else 400))
        if ('a', 180 - i) in N and i != 90: R.append((('a', i), (lambda v: 2 * (90 - PHI) * 216000 - v), [('a', 180 - i)], 2))
    bad = solve(N, R); print('== day arcs at Ghazna'); report(N, bad, 0); return N, EX, bad
def shadow():
    N, EX = {}, {}; i = 0; R = []
    for n in range(1060, 1069):
        for k, p, l, c in cells(n):
            i += 1
            if i > 180: break
            h = 90 - PHI + dec(90 + i)
            N['u', i] = Num(n, k, p, l, c, 3, 4); N['v', i] = Num(n, k, p, l, c, 7, 4); EX['u', i] = 12 / td(h) * 216000; EX['v', i] = td(h) * 216000
    group('noon shadows at Ghazna', N, EX); return N, EX
def rising():
    N, EX = {}, {}
    for q, block in enumerate(((1135, 1136), (1137, 1138), (1139, 1140), (1141, 1142))):
        i = 0
        for n in block:
            for k, p, l, c in cells(n):
                i += 1
                if i > 30: break
                for s in range(3): z = 90 * q + 30 * s + i; N[z] = Num(n, k, p, l, c, 2 + 4 * s, 4); EX[z] = ((ra(z) - asd(z)) % 360 if z < 360 else 360) * 216000
    F = 360 * 216000
    group('rising times at Ghazna', N, EX, lambda z: (z, (lambda v: v), (lambda v: v)) if z <= 180 else (360 - z, (lambda v: F - v), (lambda v: F - v))); return N, EX
if __name__ == '__main__':
    N, _ = declin(); save('declination', N.values()); N, _ = ascen(); save('ascension', N.values()); N, EX, bad = day(); save('day', N.values()); N, _ = shadow(); save('noon_shadow', N.values()); N, _ = rising(); save('rising', N.values())
