# every word of two PDFs: same letters, same place?  PY313 -X utf8 same_words_places.py OLD.pdf NEW.pdf FROM TO     Claude Opus 5.6 at effort max, 30 December 2026
import sys, fitz
a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); f, t = int(sys.argv[3]), int(sys.argv[4]); n = 0; far = 0.0; bad = []; ink = []
for i in range(f - 1, min(t, len(a), len(b))):
    x, y = a[i].get_text('words'), b[i].get_text('words'); n += len(x)
    if [w[4] for w in x] != [w[4] for w in y]:
        k = lambda L: sorted((round(w[1]), round(w[0]), w[4]) for w in L); u, v = k(x), k(y)
        if sorted(w[4] for w in x) != sorted(w[4] for w in y): bad.append((i + 1, len(x), len(y), [w for w in set(w[4] for w in x) ^ set(w[4] for w in y)][:3]))
        continue
    for p, q in zip(x, y): far = max(far, abs(p[0] - q[0]), abs(p[1] - q[1]), abs(p[2] - q[2]), abs(p[3] - q[3]))
    la, lb = len(a[i].get_links()), len(b[i].get_links())
    if la != lb: ink.append((i + 1, la, lb))
print(f, t, 'words', n, '| greatest distance %.3f pt' % far, '| other words on', bad[:8], len(bad), '| other links on', ink[:5], len(ink))
