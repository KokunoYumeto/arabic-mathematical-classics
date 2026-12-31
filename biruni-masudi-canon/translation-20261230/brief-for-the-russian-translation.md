# al-Bīrūnī's Canon: our English beside the Russian translation of 1976

We have translated al-Bīrūnī's *al-Qānūn al-Masʿūdī* (Ghazna, about 1030) into English, from the Arabic print of Hyderabad and three old manuscripts. B. A. Rosenfeld and A. Akhmedov, who knew both the language and the mathematics, put treatises 6 to 11 into Russian in 1976. They had the same print (their "T") and two manuscripts (their "A" and "B"). Nobody has set the two translations side by side. That is this job: where do they understand the text differently, and what does the Arabic say?

**Your part:** `in_NN.txt` in this folder (russian/). First our text, passage by passage: EN our English, AR the Arabic. [ABG] are points of a drawing, ⟨23;35⟩ is a number in sixties, ¶ a new paragraph. Then the Russian for the same pages of the print. It was read by a machine: letters and above all figures are often misread, tables and columns are cut out, running titles stand in between. Words in square brackets were supplied by the translators. A number directly after a word is the number of a note; the notes stand in `notes_6.txt` to `notes_11.txt` (one file for each treatise, in order; the first line of your part says which). Look up those that belong to your pages.

**How to work:** passage by passage, from the first to the last. Read our English, then the Russian of the same place, sentence by sentence. Where they say something different, or one of them has something that the other has not, read the Arabic and decide. Calculate when it takes a minute. The Arabic decides, not the greater name.

Our English of your part holds a few mistakes that stand nowhere else, put there to see how closely it is read. Do not compare files.

**Write** `out_NN.tsv` in this folder, UTF-8, seven columns divided by one TAB, one line for each find, appended as you go:
`passage  kind  the Arabic words  our English words  the Russian words (short)  what the Arabic says, and why (at most 40 words)  the English that should stand there (only if ours has to change)`
Kinds:
- **ours**: our English is wrong, leaves something out, or says less than the Arabic
- **theirs**: the Russian is wrong and ours is right (only where it matters for understanding the matter)
- **both**: the Arabic can be understood in both ways
- **reading**: the translators read another word or number than our Arabic has, from their manuscripts or by conjecture (their notes tell); say which and from where
- **note**: a note of theirs tells something that a reader of ours needs and that is not in the text: who somebody was, which place, book, or observation is meant, that a calculation of al-Bīrūnī's is wrong and why. In your own words.

What does not count: another word with the same meaning, order, style, the names of technical terms, words that they supplied, a figure that the machine can have misread (0 and 6, 1 and 7, a missing minute). A number counts if a note speaks of it or if the difference cannot be a misreading.

Change nothing else, use no website, start no helpers. Your answer, at most 10 lines: passages read (all, or which not and why); how many lines of each kind; the finds under *ours* and *reading* that change the sense most.
