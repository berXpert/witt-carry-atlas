# From the child window to actual parent histories

Base `45377255f85c452803039c3a5f87e2ad00fbd7cc` ·
[Forecast](prediction.md) `d68e81f` · [Graph checks](sources.txt) ·
[Parent counts](fibers.txt)

At $(486,972)$ keep the trigger $s$, the oriented sum $g$ through
728 and discrepancy $E$ through 1214. There are **422** child windows.
They determine the first parent response through 404 and constrain the
second through 728. Exactly **396** windows give one parent pair to
these precisions. The other **26** give two. These count distinct
windows equally, irrespective of how many histories realize each.

The [differential rule](differential.md) selects the actual parent
from these candidates by examining the child a little further.

## Recovering the jets

Let $A,B$ be the parent responses, $a,d$ the child's, and $b=\pm1$
the incoming digit. The [Lean result](../formal9/README.md) gives
$$
 A_i=s[E+g^2]_{3i}\quad(0\le i\le404),\qquad
 B_j=s g_j + b[A^2]_j\quad(0\le j\le728).
$$
The first formula uses g only through $1212-486=726$. The second
needs A only through $728-324=404$. These formulas work in the
observed parameter. On this domain the two parent jets themselves
are invariant. Indeed the child inputs are invariant by their
[sparse support](../tripling/README.md), and b is unchanged by a
change of parameter applied to a given history.

For each child window [fibers.py](fibers.py) keeps exactly the
digits that occurred and constructs the parent jets, verifying the
independently measured parent coefficient at 648. The 26 ambiguous
windows realize both digits. Their parent B values first differ at
648, and the entire difference is a scalar multiple of $A^2$ through
728. There are 224 distinct parent pairs overall and 76 distinct
first responses at this precision. These statements concern jets.
They do not identify complete words or distinguish leading zero runs.

## Which paths can reach the tie?

Use the [safe unit table](../../../lean/WittCarryAtlas/Ternary/RunTransitions.lean),
[scale identities](../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean)
and [low-end facts](../../../lean/WittCarryAtlas/Ternary/SixDivides.lean).
The safety argument below is needed to apply these to an arbitrary
word ending at this tie. All references to vertices use the
[archived graph](../spectra/README.md) with 244 denoting overflow.

1. The tie ends in a unit. A zero-ending parent would have second
   order greater than twice its first and would double its first
   order on a unit, requiring depth 243. No such vertex exists.
   For a unit-ending parent the only branch producing a tie is
   equality $2e=3d$, hence the parent orders are $(324,486)$.
2. If the grandparent ends in zero it must have depth 162. Its
   scale P must equal the parent's Q, namely 486. Therefore the
   preceding word has second order 162 and zero successor of depth
   162. The graph has no such edge. The empty word is also excluded
   by its small scales. For a unit-ending grandparent the unit
   table forces first order 162 and second order at least 324.
   In case of equality the next digit must decline cancellation.
   In particular the grandparent is at vertex 1095.
3. Every incoming unit there has source $(p,162)$, itself reached
   only by a unit. A source with $p<108$ gives second order
   $3p<324$. At $p=108$ the next word is tied, and at $p>108$
   it has second order strictly greater than 324. Both unit digits
   work for all seven retained vertices.
4. [sources.py](sources.py) reverses eight more steps. None admits
   a zero edge. The frontier now consists exactly of the 118 states
   reached from the root by zeros. No unit leads to depth one and
   a zero leading there must start there too. Thus all histories
   are $0^n$ followed by eleven units. Conversely, at each n the
   256 eight-unit prefixes split into 176 with $p=108$ and 80 with
   $p>108$. The last three units admit four or eight choices
   respectively, giving $176\cdot4+80\cdot8=1344$ ties.

By the [sparse recursion](../support/README.md), initial zeros do
not change the early lists, including the test for the declining
digit. Thus the same 1,344 suffixes apply at every n. This promotes
the [third-scale census](../tripling/README.md) for the early windows
and signed contact to all lengths. Coefficients after those windows
require the separate [orbit calculation](../orbits/README.md).

## Safety through second order 972

The [previous argument](../minimum/README.md) excludes exceptional
entrance depths $p<96$. By [shape and persistence](../../../lean/WittCarryAtlas/Ternary/FirstException.lean)
any remaining unsafe history must contain a unit-ending tie
$(p,2p)$, p even, followed by a unit to $(3p,3p)$, then a zero
to first depth $t$ with $2t\ge9p$. Also $9p\le972$.
The graph leaves only 96, 100, 104 and 108.

