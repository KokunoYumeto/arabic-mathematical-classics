# -*- coding: utf-8 -*-
"""calcs.py: what the calendar tables of the Canon have to give, cell by cell, by calculation; compared with the print and the manuscript of 1108.
  python -B -X utf8 calcs.py [-v]      E[(table, row, column)] = expected number (rows and columns counted from 1); import calcs for E
Claude Opus 5.6 at effort max, 30 December 2026"""
import contextlib, io, json, sys; from pathlib import Path
import kings; tab = kings.tab
E = {}
def rows(n): return [c for k, c in kings.table(n, 0)]
def put(n, k, j, v): E[('P%04d' % n, k, j)] = v
def sixty(v, places): return [v // 60 ** (places - 1 - i) % 60 for i in range(places)]
# --- weekday of the first of the Syrian months in the 28 years (P0372, P0373): every third year of four has 29 days in Shubat
L = [31, 30, 31, 31, 28, 31, 30, 31, 30, 31, 31, 30]; w = 2; k0 = 0
for y in range(1, 29):
    m = list(L); m[4] += (y % 4 == 3); s = [w]
    for x in m: s.append((s[-1] + x - 1) % 7 + 1)
    v = [s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[10], s[11]]; n, k = (372, y) if y <= 16 else (373, y - 16)      # one column for Nisan and Tammuz
    put(n, k, 1, y); [put(n, k, 2 + i, a) for i, a in enumerate(v)]; w = s[12]
# --- weekdays of the Persian months (P0362)
for r in range(1, 8): put(362, r, 1, r); [put(362, r, 2 + i, (r - 1 + 2 * (i + 1)) % 7 + 1) for i in range(7)]
# --- days in the years of the three eras (P0391, P0392), to the nearest day, a half dropped
import math
near = lambda q, d: (2 * q + d - 1) // (2 * d)      # q/d to the nearest whole number, one half goes down
years = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]
for i, y in enumerate(years):
    n, k = (391, i + 1) if i < 17 else (392, i - 16); put(n, k, 1, y)
    for c, v in ((2, 365 * y), (6, near(10631 * y, 30)), (10, near(1461 * y, 4))): [put(n, k, c + j, a) for j, a in enumerate(sixty(v, 4))]
    put(n, k, 14, 20 if y % 4 == 2 else 40)      # the letters kaf and mim
# --- days before the months (P0394)
for c, L in ((2, [30] * 12), (5, [30, 29] * 6), (8, [31, 30, 31, 31, 28, 31, 30, 31, 30, 31, 31, 30])):
    d = 0
    for k, x in enumerate(L, 1): [put(394, k, c + j, a) for j, a in enumerate(sixty(d, 2))]; d += x
# --- the mean conjunctions of the Jews: month 29 days 12 hours 793 parts
M = 29 * 25920 + 12 * 1080 + 793; W = 7 * 25920; C19 = 235 * M; LEAP = {2, 5, 7, 10, 13, 16, 18}      # leap years as marked in P0511
def dhp(v): v %= W; return [v // 25920, v % 25920 // 1080] + [v % 1080 // 10 ** i % 10 for i in range(4)]
for i in range(1, 29):
    n, k = (508, i) if i <= 18 else (509, i - 18); put(n, k, 1, 19 * i); [put(n, k, 2 + j, a) for j, a in enumerate(dhp(C19 * i))]
base = 5 * 25920 + 2 * 1080 + 290
for i, y in enumerate((10, 542, 1074, 1606, 2138)): put(509, 11 + i, 1, y); [put(509, 11 + i, 2 + j, a) for j, a in enumerate(dhp(base + 28 * C19 * i))]
m = 0; Y0 = []
for y in range(1, 20): Y0.append(m); [put(511, y, 2 + j, a) for j, a in enumerate(dhp(m * M))]; m += 13 if y in LEAP else 12
Y0.append(m)
def dd(v, places): return sixty(v // 25920, places) + [v % 25920 // 1080] + [v % 1080 // 10 ** i % 10 for i in range(4)]
for i in range(1, 29):
    n, k = (514, i) if i <= 13 else (515, i - 13); put(n, k, 1, i); [put(n, k, 2 + j, a) for j, a in enumerate(dd(C19 * i, 3))]
for i in range(1, 6): put(514, i, 10, i); [put(514, i, 11 + j, a) for j, a in enumerate(dd(28 * C19 * i, 4))]
if __name__ == '__main__':
    import collections; pr = {}; ms = {}
    for n in sorted({int(a[0][1:]) for a in E}):
        P, Q = kings.table(n, 0), kings.table(n, 1); c = collections.Counter(); out = []
        for (t, k, j), v in E.items():
            if t != 'P%04d' % n: continue
            a, b = kings.val(P[k - 1][1][j - 1]), kings.val(Q[k - 1][1][j - 1]); a, b = (a or [None])[0], (b or [None])[0]; z = ('p' if a == v else '-') + ('m' if b == v else '-'); c[z] += 1
            if b != v: out.append((k, j, 'print', a, 'manuscript', b, 'calculated', v))
        print('P%04d' % n, dict(c)); [print('     ', o) for o in out[:40 if '-v' in sys.argv else 0]]
