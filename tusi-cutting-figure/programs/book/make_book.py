# -*- coding: utf-8 -*-
"""al-Tusi, On the Cutting Figure: the book in two columns (Arabic and English) and the English by itself.
  python -B -X utf8 make_book.py [--tex] [--passes=N] [en|both] [--hexagon]      reads tr/final.json, fig/drawn.json, tr/corrections.tsv, back.py; writes src/*.tex, sets in build/      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys, shutil, subprocess, time, importlib.util as iu; from pathlib import Path
H = Path(__file__).resolve().parent; SRC = H / 'src'; BUILD = H / 'build'; TR = H.parent / 'tr'; B = json.load(open(TR / 'final.json', encoding='utf-8')); D = json.load(open(H.parent / 'fig/drawn.json', encoding='utf-8'))
s_ = iu.spec_from_file_location('rcommon', H.parent / 'lib/common.py'); rc = iu.module_from_spec(s_); s_.loader.exec_module(rc)
if '--hexagon' in sys.argv:      # the copy for Hexagon has its own folder; back.py leaves out what is not free everywhere
    OLD, SRC, BUILD = SRC, H / 'hexagon/src', H / 'hexagon/build'; SRC.mkdir(parents=True, exist_ok=True)
    for f in ('style.tex', 'figstyle.tex', 'preamble.tex', 'tusi-ar-en.tex', 'glyphsource.sty', 'figures.tex'): shutil.copyfile(OLD / f, SRC / f)
LAT = dict(zip('ABGDEWZHTYKLMNSOF', 'ابجدهوزحطيكلمنسعف')); ONES = 'ابجدهوزحطي'; pdf = rc.pdfstr
def abjad(n): return ONES[n - 1] if n <= 10 else 'ي' + ONES[n - 11] if n < 20 else 'كا'
def digits(n): return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
TITLES = r'(?<![A-Za-z*])(Elements|Almagest|Spherics|Royal Almagest|Keys to the Science of the Shapes That Arise on the Surface of the Sphere and Elsewhere|Keys to the Science of What Arises on the Surface of the Sphere)(?![A-Za-z*])'
def en(s):
    s = re.sub(r'(?<!\*)' + TITLES, r'*\1*', s).replace('*Royal *Almagest**', '*Royal Almagest*'); s = s.replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('_', r'\_')
    s = re.sub(r'\[([A-Z]+)⟨([A-Z]+)⟩\]', r'\\Pt{\1}\\Sl\\Pt{\2}\\Sr{}', s); s = re.sub(r'\[([A-Z]+)\]', r'\\Pt{\1}', s); s = s.replace('⟨', r'\Sl{}').replace('⟩', r'\Sr{}'); s = re.sub(r'\*([^*]+)\*', r'\\emph{\1}', s); return s.replace('ʿ', r'{\textquoteleft}').replace('ʾ', r'{\textquoteright}')
def name(m): return r'\Over{%s}' % ''.join(LAT[c] for c in m)
def ar(s, numbers=True):
    s = s.replace('ٔ', 'ٔ'); s = re.sub(r'\[([A-Z]+)⟨([A-Z]+)⟩\]', lambda m: name(m[1]) + '⟨' + name(m[2]) + '⟩', s)
    s = re.sub(r'(?<![ء-ي])([لبفك])\[', r'\1ـ[', s); s = re.sub(r'\[([A-Z]+)\]', lambda m: '\uE000' + m[1] + '\uE001', s)
    if numbers: s = re.sub(r'(?<![0-9])([0-9]{1,2})(?![0-9])', lambda m: r'\Over{%s}' % abjad(int(m[1])), s)
    s = s.translate(str.maketrans('()«»', ')(»«')); s = s.replace('⟨', r'\Sr{}').replace('⟩', r'\Sl{}'); return re.sub('\uE000([A-Z]+)\uE001', lambda m: name(m[1]), s)
# ---- where the pages of the print begin inside a paragraph
HAND = {'T093': (436, 'والثالثة حادة'), 'T152': (675, 'الربع وتلاقى')}      # the first line of these pages was changed by a correction
def page_marks():
    TL = dict(zip('اآبجءدهورزحطىيكلمنسعف', 'AABGDDEWZZHTYYKLMNSOF')); norm = lambda w: re.sub(r'[^ء-يA-Z]', '', w); flat = lambda l: re.sub(r'\[([^\]]*)\]', lambda m: ''.join(TL.get(c, '') for c in m[1]), l); T = {}; pages = sorted(p.stem for p in (H.parent / 'text').glob('T*.txt'))
    for p in pages: T[p] = [l for l in (H.parent / 'text' / (p + '.txt')).read_text(encoding='utf-8').split('\n') if l.strip()]
    M = {}; P = [b for b in B]; miss = []; heads = {(b['page'], b['line']) for b in B}
    for i, b in enumerate(P):
        if b['kind'] != 'p': continue
        nxt = next((x['page'] for x in P[i + 1:] if x['kind'] != 'f'), 'T157'); later = [p for p in pages if b['page'] < p <= nxt]
        for p in later:
            l = T[p][0]
            if l.startswith(('#', 'F:', 'T:', 'TH:', 'N:')) or (p, 1) in heads: continue      # the page begins with something of its own
            key = [norm(w) for w in flat(l).replace('¶', '').split()]; key = [w for w in key if w][:5]; W = [(m.start(), norm(m.group(0))) for m in re.finditer(r'\S+', b['ar'])]; W = [w for w in W if w[1]]; best = (0, None)
            for j in range(len(W)): c = sum(1 for a, k in enumerate(key) if j + a < len(W) and W[j + a][1] == k); best = max(best, (c, j), key=lambda t: t[0])
            by = HAND.get(p)
            if by and by[0] == b['u']: M.setdefault(b['u'], []).append((b['ar'].index(by[1]), p)); continue
            if best[0] >= max(2, len(key) - 2): M.setdefault(b['u'], []).append((W[best[1]][0], p))
            else: miss.append((b['u'], p, best[0], l[:50]))
    return M, miss
CAP = {95: ('The first form', 'الصورة الاولى'), 96: ('The second form', 'الصورة الثانية'), 97: ('The third form', 'الصورة الثالثة'), 113: ('First', 'الاول'), 114: ('Second', 'الثانى'), 115: ('First of the third', 'اول الثالث'), 116: ('Second of the third', 'ثانى الثالث'), 118: ('First of the first', 'اول الاول'), 119: ('Second of the first', 'ثانى الاول'), 120: ('Second', 'الثانى'), 121: ('Third', 'الثالث'), 123: ('First', 'الاول'), 124: ('First of the second', 'اول الثانى'), 125: (r'\Sl{}Second of the\Sr{} second', r'\Sr{}ثانى\Sl{} الثانى'), 126: ('Third', 'الثالث')}
for i, u in enumerate([131, 132, 133, 134, 136, 137, 138, 139, 141, 142, 143, 144], 1): CAP[u] = (str(i), digits(i))
for i, u in enumerate([147, 148, 149, 150]): CAP[u] = (['First', 'Second', 'Third', 'Fourth'][i], ['الاول', 'الثانى', 'الثالث', 'الرابع'][i])
for g in ([152, 153, 154, 155], [157, 158, 159, 160], [162, 163, 164, 165]):
    for i, u in enumerate(g, 1): tw = u in (152, 158, 164); CAP[u] = (('Double case, ' if tw else '') + '(%d)' % i, (r'مثنى ' if tw else '') + r')\Over{%s}(' % abjad(i))
FORMS = [u for u in range(167, 218) if str(u) in D]; PART = [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9, 9, 10, 11, 12, 5, 6, 7, 8, 1, 2, 3, 4, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
for i, u in enumerate(FORMS, 1):
    if i <= 12: CAP[u] = (('Double case, ' if i in (1, 6) else '') + '(%d)' % i, ('مثنى ' if i in (1, 6) else '') + r')\Over{%s}(' % (abjad(i) if i <= 6 else digits(i)))
    else: CAP[u] = (r'(%d) corr.\ to (%d)' % (i, PART[i - 13]), r')\Over{%s}( نظير )\Over{%s}(' % (digits(i), abjad(PART[i - 13])))
PAIRS = {240: 'First', 242: 'Second', 245: 'Third', 247: 'Fourth', 250: 'Fifth', 252: 'Sixth', 261: 'First', 263: 'Second', 265: 'Fifth', 277: 'Third', 279: 'Fifth', 281: 'Sixth'}; ORD = dict(First='الاول', Second='الثانى', Third='الثالث', Fourth='الرابع', Fifth='الخامس', Sixth='السادس')
# ---- tables: rows of cells in the order of reading; a cell is (text, columns, rows) or a text
def table(rows, widths, lang, head=1, rules=(), frame=False, hf=None, tall={}):
    """rows of cells in the order of reading; hf: size of the letters in the head"""
    cell = r'\TC{%g}{%s}' if lang == 'e' else r'\TA{%g}{%s}'; out = [r'\TabE' if lang == 'e' else r'\TabA', r'\begin{tabular}{@{}%s@{}}' % ('c' * len(widths))] + ([] if frame else [r'\toprule']); L = len(widths); late = {}
    for i, r in enumerate(rows):
        c = []; k = 0; lines = late.pop(i, [])
        for x in r:
            t, n, m = x if isinstance(x, tuple) else (x, 1, 1); w = sum(widths[k:k + n]); t = r'\fontsize{%g}{%g}\selectfont %s' % (hf, hf * (1.18 if lang == 'e' else 1.3), t) if hf and i < head and t else t; q = '' if t in ('', None) else cell % (w, t) if not t.startswith('\\Imp') else t
            if m > 1: q = r'\multirow{%d}{*}{%s}' % (m, q)
            c.append((q, n)); k += n
            if head > i + m and n > 1 and t:
                if m > 1: late.setdefault(i + m - 1, []).append((k - n, k))
                else: lines.append((k - n, k))
        if lang == 'a': c = c[::-1]; lines = [(L - z, L - y) for y, z in lines]
        out.append('&'.join(r'\multicolumn{%d}{c}{%s}' % (n, q) if n > 1 else q for q, n in c) + (r'\rule[-%gpt]{0pt}{%gpt}' % tall[i] if i in tall else '') + r'\\' + ''.join(r'\cmidrule(lr){%d-%d}' % (y + 1, z) for y, z in sorted(lines)) + (r'\midrule' if not frame and (i + 1 == head or i + 1 in rules) else ''))
    out += [] if frame else [r'\bottomrule']; out.append(r'\end{tabular}'); t = '{%s}' % '\n'.join(out); return r'{\fboxsep=3pt\fbox{%s}}' % t if frame else t
def low(c): return c if c.startswith('\\') or c[:1] == '(' else c[:1] + re.sub(r'(?<![\\A-Za-z{])[A-Z](?=[a-z])', lambda m: m.group(0).lower(), c[1:])
def cells(b, lang): return [[re.sub(r'^T?H?: ', '', c) if j == 0 else c for j, c in enumerate(re.sub(r'^(TH|T): ', '', l).split(' | '))] for l in re.split(r'\n| // ', b['ar' if lang == 'a' else 'en'])]
def tex(c, lang, plain=False):
    c = c.strip()
    if c == '-': return ''
    if lang == 'e': return en(c)
    m = re.fullmatch(r'\[([A-Z]+)\]', c)
    if m: return ''.join(LAT[x] for x in m[1])                                              # in tables the letters stand without the line above, as in the print
    if re.fullmatch(r'\d+', c): return digits(c)
    return ar(c)
def small(b, lang, w=9): R = [[tex(c, lang) for c in r] for r in cells(b, lang)]; return table(R, [w] * 3, lang, head=0, frame=True)
def tab(b, lang):
    u = b['u']; R = [[tex(c, lang) for c in r] for r in cells(b, lang)]; e = lang == 'e'
    if u in (57, 61, 76, 80, 85, 89, 572, 573): return small(b, lang, 11 if u < 500 else 13)
    if u == 59: return table([[(r[0], 2, 1), (r[1], 2, 1)] if len(r) == 2 else r for r in R], [15] * 4, lang, head=0, frame=True)
    if u == 62: return table(R, [11.4, 10, 8.1, 8.2, 8, 10, 8.1, 8.2, 8], lang, hf=6.5 if e else 8.8)
    if u == 66: return table(R, [14.6, 12.6, 11, 13, 16, 12.8], lang, rules=(7, 8))
    if u in (71, 77) and e: R = [[{'Antecedent': r'ante-\\cedent', 'Consequent': r'conse-\\quent', 'Equal pair on the two sides': r'Equal pair on\\the two sides'}.get(c, c) for c in r] for r in R]
    if u == 71:
        w = [9.6] + [11.7] * 6; top = [[(R[0][0], 1, 3), (R[0][1], 2, 2), (R[0][2], 4, 1)], ['', '', '', (R[1][2], 2, 1), (R[1][3], 2, 1)], [''] + R[2][1:7]]
        return r'\vtop{\hbox{%s}\kern 9pt\hbox{%s}}' % tuple(table(top + [r[a:a + 7] for r in R[3:]], w, lang, head=3) for a in (0, 7))
    if u == 77: return table([[(R[0][0], 1, 3), (R[0][1], 2, 2), (R[0][2], 4, 1)], ['', '', '', (R[1][2], 2, 1), (R[1][3], 2, 1)], [''] + R[2][1:]] + R[3:], [9.6, 9.6, 9.6, 12.8, 12.8, 12.8, 12.8], lang, head=3)
    if u == 257: return table(R, [23, 27, 23], lang, head=0, frame=True)
    if u == 291:
        out = [[('', 1, 1), (R[0][1], 2, 1), (R[0][2], 4, 1)]]
        for i, r in enumerate(R[1:], 1):
            q = list(r)
            if i + 1 < len(R) and not R[i + 1][1]: q[1], q[2] = (r[1], 1, 2), (r[2], 1, 2)
            out.append(q)
        return table(out, [9] + [11.5] * 6, lang)
    if u == 383: return table([[low(c) for c in r] for r in R] if e else R, [18.5, 14, 9.9, 9.9, 9.9, 9.9, 9.9] if e else [17.6, 14, 9.7, 9.7, 9.7, 9.7, 9.7], lang)
    if u == 385:
        out = []
        for i, r in enumerate(R):
            if i in (0, 8): out.append([(r[0], 1, 2), (r[1], 1, 2), (r[2], 2, 1), (r[4], 1, 2), (r[5], 1, 2)])
            elif i in (1, 9): out.append(['', '', r[2], r[3], '', ''])
            elif r[0]: out.append([(r[0], 1, 2), (r[1], 1, 2)] + r[2:])
            else: out.append(r)
        return table([[(low(c[0]), *c[1:]) if isinstance(c, tuple) else low(c) for c in r] for r in out] if e else out, [13, 20, 11, 11, 12, 14] if e else [15.5, 18, 11, 12, 12, 12.5], lang, head=2, rules=(8, 10), hf=None if e else 9.8, tall={i: (4, 15) if e else (8, 21) for i in (0, 1, 8, 9)})
    if u == 490:
        w = [26] + [14.6] * 10; out = [[(R[0][0], 1, 2), (R[0][1], 10, 1)], [''] + R[0][2:]]; raw = cells(b, lang)[1:]; two = {'necessary necessary': r'necessary\\necessary', 'necessary possible': r'necessary\\possible', 'possible possible': r'possible\\possible'}
        for r in raw:
            q = [tex(r[0], lang)]; i = 1
            while i < len(r):
                if r[i] in ('impossible', 'ممتنع'):
                    k = 1
                    while i + k < len(r) and r[i + k] == '-': k += 1
                    q.append((r'\ImpE{%g}{%s}' % (14.6 * k, 'impossible' if e else r'\AR{ممتنع}'), k, 1)); i += k
                else: q.append(two[r[i]] if e else r'\,'.join([]) + r[i].replace(' ', r'\GS@flush\break{}').replace(r'\GS@flush', '')); i += 1
            out.append(q)
        return (r'{\def\TabE{\normalfont\fontsize{7.5}{8.9}\selectfont\tabcolsep=0pt\renewcommand{\arraystretch}{1.1}}%s}' if e else '%s') % table(out, w, lang, head=2)
    raise SystemExit(u)
def pairs_table(b):
    """the tables of the similar triangles: a heading for each pair, and under it two figures with their triangles"""
    E, A = cells(b, 'e'), cells(b, 'a'); u0 = b['u'] + 1; out = []
    for p in (0, 1):
        us = [u0 + 2 * p, u0 + 2 * p + 1]; te, ta = [], []
        for k, u in enumerate(us):
            q = E[3][8 * p + 4 * k:8 * p + 4 * k + 4]; te.append(r'\vtop{\hsize=39mm\ENcen{\footnotesize similar triangles: %s and %s, %s and %s}\kern 3pt\FigE{\LatFig{%d}}}' % (*[en(x) for x in q], u)); q = A[3][8 * p + 4 * k:8 * p + 4 * k + 4]
            ta.append(r'\vtop{\hsize=39mm\ARcen{\fontsize{11}{15.5}\selectfont المثلثات المتشابهة مثلثا %s %s ومثلثا %s %s}\kern 3pt\FigA{\ArFig{%d}}}' % (*[ar(x) for x in q], u))
        out.append(r'\RowC{\vbox{\ENcen{%s}\vskip 3pt\hbox to\hsize{%s\hfil%s}}}{\vbox{\ARcen{%s}\vskip 3pt\hbox to\hsize{%s\hfil%s}}}' % (en(E[0][p]), te[0], te[1], ar(A[0][p]), ta[1], ta[0]))
    return out, [u0 + i for i in range(4)]
def notes(s, b, lang, extra):
    for a, e, w in b['notes'] + extra:
        k = en(w) if lang == 'e' else ar(w); assert s.count(k) >= 1, (b['u'], lang, w, k); i = s.index(k) + len(k); i += len(re.match(r'[.,;:]?', s[i:]).group(0)) if lang == 'e' else 0; s = s[:i] + (r'\EnNote{%s}' % en(e) if lang == 'e' else r'\ArNote{%s}' % ar(e)) + s[i:]
    return s
def body(back):
    M, miss = page_marks(); out, i, page = [], 0, None; print('page marks inside paragraphs', sum(map(len, M.values())), 'not found', miss); chap = []; nb = nc = nd = 0; seen = set()
    def first(b):
        nonlocal page
        if b['page'] == page: return '', ''
        page = b['page']; n = int(page[1:]); seen.add(page); return r'\PrEn{%d}' % n, r'\PrAr{%d}' % n
    while i < len(B):
        b = B[i]; u = b['u']
        if b['kind'] == 'h':
            pe, pa = first(b); t = b['ar'].strip(); nx = B[i + 1] if i + 1 < len(B) else None; m = re.search(r'شكل \((\d+)\)', t)
            if u in (1, 2): out.append(r'\RowC{\ENcen{%s%s%s}}{\ARcen{%s%s}}' % (r'\Drop{start}{0}{Al-Ṭūsī’s preface}' if u == 1 else '', pe, en(b['en']), pa, ar(t)))
            elif t.startswith('المقالة') and u < 690: nb += 1; nc = 0; k = 'book%d' % nb; out.append(r'\HeadB{0}{%s}{%s}{%s%s}{%s}{%s%s}{%s}' % (k, pdf('%s: %s' % (b['en'], nx['en'])), pe, en(b['en']), en(nx['en']), pa, ar(t), ar(nx['ar']))); chap.append((k, en(b['en']), ar(t), 0, en(nx['en']), ar(nx['ar']))); i += 1
            elif t.startswith('الفصل'): nc += 1; k = 'ch%d.%d' % (nb, nc); out.append(r'\HeadC{1}{%s}{%s}{%s%s}{%s}{%s%s}{%s}' % (k, pdf('%s: %s' % (b['en'], nx['en'])), pe, en(b['en']), en(nx['en']), pa, ar(t), ar(nx['ar']))); chap.append((k, en('%s, %s' % (['', 'Book One', 'Book Two', 'Book Three', 'Book Four', 'Book Five'][nb], b['en'])), ar(t) + ' من ' + ar(['', 'المقالة الاولى', 'المقالة الثانية', 'المقالة الثالثة', 'المقالة الرابعة', 'المقالة الخامسة'][nb]), 1, en(nx['en']), ar(nx['ar']))); i += 1
            elif u in (17, 688) or t.startswith('(') and 'انواع' in t: out.append(r'\HeadE{%s%s}{%s%s}' % (pe, en(b['en'].strip('() ')), pa, ar(t.strip('() '))))
            elif u == 691: k = 'thabit'; out.append(r'\HeadC{0}{%s}{%s}{%s%s}{}{%s%s}{}' % (k, pdf(b['en']), pe, en(b['en']), pa, ar(t))); chap.append((k, 'Thābit ibn Qurra', 'ثابت بن قرة', 0, '', ''))
            else: nd += 1; k = 'sec%d' % nd; out.append(r'\HeadD{%s}{%s}{%s%s}{%s%s}{}' % (k, pdf(b['en']), pe, en(b['en']), pa, ar(t.strip()[1:-1] if t.strip().startswith('(') and t.strip().endswith('))') else t.strip('() ')) if m else ar(t)))
        elif b['kind'] == 'p':
            pe, pa = first(b); a = b['ar']; marks = sorted(M.get(u, []), reverse=True)
            for pos, p in marks: a = a[:pos] + chr(0xE100 + int(p[1:])) + a[pos:]; page = max(page, p); seen.add(p)
            S, T = notes(en(b['en'].replace('\n', '\uE005')), b, 'e', back.EXTRA_EN.get(u, [])).split('\uE005'), notes_ar(a, b, back).split('¶'); assert len(S) == len(T), (u, len(S), len(T))
            for j, (e, t) in enumerate(zip(S, T)):
                t = re.sub('[\uE100-\uE1FF]', lambda m: r'\PrAr{%d}' % (ord(m.group(0)) - 0xE100), t); out.append(r'\Row{%s%s}{%s%s}' % (pe if j == 0 else '', e.strip(), pa if j == 0 else '', t.strip()))
        elif b['kind'] == 'f':
            g = [b]
            while i + 1 < len(B) and B[i + 1]['kind'] == 'f' and len(g) < 99: i += 1; g.append(B[i])
            U = [x['u'] for x in g]; at = {}
            for x in g:
                q = first(x)
                if q[0]: at[x['u']] = q
            out += figures(U, at)
        elif b['kind'] == 't':
            pe, pa = first(b)
            if u in (239, 244, 249): r, us = pairs_table(b); r[0] = r[0].replace(r'\RowC{\vbox{\ENcen{', r'\RowC{\vbox{\ENcen{' + pe, 1).replace(r'}{\vbox{\ARcen{', r'}{\vbox{\ARcen{' + pa, 1); out += r; i += 4; assert B[i]['u'] == us[-1], (B[i]['u'], us)
            elif u == 255:
                E, A = cells(b, 'e'), cells(b, 'a')
                for r0 in (0, 4):
                    f = lambda C, k, sep: sep.join(C[r0 + q][k] for q in (1, 2, 3)); e = [re.sub(r' We call', '. We call', f(E, k, ' '), count=1) + '.' for k in (0, 1)]; a = [f(A, k, ' ') for k in (0, 1)]
                    out.append(r'\RowC{\hbox to\hsize{\vtop{\hsize=39mm\ENpar{\footnotesize %s%s}}\hfil\vtop{\hsize=39mm\ENpar{\footnotesize %s}}}}{\hbox to\hsize{\vtop{\hsize=38mm\ARpar{\fontsize{11}{16}\selectfont %s}}\hfil\vtop{\hsize=38mm\ARpar{\fontsize{11}{16}\selectfont %s%s}}}}' % (pe, en(e[0]), en(e[1]), ar(a[1]), pa, ar(a[0])))
            elif u == 490: out.append(r'\WideP{\centerline{%s}}{\centerline{%s}}' % (tab(b, 'e'), tab(b, 'a')))
            else: out.append(r'\RowC{\vskip 3pt\noindent %s\FigE{%s}\vskip 3pt}{\vskip 3pt\noindent %s\FigA{%s}\vskip 3pt}' % (r'\strut ' + pe + r'\par\nobreak\vskip-\baselineskip ' if pe else '', tab(b, 'e'), r'\strut ' + pa + r'\par\nobreak\vskip-\baselineskip ' if pa else '', tab(b, 'a')))
        i += 1
    print('pages of the print without a mark:', [p for p in ('T%03d' % n for n in range(2, 158)) if p not in seen]); return out, chap
def notes_ar(a, b, back):
    s = ar(a); assert len(back.NOTES_AR.get(b['u'], [])) == len(b['notes']), ('notes of the two languages', b['u'], len(b['notes']))
    for w, t in back.NOTES_AR.get(b['u'], []):
        if t is None: t = 'حاشية في طبعة ١٨٩١ منقولة من النسخة الفارسية: «%s».' % b['notes'][0][0]
        k = ar(w); q = re.sub('[\uE100-\uE1FF]', '', s); assert k in q, (b['u'], w)
        if k in s: i = s.index(k) + len(k)
        else: raise SystemExit(('page mark inside the words of a note', b['u']))
        s = s[:i] + r'\ArNote{%s}' % ar(t) + s[i:]
    return s
def figures(U, at):
    out = []; mark = lambda x: r'\ENpar{%s}\nobreak\vskip-\baselineskip ' % x if x else ''; mara = lambda x: r'\ARpar{%s}\nobreak\vskip-\baselineskip ' % x if x else ''
    def line(us, he='', ha=''):
        e, a = next((at[u] for u in us if u in at), ('', ''))
        c = [(r'\CapE{%s}{\LatFig{%d}}' % (CAP[u][0], u), r'\CapA{%s}{\ArFig{%d}}' % (CAP[u][1], u)) if u in CAP else (r'\vtop{\kern0pt\hbox{\LatFig{%d}}}' % u, r'\vtop{\kern0pt\hbox{\ArFig{%d}}}' % u) for u in us]
        W = sum(D[str(u)]['w'] for u in us) + 2; c = [(r'\vtop{\kern0pt\hbox{\scalebox{%.3f}{\LatFig{%d}}}}' % (79 / W, u), r'\vtop{\kern0pt\hbox{\scalebox{%.3f}{\ArFig{%d}}}}' % (79 / W, u)) for u in us] if W > 79 else c
        out.append(r'\RowC{\vbox{\vskip 2pt %s\hbox to\hsize{\hfil %s\hfil}\vskip 2pt}}{\vbox{\vskip 2pt %s\hbox to\hsize{\hfil %s\hfil}\vskip 2pt}}' % (mark(e) + he, r'\hfil '.join(x[0] for x in c), mara(a) + ha, r'\hfil '.join(x[1] for x in c[::-1])))
    if U == [690]: return [r'\Wide{\centerline{\scalebox{.91}{\LatFig{690}}}}{\centerline{\scalebox{.91}{\ArFig{690}}}}']
    def wide(us, he=''):        # the row of the book in English alone: 138 mm
        e = next((at[u][0] for u in us if u in at), ''); c = [r'\CapE{%s}{\LatFig{%d}}' % (CAP[u][0], u) if u in CAP else r'\vtop{\kern0pt\hbox{\LatFig{%d}}}' % u for u in us]
        alone.append(r'\RowC{\vbox{\vskip 2pt %s\hbox to\hsize{\hfil %s\hfil}\vskip 2pt}}{}' % (mark(e) + he, r'\hfil '.join(c)))
    def rows(per, most, put):
        row = []; w = 0
        for u in U:
            x = D[str(u)]['w'] + 2
            if row and (w + x > per or len(row) >= most): put(row); row, w = [], 0
            row.append(u); w += x
        put(row)
    alone = []
    if U[0] in PAIRS:
        for k in range(0, len(U), 2):
            o = PAIRS[U[k]]; line(U[k:k + 2], r'\ENcen{%s pair}\vskip 2pt ' % o, r'\ARcen{الزوج %s}\vskip 2pt ' % ORD[o]); wide(U[k:k + 2], r'\ENcen{%s pair}\vskip 2pt ' % o)
    else: rows(80, 4, line); rows(136, 4, wide)
    return out if len(out) == 1 and len(alone) == 1 and len(U) == 1 else [r'\ifBoth'] + out + [r'\else'] + alone + [r'\fi']
def write(mode):
    s = iu.spec_from_file_location('back', H / 'back.py'); back = iu.module_from_spec(s); s.loader.exec_module(back); T, chap = body(back)
    (SRC / 'body.tex').write_text('\n'.join(T) + '\n', encoding='utf-8', newline='\n'); (SRC / 'chapters.tex').write_text('\n'.join(r'\AddChapter{%s}{%s}{%s}' % c[:3] for c in back.FRONT + chap + back.LAST) + '\n', encoding='utf-8', newline='\n')
    files = back.build(SRC, chap, sys.modules[__name__]); txt = ''.join(f.read_text(encoding='utf-8') for f in [SRC / 'body.tex', SRC / 'chapters.tex', SRC / 'style.tex'] + files)
    C = [c for c in rc.C if c in txt and c not in 'ʿʾ']; (SRC / 'chars.tex').write_text('\n'.join(r'\newunicodechar{%s}{\Uni{%04X}{%s}}' % (c, ord(c), rc.C[c]) for c in C) + '\n', encoding='utf-8', newline='\n')
    import arabic_tex; arabic_tex.emit('AR', str(H / 'Amiri-Regular.ttf'), SRC / 'ar-glyphs.tex', [SRC / 'body.tex', SRC / 'chapters.tex', SRC / 'figures.tex', SRC / 'figstyle.tex', SRC / 'style.tex'] + files)
def run(which, n):
    BUILD.mkdir(exist_ok=True)
    for f in SRC.iterdir():
        if f.suffix in ('.tex', '.sty') and not f.name.startswith('_'): shutil.copyfile(f, BUILD / f.name)
    for i in range(n):
        t = time.time(); subprocess.run(['pdflatex', '-interaction=nonstopmode', which + '.tex'], cwd=BUILD, capture_output=True, creationflags=0x4000); log = (BUILD / (which + '.log')).read_text(encoding='utf-8', errors='replace'); over = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt', log)]
        print(which, 'pass', i + 1, re.findall(r'Output written on.*?\((\d+) pages?', log.replace('\n', '')), '%.0f s' % (time.time() - t), 'errors', len(re.findall(r'^!', log, re.M)), 'overfull', len(over), 'widest', max(over, default=0))
    for m in list(re.finditer(r'^!.*(?:\n.*){0,7}', log, re.M))[:5]: print(m.group(0)[:500], '\n--')
if __name__ == '__main__':
    a = sys.argv[1:]; write(None); n = int(next((x.split('=')[1] for x in a if x.startswith('--passes=')), 2))
    if '--tex' not in a:
        for w in (['tusi-ar-en'] if 'both' in a or '--hexagon' in a else ['tusi-en'] if 'en' in a else ['tusi-ar-en', 'tusi-en']): run(w, n)
