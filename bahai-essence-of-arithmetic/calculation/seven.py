# -*- coding: utf-8 -*-
"""seven.py : the seven problems of the conclusion, calculated.  Claude Opus 5.6 at effort max, 2 January 2027"""
from fractions import Fraction as F
from math import isqrt,gcd
import sympy as sp
def sq(q):
    q=F(q)
    if q<0: return None
    a,b=isqrt(q.numerator),isqrt(q.denominator); return F(a,b) if a*a==q.numerator and b*b==q.denominator else None
p,n,a,x=sp.symbols('p n a x')
print('--- 1: x+y=10, (x+sqrt x)(y+sqrt y)=n')
P=p**4-(9+2*n)*p**2-2*n*p+n**2
for N in (24,30,40,50): print('n =',N,sp.factor_list(P.subs(n,N))[1],[sp.N(r,8) for r in sp.Poly(P.subs(n,N),p).nroots()])
f=lambda t:(t+t**.5)*((10-t)+(10-t)**.5); m=max((f(i/10000),i/10000) for i in range(0,100001)); print('largest n',m, '5+sqrt5 squared',(5+5**.5)**2)
def resolvent(c3,c2,c1,c0): y=sp.symbols('y'); return sp.Poly(y**3-c2*y**2+(c3*c1-4*c0)*y-(c3**2*c0-4*c2*c0+c1**2),y)
for N in (30,40,50): r=resolvent(0,-(9+2*N),-2*N,N*N); print('  resolvent cubic for n =',N,sp.factor_list(r.as_expr())[1], 'discriminant a square?',sq(int(sp.discriminant(P.subs(n,N),p))) )
print('irreducible over Q(n)?',sp.factor(P))
print('--- 2: x^2+10, x^2-10'); L=[]
for d in range(1,2000):
    for c in range(1,40*d):
        if c*c-10*d*d<0: continue
        if gcd(c,d)==1 and isqrt(c*c-10*d*d)**2==c*c-10*d*d and isqrt(c*c+10*d*d)**2==c*c+10*d*d: L.append((c,d))
    if d>300: break
print('found',L)
print('--- 3: a^4-20a^2+a+95'); Q=a**4-20*a**2+a+95; print(sp.factor(Q),[sp.N(r,12) for r in sp.Poly(Q,a).nroots()]); r=resolvent(0,-20,1,95); print('resolvent',sp.factor(r.as_expr()),'disc',sp.factorint(int(sp.discriminant(Q,a))))
for r in sp.Poly(Q,a).nroots():
    if abs(sp.im(r))<1e-9 and r>0 and 10-r**2>0: print('   Zayd',r**2,'Amr',(10-r**2)**2,'check',10-sp.sqrt((10-r**2)**2)-r**2, 5-r-(10-r**2)**2)
print('--- 5: x^3-8x^2-20x+100'); C=x**3-8*x**2-20*x+100; print(sp.factor(C),[sp.N(r,12) for r in sp.Poly(C,x).nroots()],'disc',sp.factorint(int(sp.discriminant(C,x))))
for r in sp.Poly(C,x).nroots():
    if 0<r<10: print('   parts',r,10-r,'sum of quotients',r/(10-r)+(10-r)/r)
print('--- 6: a^4+a^2b^2+b^4'); print([(i,j) for i in range(1,1500) for j in range(1,i) if gcd(i,j)==1 and isqrt(i**4+i*i*j*j+j**4)**2==i**4+i*i*j*j+j**4])
print('--- 7: x^2+x+2, x^2-x-2'); S=[]
for d in range(1,1500):
    for c in range(-12*d,12*d+1):
        if gcd(c,d)!=1: continue
        A=c*c+c*d+2*d*d; B=c*c-c*d-2*d*d
        if B>=0 and isqrt(A)**2==A and isqrt(B)**2==B: S.append((F(c,d),F(isqrt(A),d),F(isqrt(B),d)))
for s in S: print('  ',s[0],'roots',s[1],s[2])
