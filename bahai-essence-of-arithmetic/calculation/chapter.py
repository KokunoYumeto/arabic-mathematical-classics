# -*- coding: utf-8 -*-
"""chapter.py : every statement of the chapter "The seven problems today", calculated again after the reading of 2 January 2027.  Claude Opus 5.6 at effort max"""
from fractions import Fraction as F
from math import isqrt, gcd
import sympy as sp
def root(q):
    q = F(q)
    if q < 0: return None
    a, b = isqrt(q.numerator), isqrt(q.denominator); return F(a, b) if a*a == q.numerator and b*b == q.denominator else None
p, n, x, X, Y, s, t, a = sp.symbols('p n x X Y s t a')
print('1. (x+sqrt x)(y+sqrt y)=n, x+y=10: p^2(10+2p)=(n-p-p^2)^2 is', sp.expand((n-p-p**2)**2 - p**2*(10+2*p)))
def resolvent(c2, c1, c0): z = sp.symbols('z'); return sp.Poly(z**3 - c2*z**2 - 4*c0*z + (4*c2*c0 - c1**2), z)      # for p^4+c2 p^2+c1 p+c0
ok = []
for N in range(1, 53):
    P = sp.Poly(p**4 - (9+2*N)*p**2 - 2*N*p + N*N, p); fac = [f for f, _ in P.factor_list()[1]]; lo = [r for r in P.nroots(n=30) if abs(sp.im(r)) < 1e-20 and 0 < sp.re(r) <= 5 and abs(sp.re(r)*sp.sqrt(10+2*sp.re(r)) - (N-sp.re(r)-sp.re(r)**2)) < 1e-15]
    assert len(lo) == 1, (N, lo)
    f = next(g for g in fac if abs(g.eval(lo[0])) < 1e-15); d = f.degree()
    R = resolvent(-(9+2*N), -2*N, N*N); easy = d <= 2 or (d == 4 and any(g.degree() == 1 for g, _ in R.factor_list()[1]))
    if easy: ok.append((N, str(f.as_expr())))
for N in (1, 5, 7, 8, 20):      # squaring lets in a second root; only the one with p^2+p<n will do
    R = sorted(float(sp.re(r)) for r in sp.Poly(p**4-(9+2*N)*p**2-2*N*p+N*N, p).nroots() if abs(sp.im(r)) < 1e-12 and sp.re(r) > 0); print('   n =', N, 'positive roots', ['%.4f%s' % (r, '' if r*r+r < N else ' (false)') for r in R], 'a second one below 5 while n < 30-10*sqrt5 = %.4f' % (30-10*5**.5))
print('   whole numbers up to 52 for which square roots are enough:', ok); q = sp.N(5 - sp.sqrt(25 - sp.Poly(p**4-69*p**2-60*p+900, p).nroots()[0]**2)); print('   30: roots p', [sp.N(r, 8) for r in sp.Poly(p**4-69*p**2-60*p+900, p).nroots()], 'resolvent', sp.factor_list(resolvent(-69, -60, 900).as_expr())[1])
print('3. roots of a^4-20a^2+a+95:', [sp.N(r, 8) for r in sp.Poly(a**4-20*a**2+a+95, a).nroots()], 'resolvent', sp.factor_list(resolvent(-20, 1, 95).as_expr())[1])
print('7. s^2+t^2=(st-4)^2 with x=(st-4)/2: u^2-(x^2+x+2) =', sp.factor(sp.expand(((s+t)/2)**2 - (((s*t-4)/2)**2 + (s*t-4)/2 + 2)) - sp.Rational(1, 4)*(s**2+t**2-(s*t-4)**2)), '; v^2-(x^2-x-2) =', sp.factor(sp.expand(((s-t)/2)**2 - (((s*t-4)/2)**2 - (s*t-4)/2 - 2)) - sp.Rational(1, 4)*(s**2+t**2-(s*t-4)**2)))
print('   as an equation for t:', sp.collect(sp.expand((s*t-4)**2 - s**2 - t**2), t)); w = (s**2-1)*t - 4*s; print('   w^2-(s^4-s^2+16) is a multiple of it:', sp.factor(sp.expand(w**2 - (s**4-s**2+16)) / sp.expand((s*t-4)**2 - s**2 - t**2)))
W = sp.symbols('W'); XX = 2*(W+s**2)-1; print('   Y^2-X(X+9)(X-7) with Y=2sX, W^2=s^4-s^2+16:', sp.expand(sp.expand((2*s*XX)**2 - XX*(XX+9)*(XX-7)).subs(W**3, W*(s**4-s**2+16)).subs(W**2, s**4-s**2+16)))
other = lambda S, T: 8*S/(S*S-1) - T; ex = lambda S, T: (S*T-4)/2
def good(z): return root(z*z+z+2) is not None and root(z*z-z-2) is not None
S, T = F(4), F(0); chain = [ex(S, T)]
for k in range(8):
    if k % 2 == 0: T = other(S, T)
    else: S = other(T, S)
    chain.append(ex(S, T)); assert good(chain[-1])
print('   chain from -2:', [str(z) if len(str(z)) < 40 else '%.4f' % z for z in chain]); S, T = F(15, 8), F(1); assert S*S+T*T == (S*T-4)**2; print('   from', ex(S, T), 'to', ex(S, other(S, T)), good(ex(S, other(S, T))))
add_ = lambda P, Q: None
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    m = (3*x1*x1 + 4*x1 - 63)/(2*y1) if P == Q else (y2-y1)/(x2-x1); x3 = m*m - 2 - x1 - x2; return (x3, -(y1 + m*(x3-x1)))
def back(P):
    A, B = P
    if A == 0: return None
    S = B/(2*A)
    if S*S == 1: return None
    K = (A+1)/2 - S*S; T = (K+4*S)/(S*S-1); z = (S*T-4)/2; assert good(z), P; return z
G = (F(-1), F(8)); print('   (-1,8) leads to', back(G), '; points left out:', [(A, B) for A in range(-9, 200) for B in range(-4000, 4001) if B*B == A*(A+9)*(A-7) and (A == 0 or back((F(A), F(B))) is None)])
M = {}; Q = None
for k in range(1, 41): Q = add(Q, G); M[k] = back(Q); M[-k] = back((Q[0], -Q[1]))
Q3 = add(add(G, G), G); print('   twice:', add(G, G), 'three times:', Q3); pos = sorted({z for z in M.values() if z and z > 0}, key=lambda z: z.denominator); print('   positive ones among 80 multiples:', len(pos), [str(z) for z in pos[:4]], ['%.4f' % z for z in pos[:6]])
print('   nearest to 34/15 among them:', sorted('%.6f' % z for z in pos if z != F(34, 15) and abs(z - F(34, 15)) < .4))
