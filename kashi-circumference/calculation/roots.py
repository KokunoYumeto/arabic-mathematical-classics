# The 28 root extractions of al-Kashi's Treatise on the Circumference (Mashhad 5389, pp. 11-38), calculated again in his own layout.
# Columns are powers of sixty: 2 (raised twice) ... 0 (degrees) ... -19; column 3 is his check column, column -20 lies outside the frame on the left.
# rows(k) gives the lines of the table in the order of the page: {'key','sec','c':{column:figure},'line':place}
# key: M radicand, p1 first product, rN / pN rest and product for the N-th digit, fin; dN divisor rows; tN doubled roots; qN triangle; S1,S2,sq,rest,M2; carry.
import re
from fractions import Fraction as F
from pathlib import Path
B = Path(__file__).resolve().parent
R20 = [[int(x) for x in re.split('[,;]', l.split('\t')[3])] for l in (B / 'mashhad5389_28_roots_audit.tsv').read_text(encoding='utf-8').split('\n')[1:] if l.strip()]
P60 = lambda p: F(60) ** p
def val(d, p0): return sum((F(x) * P60(p0 - i) for i, x in enumerate(d)), F(0))
def digs(v, p0, p1):                        # figures of v from place p0 down to p1, the rest cut
    out = []
    for p in range(p0, p1 - 1, -1): q = int(v / P60(p)); out.append(q); v -= q * P60(p)
    return out
def lead(v):
    p = 3
    while p > -40 and int(v / P60(p)) == 0: p -= 1
    return p
def rnd(v, p): q = v / P60(p); return F(int(q + F(1, 2))) * P60(p)      # to the nearest unit of place p
def row(v, p1, p0=None):
    if p0 is None: p0 = lead(v)
    return dict(zip(range(p0, p1 - 1, -1), digs(v, p0, p1)))
def radicand(k): return 60 * (120 + val([1, 0] + [0] * 18 if k == 1 else R20[k - 2], 1))
def run59(d):
    r = 1
    while d[r] == 59: r += 1
    return r                                # 1 and the 59s after it
# digits taken together in the first product; first digit found with the bare divisor 4,0,0,...; steps standing in the right block
H = {**{k: 1 for k in range(1, 7)}, **{k: 3 for k in (7, 8, 9)}, **{k: 4 for k in (10, 11, 12)}, **{k: 5 for k in (13, 14, 15)}, **{k: 6 for k in (16, 17, 18)}, 19: 7, 20: 7, 21: 8, 22: 8, 23: 8, 24: 9, 25: 9, 26: 9, 27: 10, 28: 10}
Z4 = {21: 18, 22: 17, 23: 17, 24: 16, 25: 16, 26: 16, 27: 15, 28: 15}
NR = {k: H[k] - 1 if k < 21 else 9 for k in H}   # divisions that stand in the right block
CUTR = {k: -20 for k in range(7, 29)}       # last place of the divisions in the right block
CUTL = {1: -18}                              # the same in the left block; elsewhere -19
# the divisor from the 13th digit on: twice 11 digits (operations 1-6), twice 12 digits as far as the line shows them (7-16, 18, 26, 27), twice 12 digits (the others)
MODE = {k: 11 if k < 7 else 14 if k < 17 or k in (18, 26, 27) else 12 for k in H}
# root_rounding.tsv: where the last figure of a product is not the nearest one on the page: operation, row (pN; s, the first rest of the left block; qN, fN in the triangle; S, a unit that his sum has more than the exact figures give), units of the last place
UP = {}; QUP = {}
if (B / 'root_rounding.tsv').exists():
    for l in (B / 'root_rounding.tsv').read_text(encoding='utf-8').split('\n')[1:]:
        if l.strip(): r = l.split('\t'); (UP if r[1][0] in 'ps' else QUP)[int(r[0]), r[1]] = int(r[2])
