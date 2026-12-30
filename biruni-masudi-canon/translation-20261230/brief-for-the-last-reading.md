# The last reading of al-Bīrūnī's *Canon of Masʿūd* before it is printed

The book: al-Bīrūnī, *al-Qānūn al-Masʿūdī*, written in Ghazna about 1030, all of astronomy in eleven treatises. The English was compared with the Arabic by other readers. Now it is read as a reader of the printed book will read it. You are the only one who reads your part at this stage.

**What to do.** Read your file `part_NN.txt` from the first line to the last (the Read tool in pieces, or `sed -n`). Every piece begins with its number in square brackets; `##` marks a heading; `note:` lines are the notes at the back of the book, with the words of the text they belong to. Letters in brackets, [AB], are points of a drawing. ⟨0;34⟩ is a number in sixties; the angle brackets are not printed. Tables and drawings are left out and stand between the pieces.

**What to report.** Everything that would stop, mislead, or misinform somebody who knows astronomy but no Arabic:
1. a sentence that contradicts its neighbor, a note, the geometry, or the calculation (north for south, greater for smaller, a wrong body, a missing "not");
2. a sentence that cannot be understood, or that can be taken in a wrong sense, or that does not follow from the one before;
3. a point or line whose letters do not fit the construction described;
4. a number that does not fit the numbers around it, or a unit that is missing or wrong (calculate when it takes a minute);
5. a technical word that is not the usual one or changes for no reason (the same thing under two names, two things under one name);
6. a name of a person, place, book, star, or month in two forms;
7. a mistake of grammar or spelling, a word left out or doubled (American spelling);
8. a note that is wrong, says nothing, or cannot be understood.

Do not report matters of taste, and do not smooth his way of speaking: he is dry, sharp, sometimes funny, and speaks of God, of stars that rule, of other peoples as a man of the year 1030 does. That stays. His own mistakes in arithmetic stay too when a note says so.

**Look at the Arabic before you propose another sense:**
`python -X utf8 see.py P0263 P0264` prints the Arabic, the English, and all notes of these pieces. (Note: a few English pieces in your file may differ from what this program prints. Then report the difference as a mistake of your file.)

**What to write.** `rows_NN.tsv` in the same folder, UTF-8, one line for each finding, five fields with tabs between them, no header:
number of the piece (263) ⇥ the exact words of your file (8 to 25 words, enough to find the place) ⇥ the words that should stand there (the same stretch, mended; `?` if you cannot say) ⇥ kind (sense, unclear, letters, number, word, name, grammar, note) ⇥ the reason in at most 25 words, with the Arabic words when they decide.
Write the rows in two or three portions while you read, and add to the file (do not hold everything back until the end). Be sparing: a finding you would not defend before the author stays out.

**At the end** answer in at most eight lines: how many rows; what you looked up; which pieces you did not read or did not understand, if any; names or words that ought to be made one over the whole book. Nothing else is needed. Change no other file. Start no helpers.
