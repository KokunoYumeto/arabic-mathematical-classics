# where lines are too wide: python -B -X utf8 wide.py [tex] [points]      Claude Opus 5.6 at effort max, 30 December 2026
import re, collections, sys; from pathlib import Path
T = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else 'tex'); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 3
L = (T / 'canon-of-masud.log').read_text(encoding='utf-8', errors='replace'); B = {f.stem: f.read_text(encoding='utf-8').split('\n') for f in T.glob('*.tex') if f.stat().st_size > 3000}
pos = [(m.start(), m[1]) for m in re.finditer(r'\((?:\./)?([\w-]+)\.tex', L)]; C = collections.Counter(); ex = collections.defaultdict(list)
for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\) (in paragraph|detected|in alignment|has occurred)[^\n]*?(\d+)(?:--(\d+))?', L):
    w = float(m[1])
    if w < lim: continue
    f = next((x for p, x in reversed(pos) if p <= m.start() and x in B), None); a = int(m[3]); t = B[f][a - 1] if f and a <= len(B[f]) else ''; c = re.match(r'\\(\w+)', t); k = (f, m[2], c[1] if c else t[:14]); C[k] += 1; ex[k].append((w, a, t))
for k, n in C.most_common(24):
    print(n, k)
    for x in sorted(ex[k], reverse=True)[:3]: print('      ', x[0], x[1], x[2][:200])
