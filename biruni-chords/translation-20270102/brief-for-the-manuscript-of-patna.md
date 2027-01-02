# The manuscript of Patna beside the printed text

Al-Bīrūnī, *On Finding the Chords in the Circle* (1027). The only complete copy is the manuscript of Patna, written in Mosul in 1234. The print of 1948, made from it, has many mistakes, above all in the letters of the geometrical figures, because its editors did not check the geometry. From your list the Arabic text of a new edition is corrected: a difference that you miss stays in the book.

- **Pictures of the manuscript:** `P01r.png` and so on: P01r is the right page of the first double page, P01l the left one after it, then P02r, P02l, and so on. On the inner side a strip of the other page can be seen. Open your pictures with the Read tool; cut out and enlarge parts of them with Python (PIL) wherever a letter is not clear, and do so for every line with letters of figures. Put your cuttings into a folder of your own in the scratchpad.
- **Text of the print:** `text_P.txt`, in pieces C001 to C249. Single letters between dashes name points of the figures. Words in curly brackets, like `{<fig 47> ...}`, show where the print has a figure. Some mistakes have been put into this text on purpose, so never assume that it is right.

Read the manuscript from the first word of your first picture to the last word of your last one, beside the text, word by word and letter by letter.

**What counts:** every letter of a figure that is different; another word or number, a word more or less, a sentence more or less, another order; another form that changes the sense. **What doesn't count:** hamza, vowels, dots of final ya, ثلث beside ثلاث, missing dots where the word is clear, the dashes.
In this manuscript ج and ح are often exchanged in the letters of figures, and ب and ل at the beginning of a group look alike. Write down what you see, and say so when it is one of these pairs. Where the manuscript has a hole or a stain (the print says خرم), write down what can be read.

Write into the file that your task names (UTF-8, tabs between the columns), one line for each difference:
number of the piece (C...) | picture (P01r) | two or three words before the place | the text has | the manuscript has (- if nothing) | certain, or doubtful, and in a few words why | remark (for instance: the geometry asks for this letter, because ...)

Also write down, as lines of their own: where each page of the manuscript begins (`PAGE | P01l | the first words | C...`); each figure (`FIGURE | picture | piece | all letters in the drawing | in a few words what is drawn: which lines, which perpendiculars, which circle`), because the figures of the print are bad and eleven are missing; and notes in the margin, if they belong to the text.
Write the file in parts as you go. At the end comes a line `END` with the pictures that you have read. Use no web, and open no other files of that folder tree.

Your last message: how many differences, which are the weightiest, and what could not be read.
