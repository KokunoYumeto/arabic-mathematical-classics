# The 28 root extractions (Mashhad 5389, pp. 11-38) and the extraction of the side (p. 39) as tables: calculated in roots.py, written as the page has them.
# root_lines.json: for each operation the lines of the page from top to bottom, each a list of row names of roots.py.
# root_cells.tsv:  what the page has otherwise: operation, row, column, reading. Reading: '-' the cell is empty; a number: this stands there (the calculated one follows in brackets); '=N' a number that is his way of rounding, printed as it stands; '?' cannot be read.
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from roots import *
H0 = Path(__file__).resolve().parent
COLS = [3] + list(range(2, -21, -1)) + ['m']
def ab(n):
    if n == 0: return '٠'
    return (' يكلمنس'[n // 10] if n >= 10 else '') + (' ابجدهوزحط'[n % 10] if n % 10 else '')
def cells():
    D = {}; p = H0 / 'root_cells.tsv'
    if p.exists():
        for l in p.read_text(encoding='utf-8').split('\n')[1:]:
            r = l.split('\t')
            if len(r) >= 4: D.setdefault(int(r[0]), {})[r[1], int(r[2]) if r[2] != 'm' else 'm'] = r[3]
    return D
# how many carry figures stand at the foot, from the eighteenth place upward (operation 1: from the sixteenth; operation 17: cut off in the facsimile, all calculated)
CARRIES = {1: 16, 2: 18, 3: 15, 4: 16, 5: 16, 6: 17, 7: 13, 8: 16, 9: 16, 10: 16, 11: 16, 12: 16, 13: 18, 14: 16, 15: 17, 16: 18, 17: 18, 18: 19, 19: 16, 20: 14, 21: 12, 22: 12, 23: 12, 24: 12, 25: 12, 26: 12, 27: 10, 28: 11}
def checks(k, D, TL, T, U):
    """his check figures: digit sums less 59; of a divisor line he takes the figures that are written, down to the 20th place"""
    C = {}; d = R20[k - 1]; dv = {}
    for i, c in TL: dv[i] = sum(c.values()) % 59; C['Td%d' % i] = dv[i]
    for i, c, m in T: C['Tt%d' % i] = m
    for nm, c, m in U:
        if nm[0] == 'p': C['U' + nm] = m
    for j, (i, r, p) in enumerate(D):
        if p and j < NR[k]: C['Up%d' % i] = dv[i] * d[i - 1] % 59
    return C
def calculated(k):
    """name of the row -> ({column: figure}, check figure)"""
    U, D, TL, T = steps(k); R = {}; CH = checks(k, D, TL, T, U)
    for nm, c, m in U: R['U' + nm] = (c, m)
    for j, (i, r, p) in enumerate(D):
        g = 'U' if j < NR[k] else 'L'; R[g + 'r%d' % i] = (r, None)
        if j == NR[k]: R['Ur%d*' % i] = (RAW.get(k, r), None)
        if p: R[g + 'p%d' % i] = (p, None)
    for i, c in TL: R['Td%d' % i] = (c, None); R['Kd%d' % i] = (c, None)
    for i, c, m in T: R['Tt%d' % i] = (c, m)
    Q = triangle(k); S, C = addition(k, Q); sq = squares(k); M = radicand(k); sv = sum(v * P60(c) for c, v in S.items()); s = sum(v * P60(c) for c, v in sq.items())
    if k >= 21: top = max(c for c, v in S.items() if v); S = {c: v for c, v in S.items() if c <= top}
    for m in Q:
        if Q[m]: R['Qq%d' % m] = (Q[m], None)
    R['BS1'] = R['BS2'] = (S, None); R['Bsq'] = (sq, None); R['Brest'] = (row(M - 2 * sv - s, -19), None); m2 = row(M, -18, 2); m2[-19] = 0; R['BM2'] = (m2, None); lo = -16 if k == 1 else -18; R['Bcarry'] = ({c: C[c] for c in range(lo, lo + CARRIES[k])}, None)
    for nm, v in CH.items():
        if nm in R: R[nm] = (R[nm][0], v)
    return R
def numbers(k):
    n = 3 * 2 ** k; ds = [n // 60 ** p % 60 for p in range(5, -1, -1)]; ds = ds[next(i for i, x in enumerate(ds) if x):]; return n, ds
HE = ['ch.', 'r2', 'r1', '°'] + ['%d' % k for k in range(1, 21)] + ['']
HO = ['م', 'ع ب', 'ع ا', 'د'] + [ab(k) for k in range(1, 21)] + ['']
NAMES = ('The balance; raised twice; raised once; degrees; minutes; seconds; thirds; fourths; and so on to the eighteenth place', 'الميزان | المرفوع مرتين | المرفوع مرة | الدرجة | الدقيقة | الثانية | الثالثة | الرابعة | الخامسة | السادسة | السابعة | الثامنة | التاسعة | العاشرة | الحادية عشر | الثانية عشر | الثالثة عشر | الرابعة عشر | الخامسة عشر | السادسة عشر | السابعة عشر | الثامنة عشر')
class Tab:
    def __init__(s): s.E = []; s.O = []
    def rule(s): s.E.append('---'); s.O.append('---')
    def span(s, e, o): s.E.append({'span': e}); s.O.append({'span': o})
    def line(s, c, ar=ab):
        """c: {column: (figure, bracket or None) or figure or text}"""
        e, o = [], []
        for col in COLS:
            v = c.get(col, '')
            if v == '': e.append(''); o.append(''); continue
            if isinstance(v, tuple): e.append('%s [%s]' % v if v[1] is not None else str(v[0])); o.append('%s [%s]' % (ar(v[0]), ar(v[1])) if v[1] is not None else ar(v[0]))
            else: e.append(str(v)); o.append(ar(v) if isinstance(v, int) else v)
        s.E.append(e); s.O.append(o)
WID = [{'w': 0.04, 'a': 'c'}] * 25
def table(k, lines, over, stats=None):
    R = calculated(k); d = R20[k - 1]; ov = over.get(k, {}); t = Tab(); n, ds = numbers(k)
    t.line({2 * (2 - i): d[i - 1] for i in range(1, 12)}); t.rule(); used = set(); part = 'top'; m = 0
    for L in lines:
        g = {x[0] for x in L}
        if part == 'top' and 'Q' in g:
            t.rule(); part = 'Q'
            if k <= 2: t.span('Its test by obtaining its square', 'امتحانه بتحصيل مربعه')
        if part == 'Q' and 'BS1' in L: t.rule(); part = 'S'
        if 'BM2' in L: t.rule()
        c = {}
        for nm in L:
            if nm == 'text28': continue
            cs, chk = R[nm]; used.add(nm); cs = dict(cs); right = RIGHT.get((k, nm[1:]), {}) if nm[1] == 'p' else {}   # his product is 7 units of the 20th place or more away from the right one
            if chk is not None: cs[3] = chk
            for (r2, col), z in ov.items():         # figures that stand where the calculation has none
                if r2 == nm and col not in cs and z.lstrip('=').isdigit(): cs[col] = None
            for col, v in cs.items():
                z = ov.get((nm, col))
                if z == '-': continue
                if z is None: x = v if right.get(col, v) == v else (v, right[col])
                elif z == '?': x = v
                elif z.startswith('='): x = int(z[1:])
                else: x = (int(z), v if v is not None else None)
                assert col not in c, (k, L, nm, col); c[col] = x
        if part == 'top' and m < 9: c['m'] = d[11 + m]; m += 1
        if 'Bcarry' in L: t.line(c, ar=lambda v: str(v).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')))
        else: t.line(c)
        if k == 28 and 'BM2' in L:
            t.span('We took that square from the square of the diameter; there remained the square of the side, thus:', 'نقصنا ذلك المربع عن مربع القطر بقي مربع الضلع هكذا')
            q = 14400 - radicand(28); t.line(dict(zip(range(2, -18, -1), digs(q, 2, -17))))
    T = {'title_en': '[Operation] %d; [sides] %s' % (k, ','.join('%02d' % x if i else str(x) for i, x in enumerate(ds))), 'title_or': '%s | %s' % (ab(k), ' '.join(ab(x) for x in ds)), 'cols': WID, 'head_en': HE, 'head_or': HO, 'rows_en': t.E, 'rows_or': t.O, 'small': True}
    if k == 1: T['note_en'] = 'Columns: ch., the balance; r2 and r1, raised twice and once; °, degrees; 1 to 20, the places of the fractions, 1 being the minutes. The first line is the root. Its last nine digits stand in the margin of the page, here in the last column. The figures at the foot are those carried in the addition above.'
    return T
def side():
    """p. 39: the same scheme for the square of the side, from the eighth place down; every cell read on the page"""
    d = [6, 4, 1, 14, 59, 36, 14, 33, 36, 19, 25]; M = val([36, 48, 31, 9, 56, 45, 28, 40, 21, 17], -8); C = [None] + list(range(-7, -21, -1)); L = []; add = lambda c: L.append(dict(c)); R = M; a = F(0); up = []; T = []
    for i in range(7):
        x = d[i] * P60(-4 - i); pr = (2 * a + x) * x; e = 2 * (-4 - i)
        r = row(R, e + 2) if i else row(M, -17)
        if i == 1: r = {-8: 0}
        up.append(r); up.append(row(pr, e)); R -= pr; T.append(row((2 * a + x) * P60(-4 - i), e)); a += x
    dv = 2 * a; TL = []
    for i in range(7, 11):
        x = d[i] * P60(-4 - i); up.append(row(R, -20)); pr = rnd(dv * x, -20); TL.append(row(rnd(dv * P60(-4 - i), -20), -20))
        if i < 10: up.append(row(pr, -20)); R -= pr
    e = d[:10]; Q = {m: {} for m in range(1, 10)}
    for m in Q:
        for i in range(10 - m):
            lo = -8 - 2 * i - m; v = e[i] * e[i + m]
            if lo + 1 >= -20: Q[m][lo + 1] = v // 60 + (1 if lo == -21 and v % 60 >= 30 else 0)
            if lo >= -20: Q[m][lo] = v % 60
    Q[3][-20] = 21                            # here he cuts 21;36, where he rounds the others; so his sum is 26 and his rest 52
    S = {}; carry = {}; c = 0
    for col in range(-20, -7): t = sum(q.get(col, 0) for q in Q.values()) + c; S[col] = t % 60; c = t // 60; carry[col + 1] = c
    S = {c: v for c, v in S.items() if c <= -9}; sq = {}
    for i in range(7): sq[-7 - 2 * i] = d[i] ** 2 // 60; sq[-8 - 2 * i] = d[i] ** 2 % 60
    s = sum(v * P60(c) for c, v in S.items()); q = sum(v * P60(c) for c, v in sq.items()); rest = row(M - 2 * s - q, -20)
    return dict(d=d, up=up, T=[TL[2], TL[1], TL[0]] + T[::-1], Q=[Q[m] for m in range(9, 0, -1)], S=S, sq=sq, rest=rest, carry={c: v for c, v in carry.items() if v}, M={**{-7: 0}, **row(M, -17), -18: 0, -19: 0, -20: 0})
def side_table():
    s = side(); d = s['d']; C = list(range(-7, -21, -1)); E, O = [], []
    def line(c, ar=ab): E.append([str(c[x]) if x in c else '' for x in C]); O.append([ar(c[x]) if x in c else '' for x in C])
    def rule(): E.append('---'); O.append('---')
    line({-8 - 2 * i: d[i] for i in range(7)}); E.append({'span': 'In the margin: 33, 36, 19, 25'}); O.append({'span': 'لج لو يط كه'}); rule()
    for r in s['up']: line(r)
    rule()
    for r in s['T']: line(r)
    rule()
    for r in s['Q']: line(r)
    rule(); line(s['S']); line(s['S']); line(s['sq']); line(s['rest']); rule(); line(s['M']); line(s['carry'], ar=lambda v: str(v).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')))
    return {'title_en': '', 'title_or': '', 'cols': [{'w': 0.07, 'a': 'c'}] * 14, 'head_en': ['7ths'] + ['%dths' % k for k in range(8, 21)], 'head_or': ['سابعة', 'ثامنة', 'تاسعة', 'عاشرة', 'حادية عشر', 'ثانية عشر', 'ثالثة عشر', 'رابعة عشر', 'خامسة عشر', 'سادسة عشر', 'سابعة عشر', 'ثامنة عشر', 'تاسعة عشر', 'عشرين'], 'rows_en': E, 'rows_or': O, 'small': True}
def tables():
    J = json.loads((H0 / 'root_lines.json').read_text(encoding='utf-8')) if (H0 / 'root_lines.json').exists() else {}; ov = cells(); D = {'op%02d' % int(k): table(int(k), L, ov) for k, L in J.items()}; D['side'] = side_table(); return D
if __name__ == '__main__':
    s = side(); [print(x) for x in s['up']]; [print('T', x) for x in s['T']]; [print('Q', x) for x in s['Q']]; print('S', s['S']); print('sq', s['sq']); print('rest', s['rest']); print('carry', s['carry'])
