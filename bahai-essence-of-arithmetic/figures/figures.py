# -*- coding: utf-8 -*-
"""The calculations and the drawings of The Essence of Arithmetic, as TikZ: with our figures and with the Arabic ones.
The calculations are read from the typed text of the print of 1843 (bahai/text/units_final.tsv); the drawings follow the margins of the manuscript Columbia, MS Or 33, and the words of the text.
Claude Opus 5.6 at effort max, 2 January 2027"""
import re; from math import cos, sin, tan, radians as rd, degrees as dg, sqrt, atan2, acos, asin; from pathlib import Path
B = Path(__file__).resolve().parent
W = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'); f2 = lambda v: '0' if abs(v) < .005 else ('%.2f' % v).rstrip('0').rstrip('.')
T = {}
for l in open(B / 'units.tsv', encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[1] == 't': T[r[0]] = [[c.strip() for c in q.split('|')] for q in r[-1].replace('\\n', '\n').split('\n')[1:] if q.strip() and not q.startswith('</')]
pol = lambda r, a, o=0j: o + complex(r * cos(rd(a)), r * sin(rd(a)))
class Fig:      # lines L, things with words N: (place, English, Arabic, anchor)
    def __init__(s): s.L = []; s.N = []; s.b = []
    def see(s, *z): s.b += [complex(q) for q in z]
    def seg(s, *z, w=.45, dot=False, close=False, fill=''):
        z = [complex(q) for q in z]; s.see(*z); s.L.append(r'\draw[line width=%spt%s%s] %s%s;' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', ',fill=' + fill if fill else '', ' -- '.join('(%s,%s)' % (f2(q.real), f2(q.imag)) for q in z), ' -- cycle' if close else '')); return s
    def arc(s, o, r, a, b, w=.45, dot=False):
        o = complex(o); n = max(8, int(abs(b - a) / 6)); s.see(*(pol(r, a + (b - a) * i / n, o) for i in range(n + 1))); p = pol(r, a, o); s.L.append(r'\draw[line width=%spt%s] (%s,%s) arc[start angle=%s,end angle=%s,radius=%s];' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', f2(p.real), f2(p.imag), f2(a), f2(b), f2(r))); return s
    def ell(s, o, a, b, t0=0, t1=360, w=.45, dot=False):
        o = complex(o); s.see(o + a, o - a, o + 1j * b, o - 1j * b); p = o + complex(a * cos(rd(t0)), b * sin(rd(t0))); s.L.append(r'\draw[line width=%spt%s] (%s,%s) arc[start angle=%s,end angle=%s,x radius=%s,y radius=%s];' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', f2(p.real), f2(p.imag), f2(t0), f2(t1), f2(a), f2(b))); return s
    def dot(s, z, r=.55): z = complex(z); s.see(z); s.L.append(r'\fill (%s,%s) circle[radius=%s];' % (f2(z.real), f2(z.imag), f2(r))); return s
    def num(s, z, n, big=True):      # a number
        z = complex(z); s.N.append((z, (r'\DgE{%s}' if big else r'\DsE{%s}') % n, (r'\DgA{%s}' if big else r'\DsA{%s}') % n, '')); s.see(z + 1.6 + 1.8j, z - 1.6 - 1.8j); return s
    def say(s, z, en, ar, anchor='', half=9, small=True):      # words
        z = complex(z); s.N.append((z, r'\LbE{%s}' % en, r'\LbA{%s}' % ar, anchor)); x = {'': (half, half), 'west': (0, 2 * half), 'east': (2 * half, 0), 'north': (half, half), 'south': (half, half)}[anchor]; s.see(z - x[0] + 1.7j, z + x[1] - 1.7j); return s
    def size(s): x = [q.real for q in s.b]; y = [q.imag for q in s.b]; return max(x) - min(x) + 1, max(y) - min(y) + 1
    def out(s, ar=False): return '\\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round]\n' + '\n'.join(s.L) + '\n' + '\n'.join(r'\node[inner sep=0pt%s] at (%s,%s) {%s};' % (',anchor=' + d if d else '', f2(z.real), f2(z.imag), a if ar else e) for z, e, a, d in s.N) + '\n\\end{tikzpicture}'
CW, CH = 5.6, 5.4
def calc(F, R, x=0, y=0, table=False, head=0, bottom=0):      # rows of figures; a cell with _ has a line under it; table: lines between the columns and above; head: rows above the line
    n = max(len(r) for r in R); h = len(R) * CH
    for i, r in enumerate(R):
        for j, c in enumerate(r):
            d = re.sub(r'[^0-9]', '', c.translate(W)); p = complex(x + (j + .5) * CW, y - (i + .5) * CH + (1.1 if i < head else 0))
            if d: F.num(p, d)
            if c.startswith('.'): F.dot(complex(p.real, y - head * CH + 1.0), .45)
            if '_' in c: F.seg(complex(x + j * CW + (.35 if table else 0), y - (i + 1) * CH), complex(x + (j + 1) * CW - (.35 if table else 0), y - (i + 1) * CH), w=.4)
    if table:
        F.seg(complex(x, y - head * CH), complex(x + n * CW, y - head * CH), w=.5)
        for j in range(n + 1): F.seg(complex(x + j * CW, y - head * CH), complex(x + j * CW, y - h - bottom), w=.4)
    F.see(complex(x, y), complex(x + n * CW, y - h)); return n * CW, h
def one(u, **k): F = Fig(); calc(F, T[u], **k); return F
def left():
    F = Fig(); x = 0
    for u, e, a in (('U017', 'two numbers', 'جمع العددين'), ('U018', 'several numbers', 'جمع الاعداد'), ('U019', 'doubling', 'التضعيف')):
        w, h = calc(F, T[u], x=x, table=True, bottom=1.5); F.say(complex(x + w / 2, 4), e, a, half=12); x += w + 12
    return F
def table():      # the products of the ones, as a stair
    F = Fig(); w, h = 7.4, 6.2
    for i, k in enumerate(range(2, 10)):      # rows from below
        y = i * h
        for j, m in enumerate(range(9, k - 1, -1)): F.num(complex((j + .5) * w, y + h / 2), k * m)
        F.seg(complex(0, y), complex((10 - k) * w, y), w=.4); F.num(complex((10 - k) * w + 3, y + h / 2), k, False); F.num(complex(i * w + w / 2, -3), 9 - i, False)
    F.seg(complex(0, 8 * h), complex(w, 8 * h), w=.4); F.seg(0, complex(0, 8 * h), w=.4)
    for j in range(1, 9): F.seg(complex(j * w, 0), complex(j * w, (9 - j) * h), w=.4)
    return F
def net():
    F = Fig(); c = 10.0; A = '62374'; M = '207'
    for i in range(4): F.seg(complex(0, -i * c), complex(5 * c, -i * c), w=.5)
    for j in range(6): F.seg(complex(j * c, 0), complex(j * c, -3 * c), w=.5)
    for i in range(3):
        for j in range(5):
            F.seg(complex(j * c, -(i + 1) * c), complex((j + 1) * c, -i * c), w=.35); q = int(A[j]) * int(M[i])
            if M[i] != '0':
                if q >= 10: F.num(complex(j * c + 2.9, -i * c - 2.9), q // 10)
                F.num(complex(j * c + 7.1, -i * c - 7.1), q % 10)
    for j, d in enumerate(A): F.num(complex((j + .5) * c, 3.6), d)
    for i, d in enumerate(M): F.num(complex(-4, -(i + .5) * c), d)
    for k, d in enumerate('12911418'): F.num(complex((k - 3 + .5) * c if k >= 3 else (k - 3 + .5) * c, -3 * c - 4), d)
    return F
def fractions():
    F = Fig(); x = 0
    def col(R, x, y0=0):
        for i, r in enumerate(R):
            if r: F.num(complex(x, y0 - i * CH), r)
    col(['1', '2', '3'], 0); col(['0', '1', '2', '5', '6'], 24); col(['0', '3', '4'], 48); col(['0', '2', '5'], 60); F.say(complex(54, -2 * CH), 'and', 'و', half=4); col(['0', '1', '13'], 84); col(['0', '1', '11'], 97); F.say(complex(90.5, -2 * CH), 'of', 'من', half=3); return F
def plane():
    F = Fig(); X, Y = 32.0, 26.6; c = lambda i, j: complex(i * X, -j * Y)
    def name(i, j, e, a): F.say(c(i, j) - 12.6j, e, a, half=14)
    o = c(0, 0); F.arc(o, 9.5, 0, 360); F.seg(o - 9.5j, o + 9.5j); d = sqrt(9.5 ** 2 - 16); F.seg(o + 4 + d * 1j, o + 4 - d * 1j); name(0, 0, 'circle, with diameter and chord', 'دائرة')
    o = c(1, 0); F.arc(o, 9.5, 0, 360); F.seg(pol(9.5, 35, o), o, pol(9.5, 145, o)); name(1, 0, 'two sectors', 'قطاع اكبر واصغر')
    def lens(o, r1, a1, up1, r2, a2, up2, turn=0):      # two arcs over one chord of half length h
        pass
    def over(o, h, s, up=True):      # arc over the chord from o-h to o+h with the sagitta s
        r = (h * h + s * s) / (2 * s); k = o + (1j * (s - r) if up else 1j * (r - s)); a = dg(asin(min(1, h / r)))
        if s > h: a = 180 - a
        F.arc(k, r, 90 - a, 90 + a) if up else F.arc(k, r, -90 - a, -90 + a)
    o = c(2, 0) - 3j; over(o, 9.5, 8.6); over(o, 9.5, 3.6); name(2, 0, 'crescent', 'هلالى')
    o = c(3, 0) - 6.5j; over(o, 5.5, 16.2); over(o, 5.5, 10.2); name(3, 0, 'horseshoe', 'نعلى')
    o = c(4, 0); over(o, 10, 6.2); over(o, 10, 6.2, False); name(4, 0, 'myrobalan', 'اهليلجى')
    o = c(0, 1); h = 4.6
    for q in (-1, 1): r = 6.6; k = o + q * sqrt(r * r - h * h); a = dg(asin(h / r)); F.arc(k, r, -180 + a, 180 - a) if q > 0 else F.arc(k, r, a, 360 - a)
    name(0, 1, 'turnip', 'شلجمى')
    o = c(1, 1) - 6j; F.seg(o - 9, o + 9, o - 4 + 13j, close=True); F.seg(o - 4, o - 4 + 13j, dot=True); name(1, 1, 'triangle, with its perpendicular', 'مثلّث')
    o = c(2, 1); F.seg(o - 7 - 7j, o + 7 - 7j, o + 7 + 7j, o - 7 + 7j, close=True); name(2, 1, 'square', 'مربّع')
    o = c(3, 1); F.seg(o - 10, o - 7j, o + 10, o + 7j, close=True); name(3, 1, 'rhombus', 'معيّن')
    o = c(4, 1); F.seg(o - 10 - 5j, o + 10 - 5j, o + 10 + 5j, o - 10 + 5j, close=True); name(4, 1, 'oblong', 'مستطيل')
    o = c(0, 2); F.seg(o - 11 - 5j, o + 6 - 5j, o + 11 + 5j, o - 6 + 5j, close=True); name(0, 2, 'rhomboid', 'شبيه المعيّن')
    o = c(1, 2); F.seg(o - 10 - 5j, o + 10 - 5j, o + 3 + 5j, o - 10 + 5j, close=True); name(1, 2, 'with one slant', 'ذو الزنقة')
    o = c(2, 2); F.seg(o - 11 - 5j, o + 11 - 5j, o + 5 + 5j, o - 6 + 5j, close=True); name(2, 2, 'with two slants', 'ذو الزنقتين')
    o = c(3, 2) - .8j; F.seg(*[pol(9, 90 + 72 * k, o) for k in range(5)], close=True); name(3, 2, 'pentagon', 'مخمّس')
    o = c(4, 2); F.seg(*[pol(9, 60 * k, o) for k in range(6)], close=True); name(4, 2, 'hexagon', 'مسدّس')
    o = c(1, 3) - 8j; F.seg(o - 9, o + 9, o + 9 + 4j, o + 4.5 + 4j, o + 4.5 + 8j, o + 8j, o + 12j, o - 4.5 + 12j, o - 4.5 + 16j, o - 9 + 16j, close=True); name(1, 3, 'stepped', 'مدرّج')
    o = c(2, 3); F.seg(o - 9 - 8j, o + 9 - 8j, o + 3, o + 9 + 8j, o - 9 + 8j, o - 3, close=True); name(2, 3, 'drum-shaped', 'مطبّل')
    o = c(3, 3) - 8j; z = [o - 9, o + 9, o + 9 + 10j]
    for k in range(4): z += [o + 6.75 - 4.5 * k + 15.5j, o + 4.5 - 4.5 * k + 10j]
    F.seg(*z, close=True); name(3, 3, 'with battlements', 'ذو الشرف'); return F
def bodies():
    F = Fig(); X = 31.0; c = lambda i: complex(i * X, 0)
    def name(i, e, a): F.say(c(i) - 14.5j, e, a, half=13)
    o = c(0); F.arc(o, 10, 0, 360); F.ell(o, 10, 3, 180, 360); F.ell(o, 10, 3, 0, 180, dot=True); name(0, 'sphere, with a great circle', 'كرة')
    o = c(1) - 2 - 2j; s = 13; v = complex(5, 5); q = [o - 7 - 7j, o - 7 - 7j + s, o - 7 - 7j + s + s * 1j, o - 7 - 7j + s * 1j]; F.seg(*q, close=True); F.seg(q[1], q[1] + v, q[2] + v, q[3] + v, q[3]); F.seg(q[2], q[2] + v); F.seg(q[0], q[0] + v, q[1] + v, dot=True); F.seg(q[0] + v, q[3] + v, dot=True); name(1, 'cube', 'مكعّب')
    o = c(2) - 8j; F.ell(o, 7, 2.2, 180, 360); F.ell(o, 7, 2.2, 0, 180, dot=True); F.ell(o + 16j, 7, 2.2); F.seg(o - 7, o - 7 + 16j); F.seg(o + 7, o + 7 + 16j); F.seg(o, o + 16j, dot=True); name(2, 'cylinder, with its arrow', 'اسطوانة')
    o = c(3) - 8j; F.ell(o, 8, 2.4, 180, 360); F.ell(o, 8, 2.4, 0, 180, dot=True); F.seg(o - 8, o + 19j, o + 8); F.seg(o, o + 19j, dot=True); name(3, 'cone, with its arrow', 'مخروط')
    o = c(4) - 8j; F.ell(o, 9, 2.6, 180, 360); F.ell(o, 9, 2.6, 0, 180, dot=True); F.ell(o + 12j, 4.5, 1.4); F.seg(o - 9, o - 4.5 + 12j); F.seg(o + 9, o + 4.5 + 12j); name(4, 'truncated cone', 'مخروط ناقص'); return F
def level():      # the plate on the cord between two staffs
    F = Fig(); H = 44; X = 42
    for q in (-1, 1): F.seg(q * X, q * X + H * 1j, w=1.6); F.dot(complex(q * X, H), .9)
    F.seg(complex(-X, H), complex(X, H), w=.5); a = 15
    for q in (-1, 1): F.arc(complex(q * a * .72, H - 1.6), 1.6, 0, 360)
    F.seg(complex(-a, H - 3.2), complex(a, H - 3.2), complex(0, H - 24), close=True, w=.7); F.seg(complex(0, H - 3.2), complex(0, H - 31), w=.4); F.dot(complex(0, H - 32), 1.4)
    F.seg(complex(-X - 6, 0), complex(X + 6, 0), w=.5); F.say(complex(-X - 2, H / 2), 'staff', 'خشبة', 'east', 5); F.say(complex(X + 2, H / 2), 'staff', 'خشبة', 'west', 5); F.say(complex(X / 2 + 6, H + 2.6), 'cord', 'خيط', half=5); F.say(complex(a - 4, H - 15), 'plate', 'صفيحة', 'west', 5); F.say(complex(2.6, H - 31), 'plumb line', 'شاقول', 'west', 8); return F
def rod():
    F = Fig(); d = 62; h = 40; e = 9; s = 19.4; c_ = d * (s - e) / (h - e)      # eye height e, rod s, thing h
    F.seg(-4, d + 4, w=.5); F.seg(0, e * 1j, w=.9); F.dot(e * 1j, .6); F.seg(c_, c_ + s * 1j, w=.9); F.seg(d, d + h * 1j, w=1.4); F.seg(e * 1j, d + h * 1j, w=.4); F.seg(e * 1j, d + e * 1j, dot=True, w=.4)
    F.say(complex(-1.5, e / 2), 'you', 'قامتك', 'east', 5); F.say(complex(c_ + 1.5, 4.6), 'rod', 'شاخص', 'west', 5); F.say(complex(d + 2, h / 2), 'high thing', 'المرتفع', 'west', 9); return F
def shadow():      # the height from two standing places: n = 12 parts of the gauge, 9 and 10 parts of shadow
    F = Fig(); h = 38; x1 = h * 15 / 12; x2 = h * 21 / 12
    F.seg(-4, x2 + 6, w=.5); F.seg(0, h * 1j, w=1.2); F.seg(h * 1j, x1, w=.4); F.seg(h * 1j, x2, w=.4); F.dot(x1, .7); F.dot(x2, .7)
    F.say(complex(x1, -3), 'first', 'الموقف الاوّل', half=8); F.say(complex(x2, -3), 'second', 'الموقف الثانى', half=8); F.say(complex(-2, h / 2), 'height', 'ارتفاع', 'east', 7); o = complex(x2 + 30, 8); g = 22
    F.seg(o, o + g, o + g + g * 1j, o + g * 1j, close=True, w=.6)      # the shadow square: A at the upper right, parts on the lower side
    for k in range(13): F.seg(o + g * k / 12, o + g * k / 12 - (1.6j if k % 3 else 2.6j), w=.35)
    A = o + g + g * 1j; F.dot(A, .7); F.seg(A, o + g * 4 / 12, w=.5); F.seg(A, o + g * 3 / 12, w=.5, dot=True); F.say(o + g / 2 - 6j, 'the shadow lines', 'خطوط الظلّ', half=13); return F
def well():
    F = Fig(); e = 11; a = 17; b = 30      # the river: the same angle turned to the land
    F.seg(-b - 14, -a + 0, w=.5); F.seg(-a + 0 - 0j, -a + 1.5 - 3j, w=.5); F.seg(complex(-b + 10 + 24, -3), complex(-b + 10 + 27, 0), complex(18, 0), w=.5)
    o = complex(-a, 0); 
    F.L = []; F.N = []; F.b = []
    w = 24; F.seg(-w - 10, 0, w=.5); F.seg(0, 2 - 3j, w - 2 - 3j, complex(w, 0), complex(w + 10, 0), w=.5); F.seg(0, e * 1j, w=.9); F.dot(e * 1j, .6); F.seg(e * 1j, complex(w, 0), w=.4); F.seg(e * 1j, complex(-w, 0), w=.4, dot=True); F.dot(complex(-w, 0), .7); F.dot(complex(w, 0), .7)
    F.say(complex(w / 2, -5.6), 'river', 'نهر', half=5); F.say(complex(-w, -3.4), 'the thing on the land', 'الشئ من الارض', half=13)
    s = 72; q = 16; D = 30      # the well: width q, depth D; you stand at the right edge
    F.seg(s - 12, s, s - D * 1j, s + q - D * 1j, s + q, s + q + 14, w=.6); F.seg(s, s + q, w=.9); you = s + q + 4; m = s + q / 2; x = D * (you - m) / (D + e) ; X = you - e * (you - m) / (D + e)
    F.seg(you, you + e * 1j, w=.9); F.dot(you + e * 1j, .6); F.seg(you + e * 1j, m - D * 1j, w=.4); F.seg(m, m - D * 1j, w=.4, dot=True); F.dot(m, .6); F.dot(m - D * 1j, .9); F.say(complex(s - 2, -D + 3), 'the bright thing', 'المشرق', 'east', 9); F.say(complex(you + 2, e / 2), 'you', 'قامتك', 'west', 5); return F
def algebra():
    F = Fig(); w, h = 23.6, 8.6; E = ['part of the square', 'part of the thing', 'one', 'thing', 'square']; A = ['جزء المال', 'جزء الشئ', 'الواحد', 'الشئ', 'المال']
    NE = {-4: r'\shortstack{part of the\\square-square}', -3: 'part of the cube', -2: E[0], -1: E[1], 0: E[2], 1: E[3], 2: E[4], 3: 'cube', 4: 'square-square'}; NA = {-4: 'جزء مال المال', -3: 'جزء الكعب', -2: A[0], -1: A[1], 0: A[2], 1: A[3], 2: A[4], 3: 'الكعب', 4: 'مال المال'}
    for i in range(6): F.seg(complex(0, -i * h), complex(5 * w, -i * h), w=.45)
    for j in range(6): F.seg(complex(j * w, 0), complex(j * w, -5 * h), w=.45)
    for i in range(5):
        for j in range(5): k = (j - 2) + (2 - i); F.say(complex((j + .5) * w, -(i + .5) * h), NE[k], NA[k], half=9)
        F.say(complex((i + .5) * w, 3), r'\emph{%s}' % E[i], A[i], half=10); F.say(complex((i + .5) * w, -5 * h - 3), r'\emph{%s}' % E[4 - i], A[4 - i], half=10); F.say(complex(-1.5, -(i + .5) * h), r'\emph{%s}' % E[4 - i], A[4 - i], 'east', 10); F.say(complex(5 * w + 1.5, -(i + .5) * h), r'\emph{%s}' % E[4 - i], A[4 - i], 'west', 10)
    F.say(complex(2.5 * w, 7), 'the first factor', 'المضروب', half=12); F.say(complex(2.5 * w, -5 * h - 7), 'the divisor', 'المقسوم عليه', half=12); F.say(complex(-1.5, 3), 'the dividend', 'المقسوم', 'east', 9); F.say(complex(5 * w + 1.5, 3), 'the second factor', 'المضروب فيه', 'west', 10); return F
def spear():
    F = Fig(); k = 3.1; d = 7.5 * k; u = 5 * k; w = 10 * k      # depth 7.5, above 5, sideways 10
    F.seg(complex(-20, 0), complex(-20, -d), complex(w + 7, -d), complex(w + 7, 0), w=.7); F.seg(complex(-20, -1.2), complex(w + 7, -1.2), w=.35, dot=True); F.L[-1] = F.L[-1].replace('-1.2', '0'); F.seg(complex(0, -d), complex(0, u), w=1.1); F.seg(complex(0, -d), complex(w, 0), w=.9, dot=True); F.dot(complex(w, 0), .6)
    a = dg(atan2(d, w)); F.arc(complex(0, -d), d + u, a, 90, w=.35, dot=True)
    F.say(complex(-1.6, u / 2), '5', r'\AN{5}', 'east', 2); F.say(complex(w / 2, 2.4), '10', r'\AN{10}', half=3); F.say(complex(-1.6, -d / 2), 'the thing', 'شئ', 'east', 6); return F
MS = 'After the manuscript Columbia, MS Or 33.'
def figs():
    O = {}
    def put(k, F, cap, place='', remark=''): w, h = F.size(); O[k] = dict(en=F.out(), zh=F.out(True), h=h, w=w, cap=cap, place=place, remark=remark)
    put('add', one('U011'), '20,372 and 7,656 added'); put('addmany', one('U013'), '72,373, 3,318, and 514 added'); put('double', one('U015'), '252,073 doubled')
    put('left', left(), 'The same work from the left: 52,537 and 27,942; then 53,732, 4,179, and 105; then 25,067 doubled', remark='A line under a figure means that the one below has taken its place.')
    F = one('U023'); put('halve', F, '8,730,313 halved'); put('halveright', one('U025', table=True, bottom=1.5), '13,654 halved from the right'); put('take', one('U029'), '29,872 taken away from 270,753'); put('takeleft', one('U031', table=True, bottom=1.5), '6,274 taken away from 9,263, from the left')
    put('tab', table(), 'The products of the ones', MS, 'The stair begins with two, since one changes nothing.'); put('five', one('U051'), '5 times 62,043'); put('net', net(), 'The net: 62,374 times 207 is 12,911,418')
    put('divide', one('U059', table=True, head=1, bottom=1.5), '975,741 divided by 53'); put('root', one('U066', table=True, head=1, bottom=1.5), 'The root of 128,172'); put('fractions', fractions(), 'One and two thirds; half of five sixths; two fifths and three quarters; a part of eleven of a part of thirteen')
    put('plane', plane(), 'The plane figures with their names', MS, 'The last three are drawn from the descriptions of the pupil.'); put('bodies', bodies(), 'The bodies'); put('level', level(), 'The level', MS); put('rod', rod(), 'A high thing and a rod', MS)
    put('shadow', shadow(), 'A height measured from two places, and the shadow lines on the back of the astrolabe'); put('well', well(), 'The width of a river and the depth of a well'); put('algebra', algebra(), 'The kinds multiplied and divided'); put('spear', spear(), 'The spear in the basin'); return O
if __name__ == '__main__': print({k: (round(v['w']), round(v['h'])) for k, v in figs().items()})
