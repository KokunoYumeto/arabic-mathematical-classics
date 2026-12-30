# -*- coding: utf-8 -*-
"""run_formula.py: tables whose numbers follow a formula: the Moon's latitude, the rays (two methods), the share of the days, the ends of ends, the area of the eclipsed segment.
Every number is taken from print, manuscript, or a mixture of their places, whichever is nearest to the formula; the dots of the letters may be set otherwise; else the calculated number stands, with a remark.
Claude Opus 5.6 at effort max, 30 December 2026"""
import sys; from fold import *
import itertools, math
R = lambda a, b: [n for n in range(a, b + 1) if n in U]
sn, cs, tn = (lambda x: math.sin(math.radians(x))), (lambda x: math.cos(math.radians(x))), (lambda x: math.tan(math.radians(x)))
asn, acs, atn = (lambda x: math.degrees(math.asin(x))), (lambda x: math.degrees(math.acos(x))), (lambda x: math.degrees(math.atan(x)))
class Mix(Num):      # signs, degrees, minutes, seconds: thirty degrees to a sign
    __slots__ = ('un', 'raw', 'conv')
    def __init__(s, n, k, page, ln, c, col, un):
        super().__init__(n, k, page, ln, c, col, len(un)); s.un = un; s.raw = Num(n, k, page, ln, c, col, len(un))
        conv = lambda v: None if v is None else sum(x * q for x, q in zip(split(v, s.w), un)); s.cand = {conv(v): w for v, w in s.cand.items()}; s.pv, s.mv = conv(s.pv), conv(s.mv); s.v = conv(s.v); s.conv = conv