RAW = {}                                    # the last rest of the right block, which he writes with one place more
RIGHT = {}                                  # (k, 'pN'): the exact product, where his figure is 7 units of the last place or more away from it
def steps(k):
    d = R20[k - 1]; h = H[k]; M = radicand(k); R = M; U = []; a = val(d[:h], 1); pr = a * a; end = 2 * (2 - h)
    U.append(('M', row(M, -18, 2), None)); U.append(('p%d' % h, row(pr, end, 2), sum(digs(pr, 2, -18)) % 59)); R -= pr
    for i in range(h, 11):
        p = 1 - i; a0 = val(d[:i], 1); x = d[i] * P60(p); pr = (2 * a0 + x) * x
        if d[i] == 0: U.append(('z%d' % (i + 1), {}, None)); continue
        U.append(('r%d' % (i + 1), row(R, end), None)); end = 2 * p; U.append(('p%d' % (i + 1), row(pr, end), sum(digs(pr, 2, -18)) % 59)); R -= pr
    dv = 2 * val(d[:11], 1); D = []; TL = []    # the 12th digit is found like those before it, with (2a + d) d; the rest by division
    for i in range(11, 20):
        cut = CUTR.get(k, -19) if i - 11 < NR[k] else CUTL.get(k, -19)
        if i - 11 == NR[k] and k in CUTR: RAW[k] = row(R, CUTR[k]); R = rnd(R, cut) + UP.get((k, 's'), 0) * P60(cut)
        four = k in Z4 and i + 1 >= Z4[k]; dd = 4 * P60(1) if four else dv if i == 11 or MODE[k] == 11 else 2 * val(d[:12], 1)
        if MODE[k] == 14 and not four and i > 11: dd = F(int(dd / P60(-9))) * P60(-9)
        x = d[i] * P60(1 - i); pr = (dd + x if i == 11 else dd) * x; pr = rnd(pr, cut) + UP.get((k, 'p%d' % (i + 1)), 0) * P60(cut); r = row(R, cut)
        if UP.get((k, 'p%d' % (i + 1)), 0) and not four:
            full = [(dv + x) * x] if i == 11 else [dv * x, 2 * val(d[:12], 1) * x, dd * x]; u = P60(cut)
            if min(abs(pr - z) for z in full) >= 7 * u and row(pr, cut).get(cut): RIGHT[k, 'p%d' % (i + 1)] = row(rnd(full[1 if len(full) > 1 else 0], cut), cut)
        q = row(pr, cut) if i < 19 and d[i] else {}
        if four:                    # only the leading figure of the rest and the two figures of 4 d are written
            r = {3 - i: int(R / P60(3 - i))}; q = {3 - i: 4 * d[i] // 60, 2 - i: 4 * d[i] % 60} if i < 19 else {}
        D.append((i + 1, r, q))
        v = (dd + x if i == 11 else dd) * P60(1 - i); TL.append((i + 1, {c: x for c, x in row(v, max(cut - 1, -20)).items()} if not four else {2 - i: 4, 1 - i: 0})); R -= pr
    T = []
    for i in range(h, 12):
        a0 = 2 * val(d[:i - 1], 1) + d[i - 1] * P60(2 - i); v = a0 * P60(2 - i); T.append((i, row(v, 2 * (2 - i)), (2 * sum(d[:i - 1]) + d[i - 1]) % 59))
    return U, D, TL, T
def triangle(k):
    e = R20[k - 1][:19]; r = run59(e); Q = {m: {} for m in range(1, 19)}
    def put(m, c, v, half=0):
        if c < -19: return
        if c == -19 and half: v += half
        Q[m][c] = v
    def product(m, lo, v):                  # two figures; the lower one beyond the frame rounds the upper one
        put(m, lo + 1, v // 60, (1 if v % 60 >= 30 else 0) + QUP.get((k, 'q%d' % m), 0) if lo == -20 else 0); put(m, lo, v % 60)
    if k < 9:
        for m in range(1, 19):
            for i in range(19 - m): product(m, 2 - 2 * i - m, e[i] * e[i + m])
        return Q
    T = e[r:]; n = len(T); dg = digs(59 * val(T, 0), 1, -22); p0 = 1 - r
    if k < 20:                              # 1 and the second digit singly; every further 59 is multiplied by all that follows it, and the figures of the product go down slantwise
        for m in range(1, 19):
            for i in range(19 - m):
                if 2 <= i < r: continue
                product(m, 2 - 2 * i - m, e[i] * e[i + m])
        for i in range(2, r):
            f = digs(59 * val(e[i + 1:], 0), 1, -22)
            for j in range(19 - i):
                m, c = (j + i - 1 if k == 19 else max(j, 1)), 2 - 2 * i - j
                put(m, c, f[j] + ((1 if f[j + 1] >= 30 else 0) + QUP.get((k, 'f%d' % (i + 1)), 0) if c == -19 else 0))      # in the 19th equal figures stand side by side
        return Q
    b = 1 if k >= 21 else r - 2             # from the 20th on 59 is multiplied by the digits after the run, and the figures stand side by side
    if k < 21:
        if k == 20:                         # here the products of the 59s among themselves stand added up in one line
            Q[1].update(row(sum((F(e[i] * e[j]) * P60(2 - i - j) for i in range(r) for j in range(i + 1, r)), F(0)), 3 - 2 * r + 2))
    for i in range(n):
        for j in range(i + 1, n): product(j - i, 2 * p0 - i - j, T[i] * T[j])
    for j in range(n):
        product(b + j + 1, p0 - j, 59 * T[j]) if b + j + 1 < 19 else None
        if b + j + 2 < 19: put(b + j + 2, p0 + 1 - j, T[j])
        else: put(b + j + 1, p0 + 1 - j, T[j])
    for m in range(n + 1):
        for i in range(3, r + 1):
            c = 3 - i + p0 - m
            if b + m < 19: put(b + m, c, dg[m] + ((1 if dg[m + 1] >= 30 else 0) + QUP.get((k, 'f%d' % i), 0) if c == -19 else 0))
    return Q
def squares(k):
    e = R20[k - 1][:19]; r = run59(e); s = {}
    if k < 21:
        for i, x in enumerate(e[:12]):
            hi, lo = 3 - 2 * i, 2 - 2 * i
            if 2 >= hi >= -19: s[hi] = x * x // 60 + (1 if hi == -19 and x * x % 60 >= 30 else 0)
            if lo >= -19: s[lo] = x * x % 60
    else:
        s = row(val([1] + [59] * (r - 1), 1) ** 2, 2 * (2 - r), 2)
        for i in range(r, 12):
            hi, lo = 3 - 2 * i, 2 - 2 * i
            if hi >= -19: s[hi] = e[i] ** 2 // 60 + (1 if hi == -19 and e[i] ** 2 % 60 >= 30 else 0)
            if lo >= -19: s[lo] = e[i] ** 2 % 60
    return s
def addition(k, Q, extra=None):
    S = {}; C = {}; c = 0
    for col in range(-19, 3):
        t = sum(q.get(col, 0) for q in Q.values()) + (extra or {}).get(col, 0) + (QUP.get((k, 'S'), 0) if col == -19 else 0) + c; S[col] = t % 60; c = t // 60; C[col + 1] = c
    return S, C
