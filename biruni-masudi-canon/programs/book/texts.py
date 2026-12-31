# -*- coding: utf-8 -*-
"""The pages of the Canon before and after the text, the author's own list of chapters, the word list.      Claude Opus 5.6 at effort max, 30 December 2026"""
import re, sys; import data as D, glossary as G
OV = {(2, 9, 0): 'The fast and the feasts of the Christians', (6, 6, 0): 'The sun’s mean motion, and the way Ptolemy derived it', (7, 7, 1): 'What requires a circle of the apogee for the moon, and how far its center is from the center of the world', (7, 11, 1): 'Finding the diameters of the two luminaries and of the earth’s shadow',
 (8, 14, 1): 'When the crescent can be seen', (8, 14, 2): 'The crescent’s azimuth and its horns, and how to aim the sighting tube at it', (9, 6, 0): 'Their positions relative to the sun, and their conditions', (9, 7, 0): 'The rising of the fixed stars and their disappearance',
 (10, 2, 0): 'How Ptolemy found out about the apogees and the epicycles of the two lower planets and the motions on them', (10, 2, 1): 'The apogee and its shift', (10, 2, 2): 'How far the center of the motion lies from the center of the world', (10, 2, 3): 'Finding the radius of the epicycle and correcting the anomaly on it',
 (10, 3, 0): 'How Ptolemy arrived at the same for the upper planets as for the two lower ones', (10, 3, 1): 'The way he took to these quantities', (10, 4, 0): 'What stands in the tables, and working out true places with them', (10, 5, 0): 'The wandering of the five planets', (10, 5, 1): 'How to find the turning back that befalls them, and their stations',
 (10, 6, 0): 'The distances and sizes of the planets', (10, 6, 1): 'Their distances upward from the earth', (11, 5, 0): 'Sending planets and other indicators on to one another', (11, 6, 0): 'Finding when the planets reach a given place', (11, 9, 0): 'Finding the sectors of the circle of the apogee and of the epicycle', (11, 10, 1): 'The passages', (11, 10, 2): 'Standing over'}
def own_list():
    """(treatise, chapter, section) -> English of his own list of chapters"""
    T = {}; last = None
    for n, v in D.HEADS.items():
        if v[0] == 'chapter':
            T[v[1] + (0,)] = v[3]; last = v[1] if not v[3] else None
            if v[4] is not None: T[v[1] + (1,)] = v[4]
        elif v[0] == 'section': T[v[1]] = v[3]
        elif v[0] == 'sub' and last: T[last + (0,)] = v[3]; last = None
    T.update(OV); return T


LIST = own_list(); NW = {2: 'two', 3: 'three', 5: 'five'}
def own_lines(tex, keys):
    """his list of chapters as lines of LaTeX; every line is a link to its chapter or section, with the page. keys: the anchors of the chapters"""
    to = lambda m, b=0, f=0: next(k for k in ('c%d-%d-%d' % (m, b, f), 'c%d-%d' % (m, b), 't%d' % m, 'preface') if k in keys or k == 'preface')      # preface: only in a trial with single treatises
    o = []; L = [u for u in D.UNITS if u.get('front') and u['kind'] == 'l']; secs = {}
    for u in L:
        if u['f']: secs[u['m'], u['b']] = max(secs.get((u['m'], u['b']), 0), u['f'])
    m = 0
    for u in D.UNITS:
        if not u.get('front') or u['n'] < 5: continue
        if u['kind'] == 'h':
            t = re.sub(r'\s+', ' ', D.EN[u['n']])
            if t.startswith('Chapters'): o.append(r'\OwH{\AtKey{e%d}%s}{%s}' % (u['n'], tex(t), to(int(re.search(r'\d+', t)[0]))))
            else: o.append(r'\OwE{\AtKey{e%d}%s}' % (u['n'], tex(t)))
        else:
            k = (u['m'], u['b'], u['f']); t = LIST.get(k) or LIST.get(k[:2] + (0,)); assert t, k; s = secs.get(k[:2], 0)
            o.append(r'\Ow{%s}{%d}{\AtKey{e%d}}{%s}{%s}' % ('5' if u['f'] else '0', u['f'] or u['b'], u['n'], tex(t.rstrip('.') + (', in %s sections' % NW[s] if s and not u['f'] and 'sections' not in t else '')), to(*k)))
    return [r'\begin{multicols}{2}\raggedcolumns\OwH{Chapters of Treatise 1}{t1}'] + o + [r'\end{multicols}']
