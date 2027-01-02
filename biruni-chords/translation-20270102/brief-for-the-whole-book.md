# One whole reading of the finished book

Al-Bīrūnī's *On Finding the Chords in the Circle* (1027), Arabic with the first complete English translation, is about to go out. The English has been compared with the Arabic by others. You are the first person who reads the whole English book from the cover to the last page, as a reader does.

Your copy: `book.txt`, about 41,000 words in the order of the book: cover, introduction, the passages with their numbers, the pieces from the shorter version (L1 to L21), the rules in formulas, the table of the proofs, the notes, the glossary, and the closing chapters. Links are left out, the letters of the figures are capitals, `<...>` marks words supplied by us, `\(...\)` is a formula in LaTeX. **Some mistakes have been hidden in the copy on purpose** (a letter, a word left out, a turned statement, a wrong word). Report whatever you find, without saying which kind you take it for.

Read every line in order. Look for:
1. **Plain mistakes:** spelling, a word missing or doubled, a wrong ending, punctuation that misleads.
2. **Sense:** a sentence that cannot be right (the proof would not work, a statement contradicts the one before, a letter does not fit), a step that says the opposite. Follow every proof in your head as you read; where you stumble, draw the figure or calculate.
3. **Contradictions inside the book:** a number, a name, a date, a page, a title that is one thing here and another there; a reference to a passage that does not have what is said; a word of the glossary that the translation does not use.
4. **Understanding:** a sentence that a reader with school mathematics cannot follow on second reading, or can take in two ways. The book is an old one and keeps its manner of speaking ("AB times BG", "the surface", "we take it as common"); that is wanted. Say only what stands in the way.
5. **American English,** plain and factual. No changes of taste.

One line for each find, fields separated by tabs, written in parts as you go, into `W.tsv`:
place (passage number, or the heading) tab kind (`mistake`, `sense`, `contradiction`, `understanding`, `language`) tab the words of the copy tab what should stand there tab why.
The last line is `END` and what you have read.

No web. Open nothing else in the folder except, where a sentence about the Arabic is in question, `text/arabic.tsv` (letters in braces). Do not open `read/key` or any `make.py`. Scratch files go into `chords_W/`. Python with `-X utf8`.

Your last message: how many lines of each kind, and those that matter most.
