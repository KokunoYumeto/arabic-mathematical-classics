# overview sheets from small pictures: PY313 sheet_px.py PDF OUTFOLDER FROM TO COLUMNS ROWS DPI     Claude Opus 5.6 at effort max, 30 December 2026
import sys, os, fitz; from PIL import Image, ImageDraw
d = fitz.open(sys.argv[1]); O = sys.argv[2]; f, t, c, r, dpi = map(int, sys.argv[3:8]); os.makedirs(O, exist_ok=True)
for s in range(f, min(t, len(d)) + 1, c * r):
    g = None
    for k in range(c * r):
        if s + k > min(t, len(d)): break
        q = d[s + k - 1].get_pixmap(dpi=dpi, colorspace=fitz.csRGB); m = Image.frombytes('RGB', (q.width, q.height), q.samples)
        if g is None: W, H = min(q.width, q.height), max(q.width, q.height); g = Image.new('RGB', (W * c, H * r), 'white'); D = ImageDraw.Draw(g)
        if m.width > m.height: m = m.rotate(90, expand=True)
        x, y = k % c * W, k // c * H; g.paste(m, (x, y)); D.rectangle((x, y, x + W, y + H), outline=(190, 190, 190)); D.text((x + 4, y + 3), str(s + k), fill=(200, 0, 0))
    g.save('%s/p%04d.png' % (O, s))
print('done', f, t)