def preface(tex, keys):
    AR_ = 'e' if '--en' in sys.argv else 'o'      # the English book has no Arabic to go to
    Q = [r'\Ptitle{preface}{Preface}{THE CANON OF MASʿŪD}{The author’s preface and his list of chapters}{}{}'] + [r'\Close{\AtKey{e%d}%s}' % (n, tex(D.EN[n])) for n in (1, 2)]
    for j, q in enumerate(D.paras(3)): Q.append(r'\Pr{\AtKey{e3}}{\hyperlink{%s3}{\color{Ochre}3}}{%s}' % (AR_, tex(q)) if not j else r'\Pn{}{%s}' % tex(q))
    return Q + [r'\Pr{\AtKey{e4}}{\hyperlink{%s4}{\color{Ochre}4}}{%s}' % (AR_, tex(re.sub(r' Chapters of Treatise 1$', '', re.sub(r'\s+', ' ', D.EN[4]))))] + own_lines(tex, keys)


ORIGINAL = r'''\Ptitle{original}{The Arabic text}{AFTER THE TEXT}{The Arabic text}{}{}
\input{original}'''
READINGS = r'''\Ptitle{readings}{Readings}{AFTER THE TEXT}{Readings}{}{}\input{readintro}
\begin{multicols}{2}\raggedcolumns
\input{readings}
\end{multicols}
\Ptitle{tablenotes}{The tables}{AFTER THE TEXT}{Single numbers of the tables}{}{}\Full{@TABLES@}
\begin{multicols}{2}\raggedcolumns
\input{tablenotes}
\end{multicols}
\Ptitle{drawingnotes}{The drawings}{AFTER THE TEXT}{The drawings and the print}{}{}\Full{@DRAWINGS@}
\begin{multicols}{2}\raggedcolumns
\input{drawingnotes}
\end{multicols}'''
READ_INTRO = 'The list gives every place where a word or a letter of the print was changed or is in doubt: first the words of our text, then what the copies have. H is the print of Hyderabad, M the manuscript of 1108 with the number of its leaf, O the copy of 1082, which ends with treatise 6, and B that of 1167. Slips that only O or B has are not listed here; they are in the files on GitHub. Where all are wrong, the Arabic keeps what they have, and the list says what is meant. The English gives what is meant where a slip of the pen is certain; where the slip may be al-Bīrūnī’s own, it follows the copies. In both cases a note says so.'
def TAIL(en): return [('notes', 'Notes'), ('words', 'The words')] + ([] if en else [('original', 'The Arabic text'), ('readings', 'Readings'), ('tablenotes', 'Readings: the tables'), ('drawingnotes', 'Readings: the drawings')]) + [('shows', 'What the tables show'), ('earlier', 'Who worked on the Canon before'), ('made', 'How this edition was made'), ('sources', 'Text, sources, and credits')]
def words(tex, SA):
    o = [r'\Ptitle{words}{The words}{AFTER THE TEXT}{The words}{}{}', r'\Full{%s}' % tex('Every word of astronomy has one English in this book. The list gives it, with what the word means here. After the list al-Bīrūnī explains his words himself: he likes to say where a name comes from, and we have put his explanations together, each with its place in the book.')]; g = None
    for r in G.terms():
        if r[0] != g: g = r[0]; o.append(r'\GGroup{%s}' % tex(g))
        o.append(r'\GRow{%s}{%s}{%s}{%s}' % (SA(r[1]), tex(r[2]), tex(r[3]), tex(r[4])))
    L, bad = G.his(); assert not bad, bad; g = None; o.append(r'\Ptitle{hiswords}{What he says about his words}{AFTER THE TEXT}{What he says about his words}{}{}')
    for gr, en, tl, w, n, pg, a, e in L:
        if gr != g: g = gr; o.append(r'\GGroup{%s}' % tex(g))
        o.append(r'\Hw{%s}{%s}{%s}{%s}{%s}{%d}' % (tex(en[0].upper() + en[1:] if not en.startswith(('ʿ', 'g')) else en), tex(tl), SA(w), SA(a), tex(e[0].upper() + e[1:]), n))
    o.append(r'\GGroup{%s}' % tex('Words he does not explain, from other books'))
    for e, tl, w, q, s, y, z in G.others(): o.append(r'\Hx{%s}{%s}{%s}{%s \color{Dim}(%s)}{%s \color{Dim}(%s)}' % (tex(e[0].upper() + e[1:]), tex(tl), SA(w), SA(q), SA(s), tex(y), tex(z)))
    return o


