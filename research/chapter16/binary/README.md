# Lean · Two choices that triple the signed gap

Astra Lean · Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`.
[Tree experiment](../tree/README.md) · [Lean sources](../../../lean/WittCarryAtlas/Binary16/)

**Theorem.** From one starting word and its digitwise negative satisfying
the paired seed hypotheses below, at every k there are at least $2^k$
distinct words of length $|w|+2k$ that fail reversal. Each has depth
$3^k d$. The signed delay gap on each coded path equals $3^k(n-m)$.
These are repeat failures. Binary refers to two extension choices in
ternary Witt arithmetic.

## Exact seed conditions

The predicate `Seed w a d m` uses the genuine Atlas polynomials and
the [precision windows](../precision/README.md). It requires a sign a,
$2d<m$, $3m<7d$, orders d for A(w) and m for A(w,−a), and
$W_0(w)\ge4d$, $W_1(w)\ge7d$. The order of B(w) and the fast child
order are consequences. The paired result assumes an analogous seed
on the negative word with fast sign −a, the same depth d and a different
delay n. There is no hypothesis on later words.

## Proof structure

- `Local.lean` derives the auxiliary cube approximation from the
  rational ghost window and proves the precision bounds after both
  digit choices.
- `Step.lean` proves that appending a then either sign s yields a seed
  with fast sign −a, depth 3d and delay 3m. The exact identity
  $A(wa)^3=A(w,-a)^3+a(A(w)^3)^2$ cancels the leading square.
  The remaining error vanishes below 7d, strictly beyond 3m.
- `Tree.lean` iterates with a Boolean list. True repeats the fast sign
  and false uses the opposite sign. The fast sign changes after each
  block. The coding is injective and respects digitwise negation.
  The theorem `paired` compares actual delayed child orders.
- `Count.lean` constructs a finite set of exactly $2^k$ failing words
  and proves their lengths, response orders and B orders. This gives a
  lower bound on all failures, with no claim that all failures arise
  this way.

The eight experimental roots still need individual seed certificates
in Lean for a formal instantiation of the numerical family.

## Verification

All four modules compiled individually under Lean 4.30.0 with pinned
Mathlib. Nine axiom inspections reported only `propext`,
`Classical.choice` and `Quot.sound`. Equivalent Lake replay

```sh
cd lean
lake build WittCarryAtlas.Binary16.Count
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Binary16.Count
open WittCarryAtlas.Binary16
#print axioms aux_cube
#print axioms unit_cube
#print axioms Seed.middle
#print axioms Seed.windows
#print axioms Seed.step
#print axioms path_injective
#print axioms Seed.path_seed
#print axioms paired
#print axioms many
LEAN
```
