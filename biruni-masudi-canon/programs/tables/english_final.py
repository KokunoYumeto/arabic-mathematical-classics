# -*- coding: utf-8 -*-
"""english_final.py: every table with its final Arabic and its English, entry by entry -> final_tables_en.json; lists the word cells that still have no English.      Claude Opus 5.6 at effort max, 30 December 2026"""
import json, re, collections; from pathlib import Path
from english import EN, keys, seen, load, H, FT, NOTES
from english_fix import F, W
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import tab
bare = lambda s: re.sub(r'\s+', ' ', re.sub('[أإآٱ]', 'ا', re.sub('[\u064b-\u0652\u0640]', '', s)).replace('ى', 'ي').replace('ة', 'ه').replace('،', '').replace('ئ', 'ي').replace('ؤ', 'و')).strip()
old = load(False); new = load(); OUT = {}; miss = []; BY = collections.defaultdict(collections.Counter)      # Arabic cell -> its English
for k, cs in keys.items():
    n, i = int(k[1:5]), int(k[6:]); r = old[n]['rows'][i - 1]
    if len(cs) == len(EN[k]):
        for c, e in zip(cs, EN[k]): BY[bare(r[c])][e] += 1
for x, k in seen.items():
    if k[0] == 'H' and len(EN[k]) == 1: BY[bare(x)][EN[k][0]] += 1
MAGN = {'مظلم': 'dim', 'سحابى': 'nebulous', 'سحابية': 'nebulous', 'لم نجده': 'not found', 'مضى': 'bright', 'خفى': 'faint'}
def pair(n, c, ar):      # two numbers in one cell
    if 2105 <= n <= 2220 and c in (10, 11):      # magnitudes; kaf the brighter end of the class, sad the fainter
        if ar in MAGN: return MAGN[ar]
        q = re.sub(r'[ .]', '', ar); m = re.fullmatch(r'([ابجدهو])([كص]?)', q)
        if m: return str(tab.num(m[1])) + {'': '', 'ك': ' >', 'ص': ' <'}[m[2]]
    m = re.fullmatch(r'(\S+) ?[–-] ?(\S+)', ar)
    if m and tab.num(m[1]) is not None and tab.num(m[2]) is not None: return '%d–%d' % (tab.num(m[1]), tab.num(m[2]))
    q = ar.split()
    if len(q) == 2 and q[1] == 'ع' and n in range(505, 520): return '%d, leap' % tab.num(q[0])
    if len(q) == 2 and all(tab.num(x) is not None for x in q): return ('%dy %dm' if 447 <= n <= 479 else '%d %d') % tuple(tab.num(x) for x in q)
    return None
