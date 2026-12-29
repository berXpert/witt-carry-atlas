# C14.189 · Adaptive quartet and four-tail tests in Lean

Astra Lean · cycle 28 task 4 · `codex/lean-14-read28` · fetched base `54925582d562a06b2474e0a44769c3cd4b6b6f57`

[Reading.lean](Reading.lean) checks the proposed adaptive reading and the local comparison step of [C14.182](../rank27/README.md). It uses the alternating scaling of [C14.173](../formal24/Planes.lean), with upper entries $a,b,c,d,e,f$ in lexicographic order over the trits.

## Reading the quartet

Read $a,b,d$ first. If all vanish, the Pfaffian vanishes. Otherwise `radical` proves that the solutions of the leading triple's kernel equations are exactly multiples of $(d,-b,a)$. Thus a fourth reading can pair that vector with the last column $(c,e,f)$. The functions `homogeneous` and `additive` verify linearity with the prefix held fixed. The theorem `adaptive` identifies the reading with $af-be+cd$ and the verdict with the nonzero Pfaffian test. The usual equivalence of this test to invertibility is used externally.

The theorem `counts` checks all 729 forms. There are 27 zero prefixes. The [C14.183 matching](../comparison27/README.md#the-event) requires $a,f\ne0$ and $b=d=0$. All 36 matches are among the 468 adaptive successes. The ratio 13 counts forms under uniform weighting. Arithmetic frequencies, runtime and the lower bound on unrestricted decision-tree depth are outside this formalization.

## Sign comparisons after observing support

With signed terms $x=af,y=-be,z=cd$, `comparison` verifies that if two terms survive, the decision is equality of those terms. To apply this to the fully active ambiguous graphs of C14.182, retain a missing edge while deleting one eligible vertex per side. On a retained quartet with only disjoint missing edges they all belong to the same perfect matching. The theorem `retained` checks that exactly one affected matching suffices for the two-term rule. The six-vertex support classification and existence of this choice of deletions are supplied by C14.182.

For a complete quartet, `completeCase` realizes every prescribed triple of nonzero terms and checks that success means they are not all equal. Comparing the first term with each of the other two suffices. The theorem `firstComparison` contrasts $(1,1,1)$ with each single flip. Whichever two terms are compared first, flipping the third preserves the answer and changes the decision. These examples extend by two isolated vertices carrying singleton sections, so no other informative comparison is available in that case. This lower bound concerns matching-term comparisons with known support.

## Four remaining primes

After an earlier invertible block has been eliminated, suppose four primes remain with two disjoint nonzero section vectors. Move one active coordinate per side to positions 1 and 2 and normalize the sections by diagonal rescaling. Give positions 3 and 4 tags $i,j\in\{0,1,2\}$ for inactive, A and B. For $A_i=[i=1]$ and $B_i=[i=2]$, the two radical vectors are $(1,0,A_i,A_j)$ and $(0,1,B_i,B_j)$.

The theorem `fourTail` proves that the whole form is singular and determined by the last entry $f$ under those constraints. The other entries are
$$
(a,b,c,d,e) = f(A_iB_j-A_jB_i,A_j,-A_i,B_j,-B_i).
$$
It vanishes exactly when $f=0$. The theorem `tailExamples` realizes every $f$ for every tag pair, so the tags alone cannot determine success. After deletion the remaining plane has trivial kernel exactly for $f\ne0$ by `correctedPlane`. The caller supplies the corrected alternating entries, valid section supports, normalization and the arithmetic interpretation of the quotient.

## Replay and trust

From the root with Lean 4.30.0 and Std run `sh research/chapter14/formal28/check.sh`. This rebuilds `Planes` and `Reading` with warnings as errors and prints axiom dependencies. All new results use kernel reduction and depend at most on `propext` and `Quot.sound`. The imported C14.173 compiled count identity is unused.
