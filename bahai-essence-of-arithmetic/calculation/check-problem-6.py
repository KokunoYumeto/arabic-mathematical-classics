# -*- coding: utf-8 -*-
# Problem 6: three squares in proportion whose sum is a square. Every step of the descent, tested.
from math import gcd, isqrt
import sympy as sp

a, b, d, p, q, r, s, k, M, N, G, H, u, v = sp.symbols('a b d p q r s k M N G H u v')
Z = lambda e: sp.expand(e) == 0

print("factorisation:", Z(a**4+a**2*b**2+b**4-(a**2+a*b+b**2)*(a**2-a*b+b**2)))

# the two factors are odd and coprime, one of them leaves 3 mod 4 when a and b are both odd
okc = okm = True
for A in range(1, 200):
    for B in range(1, 200):
        if gcd(A, B) != 1: continue
        f1, f2 = A*A+A*B+B*B, A*A-A*B+B*B
        if gcd(f1, f2) != 1: okc = False
        if A % 2 and B % 2 and 3 not in (f1 % 4, f2 % 4): okm = False
print("the two factors coprime:", okc, "; both odd -> one factor leaves 3 mod 4:", okm)

# m=(u+v)/2, n=(u-v)/2 with u^2=a^2+ab+b^2, v^2=a^2-ab+b^2, b=2d
U2 = a**2+a*(2*d)+(2*d)**2; V2 = a**2-a*(2*d)+(2*d)**2
print("mn=(u^2-v^2)/4 = ad:", Z((U2-V2)/4-a*d), "; m^2+n^2=(u^2+v^2)/2 = a^2+4d^2:", Z((U2+V2)/2-(a**2+4*d**2)))

# m=pq, n=rs, a=pr, d=qs
lhs = (p*q)**2+(r*s)**2-(p*r)**2-4*(q*s)**2
print("p^2(q^2-r^2)-s^2(4q^2-r^2) = m^2+n^2-a^2-4d^2:", Z(lhs-(p**2*(q**2-r**2)-s**2*(4*q**2-r**2))))

# q^2-r^2=k s^2, 4q^2-r^2=k p^2
e1 = k*s**2; e2 = k*p**2
# 3q^2 = e2-e1 ; 3r^2 = e2-4 e1
print("3q^2 = (4q^2-r^2)-(q^2-r^2) = k(p^2-s^2):", Z((4*q**2-r**2)-(q**2-r**2)-3*q**2))
print("3r^2 = (4q^2-r^2)-4(q^2-r^2):", Z((4*q**2-r**2)-4*(q**2-r**2)-3*r**2), " = k(p^2-4s^2)")
print("printed: 3r^2 = k(p^2-2s^2).  Difference to the right one:", sp.expand(k*(p**2-2*s**2)-(e2-4*e1)))

# the four values of k
for kk in (1, 3, -1, -3):
    Q2 = sp.Rational(kk, 3)*(p**2-s**2); R2 = sp.Rational(kk, 3)*(p**2-4*s**2)
    print(f"k={kk:2d}: q^2 = {sp.expand(Q2)},  r^2 = {sp.expand(R2)};  4q^2-p^2-r^2 = {sp.expand(4*Q2-p**2-R2)};  4s^2-p^2-r^2 = {sp.expand(4*s**2-p**2-R2)}")
# k=1: 4q^2 = p^2+r^2 ; k=-3: 4s^2 = p^2+r^2 ; k=3: p^2-s^2=q^2, p^2-4s^2=r^2 ; k=-1:
q_, r_ = sp.symbols('q_ r_')
print("k=-1 from the definitions: r^2-q^2 = s^2 and r^2-4q^2 = p^2")

# with the printed 3r^2=k(p^2-2s^2), would the next lines follow?
for kk in (1, 3, -1, -3):
    R2w = sp.Rational(kk, 3)*(p**2-2*s**2)
    print(f"   with the printed formula, k={kk:2d}: r^2 = {sp.expand(R2w)}")

# the last step
print("G^2+GH+H^2=(M+N)^2 when G^2+H^2=M^2+N^2 and GH=2MN:", Z((M**2+N**2)+2*M*N-(M+N)**2), Z((M**2+N**2)-2*M*N-(M-N)**2))

# P odd, P^2-Q^2 and P^2-4Q^2 squares -> Q even? test by remainders after division by 8 (and 4)
bad = []
for P in range(1, 16, 2):
    for Q in range(1, 16, 2):           # Q odd
        if (P*P-4*Q*Q) % 8 in (0, 1, 4) : bad.append((P, Q))
print("Q odd possible mod 8 for P^2-4Q^2 a square? ", bool(bad), " (P^2-4Q^2 leaves", {(P*P-4*Q*Q) % 8 for P in range(1,16,2) for Q in range(1,16,2)}, ")")

# GH=Q is smaller than ab: ab=2ad=2pqrs; Q=s (k=3) or Q=q (k=-1)
print("ab = 2pqrs:", Z((p*r)*(2*q*s)-2*p*q*r*s), " and Q is s or q, so Q <= ab/2")

# the four-number lemma with q, r coprime AND p, s coprime, on real data: for random m,n,a,d with mn=ad, gcd(a,d)=1
import random
random.seed(1)
okl = okps = True
for _ in range(20000):
    A = random.randint(1, 400); DD = random.randint(1, 400)
    if gcd(A, DD) != 1: continue
    prod = A*DD
    divs = [i for i in range(1, isqrt(prod)+1) if prod % i == 0]
    mm = random.choice(divs); nn = prod//mm
    P = gcd(mm, A); Q = mm//P; R = A//P; S = nn//R if nn % R == 0 else None
    if S is None or Q*S != DD or R*S != nn or gcd(Q, R) != 1: okl = False
    if S is not None and gcd(P, S) != 1: okps = False
print("four-number lemma with gcd(q,r)=1:", okl, "; gcd(p,s)=1 follows from gcd(a,d)=1:", okps)

# without gcd(p,s)=1 the step to k would not follow: example
# brute force for the theorem
found = []
for A in range(1, 1500):
    for B in range(1, A+1):
        if gcd(A, B) == 1:
            t = A**4+A*A*B*B+B**4
            if isqrt(t)**2 == t: found.append((A, B))
print("a^4+a^2b^2+b^4 a square, a<1500:", found)
found = []
for P in range(1, 4000, 2):
    for Q in range(1, P//2+1):
        x = P*P-Q*Q
        if isqrt(x)**2 == x:
            y = P*P-4*Q*Q
            if isqrt(y)**2 == y: found.append((P, Q))
print("P^2-Q^2 and P^2-4Q^2 both squares, P<4000:", found)
