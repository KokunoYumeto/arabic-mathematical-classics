# -*- coding: utf-8 -*-
# Second reading: every formula and step of chapter.txt.
from fractions import Fraction as F
from math import isqrt, gcd, sqrt
import sympy as sp, mpmath as mp
mp.mp.dps = 40
def show(t, ok, extra=""): print(("ok    " if ok else "WRONG ")+t, extra)
def sq(v):
    if v < 0: return None
    a, b = isqrt(v.numerator), isqrt(v.denominator)
    return F(a, b) if a*a == v.numerator and b*b == v.denominator else None

print("== FIRST ==")
p, n, x, s, t, X, Y, u, v = sp.symbols('p n x s t X Y u v')
E = sp.expand((n-p-p**2)**2-p**2*(10+2*p)); show("quartic", sp.expand(E-(p**4-(9+2*n)*p**2-2*n*p+n**2)) == 0)
f = lambda q: (q+mp.sqrt(q))*(10-q+mp.sqrt(10-q))
# do all roots p in (0,5] of the quartic give an answer?
bad = []
for N in range(1, 53):
    rts = [mp.re(r) for r in mp.polyroots([1, 0, -(9+2*N), -2*N, N*N], maxsteps=300, extraprec=300) if abs(mp.im(r)) < mp.mpf(10)**-25]
    for r in rts:
        if 0 < r <= 5:
            q = 5-mp.sqrt(25-r*r)
            if abs(f(q)-N) > mp.mpf(10)**-15: bad.append((N, mp.nstr(r, 6), 'x='+mp.nstr(q, 6), 'product '+mp.nstr(f(q), 6), 'p^2+p='+mp.nstr(r*r+r, 6)))
print("roots p between 0 and 5 that the squaring has brought in and that give no answer:", bad)
print("   they occur up to n = 30-10 sqrt 5 =", mp.nstr(30-10*mp.sqrt(5), 8))

print("== SECOND ==")
show("odd squares leave after division by 8:", {k*k % 8 for k in range(1, 64, 2)} == {1}, str({k*k % 8 for k in range(1, 64, 2)}))
show("squares mod 8, mod 5", {k*k % 8 for k in range(8)} == {0, 1, 4} and {k*k % 5 for k in range(5)} == {0, 1, 4})
show("s odd: 2,3,6", {(r*r+10*q*q) % 8 for r in range(8) for q in range(1, 8, 2)} == {2, 3, 6})
# s1 divides s/2: (s/2)^2 = s1^2 * r1^2 * (m+n)(m-n), all squares
print("s/2 = s1*r1*sqrt(m+n)*sqrt(m-n), so s1 divides s/2: follows from mn(m+n)(m-n)=10(s/2)^2 with m=r1^2, n=10 s1^2")

print("== THIRD, FIFTH ==")
print([mp.nstr(r, 6) for r in mp.polyroots([1, 0, -20, 1, 95], maxsteps=200, extraprec=200)], [mp.nstr(r, 7) for r in mp.polyroots([1, -8, -20, 100])])

print("== SIXTH ==")
q, r, k, M, NN, G, H, a, b, d = sp.symbols('q r k M N G H a b d')
show("3q^2, 3r^2", sp.expand((4*q**2-r**2)-(q**2-r**2)-3*q**2) == 0 and sp.expand((4*q**2-r**2)-4*(q**2-r**2)-3*r**2) == 0)
show("last step", sp.expand((M**2+NN**2)+2*M*NN-(M+NN)**2) == 0 and sp.expand((M**2+NN**2)-2*M*NN-(M-NN)**2) == 0)

