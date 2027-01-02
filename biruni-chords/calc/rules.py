# -*- coding: utf-8 -*-
"""rules.py : every rule of calculation in the book, done once as the words say, with numbers, beside the true value. d = 120 (the radius is the whole sine, 60), angles in degrees.
  python -I -B -X utf8 calc/rules.py      writes calc/rules.tsv   Claude Opus 5.6 at effort max, 2 January 2027"""
from math import sqrt, sin, cos, tan, asin, acos, atan2, radians as rd, degrees as dg, pi
from pathlib import Path
D = 120.; R = D / 2; chd = lambda a: D * sin(rd(a) / 2); OUT = []
def say(k, what, got, true, note=''): OUT.append((k, what, '%.6f' % got, '%.6f' % true, 'right' if abs(got - true) < 1e-6 * max(1, abs(true)) else 'not right', note))
a, b = 72., 40.; A, B = chd(a), chd(b)                       # two arcs
say('C186', 'chord of the sixth', R, chd(60)); say('C190', 'chord of the tenth', sqrt(R * R + R * R / 4) - D / 4, chd(36))
c = chd(50); h = (c + D) / 2; say('C193', 'chord of the supplement of 50', 2 * sqrt(h * (D - h)), chd(130))
say('C195', 'chord of twice 50', 2 * (c * sqrt((D * D - c * c) / 4) / R), chd(100)); g = chd(100); say('C195', 'chord of half of 100', sqrt(((D - sqrt(D * D - g * g)) / 2) ** 2 + (g / 2) ** 2), chd(50))
s4 = chd(90); say('C199', 'chord of the eighth', sqrt(R * R - (2 * (s4 / 2) - R) * R), chd(45))
r1, r2 = sqrt((D * D - A * A) / 4), sqrt((D * D - B * B) / 4); x = ((r2 - r1) ** 2 + ((A + B) / 2) ** 2) / D; say('C201', 'chord of the sum 72 + 40', sqrt(D * D - (2 * (R - x)) ** 2), chd(a + b))
k = sqrt((R + B / 2) * (R - B / 2)); say('C203', 'chord of half the sum', sqrt((k - sqrt((D * D - A * A) / 4)) ** 2 + ((A + B) / 2) ** 2), chd((a + b) / 2))
e = (r2 - r1) ** 2 + (A - (A + B) / 2) ** 2; say('C205', 'chord of the difference, divided by half the diameter', sqrt(D * D - (D - e / R) ** 2), chd(a - b), 'the word half is missing in Patna'); say('C205', 'the same, divided by the diameter as Patna has it', sqrt(D * D - (D - e / D) ** 2), chd(a - b))
# AD the longer chord, DB the shorter: AB chord of the sum, BG of the difference
q = B * (chd(180 - a) / 2) / R; r = sqrt(A * A - (B * B - q * q)); say('C209', 'chord of the sum', r + q, chd(a + b)); say('C209', 'chord of the difference', r - q, chd(a - b))
m = B * (A / 2) / R; u, v = sqrt(A * A - m * m), sqrt(B * B - m * m); say('C212', 'chord of the sum', u + v, chd(a + b)); say('C212', 'chord of the difference', u - v, chd(a - b))
q1 = B * chd(180 - a) / D; say('C215', 'chord of the difference', sqrt(q1 * q1 + A * A - B * B) - q1, chd(a - b)); q2 = A * chd(180 - b) / D; say('C216', 'chord of the sum', q1 + q2, chd(a + b)); say('C216', 'chord of the difference', q2 - q1, chd(a - b))
S, T = chd(a + b), chd(a - b); say('C219', 'the sum from the difference', (A * A - B * B) / T, S); say('C220', 'the difference from the sum', (A * A - B * B) / S, T)
say('C222', 'the difference from the sum, as the words stand', S - 2 * ((A * A - B * B) / 2 / S), T, 'the square of the chord of the sum is left out'); say('C222', 'the same, with the square of the chord of the sum', S - 2 * ((S * S + B * B - A * A) / 2 / S), T); say('C223', 'the sum from the difference', (A * A - B * B - T * T) / T + T, S)
p = D + chd(180 - a); say('C226', 'the diameter from its sum with the chord of the supplement', p / 2 + (A / 2) ** 2 / (p / 2), D); say('C226', 'that chord', p / 2 - (A / 2) ** 2 / (p / 2), chd(180 - a)); say('C226', 'the diameter, with the whole chord and the chord of the arc itself, as Patna has it', (D + A) / 2 + A * A / ((D + A) / 2), D)
w = chd(180 - a) + chd(180 - b); z = (A * A - B * B) / w; say('C227', 'chord of the supplement of the smaller arc', (w + z) / 2, chd(180 - b)); say('C227', 'of the greater', (w - z) / 2, chd(180 - a)); say('C227', 'the diameter', sqrt(B * B + ((w + z) / 2) ** 2), D)
h = (A + chd(180 - a)) / 2; say('C229', 'the longer of two chords from their sum', h + sqrt(D * D / 2 - h * h), max(A, chd(180 - a)))
def third(t, wrong=False):      # the chord of a third of the arc t, as C243 to C245 say: EM is changed until EH.DM = KD.HM
    eh, hd = chd(2 * t) / 2, chd(180 - 2 * t) / 2; lo, hi = eh * 2 / 3, eh * .99999
    def f(em): hm = eh - em; dm = sqrt((em if wrong else hm) ** 2 + hd * hd); return eh * dm - (dm + D) * hm
    n = 0
    if f(lo) * f(hi) > 0: lo = eh * .3
    while hi - lo > 1e-13: m = (lo + hi) / 2; n += 1; lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    fo = lo / 2; ef = sqrt(R * R - fo * fo); return sqrt(D * (R - ef))
