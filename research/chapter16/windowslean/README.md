# Two numeric cutoffs for descent and high-branch exchange

Astra Lean · Chapter 16 cycle 26 · Base `5c395c7fa5eb2e6d4000f3a057d95163600ea982`

The [word theorems](../../../lean/WittCarryAtlas/High16/WordExchange.lean)
apply to any ternary Witt word $w$ with positive first order $m$,
second order $2m$ and two exclusive [ghost cutoffs](../precision/README.md)

$$
W_0(w)>4m,\qquad W_1(w)\ge 8m.
$$

Here $W_j$ is `Transport.win w j`. The inequality $W_2\ge 3W_0$
supplies the other precision needed by `Tie.of_bounds`. The theorem
`Tie.child` propagates all these assumptions to $v=w0b$ at depth
$2m$ for either sign $b=\pm1$. There is no assumption about a first
exceptional zero or a finite search cutoff.

## What follows

Write $d,e$ for the first and second orders, and
$\beta=[t^{2m}]B(w)$ for the delayed sign.

* `Tie.second_repeat` and `Tie.descent` prove $e(w0bb)=6m$ and
  $d(w0bb)>e(w0bb)$ exactly when $b=-\beta$.
* The delayed sign at $v$ is $b$. Set $D=A(v0(-b)(-b))$ and
  $G=A(v0bb0)$. The theorem `Tie.heads` proves both vanish below
  $14m$. Their coefficients there are $-\beta-b$ and $-\beta+b$.
  By `Tie.exchange`, $D$ has order above $14m$ when $b=-\beta$,
  and $G$ has order above $14m$ when $b=\beta$. The other order
  in each case equals $14m$. Finiteness of the orders follows from
  the existing Witt nonvanishing theorem.
* `Tie.descending_depth` proves $o(D)=8m+d(w0bb)$ if $d(w0bb)<8m$.
  The strict cutoff matters because the proof bounds the error
  beginning at degree $16m$.

These are forward implications. The hypotheses do not classify every
reachable tie, rule out additional high stems or establish the full
[companion depth recursion](../balance/proof.md).

## Proof route

[Readout](../../../lean/WittCarryAtlas/High16/Readout.lean) identifies
Cauchy multiplication of the ternary series with the actual polynomial
coefficient convolution. [WordWindow](../../../lean/WittCarryAtlas/High16/WordWindow.lean)
combines the zero append identities with `seed_correct` and
`shift_bound` to obtain both series comparisons in `Descent16.Window`.
The first part of [Remainder](../../../lean/WittCarryAtlas/High16/Remainder.lean)
bounds the discarded terms of the repeated sign formula starting at
$7m$. This supplies the first repeat through $6m$ even if its boundary
coefficient vanishes.

[WordBranches](../../../lean/WittCarryAtlas/High16/WordBranches.lean)
subtracts the two repeated responses and derives the zero step by
applying the unit update for $B$ and the existing [ghost residue
theorem](../residue/README.md). Both errors have order at least $8m$.
This discharges the `Companion16.Branches` assumptions used in the
[signed comparison](../companionlean/README.md).

For the second repeat the proof uses `corrected_return` directly on
the Witt polynomials. This bypasses the abstract integer witnesses in
[the earlier series calculation](../highlean/README.md). Using just
the lower bound $d(w0bb)\ge 6m$, the long repeat gives

$$
D-A(v)^4 A(w0bb)\equiv 0\pmod{t^{16m}}.
$$

This lower bound on the error covers both choices of $b$. Requiring
the order of $A(w0bb)$ to be exactly $6m$ would lose the descending
case. The signed comparison at $v$ then gives the head of $G$.

## Verification

With Lean 4.30.0 and the pinned Mathlib, all five new modules compiled.
All 15 declarations in [the audit](../../../lean/Audit16Windows.lean)
reported only `propext`, `Classical.choice` and `Quot.sound`.
This check used direct Lean compilation in dependency order with a
temporary object directory and the pinned compiled dependencies.
The equivalent Lake replay from the repository root is

```sh
cd lean
lake build WittCarryAtlas.High16.WordExchange
lake env lean Audit16Windows.lean
```
