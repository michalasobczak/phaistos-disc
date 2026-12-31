# Round 490 · Can the reader detect a wrong sign value?

*16 December 2026*

We deliberately made one of six supplied values wrong and asked whether the other five could reveal the mistake. We then ran the same check on examples with no mistake.

## What the analysis established

When exactly one error was guaranteed, the procedure located it in 56 of 80 works. In 34 works it also supplied the correct replacement.

## What remains uncertain

Removing a constraint improved the score in **66 of 80** fully correct examples. Without advance knowledge that an error existed, the method often undermined a sound assignment.

*Sources* · Graham Cunningham et al. (2006), [The Electronic Text Corpus of Sumerian Literature](https://hdl.handle.net/20.500.12024/2518) · Jeremy Black et al. (2006), [Dumuzid and his sisters, line 82](https://etcsl.orinst.ox.ac.uk/edition2/etcslgloss.php?charenc=gcirc&lookup=c1413.82) · Bradley Hauer et al. (2014), [Solving Substitution Ciphers with Combined Language Models](https://aclanthology.org/C14-1218/)
