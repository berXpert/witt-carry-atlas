# 16.47 · What does one answer cost?

The question changes when the output changes. We compare tasks on the
**same** zero-free ternary words of odd length n at least three. Each
site i at position i carries one sign, in Atlas order. The output at
n+1 is a single basis vector indexed by the requested answer, except
that the full-response task outputs the polynomial coefficient vector.
Everything is over the ternary field. We use the [exact pairwise
wire model](../geometry.md) with linear maps at sites. A dimension-D
wire of length L costs L times log base two of D. These units measure
geometry and dimension, independent of a probability distribution.
They do not measure elapsed time, physical energy or machine memory.

## Why the cost on a line is exact

Write $r_j$ for the rank at the cut after digit j, with suffix and
output grouped together. Then

$$
C=\sum_{j=1}^n \log_2 r_j.
$$

Every wire contributes its log dimension once per unit interval it
crosses. Across a cut the product of crossing dimensions bounds rank
from above, even with nonadjacent wires. Integrating the same inequality
over parallel cuts also handles extra sites away from the line.
Conversely, factor the first unfolding into a full-column-rank matrix
and a remainder. Combine the remainder's left index with the next
digit and factor again. The previous left factors are injective, so the
rank at each step is exactly the original cut rank. These factors form
a tensor train on neighboring sites. Its bond dimensions attain the
lower bounds simultaneously. The argument works over the given field
by ordinary rank factorization. For unequally spaced collinear sites,
weight each summand by its interval length.

## Three formulas for every odd length

* **Full response.** Assuming [independence](../independence/README.md),
  restrict the full tensor to the two nonzero digits at each site.
  Any fixed suffix leaves independent prefix rows, so $r_j=2^j$
  and $C=n(n+1)/2$. On all ternary words this cost is multiplied
  by $\log_2 3$. The table below keeps the binary choice of digits.
* **Delayed sign, including none.** The [Lean rule](../sign/README.md)
  reduces the answer to the first sign minus the even-position signs.
  Prefix rows depend only on this partial residue. One active digit
  gives two residues and two or more give all three. Fixing a suffix
  separates them into distinct output basis vectors, so ranks are
  $2,3,\ldots,3$ and $C=1+(n-1)\log_2 3$.
* **Tie alone.** The output reports whether the residue is nonzero.
  With an active sign left in the suffix, choose two suffixes with
  different contributions. Each singles out one residue giving zero.
  In a linear dependence these two rows must have zero weight, and
  summing both output coordinates forces the third weight to vanish.
  This also proves independence for any subset of those rows. With
  no active suffix digit, just two output rows remain. Thus ranks
  are 2 at positions 1, n−1 and n, and 3 elsewhere.
  $C=3+(n-3)\log_2 3$.

## A finite comparison with reversal failure

A failure means that the signed child orders disagree after reversing
the mirror pair. The [necessary condition](../sign/README.md) rules out
all even lengths. First failure also excludes a failure at any earlier
prefix. [Replay](cuts.py) enumerates **both orientations** of every
zero-free word from the complete census, not only the 122 branch.
Rows have one unit entry per suffix. Sparse elimination gives the
[integer ranks](results.txt). Displayed costs are rounded.

| n | Tie | Sign | Failure here | First failure here | Full response |
|---:|---:|---:|---:|---:|---:|
| 3 | 3.00 | 4.17 | 0 | 0 | 6 |
| 5 | 6.17 | 7.34 | 0 | 0 | 15 |
| 7 | 9.34 | 10.51 | 9.92 | 9.92 | 28 |
| 9 | 12.51 | 13.68 | 16.53 | 16.53 | 45 |
| 11 | 15.68 | 16.85 | 23.16 | 22.87 | 66 |
| 13 | 18.85 | 20.02 | 30.08 | 29.50 | 91 |

At length 13 the two yes/no outputs tie and failure have final rank
two. After digit seven their ranks are three and eleven. The difference
is in what the remaining digits can still distinguish. A two-valued
answer can carry a higher cost than a three-valued one. At length
seven the ordering reverses. No asymptotic law for the failure ranks
follows from these data.

An arbitrary fixed-length encoding of the original word as a distinct
basis vector per word has exactly the full-response ranks. A list of
numeric probes that identifies one word by nonlinear decoding can
have very different ranks. We can test this directly.

## The Chapter 15 bridge on all ternary inputs

Switch back to all three digits. Use [Chapter 15](../../chapter15/README.md)
with coordinate m = n+1. The n numeric entries at degrees
$3^m-3^i-2(m-i)$, $1\le i\le n$, give a bijection onto the n-tuples
over the ternary field. By the first-difference theorem each reading is

$$
f_i(w)=(-1)^{m-i}w_i+g_i(w_1,\ldots,w_{i-1}).
$$

Hold every preceding digit fixed. Later digits cannot change this
coefficient, and changing digit i changes it by exactly the stated
multiple. At the output cut the numeric vector has rank n since every
vector occurs. A one-hot output identifying the very same word has
rank $3^n$. Replacing a numeric vector by its basis label requires
nonlinear decoding in this model.

For $1\le j<n$ the columns of the unfolding are functions of the prefix.
The first j readings contribute at most j columns. For later readings
we need at most one common constant column for all suffix digits, plus
at most $3^{i-j-1}$ choices for the restriction of $g_i$ at each i.
Thus
$$
r_j\le\min\left(3^j,\ j+1+\frac{3^{n-j}-1}{2}\right).
$$

**Conjecture.** Every intervening cut attains this bound. A direct
[coefficient calculation](probes.py) using the original pilot generator
attains it on all 15 interior cuts through six digits. The last cut is
listed separately in the final position of each rank vector.
[Exact ranks and rounded costs](probes.txt)

| Digits | Distinct words | Numeric ranks in order | Numeric cost | Full cost |
|---:|---:|---|---:|---:|
| 1 | 3 | 1 | 0 | 1.58 |
| 2 | 9 | 3, 2 | 2.58 | 4.75 |
| 3 | 27 | 3, 4, 3 | 5.17 | 9.51 |
| 4 | 81 | 3, 7, 5, 4 | 8.71 | 15.85 |
| 5 | 243 | 3, 9, 8, 6, 5 | 12.66 | 23.77 |
| 6 | 729 | 3, 9, 17, 9, 7, 6 | 17.40 | 33.28 |

The one-digit scalar illustrates a limitation. It can be realized
by a local scale factor on a dimension-one wire. Its cost is zero
even though its value distinguishes three inputs. An operational
communication problem would need its own definition of access,
encoding and decoding.
