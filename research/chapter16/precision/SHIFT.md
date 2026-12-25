# Deriving the zero shift

Astra Lean · Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`.
[Shift module](../../../lean/WittCarryAtlas/Precision16/Shift.lean) · [Window growth](../../../lean/WittCarryAtlas/Precision16/Growth.lean)

The numerical windows control actual rational ghosts by induction on
appended digits via `rowAgree.shift`. For the first comparison only
$W_1\ge8d$ is needed. There is a small subtlety. Reducing the second
ghost of $w0$ requires a lower bound on the order of $B(w0)$ before
one can use the corrected auxiliary estimate. We avoid assuming it.

1. Each digit cutoff grows by at most three at the next index. Therefore
   $W_1\le3W_0$, giving $W_0\ge q=\lceil 8d/3\rceil$.
2. Up to degree $q-1$, the second ghost of w agrees with the tripled
   zeroth ghost. Its field representative C(w) vanishes there because
   $A^3$ starts at degree $3d$. The zero-child formula gives the same
   lower bound q on the order of B(w0).
3. The second ghost of w0 now reduces to C(w0) below $8d$. It agrees
   with the third ghost of w because the zero digit costs $9d$.
   Window one identifies the latter with the tripled first ghost of w.
   Its representative is $B^3$ since $\lfloor i/3\rfloor<3d$ for
   $i<8d$.

Consequently `GhostBridge.of_residue` needs only the residue field of
the previous bridge. Separately `seed_correct` derives the corrected
seed bound when $m<3d$ and $2d+m<W_0$. Neither result proves the scalar
residue comparison or certifies specific seeds.

Both modules compiled with Lean 4.30.0. All five axiom inspections
returned only `propext`, `Classical.choice` and `Quot.sound`.
Equivalent replay from the repository root

```sh
cd lean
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
