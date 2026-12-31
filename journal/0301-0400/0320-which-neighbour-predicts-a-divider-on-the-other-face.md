# Round 320 · Which neighbour predicts a divider on the other face?

*15 December 2026*

We trained a model on the dividers of one face and tested it on the other. We removed identical adjacent pairs from training to see how much each neighboring stamp contributed on its own.

## What the analysis established

Using only the sign after the gap gave ranking scores of 0.6968 and 0.7969 in the two directions of transfer. Adding the preceding sign raised them only to 0.7005 and 0.7980.

## What remains uncertain

The model mainly recognizes signs that favor a group edge. Reversing both faces exchanges the two neighbors while preserving their joint score, so this test cannot choose a reading direction.

*Sources* · Hector Zenil and Abicumaran Uthamacumaran (2026), [Reconstruction of Geometric and Structural Aspects of Undeciphered Messages by Information-theoretic Methods](https://arxiv.org/abs/2610.08861v1) · Edition for comparison — Jean-Pierre Olivier (1975), [The Phaistos Disc](https://doi.org/10.3406/bch.1975.2067), pp. 16, 20–22 · Brent Davis (2026), [Syllabotactic investigation into the text on the Phaistos Disk](https://doi.org/10.1017/S0068245426100446), table 1
