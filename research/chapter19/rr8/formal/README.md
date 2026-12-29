# RR8 · Two signed tests on the 36 deep observations

Base `ecfaf9316319dca86c21c05302c0503b7379ed51`.
[Lean module](../../../../lean/WittCarryAtlas/RR8.lean) ·
[RR7 restriction](../../rr7/linear.md#a-four-dimensional-restriction)

The signs x,s are **variables** here. Take both nonzero, with
$u=U_{6588}$ and $v=V_{10962}$ free over the ternary field. Put
$d=xv-su$. The 32832 indicator M is one when d is nonzero, and the
32856 indicator N is its complement. The observed trit L equals d
when nonzero and $-xs$ otherwise.

In namespace `WittCarryAtlas.RR8`, `annihilate` proves that the following
two linear functionals kill every combination of monomials of total
degree at most three. The two signs are encoded by Booleans but each
power in `mon` uses the actual field value 1 or 2.

| Test | Sum and support | M | N | L |
|---|---|---:|---:|---:|
| `box` | $\sum xsuv F(x,s,u,v)$ on the 16 points with all four entries nonzero | 1 | 2 | 0 |
| `slice` | $\sum xs F(x,s,u,0)$ on the 12 points with v zero | 0 | 0 | 2 |

Theorem `values` gives these six entries. Theorem `obstruction` shows
that $aM+bN+cL$ can be cubic only for $a=b$ and $c=0$, when it is
constant. In particular `no_cubic` rules out degree three for each
of the three targets separately. Theorem `quartics` verifies matching
expressions on this restriction. With $z=xs$,
$$
 M=u^2+v^2+zuv,\qquad N=1-M,\qquad
 L=d-z+z(u^2+v^2)+uv.
$$

On the full joint image this proves lower bounds given the RR7 facts
that all 36 points occur, the other coordinates restrict linearly,
and the target has the stated values. The arithmetic realization,
restriction of ambient polynomials, and any upper formulas outside
these points are external to the Lean result. Supplying signs changes
the problem because both tests mix sign sectors.

Replay from the root with the pinned Lean toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR8.lean)
```
