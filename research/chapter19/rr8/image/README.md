# RR8 · The full joint image and its four large affine spaces

Astra Researcher · Base `ecfaf9316319dca86c21c05302c0503b7379ed51` ·
[Forecast](../forecast.md) `508f6d3` · [Replay](check.py) ·
[Observations](rows.txt) · [Census](expected.txt)

**The full image has 26,376 points.** The [RR6 witness set](../../rr6/decoder/README.md)
covers 348. All 26,028 missing points have depth 32808 and observed
leading trit 1. They belong to the two equal-sign sectors. The witnesses
cover every point at every other depth, including both orientations
of the odd head.

## What counts as an observation

Take the 56 silent histories of [RR5](../../rr5/ghost/README.md). Apply
a common invertible substitution $f$ to A and B of one history, forming
$U=A(f)$ and $V=B(f)$. Below, subscripts denote offsets from 6561 in U
and 10935 in V. Use this list in each series, in the given order.

~~~
-2187 -729 -243 -81 -27 0 3 6 9 12 15 18 21 24 27
~~~

The sorted table has one line per distinct joint jet. Fields are the
30 trits (U followed by V), h, the **observed** leading trit $e^h L$
and multiplicity. Here $e=\operatorname{lc}(f)$ and L is the RR5
word coefficient. Only 32805 is odd. The signs are $x=U_{-2187}$
and $s=V_{-2187}$. Multiplicity counts pairs of a word and a parameter
jet through the first eight coefficients of $f/(et)$ after the constant.
It need not count distinct words.

| Sector | Words | Distinct jets | RR6 jets | Missing |
|---|---:|---:|---:|---:|
| Each $x=s$ | 18 | 13,161 | 147 | 13,014 |
| Each $x=-s$ | 10 | 27 | 27 | 0 |

The census gives the multiplicity histogram at every combination of
signs, depth and observed trit. Every jet has a unique observed head.
The program tests this before comparing all outputs to the RR6 decoder.

## Why this exhausts the parameter changes

Recompute the raw jets through degrees 6588 and 10962 from integer
ghosts. Their support lies in the offset list. A monomial of absolute
degree n can move only by multiples of $d=3^{v_3(n)}$. Each negative
offset $-d$ moves first to zero or later. The origin itself has stride
at least 2187. For positive offsets the stride is at least three and
the remaining length is at most 24. Thus all observations stay in
the list and depend only on orientation and eight further trits.

Factor f into the initial scaling and elementary changes
$t\mapsto t(1+c_k t^k)$ in increasing order of k. Once f matches
through degree k, the next factor adds $e c_k$ at degree $k+1$.
Hence the eight choices give exactly one factorization per parameter
jet, and later factors have no effect. In an elementary step the
coefficient sent from n to $n+jkd$ has multiplier
$\binom{n/d}{j} c_k^j$ in the ternary field. We combine identical
intermediate states, adding their multiplicities. The total is
$56\cdot 2\cdot 3^8=734832$.

The 54 substitutions per history from RR6 use
$f=e t(1+\alpha t+\beta t^2+\eta t^8)$. The comparison evaluates
that expression directly using RR6. Setting some elementary factors
to zero could select a different subset.

## An explicit description at depth 32808

Fix $x=s$. The five negative coordinates are $(x,-x,x,0,0)$ and
$(x,0,x,0,0)$ respectively. For either $\Delta\in\{1,2\}$ the rest
of the image is one affine space of dimension eight, given by

$$
V_0=0,\quad V_3=-x,\quad U_0=V_6+\Delta,
\qquad V_6,V_9,\ldots,V_{27}\text{ free}.
$$

For $j=3,6,\ldots,27$ one has $U_j+V_j=0$ except for

$$
U_9+V_9=x,\qquad U_{18}+V_{18}=-V_6,\qquad
U_{27}+V_{27}=-V_9-x.
$$

The replay checks these equations on the eight original words and all
their transformed jets. Here is a direct explanation of the image size.

Write $f=et(1+\alpha t+\cdots)$. Negative terms can reach the origin
but no positive offset through 27 in this sector. Their contributions
at zero sum to $-x\alpha$ for U and zero for V. The first positive
term of V has absolute degree 10938, divisible by exactly one power
of three, with $10938/3\equiv1\pmod3$. Thus $V_6$ also receives
$-x\alpha$, and $\Delta$ transforms by e. For a fixed word and
orientation, elementary step k changes $V_{3+3k}$ by $-xc_k$
while fixing all earlier V entries. These eight pivots give every
free tuple exactly once.

For the sum equations, align positive parts at their origins. The
factor $(f/t)^{10935-6561}$ equals 1 through offset 27 because 4374 is
even and divisible by 2187. Each positive part thus transforms by
$P(t)\mapsto eP(f)$ through this cut. Initially their sum is
$-P_B(t)^3-xt^{27}$ through 27, where $P_B$ denotes the positive
part at the B origin. The equality persists since $e^3=e$ and
$e^{28}=1$. This proves the displayed equations. Each word therefore
fills both parallel spaces once. There are four words per equal-sign
sector at this depth, giving multiplicity four on all $2\cdot3^8$
points of that sector.

## Reproduction

Run here with Python 3, C++17, pkg-config and GMP. The program uses six
integer ghost processes, the RR5 head table and RR6 input checks.

~~~sh
set -e
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report"
diff -u rows.txt "$tmp/rows"
diff -u expected.txt "$tmp/report"
~~~
