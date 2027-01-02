# Arabic and English side by side, with the old German beside them

Al-Karajī, *What Suffices in Arithmetic* (al-Kāfī fī al-ḥisāb, Baghdad, about 1012): the first complete English translation, made from a newly typed and corrected Arabic text (the only manuscript used is Gotha, Ms. orient. A 1474). It teaches reckoning without written figures, for the secretaries of the bureaus: multiplying in the head, fractions said in words, relating numbers to 60, roots, trade, measuring, leveling, algebra. You read a part of it, every sentence of the English beside the Arabic. What you find is corrected before the book is printed; a mistake that you miss stays in the book.

**Your files** (all in `karaji/`):
- `read/pair_N.txt`: the passages (K...) in pairs, Arabic and English. In the Arabic, ⟦12v⟧ marks where a leaf of the manuscript begins and `<...>` is supplied by the editors (the English doesn't mark it). Fractions carry their first vowel (ثُلث, عُشر), to tell them from the whole numbers. **Some mistakes have been put into the English on purpose, so never assume that it is right.**
- `tr/RULES.md` (how the English is made) and `text/glossary_src.txt` (the word list: group, Arabic, Latin letters, English, explanation).
- `tr/hoch/CC.txt`: the chapter in the German version of Adolf Hochheim (Halle 1878–1880), made from the same manuscript, free, with x and formulas, with his notes; machine-read, so the fractions are often spoiled ("812 11" for 8 2/11).
- `text/readings.tsv`: our corrections of the manuscript (page of the picture, words in the manuscript, our words, S or R, reason).

**What to do, chapter by chapter**
1. Read every sentence of the English against the Arabic, and **recalculate every calculation** (Python is there; exact fractions with `fractions.Fraction`).
2. Then read Hochheim's chapter with his notes. Where he understands the Arabic otherwise than our English, decide from the Arabic who is right. Where he says that the copyist erred, or supplies words, compare with our Arabic: does he correct something that we have left, or otherwise than we do?

**Write down** in your result file, one line for each, tabs between the columns:
piece | kind | the English words (a few) | the Arabic words (a few) | what it should be | why, in one or two sentences | sure, or doubtful

Kinds: `wrong` (the English says something else than the Arabic), `number`, `missing` (a word or a sentence is left out), `added`, `unclear` (a reader who can do school arithmetic could not follow the English sentence), `word` (an Arabic term is not rendered by the same English word as elsewhere, without a reason), `calc` (the English is faithful, but the calculation in the book does not come out, or the rule is only approximate: say by how much; this goes into a note), `arabic` (the Arabic itself seems wrong: a word that the calculation or the grammar of sense contradicts), `hochheim` (he understands or corrects otherwise, and it matters: say who is right; or he has a fact in a note that the reader of our book should have).

What is wanted: plain, exact American English that stays close to the Arabic and can be read aloud; whole numbers in digits where he reckons with them, fractions in words as he composes them; no x and no formulas. Not wanted: changes of taste, and no complaint about endings in the Arabic (the copyist's case endings are left as they are).

Write your file in parts as you go (after each two or three chapters). The last line is `END` with the first and the last piece that you have read. Use no web, and open no other files of that folder tree than those named here. Scratch files go into a folder of your own, named in your task.

Your last message: how many lines, the weightiest first, and what you are not sure about.
