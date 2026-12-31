# Round 1213 · Learning the sound correspondences from other families

*21 December 2026*

We trained a probabilistic alignment on other Vedic word families. Training excluded the target family, its answer label, other labels sharing the proposed spellings and the identical input.

## What the analysis established

Learning raised the fixed alignment’s first-place vote from 13.64% to 13.93%. Shifting the training labels reduced it to 9.69%, showing that other words contain some usable regularities.

## What did not hold up

The original phonetic distance still gave 15.85%. Learning from the available examples did not improve the strongest existing method for selecting a meaning.

*Sources* · Salvatore Scarlata et al. (2026), [UD Sanskrit Vedic](https://github.com/UniversalDependencies/UD_Sanskrit-Vedic/tree/3ce6c31c379d4fc65a4f5073d126b1b24b45dadf) · Oliver Hellwig, Salvatore Scarlata, Elia Ackermann and Paul Widmer (2020), [The Treebank of Vedic Sanskrit](https://aclanthology.org/2020.lrec-1.632/) · Concepticon contributors, [Bengtson 1994, 27 items](https://concepticon.clld.org/contributions/Bengtson-1994-27)
