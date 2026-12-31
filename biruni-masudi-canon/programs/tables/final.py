# -*- coding: utf-8 -*-
"""final.py: all tables of the Canon in their final form. Every cell comes from the settled groups (groups/*.tsv), from the calendar calculation (calcs.py), from choices.py, or from the readings in decided.tsv.
Writes final_tables.json: for every table heads, rows, marks (n: neither copy has it, m: the manuscript only, p: the print only), remarks; variants.tsv: every cell in which a copy differs from the final form.
Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, contextlib, csv, glob, io, json, re; from pathlib import Path
H = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    import see, calcs
from choices import CH, FULL, FULLCELL
from merge import join
tab = see.tab; U = see.U; clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'\^[0-9,]+|\[\?\]|[؟*]|\((?:zero|ditto)\)', '', s)).strip().replace('ر٠', 'ر') if s.strip() != 'ر٠' else 'ر'; ind = lambda v: ''.join('٠١٢٣٤٥٦٧٨٩'[int(x)] for x in str(v))
read = lambda p: list(csv.reader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
G = {}; REM = collections.defaultdict(list)
for f in sorted(glob.glob(str(H / 'groups/*.tsv'))):
    for r in read(f):
        if len(r) < 8 or not r[4]: continue
        for i, v in enumerate(r[4].split(' ') if re.fullmatch(r'[\d ]+', r[4]) else [r[4]]): G[r[0], r[1], str(int(r[2]) + i)] = v
for f in sorted(glob.glob(str(H / 'groups/*.remarks'))):
    for r in read(f):
        if len(r) == 5: REM[r[0]].append(r[1:])
D = collections.defaultdict(dict); HD = collections.defaultdict(list); RNG = []
for r in read(H / 'decided.tsv')[1:]:
    if r[1].isdigit() and r[2].isdigit(): D[r[0]][r[1], r[2]] = r
    elif r[1] == 'h': HD[r[0]].append(r)
    else: RNG.append(r)
OUT = {}; VAR = []; cnt = collections.Counter(); todo = []
def number(old, v):      # a number in the script of its cell
    v = int(v); o = clean(old); 
    if re.fullmatch('[٠-٩]+', o or '') and not (o == '٠'): return ind(v)
    return tab.abj(v)
def value(s): 
    x = clean(s); return tab.num(x) if x else None
ZERO5 = {391, 392, 394, 508, 509, 511, 514, 515}      # tables in which the print writes its zero like the letter for 5
IND_COL = {}      # columns written with Indian digits
for n, u in U.items():
    C = collections.Counter()
    for x in u['ar']:
        if x.startswith('T:'):
            for j, y in enumerate(x[2:].split('|'), 1):
                y = clean(y)
                if re.fullmatch('[٠-٩]+', y) and y != '٠': C[j] += 1
                elif y and tab.num(y) is not None and y != '٠': C[-j] += 1
    IND_COL[n] = {j for j in list(C) if j > 0 and C[j] > C[-j]}
for n in sorted(U):
    a = 'P%04d' % n; u = U[n]; heads = []; rows = []; marks = {}; other = []; k = 0
    for x in u['ar']:
        if x.startswith('TH'): heads.append([clean(y) for y in x.split(':', 1)[1].split('|')]); continue
        if not x.startswith('T:'): other.append((k, clean(x))); continue
        k += 1; c = x[2:].split('|'); o = []
        for j, y in enumerate(c, 1):
            key = (a, str(k), str(j)); pr = clean(y); d = D[a].get((str(k), str(j))); ms = clean(d[5]) if d else pr
            if ms in ('(empty)', '(no number)', '(blank)', '-'): ms = '-' if pr else ms
            ch = CH.get(key)
            if d and len(pr.split()) >= 2 and n not in FULL and (n, k, j) not in FULLCELL and not (2105 <= n <= 2220 and j in (11, 12)) and not re.fullmatch(r'[\u0621-\u064a٠-٩ ]{1,6}', pr) and ms != '-': ms = join(pr, ms)
            if d and 480 <= n <= 485:      # the blessings behind the names, where the manuscript does not have them
                for y_ in ('رضوان الله عليه', 'رضى الله عنه', 'عليه السلام', 'صلى الله عليه وعلى آله'):
                    if y_ in ms and y_ not in d[5]: ms = clean(ms.replace(y_, ''))
            if key in G:
                v = G[key]
                if v.isdigit(): f = pr if value(pr) == int(v) and pr not in ('', '-', '"') else ms if value(ms) == int(v) and ms not in ('', '-', '"') else (ind(v) if j in IND_COL[n] else tab.abj(int(v)))
                else: f = v
                if value(f) is not None and f == ms and value(pr) == value(ms): f = pr
            elif (a, k, j) in calcs.E:
                v = calcs.E[a, k, j]; f = pr if value(pr) == v else ms if value(ms) == v else (ind(v) if j in IND_COL[n] else tab.abj(v))
            elif ch: f = pr if ch == 'print' else ms if ch == 'ms' else ch
            elif d: f = ms if d[7] in ('ms', 'word', 'older', 'open') or (1315 <= n <= 1365 and d[7] == 'print') else pr
            else: f = pr
            z0 = n in ZERO5
            same = lambda s, t: s == t or s.replace(' ', '') == t.replace(' ', '') or (value(s) is not None and value(s) == value(t)) or (z0 and value(s) == 0 and value(t) == 5)
            if not (same(f, pr) and same(f, ms)):
                m = 'n' if not same(f, pr) and not same(f, ms) else 'm' if same(f, ms) else 'p'
                if m == 'n' or (value(f) is not None and value(f) != 0) or m: marks['%d,%d' % (k, j)] = m; VAR.append((a, str(k), str(j), f, pr, ms, {'n': 'neither', 'm': 'manuscript', 'p': 'print'}[m])); cnt[m] += 1
            else: cnt['same'] += 1
            o.append(f)
        rows.append(o)
    OUT[a] = dict(n=n, page=u['page'], line=u['line'], m=u['m'], b=u['b'], heads=heads, rows=rows, marks=marks, other=other, remarks=REM.get(a, []), head_readings=[(r[2], clean(r[3]), clean(r[5]), r[6], CH.get((a, 'h', r[2]), '')) for r in HD.get(a, [])])
import jewish
for n in (521, 524):      # the print has these two tables garbled; the manuscript has them whole, and they can be calculated
    a = 'P%04d' % n; h, r = jewish.table(n); OUT[a].update(heads=h, rows=r, marks={}, remarks=[['1', '7', '3', 'So the manuscript, but for slips in two rows, and so by calculation: the head of a month after one of thirty days has two days. The print has the letters in wrong columns%s.' % ('' if n == 521 else ' and leaves out the second Adar')]]); VAR = [v for v in VAR if v[0] != a]
import fasts
q = 0
for a, T_ in OUT.items():      # the running number of the stars, 1 to 1029
    if 2105 <= T_['n'] <= 2220:
        for k, r in enumerate(T_['rows'], 1): q += 1; r[0] = ind(q); T_['marks'].pop('%d,1' % k, None); VAR = [v for v in VAR if v[:3] != (a, str(k), '1')]
def reset(a, k, j, v, red=False):      # a calculated number: keeps the reading that has it
    global VAR
    T_ = OUT[a]; pr = clean([x for x in U[int(a[1:])]['ar'] if x.startswith('T:')][k - 1][2:].split('|')[j - 1]); d = D[a].get((str(k), str(j))); ms = clean(d[5]) if d else pr
    f = pr if value(pr) == v else ms if value(ms) == v else tab.abj(v); T_['rows'][k - 1][j - 1] = f; T_['marks'].pop('%d,%d' % (k, j), None); VAR = [x for x in VAR if x[:3] != (a, str(k), str(j))]
    if not value(pr) == value(ms) == v: m = 'n' if v not in (value(pr), value(ms)) else 'm' if value(ms) == v else 'p'; T_['marks']['%d,%d' % (k, j)] = m; VAR.append((a, str(k), str(j), f, pr, ms, {'n': 'neither', 'm': 'manuscript', 'p': 'print'}[m]))
    if red: T_.setdefault('red', []).append('%d,%d' % (k, j))
n = 0
for t_ in (599, 600, 601):
    for k in range(1, len(OUT['P%04d' % t_]['rows']) + 1):
        n += 1
        for j in range(2, 21): m_, d_ = fasts.FAST[n, j - 1]; reset('P%04d' % t_, k, j, d_, m_ == 3)
OUT['P0599']['remarks'] = [['1', '28', '7', 'In both copies this column stands one row too low from line 4 to line 27. The numbers are calculated; every one is a Monday, 48 days before Easter.'], ['1', '25', '19', 'In both copies this column stands one row too high from line 1 to line 25.'], ['1', '28', '8', 'The table follows the usual Paschal dates; only in this column the date is 6 April and not 5 April.']]
n = 0; FIRST = {2: 10, 3: 10, 4: 10, 5: 10, 6: 11, 7: 11, 8: 12, 9: 12, 10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: 2, 16: 2}
for t_ in (617, 618, 619):
    for k in range(1, len(OUT['P%04d' % t_]['rows']) + 1):
        n += 1
        for j in range(2, 17): m_, d_ = fasts.feast(n, j); reset('P%04d' % t_, k, j, d_, m_ != FIRST[j])
# running numbers at the head of the rows: a column in which nearly every number is the one before and a fixed step
SEQ = []
for a, T_ in OUT.items():
    R_ = T_['rows']; w = max((len(r) for r in R_), default=0)
    for j in range(w):
        V_ = [(k, value(r[j])) for k, r in enumerate(R_) if j < len(r) and value(r[j]) is not None]
        if len(V_) < 7: continue
        for st in (1, -1, 2, 3, 6, 10, -6, -3):
            C_ = collections.Counter(v - st * k for k, v in V_); b_, c_ = C_.most_common(1)[0]
            if c_ >= max(6, .8 * len(R_)):
                for k, r in enumerate(R_):
                    if j < len(r) and r[j] not in ('"', '') and value(r[j]) != b_ + st * k and (value(r[j]) is not None or r[j] == '-' or len(r[j]) < 5) and b_ + st * k > 0:
                        SEQ.append((a, k + 1, j + 1, r[j], b_ + st * k))
                break
HEADS = []
for a, T_ in OUT.items():
    for col, pr, ms, sure, ch in T_['head_readings']:
        f = pr if ch == 'print' else ms if ch in ('', 'ms') else ch
        if f == pr or ms.startswith('(') or not col.isdigit(): 
            if not col.isdigit() or ms.startswith('('): HEADS.append((a, col, pr[:50], ms[:60], 'left'))
            continue
        hit = [(i, int(col) - 1) for i, h in enumerate(T_['heads']) if int(col) <= len(h) and h[int(col) - 1] == pr] or [(i, j) for i, h in enumerate(T_['heads']) for j, y in enumerate(h) if y == pr]
        if hit: i, j = hit[0]; T_['heads'][i][j] = f; T_.setdefault('head_changes', []).append((i, j, pr, ms, f))
        else: HEADS.append((a, col, pr[:50], ms[:60], 'not found'))
for a, x, y in (('P2447', 'ناقص ب', 'زائد ب'), ('P2696', 'حتصها', 'حصتها')):
    for h in OUT[a]['heads']:
        for j, z in enumerate(h): h[j] = z.replace(x, y)
for h in OUT['P0514']['heads'][:1]:      # the right half of the page has the large maḥzors: so the print, and so the head beside it; the manuscript repeats the word of the left half
    if h[9] == 'عدد المحازير الصغار المحلولة': h[9] = 'عدد المحازير العظام المحلولة'
for a in ('P2212', 'P2214', 'P2215', 'P2217'):      # the name of the figure had run together with the head of the first column
    h = OUT[a]['heads']; m = re.fullmatch('(صورة .+?)(العدد المطلق)', h[1][0]) if len(h) > 1 else None
    if m: h[0] = [h[0][0], m[1]] + [''] * (len(h[1]) - 2); h[1][0] = m[2]
for a in ('P2686', 'P2688', 'P2690', 'P2692', 'P2694', 'P2696'):      # the first number under "share of the days of the Sun" is days
    for h in OUT[a]['heads']:
        for j in (1, 8):
            if j < len(h) and h[j] == 'ازمان': h[j] = 'ايام'
def put(a, r, c, v, src):      # a later correction: one row for a cell in the list of variants, with what the copies have
    old = [x for x in VAR if x[:3] == (a, str(r), str(c)) or list(x[:3]) == [a, str(r), str(c)]]; cur = OUT[a]['rows'][r - 1][c - 1]; pr, ms = (old[-1][4], old[-1][5]) if old else (cur, cur)
    for x in old: VAR.remove(x)
    VAR.append((a, str(r), str(c), v, pr, ms, src)); OUT[a]['marks']['%d,%d' % (r, c)] = 'n'; OUT[a]['rows'][r - 1][c - 1] = v
def star(n, c, v):      # one magnitude of the catalog of stars
    for a in OUT:
        if 'P2105' <= a <= 'P2220':
            for i, r in enumerate(OUT[a]['rows']):
                if see.tab.num(r[0]) == n or r[0] == ind(n):
                    if r[c - 1] != v: put(a, i + 1, c, v, 'Almagest')
                    return a, i + 1
    raise KeyError(n)
# magnitudes that had slipped by a line in both copies; found by comparison with the Almagest (30 December 2026)
for n, v in ((82, 'د ك'), (83, 'ه'), (84, 'د'), (85, 'ه')): star(n, 11, v); star(n, 12, v)
for n, v in zip(range(239, 252), 'ج ج د د د ج دك د دك د ه ه ج'.split()): star(n, 11, v[0] + (' ' + v[1] if len(v) > 1 else ''))
OUT['P2114']['remarks'] = list(OUT['P2114']['remarks']) + [['1', '3', '11', 'In both copies the letter kāf, the sign for the brighter end of the class, has slipped from star 82 into the line of star 83, and the magnitudes of stars 83 to 85 stand one line too low; the 5 of star 85 is lost. The Almagest shows the order.']]
OUT['P2132']['remarks'] = list(OUT['P2132']['remarks']) + [['7', '8', '11', 'In both copies Ptolemy’s magnitudes stand one line too low from star 239 to star 251, and the last of them, 3, is lost. The Almagest shows the order.']]
def cell(a, r, c, v, x):      # a number that only the copy of 1167 (Berlin) has right; x: the note
    put(a, r, c, v, 'copy of 1167')
    OUT[a]['remarks'] = [y for y in OUT[a]['remarks'] if not (int(y[0]) == r and int(y[2]) <= c < int(y[2]) + 4)] + [[str(r), str(r), str(c), x]]
cell('P1042', 2, 8, 'ج', 'So the copy of 1167. The print and the manuscript of 1108 have 8 minutes. The calculation from his other tables gives 17;3,27,24.')
cell('P0973', 3, 5, 'نج', 'So the copy of 1167, with the dot. The print and the manuscript of 1108 have 13. The calculation from his other tables gives 144;23,45,56.')
cell('P0977', 3, 13, 'نج', 'So the copy of 1167, with the dot. The print and the manuscript of 1108 have other thirds. The calculation from his other tables gives 324;23,45,56.')
# latitudes of stars: 125 that are not Ptolemy's were looked up in the copy of 1167 by three readers who did not know our numbers (31 December 2026, witness/stars/)
def lat(n, d, m, x, src='copy of 1167'):
    for a in OUT:
        if 'P2105' <= a <= 'P2220':
            for i, r in enumerate(OUT[a]['rows']):
                if see.tab.num(r[0]) == n or r[0] == ind(n):
                    for c, v in ((8, d), (9, m)):
                        if r[c - 1] == v: continue
                        put(a, i + 1, c, v, src); e = list(VAR[-1])
                        if v == e[4]: e[6] = 'print'; VAR[-1] = tuple(e); OUT[a]['marks']['%d,%d' % (i + 1, c)] = 'p'
                    OUT[a]['remarks'] = [y for y in OUT[a]['remarks'] if not (int(y[0]) == i + 1 and int(y[2]) in (8, 9))] + [[str(i + 1), str(i + 1), '8', x]]; return a, i + 1
    raise KeyError(n)
lat(50, 'عح', 'يه', 'So Ptolemy, 78;15. The copy of 1167 has 73, the same letters with one dot too many; the manuscript of 1108 has 83, the print 43.', 'Almagest')
lat(399, 'ج', '٠', 'So the copy of 1167 and the print, and al-Battānī. The manuscript of 1108 has 4;0.')
lat(408, 'د', 'يه', 'So the copy of 1167 and the print. The manuscript of 1108 has 7;15.')
lat(409, 'د', 'مه', 'So the copy of 1167 and the print. The manuscript of 1108 has 2;45.')
lat(459, '٠', 'م', 'So the copy of 1167 and the print. In the manuscript of 1108 the letter can also be read as 47.')
lat(582, 'د', 'ل', 'So the copy of 1167, as in Ptolemy. The others have 3;30.')
lat(623, 'د', 'ى', 'So the copy of 1167 and the print. The manuscript of 1108 has 7;10, Ptolemy 2;10.')
lat(732, 'ط', 'م', 'So the copy of 1167, as in Ptolemy. The others have 9;0.')
lat(866, 'نز', 'يه', 'So the copy of 1167. The others have 17 degrees; Ptolemy has 57;50.')
lat(935, 'يا', 'مه', 'So the copy of 1167, as in Ptolemy. The others have 19;45.')
lat(971, 'ما', 'ى', 'So the copy of 1167, as in Ptolemy. The others have 41;2.')
lat(1015, 'كب', 'ل', 'So the copy of 1167, as in Ptolemy. The others have 24;30.')
lat(138, 'ع', 'يه', 'The copies have 70;18; Ptolemy has 70;15, one letter of like shape.', 'Almagest')
lat(713, 'يب', 'ك', 'The copies have 12;2 (that of 1167 perhaps 12;7); Ptolemy has 12;20.', 'Almagest')
lat(835, 'نه', 'ى', 'The copies have 55;2; Ptolemy has 55;10, one letter of like shape.', 'Almagest')
lat(856, 'مز', 'يه', 'The print and the manuscript of 1108 have 47;16, the copy of 1167 perhaps 46;16; Ptolemy has 47;15.', 'Almagest')
if __name__ == '__main__':
    json.dump(OUT, open(H / 'final_tables.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); (H / 'variants.tsv').write_text('table\trow\tcolumn\tfinal\tprint\tmanuscript\tfrom\n' + '\n'.join('\t'.join(v) for v in VAR) + '\n', encoding='utf-8', newline='\n')
    print('out of sequence:', len(SEQ), '| heads not entered:', HEADS)
    print('tables', len(OUT), 'cells', sum(len(r) for t in OUT.values() for r in t['rows']), dict(cnt), 'variants', len(VAR)); print('heads with other readings', sum(len(t['head_readings']) for t in OUT.values()), '| ranges', len(RNG)); [print('  ', r[0], r[1], r[2], r[3][:60], '->', r[5][:80]) for r in RNG]
    print('from the list of variants:', dict(collections.Counter(v[6] for v in VAR)), 'the same in both', sum(len(r) for t in OUT.values() for r in t['rows']) - len({tuple(v[:3]) for v in VAR}))
    # cells that should be numbers and are none
    bad = collections.Counter(); ex = []
    for a, t in OUT.items():
        N = collections.Counter()
        for r in t['rows']:
            for j, y in enumerate(r): N[j, value(y) is not None] += 1
        for i, r in enumerate(t['rows'], 1):
            for j, y in enumerate(r):
                if N[j, True] > .8 * (N[j, True] + N[j, False]) and value(y) is None and y not in ('-', '"', ''): bad[a] += 1; ex.append((a, i, j + 1, y))
    print('cells in number columns that are no number:', sum(bad.values()), ex[:60])