WB = {bare(z): e for z, e in W.items()}
WB.update({bare(z): e for z, e in {'عدد سنى المحزور': 'Number of years in the maḥzor', 'ايام المحزور الصغرى مرفوعه بستين': 'Days in the small maḥzor, raised by sixties', 'عدد المحازير العظام المحلولة': 'Number of large maḥzors unfolded', 'وخارج السمكتين': 'Outside Pisces', 'وخارج الكلب الاكبر': 'Outside Canis Major', 'وخارج الشجاع': 'Outside Hydra'}.items()})      # heads whose Arabic was mended after the English was made
TITLE = {'صورة الدب الأصغر': 'The Little Bear (Ursa Minor)', 'خارج الدب الأصغر': 'Outside the Little Bear', 'صورة الدب الأكبر': 'The Great Bear (Ursa Major)', 'وخارج الدب الاكبر': 'Outside the Great Bear', 'صورة التنين': 'The Dragon (Draco)', 'صورة قيقاوس': 'Cepheus', 'خارج الملتهب': 'Outside the Flaming One (Cepheus)',
 'صورة الصايح وهو العوا': 'The Shouter, also called al-ʿAwwāʾ (Boötes)', 'خارج العوا': 'Outside al-ʿAwwāʾ', 'صورة الفكة': 'Al-Fakka, the Broken Ring (Corona Borealis)', 'صورة الجاثى': 'The Kneeler (Hercules)', 'خارج الجاثى': 'Outside the Kneeler', 'صورة لوراس وهو الصنج': 'Lūrās, also called the Harp (Lyra)', 'صورة الطائر وهو الدجاجة': 'The Bird, also called the Hen (Cygnus)', 'خارج الدجاجة': 'Outside the Hen',
 'صورة ذات الكرسى': 'The Lady of the Chair (Cassiopeia)', 'صورة برسوس وهو حامل رأس الغول': 'Perseus, also called the Bearer of the Ghoul’s Head', 'خارج حامل رأس الغول': 'Outside the Bearer of the Ghoul’s Head', 'صورة ممسك العنان': 'The Holder of the Reins (Auriga)', 'صورة الحوا ممسك الحية': 'The Snake Charmer, holding the Snake (Ophiuchus)', 'خارج الحوا': 'Outside the Snake Charmer', 'صورة حية الحوا': 'The Snake Charmer’s Snake (Serpens)',
 'صورة السهم وهو النول': 'The Arrow, also called the Dart (Sagitta)', 'صورة العقاب': 'The Eagle (Aquila)', 'خارج العقاب': 'Outside the Eagle', 'صورة الدلفين': 'The Dolphin (Delphinus)', 'صورة قطعة الفرس': 'The Forepart of the Horse (Equuleus)', 'صورة الفرس المجنح': 'The Winged Horse (Pegasus)', 'صورة اندروميدا': 'Andromeda', 'صورة المثلث': 'The Triangle (Triangulum)',
 'صورة الكبش وهو الحمل': 'The Ram, also called the Lamb (Aries)', 'خارج الحمل': 'Outside the Lamb', 'صورة الثور': 'The Bull (Taurus)', 'خارج الثور': 'Outside the Bull', 'صورة التوأمين': 'The Twins (Gemini)', 'خارج التوأمين': 'Outside the Twins', 'صورة السرطان': 'The Crab (Cancer)', 'خارج السرطان': 'Outside the Crab', 'صورة الاسد': 'The Lion (Leo)', 'خارج الاسد': 'Outside the Lion', 'صورة العذرا': 'The Virgin (Virgo)', 'خارج العذرا': 'Outside the Virgin',
 'صورة الميزان': 'The Balance (Libra)', 'خارج الميزان': 'Outside the Balance', 'صورة العقرب': 'The Scorpion (Scorpio)', 'خارج العقرب': 'Outside the Scorpion', 'صورة الرامى وهو القوس': 'The Archer, also called the Bow (Sagittarius)', 'صورة الجدى': 'The Kid (Capricorn)', 'صورة ساكب الماء وهو الدلو': 'The Water-Pourer, also called the Bucket (Aquarius)', 'خارج ساكب الماء': 'Outside the Water-Pourer', 'صورة السمكتين': 'The Two Fishes (Pisces)', 'وخارج السمكتين': 'Outside the Two Fishes',
 'صورة قيطس سبع البحر': 'Cetus, the Sea Beast', 'صورة الجبار وهو الجوزا': 'The Giant, also called al-Jawzāʾ (Orion)', 'صورة النهر': 'The River (Eridanus)', 'صورة الارنب': 'The Hare (Lepus)', 'صورة الكلب الاكبر': 'The Greater Dog (Canis Major)', 'وخارج الكلب الاكبر': 'Outside the Greater Dog', 'صورة الكلب المتقدم': 'The Leading Dog (Canis Minor)', 'صورة السفينة': 'The Ship (Argo)', 'صورة الشجاع': 'The Serpent (Hydra)', 'وخارج الشجاع': 'Outside the Serpent',
 'صورة الباطية': 'The Bowl (Crater)', 'صورة الغراب': 'The Crow (Corvus)', 'صورة قنطورس': 'The Centaur (Centaurus)', 'صورة السبع': 'The Beast (Lupus)', 'صورة المجمرة': 'The Censer (Ara)', 'صورة الاكليل': 'The Crown (Corona Australis)', 'صورة الحوت': 'The Fish (Piscis Austrinus)',
 'تاريخ بختنصر بالسنة الناقصة': 'Nabonassar date, with the incomplete year', 'وسط المشترى': 'Mean place of Jupiter', 'وسط المريخ': 'Mean place of Mars', 'رجب': 'Rajab'}      # the figures of the stars have the names of the running text (P0272), with the modern name behind
WB.update({bare(z): e for z, e in TITLE.items()}); LAT = lambda n, x, e: 'Latitude' if n >= 1300 and bare(x) == bare('العرض') else e      # in the Easter tables the same word is the line across
HERE = {}
SIGN = {'ش': 'All', 'س': 'All', 'ع': 'Jacobite', 'م': 'Melkite', 'ط': 'Nestorian'}
def mark(n, c, ar):      # letters that are signs
    if (610 <= n <= 614 or n == 621) and c == 0: return SIGN.get(ar)
    if n == 603 and c in (1, 5) and ar == 'ع': return 'leap'
    if n in (391, 392) and c == 13: return {'ك': 'leap', 'م': 'plain'}.get(ar)
    return None
