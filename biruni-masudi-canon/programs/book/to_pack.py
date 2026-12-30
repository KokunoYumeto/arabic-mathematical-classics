# -*- coding: utf-8 -*-
"""The finished book of the Canon as a work of the builder of the short books: writes ../../small/biruni/ (data files, tex, build), which pack.py biruni repo hexagon then packs.
  python -B -X utf8 to_pack.py      after run.py tex (and tex_en)      Claude Opus 5.6 at effort max, 30 December 2026"""
import json, re, shutil, sys; from pathlib import Path
H = Path(__file__).resolve().parent; W = H.parents[1] / 'small/biruni'; X = W / 'data'; X.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(H)); sys.argv = ['make_book.py']; import make_book as M; D = M.D; import glossary as G
row = lambda r: '\t'.join(re.sub(r'\s+', ' ', str(x)).strip() for x in r)
def wr(p, head, rows): p.write_text('\n'.join(row(r) for r in ([head] if head else []) + rows) + '\n', encoding='utf-8', newline='\n'); print('  %-28s %6d' % (p.name, len(rows)))
js = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
KIND = {'h': 'heading', 'p': 'text', 'l': 'list of chapters', 't': 'table', 'f': 'figure'}
def en(n):
    v = D.EN.get(n, ''); return re.sub(r'\s*¶(?:\{[^{}]*\})?\s*', ' ¶ ', v).strip() if D.U[n]['kind'] != 'f' else ''
P = [[u['n'], 'preface' if u.get('front') else 'treatise %d' % u['m'], '' if u.get('front') or not u['b'] else u['b'], int(u['page'][1:]), KIND[u['kind']], '' if u['kind'] in 'tf' else D.AR[u['n']], en(u['n'])] for u in D.UNITS]
wr(X / 'passages.tsv', None, P)
N = [[n, x[2][3], M.tnp(x[2][4]) if hasattr(M, 'tnp') else x[2][4], x[2][1]] for n in sorted(M.TALK) for x in M.TALK[n]]
M.CH.clear(); M.english()
link = lambda t: re.sub(r'\bP0*(\d+)', r'passage \1', t)
wr(W / 'notes.tsv', None, [[a, b if k != 'formula' else '', link(c) + (' ' + b if k == 'formula' else '')] for a, b, c, k in N])
wr(W / 'readings.tsv', None, [[int(r[0][1:]), r[2], link(r[4])] for r in M.READ])
wr(W / 'glossary.tsv', None, [list(r[:5]) for r in G.terms()])
wr(W / 'sections.tsv', None, [[k, {'T': 'treatise', 'C': 'chapter', 'S': 'section'}[a], v, t] for k, a, v, t in M.CH if a in 'TCS'])
his = [l.split(' | ') for l in (H / 'his_words.txt').read_text(encoding='utf-8').split('\n') if ' | ' in l and not l.startswith('#')]
wr(X / 'his-own-words.tsv', None, [[r[3], r[0], r[1], r[2], r[4], r[5]] for r in his if len(r) > 5])
T = json.loads((D.B / 'ms6840/claude/tables/final_tables_en.json').read_text(encoding='utf-8')); A = json.loads((D.B / 'ms6840/claude/tables/final_tables.json').read_text(encoding='utf-8'))
js(X / 'tables.json', {str(int(k[1:])): dict(page_of_the_print=int(t['page'][1:]), treatise=t['m'], chapter=t['b'], title=t.get('title', ''), heads=t['heads'], heads_english=t['heads_en'], rows=t['rows'], rows_english=t['rows_en'], remarks=[[int(a), int(b), int(c), link(x)] for a, b, c, x in A[k]['remarks']], red=A[k].get('red', [])) for k, t in T.items()})
V = [l.split('\t') for l in (D.B / 'ms6840/claude/tables/variants.tsv').read_text(encoding='utf-8').split('\n')[1:] if l.strip()]; wr(X / 'table-readings.tsv', None, [[int(v[0][1:])] + v[1:] for v in V])
F = json.loads((D.B / 'fig/drawn.json').read_text(encoding='utf-8')); keep = ('unit', 'page', 'change', 'strokes', 'points', 'labels', 'words')
js(X / 'drawings.json', {k: {x: (link(v[x]) if x == 'change' else v[x]) for x in v if x not in ('bad', 'z', 'key', 'turned')} for k, v in F.items()})
B = W / 'build'; B.mkdir(exist_ok=True); shutil.copy2(H / 'tex/canon-of-masud.pdf', B / 'biruni.pdf')
if (H / 'tex_en/canon-of-masud.pdf').exists(): shutil.copy2(H / 'tex_en/canon-of-masud.pdf', B / 'biruni-en.pdf')
t = W / 'tex'; shutil.rmtree(t, ignore_errors=True); t.mkdir()
for f in (H / 'tex').iterdir():
    if f.suffix in ('.tex', '.sty') and f.name != 'canon-of-masud.tex': shutil.copy2(f, t / f.name)
shutil.copy2(H / 'tex/canon-of-masud.tex', t / 'biruni.tex'); print('source', sum(f.stat().st_size for f in t.iterdir()), 'bytes', len(list(t.iterdir())), 'files; pdf', (B / 'biruni.pdf').stat().st_size)
