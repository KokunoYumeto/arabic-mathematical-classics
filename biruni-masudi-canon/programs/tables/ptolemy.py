# -*- coding: utf-8 -*-
"""ptolemy.py: the equations of the planets after the Almagest, to be laid beside al-Biruni's tables: distance of the epicycle's center, equation of center, equation of anomaly at mean, greatest, and least distance, minutes of interpolation.
Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, math, sys, statistics as st; from pathlib import Path
r2 = math.radians; dg = math.degrees; R = 60
def rho(k, e, e2=None):      # distance of the center of the epicycle, mean argument k from the apogee, equant at 2e
    e2 = e2 or 2 * e; k = r2(k); d = e2 - e; ec = -d * math.cos(k) + math.sqrt(R * R - (d * math.sin(k)) ** 2); return math.hypot(ec * math.cos(k) + e2, ec * math.sin(k)), dg(math.atan2(ec * math.sin(k), ec * math.cos(k) + e2))
def center(k, e, e2=None): return k - rho(k, e, e2)[1]
def anomaly(a, r, d): a = r2(a); return dg(math.atan2(r * math.sin(a), d + r * math.cos(a)))
gr = lambda r, d: dg(math.asin(r / d))
def minutes(k, e, r, e2=None):
    d = rho(k, e, e2)[0]; m = gr(r, R)
    return 60 * (m - gr(r, d)) / (m - gr(r, R + e)) if d > R else -60 * (gr(r, d) - m) / (gr(r, R - e) - m)
def col(g, c):
    f = lambda s: sum(int(x) * 60 ** (len(s.split()) - 1 - i) for i, x in enumerate(s.split())) / 60
    return [(f(r[4]), r) for r in csv.reader(open(Path(__file__).with_name('groups') / (g + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r[2] == str(c)]
PAR = {'saturn': (3 + 25 / 60, 6.5), 'jupiter': (2.75, 11.5), 'mars': (6, 39.5), 'venus': (1.25, 43 + 10 / 60)}
if __name__ == '__main__':
    for nm in sys.argv[1:] or PAR:
        e, r = PAR[nm]; g = 'equation_' + nm
        # which parameters? least mean distance
        def res(c, f): return [(v - f(i)) * 60 for i, (v, _) in enumerate(col(g, c), 1)]
        F = {3: lambda i, e=e: center(i, e), 5: lambda i, e=e, r=r: abs(minutes(i, e, r)), 9: lambda i, r=r: anomaly(i, r, R), 7: lambda i, e=e, r=r: anomaly(i, r, R) - anomaly(i, r, R + e), 11: lambda i, e=e, r=r: anomaly(i, r, R - e) - anomaly(i, r, R)}
        def best(c, P, mk):
            return min((st.mean(min(abs(x), 6) for x in res(c, mk(*p))), p) for p in P)
        E = [e + d / 60 for d in range(-20, 21)]; RR = [r + d / 60 for d in range(-20, 21)]
        b3 = best(3, [(x,) for x in E], lambda x: lambda i: center(i, x)); b9 = best(9, [(x,) for x in RR], lambda x: lambda i: anomaly(i, x, R)); print('##', nm, 'center: e %.3f (mean distance %.2f)' % (b3[1][0], b3[0]), '| anomaly: r %.3f (%.2f)' % (b9[1][0], b9[0]), '| Ptolemy e %.3f r %.3f' % (e, r))
        e1, r1 = b3[1][0], b9[1][0]
        G = {3: lambda i: center(i, e1), 5: lambda i: abs(minutes(i, e1, r1)), 9: lambda i: anomaly(i, r1, R), 7: lambda i: anomaly(i, r1, R) - anomaly(i, r1, R + e1), 11: lambda i: anomaly(i, r1, R - e1) - anomaly(i, r1, R)}
        for c in (3, 5, 7, 9, 11):
            q = res(c, G[c]); m = st.median(abs(x) for x in q); far = [(i + 1, round(x)) for i, x in enumerate(q) if abs(x) > max(4, 5 * m)]; print('   column', c, 'median distance %.1f' % m, 'far:', far[:40])
