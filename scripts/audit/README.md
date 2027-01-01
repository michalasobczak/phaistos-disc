# Quartet Enumeration, Direct Predictions, and Linear B Comparisons

`audit_quartets.py` and `test_audit_quartets.py` run offline with the Python standard library against `data/basic.tsv` and `data/additional.tsv`. The script reproduces the four-group result at commit `fd53327`, checks what the nine core stamp values predict with no extra assignments, compares the §5 readings with Linear B spelling frequencies in `basic.tsv`, and outlines four follow-up controls building on Rounds 1617, 1648, 1659, 1689, and 1697.

See [INDEX.md](INDEX.md) for the file list and commands.

---

## Background: Chronology and Graphic Comparisons

Pernier recovered the Disc with Linear A tablet `PH 1` in Room 8 of the northeastern annex at Phaistos. Recent studies favor an MM IIIA context—c. 1700–1600 BCE in the conventional chronology, or MM II–IIIB (1900–1700 BCE) in the high chronology (Davis 2026, 22)—though Meissner and Salgarella (2024, 142) note the context was displaced and Montecchi, Streccioni, and Ferrara (2024, 273–274) allow manufacture as early as MM IIB. The date of Linear B's adaptation from Linear A remains uncertain, with Judson (2020, 20 n. 56) placing it roughly between 1600 and 1390 BCE. If the Disc did record an early form of Greek, the forms in `basic.tsv` still do not represent spoken Greek—they reflect Linear B's later scribal conventions (dropped final consonants, a single `r/l` series, glide conventions, and specialized doublets). Matching an MM III Cretan script one-to-one against those tablet spellings assumes strong continuity in scribal conventions that deserves a separate test.

Published graphic comparisons offer another way to constrain the search. Younger, as summarized by Meissner and Salgarella (2024, 145, Table 7.1), compares stamps `08` (CH 009 / AB 28 `i`), `12` (CH 047 / AB 78 `qe` or AB 77 `ka`), `19` (CH 027 / AB 01 `da`, also Arkalochori AA 02 on p. 143), `23` (CH 062 / AB 06 `na`), `34` (CH 021 / AB 39 `pi`), and `35` (CH 025 / AB 04 `te`) with Cretan Hieroglyphic and Linear A signs, although Meissner and Salgarella question several of these equations (`12`, `23`, and `34` in particular). Davis (2026, 317–318, Table 8.2) also compares `29` with AB 80 `ma` (compared separately with an unnumbered Cretan Hieroglyphic cat-mask motif by Ferrara, Montecchi, and Valério 2022, App. 3, 109). None of those seven proposed Linear A correspondences agrees with the §7 key under conventional transliteration (`08=O`, `12=I`, `19=TI`, `23=SA`, `29=TA`, `34=PU`, `35=PA`). Their phonetic implications remain open, yet testing them as constraints would show how much the result depends on unrestricted assignments.

---

## 1. All Connected Four-Group Quartets

The 60 intact Phaistos Disc groups (excluding damaged `A8`) reduce to 52 distinct sign sequences. Across those 52 sequences, **5,264** connected four-sequence subsets use at most nine distinct stamp types. Two sequences count as connected when they share a stamp directly or through another sequence in the quartet. That 5,264 denominator depends only on the Disc itself, not on direction or dictionary.

Running the one-to-one rules of [`scripts/find_core.py`](../find_core.py) over all 5,264 subsets:

| Dictionary | Unique center-to-rim | Unique rim-to-center | Share of 5,264 |
| --- | ---: | ---: | ---: |
| Basic (`basic.tsv`, 3,652) | **44** | **43** | 0.84% / 0.82% |
| Linear B-inclusive (3,311) | **38** | **40** | 0.72% / 0.76% |
| Expanded (5,311) | **19** | **20** | 0.36% / 0.38% |

Any single quartet rarely has a unique solution (~0.8% in `basic.tsv`), yet searching all 5,264 turns up roughly forty unique quartets per direction in the basic and Linear B-inclusive dictionaries and roughly twenty in the expanded dictionary.

### The 36 connected nine-stamp quartets containing `A1` and `B8`

Narrowing to the **36** connected nine-stamp quartets that contain both `A1` and `B8` leaves three unique center-to-rim solutions in `basic.tsv`:

