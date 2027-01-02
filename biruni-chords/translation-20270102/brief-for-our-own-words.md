# Our own words in the book, checked

We publish al-Bīrūnī's book *On Finding the Chords in the Circle by the Properties of the Bent Line in It* (1027) in Arabic with the first complete English translation. Text and translation have been read by others. Now everything that is **ours** is to be checked: notes, formulas, tables, introduction, word list, and the pieces that we give from the other version of the book.

Folder: `chords/`. Your copy is the file in `read/third/` that your task names. **Your copy has mistakes hidden in it on purpose** (wrong numbers, wrong letters, turned statements, left-out words). Besides them there may be real ones; these matter to us most. Report every mistake in the same way, without saying which kind you take it for.

**Where things can be looked up**
- `read/third/text.txt`: our Arabic and our English, passages C001 to C249, without hidden mistakes. Letters of the figures: A ا, B ب, G ج, D د, E ه, Z ز, H ح, T ط, K ك, L ل, M م, N ن, S س, O ع, F ف, C ص, Q ق. The figures: `fig/drawn.json`, or quickly as a picture from the book `chords.pdf` (each figure stands beside its passage; do not take your text from this PDF, it is the unspoiled book).
- The shorter version, manuscript of Leiden: `read/leiden/L01.png` to `L42.png`, its 42 pages. Earlier readers wrote down what stands on them: `read/found/L_1.tsv`, `L_2.tsv` (HEAD headings with the authors' names, ONLY what only this version has, PAGE which of our passages stand on a page).
- Suter's German of 1910 with commentary, pp. 11-78: `read/old/suter/s01.png` to `s35.png`, two pages on each. Qurbānī 1976: `read/old/qurbani/q001.png` to `q302.png` (printed page p is q(p+14)). The Russian of 1987 with commentary: `read/old/rus/r12.png` to `r48.png` (double pages, commentary at the end). Hogendijk 2025: `sources/Biruni-Shanni.pdf` (pictures). al-Dimirdāsh 1965: `read/dimirdash/D032.png` and so on (named by printed pages). What earlier readers noted from these works, with page numbers: `read/found/O_1.tsv` to `O_4.tsv`, `D_1.tsv`, `D_2.tsv`.
- al-Bīrūnī's list of his works: `sources/sachau1878/chronologie.pdf`, sheets 44-50 are pp. XXXX-XXXXVI. Archimedes, *On Touching Circles*, last proposition: `sources/qurra1947/rasail.pdf`, sheets 95-102 (pp. 26-29 of the second treatise). Kahkeshani 2025: `kahkeshani_2025.pdf`.
- Our edition of his *Canon*, III 1 to III 4: `arabic.json` and `final.json`, keys `P0682` to `P0770` or the like.
- The state of our work with all dates and numbers: `STATUS.md`.

**How to check**
- A mathematical statement: derive it, or calculate it with numbers (Python, `python -I -X utf8`), for a real example with the letters of the figure. Not by its look.
- A statement about a book: look at the page that is named. If the page cannot be found with reasonable effort, say so.
- A reference to another passage: look whether that passage has what we say.
- A statement of general knowledge (dates of persons, propositions of Euclid and Ptolemy): from what you know for certain; if you are not certain, say that.
- The language: American English, plain and short. Tell us where a sentence can be misunderstood, is clumsy, or takes something for granted that a reader with school mathematics does not know. No changes of taste.

**Your list**, one line each, fields separated by tabs, written in parts as you go:
`place` (passage or line) tab `kind` (`wrong`, `doubtful`, `language`, `missing`) tab the words of your copy tab what should stand there tab how you know it (calculation, page).
The last line is `END` and what you have checked whole, and what you could not check.

No web. Do not open the folder `read/key` or `read/third/make.py`. Scratch files go into the folder that your task names.

Your last message: how many lines of each kind, and the five that matter most.
