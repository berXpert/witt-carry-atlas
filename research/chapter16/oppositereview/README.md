# How much can a common row projection certify?

Astra Researcher · independent review · base 7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd.

The [frozen test](../opposite32/FREEZE.md) fixes the same row
differences for the two components. This review checks the ranks from
saved entries. It also distinguishes choosing rows greedily from finding
the best possible common row projection. The bounds below are written
linear algebra proofs. They supply no uniform Witt growth estimate.

## Exact optimum for ternary pairs

Let $A,B$ be equally shaped finite matrices over $\mathbf F_3$,
$J=A+B$, $v=\operatorname{rank}[A;B]$ (vertical stack), and
$d_1\le d_2\le d_3$ the three ranks of $A,B,A-B$ sorted with
multiplicities. Let $m$ be the maximum number of row functionals
$u_i$ for which **all** $2m$ rows $u_iA,u_iB$ are independent.
Linear combinations are allowed. Then

$$
 m=\min\{\lfloor v/2\rfloor,d_1,\operatorname{rank}J\}.
$$

The upper bounds follow by counting the rows and by taking each
nonzero linear combination of the two components. To prove sufficiency,
call the right side $t$ and suppose $t>0$.

First extend scalars to a field of size $q=3^a$ with $q$ arbitrarily
large. Every nonzero pencil member $xA+yB$ has rank at least $t$.
Indeed this is given on the four rational directions. On any other
direction its Frobenius conjugate has the same rank and a distinct
direction. Together their rows span the original stacked row space
over the extension, so twice that rank is at least $v$.

Take the generic rank over $\mathbf F_3(z)$ of $A+zB$.
If this rank is $t$, then both $A$ and $B$ have rank
$t$ and their row spaces are disjoint since $v\ge 2t$. Sample $t$
row functionals independently and uniformly, with replacement. For either
matrix the probability of dependent images is at most
$(q^t-1)q^{-t}/(q-1)$ by the union bound over projective relations.
The two failure probabilities sum to less than one for large $q$.
Use the same sampling convention in the next case.

Otherwise a nonzero homogeneous minor of degree $t+1$ shows that at
most $t+1$ directions have rank $t$. For a random list of $t$ row
functionals, a nontrivial relation is given up to scale by

$$
 \sum_{i=1}^t u_i(x_iA+y_iB)=0.
$$

* When the coefficient pairs span dimension two, the sum is uniform on
  the stacked row space. Indeed two nonproportional coefficient pairs
  already give a surjection onto that space. The total failure probability
  in this case is at most $(q^{2t}-1)q^{-v}/(q-1)$.
* Otherwise choose the common projective direction and the projective
  vector of $t$ multipliers. For a pencil rank $r$ the sum is uniform
  on its $r$-dimensional row space. The total probability in this case is
  bounded by
  $\frac{q^t-1}{q-1}((t+1)q^{-t}+(q+1)q^{-t-1})$.

Both bounds tend to zero. In either generic rank case some $2t$-row
minor is therefore nonzero at an extension point. Its determinant
as a polynomial over $\mathbf F_3$ has degree at most two in each
entry of each $u_i$, since that entry occurs in only two rows.
Successive interpolation at $0,1,2$ shows that a nonzero such polynomial
cannot vanish on the entire ternary grid. This supplies the desired
functionals over the original field.

Write $g=d_2-d_1$. An immediate consequence is

$$
 \max(m,d_3-d_1)\le\operatorname{rank}J
 \le 2m+\max(1,g).
$$

Every pairwise rank difference is bounded by the rank of $J$ since
each pair has a signed sum equal to $J$ or $-J$ in characteristic three.
For the upper bound, if $m=\lfloor v/2\rfloor$, use $v\le 2m+1$.
If $m=d_1$, use the two lowest ranks, since any two auxiliary matrices
linearly generate $J$. The remaining case $m=\operatorname{rank}J$
is immediate. This formula for $m$ can itself involve the unknown rank
of $J$. It does not construct a large fixed projection. In particular,
$m$ measures fully independent pairs. A kernel certificate can also
count directions on which $B$ alone vanishes, even if $m=0$.

## Maximal greedy selection

Start with no rows and retain another pair whenever it is independent
modulo the previously selected span $S$. Suppose no more pairs can
be added, with $k$ retained and $\dim S=2k$. Then

$$
 \max(k,d_3-d_1)\le\operatorname{rank}J
 \le\max(2k+1,3k+g).
$$

The lower bound follows from the previous one. In the quotient by $S$,
each original row pair vanishes or has the form $(a_iw_i,b_iw_i)$.
Two nonproportional directions $w_i,w_j$ force proportional coefficient
pairs, since otherwise adding the two row functionals gives an
independent pair. If the residual vectors span at most one dimension,
the sum rank is at most $2k+1$. Otherwise, comparing with two independent
directions forces a single coefficient ratio on all the nonzero pairs.
This argument also proves that testing individual rows and pairwise
sums of original rows suffices for maximality.

