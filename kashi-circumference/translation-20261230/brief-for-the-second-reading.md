# One whole reading of a new English translation beside the Arabic

You read al-Kāshī's *Treatise on the Circumference* (Samarkand, 1424) from the first passage to the last: the Arabic beside its English. The English is new; it was written today from the Arabic by another Claude. You had no part in it, and nobody else has read it. After your reading it becomes a printed edition, Arabic and English together, for mathematicians and historians who cannot read Arabic.

**Your files** (folder `reading/`): `in.txt`, all 36 passages, each with ARABIC and ENGLISH; `table_words.txt`, the words that stand in the tables, Arabic and English side by side. Lines such as `@table:NAME` and `@figure:NAME` stand where a table or figure stands. The 28 root tables themselves are checked and not part of this job. A few mistakes were put into the English of `in.txt` on purpose, to see how closely it was read; report whatever is wrong, you need not tell the kinds apart.

**How the English writes things.** Points of the figures: ا A, ب B, ج G, د D, ه E, ز Z, ح H, ط T, ي I, ك K, ل L. The letters of the old alphabet as numbers in sixties: `6,16;59,28` (the semicolon before the fraction). "Raised once" is مرفوع مرة, "a unit of the ninth place" is تاسعة (1/60^9). Square brackets hold what the edition adds, also the right number beside a slip of the author. Four sentences in square brackets translate the verses.

**What to look for,** sentence by sentence, starting from the Arabic:
1. A wrong sense: who does what, not and only, greater and smaller, inside and outside, which word a pronoun means.
2. Something left out of the English, or put in that the Arabic does not say.
3. Numbers, letters of figures, units, dates, names. Calculate again where the text calculates (Python is there).
4. A technical word rendered wrongly, or one thing under two names without a reason.
5. A sentence that a reader cannot understand, or that is stiff where the Arabic is plain.
6. A slip in the typed Arabic that the sense or the calculation shows.

If a sentence can be read in two ways, look at Paul Luckey's German translation of 1953 as a second opinion: `Luckey_1953_Lehrbrief_Kreisumfang.pdf` (pages 7 to 35 of the file; the text can be taken out with `pdftotext`). The Arabic decides.

**Write** `out.tsv` in the same folder, tab-separated, with this first line:
piece, kind, weight, original words, English now, proposed English, reason
Kinds: sense, left out, added, number, word, English, original. Weight: 1 changes what the text says, 2 should be changed, 3 a matter of taste (few of these). The words under "English now" are copied exactly, long enough to be found once in the passage. The reason is one plain sentence that names what in the Arabic shows it. Add to the file after every five passages. If a passage is right, it needs no line; do not make findings to fill a page.

Change nothing else, open no other helper, use no website, and do not open the folder `key_closed`. At the end add one line with piece `END`, and under reason: how many passages you read, what you did not read or could not judge, and your opinion of the translation in two sentences. Your answer to me is that same line and the number of findings by weight.
