# -*- coding: utf-8 -*-
# Problems 1, 3 and 5: equations, numerical answers, and whether square roots reach the answer.
import sympy as sp
from sympy import Rational as R
import mpmath as mp
mp.mp.dps = 40
p, n, x, a, y, z = sp.symbols('p n x a y z')

print("== PROBLEM 1 ==")
# (x+sqrt x)(10-x+sqrt(10-x)) = n,  p = sqrt(x(10-x)),  (sqrt x + sqrt(10-x))^2 = 10+2p
# p^2 + p + p*S = n with S^2 = 10+2p
E = sp.expand((n-p-p**2)**2 - p**2*(10+2*p))
print("derived :", sp.collect(E, p))
given = sp.expand(p**4-(9-2*n)*p**2-2*n*p+n**2)
right = sp.expand(p**4-(9+2*n)*p**2-2*n*p+n**2)
print("derived - printed :", sp.factor(sp.expand(E-given)), "   derived - with (9+2n):", sp.expand(E-right))
print("check at x=1 (n=24, p=3): printed gives", given.subs({n:24,p:3}), ", with (9+2n) gives", right.subs({n:24,p:3}))
f = lambda t: (t+mp.sqrt(t))*(10-t+mp.sqrt(10-t))
print("f(0)=", f(mp.mpf(0)), " f(1)=", f(mp.mpf(1)), " f(5)=", f(mp.mpf(5)), " (5+sqrt5)^2=", (5+mp.sqrt(5))**2)
# monotone on [0,5]?
vals = [f(mp.mpf(i)/200) for i in range(0, 1001)]
print("increasing on [0,5]:", all(vals[i] < vals[i+1] for i in range(1000)))
for N in (24, 30, 52):
    t = mp.findroot(lambda t: f(t)-N, 2)
    print(" n =", N, " x =", mp.nstr(t, 12), " other part", mp.nstr(10-t, 12), " p =", mp.nstr(mp.sqrt(t*(10-t)), 15),
          " quartic there:", mp.nstr(mp.polyval([1, 0, -(9+2*N), -2*N, N*N], mp.sqrt(t*(10-t))), 5))

def resolvent(P, v):
    """Classical resolvent cubic of a monic quartic v^4+b v^3+c v^2+d v+e, roots a1a2+a3a4"""
    c4, b_, c_, d_, e_ = sp.Poly(P, v).all_coeffs()
    assert c4 == 1
    return sp.expand(z**3 - c_*z**2 + (b_*d_-4*e_)*z - b_**2*e_ + 4*c_*e_ - d_**2)

print("n=30: quartic", right.subs(n, 30), " factors over Q:", sp.factor_list(right.subs(n, 30)))
rc = resolvent(right.subs(n, 30), p)
print("   resolvent cubic:", rc, " factors:", sp.factor_list(rc), " discriminant of the quartic:", sp.factorint(sp.discriminant(right.subs(n,30), p)))

# For which whole n from 1 to 52 do square roots alone suffice?
ok = []
for N in range(1, 53):
    P = right.subs(n, N)
    fac = sp.factor_list(P)[1]
    t = mp.findroot(lambda t: f(t)-N, 2 if N > 3 else 0.2)
    pv = mp.sqrt(t*(10-t))
    # which factor has pv as a root
    best = min(fac, key=lambda g: abs(mp.polyval([mp.mpf(int(c)) if c.is_Integer else mp.mpf(c.p)/c.q for c in sp.Poly(g[0], p).all_coeffs()], pv)))
    deg = sp.Poly(best[0], p).degree()
    if deg in (1, 2):
        ok.append((N, str(best[0]))); continue
    if deg == 4:
        r = sp.factor_list(resolvent(P, p))[1]
        if any(sp.Poly(g[0], z).degree() == 1 for g in r):
            ok.append((N, 'quartic, resolvent has a rational root'))
print("whole n from 1 to 52 reached by square roots alone:", ok)

print()
print("== PROBLEM 3 ==")
Q = sp.expand((10-a**2)**2-(5-a))
print("derived:", Q)
print("factors over Q:", sp.factor_list(Q), " rational roots:", [q for q in sp.roots(Q, a) if q.is_rational])
roots = mp.polyroots([1, 0, -20, 1, 95], maxsteps=200, extraprec=200)
for rt in roots:
    A = mp.re(rt); Zayd = A**2; Amr = 5-A
    good = abs(mp.im(rt)) < 1e-20 and A >= 0 and Amr >= 0 and abs(10-mp.sqrt(Amr)-Zayd) < 1e-20 if Amr >= 0 else False
    print("  a =", mp.nstr(rt, 12), " Zayd a^2 =", mp.nstr(Zayd, 12), " Amr 5-a =", mp.nstr(Amr, 12), " satisfies both:", good)
rc = resolvent(Q, a)
print("resolvent cubic:", rc, " factors:", sp.factor_list(rc))

print()
print("== PROBLEM 5 ==")
eq = sp.expand(sp.numer(sp.together(x/(10-x)+(10-x)/x-x)))
print("derived numerator:", eq, " -> with sign:", sp.Poly(eq, x).all_coeffs())
C = x**3-8*x**2-20*x+100
print("x^3+100-(8x^2+20x):", sp.factor_list(C))
for rt in mp.polyroots([1, -8, -20, 100]):
    rt = mp.re(rt)
    print("  x =", mp.nstr(rt, 12), " other part:", mp.nstr(10-rt, 12), " quotients:", mp.nstr(rt/(10-rt), 10), mp.nstr((10-rt)/rt, 10),
          " sum:", mp.nstr(rt/(10-rt)+(10-rt)/rt, 12))
print("2.8784+7.1216 =", 2.8784+7.1216, "  2.8784+7.2116 =", 2.8784+7.2116)
