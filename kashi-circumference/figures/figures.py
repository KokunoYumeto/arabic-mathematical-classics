# -*- coding: utf-8 -*-
"""The three figures of al-Kashi's treatise, calculated from the constructions in the text; Latin and Arabic letters.   Claude Opus 5.6 at effort max, 30 December 2026"""
import importlib.util as iu; from math import cos, sin, radians as rd, sqrt; from pathlib import Path
_s = iu.spec_from_file_location('mfigs', str(Path(__file__).resolve().parent / 'drawing.py')); M = iu.module_from_spec(_s); _s.loader.exec_module(M); pol, foot = M.pol, M.foot
AR = dict(A='ا', B='ب', G='ج', D='د', E='ه', Z='ز', H='ح', T='ط', I='ي', K='ك', L='ل')
class Fig(M.Fig):
    def segs(s, t, dot=False, w=.45):
        for x in t.split(): s.seg(*x.split('-'), dot=dot, w=w)
        return s
    def out(s, ar=False):
        g = lambda c: r'\FZ{%s}' % AR[c.strip("'")] if ar else r'\FE{%s}' % c.strip("'")
        return '\\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round]\n' + '\n'.join(s.L) + '\n' + '\n'.join(r'\node[inner sep=0pt] at (%s,%s) {%s};' % (M.f2(z.real), M.f2(z.imag), g(c)) for c, z in s.lab) + '\n\\end{tikzpicture}'
def one():
    F = Fig(); R = 35; F['A'] = -R; F['B'] = R; F['E'] = 0; F['G'] = pol(R, 108); F['D'] = pol(R, 54); F['Z'] = foot(F['D'], F['A'], F['B']); F['H'] = (F['A'] + F['G']) / 2
    F.arc('E', R, 0, 180); F.segs('A-B A-G A-D B-D D-Z E-H E-D'); F.label('A:200 B:-20 E:270 Z:270 G:108 D:54 H:128'); return F
def two():
    F = Fig(); R = 40; F['A'] = -R; F['B'] = R; F['E'] = 0
    for n, a in (('G', 120), ('D', 60), ('Z', 30), ('H', 15)): F[n] = pol(R, a)
    F.arc('E', R, 0, 180); F.segs('A-B A-G A-D A-Z A-H E-H B-H'); F.label('A:200 B:-30 E:270 G:120 D:60 Z:30 H:15')
    o = 62 + 0j; r = 44; h = 38      # the last arc once more, with a wider angle
    F["E'"] = o; F["B'"] = o + r; F["H'"] = pol(r, h, o); F["T'"] = pol(r, h / 2, o); q = r / cos(rd(h / 2)); F["K'"] = o + q; F["L'"] = pol(q, h, o); F["I'"] = (F["B'"] + F["H'"]) / 2
    F.arc(o, r, 0, h); F.segs("E'-K' E'-L' E'-T' B'-H' K'-L'"); F.label("E':200 B':255:3 H':140:3 T':15:3 I':160:3 K':-35 L':48"); return F
def three():
    F = Fig(); R = 35; F['A'] = -R; F['G'] = R; F['D'] = 0; F['B'] = 1j * R; F['E'] = R / 2; F['Z'] = R / 2 - R * sqrt(5) / 2
    F.arc('D', R, 0, 180); F.segs('A-G D-B B-E B-Z'); F.label('A:200 G:-20 D:270 E:270 Z:270 B:90'); return F
def figs():
    O = {}
    for k, f, cap, pl in (('k1', one, 'The theorem of the first section', 'Mashhad manuscript, p. 3'), ('k2', two, 'The polygon in the circle and the one around it. At the right the last arc is drawn once more, with a wider angle', 'Mashhad manuscript, p. 5'), ('k3', three, '*DZ* is the side of the decagon, *BZ* that of the pentagon, *GZ* the chord of three-tenths of the circumference', 'Mashhad manuscript, p. 52')):
        F = f(); w, h = F.size(); O[k] = dict(en=F.out(), zh=F.out(True), h=h, w=w, cap=cap, place=pl)
    return O
if __name__ == '__main__': print({k: (round(v['w']), round(v['h'])) for k, v in figs().items()})