def word(n, i, c, ar):
    k = 'T%04d.%d' % (n, i)
    if (k, c) in F: return F[k, c]
    if ar in ('', '-', '"', '٠'): return {'"': '"'}.get(ar, '')
    if c > 0 and bare(ar) in {bare(z) for z in W} or bare(ar) in ('شمال', 'جنوب'): return next(e for z, e in W.items() if bare(z) == bare(ar))
    o = old[n]['rows'][i - 1][c] if i <= len(old[n]['rows']) and c < len(old[n]['rows'][i - 1]) else ''
    if k in keys and c in keys[k] and len(EN[k]) == len(keys[k]): return EN[k][keys[k].index(c)]
    for z in (ar, o):      # the same words higher up in the same table, or where they were translated first
        if (n, bare(z)) in HERE: return HERE[n, bare(z)]
        if z in seen and seen[z] in EN:
            e = EN[seen[z]]
            if len(e) == 1: return e[0]
            s = seen[z]; rr = old[int(s[1:5])]['rows'][int(s[6:]) - 1] if s[0] == 'T' else None
            if rr:
                for cc, ee in zip(keys.get(s, []), e):
                    if bare(rr[cc]) == bare(z): return ee
    for z in (ar, o):
        if bare(z) in BY: return BY[bare(z)].most_common(1)[0][0]
    v = tab.num(ar)
    return str(v) if v is not None else pair(n, c, ar)
def figure(s):
    if bare(s) == bare('رجب'): return 'Rajab'      # the month, not 205
    s = s.strip()
    if s in ('', '-'): return ''
    if s == '"': return '"'
    v = tab.num(s); return str(v) if v is not None else None
for n, t in new.items():
    R = []
    for i, r in enumerate(t['rows'], 1):
        o = []
        for c, x in enumerate(r):
            e = pair(n, c, x) if 2105 <= n <= 2220 and c in (10, 11) else mark(n, c, x)
            if e is None: e = figure(x) if t['kinds'][c] == 'n' else word(n, i, c, x)
            if e is None: e = pair(n, c, x)
            if e is None: e = word(n, i, c, x) if t['kinds'][c] == 'n' else None
            if e is None: miss.append(('T%04d.%d' % (n, i), c, x)); e = '?'
            if e and e != '"' and t['kinds'][c] == 'w': HERE.setdefault((n, bare(x)), e)
            o.append(e)
        R.append(o)
    Hd = []
    for h in t['heads']:
        o = []
        for x in h: e = '' if x in ('', '-') else '"' if x == '"' else (WB[bare(x)] if bare(x) in WB else BY[bare(x)].most_common(1)[0][0] if bare(x) in BY else figure(x)); o.append('?' if e is None else LAT(n, x, e)); (miss.append(('H%04d' % n, 0, x)) if e is None else None)
        Hd.append(o)
    OUT['P%04d' % n] = dict(n=n, page=t['page'], m=t['m'], b=t['b'], title=t['title'], kinds=t['kinds'], heads=t['heads'], heads_en=Hd, inner=[[a, h, ['' if x in ('', '-') else '"' if x == '"' else LAT(n, x, (WB[bare(x)] if bare(x) in WB else BY[bare(x)].most_common(1)[0][0] if bare(x) in BY else figure(x) or '?')) for x in h]] for a, h in t['inner']], rows=t['rows'], rows_en=R, raw=t['raw'])
# inside the descriptions the figures have the names of their titles
SWAP = [('Ophiuchus’s left hand', 'the Snake Charmer’s left hand'), ('Between Ophiuchus’s hand and his left knee', 'Between the Snake Charmer’s left hand and his left knee'), ('at Orion’s foot', 'at the Giant’s foot'), ('touching Orion’s lower leg', 'touching the Giant’s lower leg'), ('3rd stars in Orion', '3rd stars in the Giant (Orion)'), ('on Scorpio’s brow', 'on the Scorpion’s brow'), ('most likely Delphinus', 'most likely the Dolphin (Delphinus)'), ('Taurus’s head', 'the Bull’s head'), ('Aquarius’s hip bone', 'the Water-Pourer’s hip bone')]
for _t in OUT.values():
    if 2105 <= _t['n'] <= 2256:
        for _r in _t['rows_en']:
            for _j, _x in enumerate(_r):
                for a_, b_ in SWAP: _r[_j] = _r[_j].replace(a_, b_)
# 31 December 2026: azman, the parts of the equator, are time-degrees
def _deg(ar, en): return {'Times': 'Time-degrees', 'Times of the hours': 'Time-degrees of the hours', 'Their share of the times': 'Their share of the time-degrees'}.get(en, en) if 'زمان' in str(ar) else en
for _t in OUT.values():
    _t['heads_en'] = [[_deg(a, e) for a, e in zip(ha, he)] + list(he[len(ha):]) for ha, he in zip(_t['heads'], _t['heads_en'])] + list(_t['heads_en'][len(_t['heads']):])
    _t['inner'] = [[x[0], x[1], [_deg(a, e) for a, e in zip(x[1], x[2])] + list(x[2][len(x[1]):])] for x in _t['inner']]
if __name__ == '__main__':
    json.dump(OUT, open(H / 'final_tables_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(OUT), 'tables,', sum(len(t['rows']) for t in OUT.values()), 'entries, cells without English', len(miss)); c = collections.Counter(m[0][:5] for m in miss); print(c.most_common(60)); print(miss[:80])
