# -*- coding: utf-8 -*-
# Small checks for the remarks on wording and for the "no mistake" lines.
from fractions import Fraction as F
from itertools import product
# third and fifth problem: whole roots that divide the last term
d = lambda n: [k for k in range(1, n+1) if n % k == 0]
print("fifth, whole roots dividing 100:", [s*k for k in d(100) for s in (1, -1) if (s*k)**3-8*(s*k)**2-20*(s*k)+100 == 0])
print("third, whole roots dividing 95:", [s*k for k in d(95) for s in (1, -1) if k**4-20*k**2+s*k+95 == 0])
# al-Khayyam: equations with positive coefficients from number, things, squares, cubes (after balancing, each kind on one side only)
kinds = ['number', 'thing', 'square', 'cube']
eqs = set()
for a in product((0, 1, 2), repeat=4):          # 0 absent, 1 left, 2 right
    L = frozenset(k for k, s in zip(kinds, a) if s == 1); R = frozenset(k for k, s in zip(kinds, a) if s == 2)
    if L and R: eqs.add(frozenset((L, R)))
by = {n: [e for e in eqs if sum(len(x) for x in e) == n] for n in (2, 3, 4)}
print("kinds with 2, 3, 4 terms:", {n: len(v) for n, v in by.items()}, "together", len(eqs))
def degree_after_dividing(e):
    idx = sorted(kinds.index(k) for side in e for k in side)
    return idx[-1]-idx[0]
def needs_conics(e):
    """degree 3 after dividing by the lowest power"""
    return degree_after_dividing(e) == 3
print("of the third degree after dividing by the lowest power:", sum(needs_conics(e) for e in eqs), {n: sum(needs_conics(e) for e in v) for n, v in by.items()})
mine = frozenset((frozenset(('cube', 'number')), frozenset(('square', 'thing'))))
print("x^3+100=8x^2+20x is among them:", mine in eqs and needs_conics(mine))
# P086: reed on the ground / held at the height of the eye
mouth, e, D = 0, F(5), F(20)
print("P086: reed on the ground: ground", mouth+e-D, "water", mouth-D, "-> too high by", e, "; reed held e above the ground: ground", mouth+e-e-D)
# P093: one digit on the level shadow and on the upright one
h = F(100)
for dist in (F(50), F(100), F(300)):
    u = 12*dist/h; v = 12*h/dist
    print("  P093 distance", dist, " level shadow", u, " one digit more -> moved by", (u+1)*h/12-dist, "= h/12 =", h/12, "| upright shadow", v, " one digit more -> moved by", 12*h/(v+1)-dist)
# P161: with 9
print("P161: 9+3+2 =", 9+3+2, " 9-3-2 =", 9-3-2)
# the trapezoid of the older equation of the fourth degree: sides 10,10,10, area 90, long side 10-2x resp. short side
import sympy as sp
x = sp.symbols('x')
print("trapezoid: (10-x)^2*(100-x^2)-8100 =", sp.expand((10-x)**2*(100-x**2)-8100), " -> x^4+2000x=20x^3+1900")
# quarter squares
print("squares mod 8:", sorted({k*k % 8 for k in range(8)}), " mod 5:", sorted({k*k % 5 for k in range(5)}), " mod 4:", sorted({k*k % 4 for k in range(4)}))
print("s odd in the second problem: r^2+10s^2 mod 8:", sorted({(r*r+10) % 8 for r in range(8)}))
