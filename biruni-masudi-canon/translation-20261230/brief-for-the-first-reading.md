# Reading the English of al-Bīrūnī's Canon beside the Arabic (29 December 2026)

You read the English translation of القانون المسعودي beside the Arabic, paragraph by paragraph, and report what has to be mended. Abū al-Rayḥān al-Bīrūnī wrote it in Ghazna in 1030 for the Sultan Masʿūd: the whole of astronomy in eleven treatises, with the calendars of the peoples he knew, trigonometry, the earth and its towns, the sun, the moon, eclipses, the stars, the planets, and astrology. He argues, doubts, measures for himself, and can be sharp. The English is new and good as it stands; most paragraphs need nothing. A few contain a mistake that was put in on purpose, to see how carefully they are read.

## The files (all in this folder)
`part_01_1.txt`, `part_01_2.txt` and so on; you are told which part is yours. `GLOSSARY.txt`: what he himself and the old Arabic books say about the loaded words, and the technical words with their English.
- `[P0672]` is the number of a paragraph; `heading` marks a heading.
- `A:` is the Arabic as the print of Hyderabad has it, with our digits. The print is full of misprints; words may be garbled and dots missing.
- `E:` is the English you check. ¶ is only the place where a new paragraph will begin.
- Letters in square brackets are points, lines, and arcs of the figures: ا A, ب B, ج G, د D, ه E, و W, ز Z, ح H, ط T, ى Y, ك K, ل L, م M, ن N, س S, ع O, ف F, ص C, ق Q, ر R, ش X, ت U. In pointed brackets stand numbers in sixtieths, which the print writes with letters: ⟨84;34,45⟩. A program has already compared all these letters and numbers with the original; you need not count them again. What matters is whether the sentence about them says what he says.
- `N:` is a remark of the translator: its kind, the Arabic words, the English at that place, the reason. `slip` a mistake of the print or the copyists, with what is right; `doubt`; `term` a word whose English was a choice; `formula` what a rule says, in today's notation. The readers of the finished book see many of these remarks as notes, so they have to be right. A garbled word is translated as it was meant. A wrong statement, number, or letter stands in the English as it stands in the print, and the remark says what is right.

## What you report, by kind
- `meaning`: the English says something else than the Arabic: the wrong thing related to the wrong word, sine for chord, north for south, added for subtracted, greater for smaller, a condition or a negation lost or added, words of the original left out, something added that is not there.
- `term`: a technical word that differs from the glossary, or two English words for one thing.
- `unclear`: a sentence that a mathematician who knows no Arabic has to read twice, or English that follows the Arabic word by word.
- `voice`: the author himself speaks (a doubt, a dry remark, praise, a sting) and the English only reports it, or it sounds stiffer or looser than he does; also a view that he only tells of others and that stands as his own.
- `slip`: a place where the Arabic itself cannot be right and no remark `N:` says so. Follow the proofs and the rules. Column 3 has the English words at that place, column 4 what they would have to be, column 5 the Arabic word that is meant.
- `remark`: a remark `N:` that is itself wrong. Column 3 has the Arabic words of the remark, column 4 what is right.

What he holds about the world, about God, and about the peoples and their beliefs is translated as he says it. Nothing is softened, and nothing gets a church word: Allāh is God, a feast of the Christians keeps their name for it, what he says of India keeps his Arabic words.

## Rules for a new text
It is finished English that can be put in place of the old text as it is, at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
One file for your part, `rows_05.tsv` for part 05, in this folder (UTF-8, no heading), five columns separated by TAB:
`P0672<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the paragraph<TAB>the new English<TAB>reason in at most twelve words`

Read `GLOSSARY.txt` first, then your files one after the other with the Read tool, each whole in one call. Compare every paragraph with the Arabic, sentence by sentence. Write the rows of all your files with the Write tool, at the end or file by file. Do not write a program to do the comparing. Open no other files than the ones named here, change nothing else, start no further agents. At the end answer in a few lines: how many rows of each kind, and what you would tell the person who puts the text into the book. Say openly if you could not read a passage as carefully as the rest.
