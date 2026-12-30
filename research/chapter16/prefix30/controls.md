# Which common perturbations survive?

Use the [cubic coordinates](README.md) with the
[Cycle 29 control](../signed29/recurrence.md#one-common-perturbation-for-an-entire-matrix)
adding the same $H(z)$ to $Y_n$ on every word. First impose only
the zero-word symmetry and $K$ levels of a necessary ghost constraint,
holding all earlier rows fixed. We determine the **exact** remaining
control space. Even for any $K=o(n)$, these conditions still allow
an arbitrary matrix on a balanced subfamily large enough for the
one-half growth test. This measures the reach of those necessary
conditions. It does not assert that the actual matrix can be varied.

## Derivatives determine the control space

For any interior index $1\le h<3^n$, the actual row satisfies
$$
 h [z^h]Y_n\equiv
 -[z^h]\sum_{b=0}^{n-1} zY_b' Y_b^{3^{n-b}-1}
       \pmod{3^{1+v_3(h)}}.
$$
Here $Y_0=1+z$ and all earlier rows on the right may be lifted
arbitrarily from their ternary coefficients. Differentiate the
integral ghost equation before reducing. Its pure digit and endpoint
terms contribute nothing inside. Changing a lift by a multiple of
three changes its $3^{n-b}$ power by a multiple of $3^{n-b+1}$,
by repeated cubing. After multiplying the coefficient by $h/3^{n-b}$
the claimed precision follows. Thus all slots are fixed if the
full congruences hold, on every prefix.

By $K$ levels mean these congruences with exponent
$\min(K,1+v_3(h))$. A common change with endpoints fixed preserves
them exactly when $H$ has only exponents divisible by $3^K$.
The zero word further requires that $H$ be a combination of
$$
 R_t(z)=z^t(1+z)^t(1-z)^{3^n-3t},
 \qquad 1\le t\le3^{n-1},\quad t\text{ odd}.
$$
Indeed this is precisely the space of odd polynomials in $w$
of the stated degree after undoing the change of variables, since
$w=-z(1+z)/(1-z)^3$. The old controls supported exclusively at
odd powers cannot even obey reciprocity, since $3^n$ is odd and
$z^{3^n}R_t(1/z)=R_t(z)$.

For $0\le K\le n-1$ the surviving basis consists **exactly** of the
$R_t$ with $3^K\mid t$. These have the required support by Frobenius,
and each has leading monomial $z^t$. Subtract them in increasing
order. No other basis vector can be the next leading term.
This leaves $(3^{n-1-K}+1)/2$ free trits. At $K=n$ none remain.
The full zero-word recurrence in the README supplies the actual values
independently of the derivative description.

## An exponential rectangle even after these restrictions

Put $j=\lfloor(n-1)/2\rfloor$, $q=n-1-j$, and work at $i=n$.
Interpolate the prefix as well as the suffix. For combined monomial
$a=(\beta,e)$, let
$$
 d=3^{n-1}-\sum_{b=1}^{n-1}a_b3^{b-1},\qquad
 T=3d+1-s_3(d),
$$
where $s_3$ denotes ternary digit sum. For $a\ne0$ this $T$ is
exactly its old controlling slot. Indeed $d-1$ has digits $2-a_b$
and the first positive position of $a$ is $1+v_3(d)$.
Adding one to $d-1$ changes the digit sum by $1-2v_3(d)$.

Fix $K=o(n)$ and let $k=\max(K,\lceil\log_3 n\rceil)$.
Use a balanced suffix type with counts differing by at most one,
requiring its last exponent to be two. Write $D$ for its total
drop $\sum(2-e_b)=q+O(1)$ and $b$ for the integer of its drops,
least significant first. Choose $r=\lfloor n/3\rfloor$.
Select prefix rows by
$$
 d=r+3^k x+3^j b,\qquad
 0\le x<3^{j-k},\qquad s_3(x)=3r+1-s_3(r)-D .
$$
This is a rectangle since $0<r<3^k$ and the prefix drops are the
digits of $r-1+3^k x$, independently of $b$. The digit sum
condition gives $3^{k+1}\mid T$. Also $T$ is odd, and the final
square gives $T\le3^{n-1}$. A zero somewhere in the suffix gives
$T\ge2\cdot3^{j+1}+1$ for large $n$.

The prescribed weight is $j-k+o(n)$. Thus there are
$3^{j-o(n)}$ rows, for instance by using a type with counts
$(j-k)/3+o(n)$ each and the required digit sum, then applying
Stirling's formula. The number of columns is $3^{j-o(n)}$ too.
All controlling slots are distinct. Take one $R_T$ per entry.
Its leading coefficient one gives the same triangular solution as
in Cycle 29. At slot $T$, higher powers have no effect on the
entry and the diagonal coefficient is the same nonzero
$-\lambda(a)$. All earlier powers have already been chosen.
The baseline stays fixed by the lower bound on the orders.
This proves arbitrary control of the rectangle. In particular a
full-rank choice there still has exponential rank modulo the baseline
since at most $n+1$ dimensions are lost. Setting this rectangle
to zero gives no upper bound on the rank outside it.

There are two limits to this conclusion. For $K$ a positive fraction
of $n$, counting the surviving trits rules out arbitrary control on
any rectangle of that growth size. Also for any fixed suffix the
leading-slot method itself offers at most
$(2n+1)3^{\max(0,j-K+1)}$ prefix rows when $K\ge1$.
Indeed $s_3(d)$ has at most $2n+1$ values, and for each,
$3^K\mid T$ fixes $d$ modulo $3^{K-1}$, if soluble.
The $d$ for that suffix range over $3^j$ consecutive integers.
These are limits on programming entries, not upper bounds on
the actual numeric rank.

[Replay](controls.py) compares the integral power-sum recurrence
with the Chapter 15 zero rows through six. It counts four rectangles
with equal suffix counts, checking the index formula on every
selected row for one suffix at nineteen and twenty-five.
[Output](controls.txt) records counts only at sixty-one and 121.
No large numeric table was generated.
