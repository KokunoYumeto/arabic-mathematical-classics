from stars4 import *
FIN.update({109: 6 * 1800 + 4 * 60 + 20, 176: 10 * 1800 + 25 * 60})
order = sorted(range(1, N + 1), key=lambda i: FIN[i]); lo = {}; hi = {}
for a in range(N):      # the ranks that a star of this longitude can have (stars of the same longitude share them)
    x = FIN[order[a]]
    lo.setdefault(x, a + 1); hi[x] = a + 1
RF = {}; used = {}
for i in range(1, N + 1):
    ok = [r for r in RK[i] if lo[FIN[i]] <= r <= hi[FIN[i]]]
    if ok:
        r = ok[0]
        if r in used:      # two stars claim it
            ok2 = [q for q in ok if q not in used]
            if ok2: r = ok2[0]
            else: continue
        RF[i] = r; used[r] = i
if __name__ == '__main__':
    print('ranks that fit exactly:', len(RF), 'of', N)
    left = [i for i in range(1, N + 1) if i not in RF]; free = [r for r in range(1, N + 1) if r not in used]
    print(len(left), 'stars left; free ranks', len(free), free)
    for i in left: print('  ', i, 'P%04d/%d' % R[i - 1][:2], S(FIN[i]), 'readings', ' '.join(S(x) for x in A[i]), 'Ptolemy', S(LON[PAIR[i]]) if PAIR.get(i) else '-', 'rank read', RK[i], 'possible %d to %d' % (lo[FIN[i]], hi[FIN[i]]), 'free there:', [r for r in free if lo[FIN[i]] <= r <= hi[FIN[i]]], 'rank held by', [used.get(r) for r in RK[i]])
