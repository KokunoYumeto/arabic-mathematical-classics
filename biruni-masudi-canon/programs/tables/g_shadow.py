import math, rel; from rel import *
# shadows (tangents, radius 1): 2-6 S, 7-11 difference to the next, 12-16 difference of the differences
N = {}; i = 0; EX = {}
for n in range(866, 871):
    for k, p, l, c in cells(n):
        i += 1
        if i > 90: break
        for a, j in (('S', 2), ('D', 7), ('E', 12)): N[a, i] = Num(n, k, p, l, c, j, 5)
        EX[i] = math.tan(math.radians(i)) * 60 ** 4 if i < 90 else None
R = []
for i in range(1, 90):
    if i < 89:
        R += [(('S', i), lambda s, d: s - d, [('S', i + 1), ('D', i)], 0), (('D', i), lambda s, q: q - s, [('S', i), ('S', i + 1)], 0), (('S', i + 1), lambda s, d: s + d, [('S', i), ('D', i)], 0)]
        b = ('D', i - 1) if i > 1 else ('S', 1)
        R += [(('E', i), lambda d, q: q - d, [b, ('D', i)], 0), (b, lambda e, q: q - e, [('E', i), ('D', i)], 0), (('D', i), lambda e, d: d + e, [('E', i), b], 0)]
    R.append((('S', i), (lambda e: (lambda: e))(EX[i]), [], 2 + EX[i] * 2e-6))
bad = solve(N, R); report(N, bad, 60)
for b in bad[:60]: print('   ', b[0], 'P%04d row %d' % (N[b[0]].n, N[b[0]].k), split(int(b[1]), 5), 'relation gives', split(int(round(b[2])), 5), b[3])
save('shadow', N.values())
