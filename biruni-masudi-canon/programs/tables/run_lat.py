import sys; from fold import *
import battani
R = lambda a, b: [n for n in range(a, b + 1) if n in U]
A = battani.rows('stations_en.tex'); B = battani.rows('latitudes_en.tex')[:30]
F = lambda v: '%d;%02d' % (v // 60, v % 60)
def beside(L, rows, k, name):      # al-Battani has every sixth line
    o = []
    for r in rows:
        i = r[0][0]
        if 1 <= i <= len(L) and len(r) > k and r[k]:
            q = r[k]; b = q[0] * 60 + (q[1] if len(q) > 1 else 0); d = L[i - 1].v - b
            if d: o.append('%d: %s [Batt. %s]' % (i, F(L[i - 1].v), F(b)))
    print('      beside al-Battani:', ' '.join(o) or 'all the same')
if __name__ == '__main__':
    T = R(2470, 2481); S = []
    for q, (nm, c) in enumerate((('Saturn', 3), ('Jupiter', 5), ('Mars', 7), ('Venus', 9), ('Mercury', 11))):
        L = fold('station of ' + nm, seq(T, c, 2)); S += L; beside(L, A, 2 + 2 * q, nm)
    save('stations', S); remarks('stations')
    T = R(2536, 2570); S = []
    for nm, c in (('Saturn north', 3), ('Saturn south', 5), ('Jupiter north', 7), ('Jupiter south', 9), ('Mars north', 11), ('Mars south', 13), ('Venus inclination', 15), ('Venus slant', 17), ('Mercury inclination', 19), ('Mercury slant', 21), ('minutes', 23)):
        S += fold('latitude, ' + nm, seq(T, c, 2), fix={('Mercury slant'): {178: 8}, 'minutes': {170: 59 * 60 + 2}}.get(nm))
        if nm == 'Mercury slant': remark(S[-180:], 178, 'Both copies have 0;3. The letters for 3 and 8 differ only by a dot.')
        if nm == 'minutes': remark(S[-180:], 170, 'The manuscript has 58;52, the print 59;52; the even rise gives 59;2.')
        if c <= 13: beside(S[-180:], B, (c + 1) // 2, nm)
    save('latitudes', S); remarks('latitudes')
