# are two PDFs the same page by page?  PY313 -X utf8 same_pages.py OLD.pdf NEW.pdf FROM TO [DPI]      prints the pages whose picture or text differs      Claude Opus 5.6 at effort max, 30 December 2026
import sys, fitz, numpy as np
a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); f, t = int(sys.argv[3]), int(sys.argv[4]); d = int(sys.argv[5]) if len(sys.argv) > 5 else 60; P = []; T = []; big = 0
for i in range(f - 1, min(t, len(a), len(b))):
    x, y = (np.frombuffer(q.samples, np.uint8).reshape(q.height, q.width).astype(int) for q in (d_[i].get_pixmap(dpi=d, colorspace=fitz.csGRAY) for d_ in (a, b)))
    if x.shape != y.shape: P.append((i + 1, 'size')); continue
    m = np.abs(x - y); n = int((m > 70).sum()); big = max(big, int(m.max()))
    if n > 3: P.append((i + 1, n))
    if a[i].get_text() != b[i].get_text(): T.append(i + 1)
print(f, t, 'pages', len(a), len(b), '| pictures differ:', P[:30], len(P), '| text differs:', T[:30], len(T), '| greatest difference of one point', big)
