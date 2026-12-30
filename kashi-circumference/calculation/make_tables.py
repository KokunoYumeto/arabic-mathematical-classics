# All tables of the Treatise on the Circumference as cells: tables_calculated.json. Every number is calculated here; `slip` marks the places where al-Kashi has another one.
# python -I -B -X utf8 make_tables.py        (the 28 root extractions and the side come from root_tables.py, when it is there)
import json, sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from roots import R20, val, digs, P60
OUT = H / 'tables_calculated.json'
def ab(n):
    if n == '' or n is None: return ''
    if n == 0: return '٠'
    if n >= 70: return {120: 'قك'}[n]
    return (' يكلمنس'[n // 10] if n >= 10 else '') + (' ابجدهوزحط'[n % 10] if n % 10 else '')
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
en = lambda n: '' if n == '' or n is None else str(n)
ind = lambda n: '' if n == '' or n is None else str(n).translate(AR)
def rnd(v, p): return F(int(v / P60(p) + F(1, 2))) * P60(p)
def sexsqrt(v, p1):                          # square root cut at place p1
    n = v / P60(2 * p1); return F(isqrt(n.numerator // n.denominator)) * P60(p1)
PEN = {2: 'raised twice', 1: 'raised once', 0: 'parts', -1: 'min.', -2: 'sec.', -3: '3rds'}; PEN.update({-k: '%dths' % k for k in range(4, 21)}); PEN.update({3: 'raised 3 times', 4: 'raised 4 times', 5: 'raised 5 times'})
PAR = {5: 'مرفوع خمس مرات', 4: 'مرفوع أربع مرات', 3: 'مرفوع ثلث مرات', 2: 'مرفوع مرتين', 1: 'مرفوع مرة', 0: 'أجزاء', -1: 'دقائق', -2: 'ثواني', -3: 'ثوالث', -4: 'روابع', -5: 'خوامس', -6: 'سوادس', -7: 'سوابع', -8: 'ثوامن', -9: 'تواسع', -10: 'عواشر', -11: 'حوادي عشر', -12: 'ثواني عشر', -13: 'ثوالث عشر', -14: 'روابع عشر', -15: 'خوامس عشر', -16: 'سوادس عشر', -17: 'سوابع عشر', -18: 'ثوامن عشر'}
D = {}
def table(name, cols, rows, te='', to='', he=None, ho=None, small=True, note=''):
    """rows: list of (English cells, original cells) | '---' | (span English, span original)"""
    RE, RO = [], []
    for r in rows:
        if r == '---': RE.append(r); RO.append(r)
        elif isinstance(r[0], str): RE.append({'span': r[0]}); RO.append({'span': r[1]})
        else:
            assert len(r[0]) <= len(cols) and len(r[1]) <= len(cols), (name, r); RE.append([str(x) for x in r[0]]); RO.append([str(x) for x in r[1]])
    s = sum(c[0] for c in cols); assert s <= 1.0001, (name, s)
    D[name] = {'title_en': te, 'title_or': to, 'cols': [{'w': round(c[0], 4), 'a': c[1]} for c in cols], 'head_en': he or [], 'head_or': ho or [], 'rows_en': RE, 'rows_or': RO}
    if note: D[name]['note_en'] = note
    if small: D[name]['small'] = True
both = lambda L: ([en(x) for x in L], [ab(x) for x in L])
def lab(le, lo, L, f=ab): return ([le] + [en(x) for x in L], [lo] + [f(x) for x in L])
def strip0(L):                               # leading empty places
    return L
# ---- section 3: doubling the sides, halving the arc
rows = []
for k in range(29):
    n = 3 * 2 ** k; ds = [n // 60 ** p % 60 for p in range(5, -1, -1)]; top = next(i for i, x in enumerate(ds) if x); ds = [''] * top + ds[top:]
    a = F(120, 2 ** k); L = digs(a, 0, -13); last = max(i for i, x in enumerate(L) if x); assert a == val(L, 0); c0 = L[0]
    L = [('' if i > last else x) for i, x in enumerate(L)]
    e, o = both(ds + L); rows.append(([str(k)] + e, [ab(k)] + o))
rows[0][0][7], rows[0][1][7] = '120', 'قك'
table('doubling', [(.05, 'r')] + [(.047, 'r')] * 6 + [(.0477, 'r')] * 14, rows, he=['No.'] + [PEN[p].replace('raised ', 'r. ').replace(' times', '').replace('twice', '2').replace('once', '1') for p in range(5, 0, -1)] + ['sides'] + ['parts', 'min', 'sec'] + ['%d' % k for k in range(3, 14)],
      ho=['العدد', 'ع ه', 'ع د', 'ع ج', 'ع ب', 'ع ا', 'أضلاع', 'أجزا', 'دقا', 'ثوا'] + [ab(k) for k in range(3, 14)],
      note='Columns: the number of the doubling; the number of the sides, raised five times (r. 5) down to units; the arc in parts, minutes, seconds, and the places 3 to 13.')
# ---- section 3: what each place is worth in the great circle (p. 7)
rows = [('One degree of it', '1,666 and 2/3 times the circumference of the Earth', 'درجة واحدة منه', 'ألفا وستمائة وستة وستين مثلا وثلثي مثل لمحيط الأرض'), ('and a minute of it', '27 and 3/4 times it, approximately', 'ودقيقة منه', 'سبعة وعشرين مثلا له وثلثة أرباع تقريبا'), ('and a second of it', '3,704 farsakhs, approximately, the circumference of the Earth being 8,000 farsakhs', 'وثانية منه', 'ثلثة آلاف وسبعمائة وأربعة فراسخ تقريبا على أن محيط الأرض ثمانية آلاف فرسخ'),
 ('and a third of it', '62 farsakhs, approximately', 'وثالثة منه', 'اثنين وستين فرسخا تقريبا'), ('and a fourth of it', 'a farsakh and a third of a tenth, approximately', 'ورابعة منه', 'فرسخا وثلث عشر تقريبا'), ('and a fifth of it', '206 cubits, approximately', 'وخامسة منه', 'مائتين وستة أذرع تقريبا'), ('and a sixth of it', '3 cubits and a third, approximately', 'وسادسة منه', 'ثلثة أذرع وثلثا تقريبا'),
 ('and a seventh of it', 'a finger breadth and a third of a finger breadth, which is 48 hairs', 'وسابعة منه', 'إصبعا وثلث إصبع وهو ثمان وأربعون شعرة'), ('and an eighth of it', 'four-fifths of the thickness of a hair from the mane of a pack-horse, or even less', 'وثامنة منه', 'أربعة أخماس غلظ شعرة من عرف البرذون بل أقل منها')]
assert abs(F(600000, 360) - (1666 + F(2, 3))) == 0 and round(8000 * F(600000, 360) / 3600) == 3704 and round(8000 * F(600000, 360) / 60 ** 3) == 62 and abs(F(8000 * 600000, 360) / 60 ** 4 - 1 - F(1, 30)) < F(1, 200) and round(F(8000 * 600000, 360) / 60 ** 5 * 12000) == 206
table('measures', [(.24, 'l'), (.7, 'l')], [([a, b], [c, d]) for a, b, c, d in rows], small=False)
# ---- section 6: side times number of sides (p. 40)
side = [6, 4, 1, 14, 59, 36, 14, 33, 36, 19, 25]; N = [1, 2, 8, 16, 12, 48]; n = val(N, 5); rows = []
head = lab('Multiplicand', 'المضروب', [''] + side + [''])
rows.append(head); rows.append((['', 'Multiplier'] + ['%dths' % k for k in range(4, 15)] + [''], ['', 'المضروب فيه', 'الرابعة', 'الخامسة', 'السادسة', 'السابعة', 'الثامنة', 'التاسعة', 'العاشرة', 'الحادية عشر', 'الثانية عشر', 'الثالثة عشر', 'الرابعة عشر', '']))
rows.append('---'); nm = [('raised 5 times', 'المرفوع خمس مرات'), ('raised 4 times', 'المرفوع أربع مرات'), ('raised 3 times', 'المرفوع ثلث مرات'), ('raised twice', 'المرفوع مرتين'), ('raised once', 'المرفوع مرة'), ('units', 'العدد')]
tot = F(0)
for i, m in enumerate(N):
    if i < 2:
        L = [''] * 12; dd = digs(m * val(side, 0), 1, -10)
        for j, x in enumerate(dd[1:]): L[j + i] = x
        assert dd[0] == 0; two = [L]
    else:                                    # each product of two figures: the odd ones in the upper line, the even ones in the lower
        two = [[''] * 12, [''] * 12]
        for j, x in enumerate(side):
            for c, v in ((j + i - 1, m * x // 60), (j + i, m * x % 60)):
                if c < 12: two[j % 2][c] = v
    for q, L in enumerate(two):
        e, o = both(L); rows.append(([nm[i][0] if q == 0 else '', en(m) if q == 0 else ''] + e, [nm[i][1] if q == 0 else '', ab(m) if q == 0 else ''] + o))
        tot += sum(v * P60(1 - c) for c, v in enumerate(L) if v != '')
    rows.append('---')
P = digs(rnd(val(side, -4) * n, -9), 1, -9); assert P == [6, 16, 59, 28, 1, 34, 51, 46, 14, 49, 46]; assert abs(tot - val(P, 1)) < P60(-9) * 1, float((tot - val(P, 1)) / P60(-9))
rows.append((['Product', ''] + [en(x) for x in P] + [''], ['حاصل الضرب', ''] + [ab(x) for x in P] + ['']))
rows.append((['', ''] + [PEN[p] for p in range(1, -10, -1)] + [''], ['', ''] + ['المرفوع مرة', 'الأجزاء', 'الدقائق', 'الثواني', 'الثوالث', 'الروابع', 'الخوامس', 'السوادس', 'السوابع', 'الثوامن', 'التواسع'] + ['']))
table('product', [(.13, 'l'), (.09, 'r')] + [(.065, 'r')] * 12, rows)
half = digs(val(R20[27], 1) / 2, 0, -18); assert half == [59] * 9 + [55, 23, 56, 6, 15, 24, 18, 54, 57, 20]; exc = digs(60 - val(half, 0), -9, -18); assert exc == [4, 36, 3, 53, 44, 35, 41, 5, 2, 40]
ORD = ['الأجزاء', 'الدقيقة', 'الثانية', 'الثالثة', 'الرابعة', 'الخامسة', 'السادسة', 'السابعة', 'الثامنة', 'التاسعة', 'العاشرة', 'الحادية عشر', 'الثانية عشر', 'الثالثة عشر', 'الرابعة عشر', 'الخامسة عشر', 'السادسة عشر', 'السابعة عشر', 'الثامنة عشر']
table('halfroot', [(.0525, 'r')] * 19, [both(half), '---', ('to the excess of the radius over it, which is this:', 'إلى فضل نصف القطر عليه الذي هو هذا'), both([''] * 9 + exc)], he=['parts', 'min.', 'sec.', '3rds'] + ['%dths' % k for k in range(4, 19)], ho=ORD)
outer = digs(val(P, 1) + 29 * P60(-9), 1, -9); assert outer == [6, 16, 59, 28, 1, 34, 51, 46, 14, 50, 15]
x = val(P, 1) * val(exc, -9) / val(half, 0); assert 28.5 < float(x / P60(-9)) < 29
rng = range(1, -10, -1); table('outer', [(.088, 'r')] * 11, [both(outer)], he=[PEN[p] for p in rng], ho=['المرفوع مرة', 'أجزاء'] + [PAR[p] for p in range(-1, -10, -1)])
circ = digs((val(P, 1) + val(outer, 1)) / 2, 1, -8); assert circ == [6, 16, 59, 28, 1, 34, 51, 46, 14, 50]
table('circumference', [(.097, 'r')] * 10, [both(circ)], te='The measure of the circumference when the diameter is one hundred and twenty', to='مقدار المحيط على أن القطر مائة وعشرون', he=[PEN[p] for p in range(1, -9, -1)], ho=['المرفوع مرة', 'الأجزاء'] + [PAR[p] for p in range(-1, -9, -1)])
# ---- the multiples of 6;16,59,28,01,34,51,46,14,50
TAU = val(circ, 0); rows = []
for k in range(1, 61):
    L = digs(k * TAU, 1, -9); L = (['' if k < 9 else L[0]] if k < 10 else [L[0]]) + L[1:]; rows.append(lab(str(k), ab(k), L)); rows += ['---'] if k % 10 == 0 and k < 60 else []
table('multiples', [(.07, 'r')] + [(.084, 'r')] * 11, rows, he=['No.'] + [PEN[p] for p in rng], ho=['العدد'] + [PAR[p] for p in rng])
# ---- section 7: what is neglected
AM = [(20, -1), (32, -1), (6, -1), (15, 1), (28, -1), (15, -1), (22, 1), (6, -1), (24, -1), (18, 1), (4, -1), (12, 1), (5, -1), (16, -1), (17, -1), (9, 1), (16, 1), (8, 1), (3, -1), (17, -1), (14, -1), (27, 1), (3, 1), (1, 1), (18, 1), (15, 1), (10, 1), (26, 1)]
sg = {1: ('in excess', 'زائد'), -1: ('deficient', 'ناقص')}
rows = [([str(i), '19ths', str(a), sg[s][0]], [ab(i), 'تاسعة عشرة', ab(a), sg[s][1]]) for i, (a, s) in enumerate(AM, 1)]
rows += [(['square of the side', '18ths', '10', 'deficient'], ['مربع الضلع', 'ثامنة عشرة', 'ي', 'ناقص']), (['the side', '15ths', '52', 'deficient'], ['الضلع', 'خامسة عشرة', 'نب', 'ناقص']), (['the circumference', '10ths', '54', 'deficient'], ['المحيط', 'عاشرة', 'ند', 'ناقص'])]
table('neglected', [(.3, 'l'), (.2, 'l'), (.12, 'r'), (.2, 'l')], rows, he=['Operation', 'Place', 'Amount', ''], ho=['العمل', 'اسم المرتبة', 'مقدار الكسر', ''], small=False)
# ---- section 8: decimal multiples (p. 46). Digits stand from left to right on his page too, so the original gets them in reversed order.
T16 = 62831853071795865; assert abs(F(T16, 10 ** 16) - TAU) < F(1, 10 ** 16)
dg = lambda s: [c for c in s]
def dec(le, lo, s, first=True, extra=None):   # label and a string of digits (blank = empty cell)
    e = [c if c != ' ' else '' for c in s]; return ([le] if not isinstance(le, list) else le) + e, ([lo] if not isinstance(lo, list) else lo) + [ind(c) if c.isdigit() else c for c in e][::-1]
def rl(e, o): return e, o
wen = ['zero', 'six', 'two', 'eight', 'three', 'one', 'eight', 'five', 'three', 'zero', 'seven', 'one', 'seven', 'nine', 'five', 'eight', 'six', 'five']; war = ['صفر', 'ست', 'اثنان', 'ثمان', 'ثلث', 'واحد', 'ثمان', 'خمس', 'ثلث', 'صفر', 'سبع', 'واحد', 'سبع', 'تسع', 'خمس', 'ثمان', 'ست', 'خمس']
rows = [([''] + wen, [''] + war[::-1]), '---']
for k in range(1, 11): s = '%018d' % (k * T16); rows.append(dec(str(k), ind(k), s))
table('decimals', [(.0526, 'r')] * 19, rows, te='The multiples of the ratio of the circumference and the diameter', to='جدول تضاعيف نسبة المحيط والقطر', he=['No.', '10s', '1s'] + ['%d' % k for k in range(1, 17)], ho=['الأعداد'] + [ind(k) for k in range(16, 0, -1)] + ['آحاد', 'عشرات'],
      note='Columns: the number; tens and units of the whole number; the sixteen decimal places. The line of words repeats the digits of the first line, so that a copyist cannot mistake them.')
# ---- section 9: the example 650,844 1/8
r6 = [3, 0, 47, 24, 7, 30]; assert val(r6, 3) == F(5206753, 8)
table('example', [(.075, 'c')] * 6 + [(.04, 'c')] + [(.056, 'c')] * 9, [(['3', '0', '47', '24', '7', '30', ''] + dg('650844125'), ['ج', '٠', 'مز', 'كد', 'ز', 'ل', ''] + [ind(c) for c in '521448056'])],
      he=['raised 3 times', 'raised twice', 'raised once', 'cubits', 'min.', 'sec.', '', '100,000s', '10,000s', '1,000s', '100s', '10s', '1s', 'tenths', 'second', 'third'], ho=['مرفوع ثلث مرات', 'مرفوع مرتين', 'مرفوع مرة', 'الذراع', 'دقائق', 'ثواني', '', 'ثالث الأعشار', 'ثاني الأعشار', 'الأعشار', 'الآحاد', 'العشرات', 'المئات', 'الألوف', 'عشرات الألوف', 'مئات الألوف'],
      note='On the left the number in the letters of the sixties, on the right in Indian digits, whole number and fractions: 650,844.125.')
rows = []; names6 = [('raised 3 times', 'مرفوع ثلث مرات'), ('raised twice', 'مرفوع مرتين'), ('raised once', 'مرفوع مرة'), ('units, cubits or farsakhs', 'آحاد وهو الذراع أو الفرسخ'), ('minutes', 'دقائق'), ('seconds', 'ثواني')]; tot = F(0)
for i, x in enumerate(r6):
    v = rnd(x * TAU * P60(3 - i), -7); tot += v; L = digs(v, 4, -7); L = [''] * i + L[i:]
    if i == 0: L[11] = ''
    if x == 0: L = ['', 0, 0] + [''] * 7 + [0, 0]
    e, o = both(L); rows.append(([names6[i][0], en(x)] + e, [names6[i][1], ab(x)] + o))
S6 = digs(tot, 4, -7); assert S6 == [0, 18, 55, 56, 14, 14, 36, 28, 15, 26, 17, 35]
rows += ['---', (['The result, which is the circumference', ''] + [en(x) for x in S6], ['الحاصل وهو المحيط', ''] + [ab(x) for x in S6])]; rg = range(4, -8, -1)
rows += [(['', ''] + [PEN[p] for p in rg], ['', ''] + [PAR[p] if p else 'الذراع أو الفرسخ' for p in rg])]
table('example_sixties', [(.2, 'l'), (.05, 'r')] + [(.0625, 'r')] * 12, rows, te='The operation in the letters of the sixties', to='العمل برقوم الجمل')
nm10 = [('100,000s', 'مئات الألوف'), ('10,000s', 'عشرات الألوف'), ('1,000s', 'الألوف'), ('100s', 'المئات'), ('10s', 'العشرات'), ('1s', 'الآحاد'), ('tenths', 'الأعشار'), ('second tenths', 'ثاني الأعشار'), ('third tenths', 'ثالث الأعشار')]; dr = [6, 5, 0, 8, 4, 4, 1, 2, 5]
rows = []; tot = 0
for i, x in enumerate(dr):                   # first way: 7 whole places and 11 decimals
    e = 5 - i; v = F(x * T16, 10 ** 16) * F(10) ** e; u = -int(-(v * 10 ** 11 - F(1, 2)) // 1); tot += u; s = '%018d' % u; lz = i      # an exact half is dropped; s = ' ' * lz + s[lz:]
    if x == 0: s = '  00' + ' ' * 13 + '0'
    if x and i == 8: s = ' ' * 8 + s[8:]
    a, b = dec([nm10[i][0], str(x)], [nm10[i][1], ind(x)], s); rows.append((a, b))
s = '%018d' % tot; assert s == '408937424346415419', s
a, b = dec(['The result, which is the circumference', ''], ['الحاصل وهو المحيط', ''], s); rows += ['---', (a, b)]
hw = ['', '', '10⁶', '10⁵', '10⁴', '10³', '100', '10', '1'] + ['%d' % k for k in range(1, 12)]
table('example_decimal1', [(.21, 'l'), (.04, 'r')] + [(.0416, 'r')] * 18, rows, he=[x.replace('10⁶', r'\(10^6\)').replace('10⁵', r'\(10^5\)').replace('10⁴', r'\(10^4\)').replace('10³', r'\(10^3\)') for x in hw], ho=['', ''] + [ind(k) for k in range(11, 0, -1)] + ['آحاد', 'عشر', 'مئات', 'ألوف', 'ع أ', 'م أ', 'أ أ'],
      note='Columns: the seven places of the whole number, then the decimal places 1 to 11.')
rows = []; tot = 0
for i, x in reversed(list(enumerate(dr))):   # second way: 7 whole places and 19 decimals, nothing rounded
    e = 5 - i; u = int(F(x * T16, 10 ** 16) * F(10) ** (e + 19)); assert u == F(x * T16, 10 ** 16) * F(10) ** (e + 19); tot += u; s = '%026d' % u; end = 7 + 16 - e; lz = i if i < 8 else 8
    s = ' ' * lz + s[lz:end] + ' ' * (26 - end); assert not s[end:].strip()
    if i == 7: s = ' ' * 7 + s[7:]
    if x == 0: s = '  000' + ' ' * 12 + '000' + ' ' * 6
    a, b = dec([nm10[i][0], str(x)], [nm10[i][1], ind(x)], s); rows.append((a, b))
s = '%026d' % tot; assert s == '40893742434641541934543125', s
a, b = dec(['The result, which is the circumference', ''], ['الحاصل وهو المحيط', ''], s); rows += ['---', (a, b)]
table('example_decimal2', [(.16, 'l'), (.036, 'r')] + [(.0309, 'r')] * 26, rows, he=['', '', r'\(10^6\)', r'\(10^5\)', r'\(10^4\)', r'\(10^3\)', '100', '10', '1'] + ['%d' % k for k in range(1, 20)], ho=['', ''] + [ind(k) for k in range(19, 0, -1)] + ['آ', 'ع', 'م', 'أ', 'ع أ', 'م أ', 'أ أ'],
      note='Columns: the seven places of the whole number, then the decimal places 1 to 19.')
rows = []
for x, e, s in ((1, 2, '062832'), (2, 1, ' 12566'), (7, 0, '  4398'), (5, -1, '   314')):
    v = F(x * T16, 10 ** 16) * F(10) ** e; assert int(v * 100 + F(1, 2)) == int(s) , (x, v, s); a, b = dec([{2: '100s', 1: '10s', 0: '1s', -1: 'tenths'}[e], str(x)], [{2: 'مئات', 1: 'عشرات', 0: 'آحاد', -1: 'أعشار'}[e], ind(x)], s); rows.append((a, b))
a, b = dec(['', ''], ['', ''], '080110'); assert 62832 + 12566 + 4398 + 314 == 80110; rows += ['---', (a, b)]
table('small_circle', [(.12, 'l'), (.08, 'r')] + [(.08, 'r')] * 6, rows, he=['', '', '1,000s', '100s', '10s', '1s', 'tenths', 'second'], ho=['', '', 'الكسور', '', 'الصحاح', '', '', ''], small=False)
# ---- section 9: the divisions (p. 51)
R = val(r6, 3); rows = []; L = [3, 0, 47, 24, 7, 30]; rows.append((['', '', 'The circumference'] + [en(x) for x in L], ['', '', 'المحيط'] + [ab(x) for x in L])); q = [28, 46, 25, 3, 35]; o6 = [('raised twice', 'مرفوع مرتين'), ('raised once', 'مرفوع مرة'), ('cubits', 'ذرعان'), ('minutes', 'دقائق'), ('seconds', 'ثواني')]
for i, x in enumerate(q):
    if i == 4: rows.append((['seconds', '35', 'what we sought, nearly'], ['ثواني', 'له', 'ما طلبناه تقريبا'])); break
    v = rnd(x * TAU * P60(2 - i), -2); R -= v; e = digs(v, 3, -2); z = [''] * max(i, 0) + e[i:]
    if i == 0: z = e
    if i == 3: z = ['', '', '', 0] + e[4:]
    rows.append(([o6[i][0], str(x), 'what we sought'] + [en(c) for c in z], [o6[i][1], ab(x), 'ما طلبناه'] + [ab(c) for c in z])); e = digs(R, 3, -2); z = [''] * (i + 1) + e[i + 1:]
    if i == 2: z = ['', '', '', 0] + e[4:]
    rows += ['---', (['', '', 'the rest'] + [en(c) for c in z], ['', '', 'الباقي'] + [ab(c) for c in z])]
assert digs(R, -1, -2) == [3, 39]
table('division_sixties', [(.15, 'l'), (.07, 'r'), (.2, 'l')] + [(.085, 'r')] * 6, rows, te='The operation in the reckoning of the sixties', to='العمل بحساب الجمل', he=['', 'Quotient', ''] + ['raised 3 times', 'raised twice', 'raised once', 'cubits', 'min.', 'sec.'], ho=['', 'سطر الخارج'])
R = 650844125; rows = [dec(['', '', 'The circumference'], ['', '', 'المحيط'], '0650844125')]; o10 = [('100,000s', 'مئات الألوف'), ('10,000s', 'عشراته'), ('1,000s', 'الألوف'), ('100s', 'المئات'), ('10s', 'العشرات'), ('1s', 'الآحاد'), ('tenths', 'الأعشار'), ('second tenths', 'ثاني الأعشار')]; q = [1, 0, 3, 5, 8, 5, 0, 6]
for i, x in enumerate(q):
    v = int(F(x * T16, 10 ** 16) * F(10) ** (8 - i) + F(1, 2)); s = '%010d' % v
    if i == 7: assert v == 377; s = ' ' * 7 + '3'; a, b = dec([o10[i][0], '6', 'what we sought, nearly'], [o10[i][1], '٦', 'ما طلبناه تقريبا'], s + '  '); a[-2:] = ['[7]', '[7]']; b[3:5] = ['[٧]', '[٧]']; rows.append((a, b)); break
    if x == 0: s = ('  ' if i == 1 else ' ' * 7) + ('00000000' if i == 1 else '000')
    else: s = ' ' * (0 if i == 0 else len(s) - len(s.lstrip('0'))) + (s if i == 0 else s.lstrip('0'))
    rows.append(dec([o10[i][0], str(x), 'what we sought'], [o10[i][1], ind(x), 'ما طلبناه'], s)); R -= v; s = str(R).rjust(10); rows += ['---', dec(['', '', 'the rest'], ['', '', 'الباقي'], s)]
assert R == 374
table('division_decimals', [(.16, 'l'), (.08, 'r'), (.2, 'l')] + [(.055, 'r')] * 10, rows, te='In Indian digits', to='بالرقوم الهندية', he=['', 'Quotient', '', '', '100,000s', '10,000s', '1,000s', '100s', '10s', '1s', '1', '2', '3'], ho=['', 'سطر الخارج'])
# ---- section 10
pop = digs(F(44, 7), 0, -9); assert pop == [6, 17, 8, 34, 17, 8, 34, 17, 8, 34]; dif = digs(val(pop, 0) - TAU, 0, -9); assert dif == [0, 0, 9, 6, 15, 33, 42, 30, 53, 44]
table('popular', [(.38, 'l')] + [(.062, 'r')] * 10, [lab('Ratio of the circumference to the radius in the well-known reckoning', 'نسبة المحيط إلى نصف القطر على ما هو المشهور', pop), lab('What resulted for us', 'ما حصل لنا', circ), '---', lab('The difference between the two', 'التفاوت بينهما', dif)])
rows = []; tot = 0
for x, e, l, o in ((7, 4, '10,000s', 'عشرات الألوف'), (7, 1, '10s', 'العشرات'), (3, 0, '1s', 'الآحاد'), (5, -1, 'tenths', 'الأعشار')):
    v = int(F(x * T16, 10 ** 16) * F(10) ** e * 100 + F(1, 2)); tot += v; rows.append(dec([str(x), l], [ind(x), o], str(v).rjust(8)))
assert tot == 44028478, tot
rows += ['---', dec(['', 'The result'], ['', 'الحاصل'], str(tot)), dec(['', 'What stands in the *Tuḥfa*'], ['', 'ما كان في التحفة'], '440462  '), '---', dec(['', 'The difference between the two'], ['', 'التفاوت بينهما'], str(44046200 - tot).rjust(8))]
table('fixed_stars', [(.06, 'r'), (.36, 'l')] + [(.065, 'r')] * 8, rows, small=False)
# ---- conclusion: the chord of a part and a half (p. 54)
q = 60; L1 = F(q * q + (q // 2) ** 2); cut = lambda v, p: val(digs(v, 3, p), 3); r2 = sexsqrt(L1, -8); a3 = r2 - 30; T = []
def ln(e, o, v, p1=-8): T.append((e, o, digs(v, 2, p1) + [''] * (-8 - p1 if p1 > -8 else 0)))
ln('Five times the square of a quarter of the diameter, that is, the sum of the squares of the radius and of its half', 'خمسة أمثال مربع ربع القطر أعني مجموع مربعي نصف القطر وربعه', L1)
ln('Its root, which is the sum of the side of the decagon and a quarter of the diameter, that is, HZ', 'جذره وهو مجموع ضلع المعشر وربع القطر أعني ه ز', r2)
ln('We took a quarter of the diameter from it; there remained the side of the decagon, that is, DZ', 'نقصنا عنه ربع القطر بقي ضلع المعشر أعني د ز', a3)
KA = [[1, 22, 55, 4, 39, 30, 20, 53, 5, 40, 0], [0, 1, 10, 32, 3, 13, 44, 21, 54, 54, 55], [0, 1, 37, 4, 55, 20, 29, 39, 6, 54, 20], [0, 1, 43, 55, 22, 58, 27, 57, 56, 0, 44], [1, 37, 4, 55, 20, 29, 39, 6, 54, 20, 0], [2, 2, 10, 7, 56, 1, 47, 58, 39, 33, 50], [0, 25, 5, 12, 35, 32, 8, 51, 45, 13, 50], [0, 0, 12, 32, 36, 17, 46, 4, 25, 52, 37], [0, 2, 37, 20, 14, 11, 20, 19, 37, 39, 52], [3, 57, 22, 39, 45, 48, 39, 40, 22, 20, 8], [0, 1, 59, 20, 33, 27, 31, 40, 36, 15, 34], [0, 1, 59, 50, 7, 57, 32, 27, 1, 7, 40], [0, 1, 59, 57, 31, 57, 51, 48, 7, 9, 7], [0, 1, 59, 59, 22, 59, 22, 14, 35, 8, 41], [0, 0, 2, 28, 2, 8, 11, 52, 50, 53, ''], [0, 0, 1, 34, 14, 42, 19, 1, 57, 12, '']]
TX = [('The sum of its square and the square of the radius, which is the square of the side of the pentagon', 'مجموع مربعه مع مربع نصف القطر وهو مربع ضلع المخمس'), ('Its root, which is the side of the pentagon, that is, BZ', 'جذره وهو ضلع المخمس أعني ب ز'), ('The line JZ, which is the chord of three tenths, that is, the chord of the supplement of a fifth of the circle to its half', 'فخط ج ز وهو وتر ثلثة الأعشار أعني وتر تمام خمس الدائرة إلى نصفها'), ('The chord of a third of the circle, that is, the supplement of the sixth, which came before in the fourth section', 'ووتر ثلث الدائرة أعني تمام السدس الذي سبق في الفصل الرابع'), ('The product of the chord of the sixth and the chord of the supplement of the fifth', 'مسطح وتر السدس في وتر تمام الخمس'), ('The product of the chord of the fifth and the chord of the supplement of the sixth', 'مسطح وتر الخمس في وتر تمام السدس'), ('The difference between the two', 'التفاضل بينهما'), ('We divided it by the diameter; there came out the chord of a third of a tenth of the circle, that is, the chord of twelve parts', 'قسمناه على القطر خرج وتر ثلث عشر الدائرة أعني وتر اثني عشر جزءا'), ('Its square', 'مربعه'), ('We took it from the square of the diameter; there remained the square of the chord of 168 parts', 'نقصناه عن مربع القطر بقي مربع وتر قسح جزءا'), ('Its root', 'جذره'), ('Then we added to that root the measure of the diameter, raised it by one place, and took its root; the chord of 174 resulted', 'ثم زدنا على ذلك الجذر مقدار القطر ورفعناه بمرتبة وأخذنا جذره حصل وتر قعد'), ('We added the diameter to this root, raised it by one place, and took its root; the chord of 177 resulted', 'زدنا القطر على هذا الجذر ورفعناه بمرتبة وأخذنا جذره حصل وتر قعز'), ('In the same way we obtained the chord of 178;30', 'وبمثله حصلنا وتر قعح ل'), ('We took its square, that is, the raised sum of the diameter and the chord of 177 that came before, from the square of the diameter; there remained the square of the chord of a part and a half', 'نقصنا مربعه أعني المرفوع لمجموع القطر ووتر قعز الذي سبق عن مربع القطر بقي مربع وتر جزء ونصف'), ('Its root, which is the chord of a part and a half', 'جذره وهو وتر جزء ونصف')]
for (e, o), v in zip(TX, KA): T.append((e, o, v))
V = [val([x or 0 for x in t[2]], 2) for t in T]; u = P60(-8); near = lambda a, b, k=2: abs(a - b) <= k * u
assert T[1][2] == [0, 1, 7, 4, 55, 20, 29, 39, 6, 54, 20] and T[2][2][2] == 37
ck = [near(V[3], V[2] ** 2 + 3600, 60), near(V[4] ** 2, V[3], 250), V[5] == V[2] + 60, near(V[6], val(R20[0], 1)), V[7] == V[5] * 60, near(V[8], V[4] * V[6], 130), V[9] == V[8] - V[7], near(V[10], V[9] / 120), near(V[11], V[10] ** 2, 30), V[12] == 14400 - V[11], near(V[13] ** 2, V[12], 250), near(V[14] ** 2, 60 * (V[13] + 120), 250), near(V[15] ** 2, 60 * (V[14] + 120), 250), near(V[16] ** 2, 60 * (V[15] + 120), 250), near(V[17], 14400 - 60 * (V[15] + 120), 60), near(V[18] ** 2, V[17], 250)]
assert all(ck), ck
rows = [([e] + [en(x) for x in v], [o] + [ab(x) for x in v]) for e, o, v in T]; rh = [PEN[p] for p in range(2, -9, -1)]; ra = [PAR[p] for p in range(2, -9, -1)]
table('chord_1_30', [(.41, 'l')] + [(.0535, 'r')] * 11, rows, he=['Explanation of the operation'] + rh, ho=['شرح العمل'] + ra)
# ---- the test of the chord of half a part (p. 55)
A = [[0, 0, 0, 31, 24, 55, 54, 55, '', ''], [0, 0, 0, 16, 26, 56, 8, 20, 52, 31], [3, 59, 59, 43, 33, 3, 51, 39, 7, 29], [0, 1, 59, 59, 55, 53, 15, 53, 41, 11], [3, 59, 59, 27, 6, 7, 43, 18, 14, 58], [0, 1, 59, 59, 43, 33, 3, 51, 39, 7], [3, 59, 58, 54, 12, 19, 57, 10, 29, 59], [0, 0, 1, 5, 47, 40, 2, 49, 30, 1], [0, 0, 1, 2, 49, 49, 40, 38, 42, 4], [0, 0, 0, 32, 53, 51, 9, 3, 13, 51], [3, 59, 59, 18, 52, 40, 38, 19, 7, 39], [3, 59, 58, 45, 58, 49, 29, 15, 53, 48], [0, 1, 59, 59, 22, 59, 24, 44, 37, 57], [3, 59, 57, 31, 58, 1, 48, 15, 17, 18], [0, 0, 2, 28, 1, 58, 11, 44, 42, 42], [0, 0, 1, 34, 14, 39, 7, 59, 49, 35]]
K = [[0, 0, 0, 31, 24, 56, 58, 35, 58, 41, 17], [0, 0, 0, 16, 26, 57, 15, 2, 9, 46, ''], [3, 59, 59, 43, 33, 2, 44, 57, 50, 14, ''], [0, 1, 59, 59, 55, 53, 15, 37, 0, 47, 26], [3, 59, 59, 27, 6, 5, 29, 55, 40, 28, ''], [0, 1, 59, 59, 43, 33, 2, 44, 57, 50, 14], [3, 59, 58, 54, 12, 15, 30, 25, 59, 27, ''], [0, 0, 1, 5, 47, 44, 29, 34, 0, 33, ''], [0, 0, 1, 2, 49, 51, 48, 0, 25, 27, 15], [0, 0, 0, 32, 53, 53, 22, 25, 38, 44, 35], [3, 59, 59, 18, 52, 37, 51, 35, 56, 7, 31], [3, 59, 58, 45, 58, 44, 29, 10, 17, 22, 56], [0, 1, 59, 59, 22, 59, 22, 14, 35, 8, 41], [3, 59, 57, 31, 57, 51, 48, 7, 9, 7, ''], [0, 0, 2, 28, 2, 8, 11, 52, 50, 53, ''], [0, 0, 1, 34, 14, 42, 19, 1, 57, 12, '']]
TX = [('When the chord of an arc is', 'إذا كان وتر قوس'), ('its square is', 'يكون مربعه'), ('We took it from the square of the diameter; there remained the square of the chord of its supplement', 'نقصناه عن مربع القطر بقي مربع وتر تمامها'), ('The chord of its supplement', 'وتر تمامها'), ('We took the square of the chord of that arc from the square of the chord of its supplement; there remained the product of the diameter and the chord of the supplement of twice that arc', 'نقصنا مربع وتر تلك القوس عن مربع وتر تمامها بقي مسطح القطر في وتر تمام ضعف تلك القوس'), ('We divided it by the diameter; there came out the chord of the supplement of twice that arc', 'قسمناه على القطر خرج وتر تمام ضعف تلك القوس'), ('Its square', 'مربعه'), ('We took it from the square of the diameter; there remained the square of the chord of twice that arc', 'نقصناه عن مربع القطر بقي مربع وتر ضعف تلك القوس'), ('We took its root; the chord of twice that arc resulted', 'أخذنا جذره حصل وتر ضعف تلك القوس'), ('The product of the chord of that arc and the chord of twice it', 'مسطح وتر تلك القوس في وتر ضعفها'), ('The product of the chord of the supplement of the one and that of the supplement of the other', 'مسطح وتر تمام أحدهما في تمام الآخر'), ('The difference between the two', 'التفاضل بينهما'), ('We divided it by the diameter; there came out the chord of the supplement of three times that arc', 'قسمناه على القطر خرج وتر تمام ثلثة أمثال تلك القوس'), ('Its square', 'مربعه'), ('We took it from the square of the diameter; there remained the square of the chord of three times that arc', 'نقصناه عن مربع القطر بقي مربع وتر ثلثة أمثال تلك القوس'), ('So the chord of three times that arc is', 'فيكون وتر ثلثة أمثال تلك القوس')]
def chain(X, p):                             # every line follows from the lines before
    W = [val([x or 0 for x in l], 2) for l in X]; u = P60(p); r = lambda a, b, k: abs(a - b) <= k * u; g = 14400
    return [r(W[1], W[0] ** 2, 3), r(W[2], g - W[1], 0), r(W[3] ** 2, W[2], 250), r(W[4], W[2] - W[1], 0), r(W[5], W[4] / 120, 1), r(W[6], W[5] ** 2, 130), r(W[7], g - W[6], 0), r(W[8] ** 2, W[7], 200), r(W[9], W[0] * W[8], 3), r(W[10], W[3] * W[5], 250), r(W[11], W[10] - W[9], 0), r(W[12], W[11] / 120, 1), r(W[13], W[12] ** 2, 130), r(W[14], g - W[13], 0), r(W[15] ** 2, W[14], 200)]
CA, CK = chain(A, -7), chain(K, -8)
if __name__ == '__main__': print('test of half a part: lines that do not follow within the last place:', [i + 2 for i, x in enumerate(CA) if not x], [i + 2 for i, x in enumerate(CK) if not x])
nar = [('first operation, testing what Abū al-Wafāʾ reckoned as the chord of half a part', 'العمل الأول في امتحان ما حسبه أبو الوفاء أنه وتر لنصف جزء', A, 'test_half_1', 10, -7), ('second operation, testing what we said is the chord of half a part', 'العمل الثاني في امتحان ما ذكرنا أنه وتر نصف جزء', K, 'test_half_2', 11, -8)]
for e, o, X, name, n, p in nar:
    table(name, [(.41, 'l')] + [(.0585 if n == 10 else .0535, 'r')] * n, [([a] + [en(x) for x in v], [b] + [ab(x) for x in v]) for (a, b), v in zip(TX, X)], te=e[0].upper() + e[1:], to=o, he=['Explanation of the operation'] + rh[:n], ho=['شرح العمل'] + ra[:n])
# ---- the test of the chord of two parts (p. 56)
Q = [[3, 59, 58, 54, 12, 15, 30, 25, 59, 27, ''], [0, 1, 59, 58, 54, 12, 15, 30, 25, 59, 27], [3, 59, 55, 36, 50, 14, 10, 48, 21, 7, 51], [0, 0, 4, 23, 9, 45, 49, 11, 38, 52, 9], [0, 0, 2, 5, 39, 26, 22, 29, 28, 32, 25]]; W = [val([x or 0 for x in l], 2) for l in Q]
ck = [Q[0] == K[6], W[1] == W[0] / 60 - 120, abs(W[2] - W[1] ** 2) <= 130 * u, W[3] == 14400 - W[2], abs(W[4] ** 2 - W[3]) <= 260 * u]; assert all(ck), ck
TX = [('What stands in the seventh line of the second operation is the square of the chord of the supplement of one part, namely', 'فيكون الموضوع في السطر السابع من العمل الثاني هو مربع وتر تمام جزء واحد وهو'), ('When we take the diameter from it, lowered by one place, there remains the chord of the supplement of the two parts', 'فإذا نقصنا القطر عن منحطه بمرتبة يبقى وتر تمام الجزئين'), ('Then its square is', 'فيكون مربعه'), ('When we take it from the square of the diameter, there remains the square of the chord of the two parts', 'فإذا نقصناه عن مربع القطر يبقى مربع وتر الجزئين'), ('Then its root, which is the chord of the two parts more correctly, is thus', 'فيكون جذره وهو وتر الجزئين على الأصح هكذا')]
table('test_two', [(.41, 'l')] + [(.0535, 'r')] * 11, [([a] + [en(x) for x in v], [b] + [ab(x) for x in v]) for (a, b), v in zip(TX, Q)], he=[''] + rh, ho=[''] + ra)
def slip(name, r, c, right):                   # his figure stays, the right one stands beside it in brackets
    D[name]['rows_en'][r][c] += ' [%d]' % right; D[name]['rows_or'][r][c] += ' [%s]' % ab(right)
slip('neglected', 15, 2, 23); slip('neglected', 16, 2, 20); slip('test_half_1', 3, 10, 7); slip('test_half_2', 9, 11, 43); slip('test_half_2', 10, 11, 45); slip('test_two', 2, 11, 0)
# ---- ours: the 28 roots side by side
rows = []
for k in range(1, 29):
    n = 3 * 2 ** k; ds = [n // 60 ** p % 60 for p in range(5, -1, -1)]; ds = ds[next(i for i, x in enumerate(ds) if x):]; R = R20[k - 1]
    rows.append(([str(k), ','.join('%02d' % x if i else str(x) for i, x in enumerate(ds)), '{:,}'.format(n), '%d,%02d;%s' % (R[0], R[1], ','.join('%02d' % x for x in R[2:]))], [ab(k), ' '.join(ab(x) for x in ds), str(n).translate(AR), ' '.join(ab(x) for x in R)]))
table('roots', [(.05, 'r'), (.15, 'r'), (.13, 'r'), (.66, 'l')], rows, te='[The 28 roots side by side]', to='[جذور الأعمال]', he=['No.', 'sides, in sixties', 'sides', 'root'], ho=['العمل', 'عدد الأضلاع', 'عدد الأضلاع', 'الجذر'], note='This table is ours. It gathers the roots of the tables before it: each is the chord of the supplement of one side of the polygon, in twenty places from the sixties down to the eighteenth place of the fractions.')
def write():
    try:
        import root_tables; D.update(root_tables.tables())
    except ImportError: pass
    for x in D.values():                        # every row has a cell for each column
        for q in ('rows_en', 'rows_or'): x[q] = [r + [''] * (len(x['cols']) - len(r)) if isinstance(r, list) else r for r in x[q]]
        for q in ('head_en', 'head_or'):
            if x[q]: x[q] = x[q] + [''] * (len(x['cols']) - len(x[q]))
    OUT.write_text(json.dumps(D, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n'); print(len(D), 'tables', list(D))
if __name__ == '__main__': write()
