# Lean · First failure at an odd horizon

Astra Lean · Base `ee735141dfa70ceaed268503de61fa23048390ff`.
[Horizon argument](../horizon/README.md) · [Lean modules](../../../lean/WittCarryAtlas/First16/)

**Conditional theorem.** The formalization proves that the local order
predictions suffice for first failure at exactly distance $2k+1$. It
uses actual Witt responses and digitwise negation. The local order
predictions still need a formal proof from the [amplification
hypotheses](../amplify/README.md), as do the numerical seed certificates.

## Exact skipped-child identity

For a ternary sign c and any word z, set $X=A(z)$, $Y=B(z)$ and
$E=A(z,c,-c)$. Commas denote appending digits. The theorem
`skipped_identity` gives the following polynomial identity directly
from the unit formulas, without approximation.

$$
A(z,-c,-c)=X^2Y+E+c(X^4-X^8+X^2Y^2).
$$

Assume $r>0$, X and Y have orders $2r,3r$, and E has order $m>7r$.
Only the first term contributes at $7r$. The resulting orders are

| Vertex | Child c | Child −c | B |
|---|---:|---:|---:|
| z | 3r | 3r | 3r |
| z,−c | 6r | 7r | 6r |
| z,c | 6r | m | 6r |

These are precisely the `Local` inputs and their consequences. The
second row shows why the skipped vertex cannot be an earlier failure
when its mirror satisfies the corresponding local inputs. No scalar
precision bound on the auxiliary coordinate is needed for this step.

## From local inputs to first occurrence

Write $z_0=z$, $c_0=c$ and let $z_{i+1}=(z_i,-c_i,c_i)$ with
$c_{i+1}=-c_i$. The predicate `Clean` requires exact reversal of child
orders at every prefix, including the word itself. The definition
`FirstFailure` requires a failure at the target and reversal at every
proper prefix. In `first_at`, assume a clean starting word and paired
local inputs at every stage through k, with common depth parameter on
each pair. Only the terminal pair must have unequal delays. Induction
checks both intermediate vertices on each skipped block.

The specialization `first_from_recurrence` takes distinct initial
delays and the local inputs at $r_i=3^ir$ with both delays evolving by
$u\mapsto\min(3u,16r_i+u)$. This map is strictly increasing for all
natural u, including across its breakpoint. Lean therefore derives
terminal inequality, the first-failure property, the distance and
the stated endpoint orders. These results apply to paths satisfying the
local hypotheses, without asserting that any particular seed does so.

## Verification

Both modules compiled individually using Lean 4.30.0 and the pinned
Mathlib. The nine axiom inspections reported only subsets of
`propext`, `Classical.choice` and `Quot.sound`. Equivalent replay

```sh
cd lean
lake build WittCarryAtlas.First16.Horizon
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.First16.Horizon
open WittCarryAtlas.First16
#print axioms skipped_identity
#print axioms Local.skipped
#print axioms Local.keep
#print axioms Local.exit
#print axioms safe_skip
#print axioms first_at
#print axioms horizon_length
#print axioms amp_ne
#print axioms first_from_recurrence
LEAN
```
