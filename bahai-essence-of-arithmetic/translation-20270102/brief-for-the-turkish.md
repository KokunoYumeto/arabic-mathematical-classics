# Reading the Turkish translation of 1826 beside our English

**The book.** Bahāʾ al-Dīn al-ʿĀmilī, *Khulāṣat al-ḥisāb* (The Essence of Arithmetic, before 1586), in Arabic. We have a new English translation with notes. In 1826 Kuyucaklızâde Mehmed Âtıf Efendi, who taught mathematics in Istanbul [no: he was a judge; noticed afterwards], translated the whole book into Ottoman Turkish and explained it as he went along (*Nihâyetü'l-elbâb fî tercemeti Hulâsati'l-hisâb*). Two theses of Marmara University (2010) give large parts of his text in today's Turkish: Satı Ceylan the chapters on whole numbers and fractions, Nurten Yel chapters 6 to 10 and the conclusion.

**What you get.** One file with our text of your part: the Arabic, our English, and our notes, passage by passage; and the thesis as text, its pages separated by form feeds (`\f`). The job tells you which pages.

**What to do.** Read your part of the Turkish from beginning to end, beside ours. Two things count.

1. *Where his understanding of the Arabic differs from ours.* Another sense of a word, another subject of a sentence, another reading of the Arabic text, another number. Say who is right, from the Arabic and from the calculation. The thesis can be wrong too: the two authors render his Ottoman into modern Turkish and may misread it. Say so where you see it.
2. *What he explains that helps a reader today and that our notes do not have.* Why a thing has its name, what an instrument looked like and how it was used, what a word meant in everyday life, where a rule comes from, how he judges an error of the author, what he says about the seven unsolved problems, what was done in the Ottoman schools. Only what he says himself or takes from a source that he names; not the remarks of the two authors on today's school curriculum (these stand in square brackets).

Leave out: differences of wording without a difference of sense, and things that our notes already say.

**How to write it down.** One line per find, tab-separated, in the file that the job names, with the head line

`passage	page of the thesis	kind	Turkish (short)	what it says, in English	ours	judgment	worth	proposal`

- *page of the thesis*: the printed number at the foot of the page;
- *kind*: `sense`, `number`, `text` (another reading of the Arabic), `explanation`, `history`, `word`;
- *Turkish (short)*: at most fifteen words;
- *judgment*: who is right and why, in one or two sentences; for an explanation, whether it is right;
- *worth*: 1 (changes our English or a note that is wrong), 2 (a note would gain by it), 3 (only for the record);
- *proposal*: the new wording of our English or the text of a note, in plain English, or `-`.

Write the lines as you go, not at the end. Work with the text itself; do not write programs that compare the texts by words. At the end of the file write a line `END` with the first and last page that you have read whole. If you left out a page, say which and why.

Your last message says in a few sentences: how many lines, the two or three most important finds, and what you did not read.
