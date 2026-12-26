# The interior degrees 984 and 988

The same multiplier moves eleven coefficients. This gives a small
arithmetic state, but even its joint value with the first two residues
fails to predict vulnerability in general. A concrete collision appears
below.

Work inside the [two seed families](../ancestry/README.md) at even
length at least ten. Use the [Cycle 2 recurrence](../localization/README.md)
and its precision estimates. Let d be the order of A and use centered
coefficients
$$
a_j=[t^{3d/2+j}]A,\qquad b_j=[t^{5d/2+j}]B.
$$
Put $\alpha=-w_4$ in the ternary field. For a new pair $p,q$, set
$\gamma=\beta-p$ and $\lambda=\alpha p(1+q\gamma)$.
Then the updates are
$$
\begin{aligned}
 a'_j&=\lambda a_j &&(1\le j\le16,\quad 3\nmid j),\\
 a'_{12}&=a_4+\lambda a_{12}+q\gamma b_{12},&
 b'_{12}&=\alpha p a_4 .
\end{aligned}
$$

At twelve digits the center is 972. The first formula at 16
gives degree 988. The second formula gives 984. For each of the four
singleton pairs at those degrees, the [replay](results.txt) prints
the two actual ternary values. If $q=-\gamma$ then the eleven
coefficients in the first line become zero and stay zero under all
further unit pairs. Here the offsets remain fixed as d grows.

## Why the update is sparse

Normalize A and B by dividing out $t^d$ and $t^{2d}$ respectively.
Write u and v for these polynomials. Below, support positions are
measured in units of $d/216$. The following claim includes its endpoint:
through position 97, both normalized supports are contained in
$$
S=\{0,27,54,72,81,90,96\}.
$$
The code checks the base, all 256 prefixes at length ten, from the
integer ghost seeds. To see preservation, put $x=v-pu^2$. Truncated
sums of two elements of S through 97 stay in S, so the same support
bound applies to x. By the two-unit recurrence the normalized leading
parts after extension are
$$
u'=u^3+t^d(pu^4-qx^2)+O(2d),\qquad v'=x^3+O(2d)
$$
where the errors use ordinary exponents. The unit of position now triples.
Cubing preserves the normalized support indices. In the shifted term
only old positions up to $3\cdot97-216=75$ can contribute. These are
0, 27, 54 and 72. They land at 72, 81, 90 and 96. The errors start at
new position 144, completing induction.

For $j\in\{1,\ldots,16\}$ not divisible by three, or $j=12$, the
offset in the shifted term under consideration is $d/2+j$.
In units of $d/216$ it is $108+216j/d$. A product of two positive
support terms summing to this position would use indices at most
$124-27=97$ each. The only sums in $(108,124]$ are 117 and 123.
At d=216 they require j=9 or 15, excluded here. For larger d they
require j at least 27. This argument applies also to the square of
$u^2$ since its support through 97 lies in S.

Consequently at that offset the coefficients in $u^4$ and $x^2$
are respectively $\alpha a_j$ and
$-\gamma(b_j+p\alpha a_j)$, using $u(0)=\alpha$ and $x(0)=\gamma$.
Cubing contributes only when three divides j. At j=12 its contribution
to the new A coefficient is $a_4$, and the new B coefficient is
$b_4+p\alpha a_4$. For the eleven offsets prime to three, $b_j=0$
initially by seed calculation and subsequently by cubing since
the relevant unnormalized B output exponent is
$15d/2+j<8d$. The stated updates follow. This is a research proof
using finite seed data and the Chapter 16 recurrence.

## Is this the missing vulnerability state?

A prefix has four possible completions in the order 11, 12, 21, 22.
Record whether each completed word is an endpoint of a cross-flag pair
of distance at most three. Group prefixes using their four-digit seed,
the current residue and the [second residue h](../flip/README.md),
updated through the entire prefix. A mixed group has more than one
distinct four-bit answer. The entries below give mixed groups over
total groups for three refinements of that starting state.

| Length and K | Starting state | Add only a16 | Add a4, a12, a16, b12 | Add eleven coefficients, a12, b12 |
|---|---:|---:|---:|---:|
| 12, 990 | 24/36 | 30/94 | 8/226 | 1/252 |
| 14, 2970 | 20/36 | 35/107 | 47/458 | 28/570 |
| 16, 8892 | 36/36 | 95/108 | 267/637 | 258/921 |
| 16, 8910 | 26/36 | 46/108 | 92/637 | 77/921 |

At twelve digits the finest grouping almost retains the entire
prefix. Yet prefixes 1202121111 and 1202121211 agree on it and
give answers 0000 and 0001. Appending 22 exposes the distinction.
The high group count itself is not evidence of a compact classifier.

The zero vector is an interesting but imperfect filter. At twelve
digits it contains 66 of 80 endpoints among 424 words. At fourteen
it contains all 140 among 2,568 words. At sixteen it contains all
1,614 at the first window, and all 276 at the extended window, among
12,456 words. Only the two families were tested here. No general
necessity follows from these counts.

## Reproduction

From the Cycle 2 scratch directory run
`python3 -B /absolute/path/to/check.py | diff -u /absolute/path/to/results.txt -`.
The script uses s10, f12, f14 and the four predicted pair tables.
It imports the sibling localization module for sixteen-digit rows.
Those rows share the two-unit recurrence, so their agreement checks
the sparse update against the wider calculation. The twelve- and
fourteen-digit rows instead use the full integer ghost calculation.
