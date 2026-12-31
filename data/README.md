# Dictionaries for the four-group search

Each row represents one spelling. Use [basic.tsv](basic.tsv) alone for the basic search. Add [additional.tsv](additional.tsv) for the expanded search. Both files are UTF-8 text with a header and tab-separated columns.

| File | Linear A | Linear B | In both scripts | Distinct spellings |
| --- | ---: | ---: | ---: | ---: |
| [basic.tsv](basic.tsv) | 359 | 3,311 | 18 | **3,652** |
| [additional.tsv](additional.tsv) | 404 | 1,279 | 24 | **1,659** |

The files share no spellings. Together they give **5,311**. Within each row of the table, subtract the shared spellings once. For example, `DA-MA-TE` occurs in both scripts and gives the search one candidate.

## Which spellings qualify?

The basic list requires at least one occurrence classified as complete in the study. The additional list contains only forms with no such occurrence. It includes broken, uncertain, erased or editorially supplied readings, as well as forms whose word boundaries or identification are in doubt. The Linear A labels are conventional. A match alone does not establish a pronunciation or a meaning.

Of the 2,628 spellings with at least one flagged occurrence, 969 also have a complete occurrence. These 969 appear only in the basic file. The two files report the counts for the class that qualified each form.

For example, `E-RE-E` has four complete occurrences. The shorter spelling `E-RE` appears only as `e-re[` in [PY Ad 697](https://damos.hf.uio.no/4302), [PY Na 1052](https://damos.hf.uio.no/4875) and [PY Na 1357](https://damos.hf.uio.no/4890). The bracket marks a break. Only the expanded search admits `E-RE`.

## Columns

| Column | Meaning |
| --- | --- |
| `form` | The only input to the search. Hyphens separate labels. Digits distinguish labels such as `PU` and `PU2`. |
| `labels` | Number of labels in the form. A label such as `PU2` counts as one. |
| `linear_a`, `linear_b` | Occurrences in each script, counting complete occurrences in the basic file and flagged occurrences in the additional file. |
| `example` | One document reference from the source export. A spelling can occur on several tablets. |
| `row`, `position` | Row and token within that row in the export, both starting at 1. Printed editions may number lines differently. |
| `recorded`, `note` | The example as transcribed and its editorial or project flags. For example, `excluded,right` means the basic list excludes a reading with a gap on the right. |
| `source` | Link to the DĀMOS record or the pinned Linear A file. For Linear A, search for the `example` identifier in that file. |

## Sources and preparation

- **Linear A.** Louis Godart and Jean-Pierre Olivier, *Recueil des inscriptions en linéaire A* (GORILA, 1976–1985), via [lineara.xyz](https://github.com/mwenge/lineara.xyz/tree/568f452c7a5ec80fa292cb307ead2fc6f65d07fb) and Ryan Pavlicek’s [pyaegean transcription, revision 46a02e7e](https://github.com/ryanpavlicek/pyaegean/blob/46a02e7ecccb9db095f556a62eafd8cec828a3cf/src/aegean/data/bundled/lineara/inscriptions.json).
- **Linear B.** Federico Aurora, University of Oslo, [DĀMOS, Database of Mycenaean at Oslo](https://damos.hf.uio.no/), via Ryan Pavlicek’s [DĀMOS export v2](https://github.com/ryanpavlicek/pyaegean/releases/tag/damos-corpus-v2), 11 June 2026, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

For [the study](../README.md#1-what-exactly-did-we-count), the project normalized case and subscripts, retained sequences of at least two alphabetic labels with optional digits, classified the readings, merged identical spellings and counted occurrences. The tables summarize 14,123 source occurrences. The [repository license](../LICENSE.md) covers the project’s contributions.
