# Cycle 45 · The low-slot permutation of a signed reading

Base `0367447fe00c8e105fc1801ef653cbce8228963c` on
`codex/lean-18-reverse45`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse45.lean)
checks the permutation behind [Paper II §44](../synthetic2/README.md#44-the-graph-of-a-reading).

## One edge

For every width m, `Low m` stores normalized pairs in slots 1 through m.
The array index starts at zero. For label p, source constant z and
destination $w=z-p$, let $e=[w\ne0]$. On positive slots,

$$
 B'_i=B_i+pA_i,\qquad
 A'_1=A_1+p-ew,\qquad
 A'_{i+1}=A_{i+1}+p(1+e)A_i+eB_i.
$$

Given equal outputs, induction proves equality of the input A slot
using the preceding pair and then equality of the B slot. The domain
is finite, so this yields a permutation `perm`. The affineness
theorems use $F(u+v-y)=F(u)+F(v)-F(y)$, which gives linearity of
the translated map over the prime field. The same identity holds
for the composition `action` over any signed sequence.

## Paths and ratios

`Path` assumes signed edges, stable entry at degree at least three
and normalized arrays with $A_0=1$, $B_0=z$. It requires the
[Reverse40](../formal40/README.md) polynomial updates with corrections
$c=ez$ and $f=p$. The general [Reverse42 model](../formal42/README.md)
allows unspecified corrections, which would leave the first slot
undetermined. `Path.constants` proves propagation of the normalization.
`step_low` and `Path.endpoints` identify the permutation on the
coefficients of the actual polynomial recurrence.

For two such paths of length j with the same terminal constant and
reversed ratios congruent modulo $T^{j+2}$, `same_action` gives **the
same permutation on all low inputs**. The starting stable degrees
may differ. The proof applies [Reverse41](../formal41/README.md)
to recover all labels and constants. The theorem `endpoint_iff`
then gives equality of the final low pairs exactly when the initial
pairs agree. The permutation exists on the whole finite fiber even
when the arithmetic support occupies only part of it.

The remaining interface is the passage from ghost-derived seeds and
surviving words to stable entry, signed edges and these normalized
polynomial updates. The Lean result does not count raw prefixes,
certify entrance tables or prove a coverage or mixing threshold.

## Replay

Run from the repository root with pinned Lean dependencies.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse45
lake env lean ../research/chapter18/formal45/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked 19 public
declarations with dependencies within `propext`, `Classical.choice`
and `Quot.sound`.
