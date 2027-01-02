# -*- coding: utf-8 -*-
"""seventh.py : problem 7.  u^2=x^2+x+2, v^2=x^2-x-2.  With s=u+v, t=u-v: st=2x+4, s^2+t^2=4x^2, so (s^2-1)t^2-8st+16-s^2=0, w^2=s^4-s^2+16 with w=(s^2-1)t-4s; X=2(w+s^2)-1, Y=2sX on E: Y^2=X(X+9)(X-7).
Claude Opus 5.6 at effort max, 2 January 2027"""
from fractions import Fraction as F
from math import isqrt
def add(P,Q):   # Y^2=X^3+2X^2-63X
    if P is None: return Q
    if Q is None: return P
    (x1,y1),(x2,y2)=P,Q
    if x1==x2:
        if y1+y2==0: return None
        l=(3*x1*x1+4*x1-63)/(2*y1)
    else: l=(y2-y1)/(x2-x1)
    x3=l*l-2-x1-x2; return (x3,l*(x1-x3)-y1)
def mul(k,P):
    R=None
    for _ in range(k): R=add(R,P)
    return R
on=lambda P: P is None or P[1]**2==P[0]*(P[0]+9)*(P[0]-7)
def back(P):      # point of E -> x
    X,Y=P
    if X==0: return None
    s=Y/(2*X); w=(X+1)/2-s*s
    if s*s==1: return None
    assert w*w==s**4-s*s+16
    t=(w+4*s)/(s*s-1); x=(s*t-4)/2; u=(s+t)/2; v=(s-t)/2
    assert u*u==x*x+x+2 and v*v==x*x-x-2,(x,u,v); return x
P=(F(-1),F(8)); assert on(P)
T=[None,(F(0),F(0)),(F(-9),F(0)),(F(7),F(0))]
for k in range(1,9):
    Q=mul(k,P); print(k,Q)
S={}
for k in range(-6,7):
    Q=mul(abs(k),P); Q=Q if k>=0 or Q is None else (Q[0],-Q[1])
    for i,t in enumerate(T):
        R=add(Q,t)
        if R is None: continue
        try: x=back(R)
        except ZeroDivisionError: x=None
        if x is not None: S.setdefault(x,[]).append((k,i))
L=sorted(S,key=lambda q:(q.denominator,abs(q.numerator)))
for x in L[:16]: print(x,float(x),S[x][:3])
# integral torsion search: points of E with integral X up to a bound
print('integral points',[(X,isqrt(X*(X+9)*(X-7))) for X in range(-9,20000) if X*(X+9)*(X-7)>=0 and isqrt(X*(X+9)*(X-7))**2==X*(X+9)*(X-7)])
