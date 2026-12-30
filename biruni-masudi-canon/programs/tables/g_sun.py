import math, rel; from rel import *
# equation of the Sun (P1622-P1633): number, S (degrees, minutes, seconds, thirds), D (minutes, seconds, thirds) = difference to the next line; three columns to a page, 360 lines
N = {}; order = []
for a in range(4):
    T = [cells(n) for n in (1622 + 3 * a, 1623 + 3 * a, 1624 + 3 * a)]; L = [x for t in zip((1622 + 3 * a, 1623 + 3 * a, 1624 + 3 * a), T) for x in [(t[0],) + r for r in t[1]]]
    for g in range(3):
        for q, (n, k, p, l, c) in enumerate(L):
            i = a * 90 + g * 30 + q + 1; N['S', i] = Num(n, k, p, l, c, 2 + 8 * g, 4); N['D', i] = Num(n, k, p, l, c, 6 + 8 * g, 3)
print(len(N), [N['S', i].v and split(N['S', i].v, 4) for i in (1, 2, 3, 90, 91, 180, 181, 270, 360)])
# sign of the difference from the course of the equation
val = lambda k, i: N[k, i].v
sg = {}
for i in range(1, 361):
    j = i % 360 + 1; s, t, d = val('S', i), val('S', j), val('D', i)
    if None in (s, t, d): sg[i] = 0
    else: sg[i] = 1 if abs(s + d - t) <= abs(s - d - t) else -1
runs = []; 
for i in range(1, 361):
    m = sum(sg[(j - 1) % 360 + 1] for j in range(i - 4, i + 5)); sg[i] = 1 if m > 0 else -1
    if not runs or runs[-1][0] != sg[i]: runs.append([sg[i], i])
print('direction of the equation:', runs)
R = []
for i in range(1, 361):
    j = i % 360 + 1; s = sg[i]
    R += [(('S', j), lambda x, d, s=s: x + s * d, [('S', i), ('D', i)], 0), (('S', i), lambda y, d, s=s: y - s * d, [('S', j), ('D', i)], 0), (('D', i), lambda x, y, s=s: s * (y - x), [('S', i), ('S', j)], 0)]
bad = solve(N, R); report(N, bad, 80)
if __name__ == '__main__':
    # the model: S = A - or + atan(e sin(i+B) / (1 + e cos(i+B)))
    import itertools
    one = 60 ** 3; V = {i: val('S', i) / one for i in range(1, 361)}
    def q(k, e): k = math.radians(k); return math.degrees(math.atan2(e * math.sin(k), 1 + e * math.cos(k)))
    best_ = None
    import statistics as st
    def cost(p): e, B, A, z = p; return sum(min(abs(V[i] - A - z * q(i + B, e)), .02) for i in V)
    P = min(((e / 60, B, A, z) for z in (1, -1) for e in (2.05, 2.075, 2.1) for B in range(0, 360, 2) for A in (1.97, 1.985, 2.0)), key=cost); st_ = [.02 / 60, 1, .01]
    for _ in range(60):
        for u in range(3):
            for s in (1, -1):
                Q = list(P); Q[u] += s * st_[u]; Q = tuple(Q)
                if cost(Q) < cost(P): P = Q; break
            else: st_[u] *= .6
    e, B, A, z = P; print('eccentricity %.5f of 60, shift %.4f degrees, constant %.6f = %s, sign %d, greatest equation %.5f' % (e * 60, B, A, split(round(A * one), 4), z, math.degrees(math.asin(e))), 'mean distance %.1f thirds' % (cost(P) / 360 * one))
    F = [(i, round((V[i] - A - z * q(i + B, e)) * one)) for i in V]; print('far from the model:', [x for x in F if abs(x[1]) > 40][:40])
    for b in bad[:60]: print('   ', b[0], 'P%04d row %d' % (N[b[0]].n, N[b[0]].k), split(int(b[1]), N[b[0]].w), 'relation gives', split(int(round(b[2])), N[b[0]].w) if b[2] >= 0 else b[2], b[3], 'print', N[b[0]].pv is not None and split(N[b[0]].pv, N[b[0]].w), 'ms', N[b[0]].mv is not None and split(N[b[0]].mv, N[b[0]].w))
