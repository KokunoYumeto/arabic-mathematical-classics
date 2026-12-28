# -*- coding: utf-8 -*-
"""The figures of the book that show a sphere with its radii and chords: each is computed in space from a few angles and drawn as a parallel projection, so that everything the text says of it is true in the drawing.
The angles and the direction of the projection are chosen so that the points come as near as possible to their places in the print.
  PY313 -B -X utf8 tusi/fig/solid.py [KEY ...]     writes solid.json and puts the figures into figs.json        Claude Opus 5.6 at effort max, 28 December 2026"""
import json, math, re, sys, zlib; from pathlib import Path; import numpy as np; from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
R = Path(__file__).resolve().parent; r_ = math.radians; O3 = np.zeros(3); e1, e2, e3 = np.eye(3)
un = lambda v: v / max(np.linalg.norm(v), 1e-9); base = lambda v: np.array([v[0], v[1], 0.])
u = lambda t: np.array([math.cos(t), math.sin(t), 0.])
def v(t, a): return np.array([math.cos(t), math.sin(t) * math.cos(a), math.sin(t) * math.sin(a)])
def far(t, a): return math.atan2(math.sin(t), math.cos(t) * math.cos(a))                    # the arc on the slanting circle whose foot is at t on the other one
def cut(P, Q): return (P[2] * Q - Q[2] * P) / (P[2] - Q[2] if abs(P[2] - Q[2]) > 1e-9 else 1e-9)      # where the straight line P Q meets the plane of the base circle
def past(P, Q): return un(P[2] * Q - Q[2] * P)                                                 # where the great circle from P through Q meets the base circle beyond Q

# --- right-angled triangles (Book V)
def quarter(b, a):
    g = far(b, a); B, G, D, E = u(b), v(g, a), e2, v(math.pi / 2, a); return dict(Z=O3, A=e1, a=-e1, B=B, G=G, D=D, E=E)
def m110(p): P = quarter(p['b'], p['a']); m = p['m']; P.update(H=P['G'][0] * e1, K=base(P['G']), T=base(P['E']), M=u(m), L=v(far(m, p['a']), p['a'])); return P
def m111(p): P = quarter(p['b'], p['a']); P.update(H=P['G'][0] * e1, K=base(P['G']), T=base(P['E'])); return P
def m111b(p):
    b, a, d = p['b'], p['a'], p['d']; G = v(-far(b, a), a); E = v(far(d, a), a); return dict(Z=O3, A=e1, B=u(-b), G=G, D=u(d), E=E, H=G[0] * e1, K=base(G), T=base(E))
def m112(p):
    b, a, d = p['b'], p['a'], p['d']; G = v(far(b, a), a); D = v(-d, a); E = u(-far(d, a)); return dict(Z=O3, A=e1, B=u(b), G=G, D=D, E=E, K=base(G), H=G[0] * e1, L=E[0] * e1, T=(E @ D) * D)
def m113(p):
    b, a, d = p['b'], p['a'], p['b'] + p['q']; G = v(far(b, a), a); D = v(d, a); E = u(far(d, a)); return dict(Z=O3, A=e1, B=u(b), G=G, D=D, E=E, K=base(G), H=G[0] * e1, L=E[0] * e1, T=(E @ D) * D)
def m113b(p):
    b, a, d = p['b'], p['a'], p['b'] + p['q']; g, e = far(b, a), far(d, a); G, E = v(g, a), v(e, a); return dict(Z=O3, A=e1, B=u(b), G=G, D=u(d), E=E, N=u(g), M=u(e), H=G[0] * e1, L=E[0] * e1, K=base(G), T=base(E))
def m114(p, s=1):
    b, a, d = p['b'], p['a'], p['b'] + p['q'] if s > 0 else -p['q']; G = v(far(b, a), a); D = u(d); E = v(far(d, a), a) if s > 0 else v(-far(-d, a), a); h = math.asin(G[2]); H = math.cos(h) * D + math.sin(h) * e3; return dict(Z=O3, A=e1, B=u(b), G=G, D=D, E=E, H=H, T=cut(E, H), K=cut(E, G))
