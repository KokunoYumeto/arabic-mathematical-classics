# -*- coding: utf-8 -*-
"""run_equinox.py: the 23 observed autumn equinoxes (P1508): time in Egyptian years, days, minutes, seconds, thirds; interval to the one before; the calculated equinox (one length of the year for all); weekdays, dates, longitudes.
Times: the local time is a round number (a quarter or an hour), and the difference in longitude from Ghazna stands in P1465. Claude Opus 5.6 at effort max, 30 December 2026"""
from run_formula import *
T = 1508; L = cells(T); Y = [585, 588, 589, 600, 601, 604, 879, 886, 1576, 1577, 1578, 1579, 1590, 1598, 1606, 1629, 1635, 1717, 1718, 1721, 1763, 1766, 1767]; day = 60 ** 3
q = lambda a, b, c, d: ((a * 60 + b) * 60 + c) * 60 + d
TIME = [q(*x) for x in ((359, 22, 4, 20), (359, 52, 4, 20), (360, 7, 4, 20), (362, 37, 4, 20), (362, 52, 4, 20), (363, 22, 4, 20), (66, 12, 4, 20), (67, 54, 34, 20), (234, 6, 8, 20), (234, 1, 10, 50), (234, 21, 33, 20), (234, 33, 43, 20), (237, 27, 23, 20), (239, 1, 33, 20), (241, 4, 5, 50), (246, 38, 20, 50), (248, 4, 43, 20), (268, 0, 7, 40), (268, 17, 37, 40), (268, 56, 33, 20), (279, 4, 13, 10), (279, 47, 30, 0), (280, 0, 1, 30))]
PLACE = [('Alexandria', 51, 54)] * 8 + [('Baghdad', 70, 0)] * 3 + [('Damascus', 60, 0), ('Baghdad', 70, 0), ('Nishapur', 85, 0), ('Samarra', 69, 45), ('Raqqa', 63, 39), ('Balkh', 91, 0), ('Shiraz', 78, 34), ('Shiraz', 78, 34), ('Baghdad', 70, 0), ('Jurjaniyya', 84, 7), ('Ghazna', 94, 20), ('Ghazna', 94, 20)]
PLACE[8] = PLACE[9] = ('Shammasiyya (Baghdad)', 70, 0)
WD = 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(); S = []
A = [Num(T, k, p, l, c, 13, 4) for k, p, l, c in L]; I = [Num(T, k, p, l, c, 18, 4) for k, p, l, c in L]; C = [Num(T, k, p, l, c, 22, 4) for k, p, l, c in L]; YC = [Num(T, k, p, l, c, 12, 1) for k, p, l, c in L]; YN = [Num(T, k, p, l, c, 10, 1) for k, p, l, c in L]; YI = [Num(T, k, p, l, c, 17, 1) for k, p, l, c in L]
for i, s in enumerate(A):
    s.v = TIME[i]; s.src = 'l'; YC[i].v = Y[i]; YN[i].v = Y[i] + 1
    if i: d = (Y[i] * 365 * day + TIME[i]) - (Y[i - 1] * 365 * day + TIME[i - 1]); YI[i].v, I[i].v = divmod(d, 365 * day)
    else: YI[i].v, I[i].v = 0, 0
    lon = (94 * 60 + 20 - PLACE[i][1] * 60 - PLACE[i][2]) * 10; loc = (s.v - lon) % (365 * day); jd = 1448638 + 365 * Y[i] + (s.v - lon) // day; f = loc % day / day
    w = ('day ' + WD[jd % 7]) if f < .25 - 1e-9 else ('night before ' + WD[(jd + 1) % 7]) if f < .75 - 1e-9 else ('day ' + WD[(jd + 1) % 7]); n = (s.v - lon) // day + (1 if f < .25 - 1e-9 else 2)
    print('  %2d %-22s local time after noon %-9s (%.2f hours) %-24s day %d of the year = %s %d | printed: %s %s %s' % (i + 1, PLACE[i][0], show(s, loc % day)[2:], f * 24, w, n, 'month %d' % ((n - 1) // 30 + 1) if n <= 360 else 'extra day', (n - 1) % 30 + 1 if n <= 360 else n - 360, L[i][3][4], L[i][3][7], L[i][3][8]))
y = 52013.6; b = q(279, 47, 30, 0); m = lambda i: (b + (Y[i] + (1 if i < 6 else 0) - 1766) * y) % (365 * day)
import statistics
E = [(C[i], Y[i] - 1766 + (1 if i < 6 else 0)) for i in range(23)]
y = min((yy / 100 for yy in range(5200000, 5203000)), key=lambda z: sum(min(min(abs(model_wrap(v - b - n * z, 365 * day)) for v in s.cand), 60) for s, n in E)); print('year 365;%s %.2f' % (';'.join(map(str, split(int(y), 3))), y % 1))
for i, s in enumerate(C):
    w = (b + E[i][1] * y) % (365 * day); K = sorted(s.cand, key=lambda v: abs(v - w)); s.v = K[0] if abs(K[0] - w) <= 150 else int(round(w)) if i != 10 else q(234, 31, 15, 56); s.src = 'l'
    if s.v not in (s.pv, s.mv) or s.pv != s.mv: print('  calculated %2d print %-14s ms %-14s -> %-14s formula %s' % (i + 1, show(s, s.pv), show(s, s.mv), show(s, s.v), show(s, int(round(w)))))
for nm, X in (('time', A), ('interval', I), ('years of the interval', YI), ('complete years', YC), ('current year', YN)):
    for i, s in enumerate(X):
        if not (s.v == s.pv == s.mv): print('  %-22s %2d print %-14s ms %-14s -> %s' % (nm, i + 1, show(s, s.pv), show(s, s.mv), show(s, s.v)))
REM += [('P1508', '11', '20', '10', 'The year 1579 is missing in both copies, so the numbers after it stand in wrong rows, up to 1636 in the print and 1722 in the manuscript. The right year is always one more than the complete years beside it.'),
        ('P1508', '5', '5', '13', 'Both copies have 12 minutes; the interval of a quarter of a day gives 52.'), ('P1508', '8', '9', '18', 'Both copies have zeros for the seconds; the times give 30 and 34.'), ('P1508', '10', '10', '18', 'The copies have 55;30,30. The times give 55;2,30.'), ('P1508', '11', '11', '18', 'Both copies have 20;29,30. The times give 20;22,30.'),
        ('P1508', '12', '12', '18', 'Both copies have 12;7. At Damascus the time was 28;0 after noon, and the interval is 12;10.'), ('P1508', '13', '13', '13', 'The print has 234 days, the manuscript 236. The weekday, the date, and the interval after it need 237.'), ('P1508', '13', '13', '18', 'Both copies have 2;13,22. The times give 2;53,40.'),
        ('P1508', '15', '15', '18', 'Both copies have 2;2,45,34. The times give 2;2,32,30.'), ('P1508', '18', '18', '18', 'The copies have 55;15,20. The times give 55;24,20.'), ('P1508', '19', '19', '18', 'Both copies have 17;22. At Shiraz it was sunset, 15;0 after noon, and the interval is 17;30.'),
        ('P1508', '20', '20', '13', 'Both copies have 16 minutes. In Baghdad it was three hours after sunrise, 52;30 after noon, so 56;33,20 at Ghazna.'), ('P1508', '20', '20', '18', 'Both copies have 36;24,40. The times give 38;55,40.'), ('P1508', '21', '21', '18', 'Both copies have 10;50,30,50. The times give 10;7,39,50.'),
        ('P1508', '22', '22', '18', 'Both copies have 43;55,50. The times give 43;16,50.'), ('P1508', '23', '23', '18', 'Both copies have 12;39,30. The times give 12;31,30.'), ('P1508', '16', '16', '4', 'Raqqa lies 30;41 west of Ghazna in the table of distances, at 63;39. Both copies have 63;0 here.'), ('P1508', '17', '17', '4', 'Both copies have 21;0. Balkh lies 3;20 west of Ghazna, at 91;0.'), ('P1508', '21', '21', '4', 'Jurjaniyya lies 10;13 west of Ghazna in the table of distances, at 84;7. The copies have 84;1 here.')]
save('equinoxes', A + I + C + YI + YC + YN); remarks('equinoxes')
