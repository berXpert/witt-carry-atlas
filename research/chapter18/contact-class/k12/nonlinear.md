# The first nonlinear contribution to the filtered graph obstruction

Paper III · manuscript section following [primitive transport](../k11/transport.md)
and the [contact transfer](../../contact11/README.md).
Use the [S1 conventions](../../synthesis/README.md#1-shared-conventions)
in word coordinates. All products are taken before passage to
additive quotients. The filtration here is on the raw graph.

## Theorem

Take a nine-unit prefix after any number of initial zeros.
Append any nonempty string of n unit pairs. Suppose the final
stop is a tie and its negative slots vanish. Let R be the
primitive annihilator of the prefix sparse column. In K11
notation write the pulled row as $gR$, put $k=\nu_T(g)$
and set $D=27\cdot3^k$. Here T acts by cubing on series.
Then the centered contact series through **inclusive offset
2D** is determined by

* the sparse input column, the two centered constants and the pairs,
* the primitive comparison through inclusive offset 54 at the prefix.

The contribution of the primitive comparison alone is exact below
D. The additional terms on $[D,2D]$ are given below. In particular
the correction has no support strictly between D and $5D/3$.

For the graph class at a tie, a first surviving offset r gives
$h=15M+r$, $M=81\cdot3^n$, and its coefficient is
$\tau=sx[t^h]H$. Thus the transfer gives $J/d=(9+r/M)/378$.
If everything through 2D vanishes the conclusion is only $r>2D$.
No restriction on n or K2 recognition enters this theorem.

## Proof

At pair i, starting with i = 0, put $m=81\cdot3^i$.
Strip the responses by $2m,4m$, writing them as
$x+P,\beta+Q$. The tails start at $2m/3$. For appended digits
p,q put $z=\beta-p$, $e=qz$, $W=Q+pxP$. The nonnegative
parts of $t^{-m}(P,Q)$ transform by the K11 matrix N plus
two remainders. By the [pair expansion](../../blocks/README.md#endpoint-check-for-the-errors)
their required parts are
$$
 E_A=t^{-m}(-peP^2-qW^2)\quad\text{through }2m/3,
 \qquad
 E_B=-pT(t^{-m}P^2)+qt^m z(z+W)\quad\text{through }2m.
$$
Indeed the intermediate second response is $z+W-pP^2$.
After squaring, terms of tail degree three start at $2m$
before dividing by $t^m$. After cubing and adding the shifted
fourth power, the omitted quadratic term in the shift starts
at $7m/3$. Only coefficients of P,Q through m enter the two
expressions. Their negative slots are supplied by the sparse
recurrence. Their centered constants propagate by evaluating
N at one, since neither remainder has a constant.

Let $(U,V)$ denote the final row pulled back to just **after**
pair i. Write $j=k-i$. The [row valuation](../../blocks/README.md#the-row-and-its-valuation)
gives $\nu U\ge j$ and $\nu V\ge j-1$. Indeed right
multiplication by N gives common order
$\min(\nu U,1+\nu V)$ and each earlier step adds at most
one. At the last pair the final first entry has order zero,
so $k\le n-1$. Consequently $2D<M/3$, within the linear final
graph window. Since $E_A,E_B$ start at $m/3,m$, respectively,
only $U_j T^j E_A$ and $V_{j-1}T^{j-1} E_B$ can enter
through 2D. Omit negative indices. Every higher power starts
at or above 3D.

Let $a,b$ denote the coefficients of P,W at $2m/3$. The
coefficient contributed at D is
$$
 U_j(-pe a^2-q b^2)+V_{j-1}(-p a^2+qz^2).
$$
Sum this expression over all pairs. At D also include
$g_k$ times the primitive coefficient at 27 and the higher
Frobenius images of earlier primitive terms. When the positive
primitive part vanishes below 27, only the first of those
primitive terms survives. The constant is tested separately
by $g(1)$ as in K11.

In either square, through degree $5m/3$ at least one factor
is at $2m/3$, since twice $8m/9$ exceeds the cutoff.
For a slot $m-d$ with $d=m/3^l$, $l\ge1$, or $d=0$,
the resulting offset after transport is $2D-3^jd$.
The shifted W term contributes at $2D-3^{j-1}d$.
These formulas include the diagonal square just once.
The next possible offset after D is $2D-D/3$.
This proves the support gap and the theorem.
[Boundary evaluation](boundary.py) and [layer evaluation](layer.py)
implement the two computations separately.

## Descent along the initial zero chain

The theorem makes a distinction between determining the whole
series and determining its first term. [K6](../k6/README.md)
gives complete input rows at zero counts 0 through 319, the
last stationary. The [check](check.py) uses their actual signed
coefficients.

For a positive zero count, 376 of 512 prefixes have a first
positive primitive term below 27. K11 handles them at all
lengths. Of the other 136, precisely 132 have identical
centered constants and identical primitive jets through 54 at
all positive counts. The remaining four are

~~~
122212121   122222121   211111212   211121212
~~~

For each, the constants agree but there are ten primitive jets,
first differing at 35. Their common coefficient at 28 is
nonzero. If the final constant and boundary both vanish,
the support gap gives a first hit at $28\cdot3^k$ with
coefficient $g_k$ times that common coefficient. This proves
that **380 prefixes with positive initial zeros have exact
contact at every later pair stop**. On all 512 the first
decision through 2D, including the overflow symbol, is
independent of the positive count. Nonties and negative hits
are already determined by the sparse column.

This is a sufficient family. The counts do not assert that a
longer comparison is necessary for each of the remaining
prefixes. The finite [25-unit theorem](README.md) resolves
the overflows at that stop separately.
