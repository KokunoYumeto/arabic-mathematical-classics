import math; import g_sun; from g_sun import N, sg; import model; from rel import split, save
one = 60 ** 3
def q(k, e): k = math.radians(k); return math.degrees(math.atan2(e * math.sin(k), 1 + e * math.cos(k)))
V = {i: list(N['S', i].cand) for i in range(1, 361)}
f = lambda i, e, B, A: (A - q(i + B, e / 60)) * one
p, sig, use = model.fit(V, f, (2.0774, 2.0, 2.0), (1e-5, 1e-5, 1e-6)); print('eccentricity %.6f of 60 = %s, shift %.5f, constant %.7f; usual distance %.2f thirds, used %d of 360' % (p[0], split(round(p[0] * 3600), 3), p[1], p[2], sig, len(use)))
res = {i: min(N['S', i].cand, key=lambda v: abs(v - f(i, *p))) - f(i, *p) for i in range(1, 361)}
print('distance by argument:', [round(sum(res[j] for j in range(i, i + 15) if abs(res[j]) < 30) / 15, 1) for i in range(1, 361, 15)])
# exact with e = 2;4,39 (whole numbers), B = 2, A = 2
for e in (2 + 4 / 60 + 38 / 3600, 2 + 4 / 60 + 39 / 3600, 2 + 4 / 60 + 35 / 3600, 2 + 5 / 60): print('e %.5f' % e, [round(sum(abs(res[i] + f(i, *p) - f(i, e, 2, 2)) for i in range(1, 361) if abs(res[i]) < 30) / 360, 2)])
g = lambda a: f(a[1], *p) if a[0] == 'S' else abs(f(a[1] % 360 + 1, *p) - f(a[1], *p))
def give(a):
    i = a[1]; j = i % 360 + 1; h = (i - 2) % 360 + 1
    if a[0] == 'S': return [N['S', h].v + sg[h] * N['D', h].v, N['S', j].v - sg[i] * N['D', i].v]
    return [sg[i] * (N['S', j].v - N['S', i].v)]
S = {a: s for a, s in N.items() if a[0] == 'S'}; D = {a: s for a, s in N.items() if a[0] == 'D'}
o1 = model.settle(S, g, 12, give); o2 = model.settle(D, g, 14, give); o1 = model.settle(S, g, 12, give); model.tell(S, o1); model.tell(D, o2)
b = [(i, N['S', i].v + sg[i] * N['D', i].v - N['S', i % 360 + 1].v) for i in range(1, 361)]; b = [x for x in b if x[1]]; print('differences that do not fit exactly:', len(b), b)
save('sun_equation', N.values())
