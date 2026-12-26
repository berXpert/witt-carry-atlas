# How many extra states predict vulnerability?

A deterministic reader gets the first four digits and then one pair of
units at a time. It knows the length, position and cutoff. The seed and
the [two residues](../flip/README.md) β,h are free and must evolve by
their original rule, applied through the current prefix. The reader
may carry one further register with m possible values. Its job is to
say whether the completed word has an opposite-flag partner within
three coefficient differences. Both words range over the two families.

**The register can be ternary at twelve digits. Fourteen digits require
at least four values.** For a fixed window the following are exact
minimum sizes, allowing arbitrary position-dependent transition tables.
A trit has three values, so 12 values require three trits.

| Length | Last degree | Endpoints | Extra values needed after successive prefix lengths 4, 6, … | Peak | Extra trits |
|---|---:|---:|---|---:|---:|
| 12 | 990 | 80 | 1, 1, 2, 3, 2 | 3 | 1 |
| 14 | 2970 | 140 | 1, 2, 3, 4, 4, 2 | 4 | 2 |
| 16 | 8892 | 1,614 | 1, 2, 3, 7, 12, 5, 2 | 12 | 3 |
| 16 | 8910 | 276 | 1, 1, 2, 7, 7, 5, 2 | 7 | 2 |
| 18 | 26784 | 42 | 1, 1, 2, 2, 2, 3, 3, 2 | 3 | 1 |

The last row uses the [new family census](../holdout/README.md).
These are fitted finite machines. Their table sizes and construction
cost are separate from their working memory. No bound is asserted on a
reader that changes the two residues or makes multiple passes.

## The smallest obstruction here

Read ten digits and leave four to go. All these prefixes have the same
state (1202,1,0). Each row lists **every** suffix that leads to a
vulnerable fourteen-digit word in this window.

| Prefix | Suffixes |
|---|---|
| 1202122112 | None |
| 1202112211 | 2212 |
| 1202221212 | 2121, 2122 |
| 1202221111 | 2122 |

Two prefixes that share the extra state must give identical answers on
every common suffix. Four different rows therefore need four values.
[Lean](../formal3/README.md) checks the common state and the lower
bound conditional on these answers. The census supplies the answers.

## Why the upper bound matches

Within each fixed seed and residue state, give two prefixes the same
local index exactly when their sets of accepting suffixes coincide.
After reading a block, the new suffix set is obtained by restricting
to suffixes starting with that block and removing it. The free state
updates deterministically. The new local index is therefore determined
by the current state, block and position. Indices can be reused in
different free states and at different positions. The largest local
count over all positions is both necessary and sufficient.

[Implementation](state.py) builds all transitions, asserts consistency
where prefixes merge, then reads each word using the tables and compares
with the endpoints. [Output](state.txt) also gives counts when no
seed or residue information is free.

## The arithmetic candidate versus the fitted machine

On the 2101 branch the [third residue](../signs/README.md) predicts
actual partner differences. It cannot serve as the complete fitted
register. For example 210111121121 and 210111111122 both finish with
(β,h,c) = (2,0,2). Only the first is vulnerable at K = 990. At K = 8892
on sixteen digits, 26 of the 27 final triples contain both outcomes.
See the [test](residue.py) and [counterexamples](residue.txt).

## More readings can make classification harder

At length sixteen, extending K from 8909 to 8910 reduces the number of
vulnerable words from 440 to 276, yet raises the minimum number of
extra states from four to seven. A subset of a simple language can
require more memory to recognize. Loss of vulnerability is monotone
with increasing K. The complexity of recognizing what remains need
not be monotone.

If K will only be announced **after** the word is read, the reader
must remember when vulnerability ends. Record the last event before
a word loses its final partner. That label identifies its entire
vulnerability history, starting at the first flag cutoff. Run the
same suffix argument with these labels. Peak extra state counts for
all such windows are 9, 7 and 23 at lengths 12, 14 and 16 respectively.
[Replay](windows.py) starts from all short pairs and advances each to
its fourth difference. The [event log](windows.txt) gives length, K,
pairs, endpoints, peak and per-position counts. Unlisted K retain
the preceding values. The last event removes all pairs.
