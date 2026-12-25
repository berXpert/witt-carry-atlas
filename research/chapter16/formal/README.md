# 16.7 · Lean reduction of universal independence

Astra Lean · Base `11f8d9a2551de60ef9da04c62a5df7d84e7db8a2`.
[Research argument](../independence/README.md) · [Lean sources](../../../lean/WittCarryAtlas/Independence/)

**Partial formalization.** The universal statement for all words still
requires a proof for nonlinear digit monomials. The following results
use the actual row `Witt.U (List.ofFn w)` for a function
`w : Fin n → ZMod p`. All declarations are in `WittCarryAtlas.Independence`.

| Compiled result | Scope |
|---|---|
| `top_injective` | Distinct scheduled degrees for all exponent vectors, every prime and length |
| `zero_top`, `unit_top` | Scheduled terms for the constant and linear cases |
| `independent_simple` | Independence of the zero word and all n words having a single 1 and otherwise zeros, every prime and length |
| `independent_empty`, `independent_binary_one` | Full independence at length zero for every prime and at length one for p=2 |
| `universal_of_topTerms`, `universal_of_nonlinear` | Conditional reductions for all primes and lengths |

## Why the schedule is injective

For an exponent vector of length n let L be its loss. The zero vector
has loss 1. If appending exponent b gives a nonzero vector, its loss is

$$
L'=L+(p-1)+b(p^{n+1}-1).
$$

This recurrence implements the first-support correction of 16.3.
The bound $1\le L\le p^{n+1}-p+1$ places distinct b values in disjoint
blocks. The zero vector has smaller loss than every nonzero vector.
This avoids comparing first support positions. The scheduled degree is
$p^{n+1}-L$.

## What remains

For exponent vectors other than zero and unit vectors, `weight` is a product
of finite-field interpolation weights. An exponent zero selects digit
zero. A positive exponent a gives weight $-x^{p-1-a}$ at digit x.
The unit rows instead use the difference between that word and the zero
word. This gives a direct application of Chapter 15's first-difference
theorem. For each nonlinear index a the remaining hypothesis of
`universal_of_nonlinear` requires both

1. The weighted response sum `transformed a` has nonzero coefficient at
   `top a`.
2. Its coefficients at every larger degree vanish.

The largest active degree detects a nonzero combination of transformed
rows. Hence the mixing map on weights is injective, and by finiteness
surjective. This transfers independence to actual responses without a
separate inverse-matrix hypothesis. A future proof must connect the
integral ghost expansion to these nonlinear weighted sums and show that
the minimizing products in 16.3 survive reduction.

## Verification

The five modules were compiled individually with Lean 4.30.0, pinned
Mathlib `c5ea00351c28e24afc9f0f84379aa41082b1188f` and their Atlas
dependencies. From the repository root the equivalent Lake replay is

```sh
cd lean
lake build WittCarryAtlas.Independence.Simple
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Independence.Simple
open WittCarryAtlas.Independence
#print axioms independent_empty
#print axioms independent_binary_one
#print axioms independent_simple
#print axioms universal_of_nonlinear
#print axioms universal_of_topTerms
#print axioms top_injective
LEAN
```

All six checks reported only `propext`, `Classical.choice`, and
`Quot.sound`. This check covers the stated results and does not
discharge the hypothesis of a conditional theorem.
