# -*- coding: utf-8 -*-
"""out/PAGE.json -> drawn.json: every drawing in millimetres, upright, with a place for each letter and each word, once for the Latin letters and English words, once for the Arabic ones; both have the same size.
Words along a line or arc follow its slope and stand on the side with more room; words at a point stand beside it; names of drawings stand above.
  python -B -X utf8 biruni/fig/label.py [KEY or PAGE ...]        Claude Opus 5.6 at effort max, 30 December 2026"""
import json, math, re, sys; from pathlib import Path; import numpy as np
from concurrent.futures import ProcessPoolExecutor
import uharfbuzz as hb
from fontTools.ttLib import TTFont
H = Path(__file__).resolve().parent; PT = .3528; MAXW = 79.; MAXH = 96.; ORIG = .098; BIG = {'P0225.1': 1.6, 'P0601.1': 1.3, 'P0601.3': 1.35, 'P0476.1': 1.3, 'P0671.1': 1., 'P0401.1': 1.4, 'P0424.1': 1.25, 'P0448.1': 1., 'P0471.1': 1.5, 'P0483.1': 1.35, 'P0495.1': 1.45, 'P0701.1': 1.4, 'P0736.1': 1.5, 'P0862.1': 1.5}                              # millimetres for a pixel in the size of the print
AR = dict(zip('ABGDEWZHTYKLMNSOFCQRXUVJPI', 'ابجدهوزحطىكلمنسعفصقرشتثخذض'))
SZ = {'en': (7.4, 8.8), 'ar': (8.6, 10.2)}; LINE = {'en': 3.0, 'ar': 3.5}                                        # sizes of words and letters in points, line in mm
_f = {}
def face(lang):
    if lang not in _f:
        p = 'C:/Windows/Fonts/Amiri-Regular.ttf' if lang == 'ar' else 'XCharter-Roman.otf'; _f[lang] = hb.Font(hb.Face(hb.Blob.from_file_path(p)))
    return _f[lang]
def width(t, lang, pt):
    f = face(lang); b = hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f, b, {}); return sum(p.x_advance for p in b.glyph_positions) / f.face.upem * pt * PT
W = {}
for l in (H / 'words.tsv').read_text(encoding='utf-8').split('\n'):
    if '\t' in l: a, e = l.split('\t')[:2]; W[re.sub('[أإآ]', 'ا', a).replace('ي', 'ى').replace('ّ', '')] = (a, e)
def word(w):
    """Arabic and English of a word in a drawing: from words.tsv, unless the definition has the English with ! in front, for this drawing alone"""
    return (w['ar'], w['en'][1:]) if w['en'].startswith('!') else W.get(re.sub('[أإآ]', 'ا', w['ar']).replace('ي', 'ى').replace('ّ', ''), (w['ar'], w['en']))
def bez(p, step=.35):
    p = np.array(p, float)
    if len(p) == 2: n = max(2, int(np.linalg.norm(p[1] - p[0]) / step)); t = np.linspace(0, 1, n)[:, None]; return p[0] + t * (p[1] - p[0])
    o = []
    for i in range(0, len(p) - 1, 3):
        a, b, c, d = p[i:i + 4]; n = max(4, int(np.linalg.norm(d - a) / step)); t = np.linspace(0, 1, n)[:, None]; s = 1 - t; o.append(s ** 3 * a + 3 * s * s * t * b + 3 * s * t * t * c + t ** 3 * d)
    return np.concatenate(o)
def turn(f):
    """the slant of the drawing: the longest straight line decides, when it is nearly level or upright"""
    L = [np.array(s['path'], float) for s in f['strokes'] if len(s['path']) == 2]
    if not L: return 0.
    d = max((p[1] - p[0] for p in L), key=lambda v: np.linalg.norm(v)); a = math.degrees(math.atan2(d[1], d[0])); r = min((a - k * 90 for k in range(-2, 3)), key=abs); return r if abs(r) < 4 else 0.
