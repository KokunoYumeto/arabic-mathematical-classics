# -*- coding: utf-8 -*-
"""Were there eclipses on the days that the Canon names?  Sun and Moon after ERFA (epv00, moon98), true ecliptic of date; for each day the moment of new or full moon nearest to it, the Moon's latitude there, and the kind of eclipse by the usual limits.      PY313 -X utf8 eclipses.py      Claude Opus 5.6 at effort max, 31 December 2026"""
import erfa, numpy as np, sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import days
def dt(j):      # seconds, Terrestrial Time less Universal Time (Morrison and Stephenson 2004, polynomial of Espenak and Meeus)
    y = (j - 2451545) / 365.25 + 2000
    if y < -500: u = (y - 1820) / 100; return -20 + 32 * u * u
    if y < 500: u = y / 100; return 10583.6 - 1014.41 * u + 33.78311 * u ** 2 - 5.952053 * u ** 3 - .1798452 * u ** 4 + .022174192 * u ** 5 + .0090316521 * u ** 6
    if y < 1600: u = (y - 1000) / 100; return 1574.2 - 556.01 * u + 71.23472 * u ** 2 + .319781 * u ** 3 - .8503463 * u ** 4 - .005050998 * u ** 5 + .0083572073 * u ** 6
    return 60
def pos(t):      # t = JD (TT); ecliptic longitude of sun and moon, latitude of the moon, of date; distance of the moon
    pvh, pvb = erfa.epv00(t, 0); s = -np.array(pvh['p']); m = np.array(erfa.moon98(t, 0)['p']); R = erfa.ecm06(t, 0); s, m = R @ s, R @ m; a = lambda v: (np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arcsin(v[2] / np.linalg.norm(v)))); return a(s)[0], *a(m), np.linalg.norm(m) * 149597870.7
def syzygy(j, full):
    t = j; w = 180 if full else 0
    for _ in range(12): s, l, b, r = pos(t); t -= (((l - s - w + 180) % 360) - 180) / 12.19
    s, l, b, r = pos(t); ut = t - dt(t) / 86400; return ut, b, r, s, l
def tell(name, j, full, east):      # east: longitude of the place in degrees
    ut, b, r, s, l = syzygy(j, full); loc = ut + east / 360; d = int(np.floor(loc + .5)); h = (loc + .5 - d) * 24; par = np.degrees(np.arcsin(6378.14 / r)); sm = np.degrees(np.arcsin(1737.4 / r)); 
    if full: um = 1.02 * (par - .2666 + .0024); g = abs(b) * np.cos(np.radians(5.1)); mag = (um + sm - g) / (2 * sm); k = 'total' if g < um - sm else 'partial' if g < um + sm else 'none'
    else: g = abs(b); mag = 0; k = 'solar eclipse somewhere' if g < par + .2666 + sm else 'none'
    print(f'{name}: {days.show(d)}, {int(h):02d}:{int(h % 1 * 60):02d} local mean time; moon latitude {b:+.2f}; {k}' + (f', magnitude {mag:.2f}' if full and k != 'none' else ''))
if __name__ == '__main__':
    D = days
    tell('P1654 Babylon 1', D.juljd(-720, 3, 19), True, 44.4); tell('P1654 Babylon 2', D.juljd(-719, 3, 8), True, 44.4); tell('P1654 Babylon 3', D.juljd(-719, 9, 1), True, 44.4)
    tell('P1661 Gurganj 1', D.juljd(1003, 2, 19), True, 59.15); tell('P1664 Gurganj 2', D.juljd(1003, 8, 14), True, 59.15); tell('P1665 Gurganj 3', D.juljd(1004, 7, 4), True, 59.15)
    tell('P1701 Raqqa', D.juljd(901, 8, 2), True, 39.0); tell('P1701 Balkh', D.juljd(1030, 2, 20), True, 66.9); tell('P1817 a', D.juljd(-620, 4, 21), True, 44.4); tell('P1817 b', D.juljd(-522, 7, 16), True, 44.4)
    tell('P1818 a', D.juljd(883, 7, 23), True, 39.0); tell('P1820 b', D.juljd(901, 8, 2), True, 39.0); tell('P1496 Nishapur', D.juljd(873, 7, 28), False, 58.8); tell('P1496 Sarakhs', D.juljd(876, 5, 27), False, 61.2)
    # every dated eclipse of the moon in treatises 7 and 8, by the full date that he gives for Ghazna (Egyptian years and days gone by since noon of 26 February 747 BC): his time beside the calculated one
    print(); rows = []; G = 68.42; sx = lambda s: sum(float(x) / 60 ** i for i, x in enumerate(s.replace(';', ',').split(',')))
    for n, y, d in (('P1654 a', 26, '28;27,33,57'), ('P1654 b', 27, '17;33,57,35'), ('P1654 c', 27, '194;24,38,10'), ('P1694', 256, '122;30,58,39'), ('P1695', 871, '256;27,28,37'), ('P1696', 573, '206;42,2,9'), ('P1699', 245, '327;31,51,42'), ('P1661', 1750, '65;19,5,30'), ('P1664', 1750, '241;30,48,2'), ('P1665', 1751, '201;37,37,19'), ('P1701 Raqqa', 1648, '204;43,22,30'), ('P1701 Balkh', 1777, '73;37,17,14'), ('P1817 a', 126, '86;48,56,50'), ('P1817 b', 224, '196;31,39,20'), ('P1818', 1630, '189;25,20,10'), ('P1820', 1648, '204;43,55,10')):
        his = 1448638 + 365 * y + sx(d) - G / 360; ut, b, r, s, l = syzygy(his, True); par = np.degrees(np.arcsin(6378.14 / r)); sm = np.degrees(np.arcsin(1737.4 / r)); um = 1.02 * (par - .2642); g = abs(b) * np.cos(np.radians(5.1)); mag = (um + sm - g) / (2 * sm); loc = his + G / 360; dd = int(np.floor(loc + .5)); h = (loc + .5 - dd) * 24
        print(f'{n}: his middle {days.show(dd)}, {int(h):02d}:{int(h % 1 * 60):02d} at Ghazna; calculated {(ut - his) * 1440:+.0f} minutes from it; magnitude {mag:.2f}')
        rows.append([n.split()[0], days.show(dd), f'{int(h):02d}:{int(h % 1 * 60):02d}', f'{(ut - his) * 1440:+.0f}', f'{mag:.2f}'])
    open(Path(__file__).resolve().parent / 'eclipses.tsv', 'w', encoding='utf-8', newline='\n').write('\n'.join('\t'.join(r) for r in rows) + '\n')
