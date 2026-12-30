# The drawings of al-Biruni's *Canon*: what you do

al-Biruni's *al-Qanun al-Mas'udi* (1030) is being edited in Arabic and English. Its 285 drawings are made anew from the print (Hyderabad, 1954 to 1956). A program has traced the lines of every drawing and numbered the points where they meet. You say which point is which letter, which lines there are, and where the words stand. From that a program draws the figure twice, with Arabic and with Latin letters. Your part is the list `biruni/fig/parts/part_NN.md`; you write one line for each drawing into `biruni/fig/defs/part_NN.txt`. Touch no other file, start no helpers, commit nothing.

Work in `books` (Bash). `PY` is `python.exe`. Put pictures into the scratch folder that your prompt names.

## For each drawing

1. **Look** at the traced drawing with its numbered points, two to four drawings at a time:
   `$PY -B -X utf8 tools/figsheet.py biruni SCRATCH/a.png 2 900 P0371.1 P0372.1` and Read the picture. Blue numbers are the points (nodes), red are lines, green arcs. Small green hooks are pieces of letters; leave them out. Without the tracing, larger, with the page pixels in the margin: `$PY -B -X utf8 tools/figraw.py biruni SCRATCH/b.png 2 900 P0371.1` (for points that have no number, and for words).
2. **Read the text** in your list. The text is what counts: it says how the figure is made (perpendicular, parallel, center, half of an arc). Where the print puts a letter at a wrong point or has a wrong letter, the text decides, and you say so in the fifth field. If the text leaves it open, look at the drawing in the manuscript of 1108: `$PY -X utf8 biruni/ms6840/look.py PDFPAGE SCRATCH [x0 y0 x1 y1]` (parts of the page from 0 to 1); its pages are named in your list.
3. **Write the line,** build, compare, test:
   `$PY -B -X utf8 biruni/fig/build.py P0371 P0372` (pages), then `$PY -B -X utf8 biruni/fig/look.py SCRATCH/c.png 3 640 P0371 P0372` (new drawing in color over the scan in grey; Read it), then `python -B -X utf8 biruni/fig/check.py P0371 P0372`. Every line and arc of the print is there and lies on it; no letter is missing; no letter stands at a wrong point. Lines of `check.py` are questions, not orders: `AT×8: no line or arc through both` can be right when the text means a line that is not drawn.

## The line

`KEY | unit | points | strokes | what is different from the print | words`

`P0371.1 | 947 | A3 B0 G1 D5 E2 Z4 H6 T8,9,10 | ~AGDH ~ABEZ ~HZT ~DET ~GBT | | معدل النهار = equator @DH ; الميل الأعظم = greatest declination @HZ ; نقطة الاعتدال = equinox @A ; قطب معدل النهار = pole of the equator @T`

- **Letters.** ا A, ب B, ج G, د D, ه E, و W, ز Z, ح H, ط T, ى Y, ك K, ل L, م M, ن N, س S, ع O, ف F, ص C, ق Q, ر R, ش X, ت U, ث V, خ J, ذ P, ض I. In this print ح and ج, ف and ق, ن and ى, د and ه, ع and خ are easily confused; the text decides.
- **Points.** `A3` is node 3. `T8,9,10` is the middle of three nodes (where the tracing has parted one point). `E@812,1040` are page pixels. A construction is better than a pixel where the text gives one:
  `E=mid(A,B)`, `E=at(A,B,.3)` (three tenths of the way from A to B; more than 1 goes beyond B), `E=X(A,B,G,D)` (where the lines AB and GD meet), `E=foot(P,A,B)` (foot of the perpendicular from P on AB), `E=ctr(A,B,G)` (center of the circle through three points), `E=opp(A,B,G)` (the point across from A on the circle ABG), `E=refl(P,A,B)` (mirror image), `E=ray(C,P,r)` (from C toward P, r pixels), `E=turn(C,P,30)` (P turned about C by 30 degrees against the clock), `E=arcat(A,B,.5)` (on the traced arc from A to B, half of the way), `E=rc(A,B,cir(P,Q,R))` (where the ray from A through B meets the circle PQR), `E=hit(A,B)` (where the ray AB meets a traced arc near B), `E=st(3,5)` (where strokes 3 and 5 meet). `n(12)` is node 12 inside such a construction, `dist(A,B)` a length. A construction uses points that stand before it in the line.
- **Small letters** `a` to `z` are points without a letter in the print: open ends of lines, crossings that you need. `p:M` after the points gives the small letter p the label M, when a letter stands twice in one drawing.
- **Two letters at one point** (the print writes هز, سف): give both the same node, `E4 Z4`.
- **Strokes.** `AZED` a straight line through these points in this order, `~ADB` an arc through these points, `~AD` an arc through two points with the bend of the print, `~ED@G` an arc about the center G, `oABG` a full circle through three points on it, `oA@E` a full circle about E through A. Name every point that lies on the line or arc in the text or the drawing, in order; the program then moves the points as little as possible until all of them lie on it. A circle of which the print draws only a part is an arc. Do not name a point on a line because it happens to be near it.
- **Two curves of one circle** in a perspective drawing of the sphere are arcs like all others; great circles of the sphere are drawn as arcs here.
- **Words** in the drawing, separated by ` ; `: `Arabic = English @place`. Take both from `biruni/fig/words.tsv`, letter by letter; when a word is not there, write what the print has, translate it as the text of your list does, and name it in your report. Places: `@DH` along the line or arc between D and H (a stroke with both letters has to exist; small letters count), `@A` beside the point A, `@title` for the name of the drawing (`الاولى = first @title`), `@812,1040` a free place in page pixels, `@812,1040^35` with a slope of 35 degrees upward to the right. Prefer `@DH` and `@A`. What the print writes in two pieces along one arc is one word.
- **Fifth field:** only what is different from the print, for the notes of the book, in one short sentence: `the print has ج for ح`, `B is missing in the print`, `the print lets AB end at G`. Empty when nothing is.

## What we want at the end

- The figure shows what the text says. Perpendiculars are perpendicular where the text says so and the print comes near it; a circle is round; equal is equal. Nothing is added that neither the print nor the text has.
- A drawing that you can't settle stays in the file with your best reading and a line in your report: key, what is open, what you looked at.
- **Your report:** at most 25 lines: how many drawings are done; the places where the print is wrong, each with its key; letters of the text that fit nowhere (key, letter, passage number), since there the text may be wrong; words that are not in `words.tsv`; what is open.
