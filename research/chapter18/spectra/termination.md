# Fixed orders admit finite representatives

**Research argument.** I found no gap in [§1 of the earlier study](../../arithmetic/astra/normalized-excess/README.md#1-why-fixing-the-pair-gives-a-terminating-computation).
Here is a constructive replacement for its subsequence argument.
It uses no archived graph or safety assumption.

Fix finite positive $d,e$ and the primitive $a/b=e/d$. Every nonempty
ternary word at these orders has a representative of bounded length
with the same two leading signs and the same orders **and first
coefficients** of $B^b-\lambda A^a$ for both signs. The bound grows
too quickly for the actual audit.

## Stabilization at a chosen precision

Work through inclusive degree $K\ge1$ and put $L=L(K)$ equal to the
least $j$ with $H(j)>K$, using the [run law](../../../lean/WittCarryAtlas/Ternary/RunLaw.lean).
In particular $3^L>K$. In the [finite row convention](../../../exploration/finite-coverage.md#exact-finite-rows),
rows $j\ge L$ vanish at this precision. Write $u_s$ for the canonical
lift of the response after $s$ zeros from any prefix. Appending zero
updates the normalized difference rows by
$$
a_{j,s+1}\equiv a_{j+1,s}+F_j(u_s)-F_{j+1}(u_s),
\qquad F_j(x)=x^{3^j}/3^j
$$
modulo $3\mathbb Z_{(3)}$ additively. Suppose $u_s$ is fixed below
degree $k$ for $s\ge s_0$. Because its constant term is zero, every
$F_j(u_s)$ for $j\ge1$ is then fixed through $k$. Unroll row 1
through row $L$. The intermediate terms cancel and $F_L$ vanishes,
so $a_{1,s}\equiv F_1(u_s)$ through $k$ for $s\ge s_0+L$.
Row zero now gives $u_{s+1}=u_s$ through $k$. Starting with $k=1$
and iterating, all responses from $KL$ zeros onward agree through $K$.

## Why a diagonal tail detects a finite coefficient

For a suffix $v$ of length $\ell>0$ beginning with a unit $c$, write
$z=(x,x,\dots)+(v,0,0,\dots)$ in Witt coordinates over $\mathbb F_3[x]$.
Put $P=z_\ell$ and $Q=z_{\ell+1}-z_\ell$. Both vanish at zero.
The top degrees are $3^\ell-1$ and $3^{\ell+1}-1$. Indeed lift
integrally and solve the ghost equations. For $j\ge1$ the two
highest candidate coefficients of $z_j$ come from
$(x^{3^j}-(x+c)^{3^j})/3^j$ at degrees $3^j-1,3^j-2$.
Earlier positive-index outputs contribute degree at most $3^j-3$
by induction. The diagonal inputs have remaining degree at most
$3^{j-1}$. Thus the top coefficient is $-c$ and for $j\ge2$
the next coefficient reduces to $-c^2(3^j-1)/2=-1$ in the field.
In particular this second coefficient survives in $Q$.

If $Q^b=\lambda P^a$, degrees force $b=(3^\ell-1)/2$ and $a=3b+1$.
Unique factorization would make $P,Q$ scalar multiples of $R^b,R^a$
for a quadratic $R$ with zero constant. A monomial $R$ contradicts
the second coefficient of $Q$. Otherwise $R$ has a nonzero root
$x_0\in\mathbb F_3$. Evaluate there using $W(\mathbb F_3)=\mathbb Z_3$
with Teichmüller digits $0,\pm1$. A balanced ternary addition has
incoming carry in $\{0,\pm1\}$ by induction. At coordinate $\ell$
a zero output forces $x_0$ plus carry to be exactly zero, hence
the next output equals $x_0$. This contradicts simultaneous
vanishing of $P,Q$. At the particular ray $8/7$ the degree ratio
alone already rules out identity.

## Shorten the gaps from right to left

A word with $s$ nonzero digits has $3^s\le d^2$ by multiplying
the run bounds $H(j)^2\ge3^j$. Write $N=\lfloor\log_3(d^2)\rfloor$.
For a suffix length bound $r$ define
$$
K(r)=\max\{d,e,d\,a(3^r-1),d\,b(3^{r+1}-1)\},\qquad
G(r)=K(r)L(K(r)).
$$
These functions are nondecreasing. A trailing gap has length
strictly less than $G(0)$ since otherwise stabilization would force
$B=0$ through $e$. This also handles all-zero words.

For any earlier gap followed by the **current** suffix $v$ of length
$\ell\le r$ beginning with a unit, leave fewer than $G(r)$ zeros
alone and shorten a longer gap to $G(r)$. In the latter case let
$K=K(r)$. In the prefix sum padded by zeros, the tail starting at
the first suffix position consists of equal coordinates $X$ through
$K$ in both versions, by stabilization. Adding the suffix is addition
of its shifted Witt vector, since prefix and suffix have disjoint
digit positions. The Verschiebung shift is additive, so in this
tail the two observed responses are $P(X),Q(X)$ through $K$.
In particular $1\le\operatorname{ord}_t X\le d$ because $P(0)=0$
and $P(X)$ has first order $d\le K$. For either sign the nonzero
polynomial $R_\lambda=Q^b-\lambda P^a$ therefore satisfies
$$
\operatorname{ord}_t R_\lambda(X)
=(\operatorname{ord}_x R_\lambda)\operatorname{ord}_t X
\le d\deg R_\lambda\le K.
$$
Thus both versions agree through the first surviving residual term,
even in the equality case.

Start $r_0=0$ and put $r_{i+1}=r_i+G(r_i)+1$. At step $i$ process
the gap to the left of the suffix of length at most $r_i$, beginning
with the trailing gap. After including the processed gap and the
preceding unit, the new suffix has length at most $r_{i+1}$.
After $s$ units there remains the leading gap. The final word has
length at most $r_N+G(r_N)$. At each step use the actual shortened
word to compute the next tail. Increasing $K$ does not require old
truncations to agree to the new depth. Each step preserves the exact
target data, so equality of those data is transitive.

There are finitely many such representatives, and
[no_identity](../../../lean/WittCarryAtlas/Binomial/Identity.lean)
ensures each nonempty representative has finite residual orders.
This proves termination both of bounded enumeration and of the
earlier increasing-precision procedure. It gives no uniform estimate
for $J/d$ as $d$ varies.
