# -*- coding: utf-8 -*-
"""check.py : reads the statements of the Arabic text (text/arabic.tsv) - equal lines, angles, arcs, triangles, products, squares, ratios - and calculates each one in the figure of its piece (defs.py).
  python -B -X utf8 check.py [C099 ...]      prints what does not hold and, with pieces named, every statement it has read.   Claude Opus 5.6 at effort max, 2 January 2027"""
import re, sys, cmath, math
from pathlib import Path
import defs, geo
H = Path(__file__).resolve().parent.parent; LAT = dict(zip('ابجدهزحطىكلمنسعفصق', 'ABGDEZHTYKLMNSOFCQ')); REF = {}
for n, (pc, P, S) in defs.F.items():
    for k in pc: REF.setdefault(k, []).append((n, P))
class No(Exception): pass
SKIP = {'اذن', 'ايضا', 'فيه', 'كله', 'المطلوب', 'المعلوم', 'المجهول', 'العمود', 'القطر', 'الوتر', 'المشترك', 'المشتركة', 'المفروض', 'المعطى', 'الخارجة', 'الباقى', 'الباقية', 'هو', 'هى', 'كذلك', 'منها', 'فيهما', 'معا', 'مرة', 'اولا', 'المستقيم', 'الثالث', 'لذلك', 'الزائد', 'جميعا', 'جميع', 'كل', 'المنحنى', 'عمود', 'وتر', 'لوتر', 'جيب', 'الاولى', 'المذكور', 'منه', 'خطى', 'خط', 'ضلع', 'وترى', 'ضلعى'}
def toks(t):
    t = re.sub(r'<<\d+>>', ' . ', t); t = re.sub(r'[<>\[\]]', ' ', t); t = re.sub(r'(\S*?)\{([^}]*)\}', lambda m: (' ' + {'ل': 'ل', 'ول': 'و ل', 'ف': 'ف', 'ك': 'ك', 'ب': 'ب', 'فب': 'ف ب'}.get(m[1], m[1]) + ' ' if m[1] else ' ') + '@' + ''.join(LAT.get(c, '?') for c in m[2].split()) + ' ', t); t = re.sub(r'([.،؛:])', r' \1 ', t); return [w for w in t.split() if w not in SKIP]
def seg(P, g):
    if len(g) == 2 and g[0] in P and g[1] in P: return abs(P[g[0]] - P[g[1]])
    if len(g) == 3 and all(c in P for c in g): return abs(P[g[0]] - P[g[1]]) + abs(P[g[1]] - P[g[2]])      # the bent line
    raise No
def area(P, g):
    if not all(c in P for c in g): raise No
    return abs(sum((P[g[i]].conjugate() * P[g[(i + 1) % len(g)]]).imag for i in range(len(g)))) / 2
def angle(P, g):
    if len(g) != 3 or not all(c in P for c in g): raise No
    return geo.ang(*[P[c] for c in g])
def arcm(P, g):
    if not all(c in P and abs(abs(P[c]) - 1) < 1e-6 for c in g) or len(g) < 2: raise No
    t = [math.degrees(cmath.phase(P[c])) for c in g]
    if len(g) == 2: d = abs(t[0] - t[1]) % 360; return min(d, 360 - d)
    up = sum((t[i + 1] - t[i]) % 360 for i in range(len(g) - 1)); dn = sum((t[i] - t[i + 1]) % 360 for i in range(len(g) - 1)); return min(up, dn)
