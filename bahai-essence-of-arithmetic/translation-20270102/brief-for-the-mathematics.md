# The mathematics of the notes

`copy_d.txt` has the notes to a translation of *The Essence of Arithmetic* by Bahāʾ al-Dīn al-ʿĀmilī (before 1586) and a chapter of our own on the seven problems of its conclusion. Each note has the number of the passage, the words of the English on which it hangs, and the note itself, with formulas in LaTeX. The translation is in `copy_c.txt`, in numbered passages. Some mistakes have been put into both copies on purpose, and there may be real ones.

1. Check every formula and every number of the notes: does it hold, and does it say the same as the passage to which it belongs? Work out every example. You may use Python.
2. Check the chapter on the seven problems line by line, above all the two proofs by descent (the second and the sixth problem): is every step true, is something missing, can a reader with school algebra and a little number theory follow it? Check the numerical answers, the claim that square roots alone do not lead to the answer of the first problem for the given number 30 nor to that of the third, the count "fourteen kinds" for al-Khayyām, and the argument that the seventh has infinitely many solutions.
3. Check what the notes say about history as far as you know it well (Euclid's propositions, Archimedes, Fermat, Euler, Ferrari, al-Khayyām, Diophantus, the Nine Chapters, words that came into European languages). Say how sure you are.
4. Tell where a note is hard to understand.

Write your finds into `found_d.tsv` beside it, UTF-8, tabs between the columns, one line for each find:
passage or problem | our words or formula | what is wrong or unclear, with the calculation | proposal | how sure

Use no web and no other files of this folder tree besides these two. Write the file in parts as you go and end it with a line END. Then tell me in a few lines how many finds there are and which are the weightiest.
