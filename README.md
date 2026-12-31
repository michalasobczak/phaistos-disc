<p align="center"><sub>PREPRINT · THE PHAISTOS DISC · RESEARCH ENTRY 1702</sub></p>

<h1 align="center">Poseidon on the Phaistos Disc?</h1>

<p align="center"><em>“Your priest prays for rowers (...) May all return from afar”</em></p>

<p align="center">A proposed reading of four linked groups of signs using dictionary matching</p>

<p align="center">
  <strong>Michał Sobczak</strong><br>
  Phaistos Disc Independent Research<br>
  30 December 2026
</p>

## Abstract

Can more than one set of words fit four selected groups on the Phaistos Disc? We compared the pattern of signs with 3,652 spellings from Linear A and Linear B inscriptions. We read from the center toward the rim. We assumed that each stamp always represents the same syllable and that different stamps have different values.

We found **80 pairs** of words that fit A1 and B8. Adding A6 left **11 triples**. Only **one** of those triples gave a dictionary word in B24. Two words in this set of four, **PO-SI-DA-I-JO** and **PO-SI-DA-E-JA**, appear on a single tablet from Pylos (PY Tn 316). We knew this pair before choosing the groups.

<p align="center">
  <strong>Keywords</strong><br>
  Phaistos Disc · Poseidon · Linear A and Linear B<br>
  Mycenaean Greek · dictionary matching
</p>

## Contents

