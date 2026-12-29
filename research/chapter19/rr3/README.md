# RR3 · Which cubic tests survive at eleven units?

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Ghost census](ghost/README.md) ·
[Plane certificates](planes/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `7c77d64668957e34cb14fd35b8c52bb15cfc1310`. Forecast `c4504ec`
preceded enumeration. We work over the ternary field in word coordinates
with signs supplied. The two predictions have different outcomes.

* **Three pairs are necessary and sufficient** to determine contact
  depth in each sign sector. The last two depths need only a comparison
  after the first three graph coefficients vanish.
* **Contained plane sums miss cubic constraints.** On the equal-sign
  full image they find eight out of eleven. However, three of those
  eight tests already suffice for any function of depth alone.

## 1. What was measured

The [integer ghosts](ghost/rows.txt) checked all 2,048 words on eleven
units without zeros. All 1,344 ties had a raw graph head below 3645.
No cutoff was reached. The [census](ghost/README.md) uses parents through
1457 and H below 3888. The conversion $J/d=(h-1458)/91854$ uses the
[Paper III transfer](../../chapter18/papers/III.md#2-transfer-to-the-final-word)
at the prescribed entrance. We did not expand the final words.

| Depth h | Ties | Transferred J/d |
|---|---:|---:|
| 3402 | 940 | 4/189 |
| 3564 | 264 | 13/567 |
| 3618 | 90 | 40/1701 |
| 3636 | 42 | 121/5103 |
| 3642 | 8 | 52/2187 |

Fix $x=A_{486}$ and $s=B_{972}$. Read k pairs in this order
$$
(A_{648},B_{1134}), (A_{702},B_{1188}), (A_{720},B_{1206}),
(A_{726},B_{1212}), (A_{728},B_{1214}).
$$
If the first three graph rows vanish, depth is 3642 when
$B_{1188}=A_{720}$ and 3636 otherwise. In fact the deepest six-trit
prefix is exactly $(0,-x,x,0,0,x)$. The [Lean module](formal/README.md)
proves this in the sparse model and gives both a decoder and a two-pair
conflict for every sign choice. For example, at (1,2), `21211111122`
and `21222111111` both report `0210`, at depths 3642 and 3636.

## 2. How much degree is needed?

Each row holds for each representative of its sign type. A dash means
that even a function of unrestricted degree would disagree with at least
one word. Each number is the minimum total degree for that particular
indicator on reachable points. Rejection outside the image is excluded.

| Signs | k | Points | 3402 | 3564 | 3618 | 3636 | 3642 |
|---|---:|---:|---:|---:|---:|---:|---:|
| equal | 1 | 9 | 2 | — | — | — | — |
| equal | 2 | 67 | 2 | 4 | — | — | — |
| equal | 3 | 116 | 2 | 4 | 4 | 4 | 4 |
| equal | 4 | 121 | 2 | 4 | 4 | 4 | 4 |
| equal | 5 | 121 | 2 | 4 | 4 | 4 | 4 |
| opposite | 1 | 9 | 2 | — | — | — | — |
| opposite | 2 | 69 | 2 | 4 | 6 | — | — |
| opposite | 3 | 88 | 2 | 4 | 4 | 4 | 4 |
| opposite | 4 | 90 | 2 | 3 | 3 | 3 | 3 |
| opposite | 5 | 90 | 2 | 3 | 3 | 3 | 3 |

At opposite signs the fourth pair reduces the cost of the four deeper
indicators even though three pairs already decide contact. The fifth
pair separates no new points at either sign type. On the fourth image
its A coordinate costs degree three and its B coordinate is zero.

[Certificates](expected.txt) are grouped by x, s, k. Ranks start at
degree zero and include the first repeat. Each indicator line gives the
first conflicting words or an interpolant P and a weight w in sorted
distinct point order. Letters a through j label the ten coordinates
above, juxtaposition denotes multiplication. The weight kills every
lower-degree monomial and pairs to one with the target. The final i,j
lines test the two added slots at the bijective projection.

## 3. Arbitrary readings versus functions of depth

The [plane study](planes/README.md) enumerates all contained planes and
compares their span with the cubic annihilator at all 20 cuts. At equal
signs and k = 4 or 5 a complete test consists of eight plane sums and
three further differences of plane sums. The two planes in each difference
agree along an incomplete line, so their contributions there cancel.
At k = 3 these tests still miss 27 constraints at equal signs and ten at
opposite signs. Explicit functions passing the tests but failing cubic
interpolation are recorded in the [plane replay](planes/expected.txt).

**Depth-only criterion.** For k at least three, let a function assign
one trit to each of the five depths. At equal signs, and also at
opposite signs with k = 3, it has a cubic representative exactly when
its four values after 3402 are all equal. At opposite signs with k = 4
or 5 every function on the image is cubic.

For sufficiency the square of the first graph row is the 3402 indicator,
so a constant plus a multiple of that square works. For necessity at
equal signs, use the three affine planes in [three_planes](readings.py).
Each contains six points of depth 3402, two of depth 3564 and one of a
specified deeper depth h. Each of 3618, 3636, 3642 occurs as that h.
The sum of any cubic on a plane vanishes. The three equations reduce
to $f(h)=f(3564)$. Thus contained planes suffice on depth functions even
where they fail for general functions.

For an independent rank test take the five indicator columns modulo
the cubic columns. Their sum and the first column vanish in the quotient.
The three columns for 3564, 3618 and 3636 have rank three in exactly
the claimed constrained cases, including opposite signs at k = 3 where
there are **no** contained planes. The kernel on depth functions is
therefore exactly the two-dimensional space described above.
The `quotient` lines in the certificates give these ranks.

## 4. Propagating moments to the first plateau

[The recurrence](moments.py) uses the [RR2 affine maps](../rr2/README.md)
on each leading B sector, truncated to the requested prefix with zero
padding. For a fixed degree d, keep actual representative points whose
evaluation rows form a basis through d. Start at the zero tail with
leading coefficient $-x$. Push only these representatives through the
four unit pairs, group by destination sign including zero, and select
a row basis again. Every outgoing reading pulls back to degree at most
d. A row relation therefore persists through each fixed pair. Induction
proves that the retained span is exact, without listing word histories.

To select rows, build the column space starting with 1. Multiply the
new independent columns at each degree by the coordinates. Products
of older columns were already spanned. Pivot point indices give
independent rows. The implementation packs the positive and negative
entries into separate bit sets. Every larger degree starts again from
the seed because a discarded relation need not persist at higher degree.

Stop separately at each prefix and sign when two successive dimensions
agree. Closure under the coordinates then implies saturation, as in RR2.
The rows now recover all distinct points. The slowest cuts, k = 2, first
saturate at degree six, confirmed at seven. A fixed degree-five cap
would have missed both. [Direct evaluation](readings.py) compares point
sets and ranks with the ghosts, using a separate matrix reduction on
reduced monomials. Conflicts are checked on histories before fitting.

## Replay

From the root run `bash research/chapter19/rr3/replay.sh` with Python 3.10+,
NumPy, C++17, GMP, pkg-config and the pinned Lean toolchain.
For ranks alone run `python3 -B research/chapter19/rr3/moments.py --predict`.
Only the finite sparse decoder claims listed in the formal note are
Lean theorems. The degree and plane conclusions are finite research checks.
