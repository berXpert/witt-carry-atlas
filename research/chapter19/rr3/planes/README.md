# RR3 · Three missing cubic constraints

Base `7c77d64668957e34cb14fd35b8c52bb15cfc1310` ·
[Forecast](../forecast.md) `c4504ec` · [Replay](check.py) · [Certificates](expected.txt)

**At equal signs the full image has eight affine planes and eleven
independent cubic constraints.** Differences of two plane sums whose
common line cancels supply the three missing constraints. Opposite
signs have no contained plane on the full image and every function
there is already cubic. These results are finite checks on the
[Chapter 18 sparse recurrence](../../../chapter18/support/README.md).

## Test and census

Enumerate all 2,048 eleven-unit words without zeros. At each tie fix
$x=A_{486}$ and $s=B_{972}$. For $i=1,\ldots,k$ read the pair of slots
at degrees $729-3^{5-i}$ in A and $1215-3^{5-i}$ in B. Let Y be the
distinct reachable prefixes. Flag mixed fibers, i.e. observations having
more than one depth, before testing polynomials on Y. The first sparse
graph slot occurs below 3645 in every case here.

Use the sum pairing on Y. The cubic defect is the dimension of the
annihilator of all polynomials of total degree at most three restricted
to Y. Every contained affine plane supplies a weight in this annihilator.
Indeed the restriction of a cubic to the plane is cubic in two variables,
and each monomial has an exponent at most one in some variable, so its
sum vanishes in $\mathbf F_3$.

Rows hold separately for both representatives of the sign type. The
last column includes differences defined below.

| signs | k | points | mixed | cubic rank | defect | planes | plane rank | augmented rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| equal | 1 | 9 | 3 | 8 | 1 | 1 | 1 | 1 |
| equal | 2 | 67 | 3 | 31 | 36 | 181 | 36 | 36 |
| equal | 3 | 116 | 0 | 78 | 38 | 8 | 8 | 11 |
| equal | 4 | 121 | 0 | 110 | 11 | 8 | 8 | 11 |
| equal | 5 | 121 | 0 | 110 | 11 | 8 | 8 | 11 |
| opposite | 1 | 9 | 3 | 8 | 1 | 1 | 1 | 1 |
| opposite | 2 | 69 | 1 | 31 | 38 | 255 | 38 | 38 |
| opposite | 3 | 88 | 0 | 78 | 10 | 0 | 0 | 0 |
| opposite | 4 | 90 | 0 | 90 | 0 | 0 | 0 | 0 |
| opposite | 5 | 90 | 0 | 90 | 0 | 0 | 0 | 0 |

## A concrete function passing every plane test

Take $x=s=1$ and any $k\ge3$ here, padding all displayed points with
zeros to length $2k$. Consider two affine planes in the ambient space
$$
P_z=\{(u,2,r,2,r+1+zu): u,r\in\mathbf F_3\},\qquad z=0,1.
$$
Their common line at $u=0$ is absent from Y. The twelve remaining
points all occur. Thus $w=1_{P_0}-1_{P_1}$ is supported on Y and
annihilates every cubic, since its values off Y cancel.

Write $\delta_p$ for the point indicator. The function
$$
f=\delta_{12021}-\delta_{02022}
$$
sums to zero on every contained plane. The two points have identical
plane incidences, verified by enumeration. Yet $\langle w,f\rangle=1$.
So f cannot be cubic, and w is outside the span of contained planes.
Negate the points for $x=s=2$. These are tests of arbitrary functions
on Y. The example makes no assertion about a particular depth indicator.

## Exhaustion and limitations

Group complete lines of Y by direction. Two distinct parallel lines
determine an affine plane. In the quotient by their direction, the
third line corresponds to the negative sum of their classes. If it is
complete, retain the plane once. The replay checks each plane occurs
in four directions, using just the lexicographically first two lines
within each direction. If the third line is incomplete, group the two
complete lines by that third line. Two choices in the same group give
two planes agreeing there, so the difference of the two six-point sums
kills cubics even when some points of the third line are missing.

For equal signs at each of cuts 3, 4, 5 there are 39 such pairs of
planes, yielding three additional dimensions. At cut 3 this still
leaves 27 dimensions unexplained. For opposite signs at cut 3 no such
pair exists and all ten dimensions remain. The agreement at full
precision provides no general spanning theorem.

Run in this directory with Python 3.10+ and assertions enabled.

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~

The replay reduces evaluation rows of monomials through degree three
and incidence rows separately. When contained planes suffice, `basis`
lists each independent plane by three affinely independent points.
Otherwise `Y` gives the point order for all following trit vectors.
The displayed `w` kills cubics, `f` kills contained planes and their
pairing is one. The `extra` rows extend the plane span to its augmented
rank. Where that rank is still insufficient, `beyond` and `test` give
a cubic annihilator and a function passing even the augmented tests,
with nonzero pairing.
