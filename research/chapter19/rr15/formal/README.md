# RR15 · The vector steps in Lean

Base `9a4fdc68cf50079063fcb0c783dcc0de724ccb2e`, [forecast](../forecast.md)
`715b4ab`. The [Lean module](../../../../lean/WittCarryAtlas/RR15.lean)
uses Std. Replay from the root with the pinned Lean toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR15.lean)
```

In namespace `WittCarryAtlas.RR15`, a point is a function from any
coordinate type to the ternary field. For the RR8 image take 30
coordinates and distinguish $u=U_{27}$. The
[RR14 cell theorem](../../rr14/grid/README.md) supplies the setup.

* `separate` isolates two vector sums when their weighted sum
  and a second sum tagged by distinct scalars vanish. For the A test,
  take the two sums of points on the triples. The factors are the
  constant nonzero A weights times the grid selector $U_{-729}$.
  Choose a distinguishing tag among $x,D,q$.
* `triple_line` proves that three points $p_t$ with $u=t$ and
  zero vector sum satisfy $p_t=p_0+t v$ with $v_u=1$.
* `half_slopes` takes the B and C moment components of the three cells
  in one half to be $(0,j),(b,k),(-b,-j-k)$, with $j,b$ nonzero.
  If the sums of slopes weighted by each component vanish, all
  three vector slopes agree.
* `across_halves` equates the two common slopes when their signed
  difference vanishes. This is the B component after using the
  $qu$ moment of one in each half.
* `fixed_direction` proves $v=d$ from $v+v+d=0$ componentwise.
  In the B test the grid halves each contribute $v$ to the $q p$
  moment and the residual contribution is $d=e_{U_{27}}-e_{V_{27}}$.
  The residual quadratic identity is supplied by the research proof.

These conditional identities hold for arbitrary coordinate types.
Deriving the hypotheses from the arithmetic image, placing the pairs
on lines and auditing the examples remain external to Lean.
