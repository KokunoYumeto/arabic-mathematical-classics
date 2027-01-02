# -*- coding: utf-8 -*-
# Every formula and number of the notes P001-P060, and of the passages they hang on.
from fractions import Fraction as F
from math import gcd, lcm, isqrt
import sympy as sp

def show(tag, ok, extra=""):
    print(("ok   " if ok else "WRONG"), tag, extra)

def bal(n):
    r = n % 9
    return 9 if r == 0 else r

def zero(e):
    return sp.expand(sp.simplify(e)) == 0

a, b, c, d, e, f, n, r, s, t, x, h, D = sp.symbols('a b c d e f n r s t x h D', positive=True)

# P003
show("P003 half the sum of 1/2 and 3/2", (F(1,2)+F(3,2))/2 == 1)
show("P003 neighbours of ten", (9+11)/2 == 10 == (8+12)/2)
# P004
parts = lambda m: [k for k in range(1, m) if m % k == 0]
show("P004 6,12,10", (sum(parts(6)), sum(parts(12)), sum(parts(10))) == (6, 16, 8))
nine = range(2, 11)
show("P004 11 no ninth-fraction, no root", all(11 % k for k in nine) and isqrt(11)**2 != 11)
show("P004 9 has fraction and root", any(9 % k == 0 for k in nine) and isqrt(9)**2 == 9)
show("P004 10 has a half, no root", 10 % 2 == 0 and isqrt(10)**2 != 10)
# P011
show("P011 balance 28028", bal(28028) == 2 and 2+8+0+2+8 == 20)
# P015 / P017
show("P015 270753-29872", 270753-29872 == 240881, str(270753-29872))
show("P017 balances", (bal(270753)-bal(29872)) == bal(240881), f"{bal(270753)} {bal(29872)} {bal(240881)}")
# P018
show("P018 a:ab=1:b", zero(a/(a*b)-1/b))
show("P018 1/2:1/6=1:1/3", F(1,2)/F(1,6) == 1/F(1,3))
# P019
show("P019 40*500", 40*500 == 20*1000 and 30*40 == 12*100)
# rules
show("P022", zero(10*a-a*(10-b)-a*b)); show("P022 ex", 90-18 == 72)
show("P023", zero(10*(a+b-10)+(10-a)*(10-b)-a*b)); show("P023 ex", 50+6 == 56)
show("P024", zero(10*(a+c)-(10-a)*c-a*(10+c))); show("P024 ex", 8*14 == 120-8 == 112)
show("P025 as printed in the note (+a)", zero(10*(10+a+b)+a-(10+a)*(10+b)), "difference rhs-lhs = "+str(sp.factor(sp.expand(10*(10+a+b)+a-(10+a)*(10+b)))))
show("P025 with +ab", zero(10*(10+a+b)+a*b-(10+a)*(10+b)))
show("P025 ex", 12*13 == 150+6)
show("P026 ", zero(10*n/2-5*n)); show("P026 ex", 17*50 == 850 and 16*5 == 80 and F(17,2)*100 == 850)
show("P027", zero(10*(10*t+b+a*t)+a*b-(10+a)*(10*t+b))); show("P027 ex", 12*26 == 312 == 10*(26+4)+12)
show("P028", zero(10*(n+n/2)-15*n)); show("P028 ex", 24*15 == 360 and 25*150 == 3750)
show("P029", zero(10*t*(10*t+a+b)+a*b-(10*t+a)*(10*t+b))); show("P029 ex", 23*25 == 575 == 28*2*10+15)
show("P030", zero(10*(s*(10*t+b)+a*t)+a*b-(10*s+a)*(10*t+b))); show("P030 ex", 2*34+3*3 == 77 and 770+12 == 782 == 23*34)
show("P031", zero(((a+b)/2)**2-((a-b)/2)**2-a*b)); show("P031 ex", 24*36 == 900-36 == 864)
show("P032", 25*12 == 100*F(12,4) and 25*13 == 325 and F(13,4) == F(3)+F(1,4))
show("P033", 25*16 == 400)
show("P034/35", 5*62043 == 310215 and 500*62043 == 31021500, str(5*62043))
show("P036/37", 62374*207 == 12911418 and bal(62374) == 4 and bal(207) == 9 and bal(36) == 9 and bal(12911418) == 9)
# P039 long division
num = "975741"; cur = int(num[:2]); q = ""; log = []
pos = 2
while True:
    k = cur//53; rem = cur-53*k; log.append((cur, k, rem)); q += str(k)
    if pos >= len(num): break
    cur = rem*10+int(num[pos]); pos += 1
print("     P039", log, q)
show("P039", 975741 == 53*18410+11 and int(q) == 18410)
show("P040", bal(bal(18410)*bal(53)+bal(11)) == bal(975741))
# P042
ff = r/(2*a+1)
show("P042 N-(a+f)^2=f(1-f)", zero(a**2+r-(a+ff)**2-ff*(1-ff)))
# P043
show("P043 steps", 12-9 == 3 and 381-5*65 == 56 and 5672-8*708 == 8 and 358**2+8 == 128172 and 2*358+1 == 717 == 708+8+1)
show("P044", bal(bal(358)**2+8) == bal(128172))
# P045
show("P045", 9 % 3 == 0 and gcd(4,6) == 2 and gcd(4,9) == 1)
show("P046", 11*13 == 143)
# P048
seq = [2*3];
L = 2
steps = []
for k in range(3, 11):
    L = lcm(L, k); steps.append(L)
print("     P048 lcm steps (3..10):", steps)
show("P048", steps == [6, 12, 60, 60, 420, 840, 2520, 2520])
show("P049", lcm(10,12) == 60 and 60 % 8 != 0 and lcm(8,10,12) == 120 and 5*8*7*9 == 2520)
show("P050", 4*7*9*10 == 2520 == 7*360 == 30*12*7)
# P051, P052
show("P051", F(9,4) == F(2)+F(1,4) and F(33,5) == 6+F(3,5) and 4+F(1,21) == F(85,21))
show("P052 passage: 15 quarters = 3 1/4", F(15,4) == 3+F(1,4), "15/4 = "+str(F(15,4))+" = 3 3/4")
show("P053", F(1,2)+F(1,3)+F(1,4) == 1+F(1,12) and F(1,6)+F(1,3) == F(1,2) and F(1,2)+F(1,3)+F(1,6) == 1 and 2*F(3,5) == 1+F(1,5))
show("P055", F(1,3)-F(1,4) == F(1,2)*F(1,6))
show("P056", F(13,5)*4 == F(52,5) == 10+F(2,5) and F(3,4)*7 == 5+F(1,4))
show("P057", F(5,2)*F(10,3) == F(50,6) == 8+F(1,3) and F(9,4)*F(5,6) == F(45,24) == 1+F(7,8) and F(3,4)*F(5,7) == F(15,28) == F(1,2)+F(1,28))
show("P058", F(21,4)/3 == F(7,4) and 3/F(21,4) == F(4,7) and F(2,6)/F(1,6) == 2)
show("P059", F(3)+F(5,7) == F(26,7) and F(26,7)/2 == 1+F(6,7), f"sqrt(3.5)={float(sp.sqrt(sp.Rational(7,2))):.6f}  13/7={13/7:.6f}")
show("P060", F(5,7) == (5+F(5,7))/8 and F(5,7) == (4+F(2,7))/6)
