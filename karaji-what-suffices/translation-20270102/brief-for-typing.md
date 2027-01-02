# Typing a manuscript: al-Karajī, *What Suffices in Arithmetic* (الكافي في الحساب), Gotha, Ms. orient. A 1474

Al-Karajī wrote this textbook of arithmetic, the measuring of land, and algebra in Baghdad about 1010. No typed text of it exists on the net. From your typing comes the Arabic text of a new edition with an English translation. Another reader types the same pages without knowing yours; every difference between you is then decided at the picture. So type what you see.

- **Pictures:** `G010.jpg` to `G141.jpg`, one page each, about 15 lines to a page. Your task names your pages. Open each with the Read tool; cut out and enlarge with Python (PIL) what is not clear: words without dots, numbers, the last words of a line, writing above the line and in the margin. Put your cuttings into a folder of your own in the scratchpad.
- **The hand** is large and clear, with many vowels, but it often leaves out the dots (ٮلٮه is ثلاثة, عسرس is عشرين or عشرون: the ending is to be looked at). It writes ثلثه for ثلاثة, مايه for مائة, مسايل for مسائل, ياخذ for يأخذ.

## What to write
Into the file that your task names (UTF-8), one line for each line of the manuscript:

`G012.01|text of the line`

- **Today's spelling:** all dots; hamza where it belongs today (أن, إن, إلى, أو, أربعة, مائة, تسعمائة, مسائل, القائمة, جزء, أجزاء); ثلاثة, ثلاثون, ثمانية; ة at the end of feminine words; ي and ى kept apart (في, على, الذي). No vowels, no punctuation. **One exception: the fractions get their first vowel,** ثُلث رُبع خُمس سُدس سُبع ثُمن تُسع عُشر (also ثُلثين, سُبعا, العُشر), so that they can be told from the numbers ثلاث, عشر and so on. Take it from the vowels of the manuscript or from the sense.
- **Never correct the text.** Type the words and numbers that stand there, also where the grammar or the calculation asks for others, and say so in a NOTE. The case endings count: ثلاثة وعشرون or ثلاثة وعشرين as written; if the dots or the shape leave it open, take what the grammar asks and add a NOTE only when you really cannot tell.
- A heading begins with `#`: the long stroke of باب is left out, and the chapter number that a later hand has put above it is written after it: `G012.06|# باب ١`. The title goes on in the same line or the next, as in the manuscript; if a title and text stand in one line, put `//` between them.
- The small round sign that closes a section: `◦`.
- Written above the line or in the margin and belonging to the text: `[+ ... +]` at its place. Struck out: `[- ... -]`. Doubtful: `[? ... ?]`. Lost in a hole or a stain: `[...]`, with what can be guessed in the NOTE.
- Lines of their own, at the end of the page they belong to:
  `NOTE|G012.04|remark` (in English, short);
  `MARGIN|G015|left side, beside lines 5 to 9|the words, as far as legible`;
  `FIGURE|G088|between lines 8 and 9|in a few words what is drawn: shapes, lines, and every inscription with its place`;
  `CATCH|G010|the word written slantwise at the foot of the page` (it should be the first word of the next page; if it isn't, say so).

Write the file in parts as you go, after every two or three pages, and read each page once more against the picture before you go on, above all the numbers. At the end comes a line `END|G010-G031`. Use no web, and open no other files of that folder tree, above all not the typing of other readers.

Your last message: three or four sentences. Which pages were hard, what stayed doubtful, whether a leaf seems to be missing or out of order.
