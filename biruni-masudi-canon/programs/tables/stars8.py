# -*- coding: utf-8 -*-
"""stars8.py: writes the final numbers of the star catalogue (groups/stars.tsv, one line for each cell; groups/stars.remarks) and the comparison with Ptolemy (stars_with_ptolemy.tsv).      Claude Opus 5.6 at effort max, 30 December 2026"""
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from stars7 import *
FIN[436] = q_(3, 4, 20); SRT = sorted(FIN[i] for i in range(1, N + 1)); POS = {i: rng(FIN[i], i) for i in range(1, N + 1)}
RK0 = list(RK)      # the two places where the column of the ranks stands one row too high
for i in range(779, 796): RK[i] = RK0[i - 1]
for i in range(864, 868): RK[i] = RK0[i - 1]
RK[778] = []; RK[863] = []
# ranks: 1. readings that fit exactly; 2. readings up to three places off whose number nobody else has (his own order); 3. the free numbers
RF = {}; used = {}
for i in range(1, N + 1):
    for r in RK[i]:
        if POS[i][0] <= r <= POS[i][1] and r not in used: RF[i] = r; used[r] = i; break
own = 0
for i in range(1, N + 1):
    if i in RF: continue
    for r in RK[i]:
        if r not in used and r != SKIP and min(abs(r - POS[i][0]), abs(r - POS[i][1])) <= 3: RF[i] = r; used[r] = i; own += 1; break
left = [i for i in range(1, N + 1) if i not in RF]; free = [r for r in range(1, N + 2) if r not in used and r != SKIP]; far = []
for i in sorted(left, key=lambda i: (POS[i][1] - POS[i][0], i)):
    C = [r for r in free if POS[i][0] <= r <= POS[i][1]] or sorted(free, key=lambda r: min(abs(r - POS[i][0]), abs(r - POS[i][1])))[:1]; r = max(C, key=lambda r: (max((like(r, q) for q in RK[i]), default=0), -r)); RF[i] = r; free.remove(r)
    if not POS[i][0] <= r <= POS[i][1]: far.append((i, S(FIN[i]), RK[i], POS[i], r))