print("== SEVENTH ==")
gb = sp.groebner([u**2-(x**2+x+2), v**2-(x**2-x-2)], u, v, x, order='grevlex')
S, T = u+v, u-v
show("s^2+t^2=(st-4)^2 and x=(st-4)/2", gb.reduce(sp.expand(S**2+T**2-(S*T-4)**2))[1] == 0 and gb.reduce(sp.expand(2*x-(S*T-4)))[1] == 0)
quad = sp.Poly(sp.expand((s*t-4)**2-s**2-t**2), t); c2, c1, c0 = quad.all_coeffs()
print("   quadratic for t:", sp.factor(c2), "t^2 +", c1, "t +", sp.factor(c0), "; sum of the roots:", sp.simplify(-c1/c2))
show("sum of the roots as printed 8s/(s^2+1)", sp.simplify(-c1/c2-8*s/(s**2+1)) == 0)
show("s=4,t=0 -> t=32/15, x=34/15", 8*F(4)/(16-1)-0 == F(32,15) and (4*F(32,15)-4)/2 == F(34,15), "  (with s^2+1 one would get t=32/17, x="+str((4*F(32,17)-4)/2)+", "+str([sq(((4*F(32,17)-4)/2)**2+(4*F(32,17)-4)/2+2)])+")")
show("s=15/8,t=1 -> 799/161, 6833/2576", 8*F(15,8)/(F(225,64)-1)-1 == F(799,161) and (F(15,8)*F(799,161)-4)/2 == F(6833,2576))
for z in (F(34,15), F(-2), F(-17,16), F(6833,2576), F(17960310536258,1746035171231)):
    show("answer "+str(z), sq(z*z+z+2) is not None and sq(z*z-z-2) is not None)
W = (S**2-1)*T-4*S; XX = 2*(W+S**2)-1; YY = 2*S*XX
show("point on the curve", gb.reduce(sp.expand(YY**2-XX*(XX+9)*(XX-7)))[1] == 0)
# back: generic point, s=Y/(2X): use Y^2 = X(X+9)(X-7)
s_ = Y/(2*X); w_ = (X+1)/2-s_**2; t_ = (w_+4*s_)/(s_**2-1)
e1 = sp.together((s_*t_-4)**2-s_**2-t_**2); num = sp.numer(e1)
rem = sp.rem(sp.Poly(sp.expand(num), Y), sp.Poly(Y**2-X*(X+9)*(X-7), Y))
show("way back: s^2+t^2=(st-4)^2 for every point", sp.simplify(rem.as_expr()) == 0)
show("way back leads to w=(s^2-1)t-4s", sp.simplify((s_**2-1)*t_-4*s_-w_) == 0)
# exceptions
print("   X=0 or s^2=1: X^2-2X-63 =", sp.factor(X**2-2*X-63), "->", [(q0, q1, q1**2 == q0*(q0+9)*(q0-7)) for q0, q1 in ((9, 18), (9, -18), (-7, 14), (-7, -14), (0, 0))])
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
P = (F(-1), F(8)); R3 = add(P, add(P, P))
show("3P", R3 == (F(-2209,289), F(60536,4913)))
def back(Q):
    s0 = Q[1]/(2*Q[0]); w0 = (Q[0]+1)/2-s0*s0; t0 = (w0+4*s0)/(s0*s0-1); return (s0*t0-4)/2
show("(-1,8) belongs to 34/15", back(P) == F(34,15))
# the last paragraph: multiples near (-1,8), with floating numbers
Pm = (mp.mpf(-1), mp.mpf(8)); R = None; near = []
mp.mp.dps = 400
Pm = (mp.mpf(-1), mp.mpf(8))
for k_ in range(1, 400):
    R = add(R, Pm)
    dist = mp.sqrt((R[0]+1)**2+(R[1]-8)**2)
    if k_ > 1 and dist < mp.mpf('0.35'): near.append((k_, mp.nstr(R[0], 6), mp.nstr(R[1], 6), 'x='+mp.nstr(back(R), 7)))
print("multiples of (-1,8) up to 400 that come near it:", near[:8], " 34/15 =", mp.nstr(mp.mpf(34)/15, 7))
print("odd multiples on the closed loop -9<=X<=0, even ones on X>=7:", end=" ")
R = None; good = True
for k_ in range(1, 200):
    R = add(R, Pm); good &= (-9 <= R[0] <= 0) if k_ % 2 else (R[0] >= 7)
print(good)