for t in (72., 40., 3.): say('C243', 'chord of a third of %g, with HM multiplied by itself' % t, third(t), chd(t / 3)); say('C243', 'the same, with EM multiplied by itself, as the words stand', third(t, True), chd(t / 3))
# triangles
x, y, zz = 13., 14., 15.; say('C140', 'the longer part of the base 14 of the triangle 13 14 15', (y + (zz * zz - x * x) / y) / 2, 9.); s = (x + y + zz) / 2; say('C146', 'area of the triangle 13 14 15', sqrt(s * (s - x) * (s - y) * (s - zz)), 84.)
L = [chd(t) for t in (100, 60, 120, 80)]; s = sum(L) / 2; P = [(R * cos(rd(t)), R * sin(rd(t))) for t in (0, 100, 160, 280)]; say('C149', 'area of a quadrilateral in the circle', sqrt((s - L[0]) * (s - L[1]) * (s - L[2]) * (s - L[3])), abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2)
# the palm, the birds
say('C177', 'trunk of 32, its head 16 from the foot: what still stands', 16 - 8 * 8 / 16., 12.); say('C180', 'palms of 30 and 20, river of 50: the fish from the short palm', (50 + (900 - 400) / 50.) / 2, 30.)
# the Sun: eccentricity 2;30 parts of 60
e = 2.5; t = 50.; ab = sqrt(2 * e * R * cos(rd(t)) + R * R + e * e); bg = (R * R - e * e) / ab; ae = (ab + bg) / 2; de = sqrt(R * R - ae * ae); say('C164', 'sine of the equation for the argument 50', de, R * sin(rd(t) - atan2(R * sin(rd(t)), R * cos(rd(t)) + e)))
# the eclipse: disks with radii 40 and 16, distance 38
ra, rb, dd = 40., 16., 38.; bg = (ra * ra - rb * rb) / dd; ae = (dd + bg) / 2; ed = sqrt((ra + ae) * (ra - ae)); al = dg(asin(ed / ra)); be = dg(asin(ed / rb)); pi7 = 22 / 7; seg = pi7 * ra * ra * al / 180 - ae * ed + pi7 * rb * rb * be / 180 - (dd - ae) * ed
say('C168', 'area of the eclipsed part, in the measure of the disks (22/7)', seg, seg); say('C169', 'the same with the whole disk as twelve, by the book (144)', seg * 144 / (2 * rb) ** 2, seg * 12 / (pi7 * rb * rb), '144 belongs to a diameter of twelve'); say('C169', 'with 15 3/11 in place of 144', seg * (168 / 11) / (2 * rb) ** 2, seg * 12 / (pi7 * rb * rb)); say('C167', 'ED as a sine, by the book (times AL, divided by the whole sine)', ed * ra / R, ed * R / ra, 'it must be the other way round')
(Path(__file__).resolve().parent / 'rules.tsv').write_text('\n'.join('\t'.join(o) for o in [('passage', 'what is calculated (diameter 120)', 'by the rule', 'true', 'result', 'remark')] + OUT) + '\n', encoding='utf-8', newline='\n')
for o in OUT: print(' | '.join(o))
