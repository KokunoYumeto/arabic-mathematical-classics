# -*- coding: utf-8 -*-
"""around.py GROUP COL LINE...   the numbers of a group around a line: print, manuscript, chosen, differences.      Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, sys, collections; from pathlib import Path
H = Path(__file__).resolve().parent
def load(g):
    C = collections.OrderedDict()
    for r in csv.reader(open(H / 'groups' / (g + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE): C.setdefault(r[2] if not SPLIT else int(r[2]) % SPLIT, []).append(r)
    return C
SPLIT = 0
if __name__ == '__main__':
    a = sys.argv[1:]; g = a[0]; col = a[1]; L = [int(x) for x in a[2:]]; R = [r for r in csv.reader(open(H / 'groups' / (g + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[2] in col.split(',')]
    v = lambda s: sum(int(x) * 60 ** (len(s.split()) - 1 - i) for i, x in enumerate(s.split())) if s else None
    for l in L:
        print('--- line', l)
        for i in range(max(0, l - 6), min(len(R), l + 5)):
            r = R[i]; d = v(R[i + 1][4]) - v(r[4]) if i + 1 < len(R) else 0
            print('%s %4d %s/%-2s %-12s print %-12s ms %-12s %-10s diff %d' % ('>>' if i + 1 == l else '  ', i + 1, r[0], r[1], r[4], r[5], r[6], r[7], d))
