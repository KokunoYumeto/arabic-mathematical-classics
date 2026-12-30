# -*- coding: utf-8 -*-
"""The text that belongs to every figure of the Canon -> fig/text.json {unit: {page, number, what, letters, words, passages, names}} (names: the letter names of these passages, Arabic source and English together).
A figure's text begins where the editors' note says so (field fig in tr/units.json) and ends with the next beginning; without a note: the passages around it up to the neighbouring figures.
  python -B -X utf8 biruni/fig/text.py        Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, json, re, sys; from pathlib import Path
H = Path(__file__).resolve().parent; T = H.parent / 'tr'; sys.path[:0] = [str(T), str(H.parent / 'tables')]; import notation as N
U = json.load(open(T / 'units.json', encoding='utf-8')); EN = json.load(open(T / 'final.json', encoding='utf-8')); I = {u['n']: i for i, u in enumerate(U)}
NAME = re.compile(r"\[((?:[A-Z]'?)+)\]"); F = [i for i, u in enumerate(U) if u['kind'] == 'f']; out = {}
def num(u): c = u['ar'][0][2:].split('|')[0].strip(); return int(c) if re.fullmatch(r'[\d٠-٩]+', c) else None
start = {}                                                                 # printed number -> passage where its text begins
for i, u in enumerate(U):
    for g in u.get('fig', []): start.setdefault(g, i)
S = sorted(start.values())
for q, i in enumerate(F):
    u = U[i]; c = [x.strip() for x in u['ar'][0][2:].split('|')]; g = num(u); lo = max([F[q - 1] if q else 0] + [x for x in S if x <= i][-1:]); hi = min([F[q + 1] if q + 1 < len(F) else len(U), len(U)] + [x for x in S if x > i][:1])
    if g in start: lo = min(start[g], i)
    ps = [x for x in range(max(lo, i - 14), min(hi, i + 14)) if U[x]['kind'] == 'p' and U[x]['b'] == u['b'] or x == lo and U[x]['kind'] == 'p']
    if not any(x < i for x in ps): ps = [x for x in range(max(0, i - 3), i) if U[x]['kind'] == 'p'] + ps
    cnt = collections.Counter()
    for x in ps:
        for t in (U[x].get('src', ''), EN.get(str(U[x]['n']), '')): cnt.update(NAME.findall(re.sub(r'¶\{[^}]*\} ?', '', t)))
    w = c[2].split(); L = [N.LAT[x] for x in w if len(x) == 1 and x in N.LAT]
    out[u['n']] = dict(page=u['page'], line=u['line'], number=c[0], what=c[1], letters=L, said=c[2], passages=[U[x]['n'] for x in ps], names=dict(cnt.most_common()))
M = []                                                                     # pages of the manuscript of 1108 (PDF pages): first and last passage on each
for f in sorted((H.parent / 'ms6840/claude/full').glob('pages_*.tsv')):
    for l in f.read_text(encoding='utf-8').split('\n'):
        c = l.split('\t')
        if c[0].isdigit() and len(c) > 2 and re.match(r'P\d{4}', c[1]): b = int(c[1][1:5]); z = re.match(r'P(\d{4})', c[2]); M.append((int(c[0]), b, int(z[1]) if z else b))
for u, t in out.items(): t['ms'] = sorted(a for a, b, c in M if b <= u + 3 and c >= u - 3)
json.dump(out, open(H / 'text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(out), 'figures; without a name in the text:', [k for k, v in out.items() if not v['names']])
