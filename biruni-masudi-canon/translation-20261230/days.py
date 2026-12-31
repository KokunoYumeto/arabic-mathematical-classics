# -*- coding: utf-8 -*-
"""Days of the old calendars in the Julian calendar, for the notes of al-Bīrūnī's Canon.      Claude Opus 5.6 at effort max, 31 December 2026
Yazdgird: 1 Farwardīn 1 = Tuesday 16 June 632, years of 365 days, the five extra days after Ābān.  Nabonassar: 1 Thoth 1 = Wednesday 26 February 747 BC, years of 365 days.  Hijra: Friday 16 July 622 (civil, 11 leap years in 30).  Alexander: 1 Tishrīn I of year 1 = 1 October 312 BC, Julian months."""
W = 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(); MO = 'January February March April May June July August September October November December'.split()
PM = {k: i + 1 for i, k in enumerate('Farwardīn Ardībihisht Khurdād Tīr Murdād Shahrīwar Mihr Ābān Ādhar Day Bahman Isfandārmadh'.split())}; SY = {'Tishrīn I': 10, 'Tishrīn II': 11, 'Kānūn I': 12, 'Kānūn II': 1, 'Shubāṭ': 2, 'Ādhār': 3, 'Nīsān': 4, 'Ayyār': 5, 'Ḥazīrān': 6, 'Tammūz': 7, 'Āb': 8, 'Īlūl': 9}
yaz = lambda y, m, d: 1952063 + 365 * (y - 1) + 30 * (m - 1) + d - 1 + (5 if m > 8 else 0)
nab = lambda y, m, d: 1448638 + 365 * (y - 1) + 30 * (m - 1) + d - 1
nabfull = lambda years, days: 1448638 + 365 * years + days      # full years and days gone by since the epoch
hij = lambda y, m, d: (11 * y + 3) // 30 + 354 * y + 30 * m - (m - 1) // 2 + d + 1948440 - 385
def juljd(y, m, d):      # Julian calendar -> day number (y astronomical, 0 = 1 BC)
    a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3; return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083
alex = lambda y, m, d: juljd(y - (312 if m >= 10 else 311) + 0, m, d)
def show(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; day = e - (153 * m + 2) // 5 + 1; mo = m + 3 - 12 * (m // 10); y = d - 4800 + m // 10; return f'{W[j % 7]}, {day} {MO[mo - 1]} ' + (f'{y}' if y > 0 else f'{1 - y} BC')
if __name__ == '__main__':
    assert show(1952063) == 'Tuesday, 16 June 632' and show(1448638) == 'Wednesday, 26 February 747 BC' and show(hij(1, 1, 1)) == 'Friday, 16 July 622', (show(1952063), show(1448638), show(hij(1, 1, 1)))
    L = [('P1469 24 Murdād 385 Y, Thursday', yaz(385, 5, 24)), ('P1470 25 Ābān 385 Y, Thursday', yaz(385, 8, 25)), ('P1477 6 Tīr 385 Y', yaz(385, 4, 6)), ('28 Khurdād 385 Y', yaz(385, 3, 28)), ('P1496 12 Ardībihisht 245 Y, Sunday', yaz(245, 2, 12)), ('P1496 29 Ramaḍān 259 H, Tuesday', hij(259, 9, 29)), ('P1496 same +1', hij(259, 9, 29) + 1), ('P1510 316 Nab 21 Phamenoth', nab(316, 7, 21)), ('P1511 28.8.448 Nab?', nab(468, 8, 28)), ('P1511 12.12.887 Nab night to Friday', nab(887, 12, 12)), ('P1511 16 Ḥazīrān 1299 Al', alex(1299, 6, 16)),
         ('P1516 17 Hadrian = 880 Nab, 7 Athyr', nab(880, 3, 7)), ('P1531 3 Day 200 Y', yaz(200, 10, 3)), ('P1531 5 Farwardīn 201', yaz(201, 1, 5)), ('P1531 9 Tīr 201', yaz(201, 4, 9)), ('P1565 21 Tīr 378 Y', yaz(378, 4, 21)), ('P1571 1 Tīr 385', yaz(385, 4, 1)), ('P1571 4 Mihr 385', yaz(385, 7, 4)), ('P1587 1 Farwardīn 400', yaz(400, 1, 1)), ('P1587 minus 11 y 175 d', yaz(400, 1, 1) - 11 * 365 - 175), ('P1661 14 Rabīʿ II 393', hij(393, 4, 14)), ('P1661 6 Isfandārmadh 371 Y?', yaz(371, 12, 6)), ('P1664 13 Shawwāl 393', hij(393, 10, 13)), ('P1665 14 Ramaḍān 394', hij(394, 9, 14)),
         ('P1711 28 Ābān 239 Y, Monday', yaz(239, 8, 28)), ('P1722 Hipparchus', nabfull(619, 317)), ('P1778 882 y 72 d', nabfull(882, 72)), ('P2072 453 y 124 d', nabfull(453, 124)), ('P2073 885 y 218 d', nabfull(885, 218)), ('P2073 6 Day 399 Y', yaz(399, 10, 6)), ('P2254 22 Nīsān 1330 Al', alex(1330, 4, 22)), ('P1701 Balkh 1777 y 73 d', nabfull(1777, 73)), ('P1701 al-Battani 1648 y ?', nab(1649, 6, 24)), ('P1817 126 y', nabfull(126, 86)), ('P1817 224 y', nabfull(224, 196)), ('P1818 1630 y 189 d', nabfull(1630, 189)), ('P1820 1648 y 204 d', nabfull(1648, 204))]
    for a, j in L: print(a, '=', show(j))
