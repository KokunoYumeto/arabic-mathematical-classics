# -*- coding: utf-8 -*-
"""claims.py : calculates the statements of claims.txt in the figures (fig/defs.py).   python -B -X utf8 calc/claims.py   Claude Opus 5.6 at effort max, 2 January 2027"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(H / 'fig')]; import defs, check
def value(P, e):
    e = re.sub(r'(?<![\w.])2\*(?=[~<#A-Za-z])', '2.0*', e)
    def q(m):
        k, g = m[1], m[2]
        return repr({'': lambda: abs(P[g[0]] - P[g[1]]), '<': lambda: check.angle(P, g), '~': lambda: check.arcm(P, g), '#': lambda: check.area(P, g)}[k]())
    return eval(re.sub(r'([<~#]?)([A-Za-z]{2,4})', q, e).replace('^', '**'))
n = bad = 0
for l in (H / 'calc/claims.txt').read_text(encoding='utf-8').split('\n'):
    if not re.match(r'C\d{3}', l): continue
    k, f, c = [x.strip() for x in l.split('|')]; P = defs.F[f][1]; a, b = [value(P, x) for x in c.split('=')]; n += 1
    if abs(a - b) > 1e-6 * max(1, abs(a)): bad += 1; print('NO', l, a, b)
print(n, 'claims calculated,', bad, 'do not hold')