import pages as P
IN = {}      # passage of a table -> the first passage of its group, where the anchor stands (filled by make_book.py)
def tp(tex, s, **kw):
    """one of our own pages -> LaTeX: @1274 a passage as a link, [words](address), @LETTERS@"""
    K = []
    def keep(x): K.append(x); return 'QZK%dQZ' % (len(K) - 1)
    for a, b in kw.items(): s = s.replace('@%s@' % a, str(b))
    s = s.replace('@LETTERS@', ', '.join('%s %s' % (a, b) for a, b in zip('ABGDEZHTYKLMNSOFC', 'ابجدهزحطىكلمنسعفص'))); s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', lambda m: keep(r'\href{%s}{%s}' % (m[2].replace('%', r'\%').replace('#', r'\#'), tex(m[1]))), s); s = re.sub(r'@(\d+)', lambda m: '@%s%s{%s}' % ('b' if D.U[int(m[1])]['kind'] == 't' else 'e', IN.get(int(m[1]), m[1]), m[1]), s)
    return re.sub(r'QZK(\d+)QZ', lambda m: K[int(m[1])], tex(s))
def page(tex, L, **kw): return [r'\Sub{%s}' % tp(tex, q[2:], **kw) if q.startswith('# ') else r'\Lit{%s}' % tp(tex, q[2:], **kw) if q.startswith('- ') else r'\Full{%s}' % tp(tex, q, **kw) for q in L]
def front(tex, SA, CH, en):
    o = [r'\WideText\thispagestyle{empty}\AtKey{cover}\bookmark[dest=cover,level=0]{al-Biruni, The Canon of Masud}', r'\ENhead{\Series{%s}}\vskip 8mm\SAhead{\fontsize{27}{40}\selectfont\color{Ink}\SA{القانون المسعودى}}\SAhead{\fontsize{13.4}{22}\selectfont\color{Ink}\SA{ابو الريحان محمد بن احمد البيرونى}}\vskip 4mm\ENhead{\fontsize{27}{32}\selectfont\color{Ink}%s}\vskip 3pt\ENhead{\fontsize{21}{26}\selectfont\color{Ink}%s}\vskip 4pt\ENhead{\fontsize{12.4}{16.4}\selectfont\color{Ink}%s}\vskip 5mm\Rule\vskip 5mm' % ('IN ENGLISH' if en else 'ARABIC AND ENGLISH', tex('al-Bīrūnī'), tex('The Canon of Masʿūd'), tex(P.SUBTITLE)),
         r'{\ENset\fontsize{11}{15.6}\selectfont\noindent %s\par}\vfill\Rule\vskip 6pt{\ENset\sffamily\fontsize{8.6}{11.4}\selectfont\color{Ink}\noindent\textbf{Earlier work.} %s\par\vskip 5pt\noindent\textbf{Generated under the coordination of Floris Alderliefste.} %s\par}\clearpage' % (tp(tex, P.BLURB), tp(tex, P.EARLY), tp(tex, P.CREDIT))]
    o += [r'\Ptitle{about}{About this book}{BEFORE THE TEXT}{About this book}{}{}'] + page(tex, P.ABOUT) + [r'\Sub{What is in it}'] + [r'\Full{\Go{t%d}{\textbf{%d. %s.}} %s}' % (m, m, tex(D.TREAT[m]), tp(tex, s)) for m, s in P.CONTENT] + [r'\Sub{How to read it}'] + page(tex, P.READ)
    return o + [r'\Ptitle{contents}{Contents}{BEFORE THE TEXT}{Contents}{}{}']
def back(tex, SA, en=False, **kw):
    if en: P.MADE[:] = [q.replace('What the print has otherwise stands under @drawingnotes{The drawings}.', 'What the print has otherwise is listed in the edition with the Arabic text.') for q in P.MADE]
    F = lambda L: page(tex, [x for q in L for x in ([P.CREDIT] if q == '@CREDIT@' else [q])], **kw)
    return [r'\Ptitle{shows}{What the tables show}{AFTER THE TEXT}{What the tables show}{}{}'] + F(P.SHOWS) + [r'\Ptitle{earlier}{Who worked on the Canon before}{AFTER THE TEXT}{Who worked on the Canon before}{}{}'] + F(P.EARLIER) + [r'\Ptitle{made}{How this edition was made}{AFTER THE TEXT}{How this edition was made}{}{}'] + F(P.MADE) + [r'\PtitleRun{sources}{Text, sources, and credits}{AFTER THE TEXT}{Text, sources, and credits}{}{}'] + F(P.EDITION)
