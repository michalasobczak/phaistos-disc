# Audit Index (`scripts/audit/`)

Deterministic scripts, unit tests, and philological notes checking the four-group Poseidon hypothesis against `data/basic.tsv` and `data/additional.tsv`.

## Files

| File | Role | License |
| --- | --- | --- |
| [README.md](README.md) | Audit report: quartet enumeration, predictions from the nine core values, Linear B spelling comparisons, ablations, and follow-up controls | CC BY-NC-SA 4.0 |
| [audit_quartets.py](audit_quartets.py) | Standard-library CLI reproducing the numerical comparisons in `README.md` (`--quick` ~1s; `--full` exact 5,264-quartet enumeration) | MIT |
| [test_audit_quartets.py](test_audit_quartets.py) | `unittest` suite checking core transcription parity, the `A1+B8` 36-quartet comparison, direct predictions, `B11`, separate frequency ablations, and Linear B spelling checks | MIT |

## Commands (from repository root)

```sh
# 1. Existing regression tests
python3 -B scripts/test_find_core.py

# 2. Audit unit tests (<2s)
python3 -B scripts/audit/test_audit_quartets.py

# 3. Quick audit summary (direct predictions, A1+B8, spelling comparisons, ablations)
python3 scripts/audit/audit_quartets.py --quick

# 4. Full exact 5,264-quartet enumeration across basic, Linear B-inclusive, and expanded lists
python3 scripts/audit/audit_quartets.py --full --out scripts/audit/results.json
```

## Verified Results

| Check | Result | Section |
| --- | --- | --- |
| Connected ≤9-stamp quartets (direction-invariant) | **5,264** eligible subsets | [README.md §1](README.md#1-all-connected-four-group-quartets) |
| Unique quartets (`basic.tsv` / LB-inclusive / expanded) | **44 / 38 / 19** center→rim; **43 / 40 / 20** rim→center | [README.md §1](README.md#1-all-connected-four-group-quartets) |
| Matched `A1 + B8` (36 connected 9-stamp quartets) | 3 unique in `basic.tsv`; only `A6 + B24` stays unique in expanded (`1/1/1`) | [README.md §1](README.md#1-all-connected-four-group-quartets) |
| Direct predictions from the 9 core stamps alone | **3** groups fully spelled (`A26 SI-DA-I-JO`, `A30 SI-DA`, `B30 E-RE`): **0/3** in `basic.tsv`, 1 broken (`e-re[`) in expanded (vs. 5/34 c2r and 10/34 r2c predicting unique quartets) | [README.md §2](README.md#2-what-the-nine-core-stamps-predict-alone) |
| Linear B spelling comparisons on §5 readings | 6 bigrams (`U-U`, `U-I`, `A2-U`, `O-E`, `PU-U`, `PO-E`) and `-SU-I-JO` all **0/3,311** in Linear B `basic.tsv`; `-I-JO` at **21.31%** (13/61; 17.31% distinct intact) vs **0.60%** (20/3,311) | [README.md §3](README.md#3-linear-b-spelling-comparisons-and-philological-notes) |
| Frequency ablations (`combined >= 2`: 1,157; `linear_b >= 2`: 1,074) | **0** Poseidon core solutions under either filter; **8/60** intact §5 groups (6 distinct spellings) survive | [README.md §4](README.md#4-dictionary-coverage-script-mixing-and-ablations) |
| Epigraphic structure (rim→center) | `02` strictly initial **19/19** (`02-12` 13×); deduplicated stroke split **4/4** vs **0/4** on `45-07` & `31-26` stems | [README.md §5](README.md#5-reading-direction-and-oblique-strokes) |
