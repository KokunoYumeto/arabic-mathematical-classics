from star_cat import *
R = rows(); N = len(R); M = len(PT); P_ = [None] + [PT[i] for i in range(1, M + 1)]
LON = [None] + [((int(t['lon_sign']) - 1) * 1800 + int(t['lon_deg']) * 60 + int(t['lon_min']) + 780) % 21600 for t in P_[1:]]; LAT = [None] + [int(t['lat_deg']) * 60 + int(t['lat_min']) for t in P_[1:]]
A = [None] + [nums(c, p, l, (4, 5, 6), (1800, 60, 1)) for n, k, p, l, c in R]; B = [None] + [nums(c, p, l, (7, 8), (60, 1)) for n, k, p, l, c in R]
def d(x, y): return abs((x - y + 10800) % 21600 - 10800)
def cost(i, j):
    a = min((d(x, LON[j]) for x in A[i]), default=99999); b = min((abs(x - LAT[j]) for x in B[i]), default=99999); f = lambda e: 0 if e == 0 else .35 if e <= 45 else .6 if e % 60 == 0 else .8 if e < 200 else 1
    return f(a) + f(b)
INF = 1e9; C = {(0, 0): (0, None)}
for i in range(N + 1):
    for j in range(max(0, i - 12), min(M, i + 12) + 1):
        if (i, j) == (0, 0): continue
        o = []
        if i and j and (i - 1, j - 1) in C: o.append((C[i - 1, j - 1][0] + cost(i, j), (i - 1, j - 1)))
        if i and (i - 1, j) in C: o.append((C[i - 1, j][0] + 1.3, (i - 1, j)))
        if j and (i, j - 1) in C: o.append((C[i, j - 1][0] + 1.3, (i, j - 1)))
        if o: C[i, j] = min(o)
q = (N, M); PAIR = {}; extra = []; miss = []
while q != (0, 0):
    r = C[q][1]
    if r == (q[0] - 1, q[1] - 1): PAIR[q[0]] = q[1]
    elif r[0] == q[0] - 1: extra.append(q[0])
    else: miss.append(q[1])
    q = r
if __name__ == '__main__':
    S = lambda x: '%d;%d;%d' % (x // 1800, x % 1800 // 60, x % 60); T = lambda x: '%d;%d' % (x // 60, x % 60)
    print('total cost', C[N, M][0], '| stars of al-Biruni without a partner', [(i, 'P%04d/%d' % R[i - 1][:2], R[i - 1][4][3]) for i in sorted(extra)], '| of Ptolemy', [(j, P_[j]['constellation'] + P_[j]['index'] + P_[j]['outside'], S(LON[j]), T(LAT[j])) for j in sorted(miss)])
    c = collections.Counter(); far = []
    for i, j in sorted(PAIR.items()):
        a = LON[j] in A[i]; b = LAT[j] in B[i]; c['longitude ' + ('same' if a else 'other')] += 1; c['latitude ' + ('same' if b else 'other')] += 1
        if not a or not b: far.append((i, j, P_[j]['constellation'] + P_[j]['index'] + P_[j]['outside'], 'P%04d/%d' % R[i - 1][:2], '' if a else 'lon %s [Ptolemy %s]' % (' '.join(S(x) for x in A[i]), S(LON[j])), '' if b else 'lat %s [Ptolemy %s]' % (' '.join(T(x) for x in B[i]), T(LAT[j]))))
    print(c, len(far))
    for f in far: print('  ', *f)
