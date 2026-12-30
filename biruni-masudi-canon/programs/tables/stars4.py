# -*- coding: utf-8 -*-
"""stars4.py: the final numbers of the star catalogue. Longitude: print, manuscript, or Ptolemy + 13 degrees, decided by the rank of the star in the order of longitude (al-Biruni's second column, which he made from his own longitudes).
Latitude: print or manuscript; only where the letters without dots allow it, Ptolemy's. Ranks: the free numbers.      Claude Opus 5.6 at effort max, 30 December 2026"""
from stars3 import *
PAIR.update({435: 434, 577: 576, 612: 611})
class V: pass
def vary(cells_, un, target, lost=False):      # can the reading become the target by the dots, or by one letter of like shape? returns 'dots', 'letter', or ''
    s = V(); s.w = len(un); s.cand = {}
    for x in cells_:
        z = 0; y = x
        for u in un: z = z * 60 + y // u; y %= u
        s.cand[z] = 'x'
    z = 0; y = target
    for u in un: z = z * 60 + y // u; y %= u
    if any(z == b for _, b in model.dots(s)): return 'dots'
    if any(z == b for b, _ in lookalike_(s, lost)): return 'letter'
    return ''
FIN = {}; note = {}; amb = []
for i in range(1, N + 1):
    j = PAIR.get(i); q = LON[j] if j else None; rd = list(A[i]); ms_first = [x for x, w in A[i].items() if 'p' not in w] + [x for x, w in A[i].items() if 'p' in w]; iv = [bounds(r) for r in RK[i]]; inside = lambda x: any(a <= x <= b for a, b in iv)
    if q in A[i]: FIN[i] = q; continue
    ok = [x for x in ms_first if inside(x)]
    if q is not None and inside(q) and not ok: FIN[i] = q; note[i] = 'rank'
    elif ok and (q is None or not inside(q)): FIN[i] = ok[0]
    elif q is None: FIN[i] = ms_first[0]
    elif ok and inside(q):      # the rank allows both
        h = vary(A[i], (1800, 60, 1), q); amb.append((i, h)); FIN[i] = q if h == 'dots' else ok[0]
    else:      # neither (the rank is wrong too, or missing)
        h = vary(A[i], (1800, 60, 1), q, True); FIN[i] = q if h or d(ms_first[0], q) >= 100 else ms_first[0]; note[i] = 'no rank'; amb.append((i, 'none ' + h))
if __name__ == '__main__':
    c = collections.Counter()
    for i in range(1, N + 1): c['both' if len(A[i]) == 1 and FIN[i] in A[i] else 'one of the copies' if FIN[i] in A[i] else 'Ptolemy with the rank' if note.get(i) == 'rank' else 'Ptolemy'] += 1
    print(c)
    print('changed against both copies:'); [print('  ', i, 'P%04d/%d' % R[i - 1][:2], 'copies', ' '.join(S(x) for x in A[i]), '->', S(FIN[i]), 'rank', RK[i], note.get(i, ''), vary(A[i], (1800, 60, 1), FIN[i])) for i in range(1, N + 1) if FIN[i] not in A[i]]
    print('kept against Ptolemy:'); [print('  ', i, 'P%04d/%d' % R[i - 1][:2], S(FIN[i]), 'Ptolemy', S(LON[PAIR[i]]), 'rank', RK[i], 'allows', ' '.join('%s-%s' % tuple(S(z) for z in bounds(r)) for r in RK[i])) for i in range(1, N + 1) if PAIR.get(i) and FIN[i] != LON[PAIR[i]]]
    print('not decided by the rank:', amb)
