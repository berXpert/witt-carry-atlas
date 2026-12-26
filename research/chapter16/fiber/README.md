# What can a truncated observation recover?

Base `70c90196bcab9ca19b97bb03bb2783074d078355`. The two modules use
Lean 4.30 and Std. They concern a single unknown word and permit arbitrary
decoders. Linear combinations and histograms are separate recovery tasks.

[Decode.lean](../../../lean/WittCarryAtlas/Fiber16/Decode.lean) proves
that an observation recovers a label exactly when all words with the
same observation have the same label. For a total decoder we assume
the label type has a default value for unused observations. A pair
of indistinguishable words with different labels rules out recovery.
A finer observation preserves every recoverable label.

For a coefficient stream, precision $N$ retains indices $0$ through
$N-1$. The theorem `sharp` certifies a threshold from two facts.
At precision $N+1$ each fiber has a single label. At precision $N$
one collision crosses labels. Then exactly the precisions above $N$
suffice. The stream and the two certificates are inputs to the theorem.

[Labels.lean](../../../lean/WittCarryAtlas/Fiber16/Labels.lean) orders
the positive child first and the negative child second. The larger
order gives the delayed sign. Equal orders give neither sign. The tie
indicator records unequal orders. Recovering the word implies recovery
of the pair, then the sign, then the tie. Explicit two-input examples
prove all three reverse implications fail for abstract labels.

The module also studies a different observation, the pair of orders
each capped at $N$. If the smaller order is below $N$, the comparison
survives. The theorem `censored_iff` says a function of the sign is
recoverable exactly when it is constant among words with both orders
at least $N$. On unrestricted pairs, $(N,N)$ and $(N+1,N)$ show
the obstruction at every cutoff.

The abstract examples make no claim of Witt realizability. In
particular, observing a truncated parent polynomial and observing
two capped child orders are different experiments.
