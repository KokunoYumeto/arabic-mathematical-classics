# البيروني · al-Bīrūnī, *The Canon of Masʿūd* (القانون المسعودي, about 1030)

> **How the English was checked.** OpenAI GPT-6.2 Sol (reasoning effort max) translated the whole book from the Arabic in December 2026. Seventeen readers, Claude Opus 5.6 (effort medium), read the English beside the Arabic; 138 mistakes had been hidden in their copies to measure the reading, and they found 133. Forty-five more (effort high) compared the Arabic text and the 85,261 cells of the tables with a manuscript of 1108, and forty-two (effort medium) compared the text line by line with the copies of 1082 and 1167. Claude Opus 5.6 (effort max) decided every finding, calculated the examples and the tables again, drew the figures, and revised the English. Ten readers went through the finished English once more. No person has checked all of it yet. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues).

[PDF, Arabic and English](../biruni-canon-of-masud-ar-en.pdf), 1,293 pages · [PDF, English alone](../biruni-canon-of-masud-en.pdf), 758 pages

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/al-Biruni_The_Canon_of_Masud_Arabic_and_English.epub) (EPUB, 8.3 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/al-Biruni_The_Canon_of_Masud_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

About 1030 al-Bīrūnī dedicated to the sultan of Ghazna a book on astronomy that draws on Greek, Indian, Iranian, and Islamic sources: eleven treatises, 516 tables, 287 drawings. He reports what others measured and what he measured himself, gives reasons for his calculations, and says where he does not know. This is, as far as we could find, the first complete English translation.

Some places to begin with (the numbers are those of the passages; they stand at the left of the text):

| Passages | |
|---|---|
| 264–267 | Does the earth turn? The reasons of an astronomer who held that it does, and what al-Bīrūnī calculates against them |
| 738–752 | Twelve problems to which the trisection of an angle can be reduced |
| 768–770 | The circle between two polygons with 180 sides |
| 817–821 | A sine between two rows of the table, with the differences of the differences |
| 932–933 | The slant of the ecliptic, measured in Khwarazm and in Ghazna |
| 1273–1276 | The size of the earth from the height of one mountain |
| 1501–1508 | How long is a year? 23 observations of the autumn equinox, from Hipparchus to his own |
| 1518–1541 | The sun's apogee moves |
| 1654–1701 | Eclipses of the moon from Babylon in 721 BC to his own at Balkh in 1030. We calculated all fifteen in the book again: thirteen of his times are within 26 minutes of ours ([eclipses-of-the-moon.tsv](eclipses-of-the-moon.tsv)) |
| 2100–2220 | A catalog of 1,029 stars, with the magnitudes of Ptolemy and of al-Ṣūfī |
| 2453–2457 | Why the planets turn back |

## Who worked on this book before

The whole book exists in Russian: *Kanon Masʿuda*, by P. G. Bulgakov, B. A. Rosenfeld, A. Akhmedov, and others (Tashkent 1973 and 1976), and, by the account of Jan Hogendijk ([2024](https://biruni-meros.uz/index.php/meros/article/download/5/8)), in Uzbek. Parts of it: treatise 3 in German, by Carl Schoy (1927), with three chapters more in *Isis* 5 ([1923](https://doi.org/10.1086/358120)); treatise 8 in English, by Norzakiah Saparmin (*Al-Bīrūnī's Treatise on Eclipses*, Kuala Lumpur 2014); chapter 6 of treatise 10 in French, by Guillaume Loizelet ([2021](https://theses.hal.science/tel-03620292v1)). E. S. Kennedy gave the contents of all chapters in English ([1971](https://doi.org/10.1163/2589997x-0240104010)). [Source Library](https://sourcelibrary.org/book/al-biruni-canon-masudicus-1108) has the manuscript of 1108 with an AI translation of 22 of its pages. We read the Russian of treatises 6 to 11 (Rosenfeld and Akhmedov, 1976) beside our English from beginning to end, and Schoy's article of 1923. The first volume of the Russian translation and the other works we could not see. If you have one of them at hand and find a place where it understands the text better, please tell us. The book has a page with more titles.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 2,835 pieces of the text in order: number, treatise, chapter, page of the print, kind, Arabic, English. `[AB]` are points of a drawing, `⟨23;35⟩` numbers in sixties |
| [tables.json](tables.json) | the 516 tables, cell by cell, in the Arabic letters and in English, with remarks |
| [table-readings.tsv](table-readings.tsv) | the 4,755 cells in which the print or the manuscript of 1108 differs from our tables |
| [drawings.json](drawings.json) | the 287 drawings: lines and points as they were calculated, and what the print has otherwise |
| [notes.tsv](notes.tsv) | 1,315 notes, with the words to which they belong; the formulas are in LaTeX |
| [readings.tsv](readings.tsv) | 2,694 places where the copies differ or are wrong |
| [eclipses-of-the-moon.tsv](eclipses-of-the-moon.tsv) | every dated eclipse of the moon: the day in our calendar, his time, and the calculated one |
| [glossary.tsv](glossary.tsv) | 185 rows of words: one English for every word of astronomy |
| [his-own-words.tsv](his-own-words.tsv) | 143 sentences in which al-Bīrūnī explains a word himself |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [text/](text/), [method/](method/) | the print as it was typed, page by page, before anything was corrected, and how that was done |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, first translation, briefs for the readers, their findings, the reading beside the Russian translation, all changes |
| [manuscripts/](manuscripts/) | what the readers found in the copies of 1082 and 1167, place by place |

To translate the book into another language, start from `passages.tsv`, `tables.json`, and `notes.tsv`. Build a list of words first; `his-own-words.tsv` tells what he means by them. Translate from the Arabic, with the English beside it. In the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `front.tex`, and `back.tex`.

## What came out of the tables

- The sines are right: none of the 360 is further than four units of the fourth place in sixties from the true value.
- All copies go back to one manuscript that already had mistakes. In the print and in the copies of 1108 and 1167 the same columns stand a line too low, for example the equation of Saturn from 152 to 180 degrees.
- Of 1,025 longitudes in the catalog of stars 957 are Ptolemy's with 13 degrees added. The rank that he gives to every star in the order of longitude corrects 60 of them against the copies.
- With the longitudes of the towns, the local times of the 23 equinoxes turn out to be round hours, and all weekdays and dates are right.

## Where the Arabic comes from

The print of Hyderabad (Dāʾirat al-Maʿārif al-ʿUthmāniyya, three volumes, 1954 to 1956), compared line by line with the manuscripts Paris, Arabe 6840 (1108), the whole; Oxford, Bodl. Or. 516 (1082), treatises 1 to 6; and Berlin, Ms. or. quart. 1613 (1167), the rest and what is lost in Oxford. The introductions and notes of the editors are not reproduced, and no pictures of manuscripts.

## Rights

**The Arabic text.** Al-Bīrūnī died about 1050. His words are in the public domain, and printing them from manuscripts in 1954 to 1956 gave nobody a right in them that still lasts. What the editors of the print added is left out: the introductions, the footnotes with their variants, and the corrections in brackets. The text was compared line by line with manuscripts of 1082, 1108, and 1167, and [readings.tsv](readings.tsv) names the source of every word in which it leaves the print. In the European Union a critical edition of a work in the public domain can be protected for at most thirty years after it appears ([Directive 2006/116/EC](https://eur-lex.europa.eu/eli/dir/2006/116/oj), article 5), here until 1986. No picture of the print or of a manuscript is reproduced.

**Our part.** Where we hold rights, in the AI-produced translation, notes, tables, drawings, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Arabic letters in `reader/sa-glyphs.tex` come from the font Amiri and stay under the SIL Open Font License 1.1 (its text stands in that file).

Arabic text typed by Anthropic Claude Opus 5.6 and Claude Sonnet 5.6 (effort low), differences settled by Claude Opus 5.6 (effort medium). First English translation: OpenAI GPT-6.2 Sol (reasoning effort max). Readings of the English: Claude Opus 5.6 (effort medium). Comparison with the manuscript of 1108, tables, first form of the drawings: Claude Opus 5.6 (effort high). Copies of 1082 and 1167: Claude Opus 5.6 (effort medium). Decisions, revision of the English, notes, words, calculations, drawings, and typesetting: Claude Opus 5.6 (effort max).
