# -*- coding: utf-8 -*-
"""caliphs.py: the lengths and dates of the caliphs (P0480 to P0485) added up: beginning + length = next beginning (years of 354 11/30 days, months of 30 and 29 days).      Claude Opus 5.6 at effort max, 30 December 2026"""
import kings
def chain(w):
    L = []
    for n in range(480, 486):
        for k, c in kings.table(n, w):
            d = [kings.val(x) for x in c[-6:]]
            q = [x[0] if x else None for x in d]
            if all(x is None for x in q): continue
            L.append(('P%04d' % n, k, ' '.join(c[:2])[:44], q[:3], q[3:]))
    return L
def days(y, m, d): return (y * 10631 + 3) // 30 + (m * 59 + 1) // 2 + d      # elapsed years, months, days
for w in (0, 1):
    L = chain(w); print('==', 'manuscript' if w else 'print', len(L)); bad = 0
    for a, b in zip(L, L[1:]):
        if None in a[3] or None in a[4] or None in b[4]: print('  ?', a[:2], a[3], a[4], '->', b[4]); continue
        e = days(*a[4]) + days(*a[3]) - days(*b[4]); z = '' if abs(e) <= 2 else '   <<<'
        if z: bad += 1
        if z or w: print('  %s %2d  %-44s %-14s from %-15s next %-15s off %d%s' % (a[0], a[1], a[2], a[3], a[4], b[4], e, z))
    print('do not fit:', bad)
