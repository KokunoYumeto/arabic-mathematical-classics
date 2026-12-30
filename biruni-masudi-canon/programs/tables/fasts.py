# -*- coding: utf-8 -*-
"""fasts.py: the first day of the Great Fast for the 532 years of the greater cycle (P0599 to P0601), and the feasts bound to a weekday (P0617 to P0619), calculated.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections
def easter(y):      # Julian Easter: (month, day)
    a, b, c = y % 4, y % 7, y % 19; d = (19 * c + 15) % 30; e = (2 * a + 4 * b - d + 34) % 7; m = (d + e + 114) // 31; return m, (d + e + 114) % 31 + 1
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def back(j):      # month and day of a Julian day number, Julian calendar
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1
wd = lambda j: (j + 1) % 7 + 1      # 1 Sunday ... 7 Saturday
FAST = {}
for A in range(1, 533):      # the usual (Alexandrian) Easter; only in the seventh column the Paschal date is 6 and not 5 April; the fast begins on the Monday 48 days before
    y = A - 311 + 532; m, d = easter(y); j = jdn(y, m, d)
    if (A - 1) % 19 == 6 and (m, d) == (4, 6): j += 7
    FAST[(A - 1) % 28 + 1, (A - 1) % 19 + 1] = back(j - 48)
# feasts bound to a weekday: weekday of the column, first day of its window of seven days counted from 1 October; year 1 of the solar jijal begins on 1 October 221 (that is, -311 and 532 years)
WIN = {2: (1, 10, 7), 3: (1, 10, 14), 4: (1, 10, 21), 5: (1, 10, 30), 6: (1, 11, 27), 7: (2, 11, 29), 8: (1, 12, 26), 9: (6, 12, 28), 10: (2, 1, 7), 11: (6, 1, 7), 12: (6, 1, 14), 13: (6, 1, 21), 14: (6, 1, 28), 15: (6, 2, 4), 16: (6, 2, 25)}
def feast(n, col):      # (month, day)
    w, m, d = WIN[col]; j = jdn(220 + n + (m < 10), m, d); return back(next(z for z in range(j, j + 7) if wd(z) == w))
if __name__ == '__main__':
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): import see
    val = lambda s: see.tab.num(see.cl(s)); n = 0; c = collections.Counter(); bad = []
    for t in (599, 600, 601):
        k = 0
        for x in see.U[t]['ar']:
            if not x.startswith('T:'): continue
            k += 1; n += 1; L = [y.strip() for y in x[2:].split('|')]
            for j in range(2, 21):
                f = FAST[n, j - 1]; p = val(L[j - 1]); d = [r for r in see.D['P%04d' % t] if r[1] == str(k) and r[2] == str(j)]; m = val(d[0][5]) if d else p; c['both' if p == m == f[1] else 'manuscript' if m == f[1] else 'print' if p == f[1] else 'neither'] += 1
                if not p == m == f[1]: bad.append(('P%04d' % t, k, j, 'line %d column %d' % (n, j - 1), 'calculated %d %s' % (f[1], {2: 'Shubat', 3: 'Adhar'}[f[0]]), 'print', p, 'ms', m))
    print(c); [print('  ', *b) for b in bad if b[2] not in (7, 19)]
    for col in (7, 19):
        C = []
        for t in (599, 600, 601):
            k = 0
            for x in see.U[t]['ar']:
                if x.startswith('T:'):
                    k += 1; L = [y.strip() for y in x[2:].split('|')]; d = [r for r in see.D['P%04d' % t] if r[1] == str(k) and r[2] == str(col)]; C.append((val(L[col - 1]), val(d[0][5]) if d else val(L[col - 1])))
        E = [FAST[n, col - 1][1] for n in range(1, 29)]; print('column', col - 1, 'calculated', E); print('           copies   ', [m for p, m in C]); print('   same row', sum(e in q for e, q in zip(E, C)), 'row above', sum(e in q for e, q in zip(E, C[1:])), 'row below', sum(e in q for e, q in zip(E[1:], C)))
    n = 0; c = collections.Counter(); bad = []
    for t in (617, 618, 619):
        k = 0
        for x in see.U[t]['ar']:
            if not x.startswith('T:'): continue
            k += 1; n += 1; L = [y.strip() for y in x[2:].split('|')]
            for j in range(2, 17):
                d = [r for r in see.D['P%04d' % t] if r[1] == str(k) and r[2] == str(j)]; p = val(L[j - 1]); m = val(d[0][5]) if d else p; f = feast(n, j); c['both' if p == m == f[1] else 'manuscript' if m == f[1] else 'print' if p == f[1] else 'neither'] += 1
                if not p == m == f[1]: bad.append(('P%04d' % t, k, j, 'calculated', f, 'print', p, 'ms', m))
    print('feasts', c); [print('  ', *b) for b in bad]
