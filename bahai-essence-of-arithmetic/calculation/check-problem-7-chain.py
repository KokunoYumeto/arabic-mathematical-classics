# -*- coding: utf-8 -*-
# Problem 7 by school algebra: s=u+v, t=u-v  ->  st=2x+4, s^2+t^2=4x^2=(st-4)^2.
# For a given s this is quadratic in t: (s^2-1)t^2-8st+16-s^2=0, the two roots add up to 8s/(s^2-1).
from fractions import Fraction as F
from math import isqrt
import sympy as sp

s, t = sp.symbols('s t')
print("(st-4)^2-s^2-t^2 =", sp.collect(sp.expand((s*t-4)**2-s**2-t**2), t))

def sqF(v):
    if v < 0: return None
    n, d = v.numerator, v.denominator
    p, q = isqrt(n), isqrt(d)
    return F(p, q) if p*p == n and q*q == d else None

def other(s_, t_):
    return 8*s_/(s_*s_-1)-t_

def chain(s_, t_, n):
    out = []
    for i in range(n):
        x = (s_*t_-4)/2
        u, v = (s_+t_)/2, (s_-t_)/2
        assert u*u == x*x+x+2 and v*v == x*x-x-2
        out.append((x, s_, t_))
        s_, t_ = other(s_, t_), s_        # keep the new one, change the other
    return out

for name, st in (("from -2 (s=4,t=0)", (F(4), F(0))), ("from -17/16 (s=15/8,t=1)", (F(15,8), F(1)))):
    print(name)
    # first step: keep s (=4 resp. 15/8) and change t
    for x, a, b in chain(*st, 8):
        txt = str(x)
        print("   x =", txt if len(txt) < 70 else txt[:60]+"...", f"= {float(x):.6f}", "" if len(txt) > 70 else f"   s={a}  t={b}")
print("check by hand: s=4: 8*4/15 - 0 =", F(32,15), "-> x =", (4*F(32,15)-4)/2)
print("check by hand: s=15/8: 15/((225-64)/64)-1 =", F(15)/F(161,64)-1, "-> x =", (F(15,8)*F(799,161)-4)/2)
# -2 itself
x = F(-2); print("x=-2:", x*x+x+2, x*x-x-2)
# the point (-1,8) from 34/15 with both roots negative, (63,504) with both positive
for sg in (1, -1):
    u, v = sg*F(46,15), sg*F(14,15); S, T = u+v, u-v
    w = (S*S-1)*T-4*S; X = 2*(w+S*S)-1; print("34/15, sign", sg, ": s,t,w =", S, T, w, " (X,Y) =", X, 2*S*X)
for sg in (1, -1):
    u, v = sg*F(46,15), -sg*F(14,15); S, T = u+v, u-v
    w = (S*S-1)*T-4*S; X = 2*(w+S*S)-1; print("34/15, signs", sg, -sg, ": s,t,w =", S, T, w, " (X,Y) =", X, 2*S*X)
# integer points with s^2=1 and X=0: the exceptions of the way back
for X in range(-9, 400):
    v_ = X*(X+9)*(X-7)
    if v_ >= 0 and isqrt(v_)**2 == v_:
        Y = isqrt(v_); print("  whole point", (X, Y), " s =", (F(Y, 2*X) if X else None))
