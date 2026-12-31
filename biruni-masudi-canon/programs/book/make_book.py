# -*- coding: utf-8 -*-
"""al-Biruni's Canon as a book for pdfLaTeX: the English with drawings and tables, notes, words, the Arabic, readings.
  python -B -X utf8 biruni/book/make_book.py [--only=TREATISE,...] [--en] [--out=FOLDER]      writes biruni/book/tex/ (or tex_en/); then run.py sets it
Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, re, shutil, sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import data as D, tabs as T, figs as F, glossary as W, texts as X
small, rc, tex, SA = D.small, D.rc, D.tex, D.SA; H = D.H; ONLY = next(({int(x) for x in a[7:].split(',')} for a in sys.argv if a.startswith('--only=')), None); ENONLY = '--en' in sys.argv; OUT = H / next((a[6:] for a in sys.argv if a.startswith('--out=')), 'tex_en' if ENONLY else 'tex'); OUT.mkdir(exist_ok=True)
ref = lambda s: re.sub(r'\bP0*(\d+)\b', lambda m: '⟪%s⟫' % m[1], s)
def tn(s):      # the text of a note: P1447 becomes a link to passage 1447
    s = re.sub(r'([.”?!]) the manuscript', r'\1 The manuscript', s); s = tex(ref(s)); s = re.sub('⟪(\\d+)⟫(–|-| to | and )⟪(\\d+)⟫', lambda m: r'passages \Go{e%s}{%s}%s\Go{e%s}{%s}' % (m[1], m[1], '–' if m[2] == '-' else m[2], m[3], m[3]), s); return re.sub('⟪(\\d+)⟫', lambda m: r'\Go{e%s}{passage %s}' % (m[1], m[1]), s)
clean = lambda s: re.sub(r'\s+', ' ', s)
# ---- notes and readings
NOTES = [l.split('\t') for l in (D.T / 'notes.tsv').read_text(encoding='utf-8').split('\n') if l.strip()]; READ = [r for r in NOTES if r[1] == 'slip']; TALK = collections.defaultdict(list); plain = lambda t: re.sub(r'[\[\]⟨⟩*]', '', t).replace('’', "'").lower()
for r in NOTES:
    if r[1] == 'slip': continue
    n = int(r[0][1:]); Q = D.paras(n); at = None
    if r[1] != 'formula' and r[3]:
        h = plain(re.split(r'\s*(?:…|\.\.\.|;)\s*', r[3])[0]).strip(' .,;:')
        at = next(((j, plain(q).find(h)) for j, q in enumerate(Q) if h and h in plain(q)), None)
    if at is None:      # a formula hangs on Arabic words: their place in the Arabic gives the paragraph
        k = lambda s: re.sub('[^\u0621-\u063A\u0641-\u064A]', '', re.sub(r'\[([A-Z]+)\]', lambda m: ''.join(D.TO_AR[c] for c in m[1]), s)); a = k(D.AR[n]); i = a.find(k(r[2])[:24]) if r[2] else -1; f = max(0, i) / max(1, len(a)); L = [len(q) for q in Q]; c = 0; j = 0
        while j < len(L) - 1 and (c + L[j]) / max(1, sum(L)) <= f: c += L[j]; j += 1
        at = (j, 10 ** 6 * f)
    TALK[n].append((at[0], at[1], r))
NUM = {}; k = 0
for n in sorted(TALK):
    TALK[n].sort(key=lambda x: (x[0], x[1]))
    for x in TALK[n]: k += 1; NUM[id(x)] = k
def label(n, j):
    v = [NUM[id(x)] for x in TALK.get(n, []) if x[0] == j]; return r'\Mk{m%d-%d}{%d}{%d}{0}{0}' % (n, j, v[0], v[-1]) if v else ''


def rows_of(K, l, g=6.):
    out = []; cur = []; w = 0
    for k in K:
        v = max(F.W(k, l), 34)
        if cur and w + g + v > 164: out.append(cur); cur = []; w = 0
        cur.append(k); w += v + (g if len(cur) > 1 else 0)
    return out + ([cur] if cur else [])
# ---- drawings: the strokes become one form in the PDF, made where the drawing stands first; the letters stand in the text of the page (nothing of a drawing stays in TeX's memory)
def _args(s, j, n):
    out = []
    for _ in range(n):
        while s[j] in ' \n%':
            if s[j] == '%': j = s.index('\n', j)
            j += 1
        d = 0; k = j; assert s[j] == '{', s[j - 20:j + 20]
        while True:
            c = s[k]
            if c == '\\': k += 2; continue
            d += (c == '{') - (c == '}'); k += 1
            if d == 0: break
        out.append(s[j + 1:k - 1]); j = k
    return out, j
def drawings():
    s = (D.B / 'fig/tex/figures.tex').read_text(encoding='utf-8'); i = s.index('\n\\BirS{') + 1; X = collections.defaultdict(dict); j = 0; b = s[i:]
    while True:
        m = re.compile(r'\\Bir([SDF])').search(b, j)
        if not m: break
        a, j = _args(b, m.end(), {'S': 2, 'D': 2, 'F': 7}[m[1]])
        if m[1] == 'F': X[a[1]][a[0]] = (a[2:6], a[6])
        else: X[a[0]][m[1]] = a[1]
    return s[:i], X
FIGHEAD, FIGS = drawings(); MADE = set()
def bir(k, l):
    X = FIGS[k]; q, w = X['E' if l == 'en' else 'A']; return r'\BirPic{%s}{%s}{%s}{%s}{%s}{%s}{%s}{%s}' % (k, *q, X.get('S', ''), X.get('D', ''), w)
def figrow(K, l): return [r'\FigRow{%s}' % (r'\hskip 6mm' + '\n').join(r'\FigOne{%.2fmm}{%s}{%s}' % (max(F.W(k, l), 34) + .6, bir(k, l), F.cap(k, l)) for k in (r if l == 'en' else r[::-1])) for r in rows_of(K, l)]
def side(k, l): return r'\SideFig{%.2fmm}{%s}{%s}' % (max(F.W(k, l), 34) + .6, bir(k, l), F.cap(k, l))
PLACE = F.place(); GR = T.groups(); IN = {t['n']: g['n'] for g in GR.values() for t in g['T']}; X.IN.update(IN); HD = D.HEADS; UN = [u for u in D.UNITS if not u.get('front') and (not ONLY or u['m'] in ONLY)]; CH = []; SKIP = set()
OWN = X.own_list()
def by_paragraph(n, m):
    P = collections.defaultdict(list); [P[min(j, m - 1)].append(k) for j, k, _ in sorted(PLACE.get(n, []))]; return P
KEYS = {}; TITLE = {}
def same_title(a, b):
    A, B = (set(re.findall('[\u0621-\u064A]+', D.S(D.AR[x]))) for x in (a, b)); return len(A & B) >= .6 * min(len(A), len(B))
PARTOF = {}      # the title over a table that continues the one before it is not repeated: heading -> first table
for _i, _u in enumerate(UN[:-1]):
    _t = UN[_i + 1]['n']
    if _u['kind'] == 'h' and UN[_i + 1]['kind'] == 't' and IN.get(_t, _t) != _t: PARTOF[_u['n']] = IN[_t]
ISHEAD = re.compile(r'\\(Chap|Sect|Subh|OrH)\b')
def glue(o):
    """a heading stays with the drawing that stands beside the first words under it"""
    out = []
    for i, x in enumerate(o):
        if ISHEAD.match(x) and not (i and ISHEAD.match(o[i - 1])):
            j = i; h = 0
            while j < len(o) and ISHEAD.match(o[j]): h += {'Chap': 78, 'Sect': 60, 'Subh': 36, 'OrH': 46}[ISHEAD.match(o[j])[1]]; j += 1
            if j - i > 1 and not (j < len(o) and o[j].startswith(r'\SideFig')): out.append(r'\Stay{%d}' % (h + 34))
            if j < len(o) and o[j].startswith(r'\SideFig'): b = re.search(r'\\BirPic\{[^}]*\}\{(-?[\d.]+)\}\{(-?[\d.]+)\}\{(-?[\d.]+)\}\{(-?[\d.]+)\}', o[j]); out.append(r'\Stay{%d}' % min(600, h + (float(b[4]) - float(b[2])) * 2.846 + 44))
        out.append((r'\KeepNexttrue' if i + 1 < len(o) and o[i + 1].startswith(r'\Close') and x.startswith((r'\Pr{', r'\Pn{')) else '') + x)
    return out
def english():
    o = []; un = [u['n'] for u in UN]
    for i, u in enumerate(UN):
        n = u['n']; k = u['kind']
        if n in SKIP or n in PARTOF: continue
        if k == 'h':
            v = HD.get(n) or ('sub', None, '', '', None)
            if v[0] == 'sub' and v[3].startswith('Here ') and i + 1 < len(UN): o.append(r'\Pr{\AtKey{e%d}}{\hyperlink{%s%d}{\color{Ochre}%d}}{%s}' % (n, 'o' if not ENONLY else 'e', n, n, tex(v[3].strip().rstrip('.:') + ':'))); continue      # “Here is the table”: a sentence, not a title
            if v[0] == 'sub' and i + 2 < len(UN) and UN[i + 1]['kind'] == 'h' and UN[i + 2]['kind'] == 't' and same_title(n, un[i + 1]): KEYS.setdefault(un[i + 1], []).append(n); continue      # the title of a table stands before it and over it
            nx = HD.get(un[i + 1]) if i + 1 < len(un) and UN[i + 1]['kind'] == 'h' else None
            if v[0] == 'treatise' or v[0] == 'chapter' and v[1] == (1, 1):
                m = v[1] if v[0] == 'treatise' else 1; o.append(r'\Treatise{t%d}{%s}{Treatise %d}{%s}' % (m, rc.pdfstr('Treatise %d: %s' % (m, D.TREAT[m])), m, (r'\AtKey{e%d}' % n if v[0] == 'treatise' else '') + tex(D.TREAT[m]))); CH.append(('t%d' % m, 'T', m, D.TREAT[m]))
                if v[0] == 'treatise': continue
            if v[0] in ('chapter', 'section'):
                t = v[3]; own = ''; ek = r'\AtKey{e%d}' % n
                if not t and nx and nx[0] == 'sub' and v[0] == 'chapter': t = nx[3].strip(); SKIP.add(un[i + 1]); ek += r'\AtKey{e%d}' % un[i + 1]
                if not t: own = OWN.get(v[1] if v[0] == 'section' else v[1] + (0,), ''); t = own
                key = 'c' + '-'.join(map(str, v[1])); a = 'Chap' if v[0] == 'chapter' else 'Sect'; o.append(r'\%s{%s}{%s}{%s}{%s}' % (a, key, rc.pdfstr('%s. %s' % (v[2], t)), ('Chapter ' if a == 'Chap' else 'Section ') + v[2], ek + (tex(t) if not own else tex('[' + own + ']'))))
                CH.append((key, a[0], v[2], t))
                if v[4] is not None:
                    s = v[4] or OWN.get(v[1] + (1,), ''); key = key + '-1'; o.append(r'\Sect{%s}{%s}{Section 1}{%s}' % (key, rc.pdfstr('1. ' + s), tex(s if v[4] else '[' + s + ']'))); CH.append((key, 'S', '1', s))
            elif v[0] == 'close':
                if n == 2835: continue
                o.append(r'\Close{%s}' % (r'\AtKey{e%d}' % n + tex(v[3])))
            elif v[3] and i + 1 < len(UN) and UN[i + 1]['n'] in GR and T.turned(GR[UN[i + 1]['n']]): TITLE[UN[i + 1]['n']] = r'\Subh{%s}{%s}' % (''.join(r'\AtKey{e%d}' % z for z in [n] + KEYS.get(n, [])), tex(v[3].strip()))      # its title goes with the table to the turned page
            elif v[3]: o += [r'\Stay{215}'] if any(x['kind'] == 't' and x['n'] in GR for x in UN[i + 1:i + 3]) and all(x['kind'] != 'p' for x in UN[i + 1:i + 2]) else []; o.append(r'\Subh{%s}{%s}' % (''.join(r'\AtKey{e%d}' % z for z in [n] + KEYS.get(n, [])), tex(re.sub(r'\s*\.{4,}\s*', ' … ', v[3]).strip())))
        elif k == 'p':
            Q = D.paras(n); last = ''
            if n == 2834: a, b = re.match(r'(.*?God-fearing\.)\s*(.*)$', clean(D.EN[2835])).groups(); Q[-1] += ' ' + a; last = r'\Close{\AtKey{e2835}%s}' % tex(b)
            AP = by_paragraph(n, len(Q))
            for j, q in enumerate(Q):
                K = AP.get(j, []); near = len(K) == 1 and F.W(K[0], 'en') <= 84
                if near: o.append(side(K[0], 'en'))
                a = label(n, j); o.append(r'\Pr{\AtKey{e%d}%s}{\hyperlink{%s%d}{\color{Ochre}%d}}{%s}' % (n, a, 'o' if not ENONLY else 'e', n, n, tex(q)) if j == 0 else r'\Pn{%s}{%s}' % (a, tex(q)))
                if K and not near: o += figrow(K, 'en')
            if last: o.append(last)
        elif k == 't' and n in GR: o.append((r'\AtKey{b%d}' % n if n not in TITLE else '') + T.english(GR[n], TITLE[n] + r'\AtKey{b%d}' % n if n in TITLE else ''))
    return o


def split_ar(n):
    """the Arabic of a passage, divided where the English is divided"""
    a = D.AR[n]; M = re.findall(r'¶\{([^{}]*)\}', D.EN.get(n, '')); keep = [i for i, c in enumerate(a) if re.match('[\u0621-\u063A\u0641-\u064A]', c)]; s = ''.join({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ي': 'ى'}.get(a[i], a[i]) for i in keep); cut = []; p = 0
    for m in M:
        k = re.sub('[^\u0621-\u063A\u0641-\u064A]', '', re.sub(r'\[([A-Z]+)\]', lambda x: ''.join(D.TO_AR[c] for c in x[1]), m)); k = ''.join({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ي': 'ى'}.get(c, c) for c in k); i = s.find(k, p) if len(k) > 5 else -1
        if i > 0: cut.append(keep[i]); p = i + 1
    P = [a[x:y].strip() for x, y in zip([0] + cut, cut + [len(a)])]; P = [re.sub(r'^[:،.\s]+', '', x) for x in P]; return [x for x in P if x]
def original():
    o = [r'\SdLefttrue']; page = None; N = lambda n: r'\hyperlink{e%d}{\color{Ochre}%d}' % (n, n); U = [u for u in D.UNITS if not ONLY or u['m'] in ONLY or u.get('front') and not u['m']]; pg = lambda p: r'\Pag{%d}' % p
    HOLD = {}; GOAL = {}
    for x, v in HD.items():      # chapter or section of his list -> its heading in the Arabic
        if v[0] == 'treatise': GOAL.setdefault((v[1], 0, 0), x)
        elif v[0] == 'chapter': GOAL.setdefault(v[1] + (0,), x); GOAL.setdefault((v[1][0], 0, 0), x); v[4] is not None and GOAL.setdefault(v[1] + (1,), x)
        elif v[0] == 'section': GOAL.setdefault(v[1], x)
    for i_, u in enumerate(U):
        n = u['n']; k = u['kind']; q = int(u['page'][1:]); mark = pg(q) if q != page and k in 'pl' else ''
        if mark: page = q
        if n in PARTOF: continue
        if u.get('front') and (k == 'l' or k == 'h' and (n == 4 or 'ابواب المقالة' in D.S(D.AR[n]))):      # his list of chapters: every line is a link
            m_ = u['m'] or next(w['m'] for w in U[i_ + 1:] if w['kind'] == 'l'); g = GOAL.get((m_, u['b'], u['f'])) if k == 'l' else GOAL[m_, 0, 0]; g = g or GOAL[m_, u['b'], 0]
            o.append(r'\OrL{%s}{%s}{%s}{o%d}{%s}' % ('h' if k == 'h' else 'l', N(n), r'\AtKey{o%d}' % n + mark, g, D.arabic(clean(D.S(D.AR[n])), k == 'l'))); continue
        if k == 'h':
            t = clean(D.S(D.AR[n]))
            if t.strip(): v = HD.get(n) or ('sub',); o.append(r'\OrH{%d}{%s}{%s}' % ({'treatise': 26, 'chapter': 16, 'section': 10}.get(v[0], 6), N(n) if not u.get('front') or 1 else '', r'\AtKey{o%d}' % n + D.arabic(t)))
            nx = U[i_ + 1] if i_ + 1 < len(U) else None
            if t.strip() and nx and nx['kind'] == 't' and nx['n'] in GR and T.worded(GR[nx['n']]) and T.turned_ar(GR[nx['n']]): HOLD[nx['n']] = o.pop()      # its title goes with the table to the turned page
        elif k in 'pl':
            P = split_ar(n) if k == 'p' else [clean(D.S(D.AR[n]))]; AP = by_paragraph(n, len(P))
            for j, x in enumerate(P):
                K = AP.get(j, []); near = len(K) == 1 and F.W(K[0], 'ar') <= 84
                if near: o.append(side(K[0], 'ar'))
                o.append(r'\OrP{%s}{%s}{%s}' % ((r'\AtKey{o%d}' % n + mark) if j == 0 else '', N(n) if j == 0 else '', D.arabic(clean(x), True)))
                if K and not near: o += figrow(K, 'ar')
        elif k == 't' and n in GR:
            g = GR[n]
            if T.worded(g): o.append(T.arabic(g, HOLD.get(n, '')))
            else: o.append(r'\TabGo{\hyperlink{b%d}{\color{Sea}\SA{الجدول مع الترجمة، ص~\AN{\PageFor{b%d}}}}}' % (n, n))
    return glue(o) + [r'\SdClear\SdLeftfalse']


def notes():
    o = []; cur = None
    for n in sorted(TALK):
        u = D.U[n]
        if ONLY and u['m'] not in ONLY: continue
        if (u['m'], u['b']) != cur: cur = (u['m'], u['b']); t = next((c for c in CH if c[0] == 'c%d-%d' % cur), None); o.append(r'\Nh{%s}' % ((r'\Go{%s}{' % t[0] if t else '{') + 'Treatise %d' % cur[0] + (', chapter %d' % cur[1] if cur[1] else '') + '}' + (r'\enspace\normalfont ' + tex(t[3]) if t else '')))
        for x in TALK[n]:
            r = x[2]; body = tn(r[4])
            if r[1] == 'formula':
                f = r[3].strip(); f = f if f.startswith('\\(') else '\\(' + f + '\\)'; f = re.sub(r'\\\((.+?)\\\)', lambda m: '$' + m[1].rstrip(' .,;') + '$', f, flags=re.S).rstrip(' .'); big = 'cases' in f or 'dfrac' in f or len(re.sub(r'\\[A-Za-z]+|[{}$ ]', '', f)) > 74
                body = tn(r[4]).rstrip(' .') + ((r':\WideF{%s.}' % f) if big else ': ' + re.sub(r'\\(q?quad)', r'$\\hskip 1.1em plus .3em $', f) + '.')
            else: body = (r'{\bfseries\color{Ink}%s}\hskip .5em\relax ' % tex(r[3]) if r[3] else '') + body
            o.append(r'\Nq{%d}{%s%d}{%d}{%s}' % (NUM[id(x)], 'b' if n in GR else 'e', n, n, body))
    return o
def short(s):      # M: the manuscript of 1108 with its leaf; H: the print of Hyderabad
    s = re.sub(r'[Tt]he manuscript of 1108 \(f\. (\d+[rv])\)', r'M\\,\1', s); s = re.sub(r'[Tt]he manuscript of 1108', 'M', s); s = re.sub(r'\b[Tt]he print\b', 'H', s)      # B: the copy of 1167, O: the copy of 1082
    s = re.sub(r'[Tt]he copies of 1167 and 1082', 'B and O', s); s = re.sub(r'[Tt]he copy of 1167|[Tt]hat of 1167', 'B', s); return re.sub(r'[Tt]he copy of 1082|[Tt]hat of 1082', 'O', s)
def readings():
    o = []; cur = None
    for r in READ:
        n = int(r[0][1:]); u = D.U[n]
        if ONLY and u['m'] not in ONLY and not u.get('front'): continue
        if (u['m'], u['b']) != cur: cur = (u['m'], u['b']); o.append(r'\Nh{%s}' % ('Treatise %d' % cur[0] + (', chapter %d' % cur[1] if cur[1] else '') if cur[0] else 'The beginning'))
        o.append(r'\Rdn{o%d}{%d}{%s}{%s}' % (n, n, SA(clean(r[2])) if re.search('[\u0621-\u064A]', r[2]) else tex(r[2]), short(tn(r[4]))))
    return o


FT = D.J(D.B / 'ms6840/claude/tables/final_tables.json')
def table_title(g):
    """the title that stands before a table"""
    i = next(i for i, u in enumerate(D.UNITS) if u['n'] == g['n'])
    for u in reversed(D.UNITS[max(0, i - 6):i]):
        v = HD.get(u['n'])
        if u['kind'] == 'h' and v and v[3] and not v[3].startswith('Here '): return re.sub(r'\s*\.{3,}\s*', '', v[3]).strip(' .:…')
        if u['kind'] == 'p': break
    c = next((v[3] for n, v in HD.items() if v[0] == 'chapter' and v[1] == (g['m'], g['b'])), ''); return c
SMALLW = None
def low(s):      # a head inside a sentence: a small letter, unless it is a name
    global SMALLW
    if SMALLW is None: SMALLW = set(re.findall(r'(?<![A-Za-z])[a-z]+', ' '.join(D.EN.values())))
    return s[0].lower() + s[1:] if re.match('[A-Za-z]+', s) and re.match('[A-Za-z]+', s)[0].lower() in SMALLW else s
def berlin():      # what the copy of 1167 has in the tables with remarks: (table, lines, column) -> (verdict, reading)
    W = {}
    for f in sorted((D.B / 'witness').glob('s_*.tsv')):
        for l in f.read_text(encoding='utf-8').split('\n'):
            r = [x.strip() for x in l.rstrip('\r').split('\t')]
            if len(r) > 6: W[r[0], re.split('[-–]', r[1])[0], r[2]] = (r[5][:1], r[4], r[7] if len(r) > 7 else '')
    return W
def other(s):      # the number that the copy of 1167 alone has
    m = re.search(r'\(([\d;,]+)', s) or re.search(r'= (\d+ s [\d;]+)', s) or re.search(r'= (\d+)', s); return ' The copy of 1167 has %s.' % m[1].rstrip(';,').replace(' s ', '\u00a0s ') if m else ''
def table_notes():
    """what is to be said about single numbers of the tables: the table, the line, the column, the note"""
    o = []; BL = berlin()
    for g in T.groups().values():
        if ONLY and g['m'] not in ONLY: continue
        TT = g['T'] + ([T.TB[1705]] if g['n'] == 1704 else []); head = (g.get('head_from') or {}).get('heads_en') or []; L = []
        for t in TT:
            h = t.get('heads_en') or []; r_ = T.caps(h)[1] if h else []; head = r_ or head; Oh, R, C = T.origin(head)
            for a, b, c, x in FT['P%04d' % t['n']]['remarks']:
                a, b, c = int(a), int(b), int(c) - 1; rows = t['rows_en']; first = lambda i: next((rows[k][0] for k in range(min(i, len(rows)) - 1, -1, -1) if rows[k][0] not in ('', T.DT)), ''); star = 2105 <= t['n'] <= 2220
                f, l = first(a), first(b); w = [] if not head else list(dict.fromkeys(head[Oh[r, c][0]][Oh[r, c][1]] for r in range(R) if (r, c) in Oh and Oh[r, c][1] < len(head[Oh[r, c][0]]))); w = [y for y in w if y not in ('', T.DT) and not re.fullmatch('[\\d ;.,]+', y)]; w = [y for y in w if y not in T.UNIT] or w[-1:]
                num = re.fullmatch(r'\d+', f); where = ('star ' + f if star else 'at ' + f if num else f) if f else 'line %d' % a
                if l != f: where = ('stars %s to %s' % (f, l) if star else 'at %s to %s' % (f, l) if num else '%s to %s' % (f, l))
                if t['n'] == 599: where = 'column ' + str(TT[0]['heads_en'][0][c]); w = []      # the Christian fast: the columns have numbers
                if t['n'] == 1040 and a == 9: where = 'at 9 to 30'; x = x.replace(' from here to row 13 of the next page', '')
                v = BL.get(('P%04d' % t['n'], str(a), str(c + 1))); x += {'A': ' The copy of 1167 has it right.', 'N': other(v[1]) if v else ''}.get(v[0] if v else '', '')
                L.append((where + (', ' + low(w[0]) if w and c else ''), x, t['n']))
        if L:
            s = table_title(g); o.append(r'\Nh{\Go{b%d}{%s}\enspace\normalfont\color{Dim}\fontsize{9.2}{12.4}\selectfont %d}' % (g['n'], tex(s), g['n']))
            for w, x, n in L: o.append(r'\Rdt{%s}{%s}' % (tex(w), tn(re.sub(r'(\d)\u00a0s ', '\\1 signs ', x).replace('Bootes', 'Boötes'))))
    return o
def drawing_notes():
    """in what the drawings of this book differ from those of the print"""
    o = []; m = None
    for k in F.ORDER:
        c = (F.G[k].get('change') or '').strip(); u = D.U.get(F.G[k]['unit']) or next(D.U[n] for n in sorted(D.U) if n > F.G[k]['unit'])
        if not c or ONLY and u['m'] not in ONLY: continue
        for a, b in (("aren't", 'are not'), ("isn't", 'is not'), ("doesn't", 'does not'), ("moon's", 'moon’s'), ("other's", 'other’s')): c = c.replace(a, b)
        c = re.sub(r'(?<![A-Za-z])([A-Z]{1,5})(?![A-Za-z])', r'[\1]', c); c = re.sub(r"\[(MS)\]", r'\1', c); c = c[0].upper() + c[1:]
        if u['m'] != m: m = u['m']; o.append(r'\Nh{Treatise %d}' % m)
        p = next((n for n, L in PLACE.items() for j, kk, _ in L if kk == k), None); o.append(r'\Rdt{\hyperlink{e%d}{\color{Ink}Figure %d}}{%s}' % (p, F.NUM[k], tn(c + ('' if c.endswith('.') else '.'))))
    return o


def contents():
    o = []
    for key, a, k, t in CH:
        if a == 'T': o.append(r'\CoT{%s}{Treatise %s}{%s}' % (key, k, tex(t)))
        elif a == 'C': o.append(r'\CoC{%s}{%s}{%s}' % (key, k, tex(t)))
    return o
flat = lambda v: (' '.join(v) if isinstance(v, list) else v or '').split()
def more():      # changes of the Arabic from the whole readings beside the copies of 1082 and 1167
    sys.path.insert(0, str(D.T / 'last')); import last_decisions as L, copy_1167 as C; return len(L.ARABIC) + len(C.ARABIC)
WC = D.J(D.B / 'witness/whole/count.json'); PRINT = {u['n']: u.get('ar') for u in D.J(D.T / 'units.json') if 'n' in u}; FIRST = D.J(D.T / 'first.json'); LOOKED = sum(1 for f in (D.B / 'witness').glob('q_*.txt') for l in f.read_text(encoding='utf-8').split('\n') if l.startswith('### '))
def write():
    en = glue(english()); pre = X.preface(tex, {c[0] for c in CH}); assert ONLY or not any(x.endswith('{preface}') and x.startswith('\\Ow') for x in pre); en = pre + en; w = lambda n, L: (OUT / n).write_text('\n'.join(L) + '\n', encoding='utf-8', newline='\n')
    w('body.tex', en); w('notes.tex', notes()); w('words.tex', X.words(tex, SA)); w('contents.tex', contents()); w('front.tex', X.front(tex, SA, CH, ENONLY)); w('back.tex', X.back(tex, SA, ENONLY, CHANGED='{:,}'.format(sum(1 for n in D.AR if flat(D.AR[n]) != flat(PRINT.get(n)))), LOOKED='{:,}'.format(LOOKED), MORE=str(more()), HIDDEN=str(WC['hidden']), LOST={5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine', 10: 'Ten'}.get(WC['lost'], str(WC['lost'])), ENGLISH='{:,}'.format(sum(FIRST.get(str(n)) != D.EN[n] for n in D.EN)))); w('readings.tex', readings()) if not ENONLY else w('readings.tex', [])
    w('original.tex', original() if not ENONLY else [])
    w('readintro.tex', [r'\Full{%s}' % tex(X.READ_INTRO)]); w('tablenotes.tex', table_notes() if not ENONLY else []); w('drawingnotes.tex', drawing_notes() if not ENONLY else [])
    ch = [('about', 'About this book'), ('contents', 'Contents'), ('preface', 'The author’s preface')] + [(k, ('Treatise %s' % v if a == 'T' else None)) for k, a, v, t in CH if a == 'T'] + [(k, 'Treatise %s, chapter %s' % (k[1:].split('-')[0], v)) for k, a, v, t in CH if a == 'C']; pos = {k: i for i, (k, *_ ) in enumerate(CH)}; mid = sorted([c for c in ch[3:]], key=lambda c: pos[c[0]])
    w('chapters.tex', [r'\AddChapter{%s}{%s}{}' % c for c in ch[:3] + mid + X.TAIL(ENONLY)])
    (OUT / 'figures.tex').write_text(re.sub(r'(?m)^\\newcommand\{\\Bir(?:S|D|F|En)\}.*\n', lambda m: '' if 'BD}' not in m[0] else m[0][m[0].index(r'\newcommand{\BD}'):], FIGHEAD).replace(r'\makeatother', r'''% \BirPic{KEY}{x0}{y0}{x1}{y1}{strokes}{dots}{letters}
\newcommand{\BirPic}[8]{\begin{tikzpicture}[x=1mm,y=1mm]\useasboundingbox(#2,#3)rectangle(#4,#5);\begin{scope}[line cap=round,line join=round,line width=.42pt]\draw#6;#7\end{scope}#8\end{tikzpicture}}
\makeatother'''), encoding='utf-8', newline='\n')
    for f in ('style.tex', 'page.tex', 'devasource.sty'): shutil.copyfile(D.SMALL / 'src' / f, OUT / f)
    shutil.copyfile(D.SMALL / 'src/glyphsource_ar.sty', OUT / 'glyphsource.sty'); shutil.copyfile(D.SMALL / 'preamble.tex', OUT / 'preamble.tex'); shutil.copyfile(H / 'src/canon.tex', OUT / 'canon.tex')
    (OUT / 'own.tex').write_text('\n'.join(l for l in (D.SMALL / 'own.tex').read_text(encoding='utf-8').split('\n') if not l.startswith(('% two small figures side by side', '\\newcommand{\\FigOne}', '\\newcommand{\\FigPair}'))) + small.AR_OWN + '\n\\input{canon}\n', encoding='utf-8', newline='\n')
    (OUT / 'canon-of-masud.tex').write_text((H / 'src/main.tex').read_text(encoding='utf-8').replace('@ORIGINAL@', '' if ENONLY else X.ORIGINAL).replace('@READINGS@', '' if ENONLY else X.READINGS.replace('@TABLES@', tex(X.P.TABLES_INTRO)).replace('@DRAWINGS@', tex(X.P.DRAWINGS_INTRO))), encoding='utf-8', newline='\n')
    files = [f for f in OUT.glob('*.tex') if f.name not in ('sa-glyphs.tex', 'chars.tex', 'figures.tex')]; txt = ''.join(f.read_text(encoding='utf-8') for f in files); have = set(re.findall('[^\x00-\x7f]', txt)); scr = re.compile('[' + ''.join(small.SCRIPT.values()) + ']')
    left = sorted(c for c in have if c not in rc.C and c not in rc.SPACES and not scr.match(c) and c not in '“”‘’—–áéíóúàèìòùäëïöüçâêîôûñÑÁÉÍÓÚÄÖÜßæœ§¶'); print('letters without a form:', ' '.join('%s U+%04X' % (c, ord(c)) for c in left))
    (OUT / 'chars.tex').write_text('\n'.join(r'\newunicodechar{%s}{\Uni{%04X}{%s}}' % (c, ord(c), rc.C[c]) for c in rc.C if c in have) + '\n' + '\n'.join(r'\newunicodechar{%s}{%s}' % (c, x) for c, x in rc.SPACES.items() if c in have) + '\n', encoding='utf-8', newline='\n')
    small.ar_glyphs(files + [OUT / 'figures.tex'], OUT); g = OUT / 'sa-glyphs.tex'; s = g.read_text(encoding='utf-8'); s = re.sub(r'\\GA\{([0-9A-F]+)\}\{(-?[\d.]+)\}\{\1\}\{\[<([0-9A-F]+)>\]TJ\}', r'\\GB{\1}{\2}{\3}', s); g.write_text(s, encoding='utf-8', newline='\n')      # words whose text is their own code, in a shorter form
    s = (D.SMALL / 'src/glyphsource_ar.sty').read_text(encoding='utf-8'); a = '\n% \\GL{..}: letters'; assert s.count(a) == 1; (OUT / 'glyphsource.sty').write_text(s.replace(a, '\n% \\GB{codes}{width}{glyphs}: the same in short, for a word whose text is its codes\n\\newcommand\\GB[3]{\\expandafter\\gdef\\csname GS@a@\\GS@name @#1\\endcsname{{#2}{\\GS@word}{\\GS@t{#3}}}}\n\\newcommand\\GS@t[1]{[<#1>]TJ}' + a), encoding='utf-8', newline='\n')
    print('passages', sum(1 for x in en if x.startswith(r'\Pr{')), 'notes', len(NUM), 'readings', len(READ), 'drawings', len(F.ORDER), 'tables', len(GR), '| kB:', {f.name: f.stat().st_size // 1024 for f in sorted(OUT.glob('*.tex')) if f.stat().st_size > 60000})
if __name__ == '__main__': write()
