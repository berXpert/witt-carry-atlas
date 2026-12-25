# Lean · Conservation on actual ternary Witt words

Astra Lean · Base `fd070d9cba0c95cb8950c2cf7cf15c49816150ad`.
[Research proof](../transfer/README.md) · [Lean sources](../../../lean/WittCarryAtlas/Transport/)

**Compiled conditional theorem.** Given the seed orders and two local
auxiliary precision tests per step, `actual_gap` proves conservation for
the actual polynomial readouts of two alternating paths. No hypothesis
assumes a recurrence for the actual depths or delays. The precision
tests themselves have yet to be proved for all returns from the seeds.

## One step

Write A, B and C for the Atlas response, difference and `auxC` at w.
Write O(r) for vanishing of all coefficients of degrees below r.
Let b be either sign. Assume A has order d, B has order 2d, and the
opposite child has order $m$ with $2d\le m<4d$. The two tests are

$$
C(w)-A^3+A^5=O(2d+m+1),\qquad C(w0)-B^3=O(8d).
$$

For $v=w0b$, `block` gives

| Readout | Exact order |
|---|---:|
| A(v) | 2d |
| B(v) | 4d |
| A(vb) | 4d+m |
| A(v(−b)) | 4d |

The proof uses `B_append_zero`, `A_repeat_sign` and `U_append_sign` on
genuine Witt words. Put $E=B+bA^2$. An exact ring identity in
`Expansion.lean` and the valuation estimates in `Step.lean` give

$$
A(vb)=A^4 E+E^3+O(4d+m+1).
$$

When $m>2d$ only the first summand contributes at degree $4d+m$.
When $m=2d$ the head factors as $(A^4+E^2)E$ and the two leading
coefficients in the parentheses are both 1. Thus even the reset gives
an exact order, $6d$.

## Alternating paths

A `Trace` starts with strict $2d<m<4d$. The signs alternate and each
block consists of a zero followed by the current sign. At step i use
the predicted depths $d_i=2^id$ and delays $m_i=m+4(d_i-d)$ in the
two precision tests. `Trace.orders` proves that these predicted values
are realized for every step through the trace length N.
`actual_gap` then compares the two delayed children's
`Polynomial.natTrailingDegree` values at N, using their common starting
depth. It permits different starting signs. Only the single-step theorem
includes the reset case.

## Verification

The four modules compiled individually under Lean 4.30.0 with pinned
Mathlib. The six axiom inspections returned only `propext`,
`Classical.choice` and `Quot.sound`. Equivalent Lake replay from the root

```sh
cd lean
lake build WittCarryAtlas.Transport.Path
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Transport.Path
open WittCarryAtlas.Transport
#print axioms expand
#print axioms head_error
#print axioms head_exact
#print axioms block
#print axioms Trace.orders
#print axioms actual_gap
LEAN
```

The remaining formal step is to derive the auxiliary tests from the
ghost precision windows and propagate them. Finite replay of seed
examples does not certify arbitrary trace length.
