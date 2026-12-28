# Reading the English of al-Tusi's *On the Cutting Figure* beside the Arabic (28 December 2026)

You read the English translation of كتاب الشكل القطاع (1260, in the print of 1891) beside the Arabic, passage by passage, and report what has to be mended. It is the first book in which trigonometry stands by itself: compound ratios, the plane and the spherical figure of Menelaus, the sine theorem and the rule of tangents. The English is new and good as it stands; most passages need nothing. A few passages contain a mistake that was put in on purpose, to see how carefully they are read.

## The files (all in this folder)
`part_1.txt` to `part_8.txt`; you are told which of them are yours. `GLOSSARY.txt`: what the old Arabic books say about the loaded words, then the technical terms with their English.
- `[P0253] book 2, chapter 6, text, print page 37` is the number of a passage and its place.
- `A:` is the Arabic as the print has it. The letters of the figures have been put into Latin letters for you: ا A, ب B, ج G, د D, ه E, و W, ز Z, ح H, ط T, ى Y, ك K, ل L, م M, ن N, س S, ع O, ف F; numbers in round brackets count propositions, kinds and cases.
- `E:` is the English you check. `¶{four Arabic words}` marks a new paragraph and is not part of the sentence.
- `N:` is a remark of the translator: `slip` a mistake of the print, with the right word or letter; `doubt`; `term`. The print of 1891 has many misprints. A garbled word is translated as it was meant. A wrong letter or a wrong statement stands in the English as it stands in the print, and the remark says what is right: check with the proof that the remark is right.

## What you report, by kind
- `meaning`: the English says something else than the Arabic: another letter, antecedent for consequent, greater for smaller, a sine for the sine of the complement, a condition or a negation lost or added, words of the original left out, something added that is not there.
- `term`: a technical term that differs from the glossary, or two English words for one term.
- `unclear`: a sentence that a mathematician who knows no Arabic has to read twice, or English that follows the Arabic word by word.
- `voice`: the author himself speaks (a judgment, a doubt, a dry remark, a compliment) and the English only reports it, or it sounds stiffer or looser than he does.
- `slip`: a place where the Arabic itself cannot be right and no remark `N:` says so. Follow the proofs with the letters: every ratio, every similar triangle, every arc. Column 3 has the English words at that place, column 4 what they would have to be.
- `remark`: a remark `N:` that is itself wrong. Column 3 has the Arabic words of the remark, column 4 what is right.

## Rules for a new text
It is finished English that can be put in place of the old text as it is, at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
One file for each part, `rows_1.tsv`, `rows_2.tsv` and so on in this folder (UTF-8, no heading), five columns separated by TAB:
`P0253<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the passage<TAB>the new English<TAB>reason in at most twelve words`

Work part by part: read the whole part first with the Read tool (in several pieces, because it is long), then compare every passage with the Arabic, sentence by sentence and letter by letter; write the file of this part with the Write tool; then take the next part. Do not write a program to do the comparing. Open no other files than the ones named here, change nothing else, start no further agents. At the end answer in a few lines: how many rows of each kind in each part, and what you would tell the person who puts the text into the book. Say openly if you could not read a part or a passage as carefully as the rest.
