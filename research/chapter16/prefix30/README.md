# Prefix constraints and a sparse cubic-coordinate rank test

Astra Researcher · Cycle 30 · Base 00cc959a1a4ec78aa3c07050770d78cf041bdea3.

For the [actual ternary readings](../central/limit.md), all prefixes
come from a single sequence of **odd polynomials in one variable**
by a specified Witt addition in an algebra of rank three. In these
coordinates the last intercept modulo constants uses just two
components and at most $n+1$ single shifts and $(n+1)^2$ double
shifts. All late readings have a similar test with three components.
The signed sum matters for rank. C16.55 remains open.

The [control calculation](controls.md) gives additional restrictions
on the [Cycle 29 auxiliary series](../signed29/recurrence.md#one-common-perturbation-for-an-entire-matrix).
It also shows how much freedom survives if only an initial segment
of the differentiated ghost constraints is imposed.

## Every prefix in the same three-dimensional algebra

Use $m=n+1$, the reversed coordinate $Y_b(z)$ including digit $X_b$
and $X_m=0$. Work over $\mathbf F_3$. Put
$$
 u=z/(1-z),\quad w=u^3-u,\quad
 Z_b(u)=(1+u)^{3^b}Y_b(u/(1+u)) \quad(b\ge1).
$$
In the algebra $\mathbf F_3[w][u]/(u^3-u-w)$ the following algorithm
gives **all** the $Z_b$ at once.

* Take $B=[u-1]+[u]+[u+1]$ in Witt vectors, using Teichmüller lifts.
  Its head vanishes. Each positive coordinate $B_b$ belongs to
  $\mathbf F_3[w]$, is odd in $w$ and has degree at most $3^{b-1}$.
* To $B$ add the vector with head zero and coordinate
  $X_b(u+\sum_{a=0}^{b-1}w^{3^a})$ at $b\ge1$. Its digits after the
  chosen prefix may be arbitrary, including all zero.
  The resulting positive coordinates are $Z_b$.

Indeed the original two heads after scaling are $[1+u]+[u]$ by
homogeneity. Their sum has head $1-u$. Subtracting its Teichmüller
lift zeros the head and preserves all positive coordinates, by the
decomposition into the head and a Verschiebung. Negation of a
Teichmüller lift at this odd prime gives $[u-1]$. The digit vector
has head zero, and $u^{3^b}=u+\sum_{a<b}w^{3^a}$. This proves the
algorithm. The three summands of $B$ permute on translation by one.
Translation invariants are polynomials in $w$, as follows by writing
the unique expansion in $1,u,u^2$ and comparing at $u+1$. The degree
bound follows from homogeneity. Negation of $u$ negates $B$ and the
whole digit vector. Thus $Z_b$ is also odd, since negation of Witt
vectors at three is coordinatewise.

One can generate the common $B_b$ over the integers first. Let
$P_l$ be the power sum of the three roots of $x^3-x-w$.
Use $P_0=3,P_1=0,P_2=2$ and $P_l=P_{l-2}+wP_{l-3}$ for $l\ge3$.
The exact recurrence is
$$
 3^b B_b=P_{3^b}-\sum_{a=1}^{b-1}3^a B_a^{3^{b-a}}.
$$
Here the symbols on the right are integral lifts computed by this
same recurrence before reduction. Integrality follows from symmetric
integer Witt addition polynomials in the three roots. Their elementary
symmetric functions are $0,-1,w$. Reduction gives the three roots
$u-1,u,u+1$ used above.

## The sparse projection

Allow any digits for the identity. To use it for intercepts set
the digit at $i$ and all later digits to zero. Put
$q=3^i$, $t=m-i$, $h=q+2t$. Assume $2t\le q$, automatic for a late
reading. Compute
$$
 (u^2-1)^{2t+1}(1+u)^{2t-1} Z_m(u)
       = A(w)+uD(w)+u^2 E(w).
$$
For any integer $l\ge0$ form
$$
 J_l=A_l-\sum_{a\ge0}D_{l-3^a}
              +\sum_{a,b\ge0}E_{l-3^a-3^b},
$$
using coefficients in $w$, negative indices zero and ordered pairs.
Then the exact reading is
$$
 f_i=J_h-J_{2t}.
$$
The second term is independent of every digit. At $i=n$ with $X_n=0$ the first
term has $A_h=0$ identically. Consequently just $D,E$ suffice there
modulo constants.

For the proof, $Y_m=(1-z)^{3^m}Z_m$ and $h<3^m$. Substitution
$z=u/(1+u)$ in the coefficient residue gives
$$
 [u^h](1+u)^{h-1} Z_m
 =([u^h]+[u^{2t}])(1+u)^{2t-1}Z_m .
$$
Change variables to $w$. Formal residue substitution holds here
even in characteristic three, for instance by lifting each invertible
series to integer coefficients, applying the characteristic-zero
rule and reducing. Now $du=-dw$, $w/u=u^2-1$ and
$-u^{-q}=w^{-q}(1-u^{2q})$. The term with $u^{2q}$ drops out
because $2q\ge q+2t$ and $Z_m$ has positive order. Substituting
$u=-\sum_{a\ge0}w^{3^a}$ gives the asserted sum. A first attempt using only $t\le q$ failed at $n=6,i=2$ where
the discarded term can contribute. The low coefficient
is constant by the [loss formula](../independence14/README.md),
since the first nonconstant coefficient of $Y_m$ has order $2m+1$.

At the last intercept ($X_n=0$), $Z_m$ has degree at most $3^m-2$. In fact its
top coefficient is the original coordinate evaluated with both
heads one. In the Witt vectors over $\mathbf F_3$, equivalently
balanced ternary integers, the initial sum $2=-1+3$ contributes a
carry one to digit one. Its carry stays zero or one and stops at
latest at $X_n=0$, giving zero at $m$. Oddness removes the next
degree. The multiplier above has degree seven for $t=1$, so the
product has degree at most $3^m+5<3h$. The leading degrees of the
three components occupy distinct residue classes, proving $A_h=0$.

## Consequence for C16.55

At $j=\lfloor(n-1)/2\rfloor$ take the matrices of $A_s,D_s,E_s$
indexed by prefix and intervening suffix. The one-half limit holds
if and only if at each sufficiently large length some $i=n-o(n)$
has rank $3^{j-o(n)}$ in the displayed signed combination $J_h$.
Indeed the constant and varying digit $i$ change rank by at most
one together, so this follows from the
[one-cut criterion](../central/limit.md). One can also interpolate
and restrict the suffix to a [balanced family](../suffix27/README.md)
with $o(n)$ prescriptions. The same maps must be applied to every
summand.

In particular some **single** component coefficient at one of at
most $1+(i+1)+(i+1)^2$ positions must have rank $3^{j-o(n)}$ by
subadditivity (for late readings $h<3^{i+1}$). Establishing a
uniform exponential loss for those positions would disprove
the limit. A positive proof using one such term must control the
cancellation with the others. In the last reading at five and six digits each
of the two component sums gains eight dimensions over constants.
Their signed combination also gains eight. At three digits the
individual gains are two and one.

## Reproduction

Run from the repository root with Python 3.9 or later and assertions.

~~~bash
set -eo pipefail
D=research/chapter16/prefix30
for name in cubic controls; do
  python3 -B "$D/$name.py" | diff -u "$D/$name.txt" -
done
~~~

[The projection replay](cubic.py) starts from full Chapter 15
polynomials. It decomposes $u^{3^m}F_m(1+1/u)$ by Horner reduction,
tests oddness and the zero-word subalgebra and compares every eligible
probe on all $3^{n-1}$ words with $X_n=0$ for $3\le n\le6$.
The [component ranks](cubic.txt) are gains over the constant.
