# RR10 · Fourth moments of ternary tensor tests

Base `bcc2a0f4511c98621c4102c06802307d76927ce8`.
[Lean module](../../../../lean/WittCarryAtlas/RR10.lean) ·
[Grid geometry](../../rr9/README.md)

In namespace `WittCarryAtlas.RR10`, a difference axis evaluates at b
minus the value at a, for any distinct endpoints a,b. Its order is
one and its first moment is $b-a$. A full axis sums over 0,1,2.
Its order is two and its second moment is 2. Hold every other
coordinate fixed.

Theorem `triangular` kills every monomial of total degree at most
the sum of the axis orders, except when the exponent list equals
the order list. Theorem `diagonal` proves that the exceptional
monomial survives. Together with linearity this gives `kill_cubics`
at order four. Two specializations return exact fourth moments.

| Test | Support | Only surviving multi-index through degree four | Moment |
|---|---:|---|---|
| `four_differences` | 16 | (1,1,1,1) | Product of the four endpoint differences |
| `two_differences_sum` | 12 | (1,1,2) | Twice the product of the two differences |

In the grid construction use endpoints $(2,1)$ for x and $\Delta$
and $(0,1)$ for first differences in the free ternary coordinates.
The order-two axes use all three values. The local weighted tests
with weight $ey$ on $(e,y,t)$ are also of the second kind, with
endpoints $(2,1)$ on each of e and y and a full sum on t. A zero y
has zero weight.

Theorem `grid_counts` counts reduced exponent lists by subtracting
0, 1 or 2 at each of eight ternary coordinates. There are 112 lists
of degree three and 36 of degree two. Differencing $\Delta$ at each
fixed x uses 224 tests. Differencing x at one fixed $\Delta$ adds 112,
and differencing both adds 36, for 372 tests in all.

These counts concern the proposed index sets. Their realization on
actual jets, independence modulo plane sums and the rank of the total
comparison remain outside Lean.

Replay from the root with the pinned Lean toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR10.lean)
```
