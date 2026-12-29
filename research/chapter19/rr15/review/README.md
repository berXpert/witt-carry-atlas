# RR15 · Independent check of the selector rank

Base `9a4fdc68cf50079063fcb0c783dcc0de724ccb2e`, [forecast](../forecast.md)
`715b4ab`. The [audit](check.py) first runs the
[RR14 verifier](../../rr14/review/check.py) on the [nine rows](../../rr14/rows.txt).
It regroups the fourteen grid sites of each allocation by $(x,D,q)$.
For every pair of sites in the same cell it divides the full
30-coordinate difference by the difference in $u=U_{27}$. In the
ternary field a unit is its own inverse.

All ten differences per allocation give one normalized vector,
with entries $+1$ at $U_{27}$ and $-1$ at $V_{27}$ and zero elsewhere.
The full lines, including the unused third sites of the pairs, lie
in the RR8 grid. The three examples alone cannot establish uniqueness
of this vector across optimal unions.

## Independent dimension argument

Let $a=U_{-729}$, zero on R and equal to $-x$ on G. For each of
the three tests use the four rows obtained by multiplying its grid
weights by $a,ax,aD,aq$. Every coordinate of the grid sites belongs
to the common kernel, since each equation is a global moment of
degree at most three and the multiplier vanishes off G.

In fact these twelve rows have rank exactly seven on **every**
optimal support, given the [RR14 cell structure](../../rr14/grid/README.md).
The six cell indicators and the vector of u values already give
seven independent kernel vectors by zero cell masses and variation
of u. To see the opposite inequality, consider an arbitrary scalar
vector in the kernel.

1. For the A test only the two triples contribute. Since they have
   distinct $(x,D,q)$ labels, the two columns of evaluations of
   $(1,x,D,q)$ are independent. The nonzero constant A weights on
   each triple then force its three scalar values to sum to zero.
   Thus the vector is affine in u within each triple. The pairs are
   automatically affine in u.
2. Modulo the six cell constants there are six slopes. On each
   half the equations for $a,ax$ impose that the sum of the slopes
   times the respective first moment columns vanishes. These columns
   have rank two on that half. One is a nonzero multiple of the C
   vector and a second has nonzero B component. Their sum is zero,
   so the only solutions have one common slope per half.
3. The $aq$ equation for B equates the two slopes because the
   weighted $qu$ sum on each half is one and a has opposite signs.

This proves nullity seven. The [output](expected.txt) checks both
ranks directly for each witness using ternary row reduction.
The argument and calculations here are external to Lean.

From this directory replay with

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```
