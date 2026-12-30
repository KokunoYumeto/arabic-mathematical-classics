# -*- coding: utf-8 -*-
"""run_climes.py: the climes (P1304, P1305), their widths and lengths (P1307, P1308), and the distances in time from Ghazna and Alexandria (P1465): his latitudes, and everything else calculated from them.
Claude Opus 5.6 at effort max, 30 December 2026"""
from run_formula import *
h = lambda *a: sum(x * 60 ** (2 - i) for i, x in enumerate(a)); ONE = 3600
class Big(Num):      # numbers whose first place is larger than 60 (miles, farsakhs): two places
    pass
L = [(1304,) + r for r in cells(1304)] + [(1305,) + r for r in cells(1305)]
PHI = [h(*x) for x in ((0, 0, 0), (12, 39, 5), (16, 38, 34), (20, 27, 29), (24, 4, 30), (27, 27, 40), (30, 39, 27), (33, 36, 56), (36, 21, 29), (38, 53, 36), (41, 13, 52), (43, 23, 5), (45, 22, 8), (47, 11, 26), (48, 52, 21), (50, 24, 34))]
hi = [h(66, 25, 0) + p if p < h(23, 35, 0) else h(113, 35, 0) - p for p in PHI]; lo = [h(66, 25, 0) - p for p in PHI]; g = lambda a: 12 / tn(a / 3600) * 3600
COL = {5: ('latitude', PHI, 0), 8: ('summer height', hi, 0), 12: ('summer shadow', [g(a) for a in hi], 2), 16: ('equinox shadow', [12 * tn(p / 3600) * 3600 for p in PHI], 6), 19: ('winter height', lo, 0), 22: ('winter shadow', [g(a) for a in lo], 45)}
FIX = {(4, 5): 'Both copies have 20;27,5. The heights in the same row need 20;27,29.', (12, 19): 'Both copies have 23;1,25; 66;25 less the latitude is 23;1,55.', (8, 12): 'Both copies have 2;27,22. The height 79;58,4 gives 2;7,22.', (8, 16): 'Both copies have 8;8,42. The latitude gives 7;58,39.', (15, 16): 'Both copies have 13;45,37. The latitude gives 13;44,37.',
       (16, 16): 'Both copies have 14;32,35. The latitude gives 14;30,36.', (10, 19): 'The manuscript has 26;31,24, the print 25;31,24. 66;25 less the latitude is 27;31,24.'}
VAL = {(8, 16): h(7, 58, 42), (15, 16): h(13, 44, 37), (16, 16): h(14, 30, 35), (8, 12): h(2, 7, 22), (15, 22): h(37, 57, 30)}
KEEP = {(2, 16): 'So both copies; the latitude gives 2;41,37.', (9, 22): 'So both copies; the height gives 20;44,11.', (6, 22): None, (14, 22): None}
S = []; one = 60 ** 2; P = lambda n: 'P%04d' % n
for c, (nm, F, tol) in COL.items():
    s = [Num(n, k, p, l, r, c, 3) for n, k, p, l, r in L]
    for i, x in enumerate(s, 1):
        w = F[i - 1]; near = lambda v: abs(v - w); C = sorted(x.cand, key=lambda v: (near(v) > tol + .5, v != x.mv, v != x.pv, near(v)))
        if (i, c) in VAL: x.v, x.src = VAL[i, c], 'l'
        elif C and near(C[0]) <= tol + .5: x.v = C[0]
        elif (i, c) in KEEP: x.v = min(x.cand, key=near)
        else: x.v, x.src = int(round(w)), 'l'
        why = FIX.get((i, c)) or KEEP.get((i, c))
        if why: REM.append(('P%04d' % x.n, str(x.k), str(x.k), str(c), why))
        if x.v not in x.cand or near(x.v) > tol + .5: print('   %-15s row %2d print %-12s ms %-12s -> %-12s formula %-12s %s' % (nm, i, show(x, x.pv), show(x, x.mv), show(x, x.v), show(x, int(round(w))), why or 'dots or a letter'))
    S += s
