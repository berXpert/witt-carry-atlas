# Precision on a zero-sign return

Astra Lean · Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`.
[First transition](../transport/README.md) · [Research argument](../transfer/README.md) · [Lean](../../../lean/WittCarryAtlas/Precision16/)

[Shift proof](SHIFT.md) discharges the first comparison below. Only the
scalar residue and actual seed instances remain open for conservation.

## A shorter cancellation

Put $x=A(w0)$ and $y=B(w0)$. Write $O(r)$ for vanishing below r.
Assume the old tie orders $d,2d$, $m\ge2d$ and the corrected auxiliary
condition $C(w)-A(w)^3+A(w)^5=O(2d+m+1)$. The zero-child formulas give
$y=x^3+O(4d)$ because $x^3=A^3+B^3$ in characteristic three.

For either sign b the new response at $v=w0b$ is $A'=y-bx^2$.
The fifth-power difference costs at least $4d+4(2d)=12d$. Hence

$$
(A')^5=(x^3-bx^2)^5+O(12d)=-b x^{10}-x^{11}+O(12d).
$$

The last equality uses $b^2=1$ and $5=-1$ in the field. Keeping x intact
avoids re-expanding it into A and B. The theorem `corrected_return`
shows that the scalar residue $C(v)-(A')^3=b x^{10}+x^{11}+O(12d)$
therefore implies the new corrected bound through all degrees below 12d.

## Windows and iteration

`win` computes the exclusive precision recurrence from 16.11 using actual
response orders. `win_two` proves $W_{j+2}\ge3W_j$. The theorem
`Windows.step` propagates $W_1\ge8d$ and $W_2\ge12d$ to depth $2d$
after either zero-sign block.

`Seed.step` and `Seed.iterate` propagate a strict seed on the alternating
path. `seed_gap` compares the actual delayed polynomial orders of two
such seeds at any common number of returns. Unlike the earlier trace
theorem, these results require the corrected bound and numeric windows
only at the seed. They remain **conditional** on `GhostBridge`, a
proposition with two fields, not a new axiom.

- `shift` must derive $C(w0)=B(w)^3+O(8d)$ from the windows and tie.
- `residue` must derive the scalar residue displayed above from the
  windows, sign and pre- and post-transition orders.

The numeric window recurrence alone does not prove either comparison
of actual Witt ghosts. The seed instances also remain to be certified.

## Verification

The three modules compiled individually with Lean 4.30.0 and the pinned
Mathlib. To replay from the repository root with Lake, run

```sh
cd lean
lake build WittCarryAtlas.Precision16.Iteration
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Precision16.Iteration
open WittCarryAtlas.Transport
#print axioms fifth_cancel
#print axioms corrected_return
#print axioms win_two
#print axioms Windows.step
#print axioms Seed.step
#print axioms Seed.iterate
#print axioms Seed.trace
#print axioms seed_gap
LEAN
```

For the subsequent shift proof also run

```sh
lake build WittCarryAtlas.Precision16.Shift
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Precision16.Shift
open WittCarryAtlas.Transport
#print axioms win_next
#print axioms window_agreement
#print axioms shift_bound
#print axioms GhostBridge.of_residue
#print axioms seed_correct
LEAN
```

All thirteen axiom checks reported only `propext`, `Classical.choice`
and `Quot.sound`.
