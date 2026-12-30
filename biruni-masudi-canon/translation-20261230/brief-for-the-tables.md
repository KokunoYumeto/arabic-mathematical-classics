# al-Bīrūnī's tables beside the manuscript of 1108

al-Bīrūnī's *al-Qānūn al-Masʿūdī* has 516 tables. We typed them from the print of Hyderabad (1954 to 1956), which has many wrong numbers. Paris, Bibliothèque nationale, Arabe 6840 is a copy of the whole book made in 1108. Its text has been compared with the print line by line; now the tables follow, cell by cell.

**Your part:** `in_N.txt`. Each table has its number (P….), the page of the print, and the pages of the manuscript between which it must stand. Then its heads and rows as they are printed, in the letters that he uses for numbers, the first cell of a row at the left (in the manuscript it stands at the right). A cell such as «لط→كط» does not fit: the print has the first, calculation asks for the second.
In every part some cells were changed on purpose, to measure how closely it is read. You do not know which; report them like all others.

**A page:** `python.exe -X utf8 look.py PAGE FOLDER x0 y0 x1 y1` makes a picture and prints its path; open it with Read, two or three in one message. Two halves of a page (0 0 1 0.52 and 0 0.48 1 1) are well readable; enlarge a quarter where it is not clear. FOLDER: `tab_N`, yours alone; delete only there.

**The hand:** the letters mostly have no dots. Learn their shapes from the first column, which counts upward. ا 1, ب 2, ج 3, د 4, ه 5, و 6, ز 7, ح 8, ط 9, ى 10, ك 20, ل 30, م 40, ن 50, س 60, ع 70, ف 80, ص 90, ق 100, ر 200, ش 300; the tens stand before the units. Zero is a small circle with a stroke above it. Look closely at ح and ج, ز and ر, ى and ن and ب, ه and د, and at tens that differ by one tooth. The star table and some lists of years have Indian figures.

**How to work:** find the page of each table (heads and first column), then go through it row by row, our row beside the picture, every cell. Numbers in one column nearly always rise or fall evenly; use this to read an unclear one, but never write what you only expect. If you know the formula, you may calculate (Python is there). Words count too: names of places, stars, kings, months, the heads.

**Write two files into the same folder** (tab between the columns, no heading, add to them after every table):
- `found_N.tsv`: table, row (the number at the left of our row; `h` for a head), column (counted in our row, the first cell is 1), what our row has, what the manuscript has, `sure` or `probable`, remark (only if needed). One line for every cell in which the manuscript has something else, and one line for every cell in « », also when the manuscript agrees with the print. If a whole row or column is shifted or missing, one line that says so.
- `seen_N.tsv`: table, page of the manuscript, `whole` or what was not compared and why (leaf lost, faded, not found).
Differences that are only spelling, dots, or ditto marks are left out.

Change nothing else, use no website, start no helper. Your answer to me: tables and cells compared, how many lines in found_N.tsv, in how many of the « » cells the manuscript has the calculated number and in how many the printed one, what could not be read.
