# The other version of the book, beside ours

Al-Bīrūnī's book *On Finding the Chords in the Circle by the Properties of the Bent Line in It* (1027) exists in two versions. We publish the longer one, after the manuscript of Patna (copied in 1234; P) and the print of Hyderabad 1948, with a complete English translation. The shorter one stands in the manuscript Leiden Or. 513 (L), of which Abū al-Qāsim Qurbānī printed a facsimile in 1976. The hand is clear, with a line over the letters of figures. L says most things in other words and in another order; but where a word has fallen out of P, or a letter is spoiled, L can show what stood there. And L has passages that P does not have: these we want to give our readers in an appendix.

**Files** (folder `chords/`)
- `read/leiden/L01.png` to `L42.png`: the 42 pages of L, in order (one page of the manuscript each). Cut and enlarge where a word is doubtful.
- Our Arabic `text/arabic.tsv` (C001 to C249, letters of figures in braces; `<...>` is supplied by us) and our English `tr/en_1.txt` to `en_5.txt`. `python -I -X utf8 show2.py C014 C015-C017` prints both side by side.
- `read/leiden/where.tsv`: which of our pieces stands where in Suter's German translation of L (Suter's order is the order of L; his pages 11 to 64 are L 1 to 42). The German itself: `sources/Suter-Chords.pdf`.
- `read/leiden/places_1.tsv` (C001 to C118) and `places_2.tsv` (C119 to C249): the places where our Arabic differs from Patna, or from the print for reasons of sense.

**What to do, for your half**
1. **Places.** For every line of your list, find the same place in L and write down what stands there. Some lines of the list are false on purpose: there "we read" is wrong. L decides, not the list.
   `PLACE` tab number tab piece tab page and line of L tab the words of L in Arabic, as they stand, with the letters as written tab verdict tab remark.
   Verdict: `as we read`, `as the print`, `other`, or `not in L` (the sentence is missing there, or worded so differently that it decides nothing).
2. **Headings.** Every heading of L: `HEAD` tab our piece tab page and line tab the Arabic tab its sense in English. Names of authors and the word لى ("mine") matter most.
3. **What only L has.** Every sentence or passage of more than a few words that has no counterpart in ours, typed whole in Arabic, with the greatest care, letters of figures between hyphens ( - ا ب ج - ): `ONLY` tab after which of our pieces it stands tab page and lines of L tab the Arabic tab an English translation tab remark. To these belong: reasons that ours leaves out, remarks on which claim goes before and which follows, a proof that ours does not have or has in an essentially different form, further rules, the beginning and the end of the book as far as they differ from ours. Mere rewording does not belong here.
4. **Margins.** Notes in the margin, typed: `MARGIN` tab page tab Arabic tab English.
5. **Pages.** `PAGE` tab L01 tab the first words tab our piece.

Write into your file in parts as you go. A word that you cannot read for certain gets a question mark directly after it, and the reading that you think less likely in the remark; never fill a doubtful word by guessing in silence. The last line is `END` and the pages that you have read whole. No web. Do not open the folder `read/key`. Scratch files go into the folder that your task names.

Your last message: how many lines of each kind, and then what matters most: places where L shows that our text is wrong, or confirms words that we supplied; whose proofs and rules L names; what L has and ours has not.