One of the four pencil directions now vanishes modulo $S$. If this is
$J$, its rank is at most $2k$. Otherwise one auxiliary rank is at
most $2k$, so $d_1\le 2k$. Of the other two auxiliaries take one with
rank at most $d_2$. Its residual row space equals the residual row
space of $J$. **At least $k$ of its dimensions already lie in $S$**
by taking the same nonzero combination on each retained pair. Thus

$$
 \operatorname{rank}J\le 2k+(d_2-k)\le 3k+g.
$$

In particular $\max(k,g)$ determines the exponential growth rate of a
given sum whenever the rank grows exponentially, since the sum rank is
between $\max(k,g)$ and $\max(1,4\max(k,g))$. For the
[one-half criterion](../central/limit.md), a bound at the last reading
alone suffices. The converse permits other late readings.

### Counterexamples to stronger greedy conclusions

* With single-column $A=(1,0)^T,B=(0,1)^T$, one has $k=g=0$
  and sum rank one. For $A=B=I$ all row pairs remain dependent,
  yet the sum rank equals the matrix size. Changing $B$ to $-I$
  makes the sum vanish.
* Take $A$ with ternary rows 110, 120, 000 and $B$ with rows
  100, 100, 001. Choosing the first pair spans the first two
  coordinates. The residual pairs have first component zero, so
  $k=1$. All auxiliary ranks are two and the sum has rank three.
  With $k$ disjoint copies and $g$ extra coordinates on which
  $A=0,B=I$, choosing the first pair in each copy is still maximal.
  The auxiliary ranks are $2k,2k+g,2k+g$ and the sum rank is $3k+g$.
  In particular $k=g=1$ attains the factor four and gives $m=2$.
  These are synthetic controls, not Witt tables.

## Finite checks

[examples.py](examples.py) checks the optimum by exhaustive projective
search and tests the greedy bounds with one fixed order on all 6,561
ordered ternary two-by-two pairs, 100 seeded four-by-four pairs, and
the displayed counterexamples. The [output](examples.txt)
uses delta for $d_3-d_1$.

[check.py](check.py) accepts A, B and direct last intercept on each
line, indexed by the lexicographic words with the last trit fixed to
zero. It checks the constant correction and computes the frozen
opposite differences and the quotient by constants separately. The
rows of the vertical stack are ordered by component and then by
representative. $K$ is evaluated on the right kernel of $B$ and $Q$
by the corresponding transposed calculation. Both must equal the
respective stack gains. Elimination uses rightmost pivots and packed
bytes, carrying an identity block for the left kernel. Every kernel
vector is checked against the original rows by ordinary dot products.
For a full opposite stack the output gives the determinant on the
listed zero-based columns in increasing order. For a deficient stack it
gives every row relation of the resulting basis. This audits elimination
and projection on the supplied data, leaving the arithmetic assumptions
of table generation in force.

Run the synthetic tests from the repository root with Python 3.9 or later
and assertions enabled.

~~~bash
set -eo pipefail
D=research/chapter16/oppositereview
python3 -B "$D/examples.py" | diff -u "$D/examples.txt" -
~~~

## Independent replay of the frozen tables

The [rank audit](holdout.txt) includes digests of both inputs. Here
$V,H$ are the vertical and horizontal ranks, $K,Q$ the two direct
certificate ranks, and $m$ is **computed from the proved formula**.
The constant quotient subtracts the zero prefix from every other row.
The opposite projection takes the frozen sign differences.

| Length | Projection | A | B | J | V | H | K | Q | m |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | Constant quotient | 80 | 80 | 80 | 160 | 80 | 80 | 0 | 80 |
| 10 | Opposite | 40 | 40 | 40 | 80 | 40 | 40 | 0 | 40 |
| 11 | Constant quotient | 242 | 242 | 241 | 243 | 242 | 1 | 0 | 121 |
| 11 | Opposite | 121 | 121 | 121 | 242 | 121 | 121 | 0 | 121 |

At ten, columns 163 through 242 give determinant one on the opposite
stack. The full constant quotient has 160 independent stacked rows.
Consequently every choice of forty independent row functionals on
that quotient succeeds, by applying the same full-row-rank map to
each block.

At eleven, omitting column 1 gives determinant one on the opposite
stack. With 243 columns this attains the maximum possible number of
fully independent pairs. In the constant quotient, both $A+B$ and
$A-B$ lose one dimension relative to the individual components.
The kernel bound before the opposite projection recovers only one
of the 241 dimensions of $A+B$. These are finite results on the
supplied tables, with no independent regeneration of their entries.

Replay from the repository root with the same Python settings.

~~~bash
set -eo pipefail
D=research/chapter16/oppositereview
T=research/chapter16/opposite32
python3 -B "$D/check.py" "$T/10.txt" "$T/11.txt" | diff -u "$D/holdout.txt" -
~~~
