# Where the last reading loses a dimension

Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.
[Local rank theorem](local.md) · [Replay](check.py) · [Output](results.txt)

At seven and eleven digits, replacing the final reading by **the sum
of the final two readings** gives full rank at the left central cut.
At nine digits that change loses a dimension. There is no fixed scalar
$\lambda\in\mathbf F_3$ for which $f_n+\lambda f_{n-1}$ always has full
rank. This is a finite obstruction to one approach to [C16.47](../middle/reduction.md).
The rank needed for [C16.55](../central/limit.md) is much smaller.

## Two different ways to use the penultimate reading

Work with $j=\lfloor(n-1)/2\rfloor$, $N=3^j$, $s=N/3$ and $t=s-1$.
The first $j$ digits index the rows. At even lengths fix digit $j+1$
to zero. The free suffix is $y,b,c$ with $j-1$ digits in $y$ and
one each in $b,c$. Let $F_b$ be the $N\times s$ table of $f_n$
at $c=0$, with columns indexed by $y$. Put $P=f_{n-1}|_{b=0}$ on
the same row and column indices. Form
$$
 D=[\mathbf1, F_1-F_0,F_2-F_0].
$$
By [triangularity](../middle/reduction.md) varying $c$ supplies a
nonzero constant difference. Changing $b$ adds only a constant to
$f_{n-1}$. Thus the scalar rank on this slice equals
$$
 \operatorname{rank}[D,F_0+\lambda P].
$$
The two differences in $D$ span exactly the linear and quadratic
coefficients in $b$ for each $y$. Only the constant term in $b$
varies modulo this fixed space.

**A test without the intercept.** Take $[D,P]$ instead. It has
$N+1$ columns, all obtainable from the two readings. Full rank
here suffices for the left equality. It also implies the last reading
alone has rank at least $N-s$ since $P$ has only $s$ columns.
This would suffice at all large lengths for the one-half limit.
For every tested length $5\le n\le12$, the $2s+1$ columns of $D$
are independent and $P$ adds exactly $t$ dimensions.
The loss at seven and eleven arises only when filling this quotient
with the intercept of the last reading.

## An exact test for which mixtures fail

Assume those two rank conditions. Choose a matrix $L$ whose rows
are a basis of the left kernel of $D$. It has $t$ rows. Then
$Y=LP$ has rank $t$. Choose an invertible $s\times s$ matrix $C$
with $YC=[I_t,0]$. Write $LF_0C=[M,v]$. In the quotient the
pencil becomes $[M+\lambda I_t,v]$. Form the Krylov space
$$
 U=\operatorname{span}(v,Mv,\ldots,M^{t-1}v)
$$
and its row annihilator $W$. These spaces are invariant under $M$
acting on the left and right respectively, by Cayley–Hamilton.

The exact loss is the dimension of the **left eigenspace at
$-\lambda$ in $W$**. Indeed a row $z$ in the kernel satisfies
$zM=-\lambda z$ and $zv=0$, hence annihilates every $M^i v$.
The converse follows at once. The actual row relation is $zL$.
This argument also works over field extensions. Distinct eigenvalues
give independent spaces, so the sum of losses over all scalars is at
most $\dim W$. In particular a cyclic $v$ suffices for full rank of
every finite mixture. A different choice of $C$ replaces $M$ by
$M+v a$ and scales $v$ by a nonzero scalar. This preserves $U$ and
the action on $W$. A change of quotient basis simply conjugates the test.

## Measurements

| $n$ | Rank of $D$ | $t$ | $\dim U$ | Loss at $\lambda=0,1,2$ | Characteristic polynomial on $W$ |
|---:|---:|---:|---:|:---:|:---|
| 5 | 7 | 2 | 2 | 0,0,0 | $1$ |
| 6 | 7 | 2 | 2 | 0,0,0 | $1$ |
| 7 | 19 | 8 | 6 | 1,0,1 | $X(X-1)$ |
| 8 | 19 | 8 | 8 | 0,0,0 | $1$ |
| 9 | 55 | 26 | 24 | 0,1,1 | $(X+1)(X-1)$ |
| 10 | 55 | 26 | 26 | 0,0,0 | $1$ |
| 11 | 163 | 80 | 77 | 1,0,1 | $X(X-1)^2$ |
| 12 | 163 | 80 | 79 | 1,0,0 | $X$ |

The checker computes the nullities of successive powers of each
$M+\lambda I$ on $W$ until stabilization. The stabilized dimensions
sum to $\dim W$, accounting for the whole characteristic polynomial.
At eleven, eigenvalue one has a single block of size two. The
zero eigenvalue is simple at both seven and eleven. This describes the
mechanism at the measured lengths. It gives no periodicity law.

At seven the sole missing direction for $\lambda=0$ is detected
by six of the nine columns of $P$, starting at index one. At eleven,
57 of 81 work, including column zero. The checker prints the relations
and tests the first successful column by direct elimination.
At twelve the table concerns the specified zero slice. Removing
that restriction [restores full scalar rank](../balanced28/README.md#central-cuts)
even at $\lambda=0$.

## Why local tests miss these losses

At seven and eleven hold the last digit at zero and take the square
evaluation table $A=[F_0,F_1,F_2]$ with blocks interleaved in suffix
word order. Both the left and right kernels are lines.
For **either** relation, flatten its vector on the $j$ ternary positions
across **any** $k$ versus $j-k$ split with $1\le k\le\lfloor j/2\rfloor$.
Every such flattening has the full rank $3^k$. These tests use all
three singletons at seven, all five singletons and all ten pairs at eleven.

Restrict the suffix coefficient space of $A$ to
$E\otimes\mathbf F_3^{3^{j-k}}$, with $E$ any proper subspace on
the chosen $k$ positions. The right relation cannot lie there, as
its flattening has larger rank than $\dim E$. Thus all the retained
columns are independent, for **every** such subspace. Invertible
coordinate changes, including interpolation, preserve the support ranks.
The same holds for rows using the left relation. At eleven even
keeping only symmetric or only antisymmetric vectors on any one
pair will hide the unique dependence. This assertion concerns the
square table before quotienting by earlier probes.

## Replay

Use Python 3.10+ with assertions. Pass the table directory produced
by the [Cycle 28 instructions](../balanced28/README.md#checks-and-replay).
The program checks the digests of tables five through twelve and
the additional zero slice at twelve. The recorded arithmetic through
ten used GMP. Eleven and twelve inherit the [randomized product
checks](../balanced28/scan.md) of the large scan. All subsequent
eliminations are exact over the ternary field.

```bash
set -eo pipefail
D=research/chapter16/pencil29
python3 -B "$D/check.py" "$T" | diff -u "$D/results.txt" -
```