def letters(P, T, S, lang):
    """P: point of each name, T: its text, S: samples of all lines -> centre of each letter, and what is crowded"""
    pt = SZ[lang][1]; b = .36 * pt * PT if lang == 'en' else .40 * pt * PT; A = {n: width(T[n], lang, pt) / 2 for n in P}; names = list(P); cen = np.mean(list(P.values()), 0); D = np.array([1.7, 2.0, 2.35, 2.8, 3.3, 3.9, 4.7]); TH = np.arange(0, 360, 12) * math.pi / 180; C, K = {}, {}
    for n in names:
        a = A[n]; p = P[n]; o = p - cen; o = o / max(np.linalg.norm(o), 1e-6); dd = np.repeat(D, len(TH)); th = np.tile(TH, len(D)); u = np.c_[np.cos(th), np.sin(th)]; c = p + u * (dd + (a - 1.1) * np.abs(u[:, 0]).clip(0))[:, None]
        q = np.sqrt((((c[:, None] - S[None]) / np.array([a + .35, b + .35])) ** 2).sum(2)); m = q.min(1); k = np.where(m < 1, 30 * (1 - m) + 10 + 1.2 * (q < 1).sum(1), 0.) + 1.3 * (dd - D[0]) - 1.1 * ((c - p) @ o) / dd
        for r in P:
            if r != n: g = np.linalg.norm(c - P[r], axis=1); k += np.where(g < dd + .4, 14, 0) + np.where(g < dd + 1.2, 3, 0)
        for t in (.45, .6, .75, .9): w = p + t * (c - p); k += 5 * (np.linalg.norm(w[:, None] - S[None], axis=2).min(1) < .22)
        C[n], K[n] = c, k
    pick = {n: int(K[n].argmin()) for n in names}
    for _ in range(12):
        same = True
        for n in names:
            k = K[n].copy()
            for r in names:
                if r != n: e = np.abs(C[n] - C[r][pick[r]]); k += np.where((e[:, 0] < A[n] + A[r] + .3) & (e[:, 1] < 2 * b + .3), 26, 0)
            i = int(k.argmin()); same &= i == pick[n]; pick[n] = i
        if same: break
    bad = 0.; boxes = []
    for n in names:
        k = K[n][pick[n]]; e = [r for r in names if r != n and abs(C[n][pick[n]][0] - C[r][pick[r]][0]) < A[n] + A[r] and abs(C[n][pick[n]][1] - C[r][pick[r]][1]) < 2 * b]; bad += max(0, k - 8) + 20 * len(e); boxes.append((C[n][pick[n]], A[n], b))
    return {n: C[n][pick[n]] for n in names}, bad, boxes
