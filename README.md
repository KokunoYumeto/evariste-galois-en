# Évariste Galois, *Œuvres mathématiques* (1897): French text and English translation

The whole volume that the Société mathématique de France published in 1897 (Paris: Gauthier-Villars, with an introduction by Émile Picard), in an edition made by AI: the French text and an English translation in one reader, linked page by page.

**Reader in French and English, 22 December 2026:** [PDF](reader_french_english/Galois_Oeuvres_1897_French_English_Reader.pdf) (85 pages) · [LaTeX source](reader_french_english/source/)

It contains Picard's introduction, the five papers that Galois published, his letter to Auguste Chevalier, the memoir on the conditions for the solvability of equations by radicals, and the fragment on primitive equations. The contents, the page numbers of the print in the margin and the letters at the head of each page link the two texts. An appendix gives a French–English glossary, a guide to the notation and a list of the 23 misprints of the print. The glossary names the works the terms are taken from, mainly Netto's *Theory of Substitutions* (1892) and Dickson's *Introduction to the Theory of Algebraic Equations* (1903).

- The French keeps the spelling, the notation and the misprints of the print. A small circle marks a misprint and leads to the list.
- The French has been read whole against the print, and the English whole against the French ([record of the proofreading](proofreading/README.md)).
- The other manuscripts of Galois, which Jules Tannery published in 1908, are not included.

## Critical notes

[Critical notes](critical_notes/Galois_1897_Critical_Notes.pdf) (6 pages, [LaTeX](critical_notes/Galois_1897_Critical_Notes.tex)) say where a statement or a proof of Galois needs a condition or a step that is not printed, and what follows from this. They are written by AI and are not part of the reader. They replace the notes of August 2026. Some of those were wrong; the last section of the new notes says which.

## Earlier files

The two readers of August 2026 remain in [reader](reader), with their sources and records in [source](source), [build](build) and [evidence](evidence). **The new reader supersedes their text**; they do not have the corrections of 22 December 2026.

## How it was made

OpenAI Codex, at reasoning effort ultra, transcribed the volume from the scans in August 2026. **Much of the LaTeX was taken over from the [Project Gutenberg edition](https://www.gutenberg.org/ebooks/40213) (2012), which was produced by Andrew D. Hwang, K. F. Greiner, Paul Murray and the Online Distributed Proofreading Team**: most of the paper on continued fractions and of the fragment on primitive equations, and parts of the other papers. Until 22 December 2026 this repository did not say so.

OpenAI GPT-5.6 Sol at reasoning effort ultra translated the French into English in August 2026, and in Pro mode it wrote the first version of the critical notes. Floris Alderliefste coordinated the edition.

On 22 December 2026 Claude Opus 5.6 (Anthropic) at effort max compared the whole French text with the print, read the English whole against the French, corrected both, compiled the glossary, the notation guide and the list of misprints, made the reader, and checked and rewrote the critical notes.

Errors may remain. Corrections are welcome through the [issues page](https://github.com/KokunoYumeto/evariste-galois-en/issues).

## Sources

- The volume of 1897: the scan of a copy digitized by Google, [uvresmathmatiqu00frangoog](https://archive.org/details/uvresmathmatiqu00frangoog), and the scan of the copy of the Institute of Mathematics of the Polish Academy of Sciences, in the [Digital Repository of Scientific Institutes](https://rcin.org.pl/Content/71219/PDF/WA35_13871_5162_Aeuvres.pdf) (RCIN), from which the portrait is taken.
- The edition of 1846: *Journal de Mathématiques pures et appliquées*, volume XI, pp. 381–444, by Joseph Liouville.
- Jules Tannery, *Manuscrits de Évariste Galois*, Paris: Gauthier-Villars, 1908.
- The sources of the French text are also in [evariste-galois-fr](https://github.com/KokunoYumeto/evariste-galois-fr).

## Building the reader

Run `pdflatex main.tex` in `reader_french_english/source/` until the references settle (three runs).

## Rights

Évariste Galois died in 1832, Joseph Liouville in 1882 and Émile Picard in 1941, and the volume appeared in 1897. It is in the public domain in the European Union and in the United States. The project dedicates its rights in the AI-produced transcription, translation, notes and typesetting to the public domain under [CC0 1.0](LICENSE). Scans, catalogue records and other material of third parties in [evidence](evidence) keep their own status; see [RIGHTS_AND_LICENSING.md](RIGHTS_AND_LICENSING.md).

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
