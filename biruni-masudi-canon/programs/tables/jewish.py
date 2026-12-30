# -*- coding: utf-8 -*-
"""jewish.py: the heads of the Jewish months (P0521 simple years, P0524 leap years), calculated: a month after one of 30 days has two days for its head, the thirtieth and the first; compared with the manuscript, which has both tables whole.
Claude Opus 5.6 at effort max, 30 December 2026"""
L = 'ابجدهوز'; d = lambda n: L[(n - 1) % 7]
def row(w, kind, leap):      # w: weekday of 1 Tishri; kind: d deficient, r regular, c complete
    M = [30, 30 if kind == 'c' else 29, 29 if kind == 'd' else 30, 29, 30] + ([30, 29] if leap else [29]) + [30, 29, 30, 29, 30]; o = []; t = w      # Tishri, Marheshwan, Kislew, Tebet, Shebat, Adar (I, II), Nisan, Iyyar, Siwan, Tammuz, Ab
    for x in M: t += x; o.append(d(t - 1) + ' ' + d(t) if x == 30 else d(t))
    return o
KIND = {'d': 'ناقصة', 'r': 'معتدلة', 'c': 'تامة'}
SIMPLE = [('d', 7), ('c', 7), ('d', 2), ('c', 2), ('r', 3), ('r', 5), ('c', 5)]; LEAP = [('d', 7), ('c', 7), ('d', 2), ('c', 2), ('r', 3), ('d', 5), ('c', 5)]
MONTH = ['مرحشون', 'كسليو', 'طيبث', 'شفط', 'آذار', 'نيسن', 'اير', 'سيون', 'تمز', 'اوب', 'ايلل']; MONTHL = MONTH[:4] + ['اذار الاول', 'اذار الثانى'] + MONTH[5:]
def table(n):
    S = SIMPLE if n == 521 else LEAP; Mn = MONTH if n == 521 else MONTHL
    return [['كيفية السنة', 'رأس تشرين', 'جدول البسائط' if n == 521 else 'جدول العبّور'] + ['"'] * (len(Mn) - 1), ['"', '"'] + Mn], [[KIND[k], d(w)] + row(w, k, n == 524) for k, w in S]
if __name__ == '__main__':
    import csv, re
    R = [r for r in csv.reader(open('decided.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[0] == 'P0524' and r[2] == '3-15']
    for r, (h, w) in zip(R, LEAP):
        a = [x.strip() for x in r[5].split('|')]; b = row(w, h, True); print(h, w, 'same' if a == b else [(MONTHL[i], x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y], len(a), len(b))
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): import see
    T = [[y.strip() for y in x[2:].split('|')] for x in see.U[521]['ar'] if x.startswith('T:')]
    for t, (h, w) in zip(T, SIMPLE): b = row(w, h, False); a = t[2:12] + [t[12] + ' ' + t[13]]; print(h, w, 'same' if a == b else [(MONTH[i], x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y])
