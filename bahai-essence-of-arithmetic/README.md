# بهاء الدين العاملي · Bahāʾ al-Dīn al-ʿĀmilī, *The Essence of Arithmetic* (خلاصة الحساب, before 1586)

> **How the English was checked.** Claude Opus 5.6 (effort max) made it from the Arabic in January 2027. The Arabic had been settled before from the print of 1843, two old manuscripts, and the commentary of the author's pupil. Seven other readers then went through the English: two beside the Arabic, one beside the German, the French, and the English summary, and three beside the Turkish (Claude Opus 5.6, effort high), and one for the calculations in the notes and the proofs (Claude Opus 5.6, effort max). Into four of the copies eight mistakes each had been put on purpose, to measure how closely they were read, and all 32 were found. The chapter on the seven problems was written anew after that, and with all new and changed notes it was read once more, with five more hidden mistakes, which were found as well. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/arabic-mathematical-classics/issues).

[PDF, Arabic and English](../bahai-essence-of-arithmetic-ar-en.pdf), 88 pages

Is one a number? How does one test a long multiplication in a moment? How high is a mountain, and how deep is a basin in which a spear leans over? Bahāʾ al-Dīn al-ʿĀmilī (1547–1621), jurist, poet, and mathematician in Isfahan, put the whole art of reckoning into a small book, from adding to equations of the second degree. Students from Istanbul and Cairo to India learned from it until the nineteenth century. At the end he sets down seven problems on which, he says, the sages had spent their thoughts in vain. One of them asks for a cube that is the sum of two cubes, half a century before Fermat wrote his famous remark about it.

Here the book is complete in Arabic and English, with 183 notes (six of them after notes that the author himself wrote in the margin), a glossary of 104 words, all calculations set as in the old print, drawings after an old manuscript, and a chapter on what is known of the seven problems today, with proofs.

Some places to begin with:

| Passages | |
|---|---|
| 3 | What a number is, and whether one is a number |
| 11 | The balance: testing a calculation by casting out nines |
| 22–33 | Twelve ways to multiply quickly in one's head |
| 36 | Multiplication in a net |
| 64–66 | How two wrong guesses lead to the right number |
| 85–95 | Canals, mountains, rivers, and wells, with a level, a mirror, and an astrolabe |
| 103–108 | The six kinds of equations, each with a problem from life. To the first the author wrote another in his margin, on two birds and a gazelle; it is in the notes |
| 121–153 | Nine problems, each solved in several ways: the pipes, the fish, the spear in the basin |
| 154–162 | The seven problems that nobody had solved |

## Who worked on this text before

G. H. F. Nesselmann published the Arabic with a German translation and notes ([Berlin 1843](https://archive.org/details/essenzderrechenk00amil)); our Arabic text and our English rest on his work. Aristide Marre turned the German into French ([1846](http://www.numdam.org/item/NAM_1846_1_5__263_0/), again in 1864). Rūshan ʿAlī printed the Arabic with a Persian paraphrase ([Calcutta 1812](https://archive.org/details/10249320bsb)), and from his explanations Edward Strachey wrote a summary in English ([1816](https://archive.org/details/asiaticresearche121816cal)), which has the chapter on algebra and the seven problems nearly whole. Kuyucaklızâde Mehmed Âtıf translated the book into Ottoman Turkish with explanations (1826); G. P. Matvievskaya, Dzh. Kh. Ibadov, and Z. I. Sadritdinova translated it into Russian (Tashkent 1992). We read the German, the French, the English summary, and the published parts of the Turkish beside ours. More names stand in the book. A complete translation into English is not known to us; searched on 2 January 2027.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 162 passages: number, pieces of the working text, Arabic, English. `@figure:…` stands where a calculation or a drawing stands |
| [arabic.tsv](arabic.tsv) | the Arabic text in its 237 pieces, with the pages of the prints of 1843 and 1812 |
| [figures/figures.py](figures/figures.py) | the 22 calculations and drawings |
| [notes.tsv](notes.tsv) | 183 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 71 places where our text differs from the print of 1843, with the witnesses |
| [manuscripts/](manuscripts/) | what two manuscripts of Columbia University have at every place where they differ from the print, and the wrong words that had been put into the readers' copies |
| [glossary.tsv](glossary.tsv) | 104 words |
| [sections.tsv](sections.tsv) | the 41 sections with their guides |
| [calculation/](calculation/) | the programs for the seven problems |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20270102/](translation-20270102/) | how the English was made: instructions, and the findings of all readers |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, `chapters.tex`, and `backmatter.tex`.

## What the calculation showed

- All examples of the book come out. In the table of the square root the print of 1843 has one wrong number (65 for 25); the manuscript MS Or 33 has it right.
- One rule is wrong: the second one for the volume of a sphere (passage 81). His pupil already said so, and the note gives the right one.
- Of the seven problems three have no answer in whole numbers or fractions (the second, the fourth, the sixth), three lead to equations of the third and fourth degree (the first, the third, the fifth), and the seventh has endlessly many answers, the simplest of them the square of 34/15.

## Where the Arabic comes from

The print of G. H. F. Nesselmann, Berlin 1843, typed from the pictures of its pages, in his spelling. It was corrected from the manuscripts New York, Columbia University, [MS Or 33](https://archive.org/details/ldpd_13604105_000) and [MS Or 58](https://archive.org/details/ldpd_13892528_000), from the author's words in the commentary of his pupil Jawād al-Kāẓimī, and from the edition of Jalāl Shawqī (Aleppo 1976). The print is changed where at least two of the three older witnesses agree against it and the change touches the sense or the grammar, and where it has a plain misprint. Every change is in `readings.tsv`.

## Rights

The text is in the public domain. Where we hold rights, in the AI-produced translation, notes, drawings, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Arabic letters in `reader/sa-glyphs.tex` come from the font Amiri and stay under the SIL Open Font License 1.1 (its text stands in that file).

Arabic typed from the print: Anthropic Claude Sonnet 5.6 (effort medium). Manuscripts compared: Claude Opus 5.6 (effort medium). Commentary of the pupil read, translation read beside the Arabic, the older translations, and the Turkish: Claude Opus 5.6 (effort high). Text, English, notes, glossary, calculations, drawings, typesetting, and the reading of notes and proofs: Claude Opus 5.6 (effort max).