| Other two groups | Readings (`A1` / `B8` / other two) | Basic | Linear B-inclusive | Expanded |
| --- | --- | ---: | ---: | ---: |
| `A6 + B24` | `PO-SI-DA-I-JO` / `PO-SI-DA-E-JA` / `I-E-RE-U`, `E-RE-E` | **1** | **1** | **1** |
| `A16 + A26` | `E-RE-U-TE-RA` / `E-RE-U-TI-JA` / `PO-RO-TE-RA`, `RE-U-TE-RA` | 1 | 1 | 2 |
| `A30 + B25` | `KE-U-PO-DA-O` / `KE-U-PO-DE-JA` / `U-PO`, `E-KE-ME-DE` | 1 | 1 | 13 |

Among these 36 subsets, `{A1, B8, A6, B24}` is the only one that stays unique once `additional.tsv` is added. Across all 5,264 quartets, only 4 of the 44 center-to-rim and 4 of the 43 rim-to-center unique solutions survive dictionary expansion. Because the Pylos pair was known before the four groups were chosen (Abstract; Round 1695), uniqueness inside those four cells still cannot establish that the nine sound values are right.

---

## 2. What the Nine Core Stamps Predict Alone

Locking only the nine core values (`01=SI, 02=JO, 07=E, 12=I, 13=DA, 15=JA, 18=PO, 27=U, 45=RE`) and assigning no further stamps fully spells out **three** other intact groups on the Disc:

| Group | Reading from the 9 core stamps | In `basic.tsv`? | In expanded list? |
| --- | --- | --- | --- |
| `A26` | `SI-DA-I-JO` | No | No |
| `A30` | `SI-DA` | No | No |
| `B30` | `E-RE` | No | Yes (broken `e-re[` only) |

None of the three is a complete spelling in `basic.tsv`. As [`data/README.md`](../../data/README.md) documents, `E-RE` comes only from broken tablet edges `e-re[` (`PY Ad 697`, `Na 1052`, `Na 1357`). Across the full enumeration, 34 of the 44 center-to-rim and 34 of the 43 rim-to-center unique quartets fully determine at least one additional group; of those, **5/34 (5/44 overall)** center-to-rim and **10/34 (10/43 overall)** rim-to-center produce at least one direct match in `basic.tsv` without fitting extra stamps.

Every other matched word in §5 (`DO-SO-MO`, `TI-RI-PO-DE`, `E-RE-TA`, `E-PO-ME-NE-WE`, `RA-KU-RO-JO`) requires assigning new, previously free stamps to match the dictionary.

---

## 3. Linear B Spelling Comparisons and Philological Notes

Comparing the 61 §5 readings against the 3,311 Linear B-inclusive forms in `data/basic.tsv` and standard Mycenaean orthography (Ventris & Chadwick 1956, Ch. II.5 §§1–15; Meißner in Killen 2024, Ch. IV.3; Judson 2020, Ch. 2) highlights several patterns worth testing against rival keys.

### Unattested spelling sequences

Six bigrams and one three-sign ending in the §5 readings do not occur in the 3,311 Linear B-inclusive forms of `basic.tsv`. Some involve environments where Mycenaean scribes normally wrote a glide (`w` after `u`, though exceptions such as `PU-I-RE-WI` exist in `basic.tsv`), while others are simply unattested in this dictionary:

| Sequence in §5 | Linear B `basic.tsv` count (of 3,311) | Disc groups in §5 | Notes |
| --- | ---: | --- | --- |
| `U-U` | **0** | `A17`, `A29` (`?-WO-PA-U-U-I-JO`) | Absent from `basic.tsv` and checked Linear A data (note that other doubled vowels such as `E-E-SI`, `E-E-TO`, and `O-O-PE-RO-SI` do occur in Linear B) |
| `U-I` | **0** | `A17`, `A23`, `A29` | Separate signs `U-I` unattested in `basic.tsv`; post-`u` glide `u-wi` is usual |
| `-SU-I-JO` | **0** | `A16`, `A19`, `A22` (`RO-SU-I-JO`) | Post-`u` glide environment |
| `A2-U` | **0** | `A14`, `A20`, `B12` | Unattested in `basic.tsv` |
| `O-E` | **0** | `B18`, `B21`, `B26` (`O-E-KU-TA[-TE]`) | Unattested in `basic.tsv` |
| `PU-U` | **0** | `B22` (`A2-SA-PU-U`) | Unattested in `basic.tsv` |
| `PO-E` | **0** | `B23` (`PA-PO-E`) | Unattested in `basic.tsv` |

