# -*- coding: utf-8 -*-
"""The word list of al-Biruni's Canon for the reader: what he says about his own words (his_words.txt: first and last words; the sentences are cut out of tr/arabic.json and tr/final.json here), and the list of terms.
  python -B -X utf8 biruni/book/glossary.py [check]      Claude Opus 5.6 at effort max, 30 December 2026"""
import json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; T = R.parent / 'tr'; S = lambda v: v if isinstance(v, str) else ' '.join(map(str, v))
A = {int(k): S(v) for k, v in json.load(open(T / 'arabic.json', encoding='utf-8')).items()}
E = {int(k): re.sub(r'\s+', ' ', re.sub(r'¶(\{[^}]*\})? ?', '', S(v))) for k, v in json.load(open(T / 'final.json', encoding='utf-8')).items()}
PAGE = {u['n']: int(u['page'][1:]) for u in json.load(open(T / 'units.json', encoding='utf-8'))}
def norm(t):
    """letters without marks, one form of alif and ya, single spaces; and the place of each in t"""
    o, m = [], []
    for i, c in enumerate(t):
        if '\u064b' <= c <= '\u0652' or c in '\u0670\u0640': continue
        c = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ي': 'ى', 'ٰ': ''}.get(c, c)
        if c.isspace():
            if o and o[-1] == ' ': continue
            c = ' '
        o.append(c); m.append(i)
    return ''.join(o), m


def cut(t, spec, ar):
    a, _, b = (x.strip() for x in spec.partition('…')); x, m = norm(t) if ar else (t, list(range(len(t)))); a, b = (norm(z)[0] if ar else z for z in (a, b)); i = x.find(a)
    if i < 0: return None
    j = i + len(a) if not b else x.find(b, i + len(a) - 1) + len(b)
    if j < i + len(a): return None
    return t[m[i]:m[j - 1] + 1].strip()


def his():
    g, out, bad = '', [], []
    for l in (R / 'his_words.txt').read_text(encoding='utf-8').split('\n'):
        if l.startswith('@'): g = l[1:].strip(); continue
        if not l.strip() or l.startswith('#'): continue
        en, tl, w, n, x, y = (z.strip() for z in l.split('|')); n = int(n); p, q = cut(A[n], x, True), cut(E[n], y, False)
        if not p: bad.append('%d %s  ARABIC NOT FOUND: %s' % (n, en, x))
        if not q: bad.append('%d %s  ENGLISH NOT FOUND: %s' % (n, en, y))
        out.append((g, en, tl, w, n, PAGE[n], p, q))
    return out, bad


if __name__ == '__main__':
    L, bad = his(); print(len(L), 'words explained by himself;', len(bad), 'not found'); print('\n'.join(bad))
    for x in L:
        if x[6] and x[7] and (len(x[6]) > 520 or len(x[7]) > 620): print('long', len(x[6]), len(x[7]), x[1])


def terms():
    g, out = '', []
    for l in (R / 'terms_reader.txt').read_text(encoding='utf-8').split('\n'):
        if l.startswith('@'): g = l[1:].strip()
        elif l.strip() and not l.startswith('#'): out.append([g] + [z.strip() for z in l.split('|')])
    return out


def others(): return [[z.strip() for z in l.split('|')] for l in (R / 'other_words.txt').read_text(encoding='utf-8').split('\n') if l.strip() and not l.startswith('#')]


def write(folder):
    """glossary.tsv and quotations.tsv, as in the repositories of the other Arabic books"""
    d = Path(folder); p = lambda s: s.replace('*', ''); L, bad = his(); assert not bad, bad
    (d / 'glossary.tsv').write_text('group\tArabic\ttransliteration\tEnglish\tremark\n' + '\n'.join('\t'.join(p(x) for x in r) for r in terms()) + '\n', encoding='utf-8', newline='\n')
    a = [(p(en), p(tl), w, x, 'البيروني، القانون المسعودي، ص %d' % pg, y, 'al-Bīrūnī, al-Qānūn al-Masʿūdī, 1030, p. %d' % pg) for g, en, tl, w, n, pg, x, y in L] + [(p(e), p(tl), w, q, s, p(y), p(z)) for e, tl, w, q, s, y, z in others()]
    (d / 'quotations.tsv').write_text('English word\ttransliteration\tArabic word\tsentence\tsource\tsentence in English\tsource in English\n' + '\n'.join('\t'.join(r) for r in a) + '\n', encoding='utf-8', newline='\n')
    print(len(terms()), 'terms;', len(L), 'words in his own sentences;', len(others()), 'from other books')


if __name__ == '__main__' and 'write' in sys.argv: write(R)
