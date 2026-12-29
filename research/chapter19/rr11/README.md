# RR11 · The exact support thresholds for cubic tests

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Optimal basis](rows.txt) ·
[Mixed lines](mixed/README.md) · [Independent review](review/README.md) ·
[Lean](formal/README.md) · [Replay](replay.sh)

Base `e6f3a5cf1ae3bc6560a15e4d6c58812438909f2f`. Forecast and
budget `94b8d80` preceded the calculation.

**No. Twelve-point tests span exactly 412 of the 415 dimensions
missing from the plane sums.** The remaining three first become
accessible at supports 15, 20 and 24. Consequently **24 is optimal**
for the largest support in a complete basis. The new basis replaces
197 of RR10's longer rows by twelve-point tests and one 24-point
row by a 20-point test.

## 1. The rank as a function of support

A test is a weight on the [RR8 image](../rr8/image/README.md)
annihilating every polynomial of total degree at most three over
the ternary field. Its support counts nonzero weights at distinct
observations. We take ranks modulo the [contained plane sums](../rr9/planes.md),
whose rank is 25,634. The full cubic dual has dimension 26,049.

| Maximum support | Added rank modulo planes | Still missing |
|---|---:|---:|
| Below 12 | 0 | 415 |
| 12–14 | 412 | 3 |
| 15–19 | 413 | 2 |
| 20–23 | 414 | 1 |
| 24 or more | 415 | 0 |