RF.update({779: 182, 391: 184, 176: 963, 174: 964, 635: 882, 160: 883})      # pairs in the order of their longitudes; the digits 8 and 9, 3 and 4 and 6 are alike
print('ranks read and exact', len(used) - own, '| read, his own order', own, '| filled', len(left), '| not in order', far, '| free', free)
LF = {}; how = {}
three_eight = lambda x, q: any(str(a) != str(b) for a, b in ((x // 60, q // 60), (x % 60, q % 60))) and all(a == b or (a // 10 == b // 10 and {a % 10, b % 10} == {3, 8}) or abs(a - b) == 40 and min(a, b) in range(10, 20) for a, b in ((x // 60, q // 60), (x % 60, q % 60)))
for i in range(1, N + 1):
    j = PAIR.get(i); rd = [x for x, w in B[i].items() if 'p' not in w] + [x for x, w in B[i].items() if 'p' in w]; q = LAT[j] if j else None
    if q in B[i]: LF[i] = q
    elif q is not None and rd and any(three_eight(x, q) for x in rd): LF[i] = q; how[i] = 'dots'
    elif q is not None and rd and vary(rd, (60, 1), q) and all(x // 60 != q // 60 for x in rd): LF[i] = q; how[i] = 'letter'
    else: LF[i] = rd[0]
MAG = {'': '', 'b': 'ك', 'f': 'ص'}; MN = {'1': 'ا', '2': 'ب', '3': 'ج', '4': 'د', '5': 'ه', '6': 'و', '7': 'مظلم', '9': 'سحابى'}
out = []; rem = []; cmp_ = ['number\ttable\trow\tconstellation (Ptolemy)\tlongitude\tlatitude\trank\tmagnitude\tPtolemy longitude + 13\tPtolemy latitude\tPtolemy magnitude\tprint\tmanuscript']
c = collections.Counter()
def put(i, col, val, isnum=True):
    n, k, p, l, cc = R[i - 1]; a = cl(cc[col - 1]); m = MS.get((p, l, col - 1)); m = cl(m) if m is not None else a; f = (lambda x: best.tab.num(x)) if isnum else (lambda x: x.replace(' ', '') if x else x); P, M = f(a), f(m); v = val if isnum else val.replace(' ', '')
    z = 'both' if P == M == v else 'manuscript' if M == v else 'print' if P == v else 'neither'; c[col, z] += 1
    out.append('\t'.join(('P%04d' % n, str(k), str(col), '1', str(val), '' if P is None else str(P), '' if M is None else str(M), z)))
for i in range(1, N + 1):
    n, k, p, l, cc = R[i - 1]; x = FIN[i]; y = LF[i]; j = PAIR.get(i); put(i, 2, RF[i])
    for col, v in ((5, x // 1800), (6, x % 1800 // 60), (7, x % 60), (8, y // 60), (9, y % 60)): put(i, col, v)
    rd = [z for _, z in cand(cc, p, l, 10)]; q = MN.get(P_[j]['magnitude'], '?') + MAG.get(P_[j]['qualifier'], '?') if j else None; mg = next((z for z in rd if q and z.replace(' ', '') == q), rd[0]); put(i, 11, mg, False)
    if x not in A[i]: rem.append(('P%04d' % n, str(k), str(k), '5', 'The copies have %s; the rank of the star, and Ptolemy with 13 degrees added, give %s.' % (' and '.join(S(z).replace(';', '\u00a0s ', 1) for z in A[i]), S(x).replace(';', '\u00a0s ', 1))))
    if i in how: rem.append(('P%04d' % n, str(k), str(k), '8', 'The copies have %s; Ptolemy has %s, %s.' % (' and '.join(T(z) for z in B[i]), T(LF[i]), 'the same letters with other dots' if how[i] == 'dots' else 'one letter of like shape')))
    f = lambda z: S(z).replace(';', 's ', 1); t = P_[j] if j else None
    cmp_.append('\t'.join((str(i), 'P%04d' % n, str(k), t['constellation'] + ' ' + t['index'] + t['outside'] if j else '', f(x), T(y), str(RF[i]), mg, f(LON[j]) if j else '', T(LAT[j]) if j else '', q or '', ' '.join(cl(z) for z in cc[4:9]), ' '.join(cl(MS.get((p, l, z), cc[z])) for z in range(4, 9)))))
rem += [('P2115', '6', '8', '6', 'In the constellation of the Shouter (Bootes) both copies have the degrees of the longitude one row too low, from star 93 to star 109; the minutes and the ranks are right.'), ('P2191', '1', '12', '2', 'In the constellation of the River both copies have the ranks one row too high, from star 779 to star 795.'), ('P2200', '5', '8', '2', 'Both copies have the ranks of the stars 863 to 866 one row too high.'),
        ('P2151', '12', '13', '5', 'These two stars are not in the Almagest. In the manuscript they are squeezed into one row with one number. Their ranks ask for longitudes between 15;10 and 15;15 of Taurus.'), ('P2107', '12', '12', '2', 'The rank read in both copies, 434, would ask for a longitude between 7;20 and 9;10 of Leo.')]
H_ = Path(__file__).with_name('groups'); (H_ / 'stars.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); (H_ / 'stars.remarks').write_text('\n'.join('\t'.join(r) for r in rem) + '\n', encoding='utf-8', newline='\n'); Path(__file__).with_name('stars_with_ptolemy.tsv').write_text('\n'.join(cmp_) + '\n', encoding='utf-8', newline='\n')
for col in (2, 5, 6, 7, 8, 9, 11): print('column', col, {z: c[col, z] for z in ('both', 'manuscript', 'print', 'neither')})
print('latitudes: Ptolemy', sum(1 for i in PAIR if LF[i] == LAT[PAIR[i]]), 'of', len(PAIR), '| corrected', len(how), {i: (T(LF[i]), ' '.join(T(z) for z in B[i]), h) for i, h in how.items()}); print('remarks', len(rem))
