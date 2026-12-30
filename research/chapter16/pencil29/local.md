# A rank bound for many local restrictions

Cycle 29 · Written argument for the [one-half criterion](../central/limit.md).
It gives necessary tests for any proposed high-rank reading, including
one after quotienting by the [baseline](../suffix27/README.md). Whether
the actual readings meet the criterion at all lengths remains open.

## A finite inequality

Let $A:(\mathbf F_3^3)^{\otimes q}\to V$ have rank $r>0$. For
a set $B$ of $k$ positions and a subspace $E$ on those positions,
write $r(B,E)$ for the rank after restricting the domain to
$E\otimes(\mathbf F_3^3)^{\otimes(q-k)}$, with positions reordered.
For **any disjoint** sets $B_i$ and **independently chosen** subspaces
$E_i$, put
$$
 \delta_i=\max\left(0,\frac{\dim E_i}{3^{|B_i|}}-
                            \frac{r(B_i,E_i)}r\right).
$$
Then
$$
 \boxed{\quad\sum_i\delta_i^2\le\tfrac12\ln(3^q/r).\quad}
$$
Each test restricts just one set of positions and keeps all others.
The same inequality holds on the row side by transposition.

Choose a basis on each block starting with a basis of $E_i$ and
complete the partition with the unused positions as a final block.
Take the corresponding tensor basis. Choose $r$ basis columns with
independent images and sample uniformly from this independent set.
The joint entropy in natural units is $\ln r$. On block $i$ the
probability $p$ of selecting an index in $E_i$ is at most
$r(B_i,E_i)/r$ by independence. Let $a=\dim E_i/3^{|B_i|}$.
We can skip the trivial cases $a=0,1$.

The entropy loss from uniform on this block is at least
$$
 p\ln(p/a)+(1-p)\ln((1-p)/(1-a))\ \ge\ 2(p-a)^2.
$$
The first bound follows by maximizing conditional entropy separately
on the two parts. The second follows from value and slope zero at
$p=a$ and second derivative $1/(p(1-p))\ge4$, with continuity at
the endpoints. The sum of marginal entropy losses is at most
$q\ln3-\ln r$ by subadditivity. This proves the inequality.

## All small blocks at once

For fixed $k,\epsilon>0$, take a maximal disjoint collection of bad
blocks of sizes one through $k$, where *some* choice of $E$ has
deficit greater than $\epsilon$. Delete the union of those blocks.
This costs at most
$$
 \frac{k}{2\epsilon^2}\ln(3^q/r)
$$
positions. Every remaining block of size at most $k$ now passes
**every** subspace test. Deletion means excluding positions from
consideration for the next test. Their tensor factors stay free.

At the central cut $j=\lfloor(n-1)/2\rfloor$, C16.55 would provide
a reading $i=n-o(n)$ whose intervening exponent columns modulo the
baseline have rank $r=3^{j-o(n)}$. Indeed the scalar criterion gives
this much rank, interpolation preserves rank, and the baseline
removes at most $n+1$ dimensions. Here $q=i-j-1=j+o(n)$.
Consequently after excluding $o(n)$ positions, every pair of
remaining positions must give rank at least $(2/3-o(1))r$ on the
symmetric subspace and $(1/3-o(1))r$ on the antisymmetric subspace.
These are the two swap eigenspaces of dimensions six and three.
For example take $\epsilon=((1+\ln(3^q/r))/n)^{1/4}$.

More generally one may let the block size grow slowly. Put
$h=n/(1+\ln(3^q/r))$, take $k=\lfloor\log_3(h)/4\rfloor$ and
$\epsilon=h^{-1/3}$. Then $k\to\infty$, the deletion budget is
$o(n)$ and $\epsilon=o(3^{-k})$. Every remaining block of size
$b\le k$ retains at least $(1-o(1))r/3^b$ for **every nonzero
one-dimensional choice**, including every signed pair pattern.
This relative bound concerns each restriction separately.

## What can refute growth?

A single deficient local projection could reflect just a few
exceptional positions. In contrast, if every candidate late reading
has a positive density of disjoint tests each losing a fixed fraction
beyond its dimension share, its rank drops by an exponential factor.
The scalar criterion then rules out the limit if this happens along
an infinite subsequence with uniform constants for all readings
$i\ge(1-\eta)n$ for some fixed $\eta>0$. For earlier readings the
number of available columns already gives an exponential loss.

An equivalent positive target is to obtain rank $3^{j-o(n)}$ in
**every** antisymmetric pair restriction away from $o(n)$ positions
in a single late reading at each large length. Necessity follows
above. Sufficiency needs just one such restriction. This gives a
choice of which two positions to study and leaves the required
growth unproved.
