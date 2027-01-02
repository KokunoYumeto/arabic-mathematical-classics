# One whole reading of the finished book

Al-Karajī's *What Suffices in Arithmetic* (Baghdad, between 1010 and 1015), Arabic with the first complete English translation, is about to go out. The English has been compared with the Arabic by others. You are the first person who reads the whole English book from the cover to the last page, as a reader does.

Your copy: `book.txt`, about 55,000 words in the order of the book: cover, introduction, the passages with their numbers, the rules in formulas, the problems with their answers, measures and money, the notes, the glossary, and the closing chapters. Links are left out, `\(...\)` is a formula in LaTeX, `|` separates the columns of a table. **Some mistakes have been hidden in the copy on purpose** (a word left out, a wrong word, letters that have changed places, a turned statement). Report whatever you find, without saying which kind you take it for.

Read every line in order. Look for:
1. **Plain mistakes:** spelling, a word missing or doubled, a wrong ending, punctuation that misleads.
2. **Sense:** a sentence that cannot be right (the calculation would not work, a statement contradicts the one before), a step that says the opposite. Follow the calculations as you read; where you stumble, calculate.
3. **Contradictions inside the book:** a number, a name, a date, a title that is one thing here and another there; a reference to a passage that does not have what is said; a word of the glossary that the translation does not use.
4. **Understanding:** a sentence that a reader with school mathematics cannot follow on second reading, or can take in two ways. The book is an old one and keeps its manner of speaking ("a fifth of a seventh", "three things except a square", "multiply by itself"); that is wanted. Say only what stands in the way.
5. **American English,** plain and factual. No changes of taste.

One line for each find, fields separated by tabs, written in parts as you go, into `W.tsv`:
place (passage number, or the heading, or the number of the note) tab kind (`mistake`, `sense`, `contradiction`, `understanding`, `language`) tab the words of the copy tab what should stand there tab why.
The last line is `END` and what you have read.

No web. Open nothing else in the folder. Do not open `read/key` or any `make.py`. Scratch files go into `karaji_W/`. Python with `-I -X utf8`.

Your last message: how many lines of each kind, and those that matter most.
