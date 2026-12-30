# every line of the lists of chapters: does its link lead to the page where the heading stands?   PY313 -X utf8 check_lists.py PDF     Claude Opus 5.6 at effort max, 30 December 2026
import re, sys, fitz
d = fitz.open(sys.argv[1]); D = d.resolve_names(); f = lambda t: re.sub(r'[^A-Za-z0-9\u0621-\u064a]', '', t); n = bad = 0; dead = 0
for i, p in enumerate(d):
    for l in p.get_links():
        k = l.get('nameddest') or l.get('name')
        if l['kind'] == fitz.LINK_NAMED and (k not in D or D[k].get('page', -1) < 0): dead += 1
    head = p.get_text()[:140]
    if not ('Contents' in head or 'author’s preface' in head): continue
    seen = {}
    for l in p.get_links():
        k = l.get('nameddest') or ''
        if re.match(r'(c|t)\d', k): seen.setdefault(k, []).append(p.get_textbox(l['from']))
    for k, T in seen.items():
        t = f(re.sub(r'\d+\s*$', '', re.sub(r'^\s*\d+\s*', '', ' '.join(T)))); q = D[k]['page']; there = f(d[q].get_text()) + f(d[min(q + 1, len(d) - 1)].get_text()); n += 1
        if t[:24] not in there and t[4:22] not in there: bad += 1; print('page', i + 1, k, '->', q + 1, ' '.join(T)[:90].replace('\n', ' '))
print(len(d), 'pages; lines with links', n, '; heading not found on the page', bad, '; links without a goal in the whole book', dead)
