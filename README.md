# Évariste Galois, *Œuvres mathématiques* (1897) and *Manuscrits* (1908): French text and English translation

The works of Galois in the two volumes in which they were collected, in an edition made by AI: the French text and an English translation in one reader, linked page by page.

**Reader in French and English, 23 December 2026:** [PDF](reader_french_english/Galois_Oeuvres_1897_Manuscrits_1908_French_English_Reader.pdf) (165 pages) · [LaTeX source](reader_french_english/source/)

- ***Œuvres mathématiques***, published by the Société mathématique de France (Paris: Gauthier-Villars, 1897), with an introduction by Émile Picard: the five papers that Galois published, his letter to Auguste Chevalier, the memoir on the conditions for the solvability of equations by radicals, and the fragment on primitive equations.
- ***Manuscrits de Évariste Galois***, published by Jules Tannery (Paris: Gauthier-Villars, 1908): a description of the manuscripts, with corrections to the first volume; the prefaces and maxims that Galois wrote in prison; and his unpublished sketches on groups, equations, elliptic functions, linear differential equations and surfaces of the second degree.

The contents, the page numbers of the prints in the margin and the letters at the head of each page link the two languages, and Tannery's references to the volume of 1897 lead to its pages. An appendix gives a French–English glossary of 68 terms, a guide to the notation and a list of the 50 misprints of the two prints. The glossary names the works the terms are taken from, mainly Netto's *Theory of Substitutions* (1892) and Dickson's *Introduction to the Theory of Algebraic Equations* (1903).

- The French keeps the spelling, the notation and the misprints of the prints. A small circle marks a misprint and leads to the list.
- Both languages have been read whole, the French against the prints and the English against the French ([record of the proofreading](proofreading/README.md)).
- What was first printed after 1908 is not included, above all the sheets of calculations and the first part of the preface written in prison. It is in *Écrits et mémoires mathématiques d'Évariste Galois*, edited by R. Bourgne and J.-P. Azra (Paris, 1962), and with an English translation in P. M. Neumann, *The Mathematical Writings of Évariste Galois* (Zürich, 2011).

## Critical notes

[Critical notes](critical_notes/Galois_Critical_Notes.pdf) (12 pages, [LaTeX](critical_notes/Galois_Critical_Notes.tex)) say where a statement or a proof of Galois needs a condition or a step that is not printed, and what follows from this. The examples in them were computed with two small programs, [check_groups.py](critical_notes/check_groups.py) and [check_manuscripts.py](critical_notes/check_manuscripts.py). The notes are written by AI and are not part of the reader. They replace the notes of August 2026. Some of those were wrong; the last section says which.

## Earlier files

The [reader of 22 December 2026](reader_french_english/Galois_Oeuvres_1897_French_English_Reader.pdf) has the volume of 1897 only, with an older translation. The two readers of August 2026 remain in [reader](reader), with their sources and records in [source](source), [build](build) and [evidence](evidence). **The new reader supersedes the text of all of them.**

## How it was made

**French, 1897.** OpenAI Codex, at reasoning effort ultra, transcribed the volume from the scans in August 2026. **Much of the LaTeX was taken over from the [Project Gutenberg edition](https://www.gutenberg.org/ebooks/40213) (2012), which was produced by Andrew D. Hwang, K. F. Greiner, Paul Murray and the Online Distributed Proofreading Team**: most of the paper on continued fractions and of the fragment on primitive equations, and parts of the other papers. On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort max compared the whole text with the print and corrected it.

**French, 1908.** Claude Opus 5.6 and Claude Sonnet 5.6, both at effort low, read the journal and the book on 23 December 2026. Claude Opus 5.6 at effort max compared the two readings, decided the differences and set the text.

**English.** OpenAI GPT-6.2 Sol at reasoning effort max translated both volumes on 23 December 2026; the titles of the papers were kept from the translation that GPT-5.6 Sol at reasoning effort ultra had made in August. Claude Opus 5.6 compared the translation with the French (two runs at effort high), and at effort max read it through and corrected it.

**Appendix, reader and notes.** Claude Opus 5.6 at effort max compiled the glossary, the notation guide and the lists of misprints and made the reader. OpenAI GPT-5.6 Sol in Pro mode wrote the first version of the critical notes on the volume of 1897; Claude Opus 5.6 at effort max checked and rewrote them and wrote those on the volume of 1908.

Floris Alderliefste coordinated the edition. Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/evariste-galois-en/issues).

## Sources

- The volume of 1897: the scan of a copy digitized by Google, [uvresmathmatiqu00frangoog](https://archive.org/details/uvresmathmatiqu00frangoog), and the scan of the copy of the Institute of Mathematics of the Polish Academy of Sciences, in the [Digital Repository of Scientific Institutes](https://rcin.org.pl/Content/71219/PDF/WA35_13871_5162_Aeuvres.pdf) (RCIN), from which the portrait is taken.
- The volume of 1908: the copy of the University of Michigan, [aan9280.0001.001.umich.edu](https://archive.org/details/aan9280.0001.001.umich.edu). Its text first appeared in the *Bulletin des Sciences mathématiques*, second series, [volume XXX](https://archive.org/details/s2bulletindessci30fran) (1906), pp. 226–248 and 255–263, and [volume XXXI](https://archive.org/details/s2bulletindessci31fran) (1907), pp. 275–308.
- The edition of 1846: *Journal de Mathématiques pures et appliquées*, volume XI, pp. 381–444, by Joseph Liouville.
- The first printing of the paper on continued fractions: [*Annales de Mathématiques* XIX](http://www.numdam.org/item/AMPA_1828-1829__19__294_0/), pp. 294–301.
- The sources of the French text are also in [evariste-galois-fr](https://github.com/KokunoYumeto/evariste-galois-fr).

## Building the reader

Run `pdflatex main.tex` in `reader_french_english/source/` until the references settle (three runs).

## Rights

Évariste Galois died in 1832, Auguste Chevalier in 1868, Joseph Liouville in 1882, Jules Tannery in 1910 and Émile Picard in 1941; the volumes appeared in 1897 and 1908. They are in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, notes and typesetting to the public domain under [CC0 1.0](LICENSE). Scans, catalogue records and other material of third parties in [evidence](evidence) keep their own status; see [RIGHTS_AND_LICENSING.md](RIGHTS_AND_LICENSING.md).

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
