# -*- coding: utf-8 -*-
"""review.py: the numbers of the older groups that neither copy has (day arcs, rising times, right ascensions, mean motions): is the change one of the pen (dots, a letter of like shape, a letter lost or doubled)? If not, and if it is
not one of the known shifts of a column, the reading of the copies goes back into the text and the calculated number into a remark. Works on groups/NAME.tsv, keeps the state before in groups_before/.
Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, shutil, sys; from pathlib import Path
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from g_even import lookalike_, model, split
H = Path(__file__).resolve().parent; B = H / 'groups_before'; B.mkdir(exist_ok=True)
class V: pass
val = lambda s: None if not s else sum(int(round(float(x))) * 60 ** (len(s.split()) - 1 - i) for i, x in enumerate(s.split()))
def why(f, reads, w):
    s = V(); s.w = w; s.cand = {r: 'x' for r in reads if r is not None}
    if any(z == f for _, z in model.dots(s)): return 'dots'
    if any(z == f for z, _ in lookalike_(s, False)): return 'letter'
    if any(z == f for z, _ in lookalike_(s, True)): return 'lost'
    # two places changed, each by the pen
    for r in reads:
        if r is None: continue
        a, b = split(f, w), split(r, w); D = [i for i in range(w) if a[i] != b[i]]
        if len(D) == 2:
            ok = 0
            for i in D:
                t = V(); t.w = 1; t.cand = {b[i]: 'x'}; ok += any(z == a[i] for _, z in model.dots(t)) or any(z == a[i] for z, _ in lookalike_(t, True))
            if ok == 2: return 'two letters'
    return ''
SHIFT = {('P1040', r) for r in range(9, 25)} | {('P1041', r) for r in range(1, 15)}
tot = {}
for g in ('day', 'rising', 'ascension'):
    p = H / 'groups' / (g + '.tsv'); q = B / (g + '.tsv')
    if not q.exists(): shutil.copy2(p, q)
    out = []; rem = []; c = {}
    for r in csv.reader(open(q, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if not r: continue
        w = int(r[3]); f = val(r[4]); r[4] = ' '.join(map(str, split(f, w)))
        if r[7] == 'neither':
            rd = [val(r[6]), val(r[5])]; y = why(f, rd, w); n = min((abs(f - x) for x in rd if x is not None), default=None); sh = g == 'day' and (r[0], int(r[1])) in SHIFT and r[2] == '7'
            # a small difference in the last place is the author's own rounding
            if n is not None and not sh and (not y or n <= 45 and g != 'x' and split(f, w)[:-1] == split(min((x for x in rd if x is not None), key=lambda x: abs(f - x)), w)[:-1] and y not in ('dots', 'letter')):
                x = rd[0] if rd[0] is not None else rd[1]; x = min([z for z in rd if z is not None], key=lambda z: abs(f - z)); rem.append((r[0], r[1], r[1], r[2], 'So %s; the calculation from his other tables gives %s.' % ('both copies' if rd[0] == rd[1] else 'one of the copies', ';'.join(map(str, split(f, w)[:2])) + ',' + ','.join(map(str, split(f, w)[2:])))))
                r[4] = ' '.join(map(str, split(x, w))); r[7] = 'both' if rd[0] == rd[1] else 'manuscript' if x == rd[0] else 'print'; c['kept'] = c.get('kept', 0) + 1
            else: c[y or ('shift' if sh else 'empty')] = c.get(y or ('shift' if sh else 'empty'), 0) + 1
        out.append('\t'.join(r))
    if g == 'day': rem.append(('P1040', '9', '24', '8', 'In both copies the minutes stand one row too low from here to row 13 of the next page.'))
    p.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); (H / 'groups' / (g + '.remarks')).write_text('\n'.join('\t'.join(x) for x in rem) + '\n', encoding='utf-8', newline='\n'); print(g, c, 'remarks', len(rem))
