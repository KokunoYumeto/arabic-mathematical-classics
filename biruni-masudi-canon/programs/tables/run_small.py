# -*- coding: utf-8 -*-
"""run_small.py: the area of the eclipsed segment (P1924) and the beginnings of the sectors (P2755), each with its formula.      Claude Opus 5.6 at effort max, 30 December 2026"""
from run_formula import *
T = 1924; L = cells(T); S = [Num(T, k, p, l, c, 3 + 6 * b, 4) for b in (0, 1) for k, p, l, c in L]
f = lambda i: 12 * (2 * math.asin(i / 42) - math.sin(2 * math.asin(i / 42))) / (2 * math.pi) * 60 ** 3
formula('eclipsed area, by the chord', S, lambda i: f(i) + (0 if i < 5 else 110), 170, own=300); save('eclipsed_area', S); remarks('eclipsed_area')
# the sectors: greatest equation g; circle of the apogee: 90 + 3/4 g and 90 + g; epicycle of radius r: 90 + arc of the sine r/2, 90 + arc of the sine r
T = 2755; L = cells(T); S = []; h = lambda *a: sum(x * 60 ** (2 - i) for i, x in enumerate(a))
FIX = {(1, 2): (h(95, 2, 7), 'Both copies have 95;7,0. The number is 90 and three quarters of 6;42,49, as in the other rows; the letter for 2 is lost.'), (1, 8): (h(93, 6, 18), 'Both copies have 92;11,18. The radius 6;30 gives 93;6,18.'), (2, 8): (h(95, 29, 58), 'Dots: both copies have 18 seconds.'),
       (4, 5): (h(91, 59, 3), 'Dots: both copies have 19 minutes.'), (4, 11): (h(91, 59, 3), 'Dots: both copies have 19 minutes.'), (5, 5): (h(92, 23, 17), 'Dots: the copies have 57 seconds.'), (5, 8): (h(111, 4, 58), 'Dots: both copies have 18 seconds.'), (6, 8): (h(100, 48, 25), 'Both copies have 47 minutes. The radius 22;30 gives 100;48,25.')}
for col in (2, 5, 8, 11):
    for k, p, l, c in L:
        s = Num(T, k, p, l, c, col, 3)
        if (k, col) == (3, 5): s.v = s.pv      # 12;37,39: three quarters of it are 9;28,14
        if (k, col) in FIX: s.v = FIX[k, col][0]; s.src = 'l'; REM.append(('P2755', str(k), str(k), str(col), FIX[k, col][1]))
        S.append(s); print('P2755 row %d col %2d: print %-10s manuscript %-10s -> %s' % (k, col, show(s, s.pv), show(s, s.mv), show(s, s.v)))
save('sectors', S); remarks('sectors')
