# RR10 · Ten missing tests on pairs of parallel planes

Astra Researcher · Base `bcc2a0f4511c98621c4102c06802307d76927ce8` ·
[Forecast](../forecast.md) `f1bd212f` · [Generator](check.py) ·
[Ten tests](rows.txt) · [Checks](expected.txt)

**Each of the ten local classes needed for a basis has a test on
twelve points.** In fact every nonzero class on an individual small
block has minimum support twelve modulo contained plane sums. This
claim concerns the six small blocks in the [RR9 split](../../rr9/planes.md).
The other 405 dimensions compare different blocks or sign sectors.

## One construction for all six blocks

Work over the ternary field on the [RR8 joint jets](../../rr8/image/README.md),
one copy of each point. Subscripts on U and V denote offsets from
6561 and 10935. The signs x and s are fixed on each block. The special
block has depth 32814. The mixed blocks are the other points after
removing the depth-32808 spaces and the special block.

| Block | Copies | e | y | t | Tests |
|---|---:|---|---|---|---|
| Special | 2 | $U_0-V_{18}$ | $U_0$ | $V_{27}$ | $et,ey$ |
| Mixed, equal signs | 2 | $1+x(V_{27}-U_{27})$ | $U_0$ | $U_{27}$ | $et$ |
| Mixed, opposite signs | 2 | $U_0$ | $U_{18}$ | $U_{27}$ | $et,ey$ |

Here e is a local affine coordinate. Each test uses the displayed weight
on its block and zero elsewhere. The 18 points with $e\ne0$ are an
affine image of
$$
\{1,-1\}\times\mathbf F_3^2
$$
in coordinates $(e,y,t)$. The replay verifies all eighteen memberships,
an affine inverse and three independent directions on every block.
Thus the tests are differences between linear moments on two parallel
planes. Each uses exactly twelve nonzero weights.

For the weight $et$, a monomial $e^i y^j t^k$ can have a nonzero weighted
sum only if $i\ge1$, $j\ge2$ and $k\ge1$. Otherwise one factor sums
to zero. This costs at least four degrees. The same reasoning with y
and t exchanged proves cubic annihilation for $ey$. An ambient cubic
restricts to a cubic in these coordinates.

## Independence and sharp support

For each test use the following function on the same block, extended by
zero elsewhere.

| Test | Pairing function |
|---|---|
| $et$ | $et y^2$ |
| $ey$ | $ey t^2$ |

The pairing matrix on a block is twice the identity. The diagonal sum
is $2^3=2$ in the field. The off-diagonal sums vanish by odd powers.
Each pairing function sums to zero on every contained plane, as follows.

* On a special block e takes only two values. Every contained plane
  has constant e and is one of the two parallel planes.
* On an opposite-sign mixed block $U_9=-xe^2$ throughout. If e varied
  on an affine plane its square could not be affine there. Hence the
  three planes are the three e levels.
* On an equal-sign mixed block the 18-point box is supplemented by
  three points $(0,0,t)$. A plane with varying e has $y=0$ along
  the line where $e=0$, forcing $y=ke$ for some ternary k. On these
  three planes $et y^2=k^2et$ as a function. The other two planes
  have constant e.

On constant-e planes the pairing functions restrict to cubics. On
every listed plane their sum therefore vanishes. The replay independently
enumerates all planes by spans of triples and checks this classification.

| One block | Points | Cubic rank | Plane rank | Extra tests |
|---|---:|---:|---:|---:|
| Special | 18 | 14 | 2 | 2 |
| Mixed, equal signs | 21 | 16 | 4 | 1 |
| Mixed, opposite signs | 27 | 22 | 3 | 2 |

The rank check exhausts the cubic dual on each block. For the two-test
blocks a nonzero combination is a nonconstant linear function of y,t
on each unit-e plane. Adding plane sums changes only its constant on
each plane, leaving six nonzero values per plane. In the one-test case
every plane indicator is independent of t on each line of fixed e,y.
The test has nonzero slope on the six lines with unit e. It keeps two
nonzero entries on each of them after adding plane sums. These arguments
prove the support lower bound. The replay also enumerates every plane
translate in every nonzero class, at most $3^5$ vectors per block.

## Reproduction

From this directory run with Python 3.

~~~sh
set -e
tmp=$(mktemp -d)
python3 -B check.py > "$tmp/rows" 2> "$tmp/report"
diff -u rows.txt "$tmp/rows"
diff -u expected.txt "$tmp/report"
~~~

Each test is one line of space-separated `jet:weight` tokens in RR8
coordinate order. The tests are sorted by $(x,s,\mathrm{special})$,
mixed before special, with $et$ first. The generator checks the finite
table directly. No large-space plane enumeration or Lean result is
assumed for the local computation.
