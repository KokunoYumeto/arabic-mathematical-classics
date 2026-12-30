# -*- coding: utf-8 -*-
"""The tables of the Canon as LaTeX: pages of one table are joined, heads in several levels, narrow tables stand twice or three times side by side in steps of thirty rows.
groups() -> {number of the first unit: group}; english(g) and arabic(g) -> LaTeX.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, json, re; import data as D
F = D.load('fit', D.SMALL / 'fit.py'); TB = {int(re.sub('[^0-9]', '', k)): v for k, v in D.J(D.B / 'ms6840/claude/tables/final_tables_en.json').items()}; TW = 164.; DT = '"'
UNIT = 'Degrees Minutes Seconds Thirds Fourths Fifths Sixths Parts Times Hours Days Signs Fingers Years Months Units Tens Hundreds Thousands Miles Farsakhs Dark Bright North South Inclination Slant Descending Ascending'.split()
NOSPAN = UNIT[:UNIT.index('Dark')]
num = lambda s: bool(re.fullmatch(r'[\d\s;:,.–+<>()-]*(?:, leap)?', s))
def caps(h):
    """rows of a head that are captions (one or two cells filled): their words, and the rest"""
    c = []; r = []; no = ''
    for i, x in enumerate(h):
        v = [y for y in x if y not in ('', DT)]; f = v[0] if v else ''
        if len(v) == 1 and num(f) and len(x) > 3 and i + 1 < len(h) and any(' — ' in str(y) or ' ـ ' in str(y) for y in h[i + 1][:1]): no = f; continue      # "45", and in the next line "Figure of the Beast — Overall number"
        if no and ' — ' in x[0]: a, b = x[0].split(' — ', 1); c.append(no + '. ' + a); x = [b] + list(x[1:]); no = ''; r.append(x); continue
        if v and len(v) <= 2 and all(y == '' for y in x if y not in v): c.append('. '.join(v) if len(v) == 2 and num(v[0]) else ' '.join(v))
        elif len(v) == 1 and x[0] == f and len(x) > 3 and all(y == DT for y in x[1:]) and len(h) > i + 1: c.append(f)
        else: r.append([DT if y == '' and i and j < len(h[i - 1]) and r and r[-1][j:j + 1] not in ([''], [DT]) else y for j, y in enumerate(x)])
    return c, r
def canon(h):
    """what stands over every column, from above: two heads that say the same are the same"""
    O, R, C = origin(h); return [tuple(dict.fromkeys(h[O[r, j][0]][O[r, j][1]] for r in range(R) if O[r, j][1] < len(h[O[r, j][0]]) and h[O[r, j][0]][O[r, j][1]] not in ('', DT))) for j in range(C)]


for _t in TB.values():      # the second column of the planets' equations has the letter for 2 in its head
    _t['heads_en'] = [[{'B to be subtracted': '2, to be subtracted', 'B to be added': '2, to be added', 'Degrees of equality': 'Degrees of the ecliptic'}.get(x, x) for x in h] for h in _t.get('heads_en') or []]
SIGNS = set('Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split())
for _t in TB.values():      # in the tables of ascensions the time in which a sign rises stands above its name on some pages: always below it here
    _h = _t['heads_en']
    if len(_h) > 1 and SIGNS & set(_h[1]) and sum(num(x) for x in _h[0][1:]) > 3: _t['heads_en'] = [[_h[0][0]] + _h[1][1:], [_h[1][0]] + _h[0][1:]] + _h[2:]
def groups():
    out = []; last = None; sep = True
    for n in range(2105, 2221):      # the catalog of stars: the same columns on every page, the magnitudes from the left
        if n in TB: TB[n]['kinds'] = list('nnnwnnnnnwww')
    for u in D.UNITS:
        if u['kind'] == 't':
            t = TB[u['n']]; hd = caps(t.get('heads_en') or [])[1]; same = last and not sep and last['kinds'] == t['kinds'] and t['kinds'] and u['b'] == last['b'] and u['m'] == last['m']
            if not t['rows'] and t.get('heads_en'): last = None; keep = t; sep = True; out.append(dict(n=u['n'], m=u['m'], b=u['b'], kinds=t['kinds'], T=[t], empty=1)); continue
            if same: last['T'].append(t)
            else: last = dict(n=u['n'], m=u['m'], b=u['b'], kinds=t['kinds'], T=[t]); out.append(last)
            sep = False
        elif u['kind'] == 'h' and last and re.search(r'مسلسل', D.S(u.get('src') or '')): last.setdefault('skip', []).append(u['n'])      # "(continued)"
        elif u['kind'] == 'h' and last and re.search('ممكن|x^', ''): pass
        else: sep = True
    for a, b in zip(out, out[1:]):      # a head that stands on a page of its own belongs to what follows
        if a.get('empty') and not b.get('empty'): b['head_from'] = a['T'][0]
    for g in out:      # tables that go on under a new title have their heads only on the first page: kings, caliphs, places, stars
        h = next((h for a, b, h in ((449, 479, 447), (1315, 1365, 1313), (2220, 2220, 2184)) if a <= g['n'] <= b), None)
        if h and not g['T'][0].get('heads_en') and not g.get('head_from'): g['head_from'] = TB[h]
    for g in out:
        if g['n'] == 482: h = TB[480]; g['head_from'] = dict(heads_en=[['[Title]'] + h['heads_en'][0], [DT] + h['heads_en'][1]], heads=[['[اللقب]'] + h['heads'][0], [DT] + h['heads'][1]])      # their titles stand in a column of their own from here on
    return {g['n']: g for g in out if not g.get('empty') and g['n'] != 1705}


def origin(h):
    """for every cell of a head the cell from which it continues"""
    O = {}; R = len(h); C = max(map(len, h)) if h else 0; g = lambda r, j: h[r][j] if j < len(h[r]) else ''
    for r in range(R):
        for j in range(C):
            if g(r, j) != DT: O[r, j] = (r, j); continue
            left = j > 0 and O[r, j - 1][0] == r and (r == 0 or O[r - 1, j] == O[r - 1, j - 1] or g(r - 1, j) not in (DT, '') and g(*O[r, j - 1]) not in NOSPAN)
            O[r, j] = O[r, j - 1] if left or r == 0 and j > 0 else O[r - 1, j] if r else (r, j)
    return O, R, C


def segments(g, side):
    """pages with the same head -> [(head, [row, or {'span': words}, or {'sub': cells}], kinds)]; a head inside a page begins a new part, unless it repeats the head that is there"""
    k = '_en' if side == 'en' else ''; seg = []; cur = None; start = g.get('head_from'); base = caps(start['heads' + k])[1] if start else None; K = g['kinds']
    if g['n'] == 514: return halves(g, k)
    if g['n'] == 1704: return head_of_moon(g, k)
    for t in g['T']:
        c, h = caps(t.get('heads' + k) or []); h = h or (base if not seg else None)
        if not seg or h and canon(h) != canon(cur): cur = h or []; seg.append((cur, [], K))
        seg[-1][1].extend({'span': x} for x in c); ins = collections.defaultdict(list); [ins[i[0]].append(['' if x == '-' else x for x in i[2 if side == 'en' else 1]]) for i in t.get('inner') or []]
        for i, r in enumerate(t['rows' + k]):
            H = []
            for q in ins.get(i, []):
                v = [y for y in q if y not in ('', DT)]
                if len(q) <= 2 or len(v) <= 1 and q[0]: seg[-1][1].append({'span': '. '.join(v)})
                else: H.append(q)
            if H:
                late = [[x if num(x) and x and x != DT or b[z] else '' for z, x in enumerate(q)] for q in H for b in [[False] * len(q)]]; late = [r_ for r_ in late if any(r_)]      # figures of the neighboring part in the lines of the head
                H = [[(cur[-1][z] if num(x) and x and x != DT else x) for z, x in enumerate(q)] for q in H]; H = [q for z, q in enumerate(H) if not (z and all(x in ('', DT) or x == H[0][y] for y, x in enumerate(q)))]
                if canon(H) != canon(cur): cur = H; seg.append((cur, late, K))
            seg[-1][1].append({'sub': r} if g['n'] == 519 and re.match('Preceded by|Followed by', str(t['rows_en'][i][0])) else r)
    return seg
def halves(g, k):
    """page 187: two tables side by side, and below the second one a third"""
    t = g['T'][0]; H = t['heads' + k]; R = [r for x in g['T'] for r in x['rows' + k]]; I = [['' if x == '-' else x for x in i[2 if k else 1]] for i in t['inner']]; a = t['inner'][0][0]; cut = lambda L, x, y: [r[x:y] for r in L]; keep = lambda L: [r for r in L if any(str(x).strip() for x in r)]
    return [(cut(H, 0, 9), keep(cut(R, 0, 9)), g['kinds'][:9]), (cut(H, 9, 19), keep(cut(R[:a], 9, 19)), g['kinds'][9:]), (cut(I, 9, 19), keep(cut(R[a:], 9, 19)), g['kinds'][9:])]


def head_of_moon(g, k):
    """pages 772 and 773: collected years and Persian months at the left, the single years beside both"""
    a, b = TB[1704], TB[1705]; H = a['heads' + k]; R, S = a['rows' + k], b['rows' + k]; cut = lambda L, x, y: [r[x:y] for r in L]; m = next(i for i, r in enumerate(R) if not num(str(r[0])) and i > 3); K = g['kinds']
    return [(cut(H, 0, 8), cut(R[:m], 0, 8), K[:8]), ([['', R[m][0]] + [DT] * 6] + cut(H[1:], 0, 8), cut(S, 0, 8), ['w'] + K[1:8]), (cut(H, 8, 16), cut(R, 8, 16) + cut(S, 8, 16), K[8:16])]


ROT = lambda s: r'\rotatebox{90}{%s}' % s
def layout(head, rows, kinds, side, pt, hp):
    """widths of the columns in mm, which of their heads are turned"""
    n = max([len(kinds)] + [len(r) for r in rows if isinstance(r, list)]); w = []; low = []; O, R, C = origin(head); f = F.wide
    for j in range(n):
        X = [str(r[j]) for r in rows if isinstance(r, list) and j < len(r) and r[j] not in ('', DT)]; a = max([f(x, pt) for x in X] or [2]); b = max([max(f(y, pt) for y in x.split(' ') or ['']) for x in X] or [2]); w.append(a + (.7 if side == 'en' else 1.1)); low.append(b + (.7 if side == 'en' else 1.1))
    return n, w, low, (O, R, C)
def heads(head, geo, w, sep, kinds, tx, hp, rtl=False, tall={}):
    """the lines of a head; w: widths; sep: room between two columns; a single narrow column with a unit gets it turned"""
    O, R, C = geo; n = len(w); lines = []; cell = {}
    for (r, j), o in O.items(): cell.setdefault(o, []).append((r, j))
    last = {o: max(r for r, _ in v) for o, v in cell.items()}; turn = {o: False for o in cell}
    for r in range(R):      # units above narrow columns: all of one row are turned or none
        Z = [o for o, v in cell.items() if o[0] == r and len({j for _, j in v}) == 1 and head[o[0]][o[1]] and kinds[o[1]] == 'n' and o not in tall] if n <= len(kinds) else []
        U = [o for o in Z if head[o[0]][o[1]] in UNIT or len(head[o[0]][o[1]].split(' ')) == 1]
        if any(F.wide(head[o[0]][o[1]], hp) > w[o[1]] + .6 for o in U):
            for o in U: turn[o] = True
    for r in range(R):
        q = []; rule = []; j = 0
        while j < n:
            o = O.get((r, j), (r, j)); js = sorted({c for a, c in cell.get(o, [(r, j)]) if a == r}); k = 1
            while j + k in js: k += 1
            s = head[o[0]][o[1]] if o in cell and o[0] < len(head) and o[1] < len(head[o[0]]) else ''; W = sum(w[j:j + k]) + sep * 2 * (k - 1); show = s if last.get(o) == r and s not in (DT, '') else ''
            if show: q.append((k, r'\multicolumn{%d}{@{\hskip %.2fmm}c@{\hskip %.2fmm}}{%s}' % (k, sep if j else 0, sep if j + k < n else 0, ROT(r'\Hd{\parbox{%.2fmm}{\raggedright\hyphenpenalty=400 %s}}' % (tall[o], tx(show))) if o in tall else ROT(r'\Hd{%s}' % tx(show)) if turn.get(o) else r'\Hd{\parbox[b]{%.2fmm}{\centering\hyphenpenalty=600\strut %s\strut}}' % (max(W, 3), tx(show)))))
            else: q.append((k, r'\multicolumn{%d}{c}{}' % k if k > 1 else ''))
            if show and k > 1 and r < R - 1: rule.append((j + 1, j + k))
            j += k
        if rtl: q = q[::-1]; rule = [(n + 1 - b, n + 1 - a) for a, b in rule]
        lines.append(' & '.join(x for _, x in q) + r'\\' + ''.join(r'\cmidrule(lr){%d-%d}' % x for x in rule))
    return lines


SIZE = {'en': ((9.6, 12.2, 8.2, .95), (9., 11.6, 7.8, .85), (8.4, 10.8, 7.4, .7), (7.8, 10., 7., .55), (7.2, 9.3, 6.6, .42), (6.6, 8.6, 6.2, .32)), 'ar': ((10.6, 15.4, 8.8, .95), (9.8, 14.2, 8.4, .8), (9., 13., 7.8, .65), (8.2, 12., 7.2, .5), (7.4, 11., 6.6, .4), (6.8, 10.2, 6.2, .3))}
WL = 240.      # room of a table on a turned page, in mm
ORDER = [(z, 0, 0) for z in (0, 1, 2)] + [(z, 1, 0) for z in (0, 1, 2)] + [(3, 0, 0), (3, 1, 0), (4, 1, 0)] + [(z, 0, 1) for z in (0, 1, 2)] + [(z, 1, 1) for z in range(6)]      # size, heads turned, page turned
STAR = list('nnnwnnnnnwww')
def fit(head, rows, kinds, side):
    """the largest letters with which the table goes on the page: first upright, then with turned heads, then on a turned page"""
    for z, turned, land in ORDER[3:] if kinds == STAR else ORDER:
        pt, lead, hp, sep = SIZE[side][z]; n, w, low, geo = layout(head, rows, kinds, side, pt, hp); gaps = 2 * sep * (n - 1); W = WL if land else TW; tall = {}; f = F.wide; line = hp * 1.2 * .3515; ok = True; cell = collections.defaultdict(set)
        for (r, j), o in geo[0].items(): cell[o].add(j)
        for o, js in cell.items():
            s = str(head[o[0]][o[1]]) if o[1] < len(head[o[0]]) else ''; J = sorted(js)
            if s in ('', DT): continue
            v = max(f(x, hp) for x in s.split(' ')) + .3
            if len(J) == 1:
                j = J[0]
                if v <= w[j]: continue
                if ' ' not in s and kinds[j:j + 1] == ['w']: w[j] = v; low[j] = max(low[j], v); continue
                if s in UNIT or ' ' not in s: continue
                if turned and kinds[j:j + 1] == ['n']:
                    a = f(s, hp); k = max(1, int((w[j] + 1.2 * sep) / line)); h = max(v, a / k * (1.18 if k > 1 else 1.04) + 1)
                    while h > 42 and k < 6: k += 1; h = max(v, a / k * 1.18 + 1)
                    w[j] = max(w[j], k * line - 1.2 * sep); low[j] = max(low[j], w[j]); tall[o] = min(h, 46)
                else: w[j] = max(w[j], min(v, 24)); low[j] = max(low[j], min(v, 24))
            else:
                room = sum(w[j] for j in J) + 2 * sep * (len(J) - 1)
                if v > room:
                    for j in J: w[j] += (v - room) / len(J); low[j] += (v - room) / len(J)
        for r in {max(a for (a, j), v in geo[0].items() if v == o) for o in tall}: z = [o for o in tall if max(a for (a, j), v in geo[0].items() if v == o) == r]; q = max(tall[o] for o in z); tall.update({o: q for o in z})      # one height for a line of turned heads
        if kinds == STAR:
            for j in (10, 11): w[j] = min(w[j], 12.5)      # “nebulous” and “not found” may take two lines
        for o, js in cell.items():      # a head of many short lines gets more room, if there is some
            s = str(head[o[0]][o[1]]) if o[1] < len(head[o[0]]) else ''
            if len(js) == 1 and ' ' in s and o not in tall:
                j = min(js)
                while f(s, hp) * 1.15 / w[j] > 4 and sum(w) + gaps + 2 < .8 * W: w[j] += 2
        wide = [j for j in range(n) if w[j] > 26]; fix = sum(w[j] for j in range(n) if j not in wide)
        if sum(w) + gaps <= W or wide and fix + gaps + sum(max(low[j], 34 if side == 'en' else 30) for j in wide) <= W and (len(wide) > 1 or W - fix - gaps > 40): break
    return pt, lead, hp, sep, n, w, low, geo, gaps, wide, tall, W, land
def table(head, rows, kinds, side, title=''):
    en = side == 'en'; tx = (lambda s: D.tex(str(s))) if en else (lambda s: D.SA(str(s))); rtl = not en
    pt, lead, hp, sep, n, w, low, geo, gaps, wide, tall, TW, land = fit(head, rows, kinds, side)
    full = sum(w) + gaps
    if full > TW and wide:
        room = TW - gaps - sum(w[j] for j in range(n) if j not in wide); s = sum(w[j] ** .5 for j in wide); w = [max(low[j], room * w[j] ** .5 / s) if j in wide else w[j] for j in range(n)]; k = sum(w[j] for j in wide)
        if k > room: w = [w[j] * room / k if j in wide else w[j] for j in range(n)]
        full = TW
    elif full > TW: w = [x * (TW - gaps) / sum(w) for x in w]; full = TW
    up = 1; body = [r for r in rows if isinstance(r, list)]; plain = len(body) == len(rows)
    if plain and len(rows) > 24:
        while up < 3 and full * (up + 1) + 9 * up <= TW: up += 1
    if up == 1 and full < 150 and n > 6: k = min(1.8, (min(TW, full * 1.22) - full) / n); w = [x + k for x in w]
    col = lambda j: r'>{%s\arraybackslash%s}p{%.2fmm}' % (r'\raggedright' if kinds[j:j + 1] == ['w'] and en else r'\raggedleft' if en else (r'\raggedleft' if kinds[j:j + 1] == ['w'] else r'\centering'), r'\hangindent=1.6mm' if w[j] > 26 and en else '', w[j])
    tops = {max(c for (a, c), v in geo[0].items() if v == o and a == 0) for o in set(v for (a, _), v in geo[0].items() if a == 0)} if head else set(); C = [col(j) for j in range(n)]; C = C[::-1] if rtl else C
    ditto = r'\Dt{}'
    def runs(r, q, f=lambda x: x):
        """a sentence that goes on over the column beside it: the ditto there means one cell; q: the cells as LaTeX, in the order of the row"""
        z = []; j = 0
        while j < n:
            if up == 1 and j + 1 < len(r) and r[j + 1] == DT and kinds[j:j + 1] == ['w'] and len(str(r[j])) > 25 and head and geo[0].get((0, j + 1)) == (0, j): z.append(r'\multicolumn{2}{@{\hskip %.2fmm}>{%s\arraybackslash}p{%.2fmm}@{\hskip %.2fmm}}{%s}' % ((sep if j else 0) if en else (sep if j + 2 < n else 0), r'\raggedright' if en else r'\raggedleft', w[j] + w[j + 1] + 2 * sep, (sep if j + 2 < n else 0) if en else (sep if j else 0), q[j])); j += 2
            else: z.append(q[j]); j += 1
        return ' & '.join(z[::-1] if rtl else z)
    def cells(r):
        q = [ditto if x == DT else tx(x) if str(x).strip() else '' for x in list(r) + [''] * (n - len(r))]; return ['{}' + x if x[:1] in '[*' and x else x for x in q]
    flat = lambda q: ' & '.join(q[::-1] if rtl else q)
    H = heads(head, geo, w, sep, kinds + ['n'] * (n - len(kinds)), lambda s: tx(s), hp, rtl, tall) if head else []
    if up > 1: size = 30 if len(rows) > 30 * up else -(-len(rows) // up); H = [' & & '.join([x.split(r'\\')[0]] * up) + r'\\' + ''.join(re.sub(r'\{(\d+)-(\d+)\}', lambda m: '{%d-%d}' % (int(m[1]) + i * (n + 1), int(m[2]) + i * (n + 1)), x.split(r'\\', 1)[1]) for i in range(up)) for x in H]
    spec = r'@{\hskip %.2fmm}' % (2 * sep); one = spec.join(C); allc = '@{}' + (r'@{\hskip 4mm}p{.1mm}@{\hskip 4mm}'.join([one] * up)) + '@{}'; N = n * up + up - 1
    out = [r'\begin{TabBlock}{%s}{%s}{%s}{%s}\begin{longtable}{%s}' % ('En' if en else 'Ar', pt, lead, hp, allc), r'\toprule']
    if H: out += [r'\TabHeadOn ' + '\n'.join(H).replace('\n', '\n' + r'\TabHeadOn ') if False else '\n'.join(H), r'\midrule']
    out.append(r'\endhead\bottomrule\endfoot'); c = 0
    if up == 1:
        for i, r in enumerate(rows):
            if isinstance(r, dict) and 'span' in r: out.append((r'\midrule' if c else '') + r'\multicolumn{%d}{@{}%s@{}}{\TabSpan{%s}}\\*' % (N, 'l' if en else 'r', tx(r['span']))); c = 0
            elif isinstance(r, dict): out.append((r'\midrule ' if c else '') + flat([(r'\TabHd{%s}' % x) if z < 2 and x else '' for z, x in enumerate(cells(r['sub']))]) + r'\\*'); c = 0
            else: c += 1; out.append(runs(r, cells(r)) + r'\\' + (r'\addlinespace[1.6pt]' if c % 5 == 0 and plain and len(rows) > 14 and not wide else ''))
    else:
        for s in range(0, len(rows), size * up):
            K = rows[s:s + size * up]; z = -(-len(K) // up)
            if s: out.append(r'\midrule')
            for i in range(z): out.append(' & & '.join(flat(cells(K[i + k * z])) if i + k * z < len(K) else ' & '.join([''] * n) for k in range(up)) + r'\\' + (r'\addlinespace[1.6pt]' if (i + 1) % 5 == 0 and i + 1 < z else ''))
    out.append(r'\end{longtable}\end{TabBlock}'); return '\n'.join([(r'\afterpage{' if en else '') + r'\begin{TabTurned}' + ('' if en else r'\BeamIn ') + title] + out + [r'\end{TabTurned}' + ('}' if en else '')] if land else [title] * bool(title) + out)
def english(g, title=''): return '\n'.join(table(h, r, k, 'en', title if not i else '') for i, (h, r, k) in enumerate(segments(g, 'en')))
def turned(g): return any(fit(h, r, k, 'en')[12] for h, r, k in segments(g, 'en'))
def worded(g): return any(re.search('[A-Za-z]{3}', str(x)) for t in g['T'] for r in t['rows_en'] for x in r if x not in ('plain', 'leap'))
def arabic(g, title=''): return '\n'.join(table(h, r, k, 'ar', title if not i else '') for i, (h, r, k) in enumerate(segments(g, 'ar')))
def turned_ar(g): return any(fit(h, r, k, 'ar')[12] for h, r, k in segments(g, 'ar'))
if __name__ == '__main__':
    G = groups(); print(len(G), 'tables of', len(TB), 'pages;', sum(len(t['rows']) for g in G.values() for t in g['T']), 'rows;', sum(map(worded, G.values())), 'with words')
    for n, g in G.items(): print(n, g['T'][0]['page'], len(g['T']), ''.join(g['kinds']), [len(r) for h, r, _ in segments(g, 'en')], *['%.1f pt%s%s' % (f[0], ' turned heads' if f[10] else '', ' turned page' if f[12] else '') for h, r, k in segments(g, 'en') for f in [fit(h, r, k, 'en')]])