def m116(p): P = quarter(p['b'], p['a']); G, E = P['G'], P['E']; H = (G @ E) * E; P.update(T=e3, H=H, S=base(G), N=base(H), L=base(E)); return P
def m117(p): P = m116(p); P['T'] = P['G'][0] * e1; return P
def m118(p):
    a = p['a']; g, h = far(p['b'], a), far(p['b'] + p['q'], a); G, H = v(g, a), v(h, a); E = v(math.pi / 2, a); l, k = math.asin(G[2]), math.asin(H[2]); return dict(Z=O3, A=e1, B=u(p['b']), G=G, H=H, N=u(p['b'] + p['q']), D=e2, E=E, L=math.cos(l) * e2 + math.sin(l) * e3, K=math.cos(k) * e2 + math.sin(k) * e3, M=math.sin(g) * E, T=math.sin(h) * E, O=base(math.sin(g) * E), S=base(math.sin(h) * E), P=e3)
def m122(p, s=1):
    c, n, h = p['c'], p['n'], p['h']; B, G = e1, u(c); A = np.array([math.cos(h) * math.cos(n), math.cos(h) * math.sin(n), math.sin(h)]); D = un(A - (A @ B) * B); E = un(A - (A @ G) * G); return dict(Z=O3, A=A, B=B, G=G, D=D, E=E, K=s * e2, T=u(c - math.pi / 2), M=(A @ B) * B, L=(A @ G) * G, N=base(A), S=base(D), H=base(E))
def m123(p): P = m116(p); P['O'] = P['B'][1] * e2; return P
def m131(p): P = quarter(p['b'], p['a']); a = p['a']; B = P['B']; l = p['b'] + p['q']; P.update(T=B + B[1] * math.tan(a) * e3, K=e2 + math.tan(a) * e3, H=B[0] * e1, L=u(l), M=v(far(l, a), a)); return P
def m132(p):
    b, a, d = p['b'], p['a'], p['d']; B, D = u(b), u(math.pi - d); return dict(X=v(math.pi / 2, a), Z=O3, A=e1, a=-e1, B=B, G=v(far(b, a), a), T=B + B[1] * math.tan(a) * e3, H=B[0] * e1, D=D, E=v(math.pi - far(d, a), a), K=D + D[1] * math.tan(a) * e3, L=D[0] * e1)
def m132b(p):
    b, a, d = p['b'], p['a'], p['d']; B, D = u(b), u(-d); return dict(Z=O3, A=e1, B=B, G=v(far(b, a), a), T=B + B[1] * math.tan(a) * e3, H=B[0] * e1, D=D, E=v(-far(d, a), a), K=D + D[1] * math.tan(a) * e3, L=D[0] * e1)
def m132c(p):
    b, a, d = p['b'], p['a'], p['d']; B, D = u(b), v(-d, a); return dict(Z=O3, A=e1, B=B, G=v(far(b, a), a), T=B + B[1] * math.tan(a) * e3, H=B[0] * e1, D=D, E=u(-far(d, a)), K=np.array([math.cos(d), -math.sin(d) / math.cos(a), 0]), L=D[0] * e1)
def m133(p):
    b, a, d = p['b'], p['a'], p['b'] + p['q']; B, D = u(b), u(d); return dict(Z=O3, A=e1, B=B, D=D, G=v(far(b, a), a), E=v(far(d, a), a), N=v(b, a), M=v(d, a), T=B + B[1] * math.tan(a) * e3, K=D + D[1] * math.tan(a) * e3, H=B[0] * e1, L=D[0] * e1)
def m134(p):
    b, a, d = p['b'], p['a'], p['b'] + p['q']; B, D = u(b), u(d); return dict(Z=O3, A=e1, B=B, D=D, G=v(far(b, a), a), E=v(far(d, a), a), H=B + B[1] * math.tan(a) * e3, T=D + D[1] * math.tan(a) * e3, K=B - B[1] / (D[1] - B[1]) * (D - B))
def m135(p): P = m131(dict(p, q=.1)); E = P['E']; P.update(H=P['B'][1] * e2, L=(P['T'] @ E) * E, M=P['B'][0] * e1); return P
# --- the spherical cutting figure with chords and radii (Book IV): the plane of the idle circle is the base, H the centre; the heights of the three points of the idle triangle over it make the case
def tri(p, order):
    """order like 'B>D>Z' or 'B>D=Z': who stands higher over the base"""
    g = re.split('>', order); z = {}; h = p['h0']
    for i, c in enumerate(reversed(g)):
        if i: h += p['h%d' % i]
        for x in c.split('='): z[x] = h
    f = dict(B=0., D=p['fD'], Z=p['fZ']); return {k: np.array([math.cos(z[k]) * math.cos(f[k]), math.cos(z[k]) * math.sin(f[k]), math.sin(z[k])]) for k in 'BDZ'}
