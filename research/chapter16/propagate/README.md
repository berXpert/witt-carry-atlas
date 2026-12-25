# Adjacent cuts determine all interior ranks

Base `e5074cf83ce1ec52b608ad8c166fa1b21f1eb0be`. The
[reduction](../middle/reduction.md) holds over every prime field,
with the [actual numeric probes](../probeslean/README.md).
Write $s=n-j$ and $B(j,s)=j+1+\sum_{i=0}^{s-1}p^i$.

* [Left.lean](../../../lean/WittCarryAtlas/Propagate16/Left.lean)
  restricts a prefix function by setting its last digit to zero.
  This sends columns at cut $j+1$ to columns at cut $j$ whose
  suffix begins with zero. Every function on shorter prefixes
  extends by ignoring the last digit. Therefore full ambient rank
  at $j+1$ forces full ambient rank at $j$.
* [Keys.lean](../../../lean/WittCarryAtlas/Propagate16/Keys.lean)
  gives an injection of generator indices at the later cut into
  those at the preceding cut. It has an explicit left inverse.
  The same restriction sends the later family to precisely that
  indexed subfamily, so independence propagates to the right.
* [Right.lean](../../../lean/WittCarryAtlas/Propagate16/Right.lean)
  proves equality of the generator and column spans for $s>0$.
  Varying the first suffix digit gives a nonzero constant difference.
  The theorem `sharp` equates rank $B(j,s)$ with independence of the
  indexed generators. The theorem `right` propagates this equality
  to the next interior cut.
* [Adjacent.lean](../../../lean/WittCarryAtlas/Propagate16/Adjacent.lean)
  combines the steps. At fixed length $n$, assume rank $p^a$ at cut
  $a$ and rank $B(a+1,n-a-1)$ at cut $a+1$. Then every $j<n$
  attains $\min(p^j,B(j,n-j))$.

For the ternary conjecture choose $a=\lfloor(n-1)/2\rfloor$ and
$n\ge3$. These two starting ranks remain hypotheses. The exact output
rank is already proved separately in `Probes16.output`.
