# Our own words in the book, checked

We publish al-Karajī's *What Suffices in Arithmetic* (al-Kāfī fī al-ḥisāb, Baghdad, between 1010 and 1015) in Arabic with the first complete English translation. Text and translation have been read by others. Now everything that is **ours** is to be checked: notes, formulas, tables, introduction, headings, word list, the pages on earlier work and on how the edition was made.

Folder: `karaji/`. Your copy is the file in `read/third/` that your task names. **Your copy has mistakes hidden in it on purpose** (wrong numbers, wrong signs, turned statements). Besides them there may be real ones; these matter to us most. Report every mistake in the same way, without saying which kind you take it for.

**Where things can be looked up**
- `read/third/text.txt`: our Arabic and our English, passages 1 to 379, without hidden mistakes.
- `tr/hoch/CC.txt`: Hochheim's German of 1878 to 1880, chapter by chapter, with his notes (machine-read; fractions spoiled); `tr/hoch/00.txt` his introduction on the author and the manuscript.
- `text/readings.tsv`: the 222 places where we depart from the manuscript. `calc/calculations.tsv`: all calculations of the book, done again.
- `lit/BATTI.md`: al-Battī and the vizier Fakhr al-Mulk, from the chronicles, with pages. `STATUS.md`: dates and numbers of our work.
- `sources/lit/mh_sphere.txt`: Mawaldi on the volume of the sphere in Arabic mathematics. `sources/lit/hoyrup_diluted.txt`: Høyrup's article (encoding cp1252).
- Our other editions, for what the notes say of them: al-ʿĀmilī, *Essence of Arithmetic*: `../bahai/tr/en_a.txt` to `en_d.txt`; al-Bīrūnī, *On Finding the Chords in the Circle*: `../chords/tr/en_1.txt` to `en_6.txt` (passages C001 and so on); al-Khwārizmī, *Algebra*: `en3.json`, key `ara`; the *Nine Chapters* with Liu Hui's commentary: `text.tex` (search for "gold ball").
- The pictures of the manuscript: `ms/gotha/G010.jpg` (leaf 1v) to `G141.jpg` (leaf 67r); the leaf of picture n is (n-7)/2 for odd n (front), (n-8)/2 for even n (back). The title page is G009.

**How to check**
- A mathematical statement: derive it, or calculate it with numbers (`python -I -X utf8`). Not by its look.
- A statement about a book: look at the place. If it cannot be found with reasonable effort, say so.
- A reference to another passage: look whether that passage has what we say.
- A statement of general knowledge (dates of persons, propositions of Euclid and Ptolemy): from what you know for certain; if you are not certain, say that.
- The language: American English, plain and short. Tell us where a sentence can be misunderstood, is clumsy, or takes something for granted that a reader with school mathematics does not know. No changes of taste.

**Your list**, one line each, fields separated by tabs, written in parts as you go:
`place` tab `kind` (`wrong`, `doubtful`, `language`, `missing`) tab the words of your copy tab what should stand there tab how you know it (calculation, page).
The last line is `END` and what you have checked whole, and what you could not check.

No web. Do not open the folder `read/key` or `read/third/make.py`, and do not take your text from the finished book (`../small/karaji/`). Scratch files go into the folder that your task names.

Your last message: how many lines of each kind, and the five that matter most.
