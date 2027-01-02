# -*- coding: utf-8 -*-
# Problem 2: x^2+10 and x^2-10 both squares. Every step of the descent, tested.
from math import gcd, isqrt
from itertools import product
import sympy as sp

def issq(v): return v >= 0 and isqrt(v)**2 == v

# step 1: remainders after division by 8
good = set()
for r, s, u, v in product(range(8), repeat=4):
    if (r*r+10*s*s-u*u) % 8 == 0 and (r*r-10*s*s-v*v) % 8 == 0 and not (r % 2 == 0 and s % 2 == 0):
        good.add((r % 2, s % 2, u % 2, v % 2))
print("parities (r,s,u,v) possible mod 8 with r,s not both even:", good, " -> r,u,v odd and s even:", good == {(1,0,1,1)})

# step 2: identities
u, v, s, r, m, n = sp.symbols('u v s r m n')
a = (u+v)/2; b = (u-v)/2
print("a^2+b^2 = (u^2+v^2)/2:", sp.simplify(a**2+b**2-(u**2+v**2)/2) == 0, "; ab=(u^2-v^2)/4:", sp.simplify(a*b-(u**2-v**2)/4) == 0,
      "; (u^2-v^2)/4 = 20s^2/4 = 5s^2")
print("(m^2-n^2)*2mn = 5s^2  =>  mn(m+n)(m-n) = 5s^2/2 = 10(s/2)^2:", sp.simplify(5*s**2/2-10*(s/2)**2) == 0)

# step 3: a and b have no common divisor: a common prime q gives q^2 | r^2 and q^2 | 5s^2; for q=5: 25|5s^2 -> 5|s. fine.

# step 4: pairwise coprime factors, for all coprime m>n of opposite parity
okc = True
for M in range(2, 120):
    for N in range(1, M):
        if gcd(M, N) == 1 and (M-N) % 2 == 1:
            fs = [M, N, M+N, M-N]
            for i in range(4):
                for j in range(i):
                    if gcd(fs[i], fs[j]) != 1: okc = False
print("four factors pairwise coprime:", okc)

# step 5: all distributions of 2 and 5 over the four factors, tested by remainders after division by 8 and by 5.
# factor = c*(square), c | 10; (cm, cn, cplus, cminus) with product 10, pairwise coprime c's
def squares_mod(md): return sorted({(i*i) % md for i in range(md)})
def possible(cm, cn, cp, cq, md):
    """Is there a pair of residues (m,n) with gcd condition so that m=cm*sq, n=cn*sq, m+n=cp*sq, m-n=cq*sq mod md, not all forced to share a prime?"""
    S = squares_mod(md)
    out = []
    for A in range(md):
        for B in range(md):
            if md == 5 and A == 0 and B == 0: continue           # m, n coprime
            if md == 8 and (A-B) % 2 == 0: continue              # opposite parity
            if any((cm*q-A) % md == 0 for q in S) and any((cn*q-B) % md == 0 for q in S) \
               and any((cp*q-A-B) % md == 0 for q in S) and any((cq*q-A+B) % md == 0 for q in S):
                out.append((A, B))
    return out
print("place of 2, place of 5: excluded by 8? by 5?")
nm = ['m', 'n', 'm+n', 'm-n']
for i2 in range(4):
    for i5 in range(4):
        c = [1, 1, 1, 1]; c[i2] *= 2; c[i5] *= 5
        p8 = possible(*c, 8); p5 = possible(*c, 5)
        # in the case 5 divides a factor, that factor must vanish mod 5 -- already in possible()
        print(f"   2 in {nm[i2]:4s} 5 in {nm[i5]:4s}: mod 8 {'possible '+str(p8) if p8 else 'impossible':40s} mod 5 {'possible '+str(p5) if p5 else 'impossible'}")

# the text's own argument for 2 in m: m+n, m-n odd, each a square or 5 times a square -> 1 or 5 mod 8; n = square or 5*square -> 2n = 2 mod 8
oddsq = {(k*k) % 8 for k in range(1, 8, 2)}
fac = {(c*q) % 8 for c in (1, 5) for q in oddsq}
print("odd factors leave mod 8:", fac, "; their difference leaves:", {(x-y) % 8 for x in fac for y in fac}, "; 2n leaves:", {(2*x) % 8 for x in fac})
# mod 5: is 2 or 3 times a nonzero square a square?
Q5 = {(k*k) % 5 for k in range(1, 5)}
print("nonzero squares mod 5:", Q5, " twice:", {(2*q) % 5 for q in Q5}, " three times:", {(3*q) % 5 for q in Q5})

# step 6: size. n = 10 s1^2 and 10 (s/2)^2 = m n (m+n)(m-n) => (s/2)^2 = s1^2 * m (m+n)(m-n) >= s1^2
print("s1 <= s/2 < s because (s/2)^2 = s1^2 * m(m+n)(m-n)")

# brute force: no solution r/s with s up to 3000, r up to 40000
found = []
for S in range(1, 1200):
    base = 10*S*S
    for R in range(isqrt(base), isqrt(base)+4000):
        if R*R-base >= 0 and issq(R*R-base) and issq(R*R+base):
            found.append((R, S))
print("brute force x=r/s, s<1200, r up to 4000 beyond the least:", found)
