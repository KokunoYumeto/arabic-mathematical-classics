# ابو الريحان البيرونى · Abū al-Rayḥān al-Bīrūnī, *On Finding the Chords in the Circle* (كتاب فى استخراج الاوتار فى الدائرة, 1027)

> **How the English was checked.** Claude Opus 5.6 (effort max) made it from the Arabic in January 2027. The Arabic had been settled before from the manuscripts of Patna and Leiden, the print of 1948, and the edition of 1965. Five readers then went through the English beside the Arabic, and four beside the German, the Russian, the Persian, and the older English translations; two compared the manuscript of Leiden and two the edition of 1965; five checked the notes, the formulas, the introduction, and the glossary; and one read the whole book (Claude Opus 5.6, effort high, the last one effort medium). To measure how closely they read, mistakes had been hidden in all their copies, 228 in all with those for the readers of the manuscript of Patna; 222 were found. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues).

[PDF, Arabic and English](../biruni-chords-ar-en.pdf), 138 pages

Take two chords *AB* and *BG* of a circle and look at them as one bent line. From the middle of the arc *ABG* let a perpendicular fall on the longer chord. It cuts the bent line into two halves. Al-Bīrūnī loved this theorem so much that a friend reproached him for it. In the summer of 1027 he answered with this book. He gives twenty-two proofs, by Archimedes, by mathematicians from Iran, Iraq, and Central Asia, and by himself, nearly all with the names of their authors. Then he shows what the theorem can do, from the area of a four-sided figure to the chords from which a table of sines begins.

Here the longer version of the book is complete in Arabic and English. The larger pieces that only the shorter version has stand after it; what else it has is listed in [manuscripts/leiden.tsv](manuscripts/leiden.tsv). There are 169 notes, a glossary of 102 words, 80 figures, the rules of the book in today's formulas, and a table that tells who found which proof.

Some places to begin with:

| Passages | |
|---|---|
| 1–6 | The answer to the friend: what geometry is for, and when something is superfluous |
| 7–17 | The theorem, and the first two of its proofs |
| 60–63 | The second claim: the bent line behaves like a straight line that is cut into unequal parts |
| 145–147 | The area of a triangle from its three sides |
| 148–153 | Brahmagupta's rule for the area of a four-sided figure in a circle, with the earliest proof of it that we know |
| 165–169 | How much of the Sun or the Moon is covered in an eclipse |
| 176–182 | A beam that breaks, and two birds that swoop on one fish |
| 183–212 | The chords of the circle, one from the other |
| 233–245 | Why the way ends at three degrees, and how to come close to the third of an arc by trial |

## Who worked on this text before

Heinrich Suter translated the shorter version into German ([1910](https://www.jphogendijk.nl/biruni.html)). S. A. Krasnova and L. A. Karpova (1963) and P. G. Bulgakov and B. A. Rosenfeld (1987) translated the longer one into Russian. Abū al-Qāsim Qurbānī explained all proofs in Persian in today's signs (1976). Aḥmad Saʿīd al-Dimirdāsh edited the Arabic with explanations (Cairo 1965). Khalil Daghir and Muhammad Saffouri made a preliminary translation into English at the American University of Beirut ([1956](https://books.google.com/books?id=F1CVMwEACAAJ), 452 pages). Muhammad Saud put sixteen of the proofs into English (1979), and Jan P. Hogendijk the two proofs of al-Shannī (2025). The order of the leaves of the manuscript was found by A. S. Saidan (1960) and Hogendijk (1982). We read all of these beside ours except the English of 1956 and the Russian of 1963: of these two we have not found a copy. If you know of one, please write an [issue](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues). More names stand in the book. Searched on 2 January 2027.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 249 passages of the longer version and the 21 pieces of the shorter one: number, kind, Arabic, English |
| [notes.tsv](notes.tsv) | 169 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | the 119 places where our text departs from the manuscript of Patna, or where that manuscript cannot be read, with the witnesses, and the 17 places where the pieces from the shorter version depart from the manuscript of Leiden |
| [glossary.tsv](glossary.tsv) | 102 words |
| [sections.tsv](sections.tsv) | the 88 sections with the line below each heading |
| [text/](text/) | the Arabic with the letters of the figures in braces, as the programs read it, and every place where the print of 1948 was changed |
| [manuscripts/](manuscripts/) | what the readers of the manuscripts of Patna and Leiden wrote down, page by page |
| [fig/](fig/) | the figures: their construction from the words of the text, the drawings, and the program that tests the statements of the Arabic on them |
| [calc/](calc/) | statements and rules calculated with numbers |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20270102/](translation-20270102/) | how the English was made: instructions, findings, and the mistakes that had been hidden in the readers' copies |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, `chapters.tex`, `contents.tex`, and `backmatter.tex`.

## What the comparison and the calculation showed

- The three proofs that al-Bīrūnī takes from the "Book of Circles" of Archimedes stand, in the same order and nearly in the same words, at the end of *On Touching Circles*, a book of Archimedes that is preserved only in the Arabic of Thābit ibn Qurra. Qurbānī had noticed two of them.
- The print of 1948 misreads the manuscript in many places, mostly in the letters of the figures. All 367 changes are listed in [text/print-of-1948.tsv](text/print-of-1948.tsv).
- Where letters in the manuscript of Patna do not fit its own figures, they are often the letters that the shorter version uses for the same points. And both versions have the same slips in ten passages. How the two are related is discussed in the introduction.
- The proofs hold, with a few exceptions that the notes tell of: one proof takes for granted what is to be proved (passage 53), one report has a wrong letter (87), and some rules have lost a word or a step (167, 169, 199, 205, 222, 243).

## Where the Arabic comes from

The longer version: Patna, Khuda Bakhsh Oriental Public Library, 2468 (new number 2519), leaves 282b to 298b and 326a, copied at Mosul in 1234, and the print made from it, *Rasāʾil al-Bīrūnī*, Hyderabad 1948, first treatise, pp. 1–108 and 224–226. The shorter version: Leiden, University Library, Or. 513, leaves 108b to 129a, in the facsimile of Qurbānī (Tehran 1976). Pictures of all of them are collected on [Jan Hogendijk's website](https://www.jphogendijk.nl/biruni.html).

## Rights

The text is in the public domain. Where we hold rights, in the AI-produced translation, notes, drawings, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Arabic letters in `reader/sa-glyphs.tex` come from the font Amiri and stay under the SIL Open Font License 1.1 (its text stands in that file).

Arabic typed from the print: Anthropic Claude Sonnet 5.6 and Claude Opus 5.6 (effort medium). Manuscripts, the edition of 1965, and the older translations compared, the English read beside the Arabic, notes checked: Claude Opus 5.6 (effort high). Text, English, notes, glossary, calculations, figures, typesetting: Claude Opus 5.6 (effort max).
