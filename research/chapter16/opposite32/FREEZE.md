# Opposite-prefix projection · frozen test

Vela · C16.55 · base 7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd

Before generating lengths **10 and 11**, retain the projection used
through nine. Use the last intercept with the last trit zero, all
prefixes of length j = floor((n−1)/2), all intervening suffixes in
lexicographic order, and both [Cycle 30](../prefix30/README.md)
signed sums A (negative D shifts) and B (ordered E shifts).
Use one representative x < −x per opposite nonzero prefix pair,
negating trits independently. For both matrices subtract row −x
from row x. No column restriction, rescaling or row selection by rank.

Predict that the vertical stack of PA and PB has rank 2s, with
s = (3^j−1)/2. The shapes of each component are 40 by 243 at ten
and 121 by 243 at eleven. Report the actual stack rank, kernel and
quotient gains and sum rank even if the prediction fails. A failure of
full rank leaves the weaker exponential growth question open.
