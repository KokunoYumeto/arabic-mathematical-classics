# -*- coding: utf-8 -*-
# 1. All points of y^2 = x^3-5211x+31050 (x=9X+6) with x=a/b^2, |a|,b^2 <= 56416: smallest canonical height?  -> P generates E(Q) modulo torsion.
# 2. Independent: direct search for s=m/n with m^4-m^2n^2+16n^4 a square, up to 4000, gives all x of small height.
# 3. Signs of the roots for many multiples of P.
from fractions import Fraction as F
from math import isqrt, gcd, log
import numpy as np

A2, A4 = 2, -63
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if P[1] == -Q[1]: return None
        l = (3*P[0]**2+2*A2*P[0]+A4)/(2*P[1])
    else: l = (Q[1]-P[1])/(Q[0]-P[0])
    x3 = l*l-A2-P[0]-Q[0]
    return (x3, l*(P[0]-x3)-P[1])
def canon(P, it=7):
    Q = P
    for i in range(it):
        Q = add(Q, Q)
        if Q is None: return 0.0
    H = max(abs(Q[0].numerator), Q[0].denominator)
    return (H.bit_length()*log(2))/2/4**it

LIM = 56416
pts = []
mods = [64, 63, 65, 11, 17, 19, 23]
sqm = {m: np.isin(np.arange(m), np.unique((np.arange(m)**2) % m)) for m in mods}
a = np.arange(-LIM, LIM+1, dtype=np.int64)
for b in range(1, isqrt(LIM)+1):
    mask = np.ones(a.size, bool)
    for m in mods:
        am = a % m; b2 = (b*b) % m; b4 = (b2*b2) % m; b6 = (b4*b2) % m
        v = (am*am % m*am - 5211 % m*am % m*b4 + 31050 % m*b6) % m
        mask &= sqm[m][v]
    for aa in a[mask]:
        aa = int(aa)
        if gcd(aa, b) != 1: continue
        v = aa**3-5211*aa*b**4+31050*b**6
        if v >= 0 and isqrt(v)**2 == v:
            pts.append((F(aa, b*b), F(isqrt(v), b**3)))
res = []
for xx, yy in pts:
    X = (xx-6)/9; Y = yy/27
    assert Y*Y == X*(X+9)*(X-7)
    res.append((round(canon((X, Y)), 5), str(X), str(Y)))
res.sort()
print("points found:", len(res))
for r in res[:16]: print("  ", r)
print("smallest positive canonical height:", min(r[0] for r in res if r[0] > 1e-3), " (height of P = 0.3731); a proper divisor of P would have at most", 0.37315/9)

def sqF(v):
    if v < 0: return None
    n, d = v.numerator, v.denominator
    p, q = isqrt(n), isqrt(d)
    return F(p, q) if p*p == n and q*q == d else None
sols = set()
N = 4000
n = np.arange(1, N+1, dtype=object)
import itertools
# vector test in int64 by residues, exact afterwards
ni = np.arange(1, N+1, dtype=np.int64)
for m in range(0, N+1):
    mask = np.ones(N, bool)
    for md in mods:
        mm = m % md; nn = ni % md
        v = (mm**4 - mm*mm % md*(nn*nn % md) + 16*(nn*nn % md)*(nn*nn % md)) % md
        mask &= sqm[md][v]
    for nn in ni[mask]:
        nn = int(nn)
        if gcd(m, nn) != 1: continue
        v = m**4-m*m*nn*nn+16*nn**4; w = isqrt(v)
        if w*w != v: continue
        s = F(m, nn)
        if s*s == 1:
            ts = [F(15, 8)/s]
        else:
            ts = [(4*s+e*F(w, nn*nn))/(s*s-1) for e in (1, -1)]
        for t in ts:
            x = (s*t-4)/2
            assert sqF(x*x+x+2) is not None and sqF(x*x-x-2) is not None
            sols.add(x)
print("all x that come from s=m/n with m,n<=4000:", sorted(sols, key=lambda q: max(abs(q.numerator), q.denominator)))

# signs
def backx(Q):
    if Q is None or Q[0] == 0: return None
    s = Q[1]/(2*Q[0])
    if s*s == 1: return None
    w = (Q[0]+1)/2-s*s
    return (s*(w+4*s)/(s*s-1)-4)/2
P = (F(-1), F(8)); R = None; signs = {}
for k in range(1, 41):
    R = add(R, P)
    for sg in (1, -1):
        x = backx((R[0], sg*R[1]))
        if x is not None: signs[sg*k] = (x > 0)
print("k with positive root, |k|<=40:", sorted(k for k in signs if signs[k]), " count", sum(signs.values()), "of", len(signs))
