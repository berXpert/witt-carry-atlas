# Composing unit pairs on discrepancy classes

Base `6263f188bccfc48646ea890db2fa3ec03599095c` · [Pair prediction](prediction.md) · [Zero-prefix prediction](zeros-prediction.md)

**A genuine unit pair shifts the class by a cube monomial, with a
coefficient fixed by the digits and two leading trits.** The shifts
compose. A wider window also sees terms hidden by a zero coefficient.
This distinction matters at depth 1458.

For any number of initial zeros followed by thirteen units giving
orders $(1458,2916)$, let s be the leading sign of the second
response and d the final digit. Then
$$
 d=s\quad\Longleftrightarrow\quad [E]\ne0\text{ in }H^1(C_{3767}).
$$
The inclusive E endpoint **3766** is sharp given only s and the
class. This family does not presume a classification of words with
interior zeros. The proof combines the laws below with a finite
calculation. No cost estimate for individual probes is intended.

## One filtered map and its composition

Write $[P]_N$ for P modulo cubes and $t^N$, using the
[complex](../cohomology/README.md) with **exclusive** precision N.
Set $M=3^j$, $j\ge2$. Start after initial zeros, a unit and j unit
pairs. Use A,B for the two responses. By the
[support theorem](../support/README.md), set
$$
 x=A_{2M}\ne0,\quad \beta=B_{4M},\qquad E=\beta B-A^2.
$$
Allow $\beta=0$ to pass through a step without a tie. At a tie this
is the original discrepancy. Append the two nonzero trits a,b. The
new leading data at scale $3M$ are $x,z$ with $z=\beta-a$.
For $0<N\le17M/3-1$ put $\lambda=a x(1+bz)$. Then
$$
 [E_{\rm new}]_{N+10M}=\lambda t^{10M}[E]_N.
$$

This is a chain map on $C_N\to C_{N+10M}$ for each fixed choice
of the leading data and digits. Use $\lambda t^{10M/3}$ in degree
zero and $\lambda t^{10M}$ in degree one. The precision shifts
match since $3\mid10M$ and $\lambda^3=\lambda$. Both maps commute
with truncation. On degree-one classes starting at or above $5M-1$
the induced map also commutes with invertible parameter changes.
Indeed $f(t)^{10M}-t^{10M}$ vanishes below $11M$ by Frobenius
and evenness, so the error is invisible here. The two leading trits
are unchanged since their degrees are even. This naturality claim
is restricted to the indicated filtration.

For another unit pair c,d put $s=z-c$. The intermediate precision
$N+10M$ is below $17M-1$, so both steps apply. Their composite is
$$
 [E_{\rm final}]_{N+40M} =
 ac(1+bz)(1+ds) t^{40M}[E]_N.
$$
Thus the output class can vanish even for a nonzero input, and it
can also survive both steps. Cubic substitution would always kill it.

Both leading trits matter in the full family. The [checks](expected.txt)
give the following omitted-input tests at $M=81$. In each row the
two source classes agree at the stated precision.

| Words | Same trit | Varying trit | N | Pair | First output degree and trits |
|---|---|---|---:|---|---|
| `111212211`, `212111211` | $\beta=1$ | $x=2,1$ | 405 | 22 | 1214 with 1,2 |
| `111112111`, `111112122` | $x=2$ | $\beta=2,1$ | 458 | 11 | 1244 with 2,1 |

The second example allows an untied output. These are necessity
examples for a uniform rule that drops either trit, without a claim
of minimum encoding at every precision.

## Derivation and a wider operation

Let $P=A^2$, $Y=B-aP$, and write Z for the second response after
a. Use X,W for the responses after both digits. Write
$\partial=t\,d/dt$ so $\partial$ kills exactly the cubes on the
truncated ring. Define $h(R)=\operatorname{ord}\partial R$.
The [differential bounds](../differential10/README.md) give
$h(A)\ge3M-1$, $h(B)\ge17M/3-1$ and hence
$h(P),h(Y),h(E)\ge5M-1$.

The stronger window has a direct formula. For $14M<R\le17M-1$,
$$
 [E_{\rm new}]_R=x t^{6M}[aP^2-bY^2]_{R-6M}.
