# أبو بكر الكرجي · Abū Bakr al-Karajī, *What Suffices in Arithmetic* (الكافي في الحساب, about 1012)

> **How the English was checked.** Claude Opus 5.6 (effort max) made it from the Arabic in January 2027. The Arabic had been typed twice before from the pictures of the manuscript in Gotha, and every difference decided at the picture. Six readers then went through the English beside the Arabic and beside Hochheim’s German and did the calculations once more; three checked the notes, the formulas, the introduction, and the glossary; and one read the whole book (Claude Opus 5.6, effort high, the last one effort medium). To measure how closely they read, 120 mistakes had been hidden in their copies; 115 were found. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues).

[PDF, Arabic and English](../karaji-what-suffices-ar-en.pdf), 151 pages

How does one reckon without writing down a single figure? About the year 1012 al-Karajī explained it to the secretaries of Baghdad who kept the accounts of the state. The book goes from multiplying in the head and the art of saying a fraction with nine words to roots, prices, taxes, and coins, to fields, domes, and brick walls, to leveling the land for canals, and at last to algebra and some forty problems.

The book is given whole, in Arabic and in its first complete English translation, with 185 notes, a glossary of 99 words, 14 figures, the rules in today's formulas, all problems with their equations and answers, and a table of the measures and coins. All examples of the book were calculated again.

Some places to begin with:

| Passages | Chapter | |
|---|---|---|
| 38–40 | 9 | Casting out nines and elevens |
| 77–87 | 17, 18 | How to say 191 parts of 504 with the fewest words |
| 145–150 | 27 | 3 parts of 13 in the words of the nine fractions |
| 206–213 | 43 | Wages, prices, and the coins of Baghdad |
| 224–233 | 45 | Triangles, and their area from the three sides |
| 251–262 | 50 | Bodies, and a ball of wax on the balance |
| 268–275 | 53 | Leveling the land: three instruments, a cord, two staffs, and three men |
| 276–331 | 54–69 | Algebra |
| 332–363 | 70 | A worker paid with a ring, three men who buy an animal, bad coins, taxes, and debts |
| 364–379 | 51 | A field divided among three, a reed that the wind bends, two birds and a fish |

## Who worked on this text before

Adolf Hochheim translated the whole book into German, with formulas and notes, from the same manuscript: *Kâfî fîl Hisâb (Genügendes über Arithmetik)*, three parts, Halle 1878 to 1880 ([Google Books](https://books.google.com/books?id=cUk1AQAAMAAJ)). We read it whole beside ours. Sami Chalhoub edited the Arabic with a commentary in Aleppo in 1986; we have not seen his edition, and our text should be compared with it: if you know of a copy that can be read, please write an [issue](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues). Ahmad Salim Saidan compared the book with the older handbook of Abū al-Wafāʾ (1971), and Narges Assarzadegan and Hanif Qalandari have edited an old treatise against its chapters on arcs, the cone, and the sphere (2025). We know of no other translation. More names stand in the book. Searched on 2 January 2027.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 379 passages: number, chapter, kind, Arabic, English |
| [notes.tsv](notes.tsv) | 185 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | the 222 places where our text departs from the manuscript, with what the manuscript has and the reason |
| [glossary.tsv](glossary.tsv) | 99 words |
| [sections.tsv](sections.tsv) | the 70 sections with the line below each heading |
| [calc/](calc/) | the examples of the book calculated again: the program and its table |
| [manuscript/](manuscript/) | the two typings of the manuscript, line by line, with the places that the typists were not sure of |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20270102/](translation-20270102/) | how the English was made: instructions, findings, and the mistakes that had been hidden in the readers' copies |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, `chapters.tex`, `contents.tex`, and `backmatter.tex`.

## What came to light

- **When it was written.** The man at whose wish the book was written is Aḥmad ibn ʿAlī al-Battī, a secretary of the caliph; the manuscript writes his name on leaf 8 with all its signs (it was formerly read al-Bustī). He died on 14 February 1015, and the vizier to whom the book is dedicated received his title in the year that began in August 1010. So the book was written between these dates.
- **The last of three.** In passage 278 al-Karajī refers to his *al-Badīʿ* as a finished book, and *al-Badīʿ* refers to *al-Fakhrī*. So this book seems to be the last of the three, and not the first, as had been thought.
- **A coin.** The "Qiwāmī" dinar of the problems, worth 17 carats of the good dinar, is very probably that of King Bahāʾ al-Dawla (died 1012): his dinars bear the title Qiwām al-Dīn and are of [debased gold](https://hcr.ashmus.ox.ac.uk/coin/hcr14337) (note to passage 358).
- **The order.** One leaf had come loose in the copy from which the manuscript was made, and two leaves are bound in the wrong place, as Hochheim saw. They are put back here. The chapter numbers are by a later reader and were given after the disorder.
- **The text.** The manuscript was written by a copyist who did not always understand it. The calculations often show where: 85 of the 222 corrections concern a number or a fraction, and at 71 places words that had dropped out are supplied. Two of them mend rules: a step is missing in the rule for the area of a triangle (passage 233), and the root of 539 had lost a word (200).
- **What is only approximate, or wrong.** The notes say how good each approximation is. The rule for the sphere is too great by a sixth (254), and the ball of wax that is said to confirm it cannot have weighed what the book says (255). The correction that makes an arc of a chord is ten times too great, probably because a word is missing (242). The square in the triangle is not the greatest one (375). And one rule that he calls finer is in truth exact (149).

## Where the Arabic comes from

Gotha Research Library of the University of Erfurt, Ms. orient. A 1474, leaves 1b to 67a, in the pictures of the [digital library in Jena](https://dhb.thulb.uni-jena.de/receive/ufb_cbu_00009468) (Public Domain Mark 1.0).

## Rights

The text is in the public domain. Where we hold rights, in the AI-produced translation, notes, drawings, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Arabic letters in `reader/sa-glyphs.tex` come from the font Amiri and stay under the SIL Open Font License 1.1 (its text stands in that file).

Arabic typed from the pictures of the manuscript: Anthropic Claude Opus 5.6 and Claude Sonnet 5.6 (effort high). The English read beside the Arabic and beside the German, notes checked: Claude Opus 5.6 (effort high). Text, English, notes, glossary, calculations, figures, typesetting: Claude Opus 5.6 (effort max).
