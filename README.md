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
9. [Alternatives to the four-group Poseidon reading](#9-alternatives-to-the-four-group-poseidon-reading)
10. [**Review**](#10-review) · [Tom di Mino on the four-group reading](#tom-di-mino-on-the-four-group-reading)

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

## 9. Alternatives to the four-group Poseidon reading

> **How often does a different quartet also have just one reading?** We found 99 single solutions when we counted each quartet and direction separately. Among them, **No. 3** (the Poseidon quartet) and **No. 33** are the only two with the pattern of shared stamps described below. Of the two, only **No. 3** still has a single solution with the expanded dictionary.

[How we counted](#how-we-counted-the-quartets) · [The closest alternatives](#which-quartets-share-stamps-in-the-same-way) · [Pairs on one tablet](#which-words-occur-on-the-same-tablet) · [All 99 readings](#all-99-readings)

### How we counted the quartets

For the [original quartet](#3-where-does-poseidon-come-in), the basic dictionary gave **80 pairs** for A1 and B8. Adding A6 left **11 triples**. Adding B24 left **one set of four words**. We then asked how often a single answer emerges elsewhere on the Disc.

1. **Count each sequence once.** We set aside the damaged group A8. The 60 intact groups contain 52 distinct sequences of stamps. For example, A3 and B20 have the same stamps in the same order. We used A3 to represent both. Choosing four different sequences gives **270,725** sets. The groups can lie on either face and need not be neighbors. Only the stamped signs enter the count.
2. **Look for shared stamps.** Each group had to share at least two different stamps with the other three taken together. At least one pair had to share three or more. All four groups had to be connected, directly or through another group. **2,293 sets** met these conditions.
3. **Try both directions.** We applied the [rules in Section 2](#2-how-does-the-program-find-a-key) twice to each set. We read all four groups from the center, then reversed the order of the stamps within each group. Each time we started with an empty key. Every group had to match one whole word in the [basic dictionary](data/basic.tsv). A stamp kept the same syllable throughout the four groups, and different stamps took different syllables. We used only the spellings to find the solutions.

| Starting point | No solution | Exactly one | More than one | Tests |
| --- | ---: | ---: | ---: | ---: |
| Center | 1,491 | **58** | 744 | 2,293 |
| Rim | 1,364 | **41** | 888 | 2,293 |
| Both directions combined | 2,855 | **99** | 1,632 | 4,586 |

The 99 rows represent **97 different sets of groups**. Two sets have a single solution in each direction, with different words each way. Compare Nos. 7 and 72, then Nos. 38 and 80. The four groups A1, B8, A6 and B24 occur together only in No. 3.

### Which quartets share stamps in the same way?

For a closer comparison, we went back to the 2,293 sets and asked **which groups share each stamp**. In the Poseidon quartet, three stamps belong to A1 and B8 alone. One links A1 to A6. One runs through B8, A6 and B24. One links A6 to B24. The table shows how another quartet can have exactly those links.

| Groups sharing a stamp | No. 3 · A1, B8, A6, B24 | No. 33 · A1, B8, B28, B2 |
| --- | --- | --- |
| First and second only | A1 and B8 · 18, 01, 13 | A1 and B8 · 18, 01, 13 |
| First and third only | A1 and A6 · 12 | A1 and B28 · 02 |
| Second, third and fourth | B8, A6 and B24 · 07 | B8, B28 and B2 · 07 |
| Third and fourth only | A6 and B24 · 45 | B28 and B2 · 35 |

We tried every ordering of each set. For this comparison we ignored stamps confined to one group, the order of stamps within a group and how many times a stamp occurs there. We restored all of that information when matching words. **23 of the 2,293 sets** share stamps in this pattern. With 3,652 spellings, 12 of the 23 have at least one solution. Just two give a single solution from the center. None gives a single solution from the rim.

| Reading | 3,652 from center | 3,652 from rim | 5,311 from center | 5,311 from rim |
| --- | ---: | ---: | ---: | ---: |
| **No. 3** · A1, B8, A6, B24 | **1** | 0 | **1** | 0 |
| **No. 33** · A1, B8, B28, B2 | **1** | 22 | 3 | 27 |

In **No. 3**, A1 and B8 begin with **PO-SI-DA**. In **No. 33**, the same three stamps, `18–01–13`, give **A-KE-RE**. With the smaller dictionary, A6 and B24 force the first opening, while B28 and B2 force the second. With the larger dictionary, No. 33 admits two more solutions from the center.

**What difference does one stamp make?** Of the other 22 sets, only the one with **A3 in place of B24** has the same four lengths in the same order (5, 5, 4, 3). B24 reads `07–45–07` from the center. A3 reads `07–45–29`. The last stamp in A3 is new to the quartet. Repeating the basic search from the center with an empty key gives **11 solutions** instead of one. Four retain the first three words of No. 3 and give A3 as **E-RE-DE**, **E-RE-MO**, **E-RE-PA** or **E-RE-TA**.

<details>
<summary>All 23 quartets with the same pattern of shared stamps</summary>

The four groups appear in the order used in the comparison above. Each pair of counts gives solutions from the center first and from the rim second.

| Groups | Stamps shared by 1 and 2 | 1 and 3 | 2, 3 and 4 | 3 and 4 | Basic | Expanded |
| --- | --- | --- | --- | --- | ---: | ---: |
| A1, B8, A6, A3 | 01, 13, 18 | 12 | 07 | 45 | 11 / 23 | 20 / 65 |
| B2, A6, A10, A1 | 07, 27, 45 | 35 | 12 | 02 | 14 / 132 | 20 / 275 |
| **A1, B8, A6, B24** | 01, 13, 18 | 12 | 07 | 45 | **1 / 0** | **1 / 0** |
| A1, B8, A6, B30 | 01, 13, 18 | 12 | 07 | 45 | 4 / 10 | 9 / 33 |
| A1, A23, B12, B4 | 02, 12, 18 | 01 | 27 | 25 | 0 / 0 | 0 / 0 |
| A1, A23, B12, B22 | 02, 12, 18 | 01 | 27 | 25 | 0 / 0 | 0 / 0 |
| **A1, B8, B28, B2** | 01, 13, 18 | 02 | 07 | 35 | 1 / 22 | 3 / 27 |
| B8, A1, B28, B3 | 01, 13, 18 | 07 | 02 | 23 | 43 / 98 | 52 / 155 |
| A1, B8, B28, B10 | 01, 13, 18 | 02 | 07 | 35 | 5 / 7 | 6 / 12 |
| B2, A6, A10, A5 | 07, 27, 45 | 35 | 12 | 02 | 14 / 132 | 20 / 275 |
| B2, A6, A10, A12 | 07, 27, 45 | 35 | 12 | 02 | 14 / 132 | 20 / 275 |
| B2, A6, A10, A16 | 07, 27, 45 | 35 | 12 | 02 | 39 / 304 | 94 / 677 |
| B2, A6, A10, A26 | 07, 27, 45 | 35 | 12 | 02 | 39 / 304 | 94 / 677 |
| A6, B2, A10, A27 | 07, 27, 45 | 12 | 35 | 19 | 28 / 207 | 112 / 474 |
| A12, A23, B12, B4 | 02, 12, 32 | 38 | 27 | 25 | 0 / 0 | 0 / 0 |
| A12, A23, B22, B4 | 02, 12, 32 | 23 | 27 | 25 | 0 / 0 | 0 / 0 |
| A12, A23, B25, B8 | 02, 12, 32 | 23 | 18 | 07 | 0 / 0 | 0 / 0 |
| A12, A23, B25, B23 | 02, 12, 32 | 23 | 18 | 07 | 0 / 0 | 0 / 0 |
| A12, A23, B25, B27 | 02, 12, 32 | 23 | 18 | 07 | 0 / 0 | 0 / 0 |
| A17, A23, B23, B8 | 02, 12, 27 | 35 | 18 | 07 | 0 / 0 | 0 / 0 |
| A23, A17, B23, B10 | 02, 12, 27 | 18 | 35 | 07 | 0 / 0 | 0 / 0 |
| A17, A23, B23, B25 | 02, 12, 27 | 35 | 18 | 07 | 0 / 0 | 0 / 0 |
| A17, A23, B23, B27 | 02, 12, 27 | 35 | 18 | 07 | 0 / 0 | 0 / 0 |

</details>

### Which words occur on the same tablet?

We checked all six pairs in each of the 99 readings against the [source records](data/README.md#sources-and-preparation). In **17 readings** at least two words occur in full on the same tablet, even if they are on opposite faces. Those 17 readings draw on **five different pairs**. No. 9 contains two pairs, each on a different tablet.

| Readings | Spellings on one tablet | Source |
| --- | --- | --- |
| 1–9 | PO-SI-DA-I-JO and PO-SI-DA-E-JA | [PY Tn 316, reverse 1 and front 4](https://liber.cnr.it/tablet/view/5357) |
| 9 and 13 | E-KE-E and E-KE | [PY Ep 704.5](https://liber.cnr.it/tablet/view/4953) |
| 10–11 | A-RA-TE-JA-O and MI-RA-TI-JA-O | [PY Ad 380](https://damos.hf.uio.no/4274) |
| 12 | O-NA-TE-RE and TE-O-NA | [PY En 659, lines 2 and 10](https://liber.cnr.it/tablet/view/4934) |
| 14–17 | A-KE-RE-SE and O-A-KE-RE-SE | [PY Aq 64.2–3](https://liber.cnr.it/tablet/view/4737) |

**Why compare Nos. 2 and 3?** Both keep the two words from PY Tn 316 and the priest from [PY En 74.16](https://liber.cnr.it/tablet/view/4931). No. 2 adds B1, **E-RA-TE-I-JO** (“from E-ra-to”). We already know the values of signs 07, 12 and 02 from the other three groups. We need two new values for the middle signs, 40 and 22. No. 3 adds B24, **E-RE-E** (“to row”, [PY An 724, lines 4 and 6](https://liber.cnr.it/tablet/view/4729)). Every stamp in B24 already occurs in A6.

We knew the pair from Pylos when we chose the [original four groups](journal/1601-1700/1695-a-sanctuary-a-goddess-and-a-priest.md). Its nine appearances in the catalog all draw on the same tablet. The counts measure how the choice of groups and dictionary affects the answer. They cannot tell us the probability that the Disc mentions Poseidon.

### All 99 readings

The **396 entries** below contain **227 distinct spellings**. Each row has its own key. The first 17 rows contain the pairs listed above. The numbering does not rank the readings.

Each entry gives the group, the proposed syllables, a possible meaning and a source. Where the meaning is unknown, we give the context. For example, “shepherd’s name” identifies the person’s role in that record. A question mark flags an uncertain interpretation. The Linear A syllables are conventional labels. The four entries need not form a sentence.

**Expanded** gives the number of solutions after adding [1,659 spellings](data/additional.tsv), first in the direction shown and then in reverse. Of the original 99 readings, **31** remain unique in the direction shown. The **12** marked **1 / 0** also have no solution in reverse. The expanded list gives a single solution in 39 further cases that had none with the basic list. Those fall outside this catalog.

[1–13](#1-to-13-from-the-center) · [14–17](#14-to-17-from-the-rim) · [18–40](#18-to-40-from-the-center) · [41–62](#41-to-62-from-the-center) · [63–80](#63-to-80-from-the-rim) · [81–99](#81-to-99-from-the-rim)

#### 1 to 13 from the center

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A6** I-E-RE-U<br>priest<br>[PY En 74](https://damos.hf.uio.no/4558) | **A11** E-KE-SE-SI<br>recipients of oil?<br>[KN Fp 14](https://damos.hf.uio.no/14) | 4 / 35 |
| 2 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A6** I-E-RE-U<br>priest<br>[PY En 74](https://damos.hf.uio.no/4558) | **B1** E-RA-TE-I-JO<br>from E-ra-to<br>[PY On 300](https://damos.hf.uio.no/4893) | **1 / 0** |
| **3** | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A6** I-E-RE-U<br>priest<br>[PY En 74](https://damos.hf.uio.no/4558) | **B24** E-RE-E<br>to row<br>[PY An 724](https://damos.hf.uio.no/4358) | **1 / 0** |
| 4 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A6** I-E-RE-U<br>priest<br>[PY En 74](https://damos.hf.uio.no/4558) | **B27** E-PO-ME-NE-WE<br>to Epomeneus?<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 1 / 20 |
| 5 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A11** E-KE-SE-SI<br>recipients of oil?<br>[KN Fp 14](https://damos.hf.uio.no/14) | **B27** E-PO-ME-NE-WE<br>to Epomeneus?<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 3 / 21 |
| 6 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **A24** O-A-PO-TE<br>“thus” and the name Apote?<br>[KN Le 641](https://damos.hf.uio.no/584) | **B28** E-RE-PA-TE-JO<br>made of ivory<br>[KN Sd 4403](https://damos.hf.uio.no/1482) | 3 / 24 |
| 7 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B1** E-RA-TE-I-JO<br>from E-ra-to<br>[PY On 300](https://damos.hf.uio.no/4893) | **B10** RU-RA-TA-E<br>two lyre players?<br>[TH Av 106](https://damos.hf.uio.no/5204) | 1 / 1 |
| 8 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B1** E-RA-TE-I-JO<br>from E-ra-to<br>[PY On 300](https://damos.hf.uio.no/4893) | **B27** E-PO-ME-NE-WE<br>to Epomeneus?<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 2 / 7 |
| 9 | **A1** PO-SI-DA-I-JO<br>Poseidon’s sanctuary?<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B8** PO-SI-DA-E-JA<br>to the goddess Poseidaia<br>[PY Tn 316](https://damos.hf.uio.no/4985) | **B24** E-KE-E<br>to hold, to possess<br>[PY Ep 704](https://damos.hf.uio.no/4579) | **B30** E-KE<br>holds, possesses<br>[PY Ep 704](https://damos.hf.uio.no/4579) | 8 / 22 |
| 10 | **A5** A-RA-TE-JA-O<br>of the spinners?<br>[PY Ad 380](https://damos.hf.uio.no/4274) | **B1** MI-RA-TI-JA-O<br>of women from Miletus<br>[PY Ad 380](https://damos.hf.uio.no/4274) | **A2** JA-RA-TO<br>shepherd’s name<br>[KN De 1424](https://damos.hf.uio.no/1297) | **A6** JA-MI-DA-RE<br>entry in a list<br>[HT 122a](https://lineara.xyz/?search=HT122a) | 1 / 24 |
| 11 | **A5** A-RA-TE-JA-O<br>of the spinners?<br>[PY Ad 380](https://damos.hf.uio.no/4274) | **B1** MI-RA-TI-JA-O<br>of women from Miletus<br>[PY Ad 380](https://damos.hf.uio.no/4274) | **A3** MI-DA-NI<br>name or heading?<br>[HT 41a](https://lineara.xyz/?search=HT41a) | **A6** JA-MI-DA-RE<br>entry in a list<br>[HT 122a](https://lineara.xyz/?search=HT122a) | 1 / 27 |
| 12 | **A16** O-NA-TE-RE<br>land tenants<br>[PY En 659](https://damos.hf.uio.no/4561) | **A25** TE-O-NA<br>of the god? (scribal error?)<br>[PY En 659](https://damos.hf.uio.no/4561) | **A6** TE-PO-SE-U<br>governor’s name<br>[PY Jo 438](https://damos.hf.uio.no/4705) | **B1** PO-SI-KE-TE-RE<br>newcomers, immigrants?<br>[PY An 610](https://damos.hf.uio.no/4350) | 11 / 35 |
| 13 | **B24** E-KE-E<br>to hold, to possess<br>[PY Ep 704](https://damos.hf.uio.no/4579) | **B30** E-KE<br>holds, possesses<br>[PY Ep 704](https://damos.hf.uio.no/4579) | **B18** A-E-RI-QO<br>short form of a man’s name?<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B21** A-E-RI-QO-TA<br>man’s name<br>[PY An 192](https://damos.hf.uio.no/4334) | 17 / 2 |

[All 99 readings](#all-99-readings)

#### 14 to 17 from the rim

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 14 | **B18** A-KE-RE-SE<br>will take or receive?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B21** O-A-KE-RE-SE<br>thus he will take?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **A3** A-PE-RE<br>possible adjective, sense unknown<br>[KN Np 49](https://damos.hf.uio.no/46) | **B30** PE-RE<br>brings, carries<br>[PY Tn 316](https://damos.hf.uio.no/4985) | 2 / 59 |
| 15 | **B18** A-KE-RE-SE<br>will take or receive?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B21** O-A-KE-RE-SE<br>thus he will take?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **A11** I-KU-TU-RE<br>man’s name?<br>[KN L 588](https://damos.hf.uio.no/538) | **B8** E-RE-PA-I-RO<br>man’s name<br>[KN Vc 212](https://damos.hf.uio.no/201) | 8 / 168 |
| 16 | **B18** A-KE-RE-SE<br>will take or receive?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B21** O-A-KE-RE-SE<br>thus he will take?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B8** E-RE-U-TE-RA<br>exempt from the flax levy<br>[PY Na 106](https://damos.hf.uio.no/4790) | **B27** MI-RU-TA-RA-RE<br>name in a list?<br>[HT 117a](https://lineara.xyz/?search=HT117a) | 4 / 20 |
| 17 | **B18** A-KE-RE-SE<br>will take or receive?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B21** O-A-KE-RE-SE<br>thus he will take?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B10** RE-U-KA-TA<br>man’s name, Leukatas?<br>[KN Ce 61](https://damos.hf.uio.no/58) | **B28** MI-RU-TA-RA-RE<br>name in a list?<br>[HT 117a](https://lineara.xyz/?search=HT117a) | 2 / 132 |

[All 99 readings](#all-99-readings)

#### 18 to 40 from the center

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 18 | **A1** NO-RI-WO-KI-DE<br>for a textile worker?<br>[TH Of 36](https://damos.hf.uio.no/5435) | **A2** KI-RE-TA₂<br>entry in a grain account<br>[HT 129](https://lineara.xyz/?search=HT129) | **A11** KO-RE-TE-RI<br>to the district governor<br>[PY On 300](https://damos.hf.uio.no/4893) | **B8** NO-RI-WO-KO-JO<br>of a textile worker?<br>[PY Ad 669](https://damos.hf.uio.no/4281) | 9 / 34 |
| 19 | **A1** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | **A6** NE-E-RA-WO<br>to Ne-e-ra-wo<br>[PY Fn 79](https://damos.hf.uio.no/4610) | **A26** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B28** E-PI-DE-DA-TO<br>was distributed<br>[PY Vn 20](https://damos.hf.uio.no/5033) | 2 / 1197 |
| 20 | **A1** PE-RI-QO-TE-JO<br>belonging to Pe-ri-qo-ta<br>[KN Da 1172](https://damos.hf.uio.no/1078) | **A6** TE-TA-RA-NE<br>at Te-ta-ra-ne<br>[PY An 1](https://damos.hf.uio.no/4323) | **B8** PE-RI-QO-TA-O<br>of Pe-ri-qo-ta<br>[KN Dq 42](https://damos.hf.uio.no/39) | **B23** I-PE-TA<br>man’s name<br>[KN Dl 949](https://damos.hf.uio.no/877) | 1 / 6 |
| 21 | **A1** PO-SO-PE-RE-I<br>shepherd’s name, dative<br>[PY Cn 40](https://damos.hf.uio.no/4374) | **A9** A-ME-TO<br>smith’s name<br>[PY Jn 693](https://damos.hf.uio.no/4692) | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | 100 / 120 |
| 22 | **A1** E-RE-U-TE-RA<br>exempt from the flax levy<br>[PY Na 106](https://damos.hf.uio.no/4790) | **A9** PE-PO-RO<br>man’s name<br>[KN De 6060](https://damos.hf.uio.no/2128) | **A16** PO-RO-TE-RA<br>earlier, first?<br>[MY X 2](https://damos.hf.uio.no/5635) | **A26** RE-U-TE-RA<br>exempt from the flax levy?<br>[PY Na 425](https://damos.hf.uio.no/4817) | 20 / 463 |
| 23 | **A1** E-RE-U-TE-RA<br>exempt from the flax levy<br>[PY Na 106](https://damos.hf.uio.no/4790) | **A11** A-TA-NO-RE<br>to A-ta-no<br>[PY Vn 130](https://damos.hf.uio.no/5036) | **A26** RE-U-TE-RA<br>exempt from the flax levy?<br>[PY Na 425](https://damos.hf.uio.no/4817) | **B27** A-E-DA-DO-RO<br>man’s name<br>[KN F 153](https://damos.hf.uio.no/146) | 9 / 785 |
| 24 | **A1** PE-RI-QO-TE-JO<br>belonging to Pe-ri-qo-ta<br>[KN Da 1172](https://damos.hf.uio.no/1078) | **A12** E-RE-PA-TE-JO<br>made of ivory<br>[KN Sd 4403](https://damos.hf.uio.no/1482) | **A14** PE-RE-U-RO-NI-JO<br>man from Pleuron?<br>[PY An 656](https://damos.hf.uio.no/4354) | **B8** PE-RI-QO-TA-O<br>of Pe-ri-qo-ta<br>[KN Dq 42](https://damos.hf.uio.no/39) | **1 / 0** |
| 25 | **A1** E-RA-TE-I-JO<br>from E-ra-to<br>[PY On 300](https://damos.hf.uio.no/4893) | **A12** A-PE-KE-I-JO<br>men from A-pe-ke-e<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B8** E-RA-TE-RE-WE<br>place called E-ra-te-re-wa<br>[PY Ma 333](https://damos.hf.uio.no/4733) | **B28** RE-PE-U-RI-JO<br>place name<br>[PY Cn 40](https://damos.hf.uio.no/4374) | 1 / 9 |
| 26 | **A1** A-KE-RE-WI-JO<br>man’s name<br>[MY Ge 603](https://damos.hf.uio.no/5573) | **A14** A-PI-KA-RA-DO-JO<br>man’s name, genitive<br>[PY Pa 398](https://damos.hf.uio.no/4897) | **B1** WA-NA-SE-WI-JO<br>belonging to the Lady?<br>[PY Fr 1215](https://damos.hf.uio.no/4641) | **B8** A-KE-RE-WA-DE<br>to A-ke-re-wa<br>[PY Vn 20](https://damos.hf.uio.no/5033) | 7 / 0 |
| 27 | **A1** DI-KO-NA-RE-JA<br>woman’s name?<br>[TI Ef 3](https://damos.hf.uio.no/5645) | **A16** PO-SO-RE-JA<br>woman’s name<br>[PY Eo 224](https://damos.hf.uio.no/4564) | **A25** RE-PO-SO<br>man’s name<br>[KN Od 5540](https://damos.hf.uio.no/1872) | **A30** KO-NA<br>shared, common?<br>[PY Ep 212](https://damos.hf.uio.no/4575) | 17 / 29 |
| 28 | **A1** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | **A16** WI-RA-NE-TO<br>man’s name<br>[KN As 1516](https://damos.hf.uio.no/1352) | **A26** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **A30** KI-RI<br>unknown, text breaks off<br>[KN X 5173](https://damos.hf.uio.no/1682) | 27 / 347 |
| 29 | **A1** E-RE-U-TE-RA<br>exempt from the flax levy<br>[PY Na 106](https://damos.hf.uio.no/4790) | **A16** PO-RO-TE-RA<br>earlier, first?<br>[MY X 2](https://damos.hf.uio.no/5635) | **A26** RE-U-TE-RA<br>exempt from the flax levy?<br>[PY Na 425](https://damos.hf.uio.no/4817) | **B8** E-RE-U-TI-JA<br>to the goddess Eileithyia<br>[KN Gg 705](https://damos.hf.uio.no/642) | 2 / 252 |
| 30 | **A1** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | **A16** WI-RA-NE-TO<br>man’s name<br>[KN As 1516](https://damos.hf.uio.no/1352) | **A26** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B11** PO-RO-WI-TO<br>name of a month<br>[PY Fr 1221](https://damos.hf.uio.no/4647) | 60 / 996 |
| 31 | **A1** A-MA-RU-TO-DE<br>to Amarynthos?<br>[TH Of 25](https://damos.hf.uio.no/5424) | **A30** MA-RU<br>entry in a list<br>[HT 117a](https://lineara.xyz/?search=HT117a) | **B8** A-MA-RU-TA-O<br>of A-ma-ru-ta<br>[PY En 609](https://damos.hf.uio.no/4560) | **B23** KO-A-TA<br>man’s name<br>[KN B 798](https://damos.hf.uio.no/731) | 2 / 15 |
| 32 | **A1** KE-U-PO-DA-O<br>of Ke-u-po-da<br>[KN C 1044](https://damos.hf.uio.no/952) | **A30** U-PO<br>under, beneath<br>[KN Sd 4422](https://damos.hf.uio.no/1497) | **B8** KE-U-PO-DE-JA<br>designation of a woman?<br>[KN F 820](https://damos.hf.uio.no/753) | **B25** E-KE-ME-DE<br>man’s name<br>[KN U 4478](https://damos.hf.uio.no/1547) | 13 / 19 |
| **33** | **A1** A-KE-RE-MO-NO<br>official’s title?<br>[KN V 865](https://damos.hf.uio.no/798) | **B8** A-KE-RE-U-TE<br>from A-ke-re-u?<br>[MY Ge 606](https://damos.hf.uio.no/5576) | **B28** U-PO-DI-JO-NO<br>man’s name, genitive<br>[PY Na 105](https://damos.hf.uio.no/4789) | **B2** DI-U-JA-WO<br>man’s name<br>[TH Of 26](https://damos.hf.uio.no/5425) | 3 / 27 |
| 34 | **A1** E-U-RU-DA-MO<br>Eurydamos, a man<br>[KN Ce 166](https://damos.hf.uio.no/157) | **B5** DA-TE-NE-JA<br>woman’s name<br>[KN Ap 639](https://damos.hf.uio.no/582) | **B8** E-U-RU-WO-TA<br>smith’s name<br>[PY Jn 310](https://damos.hf.uio.no/4681) | **B25** NE-E-RA-WO<br>to Ne-e-ra-wo<br>[PY Fn 79](https://damos.hf.uio.no/4610) | 2 / 26 |
| 35 | **A1** PE-RI-QO-TE-JO<br>belonging to Pe-ri-qo-ta<br>[KN Da 1172](https://damos.hf.uio.no/1078) | **B7** A-E-RI-QO<br>short form of a man’s name?<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B8** PE-RI-QO-TA-O<br>of Pe-ri-qo-ta<br>[KN Dq 42](https://damos.hf.uio.no/39) | **B23** I-PE-TA<br>man’s name<br>[KN Dl 949](https://damos.hf.uio.no/877) | 1 / 21 |
| 36 | **A4** I-DA-DA<br>on stone, sense unknown<br>[CR Zg 4](https://lineara.xyz/?search=CRZg4) | **B18** KE-U-PO-DA<br>one who pours offerings?<br>[PY Na 195](https://damos.hf.uio.no/4792) | **B21** KE-U-PO-DA-O<br>of Ke-u-po-da<br>[KN C 1044](https://damos.hf.uio.no/952) | **B29** A-KO-I-DA<br>shepherd’s name<br>[KN Dl 943](https://damos.hf.uio.no/871) | 309 / 1 |
| 37 | **A5** PO-SO-PE-RE-I<br>shepherd’s name, dative<br>[PY Cn 40](https://damos.hf.uio.no/4374) | **A9** A-ME-TO<br>smith’s name<br>[PY Jn 693](https://damos.hf.uio.no/4692) | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | 100 / 120 |
| 38 | **A5** E-U-WE-TO-RO<br>smith’s name, genitive<br>[PY Jn 750](https://damos.hf.uio.no/4695) | **A11** RE-U-KA-SO<br>man’s name<br>[PY Pa 53](https://damos.hf.uio.no/4896) | **B1** RE-U-KO-TO-RO<br>Leuktron, a place<br>[PY Ad 290](https://damos.hf.uio.no/4267) | **B8** PO-SO-PE-RE-I<br>shepherd’s name, dative<br>[PY Cn 40](https://damos.hf.uio.no/4374) | 4 / 1 |
| 39 | **A5** KE-U-PO-DA-O<br>of Ke-u-po-da<br>[KN C 1044](https://damos.hf.uio.no/952) | **A14** A-RA-KA-TE-JA-O<br>of the spinners<br>[PY Ad 677](https://damos.hf.uio.no/4287) | **A18** RA-KE<br>received a share?<br>[PY Ep 613](https://damos.hf.uio.no/4578) | **B22** TE-RA-NI-JA<br>man’s occupation?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | 4 / 22 |
| 40 | **A5** KO-RO-KI-JA-O<br>of women from one place?<br>[PY Ad 680](https://damos.hf.uio.no/4290) | **A14** E-RA-TE-RE-WA-O<br>of E-ra-te-re-wa<br>[PY Jo 438](https://damos.hf.uio.no/4705) | **B1** WO-RO-TI-JA-O<br>of Wo-ro-ti-ja<br>[PY Es 650](https://damos.hf.uio.no/4592) | **B25** NE-E-RA-WO<br>to Ne-e-ra-wo<br>[PY Fn 79](https://damos.hf.uio.no/4610) | 6 / 0 |

[All 99 readings](#all-99-readings)

#### 41 to 62 from the center

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 41 | **A5** U-DO-NO-O-I<br>for a group of workers?<br>[PY Fn 187](https://damos.hf.uio.no/4611) | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B5** O-NA-SE-U<br>Onaseus, a man<br>[KN Vs 1523](https://damos.hf.uio.no/1359) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 4 / 21 |
| 42 | **A6** JA-KE-TE-RE<br>name of a trade?<br>[PY Mm 11](https://damos.hf.uio.no/4769) | **A10** A-DI-RI-JA-PI<br>with human figures<br>[PY Ta 708](https://damos.hf.uio.no/4975) | **B1** KE-RA-I-JA-PI<br>with fittings of horn<br>[KN Sd 4450](https://damos.hf.uio.no/1524) | **B2** A-KE-TE-RE<br>smiths, perhaps decorators<br>[PY Jn 832](https://damos.hf.uio.no/4697) | 1 / 7 |
| 43 | **A6** NE-WE-WI-JA<br>women working textiles?<br>[KN Lc 560](https://damos.hf.uio.no/511) | **A12** KU-RU-ME-NE-JO<br>belonging to Klymenos?<br>[KN Fh 5502](https://damos.hf.uio.no/1842) | **A14** O-RU-MA-SI-JA-JO<br>men from near O-ru-ma-to<br>[PY An 519](https://damos.hf.uio.no/4347) | **B2** RO-WE-WI-JA<br>term on a sealing, sense unknown<br>[TH Wu 45](https://damos.hf.uio.no/5483) | 4 / 0 |
| 44 | **A6** MI-KA-RI-JO<br>shepherd’s name<br>[PY Cn 600](https://damos.hf.uio.no/4397) | **A14** PO-SI-DA-I-JO-DE<br>to Poseidon’s sanctuary?<br>[PY Fn 187](https://damos.hf.uio.no/4611) | **B1** KA-RA-TE-MI-DE<br>name of a wine recipient?<br>[PY Gn 428](https://damos.hf.uio.no/4677) | **B2** O-KA-RI-JO<br>shepherd’s name<br>[PY Cn 655](https://damos.hf.uio.no/4400) | 2 / 1 |
| 45 | **A6** WE-A-RE-JA<br>decorated with crystal?<br>[PY Ta 642](https://damos.hf.uio.no/4973) | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | **B27** A-KI-WO-NI-JO<br>man’s name or patronymic?<br>[PY An 656](https://damos.hf.uio.no/4354) | 18 / 12 |
| 46 | **A6** I-E-RE-U<br>priest<br>[PY En 74](https://damos.hf.uio.no/4558) | **A16** KU-TA-I-TO<br>place name<br>[KN C 902](https://damos.hf.uio.no/833) | **A25** I-KU-TA<br>name in an account?<br>[HT 35](https://lineara.xyz/?search=HT35) | **B24** E-RE-E<br>to row<br>[PY An 724](https://damos.hf.uio.no/4358) | 2 / 21 |
| 47 | **A6** MI-KA-RI-JO<br>shepherd’s name<br>[PY Cn 600](https://damos.hf.uio.no/4397) | **B1** KA-RA-TE-MI-DE<br>name of a wine recipient?<br>[PY Gn 428](https://damos.hf.uio.no/4677) | **B18** A-KA-RE-U<br>man’s name?<br>[KN Ga 416](https://damos.hf.uio.no/384) | **B21** A-KA-RE-U-TE<br>part of a place name<br>[PY Cn 4](https://damos.hf.uio.no/4373) | 6 / 0 |
| 48 | **A9** A-ME-TO<br>smith’s name<br>[PY Jn 693](https://damos.hf.uio.no/4692) | **A12** PO-SO-PE-RE-I<br>shepherd’s name, dative<br>[PY Cn 40](https://damos.hf.uio.no/4374) | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | 100 / 120 |
| 49 | **A9** A-ME-TO<br>smith’s name<br>[PY Jn 693](https://damos.hf.uio.no/4692) | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | **B1** PO-SO-PE-RE-I<br>shepherd’s name, dative<br>[PY Cn 40](https://damos.hf.uio.no/4374) | 100 / 120 |
| 50 | **A10** E-TO-WO-KO-I<br>for craftsmen<br>[PY Fn 79](https://damos.hf.uio.no/4610) | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **A27** E-TO-RI<br>heading of an account<br>[ZA 11b](https://lineara.xyz/?search=ZA11b) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 1 / 8 |
| 51 | **A12** DI-KO-NA-RE-JA<br>woman’s name?<br>[TI Ef 3](https://damos.hf.uio.no/5645) | **A16** PO-SO-RE-JA<br>woman’s name<br>[PY Eo 224](https://damos.hf.uio.no/4564) | **A25** RE-PO-SO<br>man’s name<br>[KN Od 5540](https://damos.hf.uio.no/1872) | **B3** A-KO-RA-JA<br>of the collected herd?<br>[KN Co 903](https://damos.hf.uio.no/834) | 164 / 147 |
| 52 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 2 / 2 |
| 53 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **A24** TO-RO-KI-NO<br>man’s name<br>[KN V 831](https://damos.hf.uio.no/764) | **A27** E-TO-RI<br>heading of an account<br>[ZA 11b](https://lineara.xyz/?search=ZA11b) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 4 / 23 |
| 54 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B1** U-DO-NO-O-I<br>for a group of workers?<br>[PY Fn 187](https://damos.hf.uio.no/4611) | **B8** KI-JO-NE-U-SI<br>for a group of workers?<br>[PY Gn 428](https://damos.hf.uio.no/4677) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 6 / 22 |
| 55 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B1** O-U-KO-WE-I<br>name of a recipient?<br>[TH Fq 229](https://damos.hf.uio.no/5239) | **B9** WI-DU-WA-KO<br>smith’s name<br>[PY Jn 310](https://damos.hf.uio.no/4681) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 5 / 76 |
| 56 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B1** U-DO-NO-O-I<br>for a group of workers?<br>[PY Fn 187](https://damos.hf.uio.no/4611) | **B21** E-U-KO-ME-NO<br>smith’s name<br>[PY Jn 725](https://damos.hf.uio.no/4694) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 1 / 10 |
| 57 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B1** TO-PA-PO-RO-I<br>for basket bearers?<br>[TH Gp 184](https://damos.hf.uio.no/5400) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | **B25** SU-KI-RI-TO<br>man’s name<br>[KN As 1516](https://damos.hf.uio.no/1352) | **1 / 0** |
| 58 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B2** WE-A-RE-JA<br>decorated with crystal?<br>[PY Ta 642](https://damos.hf.uio.no/4973) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | **B27** A-KI-WO-NI-JO<br>man’s name or patronymic?<br>[PY An 656](https://damos.hf.uio.no/4354) | 18 / 12 |
| 59 | **A14** A-RA-KA-TE-JA-O<br>of the spinners<br>[PY Ad 677](https://damos.hf.uio.no/4287) | **B8** A-PE-RI-TA-WO<br>man’s name<br>[PY An 657](https://damos.hf.uio.no/4355) | **B22** TE-RA-NI-JA<br>man’s occupation?<br>[PY Aq 64](https://damos.hf.uio.no/4364) | **B23** KO-A-TA<br>man’s name<br>[KN B 798](https://damos.hf.uio.no/731) | 3 / 16 |
| 60 | **A14** KI-RI-TE-WI-JA-I<br>for women in ritual service?<br>[KN E 777](https://damos.hf.uio.no/710) | **B22** WI-RI-KE-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | **B25** NE-KI-RI-DE<br>female textile workers?<br>[KN Ak 780](https://damos.hf.uio.no/713) | **B27** DE-KI-SI-WO-JO<br>of De-ki-si-wo<br>[PY Vn 34](https://damos.hf.uio.no/5041) | 2 / 0 |
| 61 | **A16** E-PE-KE-U<br>smith’s name<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **A25** KE-E-PE<br>man’s name, dative<br>[MY Ge 604](https://damos.hf.uio.no/5574) | **A26** PI-TA-KE-U<br>smith’s name<br>[PY Jn 389](https://damos.hf.uio.no/4683) | **B7** DA-I-PI-TA<br>man’s name in Linear B?<br>[KN Bk 799](https://damos.hf.uio.no/732) | 50 / 56 |
| 62 | **A16** ME-TO-RE-I<br>man’s name, dative<br>[TH Fq 292](https://damos.hf.uio.no/5268) | **A25** RE-ME-TO<br>man’s name<br>[KN Pp 495](https://damos.hf.uio.no/458) | **A26** O-PO-RE-I<br>name of a recipient?<br>[TH Fq 126](https://damos.hf.uio.no/5215) | **B8** TE-O-PO-RI-JA<br>festival or procession?<br>[KN Ga 1058](https://damos.hf.uio.no/965) | 21 / 45 |

[All 99 readings](#all-99-readings)

#### 63 to 80 from the rim

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 63 | **A1** A-NO-QO-TA-O<br>of A-no-qo-ta<br>[KN E 847](https://damos.hf.uio.no/780) | **A5** A-NO-QA-SI-JA<br>expedition?<br>[PY Ea 805](https://damos.hf.uio.no/4452) | **A11** TA-WE-SI-JO<br>shepherd’s name<br>[KN Dv 1332](https://damos.hf.uio.no/1229) | **B8** WI-JO-QO-TA-O<br>of Wi-jo-qo-ta<br>[KN Dq 1026](https://damos.hf.uio.no/936) | **1 / 0** |
| 64 | **A1** E-RE-PA-TE-O<br>made of ivory<br>[KN Se 1007](https://damos.hf.uio.no/921) | **A14** E-PI-WO-QA-TA-O<br>man’s name, genitive<br>[PY Sa 1266](https://damos.hf.uio.no/4957) | **A26** E-RE-PA-TE<br>with ivory<br>[KN Sd 4401](https://damos.hf.uio.no/1480) | **B22** PI-RO-TA-WO<br>man’s name<br>[PY Es 644](https://damos.hf.uio.no/4586) | 2 / 0 |
| 65 | **A1** E-SA-RE-WI-JA<br>town or district<br>[PY An 830](https://damos.hf.uio.no/4359) | **A14** E-KE-PU-TE-RI-JA<br>holds land for planting?<br>[KN Uf 981](https://damos.hf.uio.no/898) | **B8** KA-TU-RE-WI-JA<br>leather bags?<br>[PY Un 1482](https://damos.hf.uio.no/5024) | **B25** TU-RI-JA-TI<br>name of a woman serving a deity<br>[PY En 659](https://damos.hf.uio.no/4561) | 3 / 0 |
| 66 | **A1** O-TO-KE-SE-WE<br>man’s name?<br>[TH Uq 434](https://damos.hf.uio.no/5914) | **A14** O-PI-SI-RI-JA-WE<br>at Si-ri-ja-we’s?<br>[KN L 8105](https://damos.hf.uio.no/2835) | **B8** PA-RA-KE-SE-WE<br>to Praxeus?<br>[PY Fn 324](https://damos.hf.uio.no/4612) | **B29** A-ME-JA-SI<br>man’s name<br>[KN Bk 799](https://damos.hf.uio.no/732) | 24 / 45 |
| 67 | **A1** E-PE-I-JA-O<br>man’s name, genitive<br>[TH Ug 41](https://damos.hf.uio.no/5467) | **A14** E-PI-WO-QA-TA-O<br>man’s name, genitive<br>[PY Sa 1266](https://damos.hf.uio.no/4957) | **B17** E-RA-PI-JA<br>deerskins<br>[PY Ub 1316](https://damos.hf.uio.no/4997) | **B22** PI-RO-TA-WO<br>man’s name<br>[PY Es 644](https://damos.hf.uio.no/4586) | 2 / 0 |
| 68 | **A1** KU-NA-KE-TA-I<br>for the hunters<br>[PY Na 248](https://damos.hf.uio.no/4797) | **A14** KU-WA-NO-WO-KO-I<br>for glassworkers?<br>[MY Oi 703](https://damos.hf.uio.no/5611) | **B22** WA-RA-KO-NO<br>smith’s name<br>[PY Jn 845](https://damos.hf.uio.no/4698) | **B29** PE-RA-KO-NO<br>recipient of wool<br>[MY Oe 118](https://damos.hf.uio.no/5592) | **1 / 0** |
| 69 | **A1** WI-JO-QO-TA-O<br>of Wi-jo-qo-ta<br>[KN Dq 1026](https://damos.hf.uio.no/936) | **A26** WI-JO-QO-TA<br>man named in a flock record<br>[KN Db 1305](https://damos.hf.uio.no/1204) | **B5** MI-SA-RA-JO<br>man’s name<br>[KN F 841](https://damos.hf.uio.no/774) | **B13** JA-SA-SA-RA-ME<br>part of an offering formula<br>[IO Za 6](https://lineara.xyz/?search=IOZa6) | 8 / 0 |
| 70 | **A1** QE-RE-QO-TA-O<br>of Qe-re-qo-ta<br>[PY En 659](https://damos.hf.uio.no/4561) | **A30** QO-TA<br>place name?<br>[PY Na 532](https://damos.hf.uio.no/4831) | **B1** QE-RE-TI-RI-JO<br>two structural parts<br>[PY Vn 46](https://damos.hf.uio.no/5034) | **B8** WI-JO-QO-TA-O<br>of Wi-jo-qo-ta<br>[KN Dq 1026](https://damos.hf.uio.no/936) | 3 / 5 |
| 71 | **A1** A-RE-KE-SE-U<br>shepherd’s name, Alexeus?<br>[KN Da 1156](https://damos.hf.uio.no/1062) | **B1** A-RE-ZO-ME-NE<br>name on a jar?<br>[TH Z 849](https://damos.hf.uio.no/5765) | **B7** KE-SE-NU-WO<br>man’s name<br>[PY Cn 286](https://damos.hf.uio.no/4383) | **B8** E-NE-KE-SE-U<br>shepherd’s name<br>[KN Da 1081](https://damos.hf.uio.no/988) | 1 / 8 |
| 72 | **A1** A-KE-RE-WI-JA<br>from A-ke-re-wa?<br>[PY Un 1482](https://damos.hf.uio.no/5024) | **B1** A-KE-NE-U-SI<br>to a group of recipients<br>[TH Fq 240](https://damos.hf.uio.no/5243) | **B8** QA-SI-RE-WI-JA<br>group under a local chief?<br>[KN As 1516](https://damos.hf.uio.no/1352) | **B10** SI-NO-U-RO<br>shepherd’s name<br>[PY Cn 285](https://damos.hf.uio.no/4382) | 1 / 1 |
| 73 | **A1** A-KE-RE-WI-JA<br>from A-ke-re-wa?<br>[PY Un 1482](https://damos.hf.uio.no/5024) | **B1** A-KE-NE-U-SI<br>to a group of recipients<br>[TH Fq 240](https://damos.hf.uio.no/5243) | **B8** QA-SI-RE-WI-JA<br>group under a local chief?<br>[KN As 1516](https://damos.hf.uio.no/1352) | **B23** SI-JA-MA<br>man’s name<br>[KN As 1520](https://damos.hf.uio.no/1356) | 2 / 0 |
| 74 | **A1** A-PE-KE-I-JO<br>men from A-pe-ke-e<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B1** A-PE-TE-ME-NE<br>describes a pair of vessels<br>[PY Ta 709](https://damos.hf.uio.no/4976) | **B18** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B21** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | 1 / 31 |
| 75 | **A1** MI-RA-TI-JA-O<br>of women from Miletus<br>[PY Ad 380](https://damos.hf.uio.no/4274) | **B8** WO-RO-TI-JA-O<br>of Wo-ro-ti-ja<br>[PY Es 650](https://damos.hf.uio.no/4592) | **B19** U-QE-TI<br>before JA-SA-SA-RA-ME, sense unknown<br>[PL Zf 1](https://lineara.xyz/?search=PLZf1) | **B21** E-U-PO-RO-QE<br>and Euporos?<br>[MY Au 102](https://damos.hf.uio.no/5562) | 2 / 2 |
| 76 | **A1** E-RA-TI-JA-O<br>of deerskins?<br>[PY Ub 1317](https://damos.hf.uio.no/4998) | **B8** WO-RO-TI-JA-O<br>of Wo-ro-ti-ja<br>[PY Es 650](https://damos.hf.uio.no/4592) | **B23** RO-O-WA<br>place name<br>[PY An 172](https://damos.hf.uio.no/4333) | **B28** E-U-WA-KO-RO<br>smith’s name<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **1 / 0** |
| 77 | **A2** WO-WE-U<br>occupation or title<br>[KN C 911](https://damos.hf.uio.no/842) | **A5** E-U-DE-WE-RO<br>place name<br>[PY Aa 772](https://damos.hf.uio.no/4191) | **B1** E-U-TE-WE-JO<br>recipient of a ration?<br>[TH Up 432](https://damos.hf.uio.no/5479) | **B21** TE-QI-RI-JO-NE<br>recipient’s name, dative<br>[PY Fn 187](https://damos.hf.uio.no/4611) | **1 / 0** |
| 78 | **A5** A-TA-WO-NE-JO<br>belonging to A-ta-wo?<br>[PY Eq 36](https://damos.hf.uio.no/4581) | **A6** E-RE-U-TA<br>man’s name<br>[PY An 31](https://damos.hf.uio.no/4326) | **B1** A-TA-MA-NE-U<br>shepherd’s name<br>[PY Cn 655](https://damos.hf.uio.no/4400) | **B24** U-RE-U<br>shipbuilder’s name<br>[PY Vn 865](https://damos.hf.uio.no/5039) | **1 / 0** |
| 79 | **A5** A-DA-WA-SI-JO<br>description of a man<br>[KN C 912](https://damos.hf.uio.no/843) | **A10** A-DA-RA-TE-JA<br>woman’s name or description<br>[PY Aa 785](https://damos.hf.uio.no/4196) | **B1** A-DA-KI-SI-KA<br>heading of a list<br>[KH 5](https://lineara.xyz/?search=KH5) | **B10** KA-PA-SI-JA<br>woman’s name, dative<br>[PY Vn 851](https://damos.hf.uio.no/5038) | 1 / 2 |
| 80 | **A5** A-DA-KI-SI-KA<br>heading of a list<br>[KH 5](https://lineara.xyz/?search=KH5) | **A11** TA-WE-SI-JO<br>shepherd’s name<br>[KN Dv 1332](https://damos.hf.uio.no/1229) | **B1** A-DA-WA-SI-JO<br>description of a man<br>[KN C 912](https://damos.hf.uio.no/843) | **B8** WI-JO-QO-TA-O<br>of Wi-jo-qo-ta<br>[KN Dq 1026](https://damos.hf.uio.no/936) | 1 / 4 |

[All 99 readings](#all-99-readings)

#### 81 to 99 from the rim

| No. | First group | Second group | Third group | Fourth group | Expanded |
| ---: | --- | --- | --- | --- | ---: |
| 81 | **A5** E-U-WE-TO-RO<br>smith’s name, genitive<br>[PY Jn 750](https://damos.hf.uio.no/4695) | **A14** E-RE-PA-TE-JA-PI<br>with ivory fittings<br>[PY Ta 707](https://damos.hf.uio.no/4974) | **B1** E-U-KE-TO-QE<br>and declares<br>[PY Ep 704](https://damos.hf.uio.no/4579) | **B28** E-TI-WA-JA-QE<br>and women from E-ti-wa?<br>[KN Od 681](https://damos.hf.uio.no/618) | 3 / 6 |
| 82 | **A5** A-KE-RE-U-TE<br>from A-ke-re-u?<br>[MY Ge 606](https://damos.hf.uio.no/5576) | **B1** A-KE-NE-U-SI<br>to a group of recipients<br>[TH Fq 240](https://damos.hf.uio.no/5243) | **B10** SI-NO-U-RO<br>shepherd’s name<br>[PY Cn 285](https://damos.hf.uio.no/4382) | **B16** PO-RO-DU-MA-TE<br>to an official<br>[PY Fn 50](https://damos.hf.uio.no/4609) | 3 / 5 |
| 83 | **A5** A-TA-WO-NE-JO<br>belonging to A-ta-wo?<br>[PY Eq 36](https://damos.hf.uio.no/4581) | **B1** A-TA-MA-NE-WE<br>to A-ta-ma-ne-u<br>[PY Cn 131](https://damos.hf.uio.no/4376) | **B10** WE-RE-NE-JA<br>of lambskin?<br>[PY Ub 1318](https://damos.hf.uio.no/4999) | **B21** MA-NA-SI-WE-KO<br>smith’s name<br>[PY Jn 431](https://damos.hf.uio.no/4686) | 1 / 1 |
| 84 | **A5** A-KE-RE-U-TE<br>from A-ke-re-u?<br>[MY Ge 606](https://damos.hf.uio.no/5576) | **B1** A-KE-NE-U-SI<br>to a group of recipients<br>[TH Fq 240](https://damos.hf.uio.no/5243) | **B10** SI-NO-U-RO<br>shepherd’s name<br>[PY Cn 285](https://damos.hf.uio.no/4382) | **B25** SI-PA-TA-NO<br>smith’s name<br>[PY Jn 832](https://damos.hf.uio.no/4697) | 3 / 9 |
| 85 | **A6** A-PE-I-SI<br>goes away?<br>[KN Od 666](https://damos.hf.uio.no/603) | **B1** PA-SI-TE-O-I<br>to all the gods<br>[KN Fp 1](https://damos.hf.uio.no/1) | **B2** A-PE-I-JA<br>woman’s name?<br>[PY Ub 1318](https://damos.hf.uio.no/4999) | **B21** TE-U-KE-I-JO<br>man’s name or occupation?<br>[TH Av 106](https://damos.hf.uio.no/5204) | 5 / 8 |
| 86 | **A6** KO-MA-WE-TA<br>man’s name?<br>[KN B 798](https://damos.hf.uio.no/731) | **B1** E-TA-WO-NE-WE<br>to E-ta-wo-ne-u<br>[KN Ld 584](https://damos.hf.uio.no/534) | **B2** KO-MA-WE-TE<br>to Ko-ma-we<br>[KN Cf 913](https://damos.hf.uio.no/844) | **B28** E-RA-TE-RE-WE<br>place called E-ra-te-re-wa<br>[PY Ma 333](https://damos.hf.uio.no/4733) | 2 / 0 |
| 87 | **A10** A-PE-KE-I-JO<br>men from A-pe-ke-e<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B1** A-PE-TE-ME-NE<br>describes a pair of vessels<br>[PY Ta 709](https://damos.hf.uio.no/4976) | **B18** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B21** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | 1 / 31 |
| 88 | **A10** KO-RI-JA-DO-NO<br>coriander<br>[KN Ga 674](https://damos.hf.uio.no/611) | **B18** DE-KA-SA-TO<br>received<br>[KN Fh 370](https://damos.hf.uio.no/351) | **B21** O-DE-KA-SA-TO<br>thus he received<br>[PY Pn 30](https://damos.hf.uio.no/4899) | **B28** KO-RO-NO-WE-SA<br>with a curved handle?<br>[PY Ta 711](https://damos.hf.uio.no/4978) | 1 / 132 |
| 89 | **A12** A-KA-WI-JA-DE<br>to A-ka-wi-ja<br>[KN Cf 914](https://damos.hf.uio.no/845) | **A14** A-KE-TI-RI-JA-I<br>for textile finishers?<br>[MY Fo 101](https://damos.hf.uio.no/5570) | **A16** A-KA-RE-U<br>man’s name?<br>[KN Ga 416](https://damos.hf.uio.no/384) | **A25** RE-U-KA<br>white<br>[KN L 471](https://damos.hf.uio.no/438) | 9 / 24 |
| 90 | **A12** A-PE-KE-I-JO<br>men from A-pe-ke-e<br>[PY Jn 431](https://damos.hf.uio.no/4686) | **B1** A-PE-TE-ME-NE<br>describes a pair of vessels<br>[PY Ta 709](https://damos.hf.uio.no/4976) | **B18** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B21** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | 1 / 31 |
| 91 | **A14** E-PI-WO-QA-TA-O<br>man’s name, genitive<br>[PY Sa 1266](https://damos.hf.uio.no/4957) | **B1** E-RE-U-TE-RI<br>title or name?<br>[TH Av 100](https://damos.hf.uio.no/5200) | **B2** PI-WE-RI-DI<br>to a woman from Pieria?<br>[MY Oe 103](https://damos.hf.uio.no/5580) | **B22** PI-RO-TA-WO<br>man’s name<br>[PY Es 644](https://damos.hf.uio.no/4586) | 13 / 21 |
| 92 | **A14** KU-WA-NO-WO-KO-I<br>for glassworkers?<br>[MY Oi 703](https://damos.hf.uio.no/5611) | **B3** KU-TU-KO-RE<br>entry in an account<br>[ZA 8](https://lineara.xyz/?search=ZA8) | **B22** WA-RA-KO-NO<br>smith’s name<br>[PY Jn 845](https://damos.hf.uio.no/4698) | **B29** PE-RA-KO-NO<br>recipient of wool<br>[MY Oe 118](https://damos.hf.uio.no/5592) | **1 / 0** |
| 93 | **A14** E-PI-WO-QA-TA-O<br>man’s name, genitive<br>[PY Sa 1266](https://damos.hf.uio.no/4957) | **B6** A-TA-O-JO<br>of A-ta-o<br>[PY Vn 34](https://damos.hf.uio.no/5041) | **B17** E-RA-PI-JA<br>deerskins<br>[PY Ub 1316](https://damos.hf.uio.no/4997) | **B22** PI-RO-TA-WO<br>man’s name<br>[PY Es 644](https://damos.hf.uio.no/4586) | 2 / 0 |
| 94 | **A14** KU-WA-NO-WO-KO-I<br>for glassworkers?<br>[MY Oi 703](https://damos.hf.uio.no/5611) | **B6** A-KO-I-DA<br>shepherd’s name<br>[KN Dl 943](https://damos.hf.uio.no/871) | **B22** WA-RA-KO-NO<br>smith’s name<br>[PY Jn 845](https://damos.hf.uio.no/4698) | **B29** PE-RA-KO-NO<br>recipient of wool<br>[MY Oe 118](https://damos.hf.uio.no/5592) | **1 / 0** |
| 95 | **A14** DA-I-JA-KE-RE-U<br>official who allocates land?<br>[PY Aq 218](https://damos.hf.uio.no/4365) | **B8** TA-TI-QO-WE-U<br>man’s name<br>[PY An 724](https://damos.hf.uio.no/4358) | **B12** I-JA-PU₂-WE<br>at I-ja-pu₂?<br>[KN Lc 646](https://damos.hf.uio.no/588) | **B22** I-JE-RE-JA<br>priestess<br>[PY Ep 704](https://damos.hf.uio.no/4579) | 5 / 10 |
| 96 | **A14** E-PI-WO-QA-TA-O<br>man’s name, genitive<br>[PY Sa 1266](https://damos.hf.uio.no/4957) | **B17** E-RA-PI-JA<br>deerskins<br>[PY Ub 1316](https://damos.hf.uio.no/4997) | **B22** PI-RO-TA-WO<br>man’s name<br>[PY Es 644](https://damos.hf.uio.no/4586) | **B25** A-TA-O-JO<br>of A-ta-o<br>[PY Vn 34](https://damos.hf.uio.no/5041) | 2 / 0 |
| 97 | **A14** KU-WA-NO-WO-KO-I<br>for glassworkers?<br>[MY Oi 703](https://damos.hf.uio.no/5611) | **B22** WA-RA-KO-NO<br>smith’s name<br>[PY Jn 845](https://damos.hf.uio.no/4698) | **B25** A-KO-I-DA<br>shepherd’s name<br>[KN Dl 943](https://damos.hf.uio.no/871) | **B29** PE-RA-KO-NO<br>recipient of wool<br>[MY Oe 118](https://damos.hf.uio.no/5592) | **1 / 0** |
| 98 | **A16** PO-RO-E-KE<br>feature of a table, sense unclear<br>[PY Ta 713](https://damos.hf.uio.no/4979) | **A25** E-KE-RO<br>smith’s name<br>[PY Jn 832](https://damos.hf.uio.no/4697) | **B1** PO-RO-U-TE-WE<br>shepherd’s name, dative<br>[PY Cn 131](https://damos.hf.uio.no/4376) | **B10** WE-RA-TE-JA<br>group of women<br>[KN Ap 618](https://damos.hf.uio.no/565) | 12 / 25 |
| 99 | **B1** A-PE-TE-ME-NE<br>describes a pair of vessels<br>[PY Ta 709](https://damos.hf.uio.no/4976) | **B18** KI-RI-NE-TO<br>man’s name<br>[KN Dg 1248](https://damos.hf.uio.no/1153) | **B19** KI-TO-NA<br>tunic<br>[KN Ld 785](https://damos.hf.uio.no/718) | **B21** TE-KI-RI-NE-TO<br>man’s name<br>[KN Dq 686](https://damos.hf.uio.no/623) | 2 / 7 |

**Sources and interpretation.** We calculated the counts from the project’s [two dictionaries](data/README.md) and its transcription of the Disc, with stamp numbers as in Jean-Pierre Olivier, [*Le disque de Phaistos*](https://doi.org/10.3406/bch.1975.2067) (1975), pp. 13–14, 26 and 29. The links in the tables identify occurrences in [DĀMOS](https://damos.hf.uio.no/) and [Linear A Explorer](https://lineara.xyz/). For the glosses we consulted the contexts of those occurrences, Francisco Aura Jorro’s [*Diccionario micénico*](https://www.cervantesvirtual.com/bib/portal/diccionariomicenico/contenido/directo.html) (1985–1993), Michael Ventris and John Chadwick’s *Documents in Mycenaean Greek* (2nd ed., 1973, ISBN 0-521-08558-6) and John G. Younger’s [*Linear A Lexicon*](https://web.archive.org/web/20231203062200id_/https://www.people.ku.edu/~jyounger/LinearA/lexicon.html).

[Back to Section 9](#9-alternatives-to-the-four-group-poseidon-reading) · [Contents](#contents)

---

## 10. Review

### Tom di Mino on the four-group reading

31 December 2026 · [@tdimino](https://github.com/tdimino) · [Pull request #1](https://github.com/michalasobczak/phaistos-disc/pull/1) · [Full report](scripts/audit/README.md) · [Code and tests](scripts/audit/INDEX.md)

Sections 10.1–10.3 summarize Tom di Mino’s audit of [the version he tested](https://github.com/michalasobczak/phaistos-disc/tree/fd533278e6034ba8622f3d487b7ef68057e1585e). [Section 10.4](#104-authors-response) gives our own comparison with Section 9, which we added later.

#### 10.1 Independent reproduction

Tom di Mino independently reproduced the single dictionary solution for A1, B8, A6 and B24 when reading from the center. His [report](scripts/audit/README.md#1-all-connected-four-group-quartets) draws attention to how we chose the groups after seeing two spellings on the Pylos tablet [PY Tn 316](https://damos.hf.uio.no/4985).

> Because the Pylos pair was known before the four groups were chosen (Abstract; Round 1695), uniqueness inside those four cells still cannot establish that the nine sound values are right.

Di Mino counted each intact sign sequence once. He found 5,264 sets of four sequences connected through shared signs and using at most nine distinct signs. With the basic dictionary, 44 sets had a single solution from the center and 43 from the rim. Four in each direction kept a single solution when he expanded the dictionary.

He then compared the 36 sets containing A1 and B8 and exactly nine distinct signs. Three had a single solution from the center in the basic dictionary. Only the set with A6 and B24 retained that result in all three dictionaries.

| Groups paired with A1 and B8 | Basic | Forms attested in Linear B | Expanded |
| --- | ---: | ---: | ---: |
| A6 and B24 | 1 | 1 | 1 |
| A16 and A26 | 1 | 1 | 2 |
| A30 and B25 | 1 | 1 | 13 |

#### 10.2 Limitations and objections

**What do the nine values predict elsewhere?** The nine values alone give complete spellings for three more intact groups. None of the three spellings appears in the basic dictionary.

| Group | Predicted spelling | Evidence in the expanded dictionary |
| --- | --- | --- |
| A26 | SI-DA-I-JO | Absent |
| A30 | SI-DA | Absent |
| B30 | E-RE | Only at [broken tablet edges](data/README.md), as `e-re[` |

[Other quartets](scripts/audit/README.md#2-what-the-nine-core-stamps-predict-alone) sometimes predicted a dictionary entry. In each direction, 34 quartets with a single solution determined at least one additional group. Of those, 5 from the center and 10 from the rim predicted at least one spelling in the basic dictionary.

**How much depends on rare spellings?** When di Mino required at least two attestations per spelling, the Poseidon quartet had no solution. This held whether he counted Linear B alone or both scripts together. Matches for the [37-sign key](#5-a-proposed-reading-of-all-61-groups) fell from 23 to 8 of 60 intact groups. The [filter](scripts/audit/README.md#4-dictionary-coverage-script-mixing-and-ablations) removes 2,495 of the 3,652 spellings in the combined dictionary, including both Pylos spellings.

**How much does the extended key explain?** Di Mino points out that other keys can match more groups in either direction. He also shows how combining the scripts affects B11. With the nine values and `40 = RA`, five spellings fit. Choosing `RA-KU-RO-JO` depends on taking `26 = RO` from `PA-RO-SU`, attested only in Linear A in this dictionary.

**Does the spelling fit Linear B?** The 37-sign key produces six pairs of syllables (`U-U`, `U-I`, `A2-U`, `O-E`, `PU-U`, `PO-E`) and the ending `-SU-I-JO` that occur in none of the 3,311 Linear B spellings in the basic dictionary. The ending `-I-JO` appears in 9 of 52 distinct intact sequences on the Disc, compared with 20 of 3,311 Linear B spellings. Di Mino also notes that the proposed readings have yet to yield a [connected grammatical analysis in Mycenaean Greek](scripts/audit/README.md#syntax-poseidons-stem-and-lexical-comparanda).

**Which writing conventions apply?** Di Mino questions whether later Linear B spelling conventions apply to an earlier Cretan inscription, even if its language was Greek. For example, he notes that the Linear B sign `A2`, assigned to stamp `25`, has no known Linear A counterpart. He also cites [comparisons of seven signs](scripts/audit/README.md#background-chronology-and-graphic-comparisons) with other Cretan scripts. All seven would give different values from those in [Section 7](#7-the-45-stamps-and-their-syllables) under conventional transliteration. Several comparisons are disputed, and visual resemblance alone leaves the sound values uncertain.

**Which way should we read?** From the rim, sign `02` comes first in all 19 groups where it occurs. For the stems `45-07` and `31-26`, all four distinct sequences ending in the stem carry an [oblique stroke](scripts/audit/README.md#5-reading-direction-and-oblique-strokes). None of the four with an additional `12` or `35` does. Di Mino finds no comparable pattern in the initial signs marked by those strokes when reading from the center.

#### 10.3 Proposed further tests

Di Mino proposes the following [tests for future work](scripts/audit/README.md#6-four-follow-up-benchmarks).

1. Compare every quartet with a single solution under the same rules for prediction, dictionary expansion and extension to the rest of the Disc. Exclude duplicate copies of the four starting sequences and report counts both with and without repetitions among the remaining groups.
2. Check how often competing keys and actual Linear B passages produce the unusual syllable pairs and the ending `-I-JO`.
3. Shuffle syllables in the dictionaries as a control. Separately, test known Mycenaean and Cypriot syllabic passages after withholding 25–50% of their words from the dictionary.
4. Test Linear A and Linear B separately. Try published Cretan sign comparisons as constraints and allow alternative signs for one sound, signs that mark a category and endings marked by strokes.

#### 10.4 Author’s response

**Why do we list 99 single solutions in [Section 9](#9-alternatives-to-the-four-group-poseidon-reading) while the audit yields 87?** Both searches use the basic dictionary, require connected groups and count the two directions separately. We selected quartets by how they share signs. Di Mino limited the total number of distinct signs.

| Selection rule | Quartets tested | Single solution from the center | Single solution from the rim |
| --- | ---: | ---: | ---: |
| Section 9 · Each group shares at least two signs with the others and at least one pair shares three or more | 2,293 | 58 | 41 |
| Di Mino · The four groups together use at most nine distinct signs | 5,264 | 44 | 43 |

We found **265 quartets in common**. The Poseidon quartet (No. 3) qualifies for both searches. [No. 33](#which-quartets-share-stamps-in-the-same-way) shares signs in the same pattern but uses 12 distinct signs, so it falls outside the audit. This comparison explains why the counts differ. It leaves open whether the nine proposed sound values are correct.

[Contents](#contents)

---

[License](LICENSE.md) · [Dictionary sources](data/README.md#sources-and-preparation)
