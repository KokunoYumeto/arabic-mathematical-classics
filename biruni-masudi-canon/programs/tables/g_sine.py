import math, rel; from rel import *
# sine: columns 3-6 S, 7-10 four times the difference, 11-13 the difference (seconds, thirds, fourths; from the minutes 0;15)
N = {}; i = 0; EX = {}
for n in range(782, 800):
    for k, p, l, c in cells(n):
        i += 1; N['S', i] = Num(n, k, p, l, c, 3, 4); N['T', i] = Num(n, k, p, l, c, 7, 4); N['D', i] = Num(n, k, p, l, c, 11, 3); EX[i] = math.sin(math.radians(i / 4)) * 60 ** 4
m = i; R = []
for i in range(1, m + 1):
    R.append((('T', i), lambda d: 4 * d, [('D', i)], 0)); R.append((('D', i), lambda t: t // 4 if t % 4 == 0 else -1, [('T', i)], 0))
    if i < m:
        R.append((('S', i), lambda s, d: s - d, [('S', i + 1), ('D', i)], 0)); R.append((('D', i), lambda s, q: q - s, [('S', i), ('S', i + 1)], 0)); R.append((('S', i + 1), lambda s, d: s + d, [('S', i), ('D', i)], 0))
        R.append((('T', i), lambda s, q: 4 * (q - s), [('S', i), ('S', i + 1)], 0))
for i in range(1, m + 1): R.append((('S', i), (lambda e: (lambda: e))(EX[i]), [], 6))
bad = solve(N, R); report(N, bad)
for b in bad[:40]: print('   ', b[0], 'P%04d row %d' % (N[b[0]].n, N[b[0]].k), split(int(b[1]), 4), 'relation gives', split(int(round(b[2])), 4), b[3])
off = [(i, N['S', i].v - EX[i]) for i in range(1, m + 1) if abs(N['S', i].v - EX[i]) > 3]; print('further than 3 fourths from the true sine:', len(off), [(i, round(x, 1)) for i, x in off][:40])
save('sine', N.values())
