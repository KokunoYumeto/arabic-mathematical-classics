# كتاب الشكل القطاع · Naṣīr al-Dīn al-Ṭūsī, *On the Cutting Figure* (1260)

**[بالعربية](README.ar.md)** · [PDF, Arabic and English](../tusi-cutting-figure-ar-en.pdf), 192 pages · [PDF, English](../tusi-cutting-figure-en.pdf), 121 pages

Al-Ṭūsī finished this book on 21 Jumādā I 658 (4 May 1260). Book One is about compound ratios. Book Two goes through the forms of the figure of four lines in the plane, its claims, and their proofs. Book Three prepares the step to the sphere and shows how the sides and angles of plane triangles are found. Book Four proves the claims on the sphere. Book Five has what the moderns, as he calls them, put in place of the figure around the year 1000: the sine theorem and the rule of tangents, with the proofs of several authors, and then the solution of all triangles on the sphere. After the end come a drawing with words along its arcs and a piece from a book by Thābit ibn Qurra.

## Where the Arabic comes from

From the edition of Constantinople, 1891: *Traité du quadrilatère attribué à Nassiruddin-el-Toussy*, the Arabic with a French translation by Alexandre Carathéodory, after a manuscript copied in 1278. The [scan](https://archive.org/details/kitbshaklalqi00snaruoft) is that of the copy of the University of Toronto at the Internet Archive. The Turkish preface of the edition is left out.

1. **Typed twice.** Claude Opus 5.6 and Claude Sonnet 5.6 (Anthropic, both at effort low) typed all 156 pages, each without the other's work. What they were told: [the brief](reading/brief-for-the-readers.md), [the notation](reading/notation.md).
2. **Compared.** A program compared the two. In 304 places a word, a number, a letter or a hamza differed. Claude Opus 5.6 (effort medium) looked each of them up in the scan: [the places and the decisions](reading/decisions-on-the-print.tsv), [the brief](reading/brief-for-the-differences.md). Where only the spaces between words differed, the first typing was taken. The letters in the figures were checked when the figures were drawn. The pages as they stand in the print, line by line, are in [reading/pages](reading/pages/).
3. **Corrected.** The print has very many misprints. The translator noted 380 suspicious places while it worked, and more came to light in the reading; Claude Opus 5.6 (effort max) looked up every one in the scan. Of the mistakes that change a word or a letter, 420 are corrected in the Arabic: [the list](corrections-of-the-print.tsv). Carathéodory made his French from the manuscript itself, so it shows where a mistake comes from. At 38 of these places it has the same slip or the same gap, so the manuscript was wrong already; at 85 it has what stands here. The list says which. A place counts as a mistake only where the sentence, the figure or the calculation shows it. Words that are missing in the print stand in ⟨angle brackets⟩. Four spellings that come back again and again are corrected everywhere and are not in the list: الزاويا (23 times) and زاويا (9) for الزوايا and زوايا, الاؤلى (4) and للاؤلى (2) for الاولى and للاولى.

**The figures.** All 280 were drawn anew. For each one the program was told what the text says about it: which points lie on one line or arc, which lines are parallel, what lies on the sphere. It then placed the points as close as it could to where they stand in the print. Where a drawing of the print contradicts the text, ours follows the text: [the places](corrections-of-the-figures.tsv).

**The theorems.** [theorems.py](theorems.py) has his 20 main theorems in today's notation, with the page where he says them, and tests every formula on 400 random figures.

**The English.** How it was made, with the whole instruction, every change and the test of the reading: [translation-20261228](translation-20261228/). On 2 January 2027 it was read whole beside the French of 1891, and the piece by Thābit ibn Qurra at the end beside the Latin of Gerard of Cremona (twelfth century; [Arabic and Latin Corpus](https://www.arabic-latin-corpus.philosophie.uni-wuerzburg.de/text/Thab_Fig_GC_la.index.xhtml)). That gave fourteen of the corrections of the Arabic, clearer or more exact words at 26 places of the English, and 24 notes: [all the finds in the French](translation-20261228/beside-the-french.tsv).

We know of no older English translation of the whole book. There are the French one, printed with the Arabic in 1891, and a Russian one by G. D. Mamedbeili and B. A. Rozenfeld (Baku 1952), which we have not seen. Parts of Book Five stand in English in an overview by [Athanase Papadopoulos (2026)](https://arxiv.org/abs/2605.03516), after the French; he has also written on [how al-Ṭūsī counts all his cases (2018)](https://hal.science/hal-02463875). Thābit’s treatise, from which the last piece comes, was published in Arabic and English by Richard Lorch (2001), which we have not seen. We found no typed text of the Arabic.

In May 2026 we had put a digest of 22 pages online in [modern-latex-manuscripts](https://github.com/KokunoYumeto/modern-latex-manuscripts). It was made from the French, its Arabic is not al-Ṭūsī's, and it contains things he does not say. This edition replaces it.

## The files

| File | Content |
|---|---|
| `units.jsonl` | The 698 pieces of the book in their order: 271 paragraphs, 125 headings, 22 tables, 280 figures. Each has its number, the page and line of the print, the Arabic, the English, and the footnotes in both languages. |
| `figures.jsonl` | The 280 figures as data: points, lines and arcs, places of the letters, in millimeters, with *y* upward. Points with small letters are ends of lines that have no letter in the book. |
| `glossary.tsv` | The glossary of the book: 70 entries, with the page of the print where the word first stands. |
| `quotations.tsv` | 33 sentences from the books al-Ṭūsī knew, from the old dictionaries and from his own book, on 21 of the words, in Arabic and English. |
| `corrections-of-the-print.tsv`, `corrections-of-the-figures.tsv` | Where the print was corrected, and what the French of 1891 has at 123 of these places. |
| `theorems.py` | His main theorems in today's notation, with the test. |
| `reader/` | The LaTeX of the two books: `tusi-ar-en.tex` and `tusi-en.tex`, for pdfLaTeX; three runs give the right page numbers. The Arabic letters are drawn from `ar-glyphs.tex`, so no Arabic font is needed. |
| `reading/` | How the Arabic was read: the briefs, the decisions, the pages. |
| `translation-20261228/` | How the English was made. |
| `programs/` | The programs that draw the figures and write the LaTeX, with their data. |

In the data the letters of the figures stand in square brackets: `[اب]` in the Arabic is `[AB]` in the English. The letters follow the old order of the alphabet: ا A, ب B, ج G, د D, ه E, و W, ز Z, ح H, ط T, ى Y, ك K, ل L, م M, ن N, س S, ع O, ف F. In the tables the cells are separated by ` | `; rows of the head begin with `TH:`, other rows with `T:`.

## To translate the book into another language

Start from `units.jsonl`. Make a glossary in your language from `glossary.tsv` and `quotations.tsv`; put it in place of ours in [the instruction](translation-20261228/instruction.txt), and change the name of the language there. Give the translator long stretches with their headings, through a batch API if there is one. Then compare every paragraph with the Arabic, the letters of the figures above all.

## Rights

Al-Ṭūsī's book and the edition of 1891 are in the public domain. Where we hold rights in the AI-produced transcription, translation, corrections, drawings and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The sentences of the old authors in `quotations.tsv`, in the instruction and in the two books come from the texts of [OpenITI](https://github.com/OpenITI) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)), those of al-Bīrūnī's *Qānūn* from the print of Hyderabad (1954–1956); the verses of the Qurʾān come unchanged from [Tanzil](https://tanzil.net) ([CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)). The outlines in `ar-glyphs.tex` are those of the font [Amiri](https://github.com/aliftype/amiri) (SIL Open Font License 1.1). This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open an [issue](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues) and we will take it down.
