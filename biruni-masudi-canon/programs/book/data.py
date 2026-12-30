# -*- coding: utf-8 -*-
"""What the book of the Canon is made of: passages, headings, figures, notes; and how words become LaTeX.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, importlib.util as iu, json, re; from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parent; T = B / 'tr'; SMALL = B.parent / 'small'
def load(name, path): s = iu.spec_from_file_location(name, str(path)); m = iu.module_from_spec(s); s.loader.exec_module(m); return m
small = load('small', SMALL / 'small.py'); rc = small.rc; J = lambda p: json.loads(Path(p).read_text(encoding='utf-8')); S = lambda v: v if isinstance(v, str) else ' '.join(map(str, v))
for c, g in zip('κλοςύυρπσφψωΔ', ('kappa', 'lambda', 'mathrm{o}', 'varsigma', 'acute{\\upsilon}', 'upsilon', 'rho', 'pi', 'sigma', 'varphi', 'psi', 'omega', 'Delta')): rc.C.setdefault(c, r'\ensuremath{\%s}' % g if not g.startswith('mathrm') else r'\ensuremath{\mathrm{o}}')
for c, x in (('′', r'\ensuremath{{}^{\prime}}'), ('″', r'\ensuremath{{}^{\prime\prime}}'), ('°', r'\textdegree{}'), ('×', r'\ensuremath{\times}'), ('÷', r'\ensuremath{\div}')): rc.C.setdefault(c, x)
UNITS = J(T / 'units.json'); EN = {int(k): S(v) for k, v in J(T / 'final.json').items()}; AR = {int(k): S(v) for k, v in J(T / 'arabic.json').items()}; U = {u['n']: u for u in UNITS}
LAT = 'ABGDEWZHTYKLMNSOFCQRXUVJPI'; ARL = 'ابجدهوزحطىكلمنسعفصقرشتثخذض'; TO_AR = dict(zip(LAT, ARL))
def paras(n):
    """the English of a passage in its paragraphs"""
    return [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'¶(?:\{[^{}]*\})?', EN[n]) if x.strip()]


def tex(s):
    """English -> LaTeX: [AB] names of points in italics, <1;30> numbers in sixtieths, fractions, words of the original"""
    K = []
    def keep(x): K.append(x); return chr(0xE000 + len(K) - 1)
    if len(re.findall(r'\[[A-Z]{1,8}\]|⟨[^⟩]*⟩', s)) > 700: raise ValueError('too long')
    s = re.sub(r'\[([A-Z]{1,8})\]', lambda m: keep(r'\Lt{%s}' % m[1]), s); s = re.sub(r'⟨([^⟨⟩]*)⟩', lambda m: keep(r'\mbox{%s}' % m[1]) if len(m[1]) < 26 else m[1].replace(',', ',​'), s)
    s = small.tx(s, 'ar'); return re.sub('[\ue000-\uefff]', lambda m: K[ord(m[0]) - 0xE000], s).replace('​', r'\allowbreak{}')
ONE = 'ابجدهوزحطىكلمنسعفصقرشتثخذضظغ'
def points(s):
    """the letters of points, lines, and arcs in the Arabic: the print sets them between a colon and a comma; here they stand together, for a stroke over them"""
    s = re.sub(r'\s+', ' ', s); g = r'[%s](?: [%s])*' % (ONE, ONE); edge = '\u0621-\u064A\u064B-\u0652\u0640'
    def one(m):
        L = m[2].split(' '); pre = ''
        if len(L) == 1 and L[0] in 'وفبلك' and re.match(r' ?:', m.string[m.end(2):]): return m[0]      # and, so, with, for, as: a word, not a point
        return m[1] + '\uE8F0' + '\u00a0'.join(L) + '\uE8F1'
    s = re.sub(r'(^|[^%s])(%s)(?![%s])' % (edge, g, edge), one, s)
    s = re.sub(r'(?<![%s])([وفبلك]) ?: ?(?=\uE8F0)' % edge, '\\1\u00a0', s); s = re.sub(r' ?: ?(?=\uE8F0)', ' ', s); s = re.sub(r'\uE8F1 ?،(?! ?\uE8F0)', '\uE8F1', s); return re.sub(r'\s+([،؛.])', r'\1', s)
def arabic(s, pts=False):
    """Arabic -> what stands inside \\SA{}: figures and Latin letters stay left to right, brackets are turned round, letters of points take the place of [AB]"""
    s = re.sub(r'\[([A-Z]{1,8})\]', lambda m: '\uE8F0' + '\u00a0'.join(TO_AR[c] for c in m[1]) + '\uE8F1', s); s = points(s) if pts else s; s = s.replace('-]', ']').replace('-)', ')')
    s = re.sub(r'،\s*(?=[.،])', '', s); s = re.sub(r':\s*،\s*', ': ', s); s = re.sub(r':\s+-\s+(?=[\u0621-\u064a])', ': ', s); s = re.sub(r'\s*!(?=\s*$)', '.', s).replace('!', '')      # doubled points of the print, and its exclamation marks
    s = small.esc(s.translate(str.maketrans('[]()⟨⟩«»﴿﴾', '][)(⟩⟨»«»«')).replace('⟨', '').replace('⟩', '')); s = re.sub(r'([A-Za-z0-9][A-Za-z0-9 .,;:/*^+=_-]*[A-Za-z0-9]|[A-Za-z0-9])', r'\\InL{\1}', s)
    s = re.sub(r'[٠-٩]+', lambda m: r'\AN{%s}' % ''.join(str('٠١٢٣٤٥٦٧٨٩'.index(c)) for c in m[0]), s); return s.replace('\uE8F0', r'\Lz{').replace('\uE8F1', '}').replace('\u00a0', '~')
SA = lambda s: r'\SA{%s}' % arabic(s)


# ---- headings
TREAT = {1: 'The sky, its circles, and the times', 2: 'The calendars of the nations', 3: 'Chords, sines, and shadows', 4: 'The turning sphere', 5: 'Places on the earth, and its size', 6: 'The sun', 7: 'The moon', 8: 'Conjunctions, eclipses, and the crescent', 9: 'The fixed stars', 10: 'The five planets', 11: 'What the astrologers calculate'}
def heads():
    """n -> (kind, key, number, title): treatise, chapter, section, part (a chapter and its first section in one line), sub, close"""
    out = {}
    for u in UNITS:
        if u['kind'] != 'h' or u.get('front'): continue
        n = u['n']; t = re.sub(r'\s+', ' ', re.sub(r'¶(\{[^}]*\})? ?', '', EN.get(n, ''))).strip(); m, b, f = u['m'], u['b'], u['f']
        a = re.match(r'(?:Treatise 1 of the Canon of Masʿūd, in 11 chapters\. )?Chapter (\d+)\.\s*(.*)$', t); s = re.match(r'Section (\d+)\.\s*(.*)$', t)
        if a:
            q = re.match(r'(.*?),? ?(?:in|It has|There are) (two|three|five|2|3|5) sections\.? ?Section 1\.\s*(.*)$', a[2]) or re.match(r'(.*?)()\.? ?Section 1\.\s*(.*)$', a[2])
            out[n] = ('chapter', (m, b), a[1], (q[1] if q else a[2]).strip(' .'), (q[3].strip(' .') if q else None))
        elif s: out[n] = ('section', (m, b, int(s[1])), s[1], s[2].strip(' .'), None)
        elif not b and re.search(r'[Tt]reatise \d+', t) and not re.search(r'[Ee]nd of', t): out[n] = ('treatise', m, str(m), t, None)
        elif re.search(r'(?i)end of treatise|here ends|this completes|here i have completed|let us close|god is enough|helps cannot be defeated|in the name of god|^beginning of treatise', t): out[n] = ('close', None, '', t, None)
        else: out[n] = ('sub', None, '', t.strip(), None)
    return out


HEADS = heads()
if __name__ == '__main__':
    c = collections.Counter(v[0] for v in HEADS.values()); print(c)
    for n, v in HEADS.items():
        if v[0] in ('treatise', 'close') or v[0] == 'chapter' and (not v[3] or v[4] is not None and not v[4]) or v[0] == 'section' and not v[3]: print(n, v)
