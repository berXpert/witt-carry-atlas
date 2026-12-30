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
reachable tie or rule out additional high stems. The exact depth
recursion below requires strict starting bounds.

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

## Exact depth transfer and pairing

The [companion proof](../../../lean/WittCarryAtlas/High16/CompanionDepth.lean)
continues the argument from `e0493e24`. Write $N=A(v)$, $H=B(v)$,
$Z=N+H$ and $J=B(v0)$. Since $H-bN^2$ starts at degree at least
$6m$ and $C(v)-N^3$ at least $10m$, the zero formula gives
$J=N^3-bN^4$ modulo $t^{10m}$. Also $Z^3=N^3$ modulo $t^{12m}$.
The square difference and the two branch errors then give

$$
G-D\equiv b(J^2-Z^6)\equiv N^7\pmod{t^{16m}}.
$$

The unit update gives $B(vb)=N^3$ modulo $t^{8m}$. Multiplying by
$N^4$ accounts for the seventh power, so `Tie.companion_bound` yields
$G=N^4 A(w0bb0)$ modulo $t^{16m}$. The exact shift in
`Tie.companion_depth` is $8m$ when $d(w0bb0)<8m$.

Let $f=d(w0(-\beta)(-\beta))$ and $g=d(w0\beta\beta0)$.
With $f,g<8m$, [the word tree](../../../lean/WittCarryAtlas/High16/WordTree.lean)
realizes the [abstract recursion](../balance/proof.md) on Witt words.

| Choice at the current tie | Next depth | Next pair |
|---|---:|---|
| Fast, $b=-\beta$ | $2m$ | $(8m+f,14m)$ |
| Delayed, $b=\beta$ | $2m$ | $(14m,8m+g)$ |

`Tie.follow` proves this for an arbitrary finite list of choices.
The bounds propagate, so only the starting pair requires testing.
When $f=g$, `Tie.mirror` proves that complementing every choice
exchanges the two final orders. This does not assert equality of the
high orders under a change of the last sign alone.

## Verification

With Lean 4.30.0 and the pinned Mathlib, all seven new modules compiled.
All 21 declarations in [the audit](../../../lean/Audit16Windows.lean)
reported only `propext`, `Classical.choice` and `Quot.sound`.
This check used direct Lean compilation in dependency order with a
temporary object directory and the pinned compiled dependencies.
The equivalent Lake replay from the repository root is

```sh
cd lean
lake build WittCarryAtlas.High16.WordTree
lake env lean Audit16Windows.lean
```
