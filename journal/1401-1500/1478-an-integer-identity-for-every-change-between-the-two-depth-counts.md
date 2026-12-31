# Round 1478 · An integer identity for every change between the two depth counts

*27 December 2026*

For each adjacent sign pair we recorded changes in a grid indexed by distance from either end. Because the totals at both ends stay fixed, each row and column of changes sums to zero.

## What the analysis established

Taking cumulative sums along both dimensions reduces the largest affected length by two and preserves the balance of signs. Reversing the calculation recovered the changes in eighty examples, including 75 constructed with three lengths.

## What remains uncertain

The identity permits signed changes. It describes how a difference between two alternatives can be recorded, without deciding which collection was originally stamped.

*Sources* · BibleNLP and SIL and eBible.org (2026), [eBible corpus](https://github.com/BibleNLP/ebible/tree/2bde52b4c2cfd7056cf4ed07c48969647df79744) · Harald Hammarström, Robert Forkel, Martin Haspelmath and Sebastian Bank (2026), [Glottolog database 5.4 as CLDF](https://github.com/glottolog/glottolog-cldf/tree/84977fcab99ddca540550ba99984a32e908a7fcf) · Sebastiano Vigna (2015), [SplitMix64, fixed increment version of the generator of Steele, Lea and Flood](https://prng.di.unimi.it/splitmix.c)
