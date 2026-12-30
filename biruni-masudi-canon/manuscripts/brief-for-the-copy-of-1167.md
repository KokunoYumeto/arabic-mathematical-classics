# The Arabic text of al-Bīrūnī's Canon beside the copy of 1167, line by line

We edit al-Bīrūnī's *al-Qānūn al-Masʿūdī* (Ghazna, about 1030). Our Arabic follows the print of Hyderabad (1954 to 1956) and the manuscript of 1108 (Paris). Both can have lost or changed the same words, and nobody would see it. **Berlin, Ms. or. quart. 1613** was copied in 1167, the whole work, from another line of copies than these two. For the parts below it is the only third witness there is. In one place it had a whole clause that the two others had lost. It has been looked up only in single places so far. Now it is read as a whole. Up to image 244 the hand is careful, with dots and vowels; from treatise 7 (image 245) on a second hand writes, less careful: it skips words and lines more often, and then our text is right.

**Your part:** `in_NAME.txt` in this folder (whole/): the passages with our Arabic (AR) and the English (EN).
**An image:** `python.exe -X utf8 look.py b IMAGE OUTFOLDER [x0 y0 x1 y1]` makes a picture of image IMAGE (1 to 491) and prints its path; open it with Read. The last four numbers cut out a part (0 to 1). Look at one whole image first and see how the pages lie on it; then take halves or thirds, so that the letters are well readable. OUTFOLDER: `whole_NAME`. Fixed points: image 60 = page 166 of the print, 130 = 375, 200 = 589, 301 = 910, 360 = 1094, 420 = 1290, 480 = 1465 (it can be off by two images; the chapter titles help).

**Do not compare files.** The Arabic of your part may hold a few mistakes that stand nowhere else, put there to see how closely the leaves are read. Only the pictures tell.

**How to work:** begin with the first passage and go through the leaves line by line, your Arabic beside the picture, to the last passage. Tables are left out. Read what stands there, not what you expect. Points of drawings have a stroke over them. Numbers stand in letters (abjad) or in Indian figures.
What counts: words that are missing in our text or in the copy; another word that changes the sense; another number; other letters of a point; not, and, or, only. What does not count: spelling (ى ي, ة ه, hamza, dots left out), و for ف, forms of blessings, a synonym that changes nothing in the English, line fillers.

**Write** `out_NAME.tsv` in this folder, UTF-8, tabs, one line for each difference that counts, appended after every image or two:
`passage  image and line (image and line, like 301, l. 7)  our words (with one or two before and after)  the words of the copy, exactly  verdict  what changes in the English (at most 30 words; empty if nothing)`
Verdict: **O** the copy is better (it fills a gap, mends the sense or the number), **U** ours is better (the scribe slipped), **=** both can stand and mean different things, **?** not readable.
Calculate when it takes a minute. Do not force the copy to say what our text says.

Also `leaves_NAME.tsv`: image, first passage, last passage, read whole (yes, or what not).
Change nothing else, use no website, start no helpers. Your answer: images read; number of lines for each verdict; the finds that change the sense; what you could not read. At most 12 lines.
