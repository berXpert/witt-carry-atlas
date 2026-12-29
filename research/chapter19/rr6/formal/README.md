# RR6 · Kernel of the plane tests

Base `7c54849437631ae937d08a05cfa9f68826ae0ff6`.
[Lean module](../../../../lean/WittCarryAtlas/RR6.lean) ·
[Plane rows](../planes.txt) · [Enumeration](../planes.py)

**The only free values are the one at depth 30618 and the common
value on all later classes.** The same conclusion holds under any
surjective merging of classes that keeps the initial class separate.

The module uses the two full-cut class orders from the enumeration,
numbered from 0. Write M for the mixed class {32805, 32832, 32856}.

| Sign | Classes in order | Edges in row order |
|---|---|---|
| Equal | 30618, 32076, 32562, 32724, 32778, 32796, M, 32808, 32814 | 34, 27, 26, 24, 18, 17, 15 |
| Opposite | 30618, 32076, 32562, 32724, 32778, M | 23, 15, 14, 13 |

In namespace `WittCarryAtlas.RR6`, `edge` reads each edge ij as
$2f(i)+f(j)=0$ over the ternary field, equivalently $f(i)=f(j)$.
Theorems `equal_kernel` and `opposite_kernel` propagate equality along
these trees and prove the converse. Theorem `projected` pulls a target
back through a class merger. This retains multiplicities in projected
plane sums, even when several points have the same projection.

Theorem `total_zero` checks that every linear combination of bivariate
monomials of total degree at most three sums to zero on the ternary
plane. Theorem `interpolate` verifies $q+(p-q)z^2$ gives p for
nonzero z and q otherwise. Applying this to the first graph coefficient
realizes the two free values in degree at most two.

Lean takes the class orders and rows as input. Plane membership, the
row counts, the projection maps at each prefix, restriction of ambient
cubics to bivariate cubics by affine substitution, and identification
of the first graph coefficient are external to these proofs. The
kernel comparison applies to readable functions of depth.

Replay from the repository root with the pinned toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR6.lean)
```
