# -*- coding: utf-8 -*-
"""strip.py GROUP COL FROM TO [FIRST INDEX]: the numbers of a column in one line, with differences; * where print and manuscript differ, ! where neither has the number.      Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, sys; from pathlib import Path
a = sys.argv[1:]; R = [r for r in csv.reader(open(Path(__file__).with_name('groups') / (a[0] + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[2] in a[1].split(',')]; lo, hi = int(a[2]), int(a[3])
v = lambda s: sum(int(x) * 60 ** (len(s.split()) - 1 - i) for i, x in enumerate(s.split())); o = []
for i in range(lo, hi + 1):
    r = R[i - 1]; d = v(R[i][4]) - v(r[4]) if i < len(R) else 0; o.append('%d: %s%s (%+d)' % (i, r[4].replace(' ', ';'), '!' if r[7] in ('neither', 'mixed') else '*[%s|%s]' % (r[5].replace(' ', ';'), r[6].replace(' ', ';')) if r[7] != 'both' else '', d))
print(a[0], a[1], ' '.join(o))
