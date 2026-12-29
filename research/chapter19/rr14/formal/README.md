# RR14 · Recovering column multiplicities in Lean

Base `c4539d6c32496af15fc23b728f7596782e4f4574`, [forecast](../forecast.md)
`e18f4ab`. The [Lean module](../../../../lean/WittCarryAtlas/RR14.lean)
uses Std and the same thirteen normalized directions as
[RR13](../../rr13/formal/README.md). Run from the repository root.

```sh
(cd lean && lean WittCarryAtlas/RR14.lean)
```

Choose tests in the coordinate order 100, 010, 001. Place the three
weights of each occupied site in a nonzero column $v$. For a given
piece of the image, let $n$ be its number of occupied sites, $s_d$
the support on that piece of combination $d$, and $m_t$ the count of
columns equal to $t$ or $-t$. Repeated columns count separately.

In namespace `WittCarryAtlas.RR14`, theorem `four` counts the four
normalized directions perpendicular to each nonzero $t$. Theorem
`column` shows that a column contributes zero on this line if it
represents $t$, and three otherwise. Both proofs exhaust ternary
coordinates with kernel reduction. Theorems `line_sum`, `line_support`
and `inversion` give the resulting identities for arbitrary finite
lists of nonzero columns.

$$
\sum_{d\perp t}s_d = 3(n-m_t),\qquad
m_t = n - \frac{1}{3}\sum_{d\perp t}s_d.
$$

For the 14 grid sites in an optimal union, `grid_filter` proves that
each line sum is divisible by three and at most 42. This justifies
the [RR13 incidence filter](../../rr13/bounds/README.md) conditional
on the grid size. The optimal split, enumeration of allocations,
arithmetic exclusions and witness checks remain external to Lean.