def case(order):
    def m(p):
        P = tri(p, order); B, D, Z = P['B'], P['D'], P['Z']; eq = lambda s, t: abs(s[2] - t[2]) < 1e-7
        P.update(H=O3, A=past(B, D), E=past(B, Z), G=past(D, Z)); P.update(O=-P['A'], S=-P['E'], N=-P['G'])
        for n, s, t in (('BD', B, D), ('BZ', B, Z), ('DZ', D, Z)):
            if not eq(s, t): P[n] = cut(s, t)
        return P
    return m
def first(p):
    """the first claim: idle triangle A B E, idle pillar G Z D; B on the other side of its plane"""
    f = dict(A=0., B=p['fB'], E=p['fE']); z = dict(A=p['hA'], B=-p['hB'], E=p['hE']); P = {k: np.array([math.cos(z[k]) * math.cos(f[k]), math.cos(z[k]) * math.sin(f[k]), math.sin(z[k])]) for k in 'ABE'}; A, B, E = P['A'], P['B'], P['E']; T, K = cut(A, B), cut(E, B); G = past(A, E); P.update(H=O3, T=T, K=K, D=un(T), Z=un(K), G=G, M=-G, L=cut(A, E)); return P

BA = dict(b=(15, 65), a=(25, 65)); BAQ = dict(BA, q=(12, 60)); BAD = dict(BA, d=(20, 80)); C1 = dict(h0=(6, 45), h1=(5, 40), h2=(5, 40), fD=(-150, 150), fZ=(-150, 150)); C2 = dict(h0=(6, 55), h1=(6, 60), fD=(-150, 150), fZ=(-150, 150)); C3 = dict(h0=(10, 70), fD=(-150, 150), fZ=(-150, 150))
def tk(**k): return lambda P: dict({x: P[x] for x in P if len(x) == 1}, **{n: P[s] for n, s in k.items() if s in P})
F = {}
def fig(key, unit, model, box, obs, strokes, change='', names=None, label=None, low='', tiny='', orth=.3): F[key] = dict(orth=orth, unit=unit, model=model, box=box, obs=obs, strokes=strokes, change=change, names=names, label=label or {}, low=low, tiny=tiny)
fig('T066.1', 368, first, dict(fB=(-170, 170), fE=(-170, 170), hA=(10, 75), hB=(5, 75), hE=(5, 75)), 'A@775,1750 B@970,2048 E@672,1787 G@522,2035 H@672,2125 T@840,1849 L@301,1908', 'ATB LEA LKT LGH HKZ HTD BKE ~ADB ~AEG ~BZE ~GZD', 'T, K and L do not lie on one line in the print')
fig('T068.1', 369, first, dict(fB=(-170, 170), fE=(-170, 170), hA=(5, 60), hB=(5, 75), hE=(10, 80)), 'E@475,920 A@655,962 M@737,1077 G@313,1098 H@418,1092 B@553,1240 T@628,1022 L@1121,1060', 'GHML EAL KTL BKE BTA HKZ HTD ~GEAM ~GZDM ~BZE ~BDA')
fig('T071.1', 379, case('B>D>Z'), C1, 'A@820,570 E@745,610 G@674,782 B@923,745 H@893,797 D@886,628 Z@828,637', 'HA HE HG BD DZ BZ ~ADB ~AEG ~BZE ~GZD', 'Z: the print has ل')
fig('T075.1', 389, case('B>D>Z'), C1, 'B@1215,2250 D@1108,1930 Z@855,1935 H@675,2222 T@1023,1675 K@678,1780 L@121,1950 A@952,1783 E@676,1872 G@571,2151', 'BDT BZK DZL TKL HAT HEK HGL ~ADB ~AEG ~BZE ~DZG', names=tk(T='BD', K='BZ', L='DZ'), low='AEG')
fig('T076.1', 391, case('B>Z>D'), C1, 'B@617,1795 Z@640,1664 D@680,1668 H@775,1810 T@740,1548 K@671,1485 L@909,1676 E@697,1560 A@743,1571 N@837,1723 G@545,1647', 'BZK BDT ZDL KTL HEK HAT HNL ~GEAN ~GZDN ~BZE ~BDA', 'A is missing in the print', names=tk(T='BD', K='BZ', L='DZ'), low='AEGN')
fig('T077.1', 393, case('Z>B>D'), C1, 'B@855,945 D@783,917 Z@787,1016 H@712,990 L@554,828 K@967,828 T@779,828', 'BDL ZBK ZDT LTK HAL HNT HSK ~GEANS ~SBZE ~NDZG ~ADB', names=tk(L='BD', K='BZ', T='DZ'))
fig('T077.2', 395, case('Z>D>B'), C1, 'Z@652,1990 D@700,1925 B@775,1950 H@810,2150 L@755,1850 T@1045,2040 K@864,1921 N@763,1895 S@854,1965 O@880,2117 A@568,1918 E@558,2055 G@613,2170', 'ZDL ZBK DBT LKT HNL HSK HOT ~ADBO ~EZBS ~GZDN ~AEG ~NSO', 'in the print the lines of the chords do not pass through the points', names=tk(L='DZ', K='BZ', T='BD'), low='NSOAEG')
fig('T078.1', 397, case('D>B>Z'), C1, 'D@495,1580 B@492,1448 Z@600,1478 H@650,1617 T@486,1203 K@950,1575 L@704,1377 O@530,1306 G@720,1460 E@705,1600 A@590,1700', 'DBT BZK DZL TLK HOT HGL HEK ~ADBO ~OGEA ~EZB ~DZG', 'A is missing in the print', names=tk(T='BD', K='BZ', L='DZ'), low='OGEA')
fig('T079.1', 400, case('D>Z>B'), C1, 'D@897,1010 Z@885,930 B@800,933 H@725,1170 T@650,814 K@500,944 L@843,647 S@640,1068 O@665,870 G@800,815 A@935,1100 E@960,935', 'DBT ZBK DZL KTL HSK HOT HGL ~SOGEA ~OBDA ~SBZE ~GZD', 'G is missing in the print', names=tk(T='BD', K='BZ', L='DZ'), low='SOGAE')
fig('T080.1', 402, case('B>D=Z'), C2, 'B@738,1995 D@737,1840 Z@690,1840 H@603,1930 T@736,1650 K@631,1650 A@702,1738 E@613,1745 N@820,1860 G@520,1935', 'BDT BZK DZ TK HEK HAT HG ~GEAN ~GZDN ~BZE ~BDA', names=tk(T='BD', K='BZ'), low='AENG')
fig('T081.1', 404, case('D>B=Z'), C2, 'D@985,1500 B@972,1622 Z@888,1616 H@857,1497 T@952,1808 K@740,1793 O@915,1687 G@807,1624 E@765,1490 A@860,1385', 'DBT DZK BZ TK HOT HGK HE ~ADBO ~AEGO ~EZB ~DZG', 'D and G are missing in the print', names=tk(T='BD', K='DZ'), low='OGEA')
fig('T081.2', 405, case('D>B=Z'), C2, 'D@535,1540 B@618,1583 Z@560,1603 H@615,1475 T@809,1682 K@617,1748 O@722,1589 G@616,1675 S@703,1445 E@495,1645 A@465,1460', 'DBT DZK BZ TK HOT HGK HS ~ADBO ~SBZE ~DZG ~AEGOS', names=tk(T='BD', K='DZ'), low='OGSEA')
fig('T082.1', 407, case('Z>D=B'), C2, 'Z@905,1190 D@985,1128 B@1060,1180 H@1042,1270 K@1081,1054 T@1246,1168 N@1072,1102 S@1154,1214 O@1135,1334 A@880,1103 E@845,1190 G@830,1310', 'ZDK ZBT DB KT HNK HST HO ~ADBO ~EZBS ~GZDN ~NSO ~AEG', names=tk(K='DZ', T='BZ'), low='NSOAEG')
fig('T082.2', 408, case('Z>D=B'), C2, 'Z@397,1190 D@345,1115 B@425,1108 H@310,1180 K@241,965 T@481,944 N@279,1083 S@430,1015 A@248,1185 E@265,1272 G@375,1375', 'ZDK ZBT DB TK HNK HST HA ~SNAEG ~SBZE ~NDZG ~ADB', names=tk(K='DZ', T='BZ'), low='NSAEG')
fig('T083.1', 410, case('D=Z>B'), C2, 'B@1160,880 T@945,740 K@1150,603 H@992,1020 Z@1214,915 D@1162,949 S@964,852 O@1087,770 G@1245,853 E@1262,975 A@1145,1090', 'DBK ZBT DZ TK HST HOK HG ~SOGEA ~OBDA ~SBZE ~DZG', 'B stands at a wrong crossing in the print', names=tk(K='BD', T='BZ'), low='SOGEA')
fig('T083.2', 411, case('D=Z>B'), C2, 'B@317,900 D@285,975 Z@335,1000 H@495,1040 T@274,660 K@394,720 S@358,804 O@409,768 N@252,920 A@280,1098 E@370,1080 G@420,1005', 'ZBT DBK DZ TK HST HOK HN ~OBDA ~SBZE ~NDZG ~OSN ~AEG', 'E and G are missing in the print', names=tk(K='BD', T='BZ'), low='SONAEG')
fig('T084.1', 413, case('B=Z>D'), C2, 'B@953,595 Z@930,452 D@1010,443 H@1030,605 K@1138,429 T@1101,200 A@1066,398 N@1111,473 E@995,390 G@828,490', 'BDT ZDK ZB TK HAT HNK HE ~GEAN ~GZDN ~EZB ~ADB', 'Z: the print has ل; N is missing in the print', names=tk(T='BD', K='DZ'), low='ANEG')
fig('T084.2', 414, case('B=Z>D'), C2, 'D@352,500 B@378,606 Z@285,570 H@268,472 K@479,367 T@303,299 A@284,394 N@384,414 S@458,545 E@222,410 G@127,552', 'BDT ZDK ZB TK HAT HNK HS ~GEANS ~NDZG ~ADB ~EZBS', names=tk(T='BD', K='DZ'), low='ANSEG')
fig('T084.3', 416, case('B=D>Z'), C2, 'Z@1055,1793 B@1140,1822 D@1118,1733 H@1060,1690 T@834,1718 K@891,1949 E@978,1700 G@989,1799 O@1105,1872 A@1055,1597', 'BZT DZK DB TK HET HGK HO ~ADBO ~AEGO ~EZB ~DZG', 'E is missing in the print; a second ب is left out', names=tk(T='BZ', K='DZ'), low='EGOA')
fig('T084.4', 417, case('B=D>Z'), C2, 'Z@425,1790 B@522,1878 D@520,1788 H@430,1975 T@192,1579 K@197,1795 E@311,1777 G@286,1863 A@424,1710', 'BZT DZK DB TK HET HGK HA ~AEG ~ADB ~EZB ~DZG', 'H: the print has ع', names=tk(T='BZ', K='DZ'), low='EGA')
fig('T085.1', 419, case('B=D=Z'), C3, 'D@1060,1680 Z@712,1692 H@715,2010 A@705,1590 B@1067,1995 E@425,1777 G@360,2012', 'HA HE HG ZD DB ZB ~ADB ~AEG ~EZB ~DZG')
fig('T110.1', 511, m110, dict(BA, m=(30, 80)), 'A0 G9,10 L3 E1,2,18 B12 M11 D8 T15 K13 H6 Z5,7', 'AHZ ZKB ZTD ZE GH GK KH ET ~AGLE ~ABMD ~ED ~GB ~LM')
fig('T110.2', 512, m110, dict(BA, m=(30, 80)), 'D2 M11 B7 L16 K9 G15 A10,12 T6 E1,3 H13 Z4', 'AHZ ZKB ZTD ZE GH GK KH ET ~ABMD ~AGLE ~DE ~BG ~LM')
fig('T111.1', 513, m111, BA, 'a@878,1035 A@1280,1010 D@1055,810 B@1155,820 E@1015,920 G@1085,908 Z@1072,1025 H@1103,1022 T@1065,935 K@1108,935', 'aZHA ZTD ZE ET ZKB GK GH KH ~ABDa ~AGEa ~DE ~BG', 'G is missing in the print', label=dict(a='A'))
fig('T111.2', 514, m111b, BAD, 'A@313,845 D@518,850 G@200,862 H@305,920 T@428,964 B@203,975 E@466,975 K@248,1050 Z@290,1130', 'ZHA ZTD ZE ET ZKB GH GK KH ~BAD ~GAE ~GB ~DE')
fig('T112.1', 518, m112, BAD, 'D@545,1140 A@652,1165 B@825,1125 T@567,1200 K@790,1200 L@659,1238 H@665,1330 E@545,1388 G@785,1355 Z@677,1425', 'ZTD ZHLA ZKB GK GH KH ET EL TL ~DAG ~BAE ~DE ~BG')
fig('T113.1', 520, m113, BAQ, 'E@838,245 B@690,277 G@725,338 D@888,373 A@540,402 T@852,405 H@665,452 L@703,468 Z@757,492 K@695,313', 'AHLZ ZKB ZTD EL ET TL GH GK KH ~AGD ~ABE ~GB ~ED')
fig('T113.2', 524, m113b, BAQ, 'M@838,1575 D@708,1560 N@620,1583 B@575,1608 G@650,1645 A@480,1703 E@817,1688 H@535,1740 L@605,1783 Z@715,1848', 'AHLZ HKN HG GK ZKB LTM LE ET ZTD ~ABNDM ~AGE ~GB ~GN^A ~ED ~EM^A', 'L: the print has ن')
fig('T114.1', 527, m114, BAQ, 'T@1352,1905 D@1258,2020 B@1050,2075 K@862,2090 A@955,2175 E@1225,2173 Z@1045,2265 G7 H5', 'EHT ZDT EGK ZAK TK HG ~ABD ~AGE ~BG ~DHE')
fig('T114.2', 528, lambda p: m114(p, -1), dict(BA, q=(20, 80)), 'E@203,2008 B@545,1940 A@318,1983 D@185,2130 G@475,2160 H@240,2215 Z@430,2270 K@366,2104 T@230,2161', 'ETH EKG ZTD ZKA TK HG ~EAG ~DAB ~EDH ~BG', 'A and T are missing in the print')
fig('T116.1', 531, m116, dict(a=(45, 65), b=(35, 60)), 'T@685,802 G@745,965 E@848,950 H@805,1025 B@738,1045 D@880,1062 S@722,1100 A@530,1130 L@820,1120 N@793,1158 Z@625,1340', 'ZT ZSB ZHE ZNLD GH GS HN NS EL ~ABD ~AGE ~TED ~TGB')
fig('T117.1', 535, m117, dict(a=(48, 65), b=(30, 60)), 'E@820,805 H@770,870 G@550,857 D@885,945 A@430,965 L@830,980 N@772,1015 S@643,1005 B@672,900 T@507,1030 Z@607,1108', 'ZTA ZSB ZHE ZNLD GH HN SN GS EL GT ~AGE ~ABD ~ED ~GB', 'S and B are missing in the print')
fig('T118.1', 538, m118, dict(a=(40, 60), b=(20, 45), q=(15, 40)), 'E@757,737 H@617,785 K@832,795 L@875,852 G@487,908 N@673,890 D@918,910 T@703,948 S@862,965 B@530,955 A@415,1090 M@668,1100 O@738,1118 Z@632,1240', 'ZMTE ZOSD GM HT MO TS LM KT ~AGHE ~ABND ~EKLD ~HN ~GB ~GL^P ~HK^P')
fig('T122.1', 551, m122, dict(c=(50, 78), n=(15, 50), h=(28, 55)), 'G@971,401 B@1200,392 A@1058,435 M@1165,462 L@978,462 N@1066,526 E@1244,562 T@1370,609 H@1275,649 D@923,622 K@818,692 S@862,707 Z@1008,763', 'ZMB ZLG ZD ZE ZHT ZSK AM AL AN NM NL EH DS ~BAD ~GAE ~ET ~DK ~KGBT')
fig('T122.2', 552, lambda p: m122(p, -1), dict(c=(26, 60), n=(-50, -14), h=(16, 45)), 'B@201,379 A@315,428 G@67,458 M@218,455 N@300,510 L@143,564 E@506,503 T@679,506 H@560,584 D@472,613 S@546,759 K@782,747 Z@290,770', 'ZMB ZLG ZD ZE ZHT ZSK AM AL AN NM NL EH DS ~BAD ~GAE ~ET ~DK ~GBTK', orth=.1)
fig('T123.2', 558, m123, dict(a=(50, 65), b=(30, 60)), 'E0 H4 D7 G3 B14 O8 N9 S15 A1 Z6', 'ZSB ZHE ZNOD GH HN NS GS BO ~AGE ~ABD ~ED ~GB')
fig('T131.1', 583, m131, dict(a=(48, 62), b=(30, 55), q=(10, 45)), 'A7 B11 L8 D4 E12 K1 Z0,2 H13,16 G3', 'AHZ BH BZ TH ZGT ZD ZEK DK BT ~ABLD ~AGME ~DE ~BG ~LM', 'Z: the print has no letter at some of the points')
fig('T132.1', 584, m132, dict(a=(40, 60), b=(35, 62), d=(35, 60)), 'A0 a1 B2 T9 H4 D3,7 K8 L5 Z6 X13,16', 'aLZHA ZGT ZEK BT DK TH KL BH DL ~ABDa ~AGEa ~BG ~DE', 'in the print G and E do not lie on the lines Z T and Z K', label=dict(a='A'), tiny='TK')
fig('T132.2', 585, m132b, dict(a=(48, 60), b=(42, 62), d=(35, 58)), 'A0 B4 T12 H15 K5 E6,8 D1 L14 Z11 G10', 'AHLZ ZGT ZEK BH BT TH DL DK KL ~DAB ~EAG ~DE ~BG', 'Z: the print has ا', tiny='TK')
fig('T132.3', 588, m132c, dict(a=(45, 60), b=(42, 62), d=(35, 58)), 'A4 B1 T12 H15 G6 D5 K14 E10 L17 Z2', 'AHLZ ZB ZD ZGT ZEK BH TH BT DL LK DK ~DAG ~EAB ~ED ~GB', 'L: the print has ن', tiny='TK')
fig('T133.1', 591, m133, dict(a=(48, 62), b=(28, 48), q=(20, 50)), 'A8 B16 T4 D12 K1 E2 G6 N15 M10 L7 H13 Z0', 'AHLZ ZGT ZEK HB HNT LD LMK BT DK ~ABD ~AGE ~BG ~DE ~BN^A ~DM^A')
fig('T134.1', 594, m134, dict(a=(50, 62), b=(25, 55), q=(20, 60)), 'K10 A9 B12 D3 T4 H1 G2 E5 Z0', 'KAZ KBD KHT ZGH ZET BH DT ~ABD ~AGE ~BG ~DE')
fig('T135.1', 597, m135, BA, 'A2 B1 D0 K11 H3 L12 T15 G7 E10 Z4 M9', 'AMZ BM BH BT TL HL ZGT ZHD ZELK DK ~ABD ~AGE ~DE ~BG')


