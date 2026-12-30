# The whole text of al-Bīrūnī's Canon beside the manuscript of 1108

al-Bīrūnī's *al-Qānūn al-Masʿūdī*: our Arabic follows the print of Hyderabad (1954 to 1956). Paris, Bibliothèque nationale, Arabe 6840 is a copy of the whole book made in 1108, sixty years after his death. Twenty-one readers have looked up 755 places in it. The manuscript settled most of them, and beside these places they found hundreds of errors of the print that nobody had suspected: lost lines, false numbers, letters of figures, words that mean something else. So now the whole text is compared, line by line. This becomes the first edition of the book that rests on the old manuscript as well as on the print.

**Your part:** `in_N.txt`: the passages with the Arabic (what was settled before is already in it), the English, and our notes; at the top the pages of the manuscript that belong to it (about).
**A page:** `python.exe -X utf8 look.py PAGE FOLDER x0 y0 x1 y1` makes a picture and prints its path; open it with Read. Two halves of a page (0 0 1 0.52 and 0 0.48 1 1) are well readable. FOLDER: `full_N`, yours alone.

**This hand:** most letters have no dots. A bare tooth is often ب; final yāʾ is ے; ز is written ر, ج is ح, ث/ت/ن/ى are teeth; three is ثلث, thirty ثلثون. Numbers in red are letters (abjad) with a small stroke, or a circle for zero; look closely at ح and ج, ى, ں/ن and ب, ه and د, و and ر. Headings are in red. The margin has corrections (صح) and readers' notes: a correction by the scribe belongs to the text, a reader's note does not.

**How to work:** go through your pages line by line, the Arabic of the passage beside the picture. Pages that hold only tables are left out (the tables come later); but the text between and beside tables is read. Decide every difference by the sense, the grammar, the figure, and by calculation (Python is there):
- The manuscript is better, or fills a gap: it goes into the text (A, and E if the English changes, and N).
- The print is better (the scribe has made slips too): nothing, or one line in `slips_N.tsv` (passage, page, manuscript) if it touches a number or the sense.
- Both are possible and mean different things: the text stays, a note says what the manuscript has.
- Not entered: spelling, dots, و for ف and the like without a change of sense, the forms of blessings, a synonym that changes nothing in the English.
Do not force the manuscript to say what the print says, and not the other way round. What you cannot read, you cannot read.

**Write** `…/claude/full/enter_N.txt` in the form described in `ENTER.md` (model: the first 120 lines of `biruni/tr/ms1108.txt`), appended after every two pages, and test it with `edit.py try=…/enter_N.txt`. The English is changed only where the Arabic changes; if you see that the English is wrong although the Arabic is right, change it too and say so in `questions_N.txt`.
Also `…/claude/full/pages_N.tsv`: PDF page, first passage, last passage, read whole (yes, or what not).

Change nothing else, use no website, start no helper. Your answer to me: pages read, the number of A, E, and N lines, the five finds that change the sense most, and what you could not read or decide.
