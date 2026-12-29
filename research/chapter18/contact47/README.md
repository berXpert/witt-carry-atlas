# A sign invisible to the graph and tighter first-return bounds

Vela · base `02c0e2987b8cc39ab805d637f542d2e7919d08d1` ·
[Forecast](prediction.md) at `5aca72c`

## Precision first

Use the [cycle 46](../contact46/README.md) family with arbitrary
initial zeros, five units, one zero and the thirteen units
$b,-b,b,b,b,b,j,b,-b,b,-b,-b,-b$. At eighteen units $x=s=-b$.
Retain projected H,E under one common substitution of either
orientation, without external signs. The common relative cut L
is exclusive from degrees 183708 and 52488 respectively.
A continuation by a unit pair gives a tie iff its first unit is b.

Of the 40 classes at $L=25586$, eight already determine b.
Here is what happens in the remaining 32. Counts refer to
**original classes**, and a success must work on every history
in that class.

| Relative visible head k | Ambiguous at 25586 | First resolved at 25622 | Still ambiguous at 26244 |
|---|---:|---:|---:|
| 14084 | 12 | 0 | 12 |
| 14086 | 12 | 4 | 8 |
| 14087 | 8 | 0 | 8 |

There is **no finite uniform increase of H,E precision** that
works in the last column, even if the two series are retained
before projection. This is a statement with unbounded initial
zeros. It does not exhibit a fixed pair agreeing to infinite
order.

### A Witt identity

Work modulo $t^N$ and write $[a]$ for the Teichmüller vector.
Consider the involution $f=-t/(1+t)$ and
$S=[1]+[t]-[1+t]$. Since the prime is odd,
$$
 S(f)=-[1/(1+t)]S(t).
$$
Indeed multiply through by $[1+t]$ and use $[-t]=-[t]$.
For the [input vector](../../../lean/WittCarryAtlas/Witt/Experiment.lean)
$I(w)=(1,w,0,\ldots)$ let $D(w)=I(w)-[1]$. This is exactly
the Witt vector with first entry zero followed by the digits,
by Teichmüller expansion into disjoint coordinate positions.
For z initial zeros and $3^{z+1}\ge N$, multiplication
by $[1/(1+t)]$ fixes D. At each occupied coordinate i the
multiplier is $(1+t^{3^i})^{-1}=1$ in this ring. Thus
$$
 S(f)+D(w)=-[1/(1+t)]\,(S(t)+D(-w)).
$$
To obtain the actual sum $I(w)+[f]$ add back $[1+f]$
on the left. Likewise add back $[1+t]$ before taking the
suffix on the other side. Both operations merely fill
coordinate zero. Every coordinate after the word is high
enough for the multiplier to be one. Hence the suffixes
are negatives (negation is coordinatewise here).
The [difference row](../../../lean/WittCarryAtlas/Ternary/Difference.lean)
also negates since Verschiebung is additive. It follows that
$$
 (A_w(f),B_w(f))=-(A_{-w},B_{-w}).
$$
The orientation s negates too, so both $g=s(A+B)$ and
$E=sB-A^2$ agree. So does $H=g^7+g^5E+E^3$.
This argument uses the untruncated formulas first and
permits every finite N by increasing z.

Already $z=11$ gives $3^{12}>183708+26244$.
[The orbit check](cover.py) at 25586 finds 28 classes here.
To justify the **uniform** assertion for each class, the
[check](cover.txt) at 11 through 15 alone would not suffice.
We use the [cycle 37 fixed state](../contact37/rows.py) at
319 zeros as well. At this state the class at the original cut
never changes as more zeros are inserted, by the
[cycle 44 reduction](../contact44/README.md). Complementing
the nonzero digits stays in that class by the Witt identity.
The same 28 classes occur at the fixed state.

### The other four classes

[The remaining search](residual.py) exhausts all histories
with k equal to 14086. The head condition is the cycle 42
index $\alpha=154$. As in cycle 44 retain 254 X coefficients,
144 of u and the indicated 216 Y coefficients. These include
the leading sign, so the cache does not mix b values.
Only sixteen words lie outside the 28 classes. Their prefixes
through the interior zero are `122210`, `122220`, `211110`
and `211120`, each followed by all four tails.
[The list](residual.txt) also tests a signature on the
cycle 45 normalized key. Among the k = 14086 classes precisely
those with quotient coefficient 11151 equal to 1 are resolved
by higher precision (True).

