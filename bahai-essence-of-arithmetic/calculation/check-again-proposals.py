# -*- coding: utf-8 -*-
# Numbers used in the proposals of found_e.tsv
from fractions import Fraction as F
import mpmath as mp, sympy as sp
mp.mp.dps = 30
f = lambda q: (q+mp.sqrt(q))*(10-q+mp.sqrt(10-q))
print("first problem, n=5:")
for r in mp.polyroots([1, 0, -19, -10, 25], maxsteps=200, extraprec=200):
    r = mp.re(r)
    if 0 < r <= 5:
        q = 5-mp.sqrt(25-r*r)
        print("   p =", mp.nstr(r, 6), " parts", mp.nstr(q, 5), mp.nstr(10-q, 6), " product", mp.nstr(f(q), 6), " p^2+p =", mp.nstr(r*r+r, 5))
# exactly one true root for every n, and the false one only up to 30-10 sqrt 5; p^2+p<n separates them
ok = True
for i in range(1, 5236):
    N = mp.mpf(i)/100
    rts = [mp.re(r) for r in mp.polyroots([1, 0, -(9+2*N), -2*N, N*N], maxsteps=400, extraprec=400) if abs(mp.im(r)) < mp.mpf(10)**-12] if i % 97 == 0 else None
    if rts is None: continue
    inside = [r for r in rts if 0 < r <= 5]
    good = [r for r in inside if r*r+r < N]
    ok &= len(good) == 1 and abs(f(5-mp.sqrt(25-good[0]**2))-N) < mp.mpf(10)**-8 and (len(inside) == 2) == (N < 30-10*mp.sqrt(5))
print("   p^2+p<n picks out the right root, two roots in (0,5] only below 7.639:", ok)
s, t, X = sp.symbols('s t X')
# w^2 = s^4-s^2+16 follows from the quadratic; then (X+9)(X-7)=4 s^2 X
w = (s**2-1)*t-4*s
print("w^2-(s^4-s^2+16) = (s^2-1)*[the quadratic]:", sp.expand(w**2-(s**4-s**2+16)-(s**2-1)*((s**2-1)*t**2-8*s*t+16-s**2)) == 0)
ww = (X+1)/2-s**2
print("w^2=s^4-s^2+16 with w=(X+1)/2-s^2  <=>  (X+9)(X-7)=4s^2X:", sp.expand(4*(ww**2-(s**4-s**2+16))-((X+9)*(X-7)-4*s**2*X)) == 0)
# twice and three times (-1,8)
print("tangent in (-1,8): slope", F(3-4-63, 16), " Y=4-4X; X(X+9)(X-7)-(4-4X)^2 =", sp.factor(X*(X+9)*(X-7)-(4-4*X)**2))
m = F(52, 17); x3 = m*m-2+1-16; print("line through (-1,8) and (16,60): slope", m, " third X", x3, " Y", 8+m*(x3+1))
# octagon: four corners
s0 = sp.symbols('s0', positive=True); print("four corners of the octagon:", sp.simplify(4*(s0/sp.sqrt(2))**2/2))
# with 'odd square 1 or 4' the step with 2n breaks down
fac = {c*q % 8 for c in (1, 5) for q in (1, 4)}
print("if odd squares could leave 1 or 4: factors leave", fac, " differences", sorted({(a-b) % 8 for a in fac for b in fac}), " 2n leaves", sorted({2*a % 8 for a in fac}))
x = F(30, 17); print("x=30/17:", x*x+x+2, x*x-x-2)
# 86 new note: eye height against full height
print("well of 5 times 1.70 m, eye at 1.60 m: short by", round(5*(1.70-1.60), 2), "m")
print("153:", 15*15, 10*10+10*10, 20*20, 10*10+15*15)
