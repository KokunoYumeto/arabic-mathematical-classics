from stars2 import *
S = lambda x: '%d;%d;%d' % (x // 1800, x % 1800 // 60, x % 60); T = lambda x: '%d;%d' % (x // 60, x % 60)
RK = [None] + [[v for v in (best.tab.num(x) for _, x in cand(c, p, l, 1)) if v is not None] for n, k, p, l, c in R]
def prefer(i):      # the longitude to start from: Ptolemy's if a copy has it, else the manuscript's
    j = PAIR.get(i)
    if j and LON[j] in A[i]: return LON[j]
    return next(iter(A[i]), None)
L0 = [None] + [prefer(i) for i in range(1, N + 1)]
# monotone chain: stars whose rank (either copy) and longitude agree with the others
import bisect
def chain(pts):      # longest chain with rank increasing and longitude not decreasing
    pts = sorted(set(pts)); tails = []; idx = []; prev = {}
    for q, (r, x, i) in enumerate(pts):
        k = bisect.bisect_right(tails, x); prev[q] = idx[k - 1] if k else None
        if k == len(tails): tails.append(x); idx.append(q)
        else: tails[k] = x; idx[k] = q
    o = []; q = idx[-1]
    while q is not None: o.append(pts[q]); q = prev[q]
    return o[::-1]
pts = [(r, x, i) for i in range(1, N + 1) for r in RK[i] for x in ([L0[i]] if PAIR.get(i) and L0[i] == LON[PAIR[i]] else list(A[i])) if 1 <= r <= N + 5]
G = chain(pts); g = {}
for r, x, i in G: g.setdefault(i, (r, x))
RR = sorted((r, x) for r, x in g.values()); rs = [r for r, _ in RR]
def bounds(r):
    a = bisect.bisect_left(rs, r); lo = RR[a - 1][1] if a else 0; b = bisect.bisect_right(rs, r); hi = RR[b][1] if b < len(RR) else 21600
    return lo, hi
def rank_range(x):      # which ranks a longitude can have
    lo = max([r for r, y in RR if y < x], default=0); hi = min([r for r, y in RR if y > x], default=N + 1); return lo + 1, hi - 1
if __name__ == '__main__':
    print('stars whose rank and longitude fit into one chain:', len(g), 'of', N); used = collections.Counter(r for r, _ in g.values()); free = [r for r in range(1, N + 1) if r not in used]; print('ranks not yet used', len(free), free)
    out = [i for i in range(1, N + 1) if i not in g]; print(len(out), 'stars outside the chain')
    for i in out:
        j = PAIR.get(i); n, k = R[i - 1][:2]; a, b = rank_range(LON[j]) if j else (None, None)
        print('  ', i, 'P%04d/%d' % (n, k), P_[j]['constellation'] + P_[j]['index'] + P_[j]['outside'] if j else '-', 'rank', RK[i], 'asks for', ' or '.join('%s to %s' % tuple(S(z) for z in bounds(r)) for r in RK[i]), '| readings', ' '.join(S(x) for x in A[i]), '| Ptolemy', S(LON[j]) if j else '-', 'would have rank %s to %s' % (a, b), 'free: %s' % [r for r in free if a and a <= r <= b])
