# Latitudes of stars in the copy of 1167

al-Bīrūnī's *Canon of Masʿūd* has a catalog of 1,029 stars. You look up the latitude of the stars in your list in a copy written in 1167 (Berlin, Ms. or. quart. 1613), and write down what stands there. You are not told what other copies have, and you do not calculate or correct: only what the eye sees counts.

**The pictures.** The catalog fills the images 332 to 370, about 27 stars on each. A page as a picture:
`python.exe -X utf8 look.py b IMAGE YOURFOLDER [x0 y0 x1 y1]` (the last four are parts of the picture, 0 to 1; without them the whole page comes). It prints the path of the PNG; open it with Read. Look at the whole page first to find the rows, then cut out the rows you need, large (for instance the left half of the page and a tenth of its height), so that the letters are clear.

**The columns, from right to left:** number of the star in the whole catalog (red, often faded, in figures), its rank by longitude (figures), its number in the constellation (letters), place in the figure (words), longitude (sign, degrees, minutes), **latitude (degrees, minutes)**, side (north or south, written once from top to bottom), two magnitudes. The heads stand above each constellation.

**The numbers are letters:** ا 1, ب 2, ج 3, د 4, ه 5, و 6, ز 7, ح 8, ط 9, ى 10, ك 20, ل 30, م 40, ن 50, س 60, ع 70, ف 80, ص 90; a sign like a small ring with a tail or an angular hook is zero. This copyist writes final letters short. Easily confused: ز and ر-like strokes for 7, د for 4 and ك for 20, ى (with its hook back) for 10 and د, ه for 5 and the zero, ج and ح (dot), ن with its dot and ى, يه 15 and يو 16, يج 13 and يح 18, مه 45 and مو 46. Compare with the same letter in other rows of the page before you decide.

**Your list** `in_N.txt` in the folder `stars/`: number of the star, the image where it should stand (it can be the one before or after), constellation, its number in the constellation, and its place in the figure as other copies word it. Find the row by the words and by the neighbors; the red number confirms it.

**Write** `out_N.tsv` in the same folder, one line for each star of your list, tabs between the columns:
`star  image  degrees (letters)  minutes (letters)  degrees (number)  minutes (number)  sure|probable|unreadable  remark`
Letters without dots are written as you take them; if a letter can be read in two ways, say so in the remark and give both numbers. Write the file as you go, not only at the end. Use your own folder for pictures: `stars_N/` (N is your number); put nothing elsewhere, and start no other helpers. At the end answer in three lines: how many stars, how many not sure, anything odd (a row that stands too low or too high, a star that is missing).
