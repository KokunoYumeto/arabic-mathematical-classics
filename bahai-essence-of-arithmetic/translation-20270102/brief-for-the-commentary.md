# What the author's pupil says

*The Essence of Arithmetic* (خلاصة الحساب) by Bahāʾ al-Dīn al-ʿĀmilī (1547 to 1621) is being edited in Arabic with an English translation. His pupil Jawād al-Kāẓimī wrote a commentary on it. You read one part of this commentary from beginning to end, for three uses: the word list of the edition (what each technical word meant to them, and why it is called so), the notes, and the correction of the Arabic text.

- Your part: `partN.txt`. It is the text of a modern printed edition after a machine reading of the scan, so there are wrong letters in every line; numbers and formulas are often spoiled. The words of the author stand in double brackets ((...)), the pupil's words outside them. Lines with (1), (2) and remarks like في «ك» or في «ص» are footnotes of the modern editors about their manuscripts.
- The author's text in numbered pieces: `units.tsv` (number, kind, page of the print of 1843, page of the print of 1812, Arabic).

Write into `found_N.tsv` (UTF-8, tabs between the columns, one line for each find):
number of the piece (U...) | kind | word or words of the author | what the pupil says, in English, complete and exact, in one to five sentences | his Arabic words for the decisive point, at most about 25, with the machine's mistakes repaired (mark with ⟦?⟧ what you are not sure of) | remark

Kinds:
- `word`: he explains what a word means, where it comes from, or why it is called so.
- `against`: he corrects, doubts, or limits what his teacher says, or says that something holds only in certain cases. These matter most: give his reason, and his mathematics so that it can be followed.
- `proof`: he proves a rule. One line for each rule: on what the proof rests (for instance Euclid VII 19), and its idea.
- `method`: he describes a method or an instrument that the author only names, or explains an obscure step.
- `text`: he mentions another reading of the author's text, or his own copy clearly has other words than units.tsv (not a mere fault of the machine).
- `fact`: something about the author, his books, other scholars, dates, places.
- `footnote`: a remark of the modern editors that gives a source or a fact worth checking.

Read everything in your part, also the long proofs. Say what stands there and not what you know from elsewhere; if a passage can't be made out, write a line that says so. Check his arithmetic where you can, and say in the remark if it comes out. Don't read other files of this folder tree and don't use the web. Write the file in parts as you go. At the end of the file comes a line `END`.
