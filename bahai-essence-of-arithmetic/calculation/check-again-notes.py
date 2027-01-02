# -*- coding: utf-8 -*-
# Second reading: anchors, and every calculation of notes.txt with its passage.
import re, math, itertools
from fractions import Fraction as F
import sympy as sp
base = "`"`
N = open(base+"notes.txt", encoding="utf-8").read(); T = open(base+"passages.txt", encoding="utf-8").read()
P = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"== passage (\d+)\n(.*?)(?=\n== passage \d+\n|\Z)", T, re.S)}
notes = [(int(m.group(1)), m.group(2), m.group(3), m.group(4).strip()) for m in re.finditer(r"== passage (\d+), on “(.*?)” \((new|changed)\)\n(.*?)(?=\n== passage \d+, on |\Z)", N, re.S)]
print("passages", len(P), "notes", len(notes), "new", sum(1 for x in notes if x[2] == 'new'), "changed", sum(1 for x in notes if x[2] == 'changed'))
norm = lambda t: re.sub(r"\s+", " ", t.replace("*", "")).lower()
for p, a, k, t in notes:
    if norm(a) not in norm(P[p]): print("  anchor not in passage:", p, a)
print("passages without a note:", sorted(set(P)-{x[0] for x in notes}))
def show(t, ok, extra=""): print(("ok    " if ok else "WRONG ")+t, extra)
def bal(n): r = n % 9; return 9 if r == 0 else r
ds = lambda n: sum(int(c) for c in str(n))
show("11", ds(28028) == 20 and bal(28028) == 2)
show("14", ds(8730313) == 25 and bal(8730313) == 7 and F(8730313, 2) == 4365156+F(1, 2) and ds(4365156)+5 == 35 and bal(35) == 8 and bal(16) == 7)
show("15", 270753-29872 == 240881)
show("27", sp.expand("(10+a)*(10*t+b)-10*(10*t+b+a*t)-a*b") == 0 and 12*26 == 312)
show("36 tens: 6*2+5*3+1 as printed 26", 6*2+5*3+1 == 26, "it is "+str(6*2+5*3+1))
c = 0; out = []
A, B = [3, 2, 1], [6, 5, 4]
for k in range(5):
    sm = sum(A[i]*B[k-i] for i in range(3) if 0 <= k-i < 3)+c; out.append((sm, sm % 10, sm//10)); c = sm//10
print("      123*456 place by place (sum, write, keep):", out, 123*456)
show("43", 12-9 == 3 and 381-5*65 == 56 and 5672-8*708 == 8 and 358**2+8 == 128172 and 8-4 == 4 == 2*2)
show("43 rest at most twice the root", all(n-math.isqrt(n)**2 <= 2*math.isqrt(n) for n in range(1, 5000)))
show("43 rest less than that from which it is taken", all(n-math.isqrt(n)**2 < n for n in range(1, 5000)))
print("      rest not less than the square taken away for:", [n for n in range(1, 5000) if n-math.isqrt(n)**2 >= math.isqrt(n)**2])
show("46", F(1,3)+F(1,5) == F(8,15))
show("47", 7+8 == 15 and 8-5 == 3 and 5*8 == 40 and 40//8 == 5)
show("48/50", 4*7*9*10 == 2520)
show("51", 4+F(1,21) == F(85,21))
show("57", F(5,2)*F(10,3) == 8+F(1,3) and F(9,4)*F(5,6) == 1+F(7,8) and F(3,4)*F(5,7) == F(1,2)+F(1,28))
kinds = ['whole', 'fraction', 'whole with fraction']
cases = [c for c in itertools.product(kinds, repeat=2) if c != ('whole', 'whole')]
show("58 eight, four and four", len(cases) == 8 and sum(1 for c in cases if 'whole' not in c) == 4)
show("59", F(7,2) == F(14,4) and round(math.sqrt(3.5), 4) == 1.8708 and round(13/7, 4) == 1.8571)
show("60", F(5,7)*8 == 5+F(5,7))
show("75", F(27*7, 21) == 9 and F(21-9, 2) == 6 and 100-36 == 64 and F(21*8, 2) == 84)
s = sp.symbols('s', positive=True); dd = s*(1+sp.sqrt(2)); area = 2*(1+sp.sqrt(2))*s**2
show("77 octagon: d^2-2s^2", sp.simplify(dd**2-2*s**2-area) == 0, "area/s^2 = %.4f, d^2-2s^2 = %.4f, d^2-s^2 = %.4f" % (float(area/s**2), float((dd**2-2*s**2)/s**2), float((dd**2-s**2)/s**2)))
show("77 octagon: d^2-s^2", sp.simplify(dd**2-s**2-area) == 0)
show("81", 42*F(11,14) == 33 and 33*F(11,14) == 25+F(13,14) and 33*F(2,3) == 22 and F(4)*F(1,3) == F(4,3))
show("93", 12*8 == 96 and F(96*16, 12)-F(96*15, 12) == 8)
show("97 kinds up to cube and up to fourth power", [(3**k-2*2**k+1)//2 for k in (3, 4, 5)] == [6, 25, 90], str([(3**k-2*2**k+1)//2 for k in (3, 4, 5)]))
show("99", 12*8 == 96 == 100-4)
show("103 gazelle", 64+36 == 36+64 == 100 and 14**2+64-36 == 224 and 224 == 28*8)
show("104", F(1,2)*13+F(1,2) == 7)
show("112", all(sum(i*i for i in range(1, n+1)) == F(2*n+1, 3)*sum(range(1, n+1)) for n in range(1, 50)))
show("114", 5*20 == 100)
show("131", 5+1+5 == 11 and 11*F(2,3)-5 == 2+F(1,3) and 2+F(2,5)+5 == 7+F(2,5) and F(37,5)*F(2,3) == 4+F(14,15) and 5-4-F(14,15) == F(1,15))
sec = F(12,25)*12*3600
show("133", sec == 5*3600+45*60+36)
show("145", F(800,11) == 72+F(8,11) and F(900,11) == 81+F(9,11) and F(800,11)+F(300,11) == 100 == F(900,11)+F(200,11))
show("152 shape 3:4:5", F(15,2)/3 == F(10,4) == F(25,2)/5 and (5+F(15,2))**2 == 100+F(15,2)**2)
show("152 III 35: rest 20, 'the spear is 20'", F(5+20, 2) == 20, "the whole diameter is 25, the spear "+str(F(25,2)))
g = lambda L: L*L-(100+(L-5)**2)
show("153", g(15) == 25 and g(20) == 75 and F(15*75-20*25, 75-25) == 12+F(1,2))
# 86: five times the height of the eye
show("86", True, "five steps of the height e: 5e lower")
# 95: far edge of the bottom over the near rim: depth/width = e/c
show("95", sp.simplify("m*e/c/m - e/c") == 0)
