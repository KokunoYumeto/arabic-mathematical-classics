# -*- coding: utf-8 -*-
"""stars7.py: the exact test: the rank of a star is the number of stars with a smaller longitude plus its place among those with the same (one number, 387, is skipped).      Claude Opus 5.6 at effort max, 30 December 2026"""
import contextlib, io, bisect
with contextlib.redirect_stdout(io.StringIO()):
    from stars5 import *
SKIP = 387
def rng(x, i):      # ranks that star i can have with the longitude x, all others as they are now
    a = bisect.bisect_left(SRT, x); b = bisect.bisect_right(SRT, x)
    if FIN[i] < x: a -= 1; b -= 1
    elif FIN[i] == x: b -= 1
    a += 1; b += 1; g = lambda r: r + (1 if r >= SKIP else 0); return g(a), g(b)
q_ = lambda s, g, m: s * 1800 + g * 60 + m
HOLD = {681: q_(11, 9, 0), 1023: q_(10, 9, 0), 786: q_(1, 5, 0), 788: q_(0, 27, 50)}; FIN.update(HOLD)      # found from the steps in the ranks
CH = []
for rnd in range(6):
    SRT = sorted(FIN[i] for i in range(1, N + 1)); ch = 0
    for i in range(1, N + 1):
        j = PAIR.get(i); C = list(dict.fromkeys([FIN[i]] + list(A[i]) + ([LON[j]] if j else [])))
        def fit(x):
            a, b = rng(x, i); return min((0 if a <= r <= b else min(abs(r - a), abs(r - b)) for r in RK[i]), default=None)
        F = [(fit(x), k, x) for k, x in enumerate(C)]
        if F[0][0] is None or F[0][0] == 0 or i in HOLD: continue
        best1 = min(F)
        if best1[0] == 0 or (best1[0] <= 1 and F[0][0] >= 4):
            CH.append((rnd, i, S(FIN[i]), S(best1[2]), F[0][0], best1[0])); FIN[i] = best1[2]; ch += 1; SRT = sorted(FIN[q] for q in range(1, N + 1))
    if not ch: break
SRT = sorted(FIN[i] for i in range(1, N + 1)); POS = {i: rng(FIN[i], i) for i in range(1, N + 1)}
# ranks: the readings where they fit, each once; then the free numbers by likeness
RF = {}; used = {}
for i in range(1, N + 1):
    for r in RK[i]:
        if POS[i][0] <= r <= POS[i][1] and r not in used: RF[i] = r; used[r] = i; break
left = [i for i in range(1, N + 1) if i not in RF]; free = [r for r in range(1, N + 2) if r not in used and r != SKIP]
def like(a, b): a, b = str(a), str(b); return sum(x == y for x, y in zip(a, b)) + (len(a) == len(b))
for i in sorted(left, key=lambda i: POS[i][1] - POS[i][0]):
    C = [r for r in free if POS[i][0] <= r <= POS[i][1]]
    if C: r = max(C, key=lambda r: (max((like(r, q) for q in RK[i]), default=0), -r)); RF[i] = r; free.remove(r)
if __name__ == '__main__':
    print('longitudes changed by the exact test:'); [print('  ', *c, 'Ptolemy', S(LON[PAIR[c[1]]]) if PAIR.get(c[1]) else '-', 'rank', RK[c[1]]) for c in CH]
    print('ranks as read:', len(used), 'filled', len(RF) - len(used), 'left', [i for i in range(1, N + 1) if i not in RF], 'free', free)
    print('longitudes: Ptolemy + 13:', sum(1 for i in PAIR if FIN[i] == LON[PAIR[i]]), 'of', len(PAIR), '| other:', [(i, S(FIN[i]), S(LON[PAIR[i]])) for i in sorted(PAIR) if FIN[i] != LON[PAIR[i]]])
    print('stars whose rank does not fit:'); [print('  ', i, 'P%04d/%d' % R[i - 1][:2], S(FIN[i]), 'readings', ' '.join(S(x) for x in A[i]), 'Ptolemy', S(LON[PAIR[i]]) if PAIR.get(i) else '-', 'rank read', RK[i], 'must be %d to %d ->' % POS[i], RF.get(i)) for i in left]
