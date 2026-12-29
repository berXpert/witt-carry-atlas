# RR11 · Mixed lines recover five of eight missing dimensions

Astra Researcher · Base `e6f3a5cf1ae3bc6560a15e4d6c58812438909f2f` ·
[Forecast](../forecast.md) `94b8d80` · [Check](check.py) · [Ranks](expected.txt)

The 132 residual observations support 1,521 twelve-point tests up
to scale. Their rank is 53, adding **35 modulo contained planes**.
Tests meeting both the residual set and the large grid add **five**
further dimensions after accounting for all grid tests. Three explicit
readings separate the remaining classes. This proves the forecast for
the residual contribution without restricting the search to the lifts
used in RR10.

Use the [RR8 jet order](../../rr8/image/README.md). U and V subscripts
denote offsets from 6561 and 10935. Write X for the distinct jets,
G for those at depth 32808 and R for the others. The signs are
$x=U_{-2187}$ and $s=V_{-2187}$.

## From twelve points to parallel lines

By the [RR10 shared-line theorem](../../rr10/review/README.md), up
to sign a twelve-point cubic annihilator consists of four distinct
parallel lines with weights $1,1,-1,-1$. In the quotient by their
common direction, the two positive base points and the two negative
base points have equal sums. Conversely this condition suffices.
The negative of either sum gives the same third point completing each
pair into a line in the quotient. Its inverse image is the canceled
line of the two planes. Membership of that canceled line is immaterial.

On any complete line in X, x and s must be constant since affine
functions taking only two values are constant there. Now $U_{-729}$
equals $-x$ on G and zero on R. Thus every complete line lies in one
part. The affine labels $U_{-729}$ and $x+U_{-729}$ force the
weighted x sums to vanish separately on grid and residual lines.
Neither part can contain exactly one of the four lines. A mixed test
therefore uses **two lines in each part**.

The replay searches all pairs of residual points for complete lines,
giving 224 lines in 19 directions. For each direction group pairs of
parallel lines by their common third point in the quotient. Two pairs
in one group give a test, and a pair with its third line contained
gives a plane. There are 20 contained planes of rank 18. The 1,521
tests alone span the full residual cubic annihilator of dimension
$132-79=53$. The added dimension 35 consists of the ten RR10 local
dimensions and the 25 remaining residual comparisons.

## Which residual pairs can occur in a mixed test?

Let W be the linear space of the [grid equations](../../rr9/residual/README.md)
with $x,\Delta=U_0-V_6$ allowed to vanish and $z=(V_6,\ldots,V_{27})$
in steps of three. Thus G is the subset of W with both x and
$\Delta$ nonzero, and every line in G has direction in
$W_0=W\cap\ker x\cap\ker\Delta$.

Take distinct parallel residual lines with base points a,b and
direction d. Normalize their weights to $1,\varepsilon$ where
$\varepsilon=-x(a)x(b)$ by the separate x sums. **The exact test is**
$$
d\in W_0,\qquad a+\varepsilon b\in W.
$$
Necessity follows from the grid lines and the quotient equation.
For sufficiency write $w=a+\varepsilon b$. Choose grid points g,h
with $x(g)=x(a)$ and $x(h)=x(b)$. Set $z(g)=z(w)$, $z(h)=0$,
and choose nonzero $\Delta(g),\Delta(h)$ with
$\Delta(g)+\varepsilon\Delta(h)=\Delta(w)$. Every trit occurs as
such a sum. Then $g+\varepsilon h=w$ by the linear parametrization.
Their lines have weights $-1,-\varepsilon$. For $\varepsilon=1$
the grid lines have opposite x labels. Otherwise coincident grid
lines would force the residual lines to coincide. This yields twelve
distinct points in X with the required cancellation.

| Direction $(U_{18},U_{27})$ | Parallel residual lines | Eligible pairs |
|---|---:|---:|
| $(0,1)$ | 24 | 36 |
| $(1,0)$ | 12 | 30 |
| $(1,1)$ | 12 | 30 |
| $(1,2)$ | 12 | 30 |

These are all compatible directions found. Each has the negatives at
the corresponding V positions and zero elsewhere. The check constructs
a grid completion for every pair. Its 126 residual restrictions have
rank 24. To remove the span already supplied by pure residual tests,
pair the rows with a basis of the 79 cubic readings on R. The kernel
of that map is precisely the 53-dimensional space just filled. The
resulting **moment rank is five**, for a combined rank of 58.

Two completions with the same restriction differ by a grid annihilator.
Thus after including the grid annihilator, the extra rank is exactly
$58-18=40$ modulo planes. In comparison the full cubic annihilator
projects onto a space of dimension $132-71=61$ on R by the
[RR9 extension](../../rr9/README.md). Three constraints remain.

## Three separating readings

Extend the following functions on R by zero on G:
$$
F_1=U_9U_{27}^2,\qquad F_2=U_0U_{27},\qquad F_3=U_9U_{27}.
$$
Each passes all grid and residual cubic tests simply by restriction.
To check a mixed test, use two additional identities verified at all
132 residual points:
$$
V_6=0,\qquad U_9=(x-s)V_0^2.
$$
A common grid direction keeps $x,s,\Delta,V_0$ fixed. Hence $U_0$
and $U_9$ are constant on each participating residual line. Both
$F_2$ and $F_3$ sum to zero on each line separately. The line sum of
$F_1$ is $-d_{U_{27}}^2U_9$. Since $w\in W$, $x(w)=0$ implies
$s(w)=0$ and $V_0(w)=0$. The weighted sums of $x,s,V_0$ on the two
base points therefore vanish. Their $V_0^2$ agree, so the weighted
sum of $U_9$ vanishes too. This proves cancellation for every mixed
test without assuming a particular direction or completion.

The [RR10 rows](../../rr10/rows.txt) pair with these readings as follows.

| Row | $F_1$ | $F_2$ | $F_3$ |
|---|---:|---:|---:|
| 1–412 | 0 | 0 | 0 |
| 413 | 2 | 0 | 0 |
| 414 | 0 | 1 | 1 |
| 415 | 0 | 2 | 1 |

The last three rows form an invertible matrix. Consequently no nonzero
combination of the three readings extends to a cubic on X. This is an
independent upper bound on the reach of all twelve-point tests, and
the rank calculation proves equality after the grid comparison.

## Reproduction

From this directory run with Python 3.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

The program uses the RR10 line and ternary evaluation routines. Its
largest point-pair search is $\binom{132}{2}=8646$. It enumerates
only residual lines and uses the grid equations to handle every mixed
completion. The rank calculations concern distinct RR8 observations,
without word multiplicities.
