# The four-thirds obstruction on a whole tree of unit pairs

Cycle 30 · Base `00cc959a1a4ec78aa3c07050770d78cf041bdea3`.
[Entry classification and tests](entries.md) · [Replay](trees.py) · [Output](results.txt)

**A necessary polynomial identity bounds the number of effective
steps, even when the run itself has no length bound.** It applies to
both the [zero before the last digit](../roots/README.md) and
[short windows](../converse29/README.md). All arguments here are
on paper for genuine ternary words before a first exceptional zero
in the [growth induction](../../../exploration/growth.md).

Let $v$ end in a unit with $x=d(v)$ and $3e(v)=4x$. Write
$\ell=\operatorname{lc} B(v)$. For either $v0p$ or $v0pab$ to be
high, the [boundary test](../converse29/README.md#zero-before-the-last-unit)
requires
$$
 o(B(v)^3-\ell A(v)^4)\ \ge\ 4x+x/3.
$$
Here and below the letters following zero are units. The test
follows because an earlier mismatch gives a delayed order below
$13x/3$ in the first case, and a lone cube below $14x$ at the
last delay in the second. We address $v$ whose preceding digit is
also a unit. A lone unit after zero can have ratio $4/3$ only via
a [rising equal pair](../converse/README.md#a-zero-followed-by-units)
at $9/8$, a separate question.

## The state to follow

For a unit-ending word $z$ with $d(z)=m$, $e(z)\ge2m$, put
$$
 M=A(z),\quad \tau=[t^{2m}]B(z),\quad D=B(z)-\tau M^2.
$$
Call this a state when $o(D)=9m/4$. Write $m=4k$,
$\alpha=\operatorname{lc}M$, $\beta=\operatorname{lc}D$.
If $\tau\ne0$, $z$ is a tie with delayed digit $\tau$.
If $\tau=0$, $D=B(z)$.

Every $v$ in our scope comes from a tied state by appending
$\tau$. Indeed the [unit transitions](../../../exploration/growth.md#simultaneous-induction)
force cancellation and $e(v)=3m$, $x=9m/4$. Here $A(v)=D$ and
$B(v)=M^3+O(t^{4m})$, so $\ell=\alpha$. The necessary test becomes
$$
 j=o(D^4-\alpha M^9)-36k\ \ge\ 3k. \tag{1}
$$
We call $j$ the excess. Below we even exclude $j\ge k$ at many nodes.

## Two kinds of pair

Weights are in units of $k$ with $O(r)$ denoting order at least $rk$.
Append units $a,b$, denoting the new values by a subscript 1.
Write $c=\tau-a$, $N=cM^2+D$. Then $d(za)=o(N)$,
$e(za)=12k$, $d(zab)=12k$. The unit formula and growth give
$$
 M_1=M^3+aM^4-bN^2+O(18),\qquad
 B(zab)=N^3+O(32).
$$
Indeed $C(z)=M^3+O(18)$, and at $za$ the comparison with $N^3$
reaches weight 36. The remaining [unit corrections](../unitstates/README.md)
at that last step start at weight 32 or later, and at least 36
if $c=0$. Thus $\tau_1=c$.

- **Delayed first digit**, $c=0$. Then $D_1=D^3+O(36)$.
  This pair preserves (1) in both directions by cubing, since
  $M_1=M^3+O(16)$. The resulting state is untied.
- **Fast first digit**, $c\ne0$. Expanding $B(zab)-cM_1^2$ gives
  $$
    D_1=D^3+c(a-b)M^7+bM^5D+O(30).
  $$
  In particular $o(D_1)=27k$ and the resulting state is tied.

Both steps preserve the two leading signs and triple $k$.
The [three-unit test](../converse/README.md#three-units) also
explains why these states recur when stripping pairs. The finite
replay explicitly checks the stripping assertion on its atlas.

## A principal-part test

Let $t_0$ be the monic fourth root of $\alpha M$. It exists uniquely
by successive coefficients after removing $t^{4k}$, since four is a
unit. Use brackets for the strictly negative powers of $t$. Define
$$
 S=[1/t_0],\qquad X=[1/t_0^2],\qquad Y=[\beta D/t_0^{10}].
$$
Their pole orders are $k,2k,k$ respectively, all monic. Form the
square **before** dropping regular terms. The equality $S=Y$ is
equivalent to $j\ge k$, since raising the unit $\beta D/t_0^9$
to the fourth power preserves the order of its first deviation from
one. For $j<k$, $S-Y$ has pole order $k-j$.

Write $F$ for cubing, acting linearly on principal parts. The
[ordinary matrix recurrence](../resonance30/README.md) extends to
this smaller excess, even for a single terminal unit. In our sign
convention let $q=a-bc^2$. Then
$$
 S_1=FS,\qquad
 \binom{X_1}{Y_1}=
 \left(FI+\alpha\binom{1}{\beta c}
 \begin{pmatrix}q & b c\beta\end{pmatrix}\right)\binom{X}{Y}.
 \tag{2}
$$
Indeed $M_1/M^3=1+qM+bcD/M+O(6)$ by the pair calculation.
In the inverse square root the linear coefficient is $-1/2=1$
in the field. Multiplying by $t_0^{-6}$ gives the first matrix
row, using $t_0^4=\alpha M$. The relative error in replacing
the new fourth root by $t_0^3$ has weight at least four. This
suffices for both $S_1$ and $Y_1$, whose poles have weight three.
Dividing the displayed $D_1$ by $\beta t_0^{30}$ gives the
second row. At $c=0$ only $X$ receives a correction.

## Why an obstruction persists forever

The two principal parts $X,Y$ are independent over $\mathbf F_3[F]$.
All their iterated cubes have distinct leading pole orders
$2k\cdot3^i,k\cdot3^i$. For a match $S_n=Y_n$ after $n$ pairs,
the bottom row of the matrix product must satisfy
$$
 F^n S=Q(F)X+P(F)Y
$$
with $P$ monic of degree $n$ and $\deg Q<n$.
Consequently a first mismatch $0<j<k$ excludes **all** later
matches unless
$$
 k-j=k/3^r\quad\text{or}\quad k-j=2k/3^r,\qquad r\ge1. \tag{3}
$$
Indeed subtract $F^nY$ and compare leading poles.

For the exceptional orders use the entire principal part. Cube
the residual $S-Y$ and subtract multiples of $X$ then $Y$ to
cancel poles at $2k$ and $k$. Repeat. At any stage a larger pole
than the next available one is a permanent obstruction. To see
this, divide the proposed identity by $F^n$ in the space allowing
fractional exponents. In decreasing order the only available
leading poles are $2k/3,k/3,2k/9,k/9,\ldots$ and all are distinct.
Every coefficient subtracted is forced. A nonzero obstruction
disproves every finite identity, including those with fewer steps.
A zero residual alone need not supply digits giving the required
matrix product.

If $S=Y$ initially, no continuation **containing a fast step**
can match. Discard the initial delayed step if present, since
$S_1=Y_1$ there. Starting with a fast step, independence forces
the bottom row of the product to be $(0,F^n)$. Evaluate the matrix
polynomials at $F=-\alpha a$ for that first pair. Its matrix
annihilates $(1,\beta c)^t$ because $q+bc^2=a$. The forced row
cannot annihilate it, since $c\ne0$. This proves the assertion.
A delayed step produces an untied state, so even if (1) holds at a
tied state, no later tied state in its tree can pass.

These are necessary tests. They leave unrestricted new entries and
the stronger match (1) open. No exceptional-zero conjecture is used
to propagate a tested safe entry solely by units.
