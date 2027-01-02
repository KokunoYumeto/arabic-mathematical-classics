# Al-Dimirdāsh's edition of 1965 beside ours

Al-Bīrūnī's book *On Finding the Chords in the Circle by the Properties of the Bent Line in It* (1027) is being published by us in Arabic, after the manuscript of Patna (1234; P) and the print of Hyderabad 1948, with a complete English translation. Aḥmad Saʿīd al-Dimirdāsh edited it at Cairo in 1965. He corrected the mathematics of the print in many places and put explanations of his own between the sections (under headings like الشرح, البرهان, العمل, and in square brackets) with formulas in modern signs. Whatever he put right first has to be credited to him; and where his text is better than ours, ours has to be corrected.

**Files** (folder `chords/`)
- `read/dimirdash/D032.png` to `D172.png`: the pages of his edition that hold this book, by their printed numbers (C001 begins on p. 32). Cut and enlarge where needed. His letters of figures have shapes of their own; find them out from the first figures.
- Our Arabic `text/arabic.tsv` (C001 to C249, letters of figures in braces; `<...>` is supplied by us) and our English `tr/en_1.txt` to `en_5.txt`. `python -I -X utf8 show2.py C014 C015-C017` prints both side by side.
- `read/leiden/places_1.tsv` (C001 to C118) and `places_2.tsv` (C119 to C249): the places where our Arabic differs from Patna, or from the print for reasons of sense.

**What to do, for your half**
1. **Places.** For every line of your list, find the same place in his text and write down what stands there. Some lines of the list are false on purpose: there "we read" is wrong. The page decides, not the list.
   `PLACE` tab number tab piece tab page and line tab his words in Arabic, with his letters tab verdict tab remark.
   Verdict: `as we read`, `as the print`, `other`, or `not there`. In the remark: whether he marks it as his correction (brackets, a footnote).
2. **The whole text.** Read his text of the book (not his explanations) beside ours, sentence by sentence. Every difference that changes the sense, or a letter of a figure: `DIFF` tab piece tab page and line tab he has tab we have tab who is right by the geometry, and why. Not wanted: spelling, hamzas, signs of punctuation, his = and + for words; say once, in a line `HABIT`, what he does of this kind.
3. **His explanations.** What helps a reader of our notes: a mistake in the book that he points out, a shorter proof, a case that is missing, where a theorem comes from: `NOTE` tab piece tab page tab in English, in your own words tab whether you have checked it.
4. Passages that he leaves out or moves: `MOVED` tab piece tab page tab what.

Write into your file in parts as you go. What you cannot read for certain gets a question mark directly after it. The last line is `END` and the pages that you have read. No web. Do not open the folder `read/key`. Scratch files go into the folder that your task names.

Your last message: how many lines of each kind, and then what matters most: first the places where ours is wrong or may be wrong, then the corrections that he made first, then the best notes.