For these words we use [direct integer ghosts](../contact43/ghost.py).
[The comparison](resolve.py) checks all opposite-sign pairs
within each of the four original orbits. It uses the
[cycle 43 stable quotient test](../contact43/README.md#why-the-test-is-exact)
with up to 700 E terms, asserting the available length at
each step. It tries a tangent change and a tangent change
after reversal. Since k is even here, reversal multiplies both
relative lists by $(-1)^i$ at index i. The first stable mismatch
on each branch bounds its achievable equality length. The
maxima over branches are [11535 and 6561](resolve.txt)
respectively for all sixteen comparisons. We check the endpoint
11535 again with exactly this many terms. Thus equality survives
through exclusive relative cut $14086+11535=25621$, and one
more coefficient suffices.

## A minimal extra intrinsic reading

At the original cut, or for unresolved classes at higher cuts,
retain **one relative leading coefficient** of projected A
in the same parameter. Specifically take
$$
 b=-\frac{[t^{52488+k}]E}{[t^{26244+k}]A}.
$$
The numerator is already given. By the [head calculation](../contact42/README.md#contact-and-tangent-observations-under-one-more-pair)
the denominator is the visible A head and the numerator is x
times it. Both degrees are prime to three with equal parity.
Cube terms stay cubes. Any parameter change multiplies the
two heads by the same linear sign to that parity, so the
ratio is intrinsic. At odd k the denominator alone need not
be invariant. The co-moving measurement is essential to this
formula. Within projected A prefixes the endpoint $26244+k$
is sharp in each ambiguous class, since the shorter projection
is identically zero. As unrestricted extra information this
takes one bit, or one ternary reading, necessary by the two
possible signs. Raw A at 26244 is another option if lifts are
available. No full continuation orbit is requested here.

## Tighter first-return bounds

Independently, for the one-interior-zero [negative returns](../contact46/README.md#a-common-exponential-rate-for-first-returns)
the common exponential rate for either starting and ending
sign satisfies
$$
 3.1472036\le\lambda\le
 1+\sqrt{1+(\sqrt{5+2\sqrt2}+2\sqrt2)^2/4}<3.985630 .
$$
These are research bounds. The exact rate is open.

**Lower bound.** Repeat the [cycle 46 component test](../contact46/README.md#certified-finite-lower-bounds)
at degree six. [The code](growth.cpp) encodes numerator and
denominator separately in base three. Each update has degree
at most d+1. Trial division by $1+pv$ succeeds precisely when
the last quotient coefficient through d+1 is zero, on both
polynomials. This follows from the formal series division
recursion, and only this common factor can occur by cycle 45.
The intersection of forward and backward reachability from zero,
deleting both silent states, has 625616 vertices at cap six.
Use 180 matrix iterations, normalizing each time by scaling
the largest entry to $10^{18}$ and rounding down. This only
selects a test vector v. Positivity is checked and the last
product Bv and the outward coordinate ratio bounds are exact.
Row sums are at most four, so 64 bits hold each unscaled sum
and 128 bits hold the scaling products. [The endpoints](growth.txt)
in units of $10^{-7}$ enclose the degree-six component rate
between 3.1472036 and 3.1472614. Only the lower endpoint
transfers as a bound on the full rate.

**Upper bound.** Use the [cycle 46 zero-fiber incidence graph](../contact46/README.md#a-uniform-strict-upper-bound).
For a finitely supported real f on that fiber put one value on
each incidence edge. Each vertex belongs to a three-cycle of
the corresponding generator in the sense that its incident
edges are the cycle. Orient the finite support graph with at
most one outgoing and two incoming edges per vertex. Each
component has at most one independent cycle. Orient toward
that cycle and around it, or toward a leaf for a tree.
At each vertex Cauchy–Schwarz gives
$$
 (\textstyle\sum f_e)^2
 \le(1+\sqrt2)\sum_{\rm out} f_e^2
   +(1+1/\sqrt2)\sum_{\rm in} f_e^2 ,
$$
because the reciprocals of the weights sum to at most one.
Summing counts each edge once each way. Energy on the
three-cycles is three times the sum of incident squares minus
the squared sum, hence total energy is at least
$\delta\|f\|^2$ with $\delta=3-2\sqrt2$.

Let B be any of the finite component matrices and f a
nonnegative Perron vector extended by zero outside. Write a
for the norm on the zero fiber and c for the combined norm
on the other two fibers. The quadratic form uses all four
pair maps with unit weights. For edges from the zero fiber,
group the two maps at fixed p, transporting the zero-fiber
vector forward. Their squared sum norm is four times $a^2$
minus their squared difference norm. The latter is exactly
the energy of the corresponding generator. The two p groups
land on disjoint fibers. Hence this contribution to
$\langle f,Bf\rangle$ is at most $\sqrt{8-\delta}\,ac$.
For edges ending on the zero fiber, apply the same grouping
to inverse maps without subtracting any energy, giving
$2\sqrt2\,ac$. Edges between the other two fibers contribute
at most four times the product of their norms, hence at most
$2c^2$. No edge remains in one fiber. Maximizing
$$
 \frac{(\sqrt{8-\delta}+2\sqrt2)ac+2c^2}{a^2+c^2}
$$
gives the stated upper bound by the two by two eigenvalue
formula. Take the supremum over caps by cycle 46. This uses a
quadratic form on Perron vectors, without assuming symmetry
of the directed matrices.

## Replay

Run from this directory with Python 3.9+, C++17, GMP and
assertions enabled. The cycle 44 data file may be reused.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B ../contact37/rows.py "$tmp/rows"
(cd ../contact44 && bash build.sh "$tmp/rows") > "$tmp/data"
python3 -B cover.py "$tmp/data" | diff -u cover.txt -
python3 -B residual.py "$tmp/data" | diff -u residual.txt -
c++ -O3 -std=c++17 ../contact41/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B ../contact43/ghost.py "$tmp/wide" 122210 122220 211110 211120 > "$tmp/jets"
python3 -B resolve.py "$tmp/jets" | diff -u resolve.txt -
c++ -O3 -std=c++17 growth.cpp -o "$tmp/growth"
"$tmp/growth" | diff -u growth.txt -
~~~

Research proofs with finite checks, outside Lean.