As a qualification on glide variation, Ventris and Chadwick (1956, 44) describe the general glide convention, while Meißner (2024, 116) explicitly notes spelling variation and cites `i-e-re-u` itself as an attested variant. In `basic.tsv`, both `I-E-RE-U` (2 occurrences) and `I-JE-RE-U` (4) are attested for the priest's title; the corresponding feminine forms `I-E-RE-JA` and `I-JE-RE-JA` occur 0 and 14 times respectively.

### Frequency of final `-I-JO`

In `basic.tsv`, final `-I-JO` appears in **20 of 3,311** Linear B-inclusive spelling types (**0.60%**; standalone `I-JO` appears separately 4 times). Under the §5 center-to-rim key, reversing the recurring `02-12-...` sequence produces final `-I-JO` in **13 of 61** total groups (**21.31%**), **12 of 60** intact groups (**20.00%**), **9 of 52** distinct intact sequences (**17.31%**), and **4 of 38** distinct fully assigned readings (**10.53%**). The exact ratio depends on the denominator, yet the excess over Linear B spelling types survives deduplication and arises mechanically once `02 = JO` and `12 = I` are fixed in center-to-rim order.

### Specialized Linear B doublets (`A2 = /ha/`, `PU2 = /pʰu/`)

The §7 key assigns stamp `25` to `A2` (`/ha/`, 7 impressions) and stamp `28` to `PU2` (`/pʰu/`, 2 impressions). Both are specialized Linear B doublets. Judson (2020, 44–46, 54–58) identifies no known Linear A counterpart for `A2`, whereas `PU2` has a clear antecedent in Linear A `AB 29`. Projecting these particular Mycenaean distinctions onto the Disc requires independent justification.

### Syntax, Poseidon's stem, and lexical comparanda

The §5 readings have not yet yielded a connected Mycenaean syntactic analysis, and the article explicitly labels §6 a modern prayer rather than a grammatical translation. The secure Linear B forms of Poseidon's name use `PO-SE-DA-` (`PO-SE-DA-O`, `PO-SE-DA-O-NE` 13×, `PO-SE-DA-O-NI`, `PO-SE-DA-O-NO`), while `PO-SI-DA-I-JO` is generally interpreted as a substantivized adjective referring to his sanctuary (Aura Jorro, *DMic* II, 153–156)—an interpretation the article itself notes on `A1`. The article also marks the comparison of `A30` (`SI-DA`, absent from `basic.tsv`) with later Boeotian *sídā* (σίδη, "pomegranate") as uncertain; Beekes (*EDG*, 1329, citing neuter plural *sílbia* and *síbdē*) classifies σίδη as Pre-Greek. Finally, `A9` (`PA-RO-SU`, HT 20) and `B15` (`SI-MI-TA`, HT 96a) are Linear A-only forms from Hagia Triada.

---

## 4. Dictionary Coverage, Script Mixing, and Ablations

Across all 61 groups under the §5 key: 23 groups (20 distinct spellings) match `basic.tsv`, 1 (`B30`) matches only `additional.tsv`, **21** spell complete strings absent from both lists, **15** remain partly unassigned, and 1 (`A8`) is damaged. Round 1689 already shows unconstrained matching hits **31/60 center-to-rim** and **30/60 rim-to-center**, so whole-Disc match totals do not separate the Poseidon key—or reading direction—from arbitrary high-scoring keys.

