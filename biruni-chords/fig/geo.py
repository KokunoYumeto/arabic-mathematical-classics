# -*- coding: utf-8 -*-
"""geo.py : plane geometry for the figures of al-Biruni's book on the chords. A point is a complex number; the circle has centre 0 and radius 1 unless it is said otherwise.   Claude Opus 5.6 at effort max, 2 January 2027"""
import cmath, math
def c(t, o=0, r=1): return o + r * cmath.exp(1j * math.radians(t))                       # point of the circle at t degrees
def foot(p, a, b): u = b - a; return a + ((p - a) * u.conjugate()).real / abs(u) ** 2 * u   # foot of the perpendicular from p on ab
def at(a, b, t): return a + t * (b - a)
def mid(a, b): return (a + b) / 2
def along(a, b, d): return a + d * (b - a) / abs(b - a)                                  # from a towards b, distance d
def X(a, b, p, q):                                                                        # crossing of the lines ab and pq
    u, v, w = b - a, q - p, p - a; d = (u.conjugate() * v).imag; return a + (w.conjugate() * v).imag / d * u
def ctr(a, b, d):                                                                         # centre of the circle through three points
    u, v = b - a, d - a; k = 2 * (u.conjugate() * v).imag; return a + 1j * (abs(u) ** 2 * v - abs(v) ** 2 * u) / k * -1
def second(a, b, o=0, r=1):                                                               # the line from a through b meets the circle again (not at a; if a is off the circle, the farther point beyond b)
    u = (b - a) / abs(b - a); w = a - o; h = (w * u.conjugate()).real; q = h * h - abs(w) ** 2 + r * r; s = [a + (-h + e * math.sqrt(max(q, 0))) * u for e in (1, -1)]; return max(s, key=lambda z: abs(z - a))
def para(p, a, b, t=1): return p + t * (b - a)                                            # point on the parallel to ab through p
def arcd(p, o=0): return math.degrees(cmath.phase(p - o)) % 360
def ang(a, b, d): z = (a - b) / (d - b); return abs(math.degrees(cmath.phase(z)))
