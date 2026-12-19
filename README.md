# Évariste Galois, *Mathematical Works* (1897) in English: translation and annotated edition

An English translation of Évariste Galois's *Œuvres mathématiques* in the 1897 edition (Paris, Gauthier-Villars, with
an introduction by Émile Picard), complete: the front matter, Picard's introduction, all of Galois's memoirs, notes and
fragments in the edition and his letter to Auguste Chevalier, with their formulas, notes, figures and contents. It comes in two readers: a
direct translation, and the same translation with modern critical notes.

## How it was made

The English text is AI-translated by OpenAI GPT-5.6 Sol at reasoning effort ultra from the French text of the 1897 edition, as
transcribed in [evariste-galois-fr](https://github.com/KokunoYumeto/evariste-galois-fr), and aligned with it in 587
segments. The critical notes come from research and mathematical checks by OpenAI GPT-5.6 Sol (Pro mode); GPT-5.6 Sol
at reasoning effort ultra integrated them and ran the checks of the release: source replay, model checks of meaning and formulas,
deterministic rebuilds, PDF structure checks and an inspection of every rendered page.

## Status

The [portrait credits and publisher’s motto](evidence/PORTRAIT_AND_MOTTO.md) can be read by comparison with two other copies of the 1897 edition. The origin of the second portrait image on PDF page 21 remains uncertain. Both images are retained.

## Contents

- [Direct translation (PDF)](reader/00_GALOIS_1897_EN_SOURCE_FAITHFUL_READER.pdf): the 1897 edition in English with its
  own editorial matter and footnotes, without modern notes. A claim that is wrong in the source is translated as
  printed.
- [Annotated edition (PDF)](reader/01_GALOIS_1897_EN_GPT_ANNOTATED_READER.pdf): the same translation with corrections,
  mathematical qualifications, counterexamples, differences between witnesses and notes linked to the evidence.
- [source/english](source/english): the LaTeX sources, one file per work (`tex/works/`), with the figures and the
  style guide; [source/critical_baseline](source/critical_baseline): the records of printing and source errors and of
  witness variants.
- [build](build/README.md): the scripts that build and check the two readers; [evidence](evidence): alignment, source
  identity and checks.

## Sources and credits

- Évariste Galois, *Œuvres mathématiques*, with an introduction by Émile Picard, Paris, Gauthier-Villars, 1897.
- The French transcription: [evariste-galois-fr](https://github.com/KokunoYumeto/evariste-galois-fr).

## Rights

The 1897 text is in the public domain. To the extent that the project holds rights in the AI-produced translation,
notes, typesetting and metadata, they are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); scans, catalogue records and other third-party
material keep their own status. See [RIGHTS_AND_LICENSING.md](RIGHTS_AND_LICENSING.md) and [LICENSE](LICENSE).
