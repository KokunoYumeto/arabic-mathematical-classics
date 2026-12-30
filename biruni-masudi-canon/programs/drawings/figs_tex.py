# -*- coding: utf-8 -*-
r"""drawn.json -> tex/figures.tex: every drawing once, set by \BirEn{P0371.1} with Latin letters and English words, by \BirAr{P0371.1} with Arabic ones.   python -B -X utf8 biruni/fig/figs_tex.py [sheet KEY or PAGE ...]
`sheet` also sets a page for looking through (tex/sheet.pdf), each drawing in both forms side by side.      Claude Opus 5.6 at effort max, 30 December 2026"""
import json, math, re, shutil, subprocess, sys; from pathlib import Path
import uharfbuzz as hb
import label as L
H = Path(__file__).resolve().parent; T = H / 'tex'; T.mkdir(exist_ok=True); B = H.parent.parent; ESC = lambda t: re.sub(r'([&%#_$])', r'\\\1', t)
def ink(t, lang, pt):
    """the ink of a line of text: x0, y0, x1, y1 in mm from the beginning of its base line"""
    f = L.face(lang); b = hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f, b, {}); x = 0; X = []
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        e = f.get_glyph_extents(i.codepoint)
        if e and e.width: X.append((x + p.x_offset + e.x_bearing, p.y_offset + e.y_bearing + e.height, x + p.x_offset + e.x_bearing + e.width, p.y_offset + e.y_bearing))
        x += p.x_advance
    k = pt * L.PT / f.face.upem; return [k * v for v in (min(a[0] for a in X), min(a[1] for a in X), max(a[2] for a in X), max(a[3] for a in X))]
def path(p):
    q = ['(%g,%g)' % tuple(v) for v in p]; return '--'.join(q) if len(p) == 2 else q[0] + ''.join('..controls%sand%s..%s' % tuple(q[i:i + 3]) for i in range(1, len(q), 3))
def piece(t, x, y, a, lang, kind, line=False):
    pt = L.SZ[lang][1 if kind == 'L' else 0]; i = ink(t, lang, pt); cx = (i[0] + i[2]) / 2; cy = (i[1] + i[3]) / 2 if not line else {'en': .23, 'ar': .19}[lang] * pt * L.PT; r = math.radians(a); return r'\B%s%s{%.2f}{%.2f}{%g}{%s}' % (kind, 'a' if lang == 'ar' else 'e', x - cx * math.cos(r) + cy * math.sin(r), y - cx * math.sin(r) - cy * math.cos(r), a, ESC(t))
def side(d, lang):
    o = d[lang]; out = [piece(t, x, y, 0, lang, 'L') for t, x, y in o['labels']]
    for w in o['words']:
        n = len(w['lines']); r = math.radians(w['turn'])
        for k, t in enumerate(w['lines']): s = (n - 1) / 2 * L.LINE[lang] - k * L.LINE[lang]; out.append(piece(t, w['at'][0] - s * math.sin(r), w['at'][1] + s * math.cos(r), w['turn'], lang, 'W', True))
    return out
