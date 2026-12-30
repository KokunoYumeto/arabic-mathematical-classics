# -*- coding: utf-8 -*-
"""Tests the drawings of the Canon against the text: letters, lines that the text names, words, places not reached.   python -B -X utf8 biruni/fig/check.py [PAGE or KEY ...]
Prints only what has to be looked at. Not every line is a mistake: two letters in the text can also name an angle's arm that is not drawn, a ratio, or an arc of another circle.   Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, json, re, sys; from pathlib import Path
H = Path(__file__).resolve().parent; F = {k: v for x in sorted((H / 'out').glob('P*.json')) for k, v in json.load(open(x, encoding='utf-8')).items()}; T = json.load(open(H / 'text.json', encoding='utf-8')); want = sys.argv[1:]
norm = lambda x: re.sub('[أإآ]', 'ا', x).replace('ي', 'ى').replace('ّ', '')
W = dict((norm(l.split('\t')[0]), l.split('\t')[1]) for l in (H / 'words.tsv').read_text(encoding='utf-8').split('\n') if '\t' in l); G = collections.defaultdict(list)
for k, f in F.items(): G[str(f['unit'])].append(k)
n = 0
for u, t in T.items():
    if want and not any(t['page'] == w.split('.')[0] or w in G[u] for w in want): continue
    boxes = len(json.load(open(H / 'trace' / (t['page'] + '.json')))); same = sum(1 for v in T.values() if v['page'] == t['page'])
    if not G[u]: print(t['page'], 'unit', u, 'NO DRAWING'); n += 1; continue
    if same == 1 and len(G[u]) != boxes: print(t['page'], 'unit', u, len(G[u]), 'drawings defined,', boxes, 'traced'); n += 1
    L = {c for k in G[u] for c in F[k]['pts'] if c.isupper()} | {c for k in G[u] for c in F[k].get('label', {}).values()}; S = set(t['letters']); N = {c for x in t['names'] for c in re.findall("[A-Z]'?", x)}
    out = []
    if S - L: out.append('letters read in the print but not in the drawing: ' + ' '.join(sorted(S - L)))
    if L - S: out.append('letters of the drawing that the first reading does not have: ' + ' '.join(sorted(L - S)))
    if N - L: out.append('letters of the text that the drawing does not have: ' + ' '.join('%s (%s)' % (c, ', '.join('%s×%d' % x for x in list(t['names'].items()) if c in x[0])[:60]) for c in sorted(N - L)))
    if L - N: out.append('letters that the text never uses: ' + ' '.join(sorted(L - N)))
    for x, c in t['names'].items():
        if len(x) != 2: continue
        K = [k for k in G[u] if x[0] in F[k]['pts'] and x[1] in F[k]['pts']]
        if K and not any(x[0] in s['name'] and x[1] in s['name'] for k in K for s in F[k]['strokes']): out.append('%s×%d: no line or arc through both (%s)' % (x, c, ' '.join(K)))
    for k in G[u]:
        f = F[k]
        if f['moved'] > 12: out.append('%s: a point was moved by %s pixels' % (k, f['moved']))
        for w in f['words']:
            if norm(w['ar']) not in W: out.append('%s: word not in words.tsv: %s = %s' % (k, w['ar'], w['en']))
            elif W[norm(w['ar'])] != w['en']: out.append('%s: %s is "%s" in words.tsv, here "%s"' % (k, w['ar'], W[norm(w['ar'])], w['en']))
    if out: n += 1; print('%s unit %s %s' % (t['page'], u, ' '.join(G[u]))); [print('   ', x) for x in out]
print(n, 'units to look at')
