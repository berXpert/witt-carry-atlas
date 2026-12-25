# One square for the last reading

Base `ae76a13c89fe4a5078f43c75cd9e37546a0192fa`. Written proof of a
sufficient criterion and a finite test on the [central tables](../central/README.md).
Use the last numeric reading alone. On ternary words of lengths three
through ten it attains its dimensional ceiling at **43 of 44 internal
cuts** as counted below. The asymptotic hypothesis remains open.

## A bound from fixing two digits

Over a fixed prime field let $f_n=c_n X_n+g(X_1,\dots,X_{n-1})$
with $c_n\ne0$. Write $s_j$ for its scalar rank at cut j,
$N=n-1$, $a=\lfloor N/2\rfloor$, $b=N-a$, $Q=p^a$.
For $1\le j\le N$ the scalar matrix has the same column span as
$[\mathbf 1,G_j]$, where $G_j$ unfolds g at j. Indeed setting the
last digit to zero gives its columns and varying that digit gives the
constant. Thus $s_j\le u_j=\min(p^j,1+p^{N-j})$. The output rank
$s_n$ is one.

Fix the last digit to zero. If N is odd, also fix the middle digit
of g to zero. The remaining input gives the square

$$
M_{x,y}=g(x,0^{b-a},y),\qquad |x|=|y|=a.
$$

Let $c=Q-\operatorname{rank} M$. Then

$$
\begin{aligned}
p^j-s_j&\le\lfloor c/p^{a-j}\rfloor &&(1\le j\le a),\\
1+p^{N-j}-s_j&\le\lfloor(c+1)/p^{j-b}\rfloor &&(b\le j\le N).
\end{aligned}
$$

For the left inequality each row relation at cut j restricts to a
row relation of M after fixing the next $a-j$ digits. For different
fixed strings the supports in the rows of M are disjoint, so every
independent relation contributes $p^{a-j}$ independent relations.

For the right inequality a column relation of $[\mathbf 1,G_j]$
gives a coefficient vector v on suffix strings with $G_jv$ constant.
Projecting away the constant coefficient of the relation is injective.
In the domain of M place v separately in each block
of suffixes beginning with a given $j-b$ digit string. Each extended
vector maps to a constant by M, and disjoint blocks preserve
independence. The inverse image of the constant line has dimension
at most $c+1$, proving the bound.

In particular $c\le p-2$ forces *all* cuts outside $[a,b]$ to be
maximal. Neither conjectured equality at a central cut of the full
numeric vector is assumed.

## Consequence for growth

The scalar ceiling cost in units of $\log_2 p$ is
$$
U_n=\sum_{j=1}^N\log_p u_j
=\lfloor N^2/4\rfloor+\sum_{k=0}^{b-1}\log_p(1+p^{-k}).
$$
Indeed the two regimes meet between a and $a+1$.
Set $\epsilon=(c+1)/Q$. Both bounds imply $s_j/u_j\ge1-\epsilon$.
When $\epsilon<1$, at most $2+2\lfloor\log_p(c+1)\rfloor$ cuts
can have any loss, so
$$
0\le U_n-\sum_j\log_p s_j
\le(2+2\lfloor\log_p(c+1)\rfloor)\log_p\frac1{1-\epsilon}.
$$

Thus $c=o(Q)$ would give scalar cost $\lfloor(n-1)^2/4\rfloor+O(1)-o(n)$
and the [one-half limit](../central/limit.md) for the vector.
Bounded c would give a scalar loss from its ceiling of order $O(1/Q)$.
For just the limit the weaker hypothesis $\operatorname{rank}M=p^{a-o(n)}$
already suffices by the central criterion.

One possible test uses any integral lift of M. If the determinant is
nonzero, then $c\le v_p(\det M)$. Row elimination modulo p can be
lifted to integer row operations with determinant prime to p, leaving
c rows divisible by p. Hence even a determinant divisible by p can
give useful bounds. Its valuation depends on the choice of lift.

## Measurements

Here entries are lifted to 0, 1, 2. The ranks include the final one.
The fixed square of length six has a defect that disappears in the
unrestricted scalar. At seven a left kernel vector survives because
it sums to zero. The [replay](check.py) verifies both kernel vectors
explicitly and uses fraction-free integer elimination for determinants.

| n | Q | c | Determinant valuation | Scalar ranks |
|---:|---:|---:|---:|---|
| 3 | 3 | 0 | 0 | 3, 2, 1 |
| 4 | 3 | 0 | 0 | 3, 4, 2, 1 |
| 5 | 9 | 0 | 0 | 3, 9, 4, 2, 1 |
| 6 | 9 | 1 | 1 | 3, 9, 10, 4, 2, 1 |
| 7 | 27 | 1 | 2 | 3, 9, 26, 10, 4, 2, 1 |
| 8 | 27 | 0 | 0 | 3, 9, 27, 28, 10, 4, 2, 1 |
| 9 | 81 | 0 | 0 | 3, 9, 27, 81, 28, 10, 4, 2, 1 |
| 10 | 81 | 0 | 0 | 3, 9, 27, 81, 82, 28, 10, 4, 2, 1 |

Run `python3 research/chapter16/late/check.py /tmp/table14-` with the
same lexicographic tables as the central tests. [Output](results.txt)
lists n, Q, c, valuation, determinant unit modulo three, all scalar
ranks and the cost deficit in units of $\log_2 3$.