def dots_(s): return [(k, s.conv(z)) for k, z in model.dots(s.raw)] if isinstance(s, Mix) else model.dots(s)
def show(s, v):
    if v is None: return '-'
    if isinstance(s, Mix):
        o = []
        for q in s.un: o.append(int(v // q)); v -= o[-1] * q
        return ';'.join(map(str, o))
    return ';'.join(map(str, split(int(v), s.w)))
def back(s, v):      # the number of a Mix in the form that save() expects
    o = []
    for q in s.un: o.append(int(v // q)); v -= o[-1] * q
    z = 0
    for x in o: z = z * 60 + x
    return z
def formula(name, L, g, tol, full=0, note=None, list_=True, own=0):
    """g(i) -> the number of the formula for line i; tol: how far al-Biruni's right numbers lie from it (from the numbers where both copies agree); own: beyond this distance even a number that both copies have is a slip"""
    c = collections.Counter(); D = []; d = (lambda a, b: abs(model_wrap(a - b, full))) if full else (lambda a, b: abs(a - b))
    for i, s in enumerate(L, 1):
        w = g(i)
        if full: w %= full
        near = lambda v: d(v, w)
        if s.pv == s.mv and s.pv is not None and near(s.pv) <= max(own, tol): s.v = s.pv; s.src = 'c'
        else:
            C = sorted((0 if near(v) <= tol else 1, (0 if v == s.mv else .3 if v == s.pv else 1) + near(v) / max(tol, 1e-9), v) for v in s.cand)
            if C and C[0][0] == 0: s.v = C[0][2]; s.src = 'c'
            else:
                E = [(k, near(v), v) for k, v in dots_(s) if near(v) <= tol]; Z = [(near(v), v) for v, _ in lookalike(s) if near(v) <= tol] or [(near(v), v) for v, _ in lookalike(s, True) if near(v) <= tol * .7]
                s.v = min(E)[2] if E else min(Z)[1] if Z else min(s.cand, key=near) if s.cand else int(round(w)); s.src = 'd' if E else 'l' if Z else 'x' if s.cand else 'r'
                if s.src == 'x': remark(L, i, 'So %s; the calculation gives %s.' % ('both copies' if s.pv == s.mv else 'the manuscript; the print has %s' % show(s, s.pv) if s.v == s.mv else 'the print; the manuscript has %s' % show(s, s.mv), show(s, int(round(w)))))
        if s.v in s.cand: D.append(near(s.v))
        z = 'both' if s.pv == s.mv == s.v else 'manuscript' if s.v == s.mv else 'print' if s.v == s.pv else 'mixed' if s.v in s.cand else {'d': 'dots', 'l': 'letter', 'r': 'calculated'}[s.src]; c[z] += 1
        if (s.v not in s.cand or s.src == 'x') and list_: print('      line %d P%04d row %d col %d: print %s manuscript %s -> %s (%s; formula %s)' % (i, s.n, s.k, s.c, show(s, s.pv), show(s, s.mv), show(s, s.v), s.src, show(s, int(round(w)))))
    print('%-34s %4d' % (name, len(L)), dict(c), 'distance from the formula: usual %.1f, greatest %.1f' % (st.median(D), max(D)), '| far:', [(i + 1, round(d(s.v, g(i + 1) % full if full else g(i + 1)))) for i, s in enumerate(L) if s.v in s.cand and d(s.v, g(i + 1) % full if full else g(i + 1)) > tol][:20])
    return L
def rate(L, r0, full, span=.002):      # the motion of one step, from the numbers themselves
    best_ = None; n = len(L); V = [(i, v) for i, s in enumerate(L, 1) for v in s.cand if i > n * .6]; C = set()
    for i, v in V: C.add(r0 + model_wrap(v - i * r0, full) / i)
    f = lambda r: sum(min(min((abs(model_wrap(v - i * r, full)) for v in s.cand), default=9), 3) for i, s in enumerate(L, 1)); r = min((c for c in C if abs(c - r0) < span * r0), key=f)
    return r
if __name__ == '__main__':
    T = R(1712, 1714); L = [(n,) + r for n in T for r in cells(n)]; S = [Num(n, k, p, l, c, 5 + 8 * b, 4) for b in range(3) for n, k, p, l, c in L]; one = 60 ** 3
    formula("the Moon's latitude", S, lambda i: asn(sn(5) * sn(i)) * one, 150, own=400); save('moon_latitude', S); remarks('moon_latitude')
    T = 2656; a = [Num(T, k, p, l, c, 3, 4) for k, p, l, c in cells(T)]; b = [Num(T, k, p, l, c, 7, 4) for k, p, l, c in cells(T)]; f = lambda i: acs(.5 / cs(i / 2)) * one
    for s, t in zip(a, b):      # the two numbers of a row make 180 degrees
        P = [(abs(x - f(s.k)), x) for x in s.cand if 180 * one - x in t.cand]; s.v, t.v = (min(P)[1], 180 * one - min(P)[1]) if P else (min(s.cand, key=lambda x: abs(x - f(s.k))), 0); s.src = t.src = 'c'
        if not P: t.v = 180 * one - s.v; remark(b, s.k, 'The two numbers of a row make 180 degrees; the copies have %s.' % ' and '.join(show(t, x) for x in t.cand)); print('   rays 1, row', s.k, show(s, s.v), 'second', show(t, t.v), 'copies', [show(t, x) for x in t.cand])
        elif min(P)[0] > 60 * 40: print('   rays 1, row', s.k, 'first', [show(s, x) for x in s.cand], 'second', [show(t, x) for x in t.cand], 'formula', show(s, int(round(f(s.k)))), show(t, int(round(180 * one - f(s.k)))))
    A1, B1 = a, b
    T = 2666; a = [Num(T, k, p, l, c, 3, 4) for k, p, l, c in cells(T)]; b = [Num(T, k, p, l, c, 7, 4) for k, p, l, c in cells(T)]
    formula('rays 2, first', a, lambda i: atn(tn(60) / cs(i / 2)) * one, 60 * 6); formula('rays 2, second', b, lambda i: asn(sn(i / 2) / 2) * one, 60)
    save('rays', A1 + B1 + a + b); remarks('rays')
    O = []; day = 0
    for a in range(2686, 2698, 2):      # six pages, two columns of days each
        L = [(n,) + r for n in (a, a + 1) for r in cells(n)]
        for g in (0, 7):
            for n, k, p, l, c in L:
                z = cl(c[g]) if g < len(c) else ''
                if not z or z == '"': continue
                day += 1; q = best.tab.num(z); O.append((n, k, p, l, c, g))
                if q != day: print('   day', day, 'is printed', z, q, 'P%04d row %d' % (n, k), 'manuscript', MS.get((p, l, g)))
    print('days', day)
    s1 = [Num(n, k, p, l, c, 2 + g, 3) for n, k, p, l, c, g in O]; s2 = [Num(n, k, p, l, c, 5 + g, 3) for n, k, p, l, c, g in O]; r1 = rate(s1, 3548.3, 10 ** 9); r2 = rate(s2, 9.856, 10 ** 9); print('a day: %.6f seconds of the Sun, %.6f seconds of time' % (r1, r2))
    formula('days, the Sun', s1, lambda i: i * r1, 1.6); formula('days, times', s2, lambda i: i * r2, 1.6); save('days_of_the_year', s1 + s2); remarks('days_of_the_year')
    L = [(n,) + r for n in range(2719, 2743) for r in cells(n)]; un = [108000, 3600, 60, 1]; full = 12 * 108000; S = []
    for nm, col, r0 in (('one', 2, 295.69), ('two', 6, 3844.04), ('three', 10, 49972.6), ('four', 14, 649642.6)):
        s = [Mix(n, k, p, l, c, col, un) for n, k, p, l, c in L]; r = rate(s, r0, full, .001); print('ends', nm, 'a day %.6f seconds, %.4f times the one before' % (r, r / (S[-1][1] if S else r))); 
        if nm == 'four':      # the page of the days 241 to 271: 3 signs for 9, 9 for 3, and so on, in both copies
            for x in s[240:271]: x.cand = {(v + full // 2) % full: w for v, w in x.cand.items()}; x.pv, x.mv = (None if v is None else (v + full // 2) % full for v in (x.pv, x.mv)); c0 = x.conv; x.conv = lambda z, c0=c0: (c0(z) + full // 2) % full
        formula('ends, ' + nm, s, lambda i: i * r, {'one': 3.3, 'two': 2.2, 'three': 3.3, 'four': 4.6}[nm], full); S.append((s, r))
        if nm == 'four':
            remark(s, range(241, 272), 'On this page both copies have the signs of the fourth column exchanged: 3 for 9, 9 for 3, and so on. The days before and after it are right.')
            for x in s[240:271]: x.src = 's'; x.pv, x.mv = (None if v is None else (v + full // 2) % full for v in (x.pv, x.mv))
    T = []
    for s, r in S:
        for x in s:
            y = Num.__new__(Num); y.n, y.k, y.c, y.w, y.src = x.n, x.k, x.c, x.w, x.src; y.cand = {back(x, v): w for v, w in x.cand.items()}; y.v, y.pv, y.mv = back(x, x.v), None if x.pv is None else back(x, x.pv), None if x.mv is None else back(x, x.mv); T.append(y)
    save('ends', T); remarks('ends')
