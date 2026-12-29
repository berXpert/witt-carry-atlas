# RR13 · Three independent tests on 37 observations

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Witnesses](rows.txt) ·
[Separate bounds](bounds/README.md) · [Review](review/README.md) · [Lean](formal/README.md)

**The exact minimum joint support is 37 sites. Every optimum uses
23 residual points and 14 grid points.** The exhibited basis also
attains the individual minima 15, 20 and 24. Sharing observations
saves 22 site visits relative to counting each row separately.

Base `a433a1efb1637fab52a91579076d24e4f9c9cc73`. The
[forecast](forecast.md) at `99c3a2b` predicted the sharp split.

## The optimization problem

Use the [RR8 image](../rr8/image/README.md) of the 56 silent histories.
A test is a ternary weight annihilating all polynomials of degree at
most three. The [RR11 quotient](../rr11/README.md) removes plane sums
and twelve-point tests. Its coordinates A, B, C pair weights with
$U_9u^2,U_9u,U_0u$ on the residual set R, with $u=U_{27}$. The three
readings vanish on the grid G by definition.

Minimize the size of the union of supports of three tests whose
coordinate triples are independent. An invertible row operation
preserves whether all three weights vanish at each site. We may thus
take the coordinates to be 100, 010 and 001. The objective concerns
the remaining three dimensions after the short tests. It excludes the
cost of verifying the short tests themselves.

## Why 36 cannot suffice

At each used site the three weights form a nonzero column. Its dot
product with the coefficients of a linear combination vanishes on
a two-dimensional plane. Of the 26 nonzero coefficient triples,
eight lie in that plane. Pairing opposite triples leaves exactly
nine of thirteen projective directions using the site.

Let N be the union size and let $s_d$ be the support of the combination
in direction d. The [RR12 minima](../rr12/README.md) apply to these
combinations even if no basis row is individually optimal. Therefore

$$
9N=\sum_d s_d\ge 15+3\cdot20+3\cdot24+6\cdot30=327.
$$

A union of 36 allows only 324 incidences. The [separate argument](bounds/README.md)
applies the same identity on R and G. It proves lower bounds of 207
residual and 120 grid incidences, forcing at least 23 and 14 sites.

## A construction meeting both bounds

Let $T_i$ denote the one-based [RR12 rows](../rr12/rows.txt).
The [three rows](rows.txt) here use the same key and weight format.

| Coordinates | Test | R | G | Total |
|---|---|---:|---:|---:|
| 100 | $T_5$ | 9 | 6 | 15 |
| 010 | $T_3-T_1$ | 12 | 8 | 20 |
| 001 | $T_1$ | 16 | 8 | 24 |

Rows 3 and 1 have coordinates 011 and 001. Subtraction cancels their
common equal-sign residual pairs and aligns the remaining differences
with the lines of row 5. Of the 37 sites, 21 occur once, ten twice
and six in all three rows. Thus $21+20+18=59$ counts the separate
uses. The [comparison](expected.txt) examines all 286 unordered triples
of published rows. Of 234 independent triples, 27 attain 37 and all
27 have the same union. This uniqueness statement is confined to that
list. The first minimizing triple already attains the universal bound,
so no further search was necessary.

## What equality forces

On any optimal union the space of all supported tests maps
**isomorphically** to the quotient. Indeed it maps onto it. If a
nonzero supported test mapped to zero, choose a site where its weight
is nonzero. Subtract suitable multiples from each basis test to clear
that site while retaining all three coordinates. This would give a
smaller union. In particular cubic evaluation on the 37 sites has
rank 34, also [checked directly](rank.py) for the example.

Every optimum has $9\cdot37-327=6$ excess incidences, all on G.
The [projective line count](bounds/README.md) forces at least three
directions to exceed their individual minima. The example realizes
that minimum too. Direction 012 costs 28 instead of 24, and 112 and
121 each cost 31 instead of 30. The other ten combinations attain
their RR12 costs. Which other allocations occur remains open.

## Verification

Run `bash research/chapter19/rr13/replay.sh` from the repository root.
The [independent audit](review/README.md) forms all thirteen combinations
and checks membership, pairings and 70,928 vanishing moments.
[Lean](formal/README.md) proves the nine-incidence identity and
the 37-site bound conditional on the RR12 minima. The arithmetic
input, separate bounds, rank check and construction remain external.
