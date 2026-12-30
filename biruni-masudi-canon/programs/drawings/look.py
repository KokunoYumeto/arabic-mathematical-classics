# -*- coding: utf-8 -*-
"""Sheets for comparing: the new drawing (red, thick lines orange) with its letters (blue) and its words (green, at the place that the definition gives) over the scan (grey).
  PY313 -B -X utf8 biruni/fig/look.py OUT.png COLS CELL KEY ...   (KEY may be a page such as P0480; ! before it leaves the scan out)      Claude Opus 5.6 at effort max, 30 December 2026"""
import json, math, sys; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent; F = {k: v for x in sorted((R / 'out').glob('P*.json')) for k, v in json.load(open(x, encoding='utf-8')).items()}; out, cols, cell = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); f1 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 17); f2 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 14); T = []
for a in sys.argv[4:]:
    bare = a.startswith('!'); a = a.lstrip('!'); T += [(k, bare) for k in F if (k == a or k.startswith(a + '.') or a.endswith('*') and k.startswith(a[:-1]))]
o = Image.new('RGB', (cols * cell, -(-len(T) // cols) * (cell + 16)), 'white'); d = ImageDraw.Draw(o); cache = {}
def bez(p):
    if len(p) == 2: return p
    r = [p[0]]
    for i in range(0, len(p) - 1, 3):
        a, b, c, e = p[i:i + 4]
        for t in range(1, 13): t /= 12; s = 1 - t; r.append([s ** 3 * a[j] + 3 * s * s * t * b[j] + 3 * s * t * t * c[j] + t ** 3 * e[j] for j in (0, 1)])
    return r
for n, (k, bare) in enumerate(T):
    f = F[k]; Q = [q for s in f['strokes'] for q in bez(s['path'])]; m = 30; x0, y0 = min(q[0] for q in Q) - m, min(q[1] for q in Q) - m; x1, y1 = max(q[0] for q in Q) + m, max(q[1] for q in Q) + m; z = min((cell - 4) / (x1 - x0), (cell - 4) / (y1 - y0)); im = cache.setdefault(f['page'], Image.open(R.parent / 'pages' / (f['page'] + '.png')).convert('L'))
    c = Image.new('L', (int(x1 - x0), int(y1 - y0)), 255) if bare else im.crop((int(x0), int(y0), int(x1), int(y1))); c = c.resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS).point(lambda v: 150 + v * 105 // 255).convert('RGB'); q = ImageDraw.Draw(c); W = lambda v: ((v[0] - x0) * z, (v[1] - y0) * z)
    for s in f['strokes']: q.line([W(v) for v in bez(s['path'])], fill=(235, 130, 0) if s['w'] else (220, 0, 0), width=3 if s['w'] else 2)
    g = [sum(v[0] for v in f['pts'].values()) / len(f['pts']), sum(v[1] for v in f['pts'].values()) / len(f['pts'])]
    for c_, v in f['pts'].items():
        u = W(v); q.ellipse((u[0] - 3, u[1] - 3, u[0] + 3, u[1] + 3), fill=(0, 0, 255))
        if c_.isupper(): a = math.atan2(v[1] - g[1], v[0] - g[0]); q.text((u[0] + 13 * math.cos(a), u[1] + 13 * math.sin(a)), c_, fill=(0, 0, 255), font=f1, anchor='mm')
    for t in f.get('words', []):
        if 'xy' in t: u = W(t['xy'])
        elif 'point' in t: u = W(f['pts'][t['point']]); u = (u[0] + 22, u[1] + 20)
        elif 'along' in t: A, B = (W(f['pts'][c]) for c in t['along']); u = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        else: u = (cell / 2, 10)
        q.text(u, t['en'].replace('/', ' '), fill=(0, 130, 0), font=f2, anchor='mm')
    x, y = (n % cols) * cell, (n // cols) * (cell + 16); o.paste(c, (x + 2, y + 16)); d.text((x + 3, y + 1), k + ' ' + str(f['unit']), fill=(0, 0, 0), font=f2); d.rectangle((x, y, x + cell - 1, y + cell + 15), outline=(180, 180, 180))
o.save(out); print(len(T), 'figures', o.size)
