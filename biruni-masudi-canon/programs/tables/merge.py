# -*- coding: utf-8 -*-
"""merge.py: the readers gave of a long cell often only the words that differ. join(print, reading) lays the reading beside the words of the print and puts it in their place; what stands before and after stays.
Claude Opus 5.6 at effort max, 30 December 2026"""
import difflib, re
norm = lambda s: re.sub('[أإآٱ]', 'ا', re.sub('[\u064b-\u0652\u0640]', '', s)).replace('ى', 'ي').replace('ة', 'ه').strip('،.:؛')
def sim(a, b):
    a, b = norm(a), norm(b)
    if a == b: return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio() if a and b else 0
def join(P, M):
    p = P.split(); m = [x for x in M.replace('...', ' ').replace('…', ' ').split()]
    if not p or not m: return M or P
    n, k = len(p), len(m); INF = 1e9; G = .62      # semi-global: the whole reading against any stretch of the print
    D = [[INF] * (n + 1) for _ in range(k + 1)]; B = [[None] * (n + 1) for _ in range(k + 1)]
    for j in range(n + 1): D[0][j] = 0
    for i in range(1, k + 1):
        for j in range(n + 1):
            o = [(D[i - 1][j] + G, 'i')]
            if j: o += [(D[i - 1][j - 1] + 1.15 * (1 - sim(m[i - 1], p[j - 1])), 'm'), (D[i][j - 1] + G, 'd')]
            D[i][j], B[i][j] = min(o)
    j = min(range(n + 1), key=lambda j: (D[k][j], -j)); end = j; i = k
    while i > 0:
        b = B[i][j]
        if b == 'm': i -= 1; j -= 1
        elif b == 'i': i -= 1
        else: j -= 1
    return ' '.join(p[:j] + m + p[end:])
if __name__ == '__main__':
    import csv
    for r in list(csv.reader(open('decided.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]:
        if r[1].isdigit() and r[2].isdigit() and not 480 <= int(r[0][1:]) <= 485:
            a = re.sub(r'\^[0-9,]+', '', r[3]); b = r[5]
            if len(a.split()) >= 2 and not b.startswith('('):
                j = join(a, b)
                if norm(j) != norm(b): print(r[0], r[1] + ',' + r[2], '|', a, '|', b, '=>', j)
