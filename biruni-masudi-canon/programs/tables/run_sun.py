from fold import *
T = R0 = range(1622, 1634); one = 60 ** 3; m = lambda a: (a - 1) % 360 + 1
def three(col, w):      # three columns to a page of three tables
    out = []
    for a in range(4):
        L = [(n,) + r for n in (1622 + 3 * a, 1623 + 3 * a, 1624 + 3 * a) for r in cells(n)]
        for g in range(3): out += [Num(n, k, p, l, c, col + 8 * g, w) for n, k, p, l, c in L]
    return out
S = three(2, 4); D = three(6, 3); sg = [1 if 90 <= i < 266 else -1 for i in range(1, 361)]
fold('Sun, equation', S, [lambda a: (m(356 - a), 4 * one)], ring=True, show=False); fold('Sun, difference', D, [lambda a: (m(355 - a), None)], ring=True, show=False)
for r in range(3):
    X = [(m(a + 1), S[a - 1].v + sg[a - 1] * D[a - 1].v, 1.5) for a in range(1, 361)] + [(a, S[a % 360].v - sg[a - 1] * D[a - 1].v, 1.5) for a in range(1, 361)]
    fold('Sun, equation', S, [lambda a: (m(356 - a), 4 * one)], ring=True, extra=X, show=r == 2)
    X = [(a, abs(S[a % 360].v - S[a - 1].v), 1.5) for a in range(1, 361)]; fold('Sun, difference', D, [lambda a: (m(355 - a), None)], ring=True, extra=X, show=r == 2)
b = [(a, S[a - 1].v + sg[a - 1] * D[a - 1].v - S[a % 360].v) for a in range(1, 361)]; b = [x for x in b if x[1]]; print('differences that do not fit:', len(b), b)
for a, e in b: s = S[a - 1]; t = S[a % 360]; d = D[a - 1]; print('   line', a, 'S', split(s.v, 4), 'D', split(d.v, 3), 'next', split(t.v, 4), 'D would be', split(abs(t.v - s.v), 3), '| D print', d.pv is not None and split(d.pv, 3), 'ms', d.mv is not None and split(d.mv, 3))
save('sun_equation', S + D)
