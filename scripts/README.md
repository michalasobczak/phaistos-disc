# Reproduce the four-group search

Run [find_core.py](find_core.py) from the root of this repository with Python 3.8 or later. It uses the standard library and the [two local TSV files](../data/README.md). It works offline.

```sh
python3 scripts/find_core.py
```

The default run reads from the center toward the rim and checks both dictionaries. The program prints the counts, every complete solution and the stamp values it found.

| Group | Stamps from the center | Basic combinations | Expanded combinations | Reading in the surviving set |
| --- | --- | ---: | ---: | --- |
| A1 | 18-01-13-12-02 | 425 | 520 | PO-SI-DA-I-JO |
| B8 | 18-01-13-07-15 | 80 | 108 | PO-SI-DA-E-JA |
| A6 | 12-07-45-27 | 11 | 18 | I-E-RE-U |
| B24 | 07-45-07 | 1 | 1 | E-RE-E |

Each count includes all the groups above it. For instance, 80 counts **pairs** that fit A1 and B8 together. The final row counts complete four-word sets.

## Inspect the search

```sh
python3 scripts/find_core.py --dictionary basic --trace
python3 scripts/find_core.py --dictionary expanded --trace
python3 scripts/find_core.py --from-rim
```

The program starts each search with an empty key. Its inputs are four sequences of stamp numbers and the `form` column of the selected files. Each group must match one whole spelling. Each stamp represents one label and different stamps must have different labels.

The table reports four separate searches. Within a search, the program tries the group with the fewest options first. For the basic four-group run, that is B24. Its first and last stamps are identical, so only 11 spellings qualify. The trace shows each choice, how many options remain for the other groups, and when the program backs up. Visit 1 is the empty key. The basic run finds the solution on visit 10 and finishes on visit 26. The expanded run finds it on visit 12 and finishes on visit 77.

With `--from-rim`, the program keeps the same group identifiers and reverses the reading direction within each group. Neither dictionary yields a complete set in that direction.

## Test the dependence on the dictionary

```sh
python3 -B scripts/test_find_core.py
```

The [tests](test_find_core.py) check both directions and both dictionaries. One test removes `E-RE-E` from a copy of the expanded list. No solution remains. Another adds the hypothetical spelling `TA-RA-TA` to a copy of the basic list. That admits a second set, `PE-RI-QO-TE-JO | PE-RI-QO-TA-O | TE-TA-RA-NE | TA-RA-TA`. The files on disk stay unchanged.

To try other spellings, copy the TSV files into a separate directory and pass `--data-dir PATH`. The basic run reads `basic.tsv`. The expanded run takes the union of `basic.tsv` and `additional.tsv`. Duplicate spellings count once.

## Quartet and spelling audit

[audit/INDEX.md](audit/INDEX.md) and [audit/README.md](audit/README.md) add exact enumeration of all 5,264 connected ≤9-stamp quartets, predictions using only the nine core values, Linear B spelling comparisons, and unit tests (`python3 -B scripts/audit/test_audit_quartets.py`).

## Scope and sources

The uniqueness result applies to these four preselected groups, the stated mapping rules and the supplied dictionaries. The search does not test meanings or establish the language of the Disc.

Stamp numbers follow the project transcription. Compare Jean-Pierre Olivier, [*Le disque de Phaistos*](https://doi.org/10.3406/bch.1975.2067), *Bulletin de correspondance hellénique* 99 (1975), pp. 13–14, 26 and 29. The [article](../README.md#3-where-does-poseidon-come-in) shows the four groups. The [data notes](../data/README.md#sources-and-preparation) identify the two text corpora.

The Python files use the [MIT license](../LICENSES/MIT.txt). The dictionaries and documentation have [separate terms](../LICENSE.md).