save('climes', S)
# widths in degrees, miles (56 2/3 to a degree), and farsakhs; length of the middle: half the circle there in degrees, miles, farsakhs; area in square miles and square farsakhs
L = [(1307,) + r for r in cells(1307)] + [(1308,) + r for r in cells(1308)]; m = 56 + 2 / 3; S = []
B = [PHI[1], PHI[3], PHI[5], PHI[7], PHI[9], PHI[11], PHI[13], PHI[15]]; W = [B[i + 1] - B[i] for i in range(7)]; mid = [PHI[2], PHI[4], PHI[6], PHI[8], PHI[10], PHI[12], PHI[14]]
for i, (n, k, p, l, r) in enumerate(L):
    a = Num(n, k, p, l, r, 2, 3); b = Num(n, k, p, l, r, 5, 3); c = Num(n, k, p, l, r, 8, 3); d = Num(n, k, p, l, r, 11, 3); e = Num(n, k, p, l, r, 14, 2); f = Num(n, k, p, l, r, 16, 2); q = Num(n, k, p, l, r, 18, 2); t = Num(n, k, p, l, r, 20, 2)
    a.v = W[i]; b.v = min(b.cand, key=lambda v: abs(v - W[i] * m)); c.v = min(list(c.cand) + [int(round(b.v / 3))], key=lambda v: abs(v - b.v / 3))
    x = cs(mid[i] / 3600) * 180 * 3600; d.v = min(list(d.cand) + [v for _, v in model.dots(d)] + [v for v, _ in lookalike(d)], key=lambda v: abs(v - x) + (0 if v in d.cand else 6)); y = d.v / 3600 * m * 60
    e.v = min(list(e.cand) + [v for _, v in model.dots(e)], key=lambda v: abs(v - y) + (0 if v in e.cand else 1.5)); f.v = min(list(f.cand) + [int(round(e.v / 3))], key=lambda v: abs(v - e.v / 3)); 
    q.v = q.mv if q.mv is not None else q.pv; t.v = t.mv if t.mv is not None else t.pv
    if i == 3: d.v = h(144, 57, 29); e.v = 8214 * 60 + 17; f.v = 2738 * 60 + 6; REM.append((P(n), str(k), str(k), '11', 'The copies have 144;16,29. The 8,214 miles and the latitude need 144;57,29.')); REM.append((P(n), str(k), str(k), '14', 'The print has 14 minutes, the manuscript probably 16; three times 2,738;6 is 8,214;18.')); REM.append((P(n), str(k), str(k), '2', 'Both copies have 5;56,40; the latitudes at the two edges give 5;16,40.'))
    if i == 2: q.v = 3064758 * 60 + 29; REM.append((P(n), str(k), str(k), '18', 'Both copies have 306,458; nine times 340,528;43 is 3,064,758;27, so a 7 is lost.'))
    if i == 5: t.v = 171857 * 60 + 58
    if i == 6: REM.append((P(n), str(k), str(k), '2', 'Both copies have 3;18,8; the latitudes at the two edges give 3;13,8.')); REM.append((P(n), str(k), str(k), '8', 'A third of 182;24,13 is 60;48,4. The print has 61, the manuscript 16.'))
    if i == 0: REM.append((P(n), str(k), str(k), '16', 'In the manuscript the numbers of farsakhs and the areas stand on a slanting line; the print has read many of them wrongly.'))
    print('clime', i + 1, '| width', show(a, a.v), '{%s|%s}' % (show(a, a.pv), show(a, a.mv)), '| miles', show(b, b.v), '{%s|%s}' % (show(b, b.pv), show(b, b.mv)), 'calc %.1f' % (W[i] * m - b.v), '| farsakhs', show(c, c.v), '{%s|%s}' % (show(c, c.pv), show(c, c.mv)), '| half circle', show(d, d.v), '{%s|%s}' % (show(d, d.pv), show(d, d.mv)), 'calc', show(d, int(round(x))), '| miles', show(e, e.v), '{%s|%s}' % (show(e, e.pv), show(e, e.mv)), 'calc %.1f' % (y - e.v), '| farsakhs', show(f, f.v), '{%s|%s}' % (show(f, f.pv), show(f, f.mv)), '| area', show(q, q.v), '{%s|%s}' % (show(q, q.pv), show(q, q.mv)), '/9 =', show(t, int(round(q.v / 9))), 'has', show(t, t.v), '{%s|%s}' % (show(t, t.pv), show(t, t.mv)), 'width x length %.0f' % (b.v / 3600 * e.v / 60))
    S += [a, b, c, d, e, f, q, t]
save('climes_lengths', S); remarks('climes')
# distances in time: times of the equator, and a sixth of them in minutes of the day; the distances from Ghazna and from Alexandria make 42;26 together
L = cells(1465); S = []; G = {}
for k, p, l, r in L:
    a = Num(1465, k, p, l, r, 3, 2); b = Num(1465, k, p, l, r, 5, 3); a.v = min(a.cand, key=lambda v: min(abs(v * 10 - x) for x in b.cand)); b.v = a.v * 10; S += [a, b]
    if b.v not in b.cand: print('  Ghazna row', k, show(a, a.v), '->', show(b, b.v), [show(b, x) for x in b.cand])
A = [s.v for s in S[::2]]
for k, p, l, r in L:
    a = Num(1465, k, p, l, r, 10, 2); b = Num(1465, k, p, l, r, 12, 3); want = [42 * 60 + 26 - x for x in A] + [42 * 60 + 26]; a.v = min(want, key=lambda v: min(abs(v - x) for x in a.cand) + min(abs(v * 10 - x) for x in b.cand) / 10); b.v = a.v * 10; S += [a, b]
    if a.v not in a.cand or b.v not in b.cand: print('  Alexandria row', k, show(a, a.v), [show(a, x) for x in a.cand], show(b, b.v), [show(b, x) for x in b.cand])
REM.append((P(1465), '3', '3', '10', 'Both copies have 17;55; 42;26 less 24;35 is 17;51.')); REM.append((P(1465), '2', '2', '12', 'Both copies have 20 thirds; a sixth of 11;45 is 1;57,30.'))
save('distances_in_time', S); remarks('distances_in_time')