def observed(key, f):
    pg, _, i = key.partition('.'); tr = json.load(open(R / 'trace' / (pg + '.json'))); out = {}
    for t in f['obs'].split():
        m = re.match(r'^([A-Za-z])@(-?[\d.]+),(-?[\d.]+)$', t)
        if m: out[m[1]] = np.array([float(m[2]), float(m[3])])
        else: m = re.match(r'^([A-Za-z])([\d,]+)$', t); out[m[1]] = np.mean([tr[int(i) - 1]['nodes'][int(k)] for k in m[2].split(',')], 0)
    return out


def model(f, th): P = f['model'](dict(zip(f['box'], th))); return f['names'](P) if f['names'] else P


def run(key):
    f = F[key]; ob = observed(key, f); N = list(ob); Y = np.array([ob[k] for k in N]); w = np.array([.12 if k in f['tiny'] else .7 if k in f['low'] else 1. for k in N]); lo = np.radians([b[0] for b in f['box'].values()]); hi = np.radians([b[1] for b in f['box'].values()]); rng = np.random.default_rng(zlib.crc32(key.encode())); size = max(np.ptp(Y, 0))
    def lin(th):
        P = model(f, th); Q = np.array([np.r_[P[k], 1.] for k in N]); W = w[:, None]; A = np.vstack([Q * W, 1e-3 * np.eye(4)[:3]]); M = np.linalg.lstsq(A, np.vstack([Y * W, np.zeros((3, 2))]), rcond=None)[0]; return Q, M
    def r1(th):
        try: Q, M = lin(th)
        except Exception: return np.full(2 * len(N) + 2, 1e3)
        m = M[:3].T; s = np.linalg.norm(m, axis=1); return np.r_[np.clip((Q @ M - Y) * w[:, None], -2 * size, 2 * size).ravel(), .12 * (s[0] - s[1]), .12 * (m[0] @ m[1]) / max(math.sqrt(s[0] * s[1]), 1e-6)]
    best = []
    for _ in range(60):
        th = lo + (hi - lo) * rng.random(len(lo))
        try: q = least_squares(r1, th, bounds=(lo, hi), max_nfev=60, diff_step=1e-5)
        except Exception: continue
        best.append((q.cost, q.x))
    best.sort(key=lambda t: t[0]); x = np.r_[best[0][1], lin(best[0][1])[1].ravel()]; n = len(lo); used = sorted({c for s in f['strokes'].split() for c in re.sub(r'\^.', '', s.lstrip('~'))}); gap = size * .085
    def r2(x):
        P = model(f, x[:n]); M = x[n:].reshape(4, 2); q = {k: np.r_[P[k], 1.] @ M for k in used}; m = M[:3].T; s = np.linalg.norm(m, axis=1); res = [(np.r_[P[k], 1.] @ M - ob[k]) * w[i] for i, k in enumerate(N)]; rep = [1.3 * max(0, gap - np.linalg.norm(q[a] - q[b])) for i, a in enumerate(used) for b in used[i + 1:]]
        return np.r_[np.concatenate(res), rep, f['orth'] * (s[0] - s[1]), f['orth'] * (m[0] @ m[1]) / math.sqrt(s[0] * s[1])]
    q = least_squares(r2, x, bounds=(np.r_[lo, np.full(8, -np.inf)], np.r_[hi, np.full(8, np.inf)]), x_scale=np.r_[np.full(n, .02), np.full(8, 5.)], max_nfev=200); th, M = q.x[:n], q.x[n:].reshape(4, 2); P = model(f, th); d = [float(np.linalg.norm(np.r_[P[k], 1.] @ M - ob[k])) for k in N]
    return key, dict(angles={k: round(math.degrees(v), 3) for k, v in zip(f['box'], th)}, M=np.round(M, 4).tolist(), size=float(size), off=dict(zip(N, np.round(d, 1).tolist())))


