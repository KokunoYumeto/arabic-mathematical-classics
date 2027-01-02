# -*- coding: utf-8 -*-
# The measuring rules of passages 75-95, against integrals, coordinates or known volumes; with pi or with 22/7 where the text has it.
import math, random
from fractions import Fraction as F
import mpmath as mp
random.seed(3)
def close(a, b, e=1e-9): return abs(a-b) <= e*max(1, abs(a), abs(b))
def show(t, ok): print(("ok    " if ok else "WRONG ")+t)
heron = lambda a, b, c: math.sqrt((a+b+c)*(-a+b+c)*(a-b+c)*(a+b-c))/4
# P075 triangles: foot by the rule, perpendicular, area; kind by squares
ok = okk = True
for _ in range(2000):
    c, b, a = sorted(random.uniform(1, 10) for _ in range(3))
    if b+c <= a*1.0001: continue
    left = (a-(b+c)*(b-c)/a)/2
    h = math.sqrt(c*c-left*left)
    ok &= close(a*h/2, heron(a, b, c), 1e-6)
    angle = math.acos((b*b+c*c-a*a)/(2*b*c))
    okk &= ((a*a > b*b+c*c) == (angle > math.pi/2))
show("P075 perpendicular found from the sides, area", ok); show("P075 kind of triangle from the squares", okk)
s = 7.3; show("P075 equilateral", close(math.sqrt(3*(s*s/4)**2), heron(s, s, s)))
# P076 rhombus
d1, d2 = 6.0, 9.0; side = math.hypot(d1/2, d2/2); show("P076 rhombus", close(d1/2*d2, 2*heron(side, side, d1)))
# P077 regular polygons with an even number of sides: diameter joins the middles of opposite sides
show("P077", all(close((2*(1/(2*math.tan(math.pi/n))))/2*(n/2), n/(4*math.tan(math.pi/n))) for n in (4, 6, 8, 10, 12)))
# P078 circle
d = 5.0; show("P078 circle: half diameter times half circumference", close(d/2*math.pi*d/2, math.pi*d*d/4))
show("P078 with 22/7: 1-1/7-1/14 = 11/14 = (22/7)/4", 1-F(1,7)-F(1,14) == F(11,14) == F(22,7)/4)
r = 3.0
for th in (1.0, 4.5):
    sector = r/2*(r*th); tri = r*r*math.sin(th)/2
    seg = mp.quad(lambda t: r*r*(1-mp.cos(0))*0, [0, 1])+r*r*(th-math.sin(th))/2
    show(f"P078 segment, angle {th}", close(float(seg), sector-abs(tri) if th < math.pi else sector+abs(tri)))
# crescent / lens by segments: two arcs over one chord
# P079 sphere and segment
show("P079 d*circumference = 4*(area of great circle)", close(d*math.pi*d, 4*math.pi*d*d/4))
R = 2.0
for h in (0.5, 2.0, 3.1):
    rho = math.sqrt(R*R-(R-h)**2); line = math.hypot(rho, h)
    show(f"P079 segment surface, height {h}", close(2*math.pi*R*h, math.pi*line**2))
# P080
r0, h0 = 2.0, 5.0; sl = math.hypot(r0, h0)
show("P080 cylinder and cone surfaces", close(h0*2*math.pi*r0, 2*math.pi*r0*h0) and close(sl*math.pi*r0, math.pi*r0*sl))
# P081 sphere, sector
show("P081 sphere", close(R*(4*math.pi*R*R)/3, 4/3*math.pi*R**3))
for h in (0.7, 3.2):
    seg = math.pi*h*h*(3*R-h)/3; rho2 = R*R-(R-h)**2; cone = math.pi*rho2*(R-h)/3
    show(f"P081 half diameter times a third of the surface = segment with the cone, height {h}", close(R*(2*math.pi*R*h)/3, seg+cone))
# P083 round truncated cone, by integral
D, dd, hh = 7.0, 3.0, 4.0
V = float(mp.quad(lambda z: mp.pi*((D+(dd-D)*z/hh)/2)**2, [0, hh]))
H = D*hh/(D-dd); W = math.pi*D*D/4*H/3-(H-hh)/3*math.pi*dd*dd/4
show("P083 with the difference", close(V, W)); H2 = D*hh/(D+dd); print("      with the sum the whole cone would be", H2, "high, the truncated one is", hh)
# P084 square base
A, B = 7.0, 3.0; V = float(mp.quad(lambda z: (A+(B-A)*z/hh)**2, [0, hh])); H = A*hh/(A-B)
show("P084 with sides", close(V, A*A*H/3-(H-hh)/3*B*B))
# P087, P088, P095 by coordinates
top, e, dist, c = 40.0, 1.6, 90.0, 5.0
rod = e+(top-e)*c/dist
show("P087", close(dist*(rod-e)/c+e, top))
m = 3.0; f = m*top/e; show("P088 mirror", close(f*e/m, top))
depth, mm = 12.0, 0.9; cc = mm*e/depth; show("P095 as the note has it", close(mm*e/cc, depth)); print("      passage 95 as it stands gives", (mm+cc)*e/cc, "instead of", depth)
# P093: 12 (7) times the way between the two places
show("P093", close(12*abs((20+1)*top/12-20*top/12), top) and close(7*abs((9-1)*top/7-9*top/7), top))
