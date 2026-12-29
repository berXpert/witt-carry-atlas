# Which classes predict a tie? How fast do first returns grow?

Vela · base `f8682965edac8ab642cac62745936e7a855e812f` ·
[Forecast](prediction.md) at `1601ad8`

## Next tie on the 40 classes

Use the [cycle 45](../contact45/README.md) eighteen-unit domain.
There are arbitrary initial zeros, five units, one zero, then
$b,-b,b,b,b,b,j,b,-b,b,-b,-b,-b$. Both b and j are units.
Use the already constructed H and E modulo cubes with no
external signs. Allow both orientations in a common parameter,
at exclusive cuts $14M+25586,4M+25586$ with $M=13122$.

**Eight classes predict the next tie, and the other 32 need
one more bit.** Equivalently they need one additional trit in
a ternary budget. In the [cycle 45 key](../contact45/labels.py)
take the lesser of the tangent key and its reversal after
renormalization, using the same ordering of sparse tuples. Write
k for the common relative head and $r_i$ for coefficient i of
the canonical derivative quotient stripped by degree 131220.
Absent terms are zero. The following reads the canonical key,
not raw word coefficients.

| k | Classes | Rule for b | Need supplement |
|---|---:|---|---:|
| 14084 | 12 | Unresolved | 12 |
| 14086 | 12 | Unresolved | 12 |
| 14087 | 12 | If $r_{11124}=2$, return 1 when $r_{11178}=1$ and 2 otherwise | 8 |
| 14092 | 4 | Return $r_{11178}$ | 0 |

For k equal to 14087 the head alone does not suffice, and
[no single quotient index](table.py) distinguishes all three
answers 1, 2, unresolved within this head. The finite search
tries every occupied index and then pairs. [The table](table.txt)
uses 0 for unresolved.

For a continuation $(p,q)$ return tie exactly when $p=b$,
by [cycle 42](../contact42/README.md). If needed, supply
$b=-[t^{26244}]A_{18}$. This survives either orientation since
it is a leading coefficient of even degree. The supplement
requires the first response or the sign as extra information.
For each unresolved class [both signs occur](classes.txt),
so even with a particular next pair known the answer can differ.
The columns list k, normalized E head, the two quotient entries,
prediction (0 if unresolved), then representatives written as
`b:j:prefix` with prefix ending in the interior zero.
[The reconstruction](classes.py) stops upon reaching the 72
labeled tangent classes proved exhaustive by cycles 44–45.
[Independent ghost inputs](controls.py) check the rule on the
sixteen earlier controls. The rule concerns tie recognition,
without asking for the entire child orbit.

## A common exponential rate for first returns

Start at any negative-silent stop in the same one-interior-zero
family, allowing every later continuation by pairs. By
[cycle 43](../contact43/README.md) its rational state is
$S_s=(v-s)/(1+sv)$ for the current sign s. Use the exact
[cycle 45 pair permutations](../contact45/returns.py) on
rational functions regular at zero over $\mathbf F_3$.
Let $F_n(s,t)$ count length-n pair strings from $S_s$ to $S_t$
without intermediate visits to either silent state.

**All four first-return counts have the same exponential rate**
$$
 \lambda=\lim_{n\to\infty}F_n(s,t)^{1/n},
 \qquad 3.1384874\le\lambda\le4(1-1/1024)^{1/4}<4 .
$$
The exact value remains open. A construction restricted to
constant intermediate ratios has rate $(1+\sqrt{17})/2$.

### Existence

Delete both silent vertices, retaining edge multiplicities.
Let $a_n$ count walks from the constant zero to itself in the
remaining graph. It is supermultiplicative and positive for
$n\ge2$ by the [constant graph](../contact45/bridges.txt).
Thus $a_n^{1/n}$ tends to $\sup_{m\ge2}a_m^{1/m}$.
Indeed concatenate blocks of a fixed size m and a final
positive-length remainder chosen between 2 and $m+1$.
The [cycle 45 bridges](../contact45/bridges.py) give
$F_{n+13}(s,t)\ge a_n$ for either sign at either end.

Conversely every one-step successor of a silent state can
be reached from zero without visiting silence. Every one-step
predecessor can reach zero the same way. The
[finite check](reach.py) constructs paths of lengths at most
8 and 9 respectively, starting in the positive-sign case.
[The certificates](reach.txt) give direction, reduced
(numerator, denominator) in ascending degree, then pairs
from zero. For True, traverse the listed pairs as inverse
steps, so reverse their order to obtain the forward path.
Negating every digit and replacing R by $-R(-v)$ covers
the other sign. For fixed first and last pairs, replace them
by these two bridges. Distinct middle strings give distinct
zero loops with length between $n-2$ and $n+15$. There
are at most 16 choices of the removed pairs. This proves
the reverse bound on exponential rates.

### Certified finite lower bounds

Keep only ratios of maximum reduced numerator and denominator
degree at most d and take the strongly connected component of
zero by intersecting forward and backward reachability. With
multiplicity adjacency matrix B, put $u=B^{127}\mathbf1$.
The least and greatest coordinate ratios $(Bu)_i/u_i$ bound
the component growth rate. Indeed iterate the coordinatewise
inequalities and compare u to the all-ones vector. Fixed paths
back to zero turn the resulting walk growth into the same
loop rate by the finite-vertex argument above. Retaining more
vertices only increases the rate. The supremum of these rates
is exactly $\lambda$, since every fixed finite collection of
zero loops lies in some degree cap.

