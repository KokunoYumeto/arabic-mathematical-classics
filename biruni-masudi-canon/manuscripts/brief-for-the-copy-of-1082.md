# The Arabic text of al-Bīrūnī's Canon beside the oldest copy, line by line

We edit al-Bīrūnī's *al-Qānūn al-Masʿūdī* (Ghazna, about 1030). Our Arabic follows the print of Hyderabad (1954 to 1956) and the manuscript of 1108 (Paris). Both can have lost or changed the same words, and nobody would see it. **Oxford, Bodl. Or. 516** was copied in 1082, about thirty years after his death, and compared with his own copy. It is the best witness there is. It has been looked up only in single places so far. Now it is read as a whole.

**Your part:** `in_NAME.txt` in this folder (whole/): the passages with our Arabic (AR) and the English (EN).
**A leaf:** `python.exe -X utf8 look.py o LEAF OUTFOLDER [x0 y0 x1 y1]` makes a picture of leaf 45a or 45b and prints its path; open it with Read. The last four numbers cut out a part (0 to 1). Two halves of a page (`0 0.05 0.78 0.55` and `0 0.45 0.78 0.97`) are well readable. OUTFOLDER: `whole_NAME`. Fixed points: leaf 20a = page 151 of the print, 42a = 192, 60a = 285, 91a = 403, 120a = 516, 150a = 695 (it can be off by two leaves; the chapter titles help).

**Lost leaves:** some leaves of this copy are missing: between 11b and 12a, between 43b and 44a (passages 589 to 602), and between 121b and 122a (treatise 5 from chapter 4 to the end). If your part runs into such a gap, say in `leaves_NAME.tsv` which passages are missing, and go on after it.

**Do not compare files.** The Arabic of your part may hold a few mistakes that stand nowhere else, put there to see how closely the leaves are read. Only the pictures tell.

**How to work:** begin with the first passage and go through the leaves line by line, your Arabic beside the picture, to the last passage. Tables are left out. Read what stands there, not what you expect. Points of drawings have a stroke over them. Numbers stand in letters (abjad) or in Indian figures.
What counts: words that are missing in our text or in the copy; another word that changes the sense; another number; other letters of a point; not, and, or, only. What does not count: spelling (ى ي, ة ه, hamza, dots left out), و for ف, forms of blessings, a synonym that changes nothing in the English, line fillers.

**Write** `out_NAME.tsv` in this folder, UTF-8, tabs, one line for each difference that counts, appended after every leaf or two:
`passage  leaf and line (like 45b, l. 7)  our words (with one or two before and after)  the words of the copy, exactly  verdict  what changes in the English (at most 30 words; empty if nothing)`
Verdict: **O** the copy is better (it fills a gap, mends the sense or the number), **U** ours is better (the scribe slipped), **=** both can stand and mean different things, **?** not readable.
Calculate when it takes a minute. Do not force the copy to say what our text says.

Also `leaves_NAME.tsv`: leaf, first passage, last passage, read whole (yes, or what not).
Change nothing else, use no website, start no helpers. Your answer: leaves read; number of lines for each verdict; the finds that change the sense; what you could not read. At most 12 lines.