[check.py](check.py) uses the [backward traversal](../depth/README.md#why-the-search-covers-all-lengths)
separately for p equal to 100, 104 and 108. It measures the zero
successor of every candidate unit edge before reuse. Inclusive cutoff 485 covers $9p/2-1$ for all four.
The [finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
still use eleven rows since the first omitted weight is 486, scale
243 and modulus 729. The coefficient key fits three bytes and
convolution sums fit signed integers with at most 486 products of
a residue and a trit.

For the [terminal request](safety.cpp) in these three runs, the source is safe by the
earlier bound since $2p\le216$, and unit-ending because it is tied.
For its responses U,V, a unit b gives
$$
 A'=V-bU^2,\qquad B'=U^3+bU^4+O(t^{9p/2}).
$$
Indeed [the auxiliary bound](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
applies with $P=3p$, and all remaining terms of the
[unit formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
have order at least $5p$. To preserve the comparison of the first
order x with $3p$ read through $r=\min(x,3p)$. When $x=3p$, the
zero reads $A'+B'$ and we take r equal to its observed first order.
Both cases require U through $r-p$ and V through r. A change of
parameter preserves these order tests. Failure to resolve strictly
below $9p/2$ aborts the calculation. See the [replay](expected.txt).
These finite graph arguments are outside Lean.

### The remaining entrance at 96

The [earlier screen](../twelve/README.md#one-predecessor-class-for-the-exceptional-zero-and-the-rise)
leaves only vertex 917 before the tied word of depth 96. Vertices
943 and 945 do not reach equality at 288. At 917 only the two
repeated units can do so. Direct traversal from the tie stopped
without a certificate. Splitting off the other three depths and
moving the terminal test to the zero edge into 917 reduces the
precision needed in the higher rows.

Let R be the source of that edge, $x=48$, and write $C,D$ for
the responses of $R0$. The graph gives $d(R)=x$, $e(R)\ge2x$
and $e(R)\le183$, so R is safe. Also $Q(R)\ge2x$. For a unit
ending this follows from the orders. For a zero ending the script
checks both orders of every predecessor are at least x. Now
$C,D$ have orders $x,3x$. By [Safe.shift_aux](../../../lean/WittCarryAtlas/Ternary/GapScale.lean)
through $9x-1$ the auxiliary coordinate at $R0$ is $B(R)^3$.
The four required inequalities are $2(9x-1)<9Q(R)$ and
$9x-1<9d(R),9d(R0),3e(R0)$.

For unit b put $Y=A(R0b)=D-bC^2$. Up to order $9x$ exclusive,
the next unit gives
$$
 A(R0bb)=B(R)^3+bC^4+C^5-C^7-bC^8+bC^2D^2-C^4D-bY^2,
 \qquad B(R0bb)=Y^3+bY^4.
$$
The first identity uses the unit update at $R0$. The second
uses the preceding tie expansion at $R0b$, whose orders are
$(2x,4x)$ because its second response begins with $bC^4$.
The crossing test therefore needs only C through $r-3x$,
D through $r-2x$ and $B(R)$ through $\lfloor r/3\rfloor$,
where r starts at $6x$ and increases to the latest observed
first term after a zero on either equal branch. For instance
$Y^2$ needs Y only through $r-2x$ since Y starts at $2x$.
[vertex.cpp](vertex.cpp) reads actual rows and uses the expansion
only to justify the backward requests. The graph lower bound
$e(R)\ge96$ suffices in the zero-edge precision rule.
This handles $e(R)>96$. For $e(R)=96$, [two shorter precision
requests](precision.md) use the preceding depth, 24 or 32. They
give maxima 375 and 312 respectively, below both 378 and 432.
For p equal to 100, 104 and 108 the respective maxima are
325, 377 and 361. This closes all four safety tests.

## Direct check of the new contact examples

The [support calculation](../support/README.md) found four ties at
the next scale whose comparison slots all vanish. [verify.cpp](verify.cpp)
evaluates the eight **final words** themselves via the [integer ghost
engine](../../../exploration/fast_suffix.cpp), independent of the
precursor reduction but using the same arithmetic implementation.
Through $1296\cdot243+36\cdot243=323676$ there are fewer than
$2^{19}$ slots. With 24 digits and two padding slots each packed
convolution coefficient is bounded by $2^{19}3^{52}<2^{128}$.
After stripping the orders of A and B, direct multiplication computes
$B^7-\beta A^8$ relative to order $8d$ for the matching sign
$\beta$. The [columns](verify.txt) are word, d, e, first A trit,
first B trit, J, residual trit and absolute intersection order.
Trit 2 represents $-1$. Opposite signs have no excess.

## Replay

Use Python 3.9+, C++17 and GMP with assertions enabled. From here,
give the recursive safety check a 64 MiB stack on Linux. On macOS
the script sets the executable stack size at link time.

~~~bash
set -eo pipefail
(cd ../twelve && python3 -B screen.py | diff -u screen.txt -)
(cd ../twelve && python3 -B unit.py | diff -u unit.txt -)
python3 -B check.py | diff -u expected.txt -
python3 -B sources.py | diff -u sources.txt -
python3 -B fibers.py | diff -u fibers.txt -
python3 -B differential.py | diff -u differential.txt -
bash verify.sh | diff -u verify.txt -
~~~

The parent count consumes the raw unit-word census in the orbit
study. Regenerate that census separately for an end-to-end check.