`basic.tsv` pools **3,293** Linear B-only forms with **341** Linear A-only forms and **18** shared forms (3,311 Linear B-inclusive). On `B11`, the core plus `40 = RA` leaves 5 admissible spellings (`RA-KU-RO-JO`, `RA-MI-NI-JO`, `RA-RI-DI-JO`, `RA-SU-TI-JO`, `RA-WO-TI-JO`—matching the README's `97 → 5 → 1` once core `01 = SI` rules out `RA-WA-SI-JO`). Narrowing those 5 to `RA-KU-RO-JO` depends on importing `26 = RO` from Linear A-only `PA-RO-SU`.

Single-occurrence spellings make up **2,495 of 3,652** entries in `basic.tsv` (68.32%) and **14 of 20** distinct matched words in §5 (70.0%). Filtering to forms attested at least twice (`1,157` combined; `1,074` with `linear_b >= 2`) leaves **0** solutions for the Poseidon quartet under either filter and drops §5 from 23/60 to **8 intact groups (6 distinct spellings)**: `DO-SO-MO` (`A28, A31`), `E-RE-TA` (`A3, B20`), `E-RE-E` (`B24`), `I-E-RE-U` (`A6`), `O-KE-U` (`A7`), and `E-PO-ME-NE-WE` (`B27`).

---

## 5. Reading Direction and Oblique Strokes

Reading rim-to-center (the conventional epigraphic direction; Montecchi, Streccioni, and Ferrara 2024, 272), stamp `02` stands strictly first **19/19 times**, with **13/19** opening `02-12-...`.

Extending the project's stroke checks (Rounds 59, 733, 1041, 1199, 1446, 1456), deduplicating identical sequences on the repeated rim-to-center stems `45-07` and `31-26` gives **4/4** unsuffixed sequences with an oblique stroke against **0/4** sequences followed by `12` or `35`. Reversing to center-to-rim moves those strokes onto word-initial signs (assigned values `E`, `RO`, `O`, `SI`, `PA`, `TI`, `PO`, `DO`, plus unassigned `?` on `B3` and `B6`) with no shared pattern.

---

## 6. Four Follow-Up Benchmarks

1. **Score every unique quartet on the same footing.** For all 44 center-to-rim and 43 rim-to-center unique quartets, record (a) direct predictions using only the original assignments and `basic.tsv` hits, (b) survival under dictionary expansion, and (c) extension coverage under an identical optimizer, separating occurrence-weighted and distinct-sequence counts and excluding duplicate copies of core sequences from the evaluation set.
2. **Compare spelling frequencies against rival keys and known Greek texts.** Measure how often rival keys and real Linear B passages produce unattested bigrams or comparable `-I-JO` frequencies.
3. **Run syllable-shuffled and partial-coverage known-text controls.** Pair deterministic syllable-shuffled dictionaries (sorted input before shuffling, logging deduplicated size and accidental real-word overlap) with anonymized ~60-word Mycenaean and Cypriot Syllabic passages where 25–50% of words are withheld from the reference list (extending Rounds 1617 and 1659).
4. **Separate scripts and test contemporaneous Cretan priors.** Keep Linear A and Linear B in separate dictionaries, and test published Cretan Hieroglyphic and Linear A graphic comparisons while allowing allographs, determinatives such as initial `02`, and stroke-marked endings instead of a strict 1-to-1 whole-word bijection.

---

## References

- Aura Jorro, F. (1993). *Diccionario Micénico* (*DMic*), Vol. II. Madrid: CSIC. (pp. 153–156, s.v. `po-se-da-o` and derivatives).
- Beekes, R. (2010). *Etymological Dictionary of Greek* (*EDG*). Leiden: Brill. (p. 1329, s.v. σίδη).
- Davis, B. (2026). *The Undeciphered Aegean Scripts: Linguistic Investigations into the Languages They Encode*. Cambridge University Press. (pp. 22, 317–318, Table 8.2).
- Duhoux, Y. (1983). "Les langues du linéaire A et du disque de Phaestos." *Minos* 18: 33–68. (p. 34 n. 2).
- Ferrara, S., Montecchi, B. & Valério, M. (2022). "The Relationship between Cretan Hieroglyphic and Linear A: A Palaeographic and Structural Approach." *Pasiphae* 16: 81–109. (Appendix 3, p. 109).
- Judson, A. P. (2020). *The Undeciphered Signs of Linear B: Interpretation and Scribal Practices*. Cambridge University Press. (pp. 19–20, 37, 44–46, 54–58).
- Meißner, T. (2024). "The spelling rules." In J. T. Killen (ed.), *The New Documents in Mycenaean Greek*, Ch. IV.3, pp. 113–125. Cambridge University Press.
- Meissner, T. & Salgarella, E. (2024). "The Relationship between Cretan Hieroglyphic and the Other Cretan Scripts." In Civitillo, Ferrara & Meissner (eds.), *Cretan Hieroglyphic*, Ch. 7, pp. 134–164 (esp. §7.4, pp. 142–146, Table 7.1). Cambridge University Press.
- Montecchi, B., Streccioni, M. & Ferrara, S. (2024). "A Linear A Offspring or a Multi-source Creation? Some Remarks on the Origin of the Phaistos Disk and the Arkalochori Axe." *Pasiphae* 18: 271–281. DOI: `10.19272/202433301018`. (pp. 272–275, 280).
- Ventris, M. & Chadwick, J. (1956). *Documents in Mycenaean Greek*. Cambridge University Press. (Ch. II.5 §§1–15, pp. 42–48).
