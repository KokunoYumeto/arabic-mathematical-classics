# -*- coding: utf-8 -*-
# Problem 7: x^2+x+2 and x^2-x-2 both squares.
from fractions import Fraction as F
from math import isqrt, gcd
import sympy as sp

def sqF(v):
    """rational square root or None"""
    if v < 0: return None
    n, d = v.numerator, v.denominator
    a, b = isqrt(n), isqrt(d)
    return F(a, b) if a*a == n and b*b == d else None

def sol(x): return sqF(x*x+x+2), sqF(x*x-x-2)

print("== the three printed solutions and Nesselmann's ==")
for x in (F(34,15), F(-17,16), F(6833,2576), F(17960310536258,1746035171231)):
    print("  x =", x, "=", float(x), " roots:", sol(x))
print("  34/15 = 2 4/15:", F(34,15) == 2+F(4,15), "; 1156/225+34/15+2 =", F(1156,225)+F(34,15)+2, " ; 1156/225-34/15-2 =", F(1156,225)-F(34,15)-2)

print("== the way to the curve ==")
u, v, x, s, t, w, X, Y = sp.symbols('u v x s t w X Y')
# work with parametrisation-free identities: reduce modulo u^2=x^2+x+2, v^2=x^2-x-2
G = sp.groebner([u**2-(x**2+x+2), v**2-(x**2-x-2)], u, v, x, order='grevlex')
S = u+v; T = u-v
W = (S**2-1)*T-4*S
XX = 2*(W+S**2)-1; YY = 2*S*XX
print("  st = 2x+4:", G.reduce(sp.expand(S*T-(2*x+4)))[1] == 0, "; s^2+t^2=4x^2:", G.reduce(sp.expand(S**2+T**2-4*x**2))[1] == 0)
print("  w^2 = s^4-s^2+16:", G.reduce(sp.expand(W**2-(S**4-S**2+16)))[1] == 0)
print("  Y^2 = X(X+9)(X-7):", G.reduce(sp.expand(YY**2-XX*(XX+9)*(XX-7)))[1] == 0)

print("== group law on Y^2 = X(X+9)(X-7) = X^3+2X^2-63X ==")
A2, A4 = 2, -63
O = None
def on(P): return P is None or P[1]**2 == P[0]**3+A2*P[0]**2+A4*P[0]
def neg(P): return None if P is None else (P[0], -P[1])
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if P[1] == -Q[1]: return None
        l = (3*P[0]**2+2*A2*P[0]+A4)/(2*P[1])
    else:
        l = (Q[1]-P[1])/(Q[0]-P[0])
    x3 = l*l-A2-P[0]-Q[0]
    return (x3, l*(P[0]-x3)-P[1])
def mul(k, P):
    if k < 0: return mul(-k, neg(P))
    R = None
    while k:
        if k & 1: R = add(R, P)
        P = add(P, P); k >>= 1
    return R
P = (F(-1), F(8))
print("  P on curve:", on(P))
for k in range(1, 7):
    R = mul(k, P); print("  ", k, "P =", tuple(str(c) for c in R), on(R))
print("  3P as printed:", mul(3, P) == (F(-2209,289), F(60536,4913)))

# torsion: 2-torsion (0,0), (-9,0), (7,0); others?
T2 = [None, (F(0),F(0)), (F(-9),F(0)), (F(7),F(0))]
# integer points with Y^2 | disc (Nagell-Lutz) and finite order
disc = sp.discriminant(X**3+2*X**2-63*X, X)
print("  discriminant of the cubic:", disc, sp.factorint(disc))
tors = list(T2)
for yy in sp.divisors(int(disc)):
    if int(disc) % (yy*yy): continue
    for xx in range(-9, 2000):
        if xx**3+2*xx*xx-63*xx == yy*yy:
            Q = (F(xx), F(yy)); R = Q; o = 1
            while R is not None and o < 13: R = add(R, Q); o += 1
            if R is None:
                tors += [Q, neg(Q)]
                print("   torsion point", (xx, yy), "order", o)
print("  torsion points found:", [None if q is None else (str(q[0]), str(q[1])) for q in tors])

print("== back from the curve to x ==")
def back(Q):
    """X,Y -> s=Y/(2X), w=(X+1)/2-s^2, t=(w+4s)/(s^2-1), u=(s+t)/2, v=(s-t)/2, x=(st-4)/2"""
    if Q is None or Q[0] == 0: return None
    s_ = Q[1]/(2*Q[0])
    if s_*s_ == 1: return None
    w_ = (Q[0]+1)/2-s_*s_
    t_ = (w_+4*s_)/(s_*s_-1)
    u_, v_ = (s_+t_)/2, (s_-t_)/2
    x_ = (s_*t_-4)/2
    assert u_*u_ == x_*x_+x_+2 and v_*v_ == x_*x_-x_-2
    return x_, u_, v_

def forth(x_, u_, v_):
    s_ = u_+v_; w_ = (s_*s_-1)*(u_-v_)-4*s_
    XX_ = 2*(w_+s_*s_)-1
    return (XX_, 2*s_*XX_)

seen = {}
for k in range(-9, 10):
    for T_ in tors:
        Q = add(mul(k, P), T_)
        b = back(Q)
        if b is None: continue
        assert sol(b[0])[0] is not None and sol(b[0])[1] is not None
        assert forth(*b) == Q
        seen.setdefault(b[0], []).append((k, None if T_ is None else (int(T_[0]), int(T_[1]))))
hgt = lambda q: max(abs(q.numerator), q.denominator)
print("  solutions x from kP+torsion, |k|<=9, by height:")
for q in sorted(seen, key=hgt)[:16]:
    print("    ", q, f"= {float(q):.6f}", " from", seen[q][:4])
pos = [q for q in sorted(seen, key=hgt) if q > 0]
print("  positive ones first:", [str(q) for q in pos[:6]])
print("  number of points that give the same x:", sorted({len(z) for z in seen.values()}))
# which real component / sign: x>=2 or x<=-1 is forced by x^2-x-2>=0
print("  x^2-x-2>=0 means x>=2 or x<=-1;  values above 2:", len(pos), " below -1:", len(seen)-len(pos))
