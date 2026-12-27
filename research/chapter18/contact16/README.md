# The record ratio repeats indefinitely

Base `42fbe51b15cd573f9f7675d1b48250d24b95b954` · [Forecast](prediction.md) `d0a2e52` · [Certificate](proof.py) · [Output](expected.txt)

**For every $n\ge0$ take the tie**
$$
 11121\,(2211)^n\,112112121222 .
$$
Append `0122011` then `00cc` for either unit c. At slope $8/7$
the matching contact satisfies
$$
 \boxed{J/d=1102/45927.}
$$
This research proof with finite polynomial checks works for all
28 prefixes in the output, counting overlaps between families.
It gives neither a uniform upper bound nor unbounded growth.
It uses the earlier [sparse support](../support/README.md),
[pair windows](../realize/README.md#two-unit-steps),
[two-pair formula](../contact14/README.md#two-pairs-at-once)
and [transfer](../contact11/README.md).

## Moving the test to the start of the suffix

Write p for the scale at the cut immediately before the twelve
digits, $p=3^{(\ell-1)/2}$ for prefix length $\ell$. For the
displayed family $p=9^{n+1}$. The final tie has trigger 2,
$m=729p$, $D_{\rm final}=243p$, $d=1134D_{\rm final}$.
Sparse silence persists by the [three initial checks](../contact15/README.md#what-repeats)
and Cayley–Hamilton. We repeat those checks for each prefix.
It remains to show the first nonzero offset is $51p$, since then
$J=27D_{\rm final}+51p$.

At any scale u use $T=t^u$, strip the two orders $2u,4u$
(as lower bounds), and write the series as
$A=x+TC$, $B=\beta+TD$, with $x=\pm1$. C and D are Laurent
series with orders at least $-u/3$. The letter D here denotes
a series. For digits a,b define
$$
 Z=D+axC-aTC^2,\qquad Y=\beta-a+TZ.
$$
The centered pair at the next scale is, modulo $t^{3u}$,
$$
 C'=C^3+T^{-1}(aA^4-bY^2)+TA^5,\qquad
 D'=Z^3+bTY^4.
$$
This follows from the pair windows by subtracting the new constants
$x,\beta-a$ and dividing by $T^3$. The scale increases by three.

At $u=81p$ the last two pairs are `1222`, with entering $\beta=-1$.
Put $R=xC$, $S=-D$. In these centered variables the two-pair
formula reads
$$
 L=x(S+T(-R^2+RS+S^2))-R^3+(R+S)^{27}.
$$
Only coefficients at offsets $0\le r\le51p$ are interpreted.
Negative powers are retained for algebra. In [proof.py](proof.py)
`suffix` substitutes the four preceding pairs in reverse order.
The result $L_x(T,C,D)$ at scale p has 22 terms through relative
degree 51. The entering $\beta$ is 1. Integer ghosts at the
prefix through $6p$ give
$$
 [L_x]_{[0,51p]}=-x t^{51p}
$$
for each listed starting prefix. The largest has 13 digits,
so the packed product bound $2^{14}3^{32}<2^{128}$ suffices.

## Why insertion keeps the first term

Pull this same polynomial back over `2211`, which preserves x
and $\beta$. Subtract $L_x^9$ at the old scale. **Only 15
monomials remain through relative degree 459.** They depend
only on the first three nonconstant slots of each input. This
is the key cancellation. We never assume that a whole response
is a ninth power.

Here are the exact truncation checks in the certificate.

* In units of u a term $T^i C^j D^k$ has lower bound
  $h=i-(j+k)/3$. Discard it only when $h$ exceeds the
  current bound b. On pulling back, b triples.
* For either positive exponent $e=j,k$, changing that variable
  by an error of relative order a affects the term only from
  $h+(a+1/3)3^{v_3(e)}$ onward, by Frobenius. For every retained
  monomial `pull` checks this exceeds b at $a=1$ before using the
  pair formulas. The same check covers the input ghost truncation.
* For the difference, `check_cycle` checks the inequality at
  $a=-1/81$, $b=459$. Thus only the slots at relative powers
  $-1/3,-1/9,-1/27$ can matter. A missing slot is zero.
  Evaluate these polynomials with exponents multiplied by 27
  to avoid fractions. The difference vanishes through 459
  on each visited state. The slot recursion is closed on the
  first four entries including constants. Each prefix visits
  three distinct states before a repeat.

Consequently the next nonnegative window is precisely the ninth
power of the old window. The first offset multiplies by nine
and its coefficient stays fixed. The proof iterates even though
higher coefficients can differ.

## Why there are two extra matches at eleven

The twelve images from nine leave prefixes `12211111211` and
`12211121211`. These insert `2211` **after the first digit**
of `1111211` and `1121211`. Group $L_{-1}$ by its explicit
T exponent i. For all four prefixes the only nonzero group
readings in the window are as follows, in trits.

| Offset | i=0 | 27 | 51 | 54 | 78 | 81 | Sum |
|---|---:|---:|---:|---:|---:|---:|---:|
| $27p$ | 2 | 2 | 0 | 2 | 0 | 0 | 0 |
| $45p$ | 1 | 0 | 0 | 0 | 0 | 2 | 0 |
| $51p$ | 2 | 0 | 1 | 0 | 2 | 2 | 1 |

The same placement twice on the two level-eight seeds `11i21`
gives the earlier [controls](../contact15/comparison.txt) at
$p=729$. Here the first failure at $4374=6p$ comes entirely
from $C^{729}$ in group zero, reading coefficient 2 at degree
6 of C. All other groups miss this offset. Sparse silence alone
does not prevent that early term.

## Replay

From this directory use Python 3.9+ with assertions, C++17 and GMP.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/ghost16
python3 -B proof.py /tmp/ghost16 | diff -u expected.txt -
~~~
