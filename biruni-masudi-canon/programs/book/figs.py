# -*- coding: utf-8 -*-
"""The drawings in the book: which passage each belongs to, its number, its caption.      Claude Opus 5.6 at effort max, 30 December 2026"""
import collections, re; import data as D
G = D.J(D.B / 'fig/drawn.json'); W = lambda k, l: G[k][l]['box'][2] - G[k][l]['box'][0]; HT = lambda k, l: G[k][l]['box'][3] - G[k][l]['box'][1]
ORDER = sorted(G, key=lambda k: (G[k]['unit'], k)); NUM = {k: i for i, k in enumerate(ORDER, 1)}
# the passage and the paragraph where a construction begins, decided by reading (30 December 2026); all others: place()
AT = {k: v for v, K in {(587, 1): 'P0225.1', (684, 0): 'P0274.1', (691, 0): 'P0276.1', (695, 0): 'P0279.1', (717, 0): 'P0284.2', (738, 0): 'P0294.1', (746, 0): 'P0297.1', (776, 1): 'P0307.1', (817, 0): 'P0331.1', (829, 0): 'P0334.1', (833, 0): 'P0335.1', (872, 0): 'P0346.1',
 (875, 0): 'P0348.1', (882, 0): 'P0350.1', (903, 0): 'P0355.1', (907, 0): 'P0356.1', (910, 0): 'P0357.1', (912, 1): 'P0357.2', (916, 0): 'P0359.1', (939, 0): 'P0367.1', (944, 0): 'P0371.1', (993, 0): 'P0396.1', (995, 0): 'P0397.1', (1003, 0): 'P0401.1', (1073, 0): 'P0437.1',
 (1100, 0): 'P0448.1', (1112, 0): 'P0454.1 P0455.1 P0455.2 P0455.3 P0455.4 P0455.5 P0455.6', (1144, 0): 'P0470.1', (1147, 0): 'P0471.1', (1154, 0): 'P0473.1', (1157, 0): 'P0474.1', (1208, 0): 'P0500.1', (1210, 0): 'P0501.1', (1234, 0): 'P0510.1', (1244, 0): 'P0514.1', (1247, 0): 'P0515.1',
 (1268, 0): 'P0526.1', (1375, 0): 'P0582.1', (1379, 0): 'P0583.1', (1430, 0): 'P0601.1 P0601.2 P0601.3 P0601.4', (1451, 0): 'P0611.1', (1487, 0): 'P0629.1 P0629.2 P0629.3', (1546, 0): 'P0665.2', (1549, 0): 'P0667.1', (1575, 0): 'P0683.1', (1579, 0): 'P0684.1', (1655, 0): 'P0736.1',
 (1658, 0): 'P0737.1', (1661, 0): 'P0739.1', (1661, 3): 'P0741.1', (1696, 1): 'P0767.1', (1701, 0): 'P0768.1', (1701, 2): 'P0769.1', (1722, 0): 'P0791.1', (1726, 0): 'P0794.1', (1787, 0): 'P0847.1 P0847.2 P0847.3', (1789, 0): 'P0848.1 P0848.2 P0848.3', (1798, 0): 'P0852.1', (1803, 0): 'P0856.1 P0856.2',
 (1809, 0): 'P0857.1 P0857.2', (1825, 0): 'P0867.1', (1831, 0): 'P0871.1', (1894, 1): 'P0912.1', (1908, 0): 'P0918.1', (1912, 0): 'P0920.1', (1933, 0): 'P0932.1', (2029, 0): 'P0977.1', (2037, 0): 'P0981.1', (2040, 0): 'P0984.1', (2080, 0): 'P1000.1', (2082, 0): 'P1002.1', (2086, 0): 'P1005.1 P1005.2 P1005.3',
 (2092, 0): 'P1008.1 P1008.2 P1008.3', (2233, 0): 'P1136.1 P1136.2', (2237, 0): 'P1138.1', (2271, 0): 'P1164.1', (2273, 0): 'P1166.1 P1166.2 P1166.3', (2306, 0): 'P1181.1', (2316, 0): 'P1183.1', (2319, 0): 'P1184.1', (2321, 0): 'P1184.2', (2326, 0): 'P1185.1', (2334, 0): 'P1189.1 P1189.2', (2338, 0): 'P1192.1',
 (2454, 0): 'P1281.1', (2456, 0): 'P1282.1', (2604, 0): 'P1365.1 P1365.2 P1365.3 P1365.4 P1365.5', (2661, 0): 'P1390.1', (2747, 0): 'P1449.1'}.items() for k in K.split()}
def place():
    """passage -> [(paragraph, key)]: a drawing goes to the passage near it that names most of its letters, and there to the paragraph where it begins"""
    P = [u['n'] for u in D.UNITS if u['kind'] == 'p']; out = collections.defaultdict(list)
    for k in ORDER:
        if k in AT: out[AT[k][0]].append((AT[k][1], k, 1.)); continue
        n = G[k]['unit']; L = {c for t in G[k]['en']['labels'] for c in t[0]}; i = sum(p < n for p in P); near = [p for p in P[max(0, i - 3):i + 2] if D.U[p]['b'] == D.U.get(n, D.U[P[max(0, i - 1)]])['b'] and D.U[p]['m'] == D.U.get(n, D.U[P[max(0, i - 1)]])['m']]; best = None
        for p in near:
            Q = D.paras(p); S = [re.findall(r'\[([A-Z]{1,8})\]', q) for q in Q]; have = {c for s in S for w in s for c in w}; v = len(L & have) / max(1, len(L)) - .02 * abs(i - P.index(p)) - (.05 if p > n else 0)
            j = next((j for j, s in enumerate(S) if len(s) >= 2 and re.search(r'(?i)\b(let|draw|take|put|set|consider|here)\b', Q[j])), next((j for j, s in enumerate(S) if s), 0))
            if best is None or v > best[0] + .001: best = (v, p, j)
        if best is None: best = (0, P[max(0, i - 1)], 0)
        out[best[1]].append((best[2], k, round(best[0], 2)))
    return out
def cap(k, l):
    t = G[k][l]['title']; return (r'\textbf{Figure %d}' % NUM[k] + (r'\enspace ' + D.tex(t[0].upper() + t[1:]) if t else '')) if l == 'en' else (D.SA('الشكل ' + ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(NUM[k])) + ('، ' + t if t else '')))
if __name__ == '__main__':
    P = place(); print(len(P), 'passages with', sum(map(len, P.values())), 'drawings'); low = [(k, p, v) for p, L in P.items() for j, k, v in L if v < .6]; print('few letters found:', len(low), low[:60])
