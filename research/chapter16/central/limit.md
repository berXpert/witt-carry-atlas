# A one-cut criterion for the one-half limit

This is a written reduction for the exact unit-spaced line model.
It gives a necessary and sufficient condition, and an unconditional
upper limit. The needed growth of the Witt ranks is open.

Take all length-n words over a fixed prime field with digits at sites
1 through n and the vector of n numeric reconstruction readings at n+1.
Write $r_j$ for the prefix cut rank. In units of $\log_2 p$ the
[exact cost](../cost/README.md) is
$S_n=\sum_{j=1}^n \log_p r_j$. The full response has cost
$F_n=n(n+1)/2$ in the same units by [independence](../independence14/README.md).
Computing a numeric vector and decoding it into a label are different
operations. The comparison uses linear maps and a single output site.

## The criterion

For $n\ge3$ put $a=\lfloor(n-1)/2\rfloor$ and
$D_n=a-\log_p r_a$. Then the following are equivalent.

1. $S_n/F_n\to1/2$.
2. $D_n=o(n)$, or equivalently $r_a^{1/n}\to\sqrt p$.
3. For each n one can select **one** reading whose matrix of
   prefix versus suffix values at cut a has rank $p^{a-o(n)}$.

The selected reading may vary with n. It must have index $n-o(n)$.
The other central cut gives the same growth criterion.

### Proof

Write $h_j=\log_p r_j$ and $t_j=\min(j,n-j)$.
Moving one digit across a cut changes rank by a factor at most p
in either direction. Indeed a matrix is a horizontal concatenation
of p blocks at one cut and a vertical concatenation of the same
blocks at the next, up to permutations. Thus $|h_{j+1}-h_j|\le1$.
This proves the claim about replacing a by a+1.

Dimensions alone give $h_j\le\min(j,n-j+\log_p n)$.
For $j\le a$, the deficit below j is at least
$\max(0,D_n-2(a-j))$. Summing this decreasing ramp from the
center toward the left gives at least $D_n^2/4$ by integration.
For the reverse estimate use $h_j\ge h_a-|j-a|$ and
$n-2a\le2$. Since $\sum t_j=\lfloor n^2/4\rfloor$, we obtain

$$
\lfloor n^2/4\rfloor-n(D_n+2)
\le S_n\le
\lfloor n^2/4\rfloor+n\log_p n-D_n^2/4.
$$

In particular the upper limit of the ratio is at most one half.
If $D_n=o(n)$ the two bounds agree to leading order. Conversely
a deficit at least $\epsilon n$ infinitely often loses at least
$\epsilon^2 n^2/4$ on that subsequence, ruling out the limit.

For the scalar criterion, let $s_i$ be the rank using only reading i.
Concatenating the n matrices gives
$\max_i s_i\le r_a\le n\max_i s_i$. The cost in log rank is
at most $\log_p n=o(n)$. The triangular formula gives $s_i\le1$
for $i\le a$ and $s_i\le1+p^{i-a-1}$ otherwise. Hence the
maximizing index must be within $o(n)$ of n whenever (2) holds.

## What would suffice

A single scalar minor of size at least $p^a/n^c$ for fixed c at
each large n would prove the limit. Even a factor $p^{\sqrt n}$
lost from $p^a$ is tolerable. The scalar need not have full rank.
At seven ternary digits the last reading has rank 26 where the
whole vector gives 27. A failure of exact equality would therefore
need a separate growth analysis.

## Why triangularity alone cannot finish the proof

Use the identity readings $f_i=X_i$. They are triangular, bijective
and attain output rank n. At an internal cut they span exactly the
j prefix coordinates and the constant, giving rank j+1.
Their cost is $O(n\log n)$ and the ratio tends to zero.
A lower bound for the Atlas must use more of the Witt structure.

## Even the known edges and a dense monomial are insufficient

Here is a more demanding control over the ternary field. For each
$n\ge9$ take $f_i=(-1)^{n+1-i}X_i$ and add just two corrections.
Add to reading five the polynomial
$$
P=(1+X_1X_3+(X_1X_3)^2)(1+X_2X_4+(X_2X_4)^2)
$$
and to reading n the term
$$
(-1)^n X_1X_2 X_3^2\cdots X_{n-1}^2.
$$
These are **synthetic** readings. The map remains triangular and
bijective with the Chapter 15 slopes. At cut two fix digit five to
zero. Varying digits three and four gives all nine dimensions via
the invertible ternary evaluation matrices on powers zero through
two. The first cut follows by restriction. For $j\ge3$ the last
term supplies a quadratic in digit j after extracting its suffix
factor. This raises the rank to at least $j+2$ by the same argument
as [the Witt lower bound](../middle/README.md).

For $5\le j<n$ all later columns are constants plus multiples of
a single prefix monomial. Thus $r_j=j+2$, including the correct
last internal rank. Every cut has rank at most $j+11$, since P
contributes at most nine terms and the last correction one. The
ratio still tends to zero. The [replay](control.py) checks the
ranks for the first two lengths. This control shows why the actual
Witt coefficients between the known pivots matter for the limit.

## A strict result from length ten onward

For ternary inputs the ratio is **strictly below one half for every
$n\ge10$**, whether or not C16.47 is true. This is a statement about
the specified exact tensor model. It does not prove convergence.

Let $P_n$ be the product of the conjectured upper ranks including the
output rank. By the [two regimes](../middle/reduction.md) with
$m=\lfloor n/2\rfloor$, $a=n-m-1$,

$$
P_n=n\,3^{a(a+1)/2}\prod_{k=1}^m B_{n,k},
\qquad B_{n,k}=n-k+(3^k+1)/2.
$$

The desired strict inequality follows if $P_n^4<3^{n(n+1)}$.
For n = 10 and 11 direct integer multiplication verifies this, using
the respective right factors (11,13,21,47,127) and (12,14,22,48,128).
For the induction by two, divide $P_{n+2}/P_n$ by $3^{n+3/2}$.
The result is

$$
\frac{n+2}{n}\cdot\frac{B_{n+2,m+1}}{3^{m+1}}
\cdot\frac{1}{\sqrt3}
\prod_{k=1}^m(1+2/B_{n,k}).
$$

The first two factors are at most $6/5$ and $3/5$, respectively.
For the latter use $2m+5\le3^{m+1}/5$ for $m\ge5$.
Also
$$
\sum_{k=1}^m 1/B_{n,k}
\le 1/11+1/13+1/21+\sum_{k=4}^\infty 2/3^k
<1/3.
$$
Thus the product is less than $\exp(2/3)<2$, as follows for
example from the strict midpoint bound for the integral of $1/x$
from one to two. The normalized quotient is below
$36/(25\sqrt3)<1$. This proves both parity sequences by induction.
The measured ratios at lengths three through nine exceed one half.
The observation concerns a crossing after length nine, without a
claim of monotonicity or a first-ever crossing at ten.
