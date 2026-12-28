# -*- coding: utf-8 -*-
"""The Arabic words of LaTeX files -> outlines of their joined forms (src/ar-glyphs.tex), so that pdfLaTeX sets them. Built on scripts_route/make_arabic_source.py of the al-Battani book.      Claude Opus 5.6 at effort max, 28 December 2026"""
import sys, importlib.util as u; from pathlib import Path
ES = Path(__file__).resolve().parent.parent / 'lib'; SRC = (ES / 'make_arabic_source.py').read_text(encoding='utf-8').rstrip(); assert SRC.endswith('\nmain()'); SRC = SRC[:-len('main()')]
for a, b in ((r'\uFB50-\uFDFF', r'\uFB50-\uFD3D\uFD40-\uFDFF'), (r'\u06D4\u00AB\u00BB]', r'\u06D4\uFD3E\uFD3F]')): assert SRC.count(a) == 1; SRC = SRC.replace(a, b)
def emit(face, font, out, files):
    g = {'__name__': 'x'}; exec(SRC, g); sys.argv = ['x', face, str(font), str(out), 'ar'] + [str(f) for f in files]; g['main'](); s = u.spec_from_file_location('ofl_header', ES / 'ofl_header.py'); m = u.module_from_spec(s); s.loader.exec_module(m); m.put(Path(out))
