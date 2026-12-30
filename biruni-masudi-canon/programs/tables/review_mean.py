# -*- coding: utf-8 -*-
"""review_mean.py: the same review as review.py, for the tables of the mean motions (groups/mean_*.tsv, seven places): a number that neither copy has stays only when the pen explains the change (dots, a letter of like shape, a letter
lost or doubled, in one place or in two), when 240 degrees are missing (sixties read wrongly in the tables of the Moon), or when a whole column stands one row too high or low.
These tables are sums: a mistake of the author's would go on in all rows that follow. Where the rows before and after are right in the same place, the slip is one of the pen, and the change stays. A difference of up to 5 in the last two places
is the author's own rounding: there, and where nothing explains the change, the reading of the copies goes back, with a remark.
P2416: the last two places are 13;59 in every row of both copies, so they are the author's.      Run after g_linear.py, before final.py. Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, glob, shutil, sys; from pathlib import Path
sys.argv = ['x']; import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from g_even import lookalike_, model
H = Path(__file__).resolve().parent; B = H / 'groups_before'; B.mkdir(exist_ok=True); num = lambda s: [int(round(float(x))) for x in s.split()] if s.strip() else None
class V: pass
def pen(a, b):                                                             # b in the copy, a meant: one place
    t = V(); t.w = 1; t.cand = {b: 'x'}; return any(z == a for _, z in model.dots(t)) or any(z == a for z, _ in lookalike_(t, True)) or any(z == a for z, _ in lookalike_(t, False))
SH = {('P1707', r, 2, 2) for r in range(5, 13)} | {('P2435', r, 10, 0) for r in range(1, 16)} | {('P1707', r, 10, 0) for r in range(1, 9)}; REM = []; tot = {}
for p in sorted((H / 'groups').glob('mean_*.tsv')):
    q = B / p.name
    if not q.exists(): shutil.copy2(p, q)
    out = []; c = {}; ALL = {(r[0], int(r[1]), int(r[2])): r for r in csv.reader(open(q, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r}
    def fine(k, i):                                                        # is this place right in the row k, in one of the copies? None: there is no such row
        r = ALL.get(k)
        if not r: return None
        a = num(r[4]); return any(y and y[i] == a[i] for y in (num(r[5]), num(r[6])))
    for r in csv.reader(open(q, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r and r[7] == 'neither':
            f = num(r[4]); rd = [x for x in (num(r[6]), num(r[5])) if x]; key = (r[0], int(r[1]), int(r[2])); how = ''; best = None
            if key[0] == 'P2416' and key[2] == 2:                            # his own last places
                f = f[:4] + rd[0][4:]; f[4:] = [rd[0][4], rd[0][5], rd[0][6]]; r[4] = ' '.join(map(str, f)); how = 'own places'
            else:
                g = list(f); bad = []
                for i in range(len(f)):
                    x = [y[i] for y in rd]
                    if f[i] in x: continue
                    if any(pen(f[i], y) for y in x): how = how or 'pen'; continue
                    if i == 0 and any(f[i] - y == 240 for y in x): how = how or 'sixties'; continue
                    if key + (i,) in SH: how = how or 'column'; continue
                    y = min(x, key=lambda z: abs(z - f[i])); nb = [fine((key[0], key[1] + d_, key[2]), i) for d_ in (-1, 1)]
                    if not (i >= len(f) - 2 and abs(f[i] - y) <= 5) and False not in nb and True in nb: how = how or 'slip'; continue
                    bad.append((i, y))
                if bad and all(abs(f[i] - y) <= 5 and i >= len(f) - 2 for i, y in bad):      # the last two places: his own rounding
                    for i, y in bad: g[i] = y
                    REM.append((r[0], r[1], r[1], r[2], 'The last places as in the copies; the calculation gives %s.' % ';'.join(map(str, f)))); how = 'kept'; r[4] = ' '.join(map(str, g))
                elif bad:
                    how = 'open'; best = bad
                    for i, y in bad: g[i] = y
                    REM.append((r[0], r[1], r[1], r[2], 'So %s; the calculation gives %s.' % ('both copies' if len(rd) == 2 and rd[0] == rd[1] else 'the copies', ';'.join(map(str, f))))); r[4] = ' '.join(map(str, g))
            c[how] = c.get(how, 0) + 1
            if how in ('open', 'kept'): print(how, r[0], r[1], r[2], 'calculated', f, 'copies', rd, best)
            r[7] = 'neither' if r[4] not in (r[5], r[6]) else 'both' if r[5] == r[6] else 'manuscript' if r[4] == r[6] else 'print'
        out.append(r)
    p.write_text('\n'.join('\t'.join(r) for r in out if r) + '\n', encoding='utf-8', newline='\n'); tot[p.stem] = c
REM += [('P1707', '5', '12', '2', 'The seconds of the days 23 to 30 stand one row too high in both copies; here they stand where the calculation wants them.'), ('P2416', '1', '15', '2', 'The last two places are 13;59 in every row of both copies. The calculation gives 53, 33, and 13 fifths in turn: he rounded the fourths and left the last places as they were.')]
REM.append(('P2435', '1', '15', '10', 'The degrees of this column stand one row too low in the manuscript from the second row on, and in the print from the eleventh; the minutes and what follows stand right.'))
(H / 'groups/mean_motions.remarks').write_text('\n'.join('\t'.join(map(str, x)) for x in REM) + '\n', encoding='utf-8', newline='\n')
for k, v in tot.items(): print(k, v)
