# -*- coding: utf-8 -*-
"""battani.py: the planetary tables of al-Battani (Nallino 1907, from the repository of our edition), 180 lines each, laid beside al-Biruni's: where al-Biruni took the same numbers over, they are a third witness.
Claude Opus 5.6 at effort max, 30 December 2026"""
import re, sys, collections; from pathlib import Path
B = Path('CHat translates and clean/al-battani/EN/tables_part2')
def rows(f):
    out = []
    for x in (B / f).read_text(encoding='utf-8').split('\n'):
        if '&' not in x or r'\textarabic' in x: continue
        x = re.sub(r'\\rule\{[^}]*\}\{[^}]*\}|\\hspace\{[^}]*\}|\\raisebox\{[^}]*\}\{[^{}]*(\{[^{}]*\}[^{}]*)*\}|\\makebox\[[^\]]*\](\[[a-z]\])?|\\\\(\[[^\]]*\])?|\\hline|\\(rlap|tiny|scriptsize|textbf|Dw|Mw)|[{}$*°′″]|\[r\]', ' ', x)
        c = [y.strip() for y in x.split('&')]
        if re.fullmatch(r'\d+', c[0] or ''): out.append([[int(q) for q in re.findall(r'\d+', y)] for y in c])
    return out
def num(s):
    d = re.findall(r'\d+', s); return [int(x) for x in d]
def planets():
    P = rows('planets_en.tex'); S = []; cur = []
    for r in P:
        if r[0] == [1] and cur: S.append(cur); cur = []
        cur.append(r)
    S.append(cur); return dict(zip(('saturn', 'jupiter', 'mars', 'venus', 'mercury'), S))
if __name__ == '__main__':
    import csv, statistics as st
    def col(g, c):
        return [r for r in csv.reader(open(Path(__file__).with_name('groups') / (g + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[2] == str(c)]
    f = lambda s: sum(int(x) * 60 ** (len(s.split()) - 1 - i) for i, x in enumerate(s.split())) if s else None; g_ = lambda v: '-' if v is None else '%d;%d' % (v // 60, v % 60)
    for nm, S in planets().items():
        print('##', nm, len(S), 'lines; first', S[0], 'odd rows', [(i + 1, r[:2]) for i, r in enumerate(S) if r[0] != [i + 1]][:5])
        for c, k in ((3, 2), (7, 4), (9, 5), (11, 6), (5, 3)):
            A = col('equation_' + nm, c); D = []; same = 0
            for i, r in enumerate(A, 1):
                if i > len(S) or len(S[i - 1]) <= k or not S[i - 1][k]: continue
                q = S[i - 1][k]; v = f(r[4]); b = q[0] * 60 + (q[1] if len(q) > 1 else 0)
                if v == b: same += 1
                else: D.append((i, g_(v), g_(f(r[5])), g_(f(r[6])), g_(b), v - b))
            m = st.median([abs(x[5]) for x in D]) if D else 0
            print('  column', c, 'same', same, 'different', len(D), 'usual', m, '|', ' '.join('%d: %s%s [Batt. %s]' % (x[0], x[1], '' if x[1] == x[2] == x[3] else '{%s|%s}' % (x[2], x[3]), x[4]) for x in D[:200] if c != 5 and (len(D) < 45 or abs(x[5]) > 3)))
