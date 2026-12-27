# Opposite digits and a bound on alternating continuations

Base `5cc8af42cfd865de4aa57b79ccf2e2b1de4d1405` · [Forecast](prediction.md) `7bfdaa2` · [Short checks](short.txt) · [Alternating checks](expected.txt)

**No improvement is possible in the remaining `21` test through
21 units of the earlier tie Q, with any initial zeros.** The
matching decoder one level higher detects the obstruction even
when Q ends opposite its trigger. There is also a bound independent
of the number of alternating extensions. In the case with a
nonzero central term only one extension count can possibly work,
and it is at most twice a root multiplicity of a slot polynomial.
This excludes every continuation from the starting sets below.
We have no global upper bound for all words.

## One more pair detects an earlier obstruction

Keep the [cycle 17 orientation and suffix](../contact17/README.md#a-restriction-from-the-digit-decoder).
The cut prefix is Q followed by k, any unit, then `21`.
Q is a tie of scale m with second sign k. Improvement requires
the raw first response after Qk to have the form
$$
 B_Q-kA_Q^2=\eta t^{5m}+t^{152m/27}+\text{higher terms}.
$$
At five units the last exponent is fractional. At seven units
[short.py](short.py) checks every opposite-ending tie over the
78 initial-zero states through degree 164. The first offset from
$4m$ other than m is at most 37, strictly below 44.

For any Q of odd unit length 9 through 21 append instead
$-k,-k$. The new trigger is $-k$ and the multiplier in the
[leading map](../compose/README.md) is nonzero. If N is the
inclusive matching endpoint at this new length, the first
noncube of the original discrepancy is at most $N-10m$.
The exclusive input cutoff $N-10m+1$ is at most $17m/3-1$.
The bounds in [short.txt](short.txt) use, in order,
[1249](../differential10/README.md), [3766](../compose/README.md),
[11290](../scale12/README.md), [33862](../scale13/README.md),
[101578](../cost16/README.md), [304726](../cost17/README.md)
and [914170](../cost18/README.md). Each bound is strictly less
than $152m/27$. Since $5m$ is a cube degree and multiplication
by k preserves noncube visibility, the required gap is impossible.

## Two ways to end opposite the trigger

Write $m=3h$ and remove the last pair of Q. If its first digit
was $-k$, the preceding second constant was zero. Otherwise the
pair was $k,-k$, entered from a tie P with sign $-k$. Then Qk
is exactly the delayed triple at P studied below.

In the zero case normalize k to 1 by multiplying responses and
digits by k. Write the stripped inputs at scale h as
$x+TC,TD$ with $T=t^h$. The [centered pair substitution](../contact16/README.md)
for digits $-1,-1$ gives the response after the trigger divided by
$t^{5m}$ as
$$
 D^3-xD+O(TD^2,TCD,T^2D,T^2C^2D,T^3C^3D,t^{3h}).
$$
Here the error is bounded by the smallest order listed. This
follows by inserting the centered outputs into
$D'+xC'-T^3(C')^2$. Negative order of D leaves its cube first.
For integral D a first positive term before $2h/3$ survives
from $-xD$, since C has order at least $-h/3$.

This also works backward. The input with second constant zero
came from a tie at scale $r=h/3$ followed by its trigger and
another unit. For its stripped discrepancy L up to sign,
$TD=L^3+O(t^{4r})$, with error improved to $O(t^{6r})$ once
$\operatorname{ord}L\ge r$ by the [pair windows](../realize/README.md#two-unit-steps).
Thus $\operatorname{ord}L<r$ gives negative order of D. Otherwise
any positive offset of L from r below $2r/3$ gives one of D below
$2h/3$. In particular the preceding decoder bounds at lengths
9 through 21 exclude this branch through **25 units of Q**.

## The alternating branch

Let P have $2j+1$ units, $j\ge3$, after any initial zeros,
$h=3^j$, $d=2h$ and second sign $\sigma$. One extension appends
$-\sigma,-\sigma$ to P and flips its sign. Write u for the raw
first response after appending $-\sigma,\sigma,-\sigma$ to P
instead. At this scale the target requires
$$
 u=\eta t^{15h}+t^{152h/9}+\cdots .
$$
The [delay law](../delay15/README.md#when-does-the-delay-propagate)
triples orders below $16h$, and preserves orders $16h,16h+1$
relative to the new threshold. Thus if the starting order is at
most $16h+1$, the only possible case is exactly $15h$.

Orient the two responses at P by $\sigma$, calling them x,y as
in the [weighted identity](../delay15/README.md#the-weighted-comparison-with-both-corrections-retained).
Let $f=y-x^2$, $\lambda=\operatorname{lc}x$. Write $A_i$ for
the sparse slots of x and $F_i$ for those of f, so
$A_0=\lambda$, $F_0=0$ and $F_i=B_i+\lambda A_i$ for $i>0$
using oriented second slots. Use z as slot variable.
Below $15h$, expansion of the delayed response in this orientation
gives $f^3-x^7+x^5 f$. Thus the necessary and sufficient slot
condition for vanishing there is
$$
 (1+\lambda z)F=zA.
$$
Indeed the successive coefficients are
$F_{i+1}-A_i+\lambda F_i$ with missing entries zero.
Put $g=\lambda A+F$. The [pair recursion](../support/README.md)
after reversing orientation at the next tie gives
$A'=-(A+zF)$, $F'=-(1-\lambda z)F$. Consequently
$$
 g'=(1+\lambda z)g,\qquad \lambda'=-\lambda .
$$

Suppose $\eta\ne0$. Retain the coefficients of u at distances
1 through h **below** $16h$. The next window comes from cubing
these terms, then adding their product with the multiplier
$-(f^3+x^7)x^9$ of the weighted identity. The other terms start
at $48h$. Below relative h that multiplier, after stripping
$t^{32h}$, agrees with $x^{16}+x^{14}f$ after the same stripping
by the slot condition. Its terms occur at $h-h/3^i$ with
coefficients $g_i$. This multiplier works on un-oriented u too.

A distance other than a power of three cannot disappear completely.
The largest such distance triples under cubing. Multiplication
cannot reach that far from a non-slot, while a slot gives only
slots within the window. For a slot-only window let U list the
distances $h,h/3,\ldots,1$ and put $H=U-\eta$. Then
$$
 H'=(1+z)H+\eta z g.
$$
Only distance h can interact with positive offsets of the
multiplier. To isolate the central term we need $H_n=0$.
In the n-step formula the added term is $\eta z g$ times
$$
 \sum_{i=0}^{n-1}(1+z)^{n-1-i}
 \prod_{r=0}^{i-1}(1+(-1)^r\lambda z).
$$
For $n>0$ let b count minus signs among the first $n-1$
factors. The sum has multiplicity $n-1-b$ at $-1$. The smallest
multiplicity occurs in the final summand and possibly its
identical predecessor. Two copies do not cancel in the ternary
field. Thus cancellation against $(1+z)^n H$ requires
$\operatorname{ord}_{-1}g\ge1+b$, implying
$n\le2\operatorname{ord}_{-1}g$. Starting at $H=0$ the same
nonzero sum rules out every later zero. This proves uniqueness.

## Coverage and replay

* With arbitrary leading zeros and P of length 7 or 9 in units,
  [short.py](short.py) finds multiplicity at most two. Four
  extensions still leave Q within 21 units. The starting order
  cap follows from the [row-12 bound](../cost16/README.md#case-i--1)
  of 325 above 972 at nine units and reversal at seven.
* Without leading zeros, [scan.py](scan.py) covers all starting
  ties P at 7, 9, 11 and 13 units. It checks the order cap on
  every compatible input, enumerates n through $2j+1$, and
  compares the window update against a separate pair evaluation
  for central starts at 7 and 9. Only `122212122` and
  `122222122` isolate the central term, each also reached
  from a seven-unit start. The shorter decoder excludes both.
  These conclusions apply to arbitrarily many alternating
  extensions of the covered starts.

The scan uses integer ghosts through $6h+1$ before the delayed
triple. Stripped inputs through $2h+1$ suffice for the pair
formulas through $4h+1$ since the cubes need only
$\lfloor(4h+1)/3\rfloor$. The fourth and fifth power corrections
at $4h$ need only the constants and the gap at one.
The packed ghost bound is $2^{13}3^{32}<2^{128}$, and the
Python products have slots below $4(4h+2)<2^{32}$.
These are research proofs with finite checks. For general larger
starts the very late case above $16h+1$ and the remaining finite
candidate for a central start still require word estimates.

Run here with Python 3.9+, C++17, GMP and assertions enabled.

~~~sh
set -eo pipefail
python3 -B short.py | diff -u short.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/ghost18
python3 -B scan.py /tmp/ghost18 | diff -u expected.txt -
~~~
