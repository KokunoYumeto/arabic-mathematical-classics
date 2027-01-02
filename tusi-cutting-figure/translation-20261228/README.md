# How the English of *On the Cutting Figure* was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the whole book from the Arabic on 28 December 2026: 418 paragraphs, headings and tables, about 37,800 words, in 11 requests through the batch API. A trial with 44 of the passages had come first. Together they cost $2.75.

The translator had the Arabic in long stretches with their headings. The letters of the figures had been put into Latin letters by program, so that it only had to copy them. It had the prompt that we use for old works since 24 December 2026, what the old Arabic books and al-Ṭūsī himself say about the loaded words, the glossary of this book, and rules for proofs, tables and misprints. All of this is in [instruction.txt](instruction.txt). It was asked to say where the print cannot be right.

Then came four readings:

1. Claude Opus 5.6 (Anthropic, effort max) read the English from beginning to end and looked up in the scan all 380 misprints that the translator had noted.
2. Claude Opus 5.6 (effort medium) read the English beside the Arabic, sentence by sentence, in three shares. To see how closely it reads, 64 words and letters had been changed in its copy. It found 62. What it missed was the same thing twice: a word "only" that had been taken out. It also named 33 other places.
3. Claude Opus 5.6 (effort max) decided these places with the Arabic and the figures, made one word out of two where the eleven parts, which know nothing of each other, had chosen differently, and wrote the footnotes.
4. On 2 January 2027 Claude Opus 5.6 (effort high) read the whole English beside the French that Alexandre Carathéodory published with the Arabic in 1891, in seven shares. He had translated from the manuscript itself, so his French can show what the Arabic had where the print is wrong. In the copies stood 22 mistakes put in on purpose, and all were found. Claude Opus 5.6 (effort max) decided every find with the Arabic and the mathematics. The piece by Thābit ibn Qurra at the end was set beside Gerard of Cremona’s Latin of his treatise by Claude Opus 5.6 (effort max). Fourteen more places of the Arabic are corrected, 26 passages of the English are changed, and 24 notes are new. At 38 places the French has the same slip as the print, which therefore stood in the manuscript.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told. |
| `english-as-returned.jsonl` | The translation as the model gave it, one passage a line. |
| `changes.tsv` | What was changed after that: the words before and after, passage by passage. Many of the changes put a letter or a word right that is wrong in the print. |
| `notes-of-the-translator.tsv` | Its remarks: `slip` a mistake of the print, `term` the choice of a word, `doubt` a doubt, `formula` a statement in today's notation. |
| `brief-for-the-reader.md` | What the reader of the finished English was told. |
| `test-with-planted-changes.tsv` | The 64 places that had been changed in the reader's copy, and which of them were found. |
| `findings-of-the-reader.tsv` | What the reader found besides. |
| `brief-beside-the-french.md` | What the readers were told who set the English beside the French of 1891. |
| `beside-the-french.tsv` | Everything they found, with the words of the French, and what was done. |
| `test-beside-the-french.tsv` | The 22 mistakes that had been put into their copies. |

The numbers of the passages are those of `units.jsonl`.

**What we learned.** The translator found most of the misprints of 1891 by itself, because it follows the proofs. It had been told to translate a wrong letter as it stands and to say so in a note, and that was right: every correction could be checked in the scan before it went into the book. In a text that lives on letters such as [AB] and [BG], a reader who compares letter by letter finds more than one who reads for the sense.