def arc3(P, Q, axis=None):
    """cubic pieces of the arc from P to Q, about the centre of the sphere or about an axis"""
    if axis is None: c = O3; n = un(np.cross(P, Q))
    else: c = (P @ axis) * axis; n = axis if np.cross(P - c, Q - c) @ axis > 0 else -axis
    p = P - c; r = np.linalg.norm(p); t = math.acos(max(-1, min(1, un(p) @ un(Q - c)))); k = max(1, math.ceil(t / (math.pi / 6))); h = 4 / 3 * math.tan(t / k / 4); o = np.cross(n, un(p)); at = lambda s: c + r * (math.cos(s) * un(p) + math.sin(s) * o); tg = lambda s: r * (-math.sin(s) * un(p) + math.cos(s) * o); out = [at(0)]
    for i in range(k): a, b = t * i / k, t * (i + 1) / k; out += [at(a) + h * tg(a), at(b) - h * tg(b), at(b)]
    return out


def draw(key, s):
    f = F[key]; P = model(f, np.radians([s['angles'][k] for k in f['box']])); M = np.array(s['M']); pr = lambda v: [round(float(t), 3) for t in np.r_[v, 1.] @ M]; S = []; used = set()
    for t in f['strokes'].split():
        m = re.match(r'^(~?)([A-Za-z]+)(?:\^([A-Z]))?$', t); Q = [P[c] for c in m[2]]; used |= set(m[2])
        if not m[1]: a, b = max(((p, q) for i, p in enumerate(Q) for q in Q[i + 1:]), key=lambda t: np.linalg.norm(t[0] - t[1])); S.append(dict(name=m[2], k='l', w=0, path=[pr(a), pr(b)]))
        else:
            path = []
            for p, q in zip(Q, Q[1:]): path += arc3(p, q, P[m[3]] if m[3] else None)[1 if path else 0:]
            S.append(dict(name=m[2], k='a', w=0, path=[pr(v) for v in path]))
    return dict(unit=f['unit'], page=key.split('.')[0], pts={k: pr(P[k]) for k in sorted(used)}, strokes=S, change=f['change'], label=f['label'], solid=1, moved=max(s['off'].values()))


if __name__ == '__main__':
    j = R / 'solid.json'; D = json.loads(j.read_text(encoding='utf-8')) if j.exists() else {}; want = [k for k in F if not sys.argv[1:] or any(k.startswith(a) for a in sys.argv[1:])]
    if want != ['draw'] and 'draw' not in sys.argv:
        with ProcessPoolExecutor(8) as ex:
            for k, s in ex.map(run, want): D[k] = s; print(k, 'size %.0f' % s['size'], 'mean %.0f' % np.mean(list(s['off'].values())), s['angles'], s['off'], flush=True)
        j.write_text(json.dumps(D, ensure_ascii=False, indent=0), encoding='utf-8', newline='\n')
    G = json.load(open(R / 'figs.json', encoding='utf-8'))
    for k in D: G[k] = draw(k, D[k])
    json.dump(G, open(R / 'figs.json', 'w', encoding='utf-8'), ensure_ascii=False); print(len(G), 'figures')
