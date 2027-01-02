# -*- coding: utf-8 -*-
# Problem 1 for every whole n from 1 to 52: degrees of the factors of the quartic in p and of its auxiliary cubic.
# p (and with it x = 5 +- sqrt(25-p^2)) is reached with square roots alone exactly if the factor that has p as a root
# has degree 1 or 2, or degree 4 with an auxiliary cubic that has a rational root.
import sympy as sp, mpmath as mp
mp.mp.dps = 50
p, z = sp.symbols('p z')
def cubic(P):
    b, c, d, e = [sp.Integer(k) for k in sp.Poly(P, p).all_coeffs()[1:]]
    return sp.expand(z**3-c*z**2+(b*d-4*e)*z-b**2*e+4*c*e-d**2)
f = lambda t: (t+mp.sqrt(t))*(10-t+mp.sqrt(10-t))
special = []
for n in range(1, 53):
    P = p**4-(9+2*n)*p**2-2*n*p+n**2
    # bisection for x in (0,5]
    lo, hi = mp.mpf(0), mp.mpf(5)
    for _ in range(160):
        mid = (lo+hi)/2
        if f(mid) < n: lo = mid
        else: hi = mid
    pv = mp.sqrt(lo*(10-lo))
    fac = [sp.Poly(g, p) for g, k in sp.factor_list(P)[1]]
    vals = [abs(mp.polyval([mp.mpf(int(c)) for c in g.all_coeffs()], pv)) for g in fac]
    i = vals.index(min(vals)); assert vals[i] < mp.mpf(10)**-35
    R = cubic(P); rd = sorted(sp.Poly(g, z).degree() for g, k in sp.factor_list(R)[1])
    deg = fac[i].degree()
    square_only = deg in (1, 2) or (deg == 4 and 1 in rd)
    if square_only or len(fac) > 1: special.append((n, [g.as_expr() for g in fac], 'factor of p has degree', deg, 'cubic', rd, square_only))
for s in special: print(s)
print("n reached with square roots alone:", [s[0] for s in special if s[-1]])
P = p**4-69*p**2-60*p+900
print("n=30:", sp.factor_list(P)[1], cubic(P), sp.factor_list(cubic(P))[1])
# the numerical answer for n=30
lo, hi = mp.mpf(0), mp.mpf(5)
for _ in range(160):
    mid = (lo+hi)/2
    if f(mid) < 30: lo = mid
    else: hi = mid
print("n=30: parts", mp.nstr(lo, 8), mp.nstr(10-lo, 8))
# third problem
a = sp.symbols('a')
Q = a**4-20*a**2+a+95
b, c, d, e = 0, -20, 1, 95
R = sp.expand(z**3-c*z**2+(b*d-4*e)*z-b**2*e+4*c*e-d**2)
print("third:", sp.factor_list(Q)[1], R, sp.factor_list(R)[1], " possible rational roots of the cubic divide", sp.factorint(7601))