# expressions: value, dimension (1 line, 2 area, 'a' angle, 'c' arc), next place
def term(P, W, i):
    w = W[i] if i < len(W) else ''
    G = lambda j: W[j][1:] if j < len(W) and W[j].startswith('@') else None
    if w == 'ل': return term(P, W, i + 1)
    if w in ('ضعف', 'لضعف', 'ضعفى'): v, d, j = term(P, W, i + 1); return 2 * v, d, j
    if w in ('نصف', 'لنصف', 'ونصف') and G(i + 1): return seg(P, G(i + 1)) / 2, 1, i + 2
    if w in ('وضعف',): v, d, j = term(P, W, i + 1); return 2 * v, d, j
    if w in ('فضل', 'لفضل', 'ففضل'):
        v, d, j = term(P, W, i + 1)
        if W[j:j + 1] != ['على']: raise No
        u, e, j = term(P, W, j + 1)
        if e != d: raise No
        return v - u, d, j
    if w in ('ضرب', 'لضرب', 'مضروب', 'لمضروب', 'بضرب', 'فضرب', 'فمضروب', 'وضرب', 'ومضروب', 'كضرب') and W[i + 1:i + 2] and G(i + 1):
        if W[i + 2:i + 3] != ['فى'] : raise No
        if W[i + 3:i + 4] == ['مجموع'] and G(i + 4) and G(i + 5): return seg(P, G(i + 1)) * (seg(P, G(i + 4)) + seg(P, G(i + 5))), 2, i + 6
        if not G(i + 3): raise No
        v = seg(P, G(i + 1)) * seg(P, G(i + 3)); j = i + 4
        if W[j:j + 1] == ['مرتين']: return 2 * v, 2, j + 1
        return v, 2, j
    if w in ('مربع', 'لمربع', 'فمربع', 'ومربع', 'كمربع'):
        if W[i + 1:i + 2] == ['خط'] or W[i + 1:i + 2] == ['وتر']: i += 1
        if G(i + 1) and len(G(i + 1)) == 2: return seg(P, G(i + 1)) ** 2, 2, i + 2
        raise No
    if w in ('مربعى', 'مربعا', 'لمربعى', 'ومربعى', 'فمربعا', 'ومربعا') and G(i + 1) and G(i + 2): return seg(P, G(i + 1)) ** 2 + seg(P, G(i + 2)) ** 2, 2, i + 3
    if w in ('مجموع', 'لمجموع', 'فمجموع', 'ومجموع'):
        n = W[i + 1:i + 2]
        if n and n[0] in ('مربعى', 'ضرب', 'مربع', 'مثلثى'): return expr(P, W, i + 1)
        if n and n[0] == 'زاويتى' and G(i + 2) and G(i + 3): return angle(P, G(i + 2)) + angle(P, G(i + 3)), 'a', i + 4
        if n and n[0] in ('خطى', 'خطوط'): i += 1
        if G(i + 1) and G(i + 2):
            v, j = 0, i + 1
            while G(j): v += seg(P, G(j)); j += 1
            return v, 1, j
        raise No
    if w in ('زاوية', 'لزاوية', 'فزاوية', 'وزاوية') and G(i + 1): return angle(P, G(i + 1)), 'a', i + 2
    if w in ('زاويتى', 'لزاويتى', 'وزاويتى') and G(i + 1) and G(i + 2): return angle(P, G(i + 1)) + angle(P, G(i + 2)), 'a', i + 3
    if w in ('قوس', 'لقوس', 'فقوس', 'وقوس') and G(i + 1): return arcm(P, G(i + 1)), 'c', i + 2
    if w in ('قوسى', 'لقوسى') and G(i + 1) and G(i + 2): return arcm(P, G(i + 1)) + arcm(P, G(i + 2)), 'c', i + 3
    if w in ('مثلث', 'لمثلث', 'فمثلث', 'ومثلث', 'سطح', 'فسطح', 'منحرف', 'فمنحرف', 'لسطح') and G(i + 1): return area(P, G(i + 1)), 2, i + 2
    if w in ('مثلثى', 'لمثلثى') and G(i + 1) and G(i + 2): return area(P, G(i + 1)) + area(P, G(i + 2)), 2, i + 3
    if w in ('خط', 'لخط', 'فخط', 'وتر', 'لوتر', 'عمود', 'وخط', 'قاعدة', 'لقاعدة', 'فقاعدة', 'ضلع', 'لضلع', 'فضلع', 'وضلع', 'ساق') and G(i + 1): return seg(P, G(i + 1)), 1, i + 2
    if G(i) and W[i + 1:i + 2] == ['فى'] and G(i + 2): return seg(P, G(i)) * seg(P, G(i + 2)), 2, i + 3
    if G(i): return seg(P, G(i)), 1, i + 1
    raise No
