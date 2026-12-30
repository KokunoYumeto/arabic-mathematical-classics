# -*- coding: utf-8 -*-
"""kings.py: the sums in the lists of kings (P0447 to P0478) and the dates of the caliphs (P0480 to P0485), added up with the manuscript's and with the print's numbers.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, contextlib, csv, io, json, re, sys; from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parents[2]; sys.path.insert(0, str(B / 'tables'))
with contextlib.redirect_stdout(io.StringIO()): import tab
cl = lambda s: re.sub(r'\^[0-9,]+|\[\?\]|[؟?]', '', s).strip()
U = [u for u in json.load(open(B / 'tr/units.json', encoding='utf-8')) if u['kind'] == 't']; D = {}
for r in list(csv.reader(open(H / 'decided.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]:
    if r[1].isdigit() and r[2].isdigit(): D[(r[0], int(r[1]), int(r[2]))] = r[5]
ar = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
def val(s):
    s = cl(s).replace('(zero)', '').strip()
    if s in ('-', '', '"'): return None
    t = s.translate(ar)
    if re.fullmatch(r'[0-9 ]+', t): return [int(x) for x in t.split()]
    v = [tab.num(x) for x in s.split()]
    return v if v and None not in v else None
def table(n, w):
    u = next(u for u in U if u['n'] == n); k = 0; R = []
    for x in u['ar']:
        if x.startswith('T:'):
            k += 1; c = [y.strip() for y in x[2:].split('|')]; R.append((k, [D.get(('P%04d' % n, k, j), y) if w else y for j, y in enumerate(c, 1)]))
    return R
if __name__ == '__main__':
    for w in (0, 1):
        print('==', 'manuscript' if w else 'print'); run = None
        for u in U:
            if not 447 <= u['n'] <= 478: continue
            R = table(u['n'], w); K = []
            for k, c in R:
                if len(c) < 3: continue
                y, s = val(c[1]), val(c[2])
                if s or (y and (len(y) > 1 or cl(c[0]) not in ('-', '') or not K)): K.append([k, cl(c[0]), y, s])
                elif y and K and len(y) == 1: K[-1][2] = (K[-1][2] or [0])[:1] + y      # the months stand in the next line
            for k, name, y, s in K:
                if y is None and s is None: continue
                yr = (y or [0])[0] + ((y or [0, 0])[1] / 12 if y and len(y) > 1 else 0)
                t = None if run is None else run + yr
                if s:
                    ok = t is not None and abs(t - s[0]) <= 1.01; 
                    if not ok: print('P%04d row %d  %s  years %s  sum %s  expected %s' % (u['n'], k, name, y, s, None if t is None else round(t, 2)))
                    run = t if ok else s[0]
                else: run = t
