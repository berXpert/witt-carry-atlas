# C14.137 · Six lines cover the ternary projective plane

Astra Lean · Cycle 15, task 4 · `codex/lean-14-plane15` · reviewed base `b760d5453bd9503b6c3511f47042190de7446653`

**Each reply center lies on a line containing three of the seven selected forms. No line contains four.** [Plane.lean](Plane.lean) certifies this finite geometry step in [the size-twelve example of C14.130](../rank14/README.md#the-first-gap-of-two). The minimax argument is separate.

## Finite certificate

Take all seven nonzero binary triples as vectors over $\mathbf F_3$. Theorems `support` and `distinct` check this description and projective distinctness. A nonzero normal $n$ defines the line $n\cdot q=0$. Its weight is the number of selected triples $q$ satisfying the equation.

| Line | Selected points |
|---|---|
| $x=0$ | 010, 001, 011 |
| $y=0$ | 100, 001, 101 |
| $z=0$ | 100, 010, 110 |
| $x=y$ | 001, 110, 111 |
| $x=z$ | 010, 101, 111 |
| $y=z$ | 100, 011, 111 |

Every triple either contains zero or repeats a nonzero trit. Thus these lines cover all 13 projective centers. Theorems `six`, `cover`, `heavy_iff` and `projective_normals` check the cover and show that these are precisely the six weight-three lines up to scaling. Theorem `upper` checks all 26 nonzero normals. Theorem `optimal` combines attainment through each center with the global upper bound.

For each nonzero center $p$, `quotient_check` and `discard` supply a selected representative $u$ outside $\langle p\rangle$ and three distinct selected forms $q$ with
$$
q=ap+bu,\qquad a,b\in\mathbf F_3.
$$
Their images modulo $\langle p\rangle$ are therefore zero or multiples of the same surviving direction. The center need not itself be one of the seven.

## What gives the query gap

The following deductions use the [C14.126 minimax model](../rank13/README.md#adaptive-minimax-recurrence) and [C14.130 weighted bound](../rank14/README.md#a-weighted-bound-and-a-family-attaining-it), outside this Lean file.

* **State.** In size 12 start with four independent observed columns and eight hidden coordinates. The projected space has dimension four. Its coordinate forms are one independent form and the seven selected forms on the complementary three dimensions. This is the realization with a coupling matrix spanning the annihilator. Each query returns one chosen coordinate column on every row. The adversary may use any compatible alternating completion.
* **Fixed cost.** The eight nonzero forms are projectively distinct. The fixed projection criterion gives $F=8-1=7$ additional queries.
* **Adaptive upper bound.** Query the independent coordinate. A zero functional ends in failure. Otherwise the recurrence restricts the remaining forms to a hyperplane, or equivalently quotients their dual by the reply center. The three forms from `discard` can be left unqueried by the fixed projection criterion. Query the other four. Thus $V\le1+4=5$.
* **Adaptive lower bound.** A two-dimensional vector subspace inside the complementary three-space has weight at most three by `upper`. One outside meets that three-space in a single direction and can contain at most one selected form there plus the independent form. Hence $W_2=3$. The nonzero-reply branch bound gives $V\ge8-W_2=5$. The saving is exactly two.

A basis change on the projected space reexpresses all forms together and preserves incidences. Permuting or individually rescaling query coordinates preserves the column model. Arbitrary mixing of these coordinates can change the available queries. No arithmetic realization, exclusion of smaller examples, or global minimax theorem is formalized here.

## Replay

Run from the repository root with Lean 4.30.0 and `Std`. The separate Python replay uses Python 3.9.6 with assertions enabled.

```sh
sh research/chapter14/formal15/check.sh
sh research/chapter14/rank14/check.sh
```

The standalone Lean proof passed with warnings as errors. All ten axiom reports used only subsets of `propext` and `Quot.sound`. The Python replay matched both archived transcripts, including the size-twelve costs and mixed controls. It uses archived arithmetic data and performs no new GP or Fourier calculation.
