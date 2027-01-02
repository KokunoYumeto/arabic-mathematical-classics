# -*- coding: utf-8 -*-
# Every formula and number of the notes P061-P162, and of the passages they hang on.
from fractions import Fraction as F
from math import isqrt, gcd
import sympy as sp

def show(tag, ok, extra=""):
    print(("ok   " if ok else "WRONG"), tag, extra)

def zero(e):
    return sp.simplify(sp.expand(sp.simplify(e))) == 0

a, b, c, d, e, f, n, m, r, s, x, h, D, k, x0, p, y = sp.symbols('a b c d e f n m r s x h D k x0 p y', positive=True)

# P062-063
show("P062", F(4*3,5) == 2+F(2,5) and F(12,5)*F(5,4) == 3)
show("P063", F(6,5) == 1+F(1,5) and F(10,3) == 3+F(1,3))
# P064
E = c*(a-x0); G = c*(b-x0)
show("P064 (af-be)/(f-e)", zero((a*G-b*E)/(G-E)-x0))
# P065
g = lambda v: v+F(2,3)*v+1
show("P065", g(F(27,5)) == 10 and g(9)-10 == 6 and g(6)-10 == 1 and F(36-9, 6-1) == 5+F(2,5))
# P066
g = lambda v: F(5,4)*v*F(8,5)-5
show("P066 solution 5", g(5) == 5)
print("     P066: 4 ->", g(4), " error", g(4)-4, "; 8 ->", g(8), " error", g(8)-8, " (positive = excess of what comes back)")
show("P066 passage: '4 misses by 1 in EXCESS, 8 by 3 in DEFECT'", g(4)-4 == 1 and g(8)-8 == -3)
show("P066 sum kept / sum errors", F(4*3+8*1, 4) == 5)
# P068, P069
show("P068", ((3**2+2)*2+3)*F(1,5)*10 == 50)
v = F(40,9); w = v+v/2+4; w2 = w+w/2+4
show("P069", w2 == 20 and w == 10+F(2,3) and v == 4+F(4,9))
# P075 foot of the perpendicular
A, B, C = 45, 42, 39          # a longest, b next, c shortest
true_from_c = F(A*A+C*C-B*B, 2*A)
plus = F(1,2)*(A+F((B+C)*(B-C), A)); minus = F(1,2)*(A-F((B+C)*(B-C), A))
print("     P075 foot from the end of c:", true_from_c, "| formula with +:", plus, "| with -:", minus, "| 19 4/5 =", 19+F(4,5))
show("P075 note formula (+)", plus == true_from_c)
show("P075 with (-)", minus == true_from_c == 19+F(4,5))
show("P075 general with (-)", zero(sp.Rational(1,2)*(a-(b+c)*(b-c)/a)-(a**2+c**2-b**2)/(2*a)))
show("P075 equilateral", zero(sp.sqrt(3*(s**2/4)**2)-sp.sqrt(3)/4*s**2))
# P078
show("P078 1-1/7-1/14=11/14", 1-F(1,7)-F(1,14) == F(11,14))
show("P078 11/14 is a THIRD of 3 1/7", F(22,7)/3 == F(11,14), "a third is "+str(F(22,7)/3)+", a quarter is "+str(F(22,7)/4))
show("P078 Archimedes", 3+10/71 < float(sp.pi) < 3+1/7, f"{3+10/71:.6f} {float(sp.pi):.6f} {3+1/7:.6f}")
# P079
show("P079 4d^2*(11/14) = (22/7)d^2", 4*F(11,14) == F(22,7))
# P081
show("P081 22 of 42", F(22,7)/6 == F(22,42))
show("P081 33", 42*F(11,14) == 33); show("P081 25 13/14", 33*F(11,14) == 25+F(13,14)); show("P081 right", 33*F(2,3) == 22)
print("     P081 the print (second step twice):", float(33*F(11,14)**2), "< 22")
# P083
H = sp.symbols('H', positive=True)
sol = sp.solve(sp.Eq(H/D, (H-h)/d), H)[0]
print("     P083 height of the whole cone:", sp.factor(sol))
show("P083 note: dh/(D-d)", zero(sol-d*h/(D-d)), " (dh/(D-d) is the height of the small cone: "+str(zero(sol-h-d*h/(D-d)))+")")
show("P083 with Dh/(D-d)", zero(sol-D*h/(D-d)))
show("P083 passage: divided by the SUM of the diameters", zero(sol-D*h/(D+d)))
# P086 level: eye e above the mouth, well depth w, reed of length w held q above the ground
# P087
show("P087", zero(((d*(s-e)/c+e)-e)/d-(s-e)/c))
# P093
hh, q, u = sp.symbols('hh q u', positive=True)   # shadow u = 12*dist/height
show("P093 12*(way) = height", zero(12*((u+1)*hh/12-u*hh/12)-hh))
# P095
show("P095 D/m=e/c", zero((m*e/c)/m-e/c))
# passage P095 as it stands: (m+c)*e/c
print("     P095 passage as it stands gives (m+c)e/c =", sp.expand((m+c)*e/c), " instead of m e/c: too large by e")
# P097
show("P097", 5+7 == 12 and -4+5 == 1 and -9+7 == -2)
show("P098", 2-(-1) == 3)
X = sp.symbols('X')
show("P099 a", sp.expand((5-X)*(7-X)-(35+X**2-12*X)) == 0)
show("P099 b", sp.expand((4*X**2+6-2*X)*(3*X-5)-(12*X**3+28*X-26*X**2-30)) == 0)
show("P099 c", sp.expand((10+X)*(10-X)-(100-X**2)) == 0 and 10-(6-4) == 8)
# P103
show("P103", sp.solve(sp.Eq(X, 1000+sp.Rational(1,2)*(1000-X/2)), X) == [1200] and 1000-600 == 400)
# P104
show("P104", sum(range(1,14)) == 91 == 13*7 and F(13+1,2) == 7 and 2*7-1 == 13 and F(5+1,2)-7 == -4 and F(9+1,2)-7 == -2 and F(36-10,2) == 13)
# P105-108
show("P105", 8*12 == 96 and 8+12 == 20)
show("P106", 2**2+2*F(10-2,2) == 12 and sp.solve(X**2+X*(10-X)/2-12, X) == [-12, 2], str(sp.solve(X**2+X*(10-X)/2-12, X)))
show("P107", sp.solve(X**2/2+12-5*X, X) == [4, 6])
show("P108", sp.solve(2*X**2-X-10, X) == [-2, sp.Rational(5,2)] and F(1,16)+5 == F(81,16))
# P109-113
show("P109", all(v*sum(range(1,v+1)) == F(v*v*(v+1),2) for v in range(1,60)) and 9*45 == 405)
show("P110", all(sum(range(1,v+1,2)) == F(v+1,2)**2 for v in range(1,60,2)) and sum(range(1,10,2)) == 25)
show("P111", all(sum(range(2,2*v+1,2)) == v*(v+1) for v in range(1,60)) and sum(range(2,11,2)) == 30)
show("P111 passage: half of the last even number times the number one LESS", 5*4 == 30, "5*4 = 20, 5*6 = 30")
show("P112 note: (2n+1)/6*(1+..+n)", sum(i*i for i in range(1,7)) == F(13,6)*21, "gives "+str(F(13,6)*21)+" for n=6, the sum is "+str(sum(i*i for i in range(1,7))))
show("P112 with (2n+1)/3", all(sum(i*i for i in range(1,v+1)) == F(2*v+1,3)*sum(range(1,v+1)) for v in range(1,60)))
show("P113", sum(i**3 for i in range(1,7)) == 441 == 21**2)
# P116
def sigma(v): return sum(j for j in range(1, v+1) if v % j == 0)
perf = [2**j*(2**(j+1)-1) for j in range(1,7) if sp.isprime(2**(j+1)-1)]
show("P116", perf[:4] == [6,28,496,8128] and all(sigma(v) == 2*v for v in perf[:4]), str(perf))
show("P117", F(12,4)**2 == 9 and F(12,9)**2 == 1+F(7,9) and F(12,9) == 1+F(1,3))
show("P118", F(9*3)*F(9,3) == 81)
show("P119", 36-16 == 20 == 10*2)
show("P120", F(12,8)*F(8,12) == 1 and F(12,8) == 1+F(1,2))
show("P122", sp.expand(4*(3*(2*X+1)+2)+3-(24*X+23)) == 0 and 24*3+23 == 95)
show("P123", 95-(24*2+23) == 24 and 24*5+23-95 == 48 and F(96+120,72) == 3)
show("P124", 4*(21+2)+3 == 95 and F(21,3) == 7)
show("P127", 5-(7-3) == 1 and 5-(6-4) == 3 and F(9-4,2) == F(5,2))
g = lambda v: F(2,3)*(F(6,5)*v+5)-5
show("P130", g(F(25,12)) == 0 and F(25,12) == 2+F(1,12))
show("P131", g(5) == 2+F(1,3) and g(2) == -F(1,15) and F(5,15) == F(1,3) and 2*F(7,3) == 4+F(2,3) and F(7,3)+F(1,15) == 2+F(2,5) and 5/F(12,5) == F(25,12))
show("P132", (F(15,2)-5)*F(5,6) == F(25,12))
show("P133", 1+F(1,2)+F(1,3)+F(1,4) == F(25,12))
show("P134", F(12,25) == F(2,5)+F(2,5)*F(1,5))
show("P136", 1+F(1,2)+F(1,3)+F(1,8) == 1+F(23,24) == F(47,24) and F(1,4)-F(1,8) == F(1,8))
show("P138", F(36,5)*(1-F(1,3)-F(1,4)) == 3 and F(36,5) == 7+F(1,5))
show("P141", 12*7-24*2 == 36 and F(36,5) == 7+F(1,5) and 12*F(5,12)-3 == 2 and 24*F(5,12)-3 == 7)
show("P142", F(7,12)/F(5,12) == 1+F(2,5) and 3+3+3*F(2,5) == F(36,5))
show("P144/145", 8+F(9,3) == 11 == 9+F(8,4) and F(8,3)+1 == 3+F(8,12))
show("P145 2/3,1/4", 4+F(2,3)*9 == 10 == 9+F(1,4)*4)
al, be = sp.symbols('al be', positive=True)
sl = sp.solve([x+al*y-p, y+be*x-p], [x, y], dict=True)[0]
print("     P145 general:", sp.factor(sl[x]), sp.factor(sl[y]))
# P147
tot = 18
names = dict(honey=4, vinegar=5, water=9)
for cup in (4,5,9):
    print("     P147 cup", cup, {k_: str(F(cup*v_, tot)) for k_, v_ in names.items()}, "sum", sum(F(cup*v_, tot) for v_ in names.values()))
show("P147 passage: cup of four has 7/9 honey", F(16,18) == F(7,9), "16/18 = "+str(F(16,18)))
show("P147 cup of five", F(25,18) == 1+F(3,9)+F(1,2)*F(1,9) and F(20,18) == 1+F(1,9) and F(45,18) == 2+F(1,2))
show("P149", F(36,7) == 5+F(1,7) and F(36,7)/3 == (12-F(36,7))/4 and 12-F(36,7) == 6+F(6,7))
show("P152", (5+F(15,2))**2 == 100+F(15,2)**2)