1. [What exactly did we count?](#1-what-exactly-did-we-count)
2. [How does the program find a key?](#2-how-does-the-program-find-a-key)
3. [Where does Poseidon come in?](#3-where-does-poseidon-come-in)
4. [Rowers, tripods and tribute](#4-rowers-tripods-and-tribute)
5. [A proposed reading of all 61 groups](#5-a-proposed-reading-of-all-61-groups)
6. [Poseidon, guard the rowers](#6-poseidon-guard-the-rowers)
7. [The 45 stamps and their syllables](#7-the-45-stamps-and-their-syllables)
8. [Index of research topics](#8-index-of-research-topics)

## 1. What exactly did we count?

> We first counted the word combinations that fit four selected groups. We then kept their nine stamp values fixed and counted how many groups one key could match across both faces. We excluded A8, the only damaged group, leaving 60 of 61.

### How do the two dictionaries differ?

The [**basic dictionary**](data/basic.tsv) contains 3,652 forms preserved in full. We found 3,311 forms of Mycenaean Greek written in Linear B in the DĀMOS database and 359 Linear A forms in pyaegean. The syllable values used for Linear A are conventional. We counted the 18 forms shared by both lists only once.

The **expanded dictionary** combines the basic list with [1,659 additional spellings](data/additional.tsv), giving **5,311 distinct forms**. The additions include damaged or uncertain readings, editorial restorations and cases where the word boundaries are unclear. Three tablets from Pylos (PY Ad 697, Na 1052 and Na 1357) preserve `E-RE[`. The bracket marks a break after RE. The word may have been longer. The [data notes](data/README.md) explain how we counted the forms and where to find each example.

### How does the program choose words?

Suppose we try **A-ME-A** for stamps `07–45–07` in B24. The middle of A6 must then read A-ME. The dictionary contains no word of the form `?-A-ME-?`, so the program tries the next word in B24. Each question mark stands for one syllable.

Reading A1, B8, A6 and B24 from the center, we find the same single set of four words in both dictionaries. Reading from the rim, we find none. These four groups form the **core of the reading**. We assigned one syllable to each of their nine stamps, for example **18 = PO**. We kept these assignments on both faces of the Disc.

## 2. How does the program find a key?

> A key assigns syllables to stamps. If we set 07 = E, we read every impression of stamp 07 as E. No other stamp in that key can stand for E.

Run `python3 scripts/find_core.py` from the repository root to reproduce the four-group search with both dictionaries. The [program and instructions](scripts/README.md) include a step-by-step trace and a test in the opposite direction.

### Flowchart of the backtracking search

The program chooses the group with the shortest list of compatible words. It tries them one at a time, carrying the syllable values over to the other groups. Once every group has a word, the program records the key. After finding a solution or reaching the end of a list, it undoes the last choice and tries the next word. It stops when there are no more choices to revisit.

![The program starts with the groups, reading direction and dictionary. It checks word lengths and repeated signs, tries the most constrained group first, records each solution and backtracks until it has exhausted the lists.](figures/search.png)

### Four groups read from the center

B24 admits 11 words, A1 and B8 admit 425 each, and A6 admits 1,239. The program starts with B24. When it tries **E-RE-E** there, only **I-E-RE-U** remains for A6. It now has two choices for B8.

| Trial in B8 | Meaning in B8 | Result in A1 | Completing A1 |
| --- | --- | --- | --- |
| A-KI-PI-E-TE | Unknown | `A-KI-PI-I-?` | No match. Return to B8. |
| **PO-SI-DA-E-JA** | To Poseidaia | `PO-SI-DA-I-?` | **PO-SI-DA-I-JO** (Poseidon’s sanctuary?) |

The program found the solution at step 10. It found no second solution in the next 16 steps.

## 3. Where does Poseidon come in?

> A1 has five different signs. B8 adds only 07 and 15, and A6 adds only 45 and 27. All the signs in B24 already occur in A6. Together they give **5 + 2 + 2 + 0 = 9 stamps**.

We number the groups from the rim, but in this trial we read from the center. We reverse both the order of the groups and the order of the signs within each group. A1 and B8 lie on opposite faces of the Disc. Both begin with stamps **18–01–13**, so their first three syllables must be the same.

### How the four core groups constrain one another

The rightmost column counts words for A1 alone, then pairs for A1 and B8, triples after adding A6, and finally sets of four words. The syllables beneath the signs belong to the only set that fits all four groups.

![A1, PO-SI-DA-I-JO, Poseidon’s sanctuary? 425 words. B8, PO-SI-DA-E-JA, to Poseidaia, 80 pairs. A6, I-E-RE-U, priest, 11 triples. B24, E-RE-E, to row, 1 set.](figures/four-groups.png)

**From one word to three.** A1 admits 425 words with five distinct syllables. The shared opening of A1 and B8 allows 80 pairs. A6 begins with stamps 12 and 07, the fourth sign of A1 and the fourth sign of B8 respectively. That leaves 11 triples.

**Why does B24 decide the outcome?** Stamps 07–45–07 repeat the second, third and second signs of A6. If we put TE-TA-RA-NE in A6, we get TA-RA-TA in B24. The dictionary contains no such word. Of the 11 triples, only the one with I-E-RE-U gives a dictionary word in B24, **E-RE-E**.

### Two spellings on one tablet

The reverse of the Pylos tablet **PY Tn 316** has **PO-SI-DA-I-JO** in line 1. The front has **PO-SI-DA-E-JA** in line 4. The first spelling may refer to a sanctuary of Poseidon. The second names the goddess Poseidaia. The word **I-E-RE-U**, “priest,” appears on a different tablet, **PY En 74.16**.

![The nine stamps and their syllables. 01 SI, 02 JO, 07 E, 12 I, 13 DA, 15 JA, 18 PO, 27 U and 45 RE.](figures/core-stamps.png)

## 4. Rowers, tripods and tribute

> We kept the nine syllables from the core. The tables compare meanings on the tablets with the words of the prayer in [Section 6](#6-poseidon-guard-the-rowers).

### Linked readings

At least two syllables follow from other groups.

| Group | From other groups | Reading | On the tablet | In the prayer | New values |
| --- | --- | --- | --- | --- | --- |
| B1 | `E-?-?-I-JO` | E-RA-TE-I-JO | From E-ra-to | From afar (B2–B1) | 40 = RA, 22 = TE |
| B27 | `E-PO-?-?-?` | E-PO-ME-NE-WE | To Epomeneus? | *Companion* | 39 = ME, 30 = NE, 09 = WE |
| B11 | `RA-?-?-JO` | RA-KU-RO-JO | Of Ra-ku-ro | *Gracious* | 36 = KU, 26 = RO |
| A3, B20 | `E-RE-?` | E-RE-TA | Rowers | **rowers** | 29 = TA |

### Proposed readings

Other groups supply at most one syllable.

| Group | From other groups | Reading | On the tablet | In the prayer | New values |
| --- | --- | --- | --- | --- | --- |
| A24 | `?-?-PO-?` | TI-RI-PO-DE | Two tripods | **tripods** | 19 = TI, 17 = RI, 06 = DE |
| A28, A31 | `?-?-?` | DO-SO-MO | Tribute | **Tribute** | 38 = DO, 03 = SO, 10 = MO |

**B1 · “from afar.”** In the plea for a safe return, “from” falls on B2 and “afar” on B1. B8 gives us E and A1 gives us the ending I-JO. Only E-RA-TE-I-JO fits in either dictionary. On PY On 300.5–5a, the word combines with KO-RE-TE-RI to mean “to the governor from E-ra-to.”

**B27 · “Companion.”** The rowers address Poseidon this way to ask him to be with them at sea. On PY Vn 851.6, E-PO-ME-NE-WE probably means “to Epomeneus.” PY Nn 831.8 has E-PO-ME-NE-U, “Epomeneus,” with the last sign uncertain. The final stamp in B27, 09, cannot stand for U because stamp 27 already has that value in I-E-RE-U (A6).

**B11 · “Gracious.”** For the prayer, we take Ra-ku-ro to be a name that expresses a wish. The literary rendering conveys the rowers’ plea for Poseidon’s favor. On PY En 659.15, the name Ra-ku-ro appears in the genitive and identifies a landholder. The core gives us JO. Taking RA from B1 narrows the choice from 97 words to five. Adding RO from PA-RO-SU in A9 leaves RA-KU-RO-JO.

**A3 and B20 · “rowers.”** In A3 the priest prays for the rowers. In B20 the rowers themselves ask to be saved. Four words in the basic dictionary fit `E-RE-?`. On PY An 724.1, E-RE-TA means “rowers,” and in lines 4 and 6 E-RE-E means “to row.”

With the core fixed, **29 = TA** gives up to **26 matches** in the basic dictionary. Any other value gives at most **25**. A3 and B20 contain the same three stamps, so this one spelling earns two points. [Count each distinct sequence only once](journal/1601-1700/1697-rowers-on-both-faces.md), and other values for stamp 29 can tie for first place.

Choosing **29 = TA** rules out DI-WI-JE-WE in B29, which would require **29 = WE**. DI-WI-JE-WE occurs alongside Poseidon’s name on eleven tablets from Pylos.

**A24 · “tripods.”** A vessel sign and the number 2 appear beside TI-RI-PO-DE on PY Ta 641.1. In the line “Sacred tripods stand,” the word “sacred” is a conjecture for the neighboring group A25. Only PO comes from the core. Eleven words in the basic dictionary fit A24.

**A28 and A31 · “Tribute.”** The priest begins his first two lines with this word. On PY Es 729.1, DO-SO-MO is followed by PO-SE-DA-O-NE, “to Poseidon.” Stamps 38–03–10 occur in none of the other 21 matched groups.

## 5. A proposed reading of all 61 groups

> The key covers **37 of the 45 stamps**. We matched **23 groups to 20 distinct words** in the basic dictionary.

Rust marks the core and green marks dictionary matches. **Bold** indicates a known meaning or the spelling in A1. Gray indicates no translation. The syllables in yellow can vary in the prayer. A question mark in a spelling stands for an unknown syllable. A square (□) marks damage to the clay.

*Meanings with a question mark* are conjectures. “Cf.” points to a similar spelling. A dagger (†) marks a break, addition or erasure. **B30 is intact.** The asterisk indicates that the spellings on the tablets break off after E-RE.

![Side A, center to rim. A31 DO-SO-MO, A30 SI-DA, A29 ?-WO-PA-U-U-I-JO, A28 DO-SO-MO, A27 PA-TI-SA, A26 SI-DA-I-JO, A25 I-RO-SU, A24 TI-RI-PO-DE, A23 U-PO-?-MA-U-I-JO, A22 RO-SU-I-JO, A21 SI-PU₂, A20 PO-SA-MO-A₂-U-JO, A19 RO-SU-I-JO, A18 SA-MI, A17 ?-WO-PA-U-U-I-JO, A16 RO-SU-I-JO, A15 SI-PU₂, A14 PO-SA-MO-A₂-U-JO, A13 TO-ME, A12 DO-SA-?-I-JO, A11 E-RA-?-SI, A10 PA-TI-?-I-JO, A9 PA-RO-SU, A8 □-PO-DE-I-JO, A7 O-KE-U, A6 I-E-RE-U, A5 MI-RA-?-I-JO, A4 PU-TA-TA, A3 E-RE-TA, A2 I-RA-?, A1 PO-SI-DA-I-JO. Side B, center to rim. B30 E-RE, B29 A₂-SA-PU-TA, B28 E-SA-PA-DE-JO, B27 E-PO-ME-NE-WE, B26 O-E-KU-TA-TE, B25 ?-PO-SA-E, B24 E-RE-E, B23 PA-PO-E, B22 A₂-SA-PU-U, B21 O-E-KU-TA-TE, B20 E-RE-TA, B19 DA-O-TA, B18 O-E-KU-TA, B17 SI-U-WE-JO, B16 MI-ME-?-PA-DE, B15 SI-MI-TA, B14 PO-MA-KO, B13 PA-?-?-?-TA, B12 SI-DO-A₂-U, B11 RA-KU-RO-JO, B10 PA-RA-?-E, B9 A₂-RU-WO-TE, B8 PO-SI-DA-E-JA, B7 MI-ME-SI-DA, B6 ?-PO-SA-KO, B5 I-?-?-MI, B4 U-A₂-TE, B3 ?-SA-WO-JO, B2 PA-E-RE-U, B1 E-RA-TE-I-JO.](figures/both-sides.png)

## 6. Poseidon, guard the rowers

<p align="center"><em>A modern prayer · 61 groups, 61 English words</em></p>

Above each line we give the group and stamp numbers and the syllables from [Section 5](#5-a-proposed-reading-of-all-61-groups). “Gifts to Hera” renders the whole line A13–A11.

**Bold** indicates a meaning known from the tablets. *Italics* mark our interpretation. Gray words, such as “Squalls” and “Wine,” are our own additions. The syllables in yellow can change without affecting the English words in **bold** or *italics*.

![The priest, side A. Tribute, O Sea! Tribute, mighty King! Sacred tripods stand. Glory, great Lord! Glory, deep Sea! Glory, great Lord! Gifts to Hera. Embroidered cloak, goblet. Your priest prays for rowers. Hear, Poseidon! The rowers, side B. Squalls tear sails. Companion, our helper, row alongside. Save our rowers! An offering. Wine, oil, grain. Guide by starlight. Gracious One, today Poseidaia’s cup brims. May all return from afar.](figures/prayer.png)

## 7. The 45 stamps and their syllables

> This is the key used in the prayer in [Section 6](#6-poseidon-guard-the-rowers). We assigned syllables to 37 stamps. A dash marks the eight stamps that occur in none of the 23 groups matched in the basic dictionary.

**What does the 2 in A₂ and PU₂ mean?** Scholars use it to distinguish these signs from A and PU. In Linear B, A₂ is read as “ha” and PU₂ as “pu” with an aspirated *p* (Judson 2022, pp. 138–139). On KN As 1516.4, SI-PU₂ is a man’s name. If we change only the value of stamp 28, SI-KA, SI-TU and SI-ZA also fit A15 and A21.

![Stamp number, syllable and number of impressions. 01 SI × 11, 02 JO × 19, 03 SO × 2, 04 — × 1, 05 — × 1, 06 DE × 4, 07 E × 18, 08 O × 5, 09 WE × 2, 10 MO × 4, 11 TO × 1, 12 I × 17, 13 DA × 6, 14 MA × 2, 15 JA × 1, 16 KO × 2, 17 RI × 1, 18 PO × 12, 19 TI × 3, 20 — × 2, 21 — × 2, 22 TE × 5, 23 SA × 11, 24 — × 6, 25 A₂ × 7, 26 RO × 6, 27 U × 15, 28 PU₂ × 2, 29 TA × 11, 30 NE × 1, 31 SU × 5, 32 — × 3, 33 MI × 6, 34 PU × 3, 35 PA × 11, 36 KU × 4, 37 WO × 4, 38 DO × 4, 39 ME × 4, 40 RA × 6, 41 — × 2, 42 RU × 1, 43 — × 1, 44 KE × 1, 45 RE × 6.](figures/syllables.png)

## 8. Index of research topics

We grouped the research topics into blocks of 100 rounds, following the numbering in the journal. The last two rounds concern seven linked words and the Poseidon hypothesis.

| Rounds | Main topics |
| --- | --- |
| [1–100](journal/0001-0100) | Transcription of the Disc, rhythm, repetitions and the first dictionaries |
| [101–200](journal/0101-0200) | Photographs, damage to A8 and comparisons with Cretan scripts |
| [201–300](journal/0201-0300) | Refrains, recipients of gifts and attempts to read both faces with one key |
| [301–400](journal/0301-0400) | Names from Knossos, word meanings and verb forms |
| [401–500](journal/0401-0500) | Zakros, accounting vocabulary, hymns and Akkadian texts |
| [501–600](journal/0501-0600) | Workshops, wool, oil and ways of combining syllables |
| [601–700](journal/0601-0700) | Dedications, the speech of priests, lists and instructions |
| [701–800](journal/0701-0800) | Oblique strokes, lists of people, name endings and ritual texts |
| [801–900](journal/0801-0900) | Word stems, sentence structure and comparisons across eight languages |
| [901–1000](journal/0901-1000) | Shepherds, land, Demeter and matching entire utterances |
| [1001–1100](journal/1001-1100) | Greek poetry, word boundaries and reconstructions of earlier languages |
| [1101–1200](journal/1101-1200) | Egyptian texts, people’s roles, cut marks and the order of stamping |
| [1201–1300](journal/1201-1300) | Reading direction, grammar and different signs with the same sound |
| [1301–1400](journal/1301-1400) | Tests on known texts, Cyprus, sign geometry and incised marks |
| [1401–1500](journal/1401-1500) | Photographs of artifacts, word division and predicting endings |
| [1501–1600](journal/1501-1600) | Linear A formulas, sets of ten signs and damaged passages |
| [1601–1700](journal/1601-1700) | Rowers, Cretan towns, the Lady of the Labyrinth and the Poseidon hypothesis |
| [1701–1702](journal/1701-1800) | Seven linked words and a test of the Poseidon hypothesis |

### How much computation did we perform?

Over more than two weeks of continuous analysis, we performed more than two quadrillion computations (2,000 trillion) across 1,702 trials.

---

[License](LICENSE.md) · [Dictionary sources](data/README.md#sources-and-preparation)
