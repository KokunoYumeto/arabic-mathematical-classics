# الكاشي · al-Kāshī, *The Treatise on the Circumference* (الرسالة المحيطية, 1424)

> **How the English was checked.** Google Gemini 4 Carbon (effort high) typed the Arabic from the facsimile of the manuscript in Mashhad, compared it with the printed text of 1953, and made a first translation in December 2026. Claude Opus 5.6 (effort extra high) typed all tables cell by cell and calculated every number again. Claude Opus 5.6 (effort max) then wrote the English anew from the Arabic. Another Claude Opus 5.6 (effort high) read it beside the Arabic; eight mistakes had been hidden in the copy to measure the reading, and all eight were found. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues).

[PDF, Arabic and English](../kashi-circumference-ar-en.pdf), 133 pages

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/al-Kashi_The_Treatise_on_the_Circumference_Arabic_and_English.epub) (EPUB, 0.4 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/al-Kashi_The_Treatise_on_the_Circumference_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

How exactly can one know the circumference of a circle? Al-Kāshī sets himself a measure: in a circle 600,000 times as wide as the Earth the error shall be less than the breadth of a horsehair. He begins with the hexagon, doubles its sides 27 times, and comes to a polygon with 805,306,368 sides. For this he draws 28 square roots, one from the other, each to twenty places in the reckoning by sixties, and he writes all of them down so that others can check them. The result is right in every digit: 6.2831853071795865 for the radius one. For 172 years nobody is known to have come further. On the way he explains fractions in tenths, hundredths, and thousandths, which he calls his own invention, puts the digits into verses, and shows where two great predecessors went wrong.

Here the treatise is complete, with all 28 root tables, cell by cell as he wrote them. 195 notes explain it and give every step in today's notation.

Some places to begin with:

| Passages | |
|---|---|
| 1–3 | What Archimedes, Abū al-Wafāʾ, and al-Bīrūnī had reached, and what he wants |
| 4 | The theorem that leads from one chord to the next |
| 6–9 | How many sides, how many places: the plan before the calculation |
| 11–15 | The 28 square roots |
| 19 | The result, and the verse that keeps it |
| 21 | What the roundings do to the result, one by one |
| 23–24 | Decimal fractions, “among the things that we have found ourselves” |
| 31 | What the rule of three and one-seventh costs on the sphere of the fixed stars |
| 32–36 | The proof that two predecessors made a mistake |

## Who worked on this text before

Paul Luckey translated the treatise into German with a commentary (*Der Lehrbrief über den Kreisumfang*, edited by Alfred Siggel, Berlin 1953), after a manuscript in Istanbul; 24 of the 28 root tables are left out there. Boris A. Rosenfeld and Adolf P. Yushkevich translated it into Russian (1954, and with the *Key to Arithmetic* in 1956). Mohammad K. Azarian translated the first section ([2004](https://web.archive.org/web/20220512123120/https://ijpam.eu/contents/2004-14-4/5/5.pdf)) and the introduction ([2009](https://web.archive.org/web/20220512123120/https://ijpam.eu/contents/2009-57-6/5/5.pdf)) into English and wrote a summary of the whole ([2010](https://projecteuclid.org/euclid.mjms/1312233136)). Jan P. Hogendijk published the manuscript of Mashhad in facsimile, with a study ([2009](https://www.jphogendijk.nl/publ/KashiZGAIW.pdf)); our text is typed from it. We read Luckey and Azarian's two translations beside ours. More names stand in the book. A complete translation into English is not known to us; searched on 30 December 2026.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 36 passages: number, pages of the manuscript in Mashhad, Arabic, English. `@table:…` and `@figure:…` stand where a table or a figure stands |
| [tables.json](tables.json) | the 52 tables, cell by cell, in the letters of the manuscript and in our numerals, with the right number in brackets where he has a slip |
| [figures/figures.py](figures/figures.py) | the three figures, calculated from the constructions in the text |
| [notes.tsv](notes.tsv) | 195 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 125 places where the manuscripts and the print of 1953 differ, what stands in the margin, and slips |
| [glossary.tsv](glossary.tsv) | 68 words |
| [sections.tsv](sections.tsv) | the 16 sections with their guides |
| [calculation/](calculation/) | the programs that calculate the 28 roots in his own layout and every other table, with the lists of what was looked at on the page |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, the first translation, the findings of both readers |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## What the calculation showed

- All 28 roots are right to the last of their twenty places, and the result is right to within one unit of its last decimal.
- Ten products in the root tables are wrong by 7 to 42 units of the twentieth place, and seven figures of the tests by one. None of this reaches the roots.
- The number of sides is written 800,335,168 in words; it is 805,306,368. In sixties it is right, and with that he calculates.
- In the list of roundings one number is a slip, 9 for 23.
- His correction of Abū al-Wafāʾ is right: the chord of half a degree is 0;31,24,56,58,36. The number that he blames is the sine of half a degree, which others had taken for the chord.

## Where the Arabic comes from

The manuscript Mashhad, Āstān-i Quds-i Raḍawī 5389, pages 1 to 56, in the facsimile published by Jan P. Hogendijk (2009); compared with the text of the manuscript Istanbul, Askerî Müze 756, as printed in 1953. Seventeen words come from there, where the manuscript in Mashhad has a gap. Punctuation and paragraphs are ours.

## Rights

The text is in the public domain. Where we hold rights, in the AI-produced translation, notes, tables, figures, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Arabic letters in `reader/sa-glyphs.tex` come from the font Amiri and stay under the SIL Open Font License 1.1 (its text stands in that file). In the glossary for the translator, the sentences of the old authors come from the texts of [OpenITI](https://github.com/OpenITI) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Generated under the coordination of Floris Alderliefste. Arabic text transcribed and compared, first glossary, first English translation: Google Gemini 4 Carbon (effort high). Tables, calculations, notes, glossary: Anthropic Claude Opus 5.6 (effort extra high). The two readings beside the Arabic: Claude Opus 5.6 (effort high). The English as it stands, figures, corrections, typesetting: Claude Opus 5.6 (effort max).
