# -*- coding: utf-8 -*-
"""english.py: the entries of all tables from the final Arabic cells, with their English (answers of 29 December 2026); lists the entries whose Arabic words changed with the manuscript of 1108.
Claude Opus 5.6 at effort max, 30 December 2026"""
import json, re, sys, copy; from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parents[2]; sys.path[:0] = [str(B / 'tr'), str(B / 'tables')]
import entries as E
SENT = json.load(open(B / 'tr/tab_sent.json', encoding='utf-8')); seen, keys = SENT['seen'], SENT['keys']
EN = {}; NOTES = []
for l in open('biruni_tables_out.jsonl', encoding='utf-8'):
    d = json.loads(l); t = ''.join(c.get('text', '') for o in d['response']['body']['output'] if o.get('type') == 'message' for c in o['content'])
    a, _, b = t.partition('=====END=====')
    for m in re.finditer(r'^\[([TH]\d{4}\.\d+)\] ?(.*)$', a, re.M): EN[m[1]] = [x.strip() for x in m[2].split(' | ')]
    for x in b.split('\n'):
        f = x.split('\t')
        if len(f) >= 4 and re.fullmatch(r'[TH]\d{4}\.\d+', f[0]): NOTES.append(f)
raw = json.load(open(B / 'tr/units.json', encoding='utf-8')); FT = json.load(open(H / 'final_tables.json', encoding='utf-8'))
def units():      # the units with the final cells
    U = copy.deepcopy(raw)
    for u in U:
        if u['kind'] != 't': continue
        t = FT['P%04d' % u['n']]; k = 0; hh = 0; out = []
        if u['n'] in (521, 524): u['ar'] = ['TH: ' + ' | '.join(h) for h in t['heads']] + ['T: ' + ' | '.join(r) for r in t['rows']]; continue
        for x in u['ar']:
            if x.startswith('T:'): out.append('T: ' + ' | '.join(t['rows'][k])); k += 1
            elif x.startswith('TH:'): out.append('TH: ' + ' | '.join(t['heads'][hh])); hh += 1
            else: out.append(x)
        u['ar'] = out
    return U
def load(final=True):
    keep = E.json.load; E.json.load = lambda f: units() if final else copy.deepcopy(raw)
    try: return {t['n']: t for t in E.load()}
    finally: E.json.load = keep
if __name__ == '__main__':
    print(len(EN), 'English lines', len(NOTES), 'notes'); old = load(False); new = load(); n = 0; out = []
    bare = lambda s: re.sub(r'\s+', ' ', re.sub('[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه').replace('،', '').replace('ئ', 'ي').replace('ؤ', 'و')).strip()
    miss = [k for k in keys if k not in EN]; print('keys without English', len(miss), miss[:10])
    for q, t in new.items():
        o = old[q]
        if len(o['rows']) != len(t['rows']): print('rows differ', q, len(o['rows']), len(t['rows'])); continue
        for i, (a, b) in enumerate(zip(o['rows'], t['rows']), 1):
            for c, (x, y) in enumerate(zip(a, b)):
                if t['kinds'][c] == 'w' and bare(x) != bare(y):
                    k = 'T%04d.%d' % (q, i); e = EN.get(k); ck = keys.get(k, []); en = e[ck.index(c)] if e and c in ck and ck.index(c) < len(e) else (' | '.join(EN.get(seen.get(x), ['?'])) if x in seen else '?'); out.append((k, str(c), x, y, en))
    print('word cells changed', len(out)); Path('words_changed.tsv').write_text('\n'.join('\t'.join(z) for z in out), encoding='utf-8', newline='\n')
    import collections; print(collections.Counter(z[0][1:3] for z in out))