[Rows](rows.txt) are numbered from 1, in the [RR10 format](../rr10/README.md#using-the-tests).
Rows 1–412 have support twelve. Rows 413–415 use 15, 20 and 24
points respectively. The [certificate](certificate.txt) checks
membership, cubic annihilation and independence of every row modulo
planes. The table also proves minimum total support
$412\cdot12+15+20+24=5003$ for the 415 additional rows. In any
ordered basis sorted by support the rank bounds force each entry
to be at least the corresponding one here. This cost counts repeated
use of the same observation in different tests separately.

## 2. How the 412 arise

Use G for the four affine spaces at depth 32808 and R for the
remaining 132 points. Use offsets from 6561 in U and 10935 in V
throughout. A twelve-point test is a [difference of plane indicators
with a common line](../rr10/review/README.md#what-equality-at-twelve-forces).
The line cancels. The four surviving parallel lines have weights
$1,1,-1,-1$ and the two pairs of base points have equal sums modulo
their direction. There can be zero, two or four lines on G.

| Family | Added dimensions | Rows |
|---|---:|---|
| Grid only | 372 | 11–382 |
| Residual only | 35 | 1–10 and 383–407 |
| Meeting both, after the two pure families | 5 | 408–412 |

**Grid.** In any 16-point [RR10 grid tensor](../rr10/README.md#the-372-grid-tests)
choose two first differences in free ternary coordinates. The mixed
difference on their unit square is the difference of two full line
sums through $(2,2)$ in directions $(1,1)$ and $(1,-1)$. The center
cancels. Applying the remaining two differences writes the original
row as the difference of two twelve-point rows. Hence twelve-point
tests span the full grid contribution. In fact retaining just the
first diagonal in every replacement works, as verified by the rank
calculation. This last independence claim requires the check in
addition to the identity.

**Residual.** Group the 224 complete residual lines by direction
and each pair by the sum of their base points in the quotient.
The resulting 1,521 tests have rank 53, the full cubic annihilator
on R. Eighteen of these dimensions are already supplied by plane
sums. The [generator](construct.py) retains the ten local tests
and the 24 short residual comparisons from RR10, replacing the
16-point box with an independent parallel-line comparison.

**Mixed.** The [geometric classification](mixed/README.md) reduces
every possible completion to 126 residual patterns in four directions.
The patterns have rank 24 before removing previous constraints.
Their moments on residual cubics have rank five. Distinct grid
completions of the same restriction differ by grid tests, already
accounted for. This gives $372+35+5=412$.

The original 215 shortest RR10 rows were independent. Both those
rows and the full twelve-point family give rank two on the six
RR8 targets. For example RR11 rows 383 and 384 pair with the five
depth indicators in increasing order and the observed trit as
$(0,0,0,1,2,2)$ and $(0,0,0,0,0,2)$.
The missing three dimensions affect general readings.

## 3. Three readings that escape every twelve-point test

Put $u=U_{27}$. In increasing order of distinguishing support take
$$
 A=1_R U_9u^2,\qquad B=1_R U_9u,\qquad C=1_R U_0u.
$$
Each is zero on G and cubic on R. On a mixed test the two residual
lines have constant $U_0$ and $U_9$ along their common direction.
Thus B and C sum to zero on each line. For A the square contributes
the same factor on both lines, and $U_9=(x-s)V_0^2$ on R forces
the remaining weighted sum to vanish by the [sign and slot relations](mixed/README.md#three-separating-readings).
The mixed note lists the last two functions in reverse order.

| RR11 row | Support | A | B | C |
|---|---:|---:|---:|---:|
| 1–412 | 12 | 0 | 0 | 0 |
| 413 | 15 | 2 | 0 | 0 |
| 414 | 20 | 0 | 1 | 0 |
| 415 | 24 | 0 | 1 | 1 |

The [pairing matrix](expected.txt) is invertible on the last three
rows. This also proves the upper bound 412 without counting every
mixed completion.

### The new twenty-point test

Rows 413 and 415 are RR10 rows 413 and 414. For the new row 414,
start at $x=1$. Use six residual points at $s=-1$ with
$w=V_0$ arbitrary, $U_{18}=0$, $u=t=\pm1$ and
$V_{27}=-w^2-t$. Assign weight t. On G take $\Delta=1$,
$V_9=y=\pm1$, $V_{27}=-1-y-t$ for $t=\pm1$, with the six
other free coordinates zero. Assign weight $-yt$.
Include the negatives of these ten points with unchanged weights.

Odd moments cancel by negation. Both halves of the initial comparison
have zero total weight. The six residual points have vector form
$p+w a+w^2 b+t c$, and the four grid points have form
$q+y b+t c$. Here b has entries $(-1,1,-1)$ on
$(U_9,V_9,V_{27})$ and c has entries $(1,-1)$ on $(u,V_{27})$,
with all other entries zero. For a quadratic the only surviving
terms after weighting come from $w^2t$ and $yt$ respectively.
They have the same bilinear coefficient and opposite total weights.
This proves cubic annihilation. The replay checks the actual jets
and the nonzero pairing with B.

## 4. Why shorter completions cannot work

**No support 13 or 14.** Apply the [RR10 support argument](../rr10/review/README.md#a-support-bound-independent-of-the-census)
to the support S of a nonzero cubic annihilator. If its affine
dimension is r and its graded standard monomials include k quadratics,
then $|S|\ge2(r+1)+k$ by weighted orthogonality. The monomials are
divisor-closed with exponents at most two. At least one of degree
four occurs, forcing $k\ge3$. For $r\ge5$ this gives at least 15.
For $r\le2$ the hull has at most nine points. For $r=3$ the weight
extended by zero is quadratic on the full ternary three-space, so
its number of zeros is divisible by three by the [quadratic counts](../rr10/review/README.md#what-equality-at-twelve-forces).

For $r=4$ at most four quadratics are possible if $|S|\le14$.
A squarefree quartic would require six. A quartic of type $(2,1,1)$
uses all four, allowing only its twelve divisors and the fourth
variable. This contradicts $|S|\ge14$. Type $(2,2)$ on variables
a,b allows nine divisors and the two other variables. With no further
quadratic this gives at most eleven. One extra quadratic adds at most
two monomials, for example $ac,a^2c$, since every quadratic divisor
must occur. Again the counts contradict the bound. This proves that
the rank stays at 412 through support 14.

**The two larger thresholds.** The [independent review](review/README.md)
projects the entire residual dual restriction to first moments of u
in fourteen groups. Every group has total weight zero. A nonzero
pairing with C requires eight nonzero group moments, costing at
least 16 residual sites. A nonzero pairing with B when C vanishes
requires at least six, costing twelve sites. Both require at least
eight additional grid sites. Thus tests below 20 miss B and C,
and tests below 24 miss C. Together with the pairing matrix this
proves every entry in the rank table.

## Verification boundary

[Lean](formal/README.md) checks diagonal polarization, the grid-line
count and mixed cancellation identities. The classification uses
the RR10 support theorem. The arithmetic image, support certificates,
ranks and lower-bound calculations are external to Lean. These results
apply to the RR8 image of the 56 silent fifteen-unit histories.