$$
Indeed the [unit identities](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
give
$$
 Z=A^3+aA^4+A^5+O(t^{12M}),\quad X=Z-bY^2,\quad
 W=Y^3+bY^4+O(t^{18M}).
$$
For Z use the auxiliary bound $12M$ proved in the
[extra precision argument](../differential10/README.md#extra-precision-for-z).
For W the intermediate first order is at least $4M$, second order
$6M$, and the scale is $12M$, so
[Safe.aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
reaches $18M$. Now $h(W)\ge17M-1$ and $h(A^5)\ge11M-1$.
Thus $\partial E_{\rm new}=X\partial X$ below $17M-1$.
In this product $X=x t^{6M}+O(t^{8M})$ and $h(X)\ge9M-1$.
Dropping the higher terms of X and the derivative of $A^5$
therefore gives the displayed class identity, since $t^{6M}$ is
a cube. This argument includes $z=0$.

To obtain the leading map, differentiate its inner expression:
$$
 \partial(aP^2-bY^2)=-a(P+bY)\partial P+bY\partial B.
$$
Below $29M/3-1$ the last term vanishes, $-\partial P$ can be replaced
by $\partial E$, and $P+bY$ by $(1+bz)t^{4M}$ using the gap of
$2M/3$. Multiplying by $x t^{6M}$ gives exactly the first formula.

For wider R the refinement is computable from $[E]_{R-10M}$,
$[B]_{R-10M}$ and the cube coefficients of P,B below $R-11M+1$.
In fact $[P]=\beta[B]-[E]$. In squaring P and Y the product of
two cube parts is a cube. Each noncube part starts at $5M-1$ and
each full input at $4M$, giving the two cutoffs by subtraction.
This is a sufficient supplement. The implementation uses complete
P,B through the larger cutoff for simplicity. A square on the
quotient by cubes alone would be ill-defined.

Even the leading data and the whole allowed leading-window class
can lose information. At $M=9$, `12221` and `12222` have identical
$x,\beta,[E]_{50}$. After 12 the leading map predicts agreement
below 140. Their first difference modulo cubes occurs at degree
142, verified by integer ghosts. This example does not assert that
every part of the wider supplement is necessary.

## What fails at depth 1458

Take $M=81$ and two pairs. The leading map reaches exclusive
precision 3698. To reach 3733 use the refined first step at 1303,
then the leading step at scale 243 with shift 2430.
The [short rule](../differential10/README.md) tripled to this depth
selects s if either the class is visible at 3733 or the early
predicate holds. The predicate is $v=-u$, $w=r=p=0$ using the
tripled indices. The [recursion](check.py) counts the following
among all 5504 unit ties without initial zeros.

| Final digit | Predicate | Visible by 3698 exclusive | First visible in [3698,3733) | Still zero |
|---|---|---:|---:|---:|
| $-s$ | false | 0 | 0 | 2702 |
| $-s$ | true | 0 | 0 | 50 |
| s | false | 2056 | 580 | 92 |
| s | true | 24 | 0 | 0 |

All 50 false positives are forced to have zero class by the
factor $1+ds$. The earlier exclusion of opposite digits by the
predicate no longer holds. Conversely 92 matching cases have
a silent intermediate class at 1303 and no exceptional reading.
For example `1111111111111` is a false negative.
For `1111111211222` the first scalar vanishes since $z=1,b=2$.
The refined map gives a first term at 1271, which survives the
second pair at 3701. This explains why one cannot keep extending
the leading formula past its precision.

[Independent ghost checks](final.txt) verify full classes at all
three levels for every one of the 142 errors and nine controls.
They also check the sharp endpoint pair directly.

## Extending the endpoint past both failures

For $N=3767$ the intermediate precision is 1337. The first step
needs P and B through $1337-810-1=526$. [zeros.cpp](zeros.cpp)
uses the [finite transition](../decoder/transition.cpp) to reach
every nine-unit prefix at that cutoff. It tests the first noncube
index i of $aP^2-bY^2$ after stripping $t^{8M}$. The search starts
at $M-1=80$ by the derivative bound, and the corresponding final
index for $d=s$ is $3564+i$. Each choice of a,b admits two choices
of c when z is zero and one otherwise, since $s=z-c$ must be nonzero.
Every such c has one matching d. Opposite d always gives zero
through this window.

The complete [finite-row](../../../exploration/finite-coverage.md#exact-finite-rows)
states after 258 and 259 leading zeros agree. Determinism covers
all subsequent runs. The [histogram](zeros.txt) counts 712,768
matching representatives over zero counts 0 through 258. All are
visible at 3767. For `2111122111111` and `2111122111112`, both
with trigger 1, the classes through 3766 are respectively
$2t^{3766}$ and zero. Thus no derivative or class observation at a
smaller endpoint together with the trigger can separate the pair.

## Replay

From this directory use Python 3 with assertions, C++17 and GMP.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
python3 -B zeros.py | diff -u zeros.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/compose-ghost
python3 -B final.py /tmp/compose-ghost | diff -u final.txt -
~~~

These are research arguments and finite checks. They do not formalize
the operation in Lean or derive a contact bound.