def corners(c, w, h, t):
    u = np.array([math.cos(t), math.sin(t)]); v = np.array([-u[1], u[0]]); return np.array([c + i * w / 2 * u + j * h / 2 * v for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
def overlap(A, B):
    for P in (A, B):
        for i in (0, 1):
            n = P[i + 1] - P[i]; n = n / max(np.linalg.norm(n), 1e-9); a, b = A @ n, B @ n
            if a.max() < b.min() + .15 or b.max() < a.min() + .15: return False
    return True
def variants(t, lang):
    """the words on one line, or on two: [(lines, width, height)]"""
    t = t.strip(); L = [t.split('/')] if '/' in t else [[t]]; x = t.replace('/', ' ').split()
    if '/' in t: L.append([' '.join(x)])
    elif len(t) > 15 and len(x) > 1: k = min(range(1, len(x)), key=lambda i: abs(len(' '.join(x[:i])) - len(' '.join(x[i:])))); L.append([' '.join(x[:k]), ' '.join(x[k:])])
    return [(v, max(width(q, lang, SZ[lang][0]) for q in v), LINE[lang] * len(v)) for v in L]
def words(f, pts, paths, S, boxes, box, m, lang):
    out = []; J = []
    for w in f['words']:
        if w.get('title') or w.get('lang', '') not in ('', lang[0]): continue
        a, e = word(w); t = a if lang == 'ar' else e; C = []
        for v, (ls, ww, hh) in enumerate(variants(t, lang)):
            pen = 2.5 * v if '/' not in t else 2.5 * v
            if 'along' in w:
                st = min((s for s in range(len(paths)) if w['along'][0] in f['strokes'][s]['name'] and w['along'][1] in f['strokes'][s]['name']), key=lambda s: len(f['strokes'][s]['name'])); q = paths[st]; near = lambda c: int(np.linalg.norm(q - pts[c], axis=1).argmin()); i, j = near(w['along'][0]), near(w['along'][1]); ring = f['strokes'][st]['k'] == 'o'
                if i > j: i, j = j, i
                if ring:                                                   # round a whole circle there are two ways: the one with fewer other letters on it, then the shorter
                    o_ = [near(c) for c in f['strokes'][st]['name'] if c not in w['along']]; a_, b_ = sum(i < v < j for v in o_), sum(v < i or v > j for v in o_)
                    if (b_, len(q) - j + i) < (a_, j - i): q = np.concatenate([q[j:], q[1:i + 1]]); i, j = 0, len(q) - 1
                n = j - i
                for t_ in (.5, .4, .6, .3, .7, .2, .8):
                    k = i + int(n * t_); g = q[min(k + 3, len(q) - 1)] - q[max(k - 3, 0)]; th = math.atan2(g[1], g[0]); th = th - math.pi if th > math.pi / 2 + 1e-6 else th + math.pi if th <= -math.pi / 2 + 1e-6 else th; nv = np.array([-math.sin(th), math.cos(th)]); u = np.array([math.cos(th), math.sin(th)])
                    for s in (1, -1):
                        for d in (.7, 1.1, 1.6, 2.2, 3., 4., 5.2): C.append((q[k] + s * nv * (hh / 2 + d), th, ls, ww, hh, pen + 1.6 * (d - .7) + 5 * abs(t_ - .5) + (max(0, ww - n * .35) * .25)))
            elif 'off' in w and w.get('lang', '') in ('', lang[0]):         # a fixed place, in millimetres from a point
                p = pts[w['point']] + np.array(w['off']); th = math.radians(w.get('turn', 0))
                for dx in (0, .4, -.4, .8, -.8): C += [(p + np.array([dx, dy]), th, ls, ww, hh, pen + math.hypot(dx, dy)) for dy in (0, .4, -.4, .8, -.8)]
            elif 'slant' in w:                                             # the words begin at the point and go up (or down) at a slope
                p = pts[w['point']]; th = math.radians(w['slant']); u = np.array([math.cos(th), math.sin(th)]); C += [(p + u * (ww / 2 + d), th, ls, ww, hh, pen + .8 * d) for d in (1.4, 2., 3., 4., 5., 6., 7.)]
            elif 'point' in w:
                p = pts[w['point']]; cen = (box[0] + box[1]) / 2; o = p - cen; o = o / max(np.linalg.norm(o), 1e-6)
                for g in range(0, 360, 15):
                    u = np.array([math.cos(math.radians(g)), math.sin(math.radians(g))]); r = min(ww / 2 / max(abs(u[0]), 1e-6), hh / 2 / max(abs(u[1]), 1e-6))
                    for d in (1.2, 2., 2.9, 3.9, 5., 6.5, 8.5): C.append((p + u * (r + d), 0., ls, ww, hh, pen + .9 * d - 1.2 * (u @ o)))
            else:
                p = m([w['xy']])[0]; th = math.radians(w.get('turn', 0))
                for dx in (0, 2, -2, 4, -4, 7, -7):
                    for dy in (0, 1.5, -1.5, 3, -3, 5, -5): C.append((p + np.array([dx, dy]), th, ls, ww, hh, pen + .6 * math.hypot(dx, dy)))
        J.append((w, C))
    G = np.array([[x + i * a * .9, y + j * b * .9] for (x, y), a, b in boxes for i in (-1, 0, 1) for j in (-1, 0, 1)]) if boxes else np.zeros((0, 2)); pts_ = np.array(list(pts.values()))
    base = []
    for w, C in J:
        k = np.zeros(len(C))
        for i, (c, th, ls, ww, hh, pen) in enumerate(C):
            u = np.array([math.cos(th), math.sin(th)]); v = np.array([-u[1], u[0]]); q = S - c; n = int(((np.abs(q @ u) < ww / 2 + .25) & (np.abs(q @ v) < hh / 2 - .1)).sum()); q = G - c; g = ((np.abs(q @ u) < ww / 2 + .3) & (np.abs(q @ v) < hh / 2 + .1)).any() if len(G) else False; q = pts_ - c; z = int(((np.abs(q @ u) < ww / 2 + .4) & (np.abs(q @ v) < hh / 2 + .3)).sum()) if 0 else 0
            R = corners(c, ww, hh, th); out_ = max(0, box[0][0] - R[:, 0].min()) + max(0, R[:, 0].max() - box[1][0]) + .5 * (max(0, box[0][1] - R[:, 1].min()) + max(0, R[:, 1].max() - box[1][1])); k[i] = pen + 1.15 * n + 30 * g + .12 * out_ + 3 * z
        base.append(k)
    pick = [int(k.argmin()) for k in base]; R = [[corners(c[0], c[3], c[4], c[1]) for c in C] for w, C in J]
    for _ in range(6):
        same = True
        for a in range(len(J)):
            k = base[a].copy(); near = np.argsort(k)[:260]; kk = np.full(len(k), 1e9)
            for i in near: kk[i] = k[i] + sum(34 for b in range(len(J)) if b != a and overlap(R[a][i], R[b][pick[b]]))
            i = int(kk.argmin()); same &= i == pick[a]; pick[a] = i
        if same: break
    bad = 0.
    for a, (w, C) in enumerate(J):
        c, th, ls, ww, hh, pen = C[pick[a]]; k = base[a][pick[a]] + sum(34 for b in range(len(J)) if b != a and overlap(R[a][pick[a]], R[b][pick[b]])); bad += max(0, k - 9); out.append(dict(lines=ls, c=c, turn=math.degrees(th), R=R[a][pick[a]], k=round(float(k), 1)))
    return out, bad
def one(job):
    key, f = job; g = math.radians(-turn(f)); c, s = math.cos(g), math.sin(g); rot = lambda p: np.array(p, float) @ np.array([[c, s], [-s, c]]); raw = [rot(t['path']) for t in f['strokes']]; P0 = {k: rot(v) for k, v in f['pts'].items()}
    for w in f['words']:
        if 'xy' in w: w['xy'] = rot(w['xy']).tolist()
    allp = np.concatenate([bez(p, 4.) for p in raw]) if raw else np.array(list(P0.values())); lo, hi = allp.min(0), allp.max(0); w, h = np.maximum(hi - lo, 1)
    names = {}                                                             # letters that stand on one point are written together
    for k in f['pts']:
        t = f.get('label', {}).get(k, k if k.isupper() else None)
        if not t: continue
        q = next((x for x in names if np.linalg.norm(P0[x] - P0[k]) < 3), None)
        if q: names[q] += t
        else: names[k] = t
    nw = sum(1 for x in f['words'] if not x.get('title')); z = ORIG * 1.0; z = max(z, min(40 / max(w, h), .2)); z = min(z, 62 / w, 78 / h); z = max(z, min((46 + 2.2 * nw) / max(w, h), 70 / w)) if nw else z; z *= BIG.get(key, 1)
    def place(z):
        m = lambda p: (np.asarray(p, float) - lo) * [z, -z] + [0, h * z]; ps = [bez(m(p)) for p in raw]; S = np.concatenate(ps) if ps else np.zeros((1, 2)) - 99; pts = {k: m([v])[0] for k, v in P0.items()}; R = {}; tot = 0.; wide = 0.
        for lang in ('en', 'ar'):
            T = {k: v if lang == 'en' else ''.join(AR[x] for x in v) for k, v in names.items()}; L, b1, bx = letters({k: pts[k] for k in names}, T, S, lang) if names else ({}, 0., []); box = np.array([S.min(0), S.max(0)]); V, b2 = words(f, pts, ps, S, bx, box, m, lang) if nw else ([], 0.)
            B = np.concatenate([box] + [np.array([[p[0] - a, p[1] - b], [p[0] + a, p[1] + b]]) for p, a, b in bx] + [v['R'] for v in V]); R[lang] = dict(labels=[(T[k], L[k]) for k in names], words=V, box=(B.min(0), B.max(0)), bad=(round(float(b1), 1), round(float(b2), 1))); tot += b1 + b2; wide = max(wide, (B.max(0) - B.min(0))[0])
        return tot, z, S, pts, R, wide
    best = place(z)
    for _ in range(8):
        if best[0] < 1 or key in BIG or best[5] * 1.09 > MAXW or z * h * 1.09 > MAXH: break
        z *= 1.09; new = place(z)
        if new[5] > MAXW + 1: break
        if new[0] < best[0] - 1.5: best = new
    if best[5] > MAXW + 1 and key not in BIG:                              # too wide for two side by side: smaller, as long as nothing gets into the way of anything
        z = best[1]
        for _ in range(9):
            z *= .94; new = place(z)
            if new[0] > best[0] + 9: break
            best = new
            if best[5] <= MAXW + 1: break
    tot, z, S, pts, R, wide = best; m = lambda p: (np.asarray(p, float) - lo) * [z, -z] + [0, h * z]; r2 = lambda p: [round(float(t), 2) + 0. for t in p]; o = dict(key=key, unit=f['unit'], page=f['page'], z=round(z, 4), turned=round(math.degrees(g), 2), bad={l: R[l]['bad'] for l in R}, change=f.get('change', ''), strokes=[dict(name=t['name'], path=[r2(v) for v in m(p)]) for t, p in zip(f['strokes'], raw)])
    full = [np.array(bez(p, 2.)) for p in raw]; shut = [np.linalg.norm(q[0] - q[-1]) < 2 and t['k'] == 'o' for q, t in zip(full, f['strokes'])]; o['dots'] = []
    for k in names:                                                        # a named point that no crossing and no end shows gets a dot
        near = [i for i, q in enumerate(full) if np.linalg.norm(q - P0[k], axis=1).min() < 3]; end = any(min(np.linalg.norm(full[i][0] - P0[k]), np.linalg.norm(full[i][-1] - P0[k])) < 4 for i in near if not shut[i])
        if len(near) < 2 and not end: o['dots'].append(r2(pts[k]))
    for l in R: b = R[l]['box']; ti = [word(x)[0 if l == 'ar' else 1].replace('/', ' ') for x in f['words'] if x.get('title')]; o[l] = dict(box=r2(b[0]) + r2(b[1]), title=ti[0] if ti else '', labels=[[t, *r2(p)] for t, p in R[l]['labels']], words=[dict(lines=v['lines'], at=r2(v['c']), turn=round(v['turn'], 1), k=v['k']) for v in R[l]['words']])
    return o
if __name__ == '__main__':
    F = {k: v for x in sorted((H / 'out').glob('P*.json')) for k, v in json.load(open(x, encoding='utf-8')).items()}; want = sys.argv[1:]; j = H / 'drawn.json'; D = json.loads(j.read_text(encoding='utf-8')) if want and j.exists() else {}
    T = [(k, f) for k, f in F.items() if not want or k in want or k.split('.')[0] in want]
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(one, T))
    for d in res: D[d['key']] = d
    j.write_text(json.dumps(D, ensure_ascii=False), encoding='utf-8', newline='\n'); b = [(d['key'], d['bad']) for d in res if max(max(v) for v in d['bad'].values()) > 6]; print(len(res), 'drawings placed; crowded:', len(b), b[:40]); print('widest', max((d[l]['box'][2] - d[l]['box'][0], d['key'], l) for d in res for l in ('en', 'ar')))
