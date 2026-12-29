# RR10 · Completing the plane tests

[Chapter 19](../README.md) · [Forecast](forecast.md) · [All 415 tests](rows.txt) ·
[Local tests](local/README.md) · [Construction](construct.py) ·
[Independent verification](review/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `bcc2a0f4511c98621c4102c06802307d76927ce8`. The [forecast and
budget](forecast.md) `f1bd212f` preceded construction.

**A reading on the RR8 image is a polynomial of total degree at most
three exactly when it passes every contained plane sum and the 415
tests below.** The 415 rows are independent modulo plane sums. Each
uses at most 24 actual observations. This criterion concerns arbitrary
values on the 26,376 distinct jets of the 56 silent histories.

## Using the tests

In [rows.txt](rows.txt), line number is test number, starting at one.
Each token is a 30-trit jet followed by its weight 1 or 2 after a
colon, in the [RR8 order](../rr8/image/README.md). Multiply each
prescribed value by its weight and sum modulo three. A nonzero sum
rules out a cubic. Zero sums on these 415 rows alone still leave
the plane conditions to check.

The [reading checker](test_reading.py) takes one trit per distinct
jet in [RR8 table order](../rr8/image/rows.txt), separated by
whitespace. Run from the repository root with Python 3.

~~~sh
python3 -B research/chapter19/rr10/test_reading.py values.txt
~~~

It exits with status 0 for a cubic, 1 for a failed condition and 2
for malformed trit data. On the four large blocks it interpolates
successively in each ternary variable and checks total degree.
By [RR9](../rr9/planes.md) this is equivalent to testing all planes
there. On the six small blocks it checks the 20 distinct planes
directly. It also evaluates all 415 rows. With no file it runs
[controls and the six RR8 targets](reading.txt).

## A basis in three stages

| Rows | Construction | Number | Points per test |
|---|---|---:|---|
| 1–10 | Local differences of moments | 10 | 12 |
| 11–234 | Compare the two large spaces at each fixed x | 224 | 12 or 16 |
| 235–382 | Compare signs on the large grid | 148 | 12 or 16 |
| 383–407 | Compare sectors on residual points alone | 25 | 12 or 16 |
| 408–415 | Compare residual values with grid values | 8 | 12, 15 or 24 |

After plane sums, the dimension of the permitted readings drops from
742 to 732 with the first ten tests, to 508 with the next 224, and
to 327 with the final 181. These are exactly the dimensions for one
cubic per block, one per sign sector, and one on the entire image.
The [independent calculation](review/README.md) verifies all ranks,
membership and cancellation against a basis of 327 monomials. It
uses 157 Newton nodes in reverse coordinate order on each large
block plus all 132 residual points. No plane list on a large block
is needed.

### Local moments

The [local construction](local/README.md) finds two parallel planes
with coordinates $(e,y,t)$, $e=\pm1$, in each small block. Sum
with weights $et$ or $ey$. For $et$, for instance, a contributing
monomial must have positive degrees in e and t and degree at least
two in y. All cubics vanish. The accompanying quartics separate
these rows even modulo the contained plane sums.

### The 372 grid tests

Use the [RR9 grid](../rr9/README.md) with unit coordinates
$x,\Delta$ and eight free ternary coordinates z. For a reduced
multi-index a in z, apply the following product of functionals,
one for each coordinate.

| Exponent | Functional | Order |
|---|---|---:|
| 0 | Evaluate at 0 | 0 |
| 1 | Value at 1 minus value at 0 | 1 |
| 2 | Sum at 0, 1, 2 | 2 |

Denote this product by $T_a$. On a unit axis use D, value at 1
minus value at 2. A tensor test of order four kills all cubics.
Every axis must reach its assigned order to survive. [Lean](formal/README.md)
verifies cancellation and the nonzero diagonal moments.

1. For each fixed x take $D_\Delta T_a$ for all 112 indices of
   degree three. This equates the top cubic coefficients in the
   two blocks. It gives 224 tests.
2. At $\Delta=1$ take $D_x T_a$ for those same indices. This
   equates the common cubic coefficients across signs, adding 112.
3. Take $D_x D_\Delta T_a$ on the 36 degree-two indices. The cubic
   coefficients already agree, so this forces the quadratic
   coefficients to be affine functions of the two units.

These conditions suffice on the grid. In a piecewise cubic, coefficients
of z-degree at most one may depend arbitrarily on the two units,
since every such dependence has degree at most two. The grid dimension
therefore falls from $4\cdot157$ to 256. The 372 tests realize this
difference. Equivalently they complete the within-block plane rows to
the weighted grid dual $x\Delta C_{14}(G)$ from RR9.

### The 33 remaining comparisons

Let G denote the grid and R the residual set. On R the sum of the
six separate cubic dimensions is 104, whereas one cubic on R has
dimension 79. We need 25 rows. The first two are the [RR8 box and
slice](../rr8/planes.md). For the other 23, group complete residual
lines by direction. The sum of a cubic on such a line is affine in
the base point modulo the direction, since summation in the line
parameter kills terms below order two. Take the difference of two
pairs of parallel line sums with equal sums of base points modulo
that direction. Retain independent rows modulo the six local cubic
annihilators. This fills the 25 dimensions.

The last eight arise because $79-71=8$. A polynomial on R that must
vanish on G has only 71 independent cubic readings. Let K be this
space and E the [RR9 extension](../rr9/README.md#3-complementary-degrees-and-an-explicit-dual).
For a residual weight $\mu$ annihilating K, use
$$
 (-E^\top\mu,\mu).
$$
In coordinates, each residual site supplies a grid point at the same
$(x,\Delta,z)$ if $\Delta\ne0$. At zero, interpolation uses the
negative sum of the two unit choices. The generator computes K from
the linear grid equations times quadratics and $\Delta^2-1$ times
affine functions. It checks all eight weights against K and their
independence modulo the preceding residual constraints.

* Rows 408–412 start with two parallel residual lines, trying sums
  and differences. Retain independent lifts of support 12.
* Row 413 starts with three parallel lines at $(x,s)=(1,2)$.
  In the [offset convention](../rr8/image/README.md) take $U_{18}=0$
  and $U_{27}+V_{27}=2V_0^2$. The three lines have
  $\Delta=0,1,2$, one each. Project all three to $\Delta=1$
  to leave only two grid lines after cancellation. This gives a
  15-point test. Changing the projection is legitimate here because
  the part of a reduced grid cubic multiplying Δ has degree at most
  two in z. Its sum along the common direction is constant and the
  three changes in Δ sum to zero.
* Rows 414–415 use four directed segments at $x=1$ and their
  negatives with unchanged weights. Each segment varies
  $(U_{27},V_{27})$ at constant sum. The two endpoint tables in
  [bridges](construct.py) give $(s,V_0,U_{27}+V_{27},V_{27}^+,V_{27}^-)$
  at $U_{18}=0$ outside the special blocks. Odd moments cancel by
  negation. The extension adds eight sites to each 16-site residual
  pattern. These two patterns were found by sparse elimination and
  are replayed directly.

## Short witnesses and the limits of minimality

There are 215 tests of support 12, one of support 15, 197 of support
16 and two of support 24. All four forecast bounds hold. The
[review](review/README.md) proves that every cubic annihilator outside
the plane span needs at least twelve sites. All 215 shortest tests
are differences of two ambient planes sharing a line. The common
line cancels, so unavailable observations on it are never queried.

Rows 383 and 384 reproduce the two RR8 target obstructions separately.
There is also a pair of **minimum-support** tests on the same target
space. In increasing depth order followed by the observed trit,
[rows 387 and 389](reading.txt) give
$$
(0,0,0,1,2,1),\qquad (0,0,0,1,2,2).
$$
Both have support twelve and the two rows are independent on these
targets. The count of 415 is minimal for completing the plane tests.
We have not proved that the largest support or the sum of supports
in this basis is minimal.

The arithmetic image and global ranks are finite computations. The
formal module covers the tensor identities and index counts.
