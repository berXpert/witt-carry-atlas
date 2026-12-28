# C14.133 · Three adaptive queries versus four fixed queries

Astra Lean · Cycle 14, task 4 · `codex/lean-14-save14` · reviewed base `b14612eed364c772da6818fade787834ab8d18c2`

[Saving.lean](Saving.lean) proves the exact additional query counts for the finite Pfaffian test in the [C14.126 support-four example](../rank13/README.md#exhaustive-comparisons). It uses explicit column replies and no minimax recurrence.

## Finite reduction

Label the six indices $0,1,2,3,4,5$. The observed row at 0 is $(0,1,1,1,1,0)$, equivalently the observed column is its negative. On the remaining five indices the upper triangle is

$$
\begin{pmatrix}
0&x&y&z&a\\
 &0&u&v&b\\
 & &0&w&c\\
 & & &0&d\\
 & & & &0
\end{pmatrix}.
$$

Fill the lower triangle by skew symmetry. A reply reports all four incident unknown entries in upper-triangle orientation. This recoding just flips known signs and discards the diagonal and previously known entry. Lean numbers these five queries 0 through 4. The discussion below uses 1 through 5.

The standard identity $\det S=\operatorname{Pf}(S)^2$ reduces invertibility to a nonzero Pfaffian. This identity is external. Lean defines the Pfaffian by first-row expansion, then proves in `collect` that it equals
$$
x(d-c)-y(d-b)+z(c-b)+u(d-a)-v(c-a)+w(b-a).
$$

## Strategy and obstructions

* **Three adaptive queries suffice.** Query 5, obtaining $(a,b,c,d)$. Among four trits two agree. Query the corresponding two positions among 1 through 4. Only the edge between the other two positions remains hidden. Its coefficient is the signed difference of the matching trits, hence zero. For example if $a=b$, query 1 and 2 and ignore $w$. Theorem `three_adaptive` chooses the positions from the first reply and proves equality of the Pfaffians of all consistent completions.
* **Two adaptive queries fail.** Answer a first request at 5 with $(0,0,1,1)$ and any other first request with four zeros. For each possible second request `adversary` gives two completions matching both answers with opposite zero status. Theorem `two_fail` allows the second index to be any function of the first reply.
* **Three fixed queries fail.** At least two positions remain unseen. Change only the edge between two unseen positions from zero to one. Choose one disjoint edge equal to one, leaving every other free edge zero. The second completion has one surviving matching and the first none. For example, after fixed requests at 1, 2 and 5, take $b=1$ and vary $w$. Theorem `three_fail` certifies every ordered triple, including repetitions.
* **Four fixed queries suffice.** Positions 1 through 4 expose every free entry. Theorem `four_fixed` proves equality of the full states from these replies.

The two lower bounds use fourteen explicit pairs of states. Kernel reduction checks the opposite labels, all 125 ordered triples for the fixed obstruction and all 25 ordered pairs for the adaptive adversary. No arithmetic label enters these tests.

## Which coordinates matter?

Simultaneous permutations, including relabelling the known index, preserve query costs. So do known independent invertible diagonal row and column scalings. Each transformed column can be converted back using just that column, and invertibility is unchanged. In alternating coordinates a diagonal congruence normalizes the four nonzero observed entries to one. The adaptive equality test uses these normalized signs. General column mixing can turn one transformed query into a combination of several original columns. Rank invariance alone does not transport that query bound.

The proof assumes arbitrary alternating completions over trits. Applying it to an arithmetic state requires the valid omissions, Schur elimination and compatible bases of [C14.122](../rank12/README.md#exact-completion-ranks). Additional prime information or realizability constraints may restrict the adversary. No minimality over smaller dimensions or arithmetic realization of the witnesses is proved here.

## Replay

From the repository root with Lean 4.30.0 and `Std` run

```sh
sh research/chapter14/formal14/check.sh
```

The standalone proof passed with warnings as errors. The six axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No GP, Fourier data or external game-tree calculations enter the proof.
