# -*- coding: utf-8 -*-
"""star_cat.py: al-Biruni's catalogue of the fixed stars (P2105 to P2220) beside Ptolemy's (Verbunt and van Gent 2012, after Toomer): longitude = Ptolemy + 13 degrees, latitude the same.
Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, collections; from run_formula import *
PT = {int(r['number']): r for r in csv.DictReader(open('ptolemy_star_catalogue.csv', encoding='utf-8'))}
def rows():
    out = []
    for n in range(2105, 2221):
        if n not in U: continue
        for k, p, l, c in cells(n):
            if len(c) == 12: out.append((n, k, p, l, c))
    return out
def cand(c, p, l, j):      # readings of one cell: manuscript first
    a = cl(c[j]); m = MS.get((p, l, j)); o = []
    if m is not None: o.append(('m', cl(m)))
    o.append(('p', a)); return o
def nums(c, p, l, js, un):      # combinations of the readings of several cells
    opt = []
    for j in js:
        o = []
        for w, x in cand(c, p, l, j):
            v = best.tab.num(x)
            if v is not None and (v, w) not in o: o.append((v, w))
        opt.append(o or [(None, '-')])
    out = {}
    for q in itertools.product(*opt):
        if any(v is None for v, _ in q): continue
        out.setdefault(sum(v * u for (v, _), u in zip(q, un)), ''.join(w for _, w in q))
    return out
if __name__ == '__main__':
    R = rows(); print(len(R), 'rows'); no = []
    for i, (n, k, p, l, c) in enumerate(R):
        v = [best.tab.num(x) for _, x in cand(c, p, l, 0)]; no.append(v)
    bad = [(i + 1, 'P%04d/%d' % R[i][:2], v) for i, v in enumerate(no) if i + 1 not in v]; print('running number differs from the place in the table:', len(bad), bad[:30])
    D = collections.Counter(); far = []
    for i, (n, k, p, l, c) in enumerate(R, 1):
        if i not in PT: continue
        t = PT[i]; lon = ((int(t['lon_sign']) - 1) * 1800 + int(t['lon_deg']) * 60 + int(t['lon_min']) + 780) % 21600; lat = int(t['lat_deg']) * 60 + int(t['lat_min'])
        A = nums(c, p, l, (4, 5, 6), (1800, 60, 1)); B = nums(c, p, l, (7, 8), (60, 1)); D['lon ' + ('same' if lon in A else 'none' if not A else 'other')] += 1; D['lat ' + ('same' if lat in B else 'none' if not B else 'other')] += 1
        if lon not in A or lat not in B: far.append((i, 'P%04d/%d' % (n, k), t['constellation'] + t['index'] + t['outside'], 'lon %d;%d;%d' % (lon // 1800, lon % 1800 // 60, lon % 60) if lon not in A else '', ['%d;%d;%d' % (x // 1800, x % 1800 // 60, x % 60) for x in A] if lon not in A else '', 'lat %d;%d' % (lat // 60, lat % 60) if lat not in B else '', ['%d;%d' % (x // 60, x % 60) for x in B] if lat not in B else ''))
    print(D); print(len(far))
    for f in far[:70]: print('  ', *f)
