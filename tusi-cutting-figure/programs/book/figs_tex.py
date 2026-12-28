# -*- coding: utf-8 -*-
r"""fig/drawn.json -> src/figures.tex: each figure once, as TikZ; \LatFig{n} sets it with Latin letters, \ArFig{n} with Arabic ones.      Claude Opus 5.6 at effort max, 28 December 2026"""
import json; from pathlib import Path; from fontTools.ttLib import TTFont; from fontTools.pens.boundsPen import BoundsPen
H = Path(__file__).resolve().parent; AMIRI = str(H / 'Amiri-Regular.ttf'); LAT = dict(zip('ABGDEWZHTYKLMNSOF', 'ابجدهوزحطيكلمنسعف'))
WORDS = {690: [  # the figure with words: at which point, or between which two points of an arc (and how far along), distance to its left side, Arabic, English
 ('d', None, (0, -4), 'زاوية معلومة', 'known angle'), ('v', None, (11.5, 0), 'زاوية قائمة', 'right angle'), ('t', None, (4, -7), 'زاوية باقية', 'remaining angle'),
 ('v', 'd', 4.2, .55, 'وتر زاوية باقية', r'side subtending\\the remaining angle'), ('b', 'v', 5.6, .47, 'تمام وتر زاوية باقية', r'complement of\\the side subtending\\the remaining angle'), ('t', 'v', 4.2, .5, 'وتر زاوية معلومة', r'side subtending\\the known angle'),
 ('t', 'd', -4.2, .55, 'وتر زاوية قائمة', r'side subtending\\the right angle'), ('h', 'b', 4.2, .5, 'مقدار زاوية معلومة', r'size of\\the known angle'), ('z', 'h', 4.2, .5, 'تمام زاوية معلومة', r'complement of\\the known angle'), ('z', 't', -5.6, .36, 'تمام وتر زاوية معلومة', r'complement of\\the side subtending\\the known angle'),
 ('e', 'a', 4.2, .5, 'مقدار زاوية باقية', r'size of\\the remaining angle'), ('g', 'e', 4.2, .5, 'تمام زاوية باقية', r'complement of\\the remaining angle')]}
def letters():
    f = TTFont(AMIRI); g = f.getGlyphSet(); c = f.getBestCmap(); k = 1000 / f['head'].unitsPerEm; L = []
    for a, b in LAT.items(): n = c[ord(b)]; p = BoundsPen(g); g[n].draw(p); x0, y0, x1, y1 = p.bounds; w = f['hmtx'][n][0]; L.append(r'\ArLetter{%s}{%s}{%.3f}{%.3f}' % (a, b, (w / 2 - (x0 + x1) / 2) * k / 1000, -(y0 + y1) / 2 * k / 1000))
    return L
def path(p):
    q = ['(%g,%g)' % tuple(v) for v in p]
    return '--'.join(q) if len(p) == 2 else q[0] + ''.join('..controls%sand%s..%s' % tuple(q[i:i + 3]) for i in range(1, len(q), 3))
def words(u, d):
    import math; P = d['pts']; out = []
    for a, b, off, *q, ar, en in WORDS[u]:
        if b is None: x, y, t = P[a][0] + off[0], P[a][1] + off[1], 0; xa, ya = x, y
        else:
            best = None                                                   # the arc that carries both points; its middle between them
            for s in d['strokes']:
                if a in s['name'] and b in s['name']: best = s
            pts = []; p = best['path']
            for i in range(0, len(p) - 1, 3):
                for k in range(25): z = k / 24; w = 1 - z; pts.append([w ** 3 * p[i][j] + 3 * w * w * z * p[i + 1][j] + 3 * w * z * z * p[i + 2][j] + z ** 3 * p[i + 3][j] for j in (0, 1)])
            near = lambda c: min(range(len(pts)), key=lambda i: math.dist(pts[i], P[c])); i, j = near(a), near(b); m = pts[round(i + (j - i) * q[0])]; i, j = [pts[max(0, min(len(pts) - 1, round(i + (j - i) * (q[0] + e))))] for e in (-.1, .1)]; dx, dy = j[0] - i[0], j[1] - i[1]; pass; r = math.hypot(dx, dy); t = math.degrees(math.atan2(dy, dx)); x, y = m[0] - dy / r * off, m[1] + dx / r * off; xa, ya = m[0] - dy / r * math.copysign(3., off), m[1] + dx / r * math.copysign(3., off)
            t = t - 180 if t > 90 else t + 180 if t < -90 else t
        out.append(r'\FW{%.2f}{%.2f}{%.1f}{%s}{%s}{%.2f}{%.2f}' % (x, y, t, en, ar, xa, ya))
    return out
def build():
    D = json.load(open(H.parent / 'fig/drawn.json', encoding='utf-8')); L = ['% The figures of the book, one drawing for both scripts. \\FD{number}{width}{height}{size}{drawing}; lengths in millimetres'] + letters()
    for u in sorted(D, key=int):
        d = D[u]; n = [path(s['path']) for s in d['strokes'] if not s['w']]; k = [path(s['path']) for s in d['strokes'] if s['w']]; T = []
        if n: T.append(r'\FN{%s}' % ' '.join(n))
        if k: T.append((r'\FU{%s}' if d.get('upright') else r'\FB{%s}') % ' '.join(k))
        T += [r'\FL{%s}{%g}{%g}' % tuple(l) for l in d['labels']] + (words(int(u), d) if int(u) in WORDS else []); L.append(r'\FD{%s}{%g}{%g}{%s}{%s}' % (u, d['w'], d['h'], 's' if d['small'] else 'n', '%\n'.join(''.join(T[i:i + 6]) for i in range(0, len(T), 6))))
    (H / 'src/figures.tex').write_text('\n'.join(L) + '\n\\endinput\n', encoding='utf-8', newline='\n'); return D
if __name__ == '__main__': D = build(); print(len(D), 'figures', (H / 'src/figures.tex').stat().st_size, 'bytes')
