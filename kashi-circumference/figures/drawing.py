# -*- coding: utf-8 -*-
"""The 29 figures of Minggatu's book, calculated from the constructions in the text and drawn as TikZ.
figs() -> {key of the page: dict(en=TikZ with Latin letters, zh=TikZ with the letters of the print, h=height in mm, cap=caption)}
Letters: the ten stems and twelve branches are A to V, the trigrams alpha to theta, the lunar mansions a to q (LET).
Claude Opus 5.6 at effort max, 30 December 2026"""
from math import cos, sin, tan, radians as rd, degrees as dg, sqrt, hypot, atan2, acos, asin
LET = {}
for k, c in enumerate('甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥'): LET[c] = 'ABCDEFGHIJKLMNOPQRSTUV'[k]
for k, c in enumerate('乾兌離震巽坎艮坤'): LET[c] = 'αβγδεζηθ'[k]
for k, c in enumerate('角亢氐房心尾箕斗牛女虛危室壁奎婁胃'): LET[c] = 'abcdefghijklmnopq'[k]
GR = dict(zip('αβγδεζηθ', ('alpha', 'beta', 'gamma', 'delta', 'varepsilon', 'zeta', 'eta', 'theta')))
f2 = lambda v: '0' if abs(v) < .005 else ('%.2f' % v).rstrip('0').rstrip('.')
class P(complex):
    pass
def pol(r, a, o=0j): return o + complex(r * cos(rd(a)), r * sin(rd(a)))
def foot(p, a, b): d = b - a; t = ((p - a) * d.conjugate()).real / abs(d) ** 2; return a + t * d
def meet(a, b, c, d):      # the point where the lines ab and cd meet
    u = b - a; v = d - c; w = c - a; k = (u.conjugate() * v).imag; return a + u * ((w.conjugate() * v).imag / k)
def refl(p, a, b): return 2 * foot(p, a, b) - p
def cut(o, r, a, b, far=False):      # the point of the line ab at the distance r from o: the one in the direction from a to b
    f = foot(o, a, b); h = sqrt(max(r * r - abs(o - f) ** 2, 0)); e = (b - a) / abs(b - a); return f + (h if far else -h) * e
class Fig:
    def __init__(s, scale=1.0): s.L = []; s.pt = {}; s.lab = []; s.k = scale; s.box = []
    def __setitem__(s, n, p): s.pt[n] = complex(p)
    def __getitem__(s, n): return s.pt[n] if isinstance(n, str) else n
    def see(s, *z): s.box += [z_ * s.k for z_ in z]
    def seg(s, *n, dot=False, w=.45):
        z = [s[x] for x in n]; s.see(*z); s.L.append('\\draw[line width=%spt%s] %s;' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', ' -- '.join('(%s,%s)' % (f2(q.real * s.k), f2(q.imag * s.k)) for q in z))); return s
    def segs(s, t, dot=False, w=.45):      # several lines, '甲乙 甲丙丁'
        for x in t.split(): s.seg(*list(x), dot=dot, w=w)
        return s
    def arc(s, o, r, a, b, dot=False, w=.45):
        o = s[o]; n = max(6, int(abs(b - a) / 6)); s.see(*(pol(r, a + (b - a) * i / n, o) for i in range(n + 1))); p = pol(r, a, o)
        s.L.append('\\draw[line width=%spt%s] (%s,%s) arc[start angle=%s,end angle=%s,radius=%s];' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', f2(p.real * s.k), f2(p.imag * s.k), f2(a), f2(b), f2(r * s.k))); return s
    def curve(s, f, a, b, dot=False, w=.45, n=36):      # f(t) for t from a to b
        z = [f(a + (b - a) * i / n) for i in range(n + 1)]; s.see(*z)
        s.L.append('\\draw[line width=%spt%s] plot[smooth] coordinates {%s};' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', ' '.join('(%s,%s)' % (f2(q.real * s.k), f2(q.imag * s.k)) for q in z))); return s
    def label(s, t, d=2.9):      # '甲:270 乙:45:3.4' letter : direction in degrees : distance in mm
        for x in t.split():
            q = x.split(':'); z = s.pt[q[0]] * s.k + pol(float(q[2]) if len(q) > 2 else d, float(q[1])); s.lab.append((q[0], z)); s.box += [z + complex(1.6, 1.6), z - complex(1.6, 1.6)]
        return s
    def out(s, zh=False):
        g = lambda c: '\\FZ{%s}' % c if zh else '\\FE{%s}' % ('$\\%s$' % GR[LET[c]] if LET[c] in GR else LET[c])
        return '\\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round]\n' + '\n'.join(s.L) + '\n' + '\n'.join('\\node[inner sep=0pt] at (%s,%s) {%s};' % (f2(z.real), f2(z.imag), g(c)) for c, z in s.lab) + '\n\\end{tikzpicture}'
    def size(s): x = [z.real for z in s.box]; y = [z.imag for z in s.box]; return max(x) - min(x), max(y) - min(y)
