# Looking up readings in two old copies of al-Bīrūnī's *al-Qānūn al-Masʿūdī* (30 December 2026)

We edit the Canon from two sources: the print of Hyderabad (1954 to 1956) and the manuscript of 1108 (Paris, arabe 6840). In the places of your list both are wrong or doubtful, or we could not read one of them. Two more old copies are on disk, and nobody has used them for our text yet:

- **b, Berlin, Ms. or. quart. 1613**, copied in 1167, the whole work, clear hand with dots and vowels, strokes over the letters of points and numbers. 491 images.
- **o, Oxford, Bodl. Or. 516**, copied in 1082 and compared with the author's own copy: treatises 1 (from chapter 3) to about 6, clear hand. Leaves 1a to 160b or so.

**Your task:** for every place of your list say exactly what these copies have there. You decide nothing about the text; you report.

## How to look
`python.exe -X utf8 look.py b IMAGE OUTFOLDER [x0 y0 x1 y1]` (Berlin, image 1 to 491), or `... look.py o LEAF OUTFOLDER [x0 y0 x1 y1]` (Oxford, leaf like 91a; b is the back of a). The last four numbers cut out a part, 0 to 1. It prints the path of a picture; open that with Read. OUTFOLDER: a folder of your own, `wit_NN` with the number of your list.

- The list gives about which image or leaf it is, from fixed points: Berlin image 60 = print page 166, 130 = 375, 200 = 589, 301 = 910, 360 = 1094, 420 = 1290, 480 = 1465; Oxford leaf 20a = 151, 42a = 192, 60a = 285, 91a = 403, 120a = 516, 150a = 695. It can be off by two or three pages; the next places of the list go on from there, so once you are in the text you only turn pages. Titles of chapters (الباب ...) help.
- A whole page is enough to find the place; to read letters, cut out a half or a third of the page (the letters are then twice as large). Take several pictures in one command, side by side. Do not look at pages you do not need.
- In an old hand ى and ي, ة and ه, and dots left out are no difference worth a word. What counts: another word, another letter of a point (ا ب ج د ه و ز ح ط ى ك ل م ن س ع ف ص ق), another number, words that are missing or added.
- Numbers stand in letters (abjad): ا1 ب2 ج3 د4 ه5 و6 ز7 ح8 ط9 ى10 ك20 ل30 م40 ن50 س60 ع70 ف80 ص90 ق100 ر200 ش300 ت400.

## The list
Each place has the passage, AR (our Arabic, the words in question between 【 】), EN (the English of these words), NOTE (what we say now: "Read X" or "We read X" means that we think X was meant although our sources have something else).

## What you write
A file `a_NN.tsv` (NN = number of your list) in `witness/`, UTF-8, tabs between the columns, one line for each place and copy, no heading:

`number of the place (like 3.17)  passage  copy (b or o)  image or leaf and line (like 301, l. 7)  what it has, in Arabic, the words in question with one or two before and after  verdict  sure or probable  remark (at most 25 words, English; may be empty)`

Verdict, one letter:
- **A** the copy has what our note says is meant (it confirms us)
- **B** it has the same as both our sources
- **P** it has what the print has, against the manuscript of 1108
- **M** it has what the manuscript of 1108 has, against the print
- **N** something else that matters: give it exactly
- **?** not readable, damaged, or not found

When the note leaves a question open ("perhaps", "not clear"), say in the remark which reading the copy supports. When the place is a remark about the matter and not about the words ("so this is al-Bīrūnī's own slip"), look at the number or letter it speaks of. Both copies for every place where your list names an Oxford leaf.

Write the file in pieces as you go (append after every ten places or so), so that nothing is lost. Do not change any other file and start no helpers.

**At the end** answer in at most 15 lines: how many places with which verdict for each copy; the places with verdict N that change the meaning, with the reading; what you did not find.