STYLE = r'''% The drawings of the Canon. \BirEn{KEY} and \BirAr{KEY}; lengths in millimetres; strokes stand once for both forms.
\makeatletter
\newcommand{\BirS}[2]{\@namedef{BirS@#1}{#2}}
\newcommand{\BirD}[2]{\@namedef{BirD@#1}{#2}}\newcommand{\BD}[2]{\fill(#1,#2)circle[radius=.42];}
\newcommand{\BirF}[7]{\@namedef{Bir#1@#2}{\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round,line width=.42pt]\useasboundingbox(#3,#4)rectangle(#5,#6);\draw\csname BirS@#2\endcsname;\csname BirD@#2\endcsname#7\end{tikzpicture}}}
\newcommand{\BirEn}[1]{\csname BirE@#1\endcsname}\newcommand{\BirAr}[1]{\csname BirA@#1\endcsname}
\newcommand{\B@put}[4]{\node[anchor=base west,inner sep=0pt,outer sep=0pt,rotate=#3]at(#1,#2){#4};}
\newcommand{\BLe}[4]{\B@put{#1}{#2}{#3}{\normalfont\fontsize{8.8}{9}\selectfont#4}}
\newcommand{\BWe}[4]{\B@put{#1}{#2}{#3}{\normalfont\fontsize{7.4}{8}\selectfont#4}}
\newcommand{\BLa}[4]{\B@put{#1}{#2}{#3}{\normalfont\fontsize{10.2}{11}\selectfont\ArFigWord{#4}}}
\newcommand{\BWa}[4]{\B@put{#1}{#2}{#3}{\normalfont\fontsize{8.6}{9}\selectfont\ArFigWord{#4}}}
\newcommand{\ArFigWord}[1]{\leavevmode{\GlyphFace{AR}\GS@rtltrue\beginR#1\GS@flush\endR}}
\makeatother
'''
def build():
    D = json.load(open(H / 'drawn.json', encoding='utf-8')); o = [STYLE.rstrip()]
    for k in sorted(D):
        d = D[k]; o.append(r'\BirS{%s}{%s}' % (k, '%\n'.join(path(s['path']) for s in d['strokes'])))
        if d.get('dots'): o.append(r'\BirD{%s}{%s}' % (k, ''.join(r'\BD{%g}{%g}' % tuple(q) for q in d['dots'])))
        for lang, c in (('en', 'E'), ('ar', 'A')): p = side(d, lang); b = d[lang]['box']; o.append(r'\BirF{%s}{%s}{%g}{%g}{%g}{%g}{%s}' % (c, k, b[0] - .3, b[1] - .3, b[2] + .3, b[3] + .3, '%\n'.join(''.join(p[i:i + 4]) for i in range(0, len(p), 4))))
    (T / 'figures.tex').write_text('\n'.join(o) + '\n\\endinput\n', encoding='utf-8', newline='\n'); return D
def sheet(D, want):
    K = [k for k in sorted(D) if not want or k in want or k.split('.')[0] in want]; S = ['\\documentclass[10pt]{article}\\usepackage[paperwidth=420mm,paperheight=330mm,margin=6mm]{geometry}\\usepackage[T1]{fontenc}\\usepackage[utf8]{inputenc}\\usepackage{lmodern}\\usepackage[scaled=.98]{XCharter}\\usepackage{amsmath,tikz}\\usepackage{glyphsource}\\input{ar-glyphs}\\input{figures}',
      '\\TeXXeTstate=1\\pagestyle{empty}\\begin{document}\\fboxrule.1pt\\fboxsep1.5mm\\raggedright\\parindent0pt\\baselineskip0pt\\lineskip2mm']
    for k in K: d = D[k]; S.append(r'\fbox{\begin{tabular}{@{}c@{\hskip 3mm}c@{}}\multicolumn{2}{@{}l@{}}{\tiny\bfseries %s\quad %s\quad %s}\\[1mm]\BirEn{%s}&\BirAr{%s}\end{tabular}}\hskip 2mm plus 1fil' % (k, d['unit'], ESC(d['en']['title']), k, k))
    S.append('\\end{document}'); (T / '_sheet.tex').write_text('\n'.join(S), encoding='utf-8', newline='\n')
    import importlib.util as u; s = u.spec_from_file_location('arabic_tex', B / 'tusi/book/arabic_tex.py'); m = u.module_from_spec(s); s.loader.exec_module(m); a = sys.argv; m.emit('AR', 'C:/Windows/Fonts/Amiri-Regular.ttf', T / 'ar-glyphs.tex', [T / 'figures.tex']); sys.argv = a; shutil.copyfile(B / 'small/src/glyphsource_ar.sty', T / 'glyphsource.sty')
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', '_sheet.tex'], cwd=T, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=100, creationflags=0x4000); log = (T / '_sheet.log').read_text(encoding='utf-8', errors='replace'); print(len(K), 'drawings;', [l for l in log.split('\n') if l.startswith('!')][:4], re.findall(r'Output written.*', log)[:1]); shutil.copyfile(T / '_sheet.pdf', T / 'sheet.pdf')
if __name__ == '__main__':
    D = build(); print(len(D), 'drawings', (T / 'figures.tex').stat().st_size // 1024, 'kB')
    if sys.argv[1:2] == ['sheet']: sheet(D, sys.argv[2:])
