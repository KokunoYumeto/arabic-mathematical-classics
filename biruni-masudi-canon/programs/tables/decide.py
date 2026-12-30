# -*- coding: utf-8 -*-
"""Decides what the readers of the tables found: print, manuscript of 1108, calculation, and the neighbors in the column.
  python -B -X utf8 decide.py        reads found_*.tsv and key.json; writes decided.tsv (one line for each cell) and open.tsv (what has to be looked at)
Kinds: calc (the manuscript has the calculated number: corrected), both (print and manuscript agree: stays), ms (the manuscript fits better: corrected), print (the print fits better: the copyist's slip),
word (words, signs, star and place tables: the manuscript is followed when sure), older (both fit: the manuscript is followed as the older witness), open.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, contextlib, csv, io, json, re, statistics as st, sys; from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parents[2]; sys.path.insert(0, str(B / 'tables'))
with contextlib.redirect_stdout(io.StringIO()): import tab, check
U = {u['n']: u for u in json.load(open(B / 'tr/units.json', encoding='utf-8')) if u['kind'] == 't'}; KEY = json.load(open(H / 'key.json', encoding='utf-8')); planted = {(t, r, c): (a, b) for v in KEY.values() for t, r, c, a, b in v}
cl = lambda s: re.sub(r'\^[0-9,]+|\[\?\]|[؟?]', '', s).strip()
line = {}      # (table, row) -> (page, line in the page), and the cells as printed
for n, u in U.items():
    k = 0
    for j, x in enumerate(u['ar']):
        if x.startswith('T:'): k += 1; line[('P%04d' % n, k)] = (u['page'], u['line'] + j, [y.strip() for y in x[2:].split('|')])
at = {}      # (page, line) -> (table of check.py, row)
for t in check.T:
    for k, (p, i, c) in enumerate(t['rows']): at[(p, i)] = (t, k)
L = []
for f in sorted(H.glob('found_*.tsv'), key=lambda p: int(re.findall(r'\d+', p.name)[-1])):
    N = int(re.findall(r'\d+', f.name)[-1])
    for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if len(r) < 5: continue
        r = [x.strip() for x in r] + [''] * 3; t, row, col, our, ms, sure, rem = r[:7]
        if not (row.isdigit() and col.isdigit()): L.append(dict(N=N, t=t, row=row, col=col, our=our, ms=ms, sure=sure, rem=rem, kind='open', why='a head, a row, or a column')); continue
        row, col = int(row), int(col); q = line.get((t, row))
        if (t, row, col) in planted and cl(ms) == cl(planted[(t, row, col)][0]): continue      # changed on purpose, and found
        m = re.fullmatch(r'«(.*)→(.*)»', our.replace(' ', '') if '«' in our else our); pr = q[2][col - 1] if q and col <= len(q[2]) else (m[1] if m else our)
        L.append(dict(N=N, t=t, row=row, col=col, our=pr, calc=m[2] if m else '', ms=ms, sure=sure, rem=rem, key=q[:2] if q else None))
state = {}      # corrected cells: (page, line, column from 0) -> letters
def seq(t, g, over={}):
    Y = []
    for p, i, c in t['rows']:
        v = 0
        for j in range(g[0], g[0] + g[1]):
            x = tab.num(over.get((p, i, j), state.get((p, i, j), c[j])));
            if x is None: v = None; break
            v = v * 60 + x
        Y.append(v)
    return Y
def rough(t, g, k, over={}):      # how badly the number of row k fits its neighbors (third differences around it)
    Y = seq(t, g, over); m = len(Y); full = 360 * 60 ** (g[1] - 1) if g[2] == 0 else 0; best = None
    for off in ((-2, -1, 0, 1, 2), (0, 1, 2, 3), (-3, -2, -1, 0), (-1, 0, 1, 2), (-2, -1, 0, 1)):
        S = [Y[k + d] if 0 <= k + d < m else None for d in off]
        if None in S: continue
        if full: z = S[0]; S = [s if abs(s - z) < full / 2 else s + full if s < z else s - full for s in S]
        while len(S) > 1 and len(S) > len(off) - 3: S = [b - a for a, b in zip(S, S[1:])]
        e = max(abs(x) for x in S); best = e if best is None else min(best, e)
    return best
def judge(x):
    if 'kind' in x and x['kind'] == 'open' and 'key' not in x: return
    ms, pr = cl(x['ms']), cl(x['our'])
    if x['calc'] and ms == cl(x['calc']) and ms != pr: x['kind'] = 'calc'; return
    if ms == pr: x['kind'] = 'both'; return
    if x['sure'] != 'sure' and not x['calc']: weak = True
    else: weak = False
    q = at.get(tuple(x['key'])) if x['key'] else None; g = next((g for g in q[0]['G'] if g and g[0] <= x['col'] - 1 < g[0] + g[1]), None) if q else None
    if g is None or tab.num(ms) is None: x['kind'] = 'word' if not weak else 'open'; x['why'] = 'no measure for it'; return
    a = rough(q[0], g, q[1], {(x['key'][0], x['key'][1], x['col'] - 1): pr}); b = rough(q[0], g, q[1], {(x['key'][0], x['key'][1], x['col'] - 1): ms}); x['a'], x['b'] = a, b
    said = 'print' if re.search(r'print(ed)?( number)? (fits|is right|agrees)|slip of the (manuscript|copyist|scribe)|scribe|copyist.s (own )?(slip|error|mistake)|manuscript.*(wrong|slip)|calculation (agrees with|supports|gives) the print', x['rem']) else 'ms' if re.search(r'manuscript.*(right|fits)|print.*(wrong|slip|misprint)', x['rem']) else ''
    if a is None or b is None or min(a, b) > 1500: x['kind'] = 'open'; x['why'] = 'edge of the table' if a is None or b is None else 'no measure for it'
    elif said and max(a, b) - min(a, b) <= 4: x['kind'] = said
    elif b < a / 2 or (b < a and a - b >= 3): x['kind'] = 'ms'
    elif a < b / 2 or (a < b and b - a >= 3): x['kind'] = 'print'
    else: x['kind'] = 'open'; x['why'] = 'both fit'
for x in L:
    judge(x)
    if x['kind'] == 'calc': state[(x['key'][0], x['key'][1], x['col'] - 1)] = cl(x['ms'])
for _ in range(4):
    for x in L:
        if x.get('key') and x['kind'] in ('ms', 'print', 'open'):
            k = (x['key'][0], x['key'][1], x['col'] - 1); state.pop(k, None); judge(x)
            if x['kind'] == 'ms': state[k] = cl(x['ms'])
for x in L:      # what stays open: the older witness is followed when its reading is sure and nobody calls it a slip
    if x['kind'] == 'open' and x.get('key') and x['sure'] == 'sure' and not re.search(r'print(ed)?( number)? (fits|is right|agrees)|slip|scribe|copyist', x['rem']): x['kind'] = 'older'; state[(x['key'][0], x['key'][1], x['col'] - 1)] = cl(x['ms'])
C = collections.Counter(x['kind'] for x in L); print(len(L), 'lines without the changed cells:', dict(C)); print('open because', collections.Counter(x.get('why', '') for x in L if x['kind'] == 'open'))
w = lambda x: '\t'.join(str(x.get(k, '') if x.get(k, '') is not None else '') for k in ('t', 'row', 'col', 'our', 'calc', 'ms', 'sure', 'kind', 'a', 'b', 'why', 'rem', 'N'))
(H / 'decided.tsv').write_text('\t'.join(('table', 'row', 'column', 'print', 'calculated', 'manuscript', 'sure', 'kind', 'print off by', 'manuscript off by', 'why open', 'remark', 'part')) + '\n' + '\n'.join(w(x) for x in L) + '\n', encoding='utf-8', newline='\n')
rem = [x for x in L if x['kind'] == 'ms' and re.search(r'printed number fits|slip|copyist', x['rem'])] + [x for x in L if x['kind'] == 'print' and re.search(r'manuscript.*(right|fits)|print.*wrong', x['rem'])]
print('the reader says otherwise:', len(rem)); [print('  ', w(x)[:200]) for x in rem[:14]]
