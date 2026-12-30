# -*- coding: utf-8 -*-
"""places.py: the table of places (P1315 to P1365): longitudes and latitudes of print and manuscript; within a zone the places follow each other by longitude, and the latitudes stay within the zone.
Claude Opus 5.6 at effort max, 30 December 2026"""
import contextlib, csv, io, bisect, json
from run_formula import *
from star_cat import nums, cand
TX = json.load(open('final.json', encoding='utf-8'))
def zones():      # tables between two headings
    Z = []; head = ''
    for n in range(1310, 1367):
        if n not in U: head = TX.get(str(n)) if isinstance(TX.get(str(n)), str) else head; Z.append((head, [])); continue
        if not Z: Z.append((head, []))
        for k, p, l, c in cells(n): Z[-1][1].append((n, k, p, l, c))
    return [z for z in Z if z[1]]
T = lambda x: '%d;%d' % (x // 60, x % 60)
if __name__ == '__main__':
    tot = 0; D = {}
    for r in list(csv.reader(open('decided.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]: D[r[0], r[1], r[2]] = r
    for h, L in zones():
        print('##', (h or '')[:90], len(L), 'places P%04d to P%04d' % (L[0][0], L[-1][0])); tot += len(L); pts = []; X = []; Y = []
        for q, (n, k, p, l, c) in enumerate(L):
            X.append(nums(c, p, l, (1, 2), (60, 1))); Y.append(nums(c, p, l, (3, 4), (60, 1)))
            for x in X[-1]: pts.append((q, x))
        tails = []; idx = []; prev = {}
        P2 = sorted(set(pts), key=lambda t: (t[0], -t[1]))
        for a, (q, x) in enumerate(P2):
            k = bisect.bisect_right(tails, x); prev[a] = idx[k - 1] if k else None
            if k == len(tails): tails.append(x); idx.append(a)
            else: tails[k] = x; idx[k] = a
        a = idx[-1]; ch = {}
        while a is not None: ch[P2[a][0]] = P2[a][1]; a = prev[a]
        lats = sorted(y for z in Y for y in z); lo, hi = lats[int(len(lats) * .1)], lats[int(len(lats) * .9) - 1]
        for q, (n, k, p, l, c) in enumerate(L):
            two = len(X[q]) > 1 or len(Y[q]) > 1; out = q not in ch; latout = all(not lo - 240 <= y <= hi + 240 for y in Y[q])
            if out or latout or (len(X[q]) > 1 and list(X[q])[0] != ch.get(q)):
                pr = [ch[z] for z in range(q - 1, -1, -1) if z in ch][:1]; nx = [ch[z] for z in range(q + 1, len(L)) if z in ch][:1]
                print('   P%04d/%-2d %-38s lon %-18s chain %s to %s %s | lat %s %s' % (n, k, cl(c[0])[:38], ' '.join(T(x) + '(' + w + ')' for x, w in X[q].items()), T(pr[0]) if pr else '-', T(nx[0]) if nx else '-', '-> ' + T(ch[q]) if q in ch else 'OUT', ' '.join(T(y) + '(' + w + ')' for y, w in Y[q].items()), 'LAT?' if latout else ''))
    print(tot, 'places')