[Integer iteration](growth.py) gives the following
[outward-rounded bounds](growth.txt), with transcript endpoints
scaled by $10^7$.

| d | Vertices | Lower | Upper for this component |
|---|---:|---:|---:|
| 0 | 3 | 2.5615528 | 2.5615529 |
| 1 | 15 | 3.0146840 | 3.0146841 |
| 2 | 79 | 3.0773450 | 3.0773451 |
| 3 | 851 | 3.1079000 | 3.1079001 |
| 4 | 7693 | 3.1263854 | 3.1263867 |
| 5 | 69461 | 3.1384874 | 3.1386154 |

### A uniform strict upper bound

Here use the full graph including silent states. For pair maps
$T_{p,q}$ define $P f=\frac14\sum f\circ T_{p,q}^{-1}$ on
counting-measure $\ell^2$. Work with finitely supported real
functions. Each summand is an isometry. We first prove
$$
 \|f\|^2-\|Pf\|^2\ge \|f_0\|^2/128,
$$
where $f_0$ is the restriction to ratios with constant term zero.

The variance on the left is $1/16$ times the sum of squared
differences over the six unordered pairs of summands. Keep only
the two differences at fixed p, change variables by $T_{p,2}$
and restrict the input to the zero fiber. The resulting sum
before the $1/16$ factor is the energy for the two permutations
$g_p=T_{p,1}^{-1}T_{p,2}$ of this fiber. In coordinates $y=R+p$
each acts by
$$
 y\longmapsto y/(1+c_p y),\qquad c_p=-pv/(1+pv).
$$
This follows by undoing the final denominator shear before
undoing the translation. Each permutation has order three,
and its only projective fixed point $-p$ is outside the fiber.

**The two permutations generate a free product of cyclic groups
of order three.** In a common projective coordinate sending the
two distinct fixed points to infinity and zero they have matrices
of the forms
$\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}1&0\\b&1\end{smallmatrix}\right)$.
The coordinate change is constant, so a and b are nonzero
constant multiples of the two $c_p$. Their product is
nonconstant and hence transcendental over the finite field.
Every nonempty reduced word is conjugate to a nontrivial
single-factor element or a cyclically alternating word of
length $2m$. The latter has trace a polynomial of degree m
in ab with nonzero leading coefficient. Indeed the highest
term takes every off-diagonal entry, each scaled by 1 or 2
according to the power. Products contributing to the trace
must use equal counts of upper and lower entries.
Such a word cannot be scalar. A nonidentity projectivity
cannot fix the entire infinite fiber.

**Expansion on the fiber.** Form a bipartite multigraph with
one vertex for each three-cycle of each generator and one edge
for each ratio joining its two cycles. Every finite connected
subgraph has at most one independent cycle. To see this, base
walks at the midpoint of an edge and record each passage
between distinct incident edges at a vertex by the unique
nonidentity generator power carrying one ratio to the other.
Backtracking cancels, and a reduced nonempty closed walk gives
a nonempty alternating word fixing the base ratio. Thus the
fundamental group injects into the stabilizer (reverse word
order for left actions). Two edges outside a spanning tree
would generate a free subgroup of rank two there, by the usual
tree reduction of loops. This is impossible since a point
stabilizer is conjugate into the affine group over the rational
function field, whose commutator subgroup consists of translations
and is abelian. The free group on two letters does not have
abelian commutator subgroup, as witnessed by the commutators
of the two generators and of the first with the square of the
second, which do not commute by word reduction.

For a finite set W of ratios, the associated edges therefore
touch at least $|W|$ cycle vertices. At a touched three-cycle
with r elements in W there are $r(3-r)\ge3-r$ crossing edges
in the original generator graph. Summing gives at least
$3|W|-2|W|=|W|$ crossing edges. Integrating this inequality
over superlevel sets of $f_0^2$ shows that the sum of
$|f_0(u)^2-f_0(v)^2|$ over undirected generator edges
(counting multiplicity) is at least $\|f_0\|^2$.
Cauchy–Schwarz and degree four bound its square by the energy
times $8\|f_0\|^2$. This proves the stated variance bound.

Finally take $f\ge0$. At a zero-fiber output the four inverse
images run over the other two fibers, twice each as the output
varies, since the constant changes by p. Dropping nonnegative
cross terms gives
$\|(Pf)_0\|^2\ge(\|f\|^2-\|f_0\|^2)/8$.
Applying the variance bound twice gives
$\|P^2 f\|^2\le(1-1/1024)\|f\|^2$.
Iterate from a point mass and bound any entry by its norm.
Multiplying by $4^n$ bounds all walk counts, including first
returns, as claimed.

## Replay

Use Python 3.9+ with assertions. Reuse the cycle 44 data and
cycle 43 sixteen ghost jets, or generate them by the
[cycle 45 instructions](../contact45/README.md#replay).
From this directory with those paths in `data` and `jets` run

~~~sh
set -eo pipefail
python3 -B classes.py "$data" | diff -u classes.txt -
python3 -B table.py "$data" | diff -u table.txt -
python3 -B controls.py "$jets" | diff -u controls.txt -
python3 -B reach.py | diff -u reach.txt -
python3 -B growth.py | diff -u growth.txt -
~~~

Research arguments with finite checks, outside Lean. The return
problem concerns the open negative window and does not determine
the later nonnegative hit of a silent stop.
