# Many independent columns in one signed layer

Astra Researcher · Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.

**Research theorem for the actual numeric probes.** Put
$j=\lfloor\tfrac12\log_3\log_3 n\rfloor$ and $K=3^j$.
For all sufficiently large $n$, a single reading of index $n-o(n)$
has $K-1$ signed columns independent modulo the constant. Each
uses exactly one antisymmetric pair $02-20$ and otherwise only
diagonal pairs, with a final singleton 2 if needed. A constant
column is available by varying the reading's own digit, so this
attains the full prefix dimension.

One can require a growing number of simultaneous differences as well.
For example, $(1-o(1))K$ columns can each have exactly
$\lfloor\sqrt K\rfloor$ copies of $02-20$ and no other unequal
pair. Or all six unequal signed symbols $ab\pm ba$ for $a<b$
can each occur $\lfloor K/48\rfloor$ times per column, with at
least $(11/12-o(1))K$ independent columns. The reading may depend
on the requirement. Pair locations vary among the columns.

These are growing **early** cuts. The independence is modulo
constants. The central quotient by $V$ in C16.55 needs a different
argument. In fact a fixed complete type creates an obstruction
already in a three-column minor for the proof method below.

## Finite construction

Allow any $j\ge1$. Use the [Cycle 27 coefficient rule](../suffix27/scalar.md#the-coefficient-rule-from-cycle-26)
for the actual length-$n$ readings. Let $m=n+1$, $i=m-t$ and
$R=3^{j+1}=3K$. Label the nonconstant prefix monomials by
$c=0,\ldots,K-2$, with exponents $2-c_b$ where $c_b$ are the
trits of $c$ starting at the least significant one. Write $r_c$
for the first positive exponent index. As in the [earlier determinant](../suffix27/scalar.md#rows-and-columns),
$$
 h_c=2r_c+3c-\sum_b c_b,\qquad
 2=h_0<\cdots<h_{K-2}<R,\qquad
 \sum_c h_c=\tfrac32 K(K-1)-jK.
$$

Prescribe one common list of $\ell\ge1$ unequal signed pair
symbols. Its total drop from squares is
$J=\sum_{ab\pm ba}(4-a-b)$, counting occurrences. Suppose $J$
is even. Keep all rows with $h_c\ge J$, assuming there is at least
one. Create one column for each retained row. Allocate disjoint
consecutive blocks of whole pairs after digit $j$. In the block
for column $c$, put the prescribed list followed by
$\lfloor(h_c-J)/4\rfloor$ pairs $00$ and, if necessary, a pair $11$
to make total drop $h_c$. Outside this block the column uses
squares up to $i-1$. The last occupied position of the construction is
$$
 d=j+2\sum_{h_c\ge J}\left(\ell+\left\lceil(h_c-J)/4\right\rceil\right).
$$

In each unequal pair $a<b$, the orientation $ba$ puts the larger
drop on the more significant digit. Take this orientation everywhere
in column $c$ and let $\delta_{cp}$ be the resulting drop at
position $p$. Set
$$
 A_c=\sum_{p>j}\delta_{cp}3^p,\qquad
 W_c=A_c-h_c,\qquad D=\sum_{h_c\ge J} A_c .
$$
Here $D$ is even, since each $A_c$ has the parity of $h_c$.
If $n\ge d+1+2D$, one reading with $D/2\le t\le3D/2$ gives all
the claimed independent columns.

## Why a unique permutation survives

On row $u$, column $c$, the largest binomial index in $t$ is
$$
 H_{uc}=h_u+W_c=A_c+h_u-h_c.
$$
Indeed, for each orientation the coefficient rule adds the drop
weight $\sum_p\delta_p(3^p-1)$ to $h_u$. Reversing a single maximal
orientation lowers this weight by $(b-a)(3^{p+1}-3^p)>0$ at
a pair starting at $p$. The unique largest term thus has the
nonzero row factor $(-1)^{m-r_u}/(2-c_{r_u})$ times the product of
the orientation signs. Every $H_{uc}\le D$ since indices along
each permutation sum to $D$ and are positive. Throughout the interval
$t\ge H_{uc}/2$ and $i\ge d+2+H_{uc}/2$. These are exactly the two
range requirements of the rule.

The coefficient of $\binom tD$ in a permutation product uses only
these largest indices. Its extra multiplier is their multinomial
coefficient, nonzero modulo three precisely when their addition
has no ternary carries. This follows by counting unions of subsets
in a product of binomial sequences, with disjoint subsets giving
the largest possible union, then using Frobenius on the multinomial.

Every $A_c$ and hence $D$ is divisible by $R$. In a carry-free
sum with total $D$, all low $j+1$ trits of every index vanish.
Thus $h_u-h_c\equiv0\bmod R$ forces $u=c$. The identity is
carry-free since its $A_c$ have disjoint trit positions. The top
coefficient of the determinant is consequently a unit. Its $D$th
forward difference on the $D+1$ consecutive values of $t$ is
nonzero, proving the finite statement.

## Growth

The number of retained rows is at least
$K-1-\lceil(J+2j-2)/3\rceil$, by $h_c\ge3c+2-2j$.
Also
$$
 d\le j+\tfrac12\sum_c h_c+(2\ell-J/2+1)K.
$$
For one or $\lfloor\sqrt K\rfloor$ copies of $02-20$, $J=2\ell$,
so $d\le(3/4+o(1))K^2$. In the single-copy case all rows are
retained. With $\lfloor K/48\rfloor$ copies of each of the six
unequal signed symbols, $J=2\ell$ and $\ell\le K/8$, so
$d\le(7/8+o(1))K^2$. These choices give the stated row counts.
Since $D<3^{d+1}$ by disjointness and $K^2\le\log_3 n$ at the
claimed cut, $D=o(n)$ and the sufficient length holds eventually.

## Why diagonal fillers must vary in this proof

Consider any minor on distinct nonconstant prefix rows with signed
columns of the above kind, now allowing the lists to differ and
the blocks to overlap. Use the rule on its valid range throughout.
The highest candidate binomial index for the determinant is the sum
of the row indices plus the sum of the largest column drop weights.
If **any three columns have the same total drop** $S$, its
coefficient vanishes.

For such a column write its largest entry index at row $u$ as
$R B_c+h_u-S$, with $B_c$ integral. Among the three assigned rows
there are two with the same quotient $\lfloor(h_u-S)/R\rfloor$,
because $0<h_u<R$. Choose the lexicographically first such row pair
and interchange their assignments. The chosen pair is the same
on repeating the operation. The low parts of these indices stay
with the rows. Their high parts stay with the columns because
the quotients agree. Thus each trit position sees the same multiset,
giving the same multinomial modulo three by the digit factorization.
The leading row and column factors have unchanged product and the
permutation sign reverses. This cancels the whole candidate coefficient,
including when the other columns have different drops.

In particular a complete prescribed pair type fixes $S$ and forces
this cancellation from size three onward. Lower binomial indices
can still give nonzero minors. Two columns need not cancel, as the
[finite examples](layer.txt) show. The [checker](layer.py) enumerates
both orientations in each unequal pair and all 40,320 permutations
in the eight-row example. It tests the top-index calculation, not
a scan to the sufficient length. For $j=1$ the sufficient length
is 6,920. In the [eight-digit check](compare.py) the very same
two signed columns already give independent projections in the
last reading. That observation uses the numeric data directly,
outside the sufficient range.
