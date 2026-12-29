# RR19 · The transverse moment equations in Lean

Base `f69072a01e0c63f456b38b73c0b427cb41968729`,
[forecast](../forecast.md) `2efac6c`. The [Lean module](../../../../lean/WittCarryAtlas/RR19.lean)
uses Std. Replay from the root with the pinned Lean toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR19.lean)
```

The [RR14 cell argument](../../rr14/grid/README.md) gives three occupied
cells in each sign half. In namespace `WittCarryAtlas.RR19`, a `Half`
records the B,C components of the first moments in the order
$(0,j),(b,k),(-b,-j-k)$, with $j,b$ nonzero. For q values $r,s$
on the last two cells we assume $rb-sb=1$, the B component of the
half's $qu$ moment.

For any vector values $v_i$ on the three cells of a half, let $B,C$
denote the sums of the $v_i$ weighted by their corresponding first
moment components. Let $Q$ denote the sum using the B component
multiplied by q. The values may represent transverse coordinates
after subtracting a particular solution.

* `separate` shows that vanishing sum and difference force both
  terms to vanish.
* `half` shows that $B=C=0$ within a half forces all three values
  to equal $Q$.
* `compatible` proves that the five equations
  $B_++B_-=B_+-B_-=C_++C_-=C_+-C_-=Q_++Q_-=0$
  hold exactly when the positive half has a common value t and the
  negative half has common value $-t$. The reverse implication
  applies to every t.

For a vector indexed by six coordinates this leaves six ternary
parameters in these equations. The arithmetic derivation of the
hypotheses, the remaining moment conditions and the construction
of full supports remain external to Lean.