def exprs(P, W, i):
    """every reading of an expression that begins at i: (value, kind, next place)"""
    try: v, d, j = term(P, W, i)
    except (No, IndexError): return []
    out = [(v, d, j)]
    while j < len(W):
        sub = 1; k = j
        if W[j] in ('اعنى', 'المساوى', 'المساوية'):                       # a remark put between: read and left out
            try: u, e, k = term(P, W, j + 1)
            except (No, IndexError): break
            j = k; out.append((v, d, j)); continue
        if W[j] == 'منقوصا' : k = j + 1; sub = -1
        elif W[j] == 'مع': k = j + 1
        elif W[j] in ('وضرب', 'ومربع', 'ومضروب', 'ومربعى', 'وضعف', 'ومثلث'): k = j
        elif W[j].startswith('@') and d == 1: k = j
        elif W[j] == 'و' and d == 1 and W[j + 1:j + 2] and W[j + 1].startswith('@'): k = j + 1
        else: break
        try: u, e, k = term(P, W, k)
        except (No, IndexError): break
        if e != d: break
        v, j = v + sub * u, k; out.append((v, d, j))
    return out
def expr(P, W, i):
    o = exprs(P, W, i)
    if not o: raise No
    return o[-1]
def lefts(P, W, e):
    out = []
    for i in range(max(0, e - 22), e):
        if {'.', '،'} & set(W[i:e]): continue
        out += [(v, d, i) for v, d, j in exprs(P, W, i) if j == e]
    return out
EQ = {'مساو', 'مساويا', 'مساوية', 'يساوى', 'تساوى', 'مثل', 'يساويه', 'متساوية', 'المساوى', 'المساوية', 'اعنى', 'فيساوى', 'فتساوى'}
def near(a, b): return abs(a - b) < 1e-6 * max(1, abs(a), abs(b))
def statements(P, W):
    out = []
    for i, w in enumerate(W):
        if w in EQ:
            A, B = lefts(P, W, i), exprs(P, W, i + 1); C = [(a, b) for a in A for b in B if a[1] == b[1]]
            if not C: continue
            good = [(a, b) for a, b in C if near(a[0], b[0])]; a, b = max(good or C, key=lambda q: q[1][2] - q[0][2]); out.append((' '.join(W[a[2]:b[2]]), a[0], b[0], bool(good)))
        if w in ('نسبة', 'ونسبة', 'فنسبة'):
            try:
                a = expr(P, W, i + 1); assert W[a[2]] == 'الى'; b = expr(P, W, a[2] + 1); assert W[b[2]] in ('كنسبة', 'وكنسبة'); c = expr(P, W, b[2] + 1); assert W[c[2]] == 'الى'; d = expr(P, W, c[2] + 1); out.append((' '.join(W[i:d[2]]), a[0] / b[0], c[0] / d[0], near(a[0] / b[0], c[0] / d[0])))
            except (No, AssertionError, IndexError, ZeroDivisionError): pass
        if w.startswith('متساوي') or w in ('يتساويان', 'متشابهان', 'المتساويتين', 'المتساويين'):
            g = []
            j = i - 1
            while j >= 0 and W[j].startswith('@'): g.insert(0, W[j][1:]); j -= 1
            h = W[j] if j >= 0 else ''
            if len(g) < 2: continue
            try:
                if 'زاوي' in h or 'زوايا' in h: v = [angle(P, x) for x in g]
                elif 'قوس' in h: v = [arcm(P, x) for x in g]
                elif 'مثلث' in h and w != 'متشابهان': v = [area(P, x) for x in g]
                elif 'مثلث' in h: v = [0, 0] if sorted(round(angle(P, g[0][k:] + g[0][:k]), 5) for k in range(3)) == sorted(round(angle(P, g[1][k:] + g[1][:k]), 5) for k in range(3)) else [0, 1]
                elif h in ('سطوح',): v = [area(P, x) for x in g]
                else: v = [seg(P, x) for x in g]
            except No: continue
            out.append((h + ' ' + ' '.join('@' + x for x in g) + ' ' + w, v[0], v[-1], all(near(v[0], x) for x in v)))
    return out
if __name__ == '__main__':
    want = set(sys.argv[1:]); N = ok = 0; none = []
    for l in (H / 'text/arabic.tsv').read_text(encoding='utf-8').rstrip('\n').split('\n'):
        k, kind, t = l.split('\t')
        if kind != 'p' or k not in REF: continue
        for n, P in REF[k]:
            S = statements(P, toks(t)); N += len(S); ok += sum(s[3] for s in S)
            if not S: none.append(k)
            for s in S:
                if not s[3] or k in want: print('%s fig %s %s  %.5f  %.5f  %s' % (k, n, 'ok ' if s[3] else 'NO ', s[1], s[2], s[0]))
    print(N, 'statements calculated,', ok, 'hold,', N - ok, 'do not; pieces without any:', ' '.join(none))
