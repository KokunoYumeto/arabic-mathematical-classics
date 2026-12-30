# -*- coding: utf-8 -*-
"""The figures of the Canon in parts for the readers -> fig/parts/part_NN.md: for each drawing its strokes, the first reading of its letters and words, the names in the text, the English text.
  python -B -X utf8 biruni/fig/batch.py N        Claude Opus 5.6 at effort max, 30 December 2026"""
import json, re, sys; from pathlib import Path
H = Path(__file__).resolve().parent; T = json.load(open(H / 'text.json', encoding='utf-8')); EN = json.load(open(H.parent / 'tr/final.json', encoding='utf-8')); D = []; seen = {}
for u, t in T.items():
    B = json.load(open(H / 'trace' / (t['page'] + '.json'))); same = [v for v in T if T[v]['page'] == t['page']]
    for i in ([same.index(u)] if len(same) > 1 else range(len(B))): D.append((t['page'], i + 1, u, B[i], len(B) if len(same) == 1 else 1))
n = int(sys.argv[1]); (H / 'parts').mkdir(exist_ok=True); size = len(D) / n; P = [[] for _ in range(n)]
for k, d in enumerate(D):
    p = min(n - 1, int(k / size))
    if p and P[p - 1] and P[p - 1][-1][2] == d[2]: p -= 1                  # the drawings of one figure stay together
    P[p].append(d)
for p, L in enumerate(P, 1):
    o = ['# Part %02d: %d drawings, %s to %s' % (p, len(L), L[0][0], L[-1][0]), '', 'Write the definitions into `biruni/fig/defs/part_%02d.txt`.' % p, '']; last = None
    for pg, i, u, b, m in L:
        t = T[u]
        if u != last:
            o += ['## %s, unit %s%s' % (pg, u, ', printed number %s' % t['number'] if t['number'] != '-' else ''), '', 'First description: ' + t['what'], '', 'First reading of letters and words (from left to right, top to bottom; it can be wrong): ' + t['said'], '', 'Letters in Latin: ' + ' '.join(t['letters']), '', 'Manuscript of 1108, PDF page: ' + ' or '.join(map(str, t['ms'])), '', 'Names in the text: ' + (', '.join('%s×%d' % x if x[1] > 1 else x[0] for x in t['names'].items()) or 'none'), '']
        o += ['**%s.%d**%s strokes (l line, a arc, c circle, then the nodes along it): ' % (pg, i, ' (drawing %d of %d)' % (i, m) if m > 1 else '') + ' '.join('s%d%s:%s' % (j, s['k'][0], '-'.join(map(str, s['on']))) for j, s in enumerate(b['strokes'])), '']
        if u != last:
            x = [(q, re.sub(r'¶\{[^}]*\} ?', '', EN.get(str(q), ''))) for q in t['passages']]; x = [y for y in x if '[' in y[1]]
            o += ['The text (English):', ''] + ['> %s: %s' % (q, y.replace('\n', ' ')) for q, y in x[:7]] + ['']
        last = u
    (H / 'parts' / ('part_%02d.md' % p)).write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
print(len(D), 'drawings;', ', '.join('%d: %d drawings, %s to %s, %d kB' % (p, len(L), L[0][0], L[-1][0], (H / 'parts' / ('part_%02d.md' % p)).stat().st_size // 1024) for p, L in enumerate(P, 1)))
