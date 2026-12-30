# -*- coding: utf-8 -*-
"""g_linear.py: mean motions: every number is (days) times (motion of one day), or a starting place and that. The motion of a day is found from the whole table; then every number is compared with it.
Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, statistics as st, sys; import rel; from rel import *
W = 7; ONE = 60 ** 6; FULL = 360 * ONE; ALL = {}; RATE = {}
def nums(tables, col, w=W, rows=None):      # numbers of a column through several tables, in order
    out = []
    for n in tables:
        for k, p, l, c in cells(n):
            if rows and k not in rows: continue
            if col - 1 + w <= len(c): out.append(Num(n, k, p, l, c, col, w))
    return out
def cand(s): return list(s.cand) or []
def wrap(x, full=FULL): return (x + full / 2) % full - full / 2
def fit(name, seqs, r0, full=FULL, one=ONE, lim=60, show=14):
    """seqs: list of (kind, [Num], [days], starting place: 0, a number of degrees, or None if unknown) from the shortest time to the longest; r0: motion of a day in degrees, roughly.
    In every table the motion (and the starting place) is taken that agrees with most numbers to three units of the last place; the numbers that do not agree are those that are wrong."""
    r = r0 * one; res = []
    for kind, L, D, start in seqs:
        best_ = None; mx = max(D)
        def inl(rr, b, tol=2.6): return sum(any(abs(wrap(v - b - d * rr, full)) <= tol for v in s.cand) for s, d in zip(L, D))
        if start is not None:
            b = start * one; C = {r}
            for s, d in zip(L, D):
                if d >= mx / 8:
                    for v in s.cand: C.add(r + wrap(v - b - d * r, full) / d)
            best_ = max(((inl(q, b), -abs(q - r), q, b) for q in C))
        else:
            P = [(v, d) for s, d in zip(L, D) for v in s.cand]; C = []
            for v, d in P:
                b = v - d * r; C.append((inl(r, b), 0, r, b))
                for v2, d2 in P:
                    if d2 - d >= mx / 2: q = r + wrap(v2 - v - (d2 - d) * r, full) / (d2 - d); C.append((inl(q, v - d * q), -abs(q - r), q, v - d * q))
            best_ = max(C)
        rr, b = best_[2], best_[3]
        for _ in range(3):      # the middle of those that agree
            I = [(d, wrap(v - b - d * rr, full)) for s, d in zip(L, D) for v in s.cand if abs(wrap(v - b - d * rr, full)) <= 3]
            if start is not None: u = sum(d * d for d, _ in I); rr += sum(d * e for d, e in I) / u if u else 0
            elif len(I) > 2: mx_, my = sum(d for d, _ in I) / len(I), sum(e for _, e in I) / len(I); u = sum((d - mx_) ** 2 for d, _ in I); q = sum((d - mx_) * (e - my) for d, e in I) / u if u else 0; rr += q; b += my - q * mx_
        res.append((kind, L, D, b, rr, inl(rr, b))); r = rr if inl(rr, b) >= len(L) * .5 and kind != 'months' else r
    RATE[name] = r / one; cnt = collections.Counter(); neither = []; dist = []; print('%-22s one day %.12f' % (name, r / one), '| agree to three units:', ', '.join('%s %d of %d (%.12f)' % (k, m, len(L), q / one) for k, L, D, b, q, m in res))
    for kind, L, D, b, rr, m in res:
        for s, d in zip(L, D):
            want = (b + d * rr) % full; C = sorted(s.cand, key=lambda v: (abs(wrap(v - want, full)), v != s.mv)); e = wrap(C[0] - want, full) if C else None
            if C and abs(e) <= lim: s.v, s.src = C[0], 'c'; dist.append(abs(e))
            else: s.v, s.src = int(round(want)) % int(full) + (max((v // int(full) for v in s.cand), default=0) * int(full) if full == FULL else 0), 'r'; neither.append((kind, s, d, e))
            z = 'neither' if s.src == 'r' else 'both' if s.pv == s.mv else 'manuscript' if s.v == s.mv else 'print' if s.v == s.pv else 'mixed'; cnt[z] += 1
        ALL.setdefault(name, []).extend(L)
    print('     ', dict(cnt), 'usual distance %.1f' % (st.median(dist) if dist else -1))
    for kind, s, d, e in neither[:show]: print('      %s P%04d row %d col %d: print %s manuscript %s -> %s' % (kind, s.n, s.k, s.c, s.pv is not None and split(s.pv, s.w), s.mv is not None and split(s.mv, s.w), split(s.v, s.w)))
    return r
MON = [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330]; MON8 = MON[:8] + [x + 5 for x in MON[8:]]      # with the five days after Aban
Y30 = [365 * y for y in range(1, 31)]; C15 = [10950 * k for k in range(15)]; D60 = list(range(60))      # the day that is running: one less has passed
if __name__ == '__main__':
    for nm, col, r0 in (('Sun, argument', 2, .98563), ('Sun, apogee', 9, 1 / 69.3 / 365)):
        fit(nm, [('days', nums((1596, 1597, 1598, 1599), col), D60, 0), ('months', nums((1593,), col), MON8, 0), ('years', nums((1594, 1595), col), Y30, 0), ('collected', nums((1592,), col), C15, None)], r0)
    for nm, col, r0 in (('Moon, mean place', 2, 13.17639), ('Moon, anomaly', 9, 13.06499)):
        fit(nm, [('days', nums((1678, 1679, 1680, 1681), col), D60, 0), ('months', nums((1675,), col), MON8, 0), ('years', nums((1676, 1677), col), Y30, 0), ('collected', nums((1674,), col), C15, None)], r0)
    fit('Moon, Head', [('days', nums((1706, 1707), 2) + nums((1706, 1707), 10), D60, 120), ('months', nums((1705,), 2), MON8, 0), ('years', nums((1704, 1705), 10), Y30, 0), ('collected', nums((1704,), 2, rows=range(1, 16)), C15, None)], -.0529539)
    for nm, a, r0 in (('Saturn, mean place', 2363, .03350), ('Jupiter, mean place', 2380, .08312), ('Mars, mean place', 2398, .52407), ('Venus, anomaly', 2416, .61652), ('Mercury, anomaly', 2434, 3.10670)):
        fit(nm, [('days', nums((a + 2,), 2) + nums((a + 2,), 10) + nums((a + 3,), 2) + nums((a + 3,), 10), D60, 0), ('months', nums((a,), 10, rows=range(1, 13)), MON8, 0), ('years', nums((a + 1,), 2) + nums((a + 1,), 10), Y30, 0), ('collected', nums((a,), 2), C15, None)], r0, show=40)
    [save('mean_' + ''.join(x for x in nm.lower() if x.isalpha()), L) for nm, L in ALL.items()]
