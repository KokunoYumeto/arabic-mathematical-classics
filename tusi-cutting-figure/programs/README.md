# The programs of *On the Cutting Figure*

They stand here as they were used, with the paths made relative, so that the figures and the LaTeX can be made again from the data. They need Python 3 with `fontTools` and `uharfbuzz`; the program of the figures also needs `numpy` and `scipy`. The font file `Amiri-Regular.ttf` ([Amiri](https://github.com/aliftype/amiri)) goes into the folder `book/`.

- `book/make_book.py` writes the LaTeX into `book/src/` and sets both books with pdfLaTeX in `book/build/` (`--tex` writes only the LaTeX). It reads `tr/final.json` (the text in both languages), `tr/corrections.tsv`, `fig/drawn.json` and the pages in `text/`.
- `book/back.py` has the pages before and after the text, in both languages; `book/glossary.py` the glossary and the quotations; `book/theorems.py` the theorems.
- `fig/plane_defs.txt` and `fig/quad_defs.txt` say of every figure what lies on what: the lines and arcs with their points, the parallels, what is equal. `fig/build.py`, `fig/plane.py`, `fig/quad.py` and `fig/solid.py` make the drawings from them (`fig/figs.json`), `fig/label.py` puts the letters beside the points (`fig/drawn.json`), and `book/figs_tex.py` turns that into LaTeX.

The order:

```
python fig/build.py          # the plane figures; a few minutes
python fig/solid.py draw     # the figures on the sphere
python fig/label.py          # the letters
python book/figs_tex.py      # figures.tex
python book/make_book.py     # the rest of the LaTeX and both PDFs
```

The drawings are here as well, so for a change in the text the last two are enough.

In `tr/final.json` the letters of the figures are Latin in both languages, and the builder turns them into Arabic ones.

Programs by Claude Opus 5.6 (Anthropic) at effort max.
