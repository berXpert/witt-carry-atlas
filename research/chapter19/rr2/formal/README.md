# RR2 · Three pairs and a cubic obstruction in Lean

Base `dbd662114ccef16004c62f1a8eca14bbc39dd2f0`.
[Lean module](../../../../lean/WittCarryAtlas/RR2.lean) ·
[Sparse update](../../../chapter18/support/README.md)

The namespace `WittCarryAtlas.RR2` uses four sparse pair updates after an
initial unit, encoding 1 by false and 2 by true. Each state records
$x,s,A_1,B_1,A_2,B_2,A_3,B_3,A_4$ in slot order. Missing slots are zero.
$B_4$ is identically zero by the fourth update. For $M=81$ the four
A slots lie at 216,234,240,242 and the B slots at 378,396,402,404.

- `sufficient` checks all 512 inputs with the kernel. On ties, the
  first nonzero sparse graph row occurs at 1134, 1188, 1206 or 1212.
  If the first three vanish, the fourth is nonzero. Thus the first
  three pairs and the signs always determine the depth.
- `conflict_twelve` and `conflict_twentyOne` exclude any decoder of
  two pairs at the respective signs (1,2) and (2,1). The two depths
  1206 and 1212 disagree in a shared fiber for each sector. Together
  these results give the sharp prefix length three at opposite signs.
- `plane_reached` supplies nine explicit histories in sector (1,2),
  one above every point $(i,2-i,j,2-j,0,0,0,0)$.
  On this plane every measured coordinate restricts to one of the
  columns $i,2-i,j,2-j,0$. The extra column 1 permits lower degrees.
  The inductive predicate `Cubic` includes products of three columns
  and their linear combinations. `total_zero` proves that every such
  function has zero sum on the plane. The 1188 and 1206 indicators
  have sums 2 and 1 respectively, so `no_cubic` excludes both.
  This lower bound persists even with all four pairs. The plane comes
  from the RR2 degree review.

These are results about the stated sparse recurrence and graph row
expressions. No identification with Witt jets, suffix transfer,
minimal polynomial upper bound or general Riemann–Roch statement
is formalized here.

Replay from the repository root with the pinned Lean and Std.

```sh
(cd lean && lean WittCarryAtlas/RR2.lean)
```
