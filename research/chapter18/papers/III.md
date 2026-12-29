# Synthetic Cohomology of Witt Carries III

## Filtered Graph Obstructions and Normalized Contact

Research draft · [Series](README.md) · [Conventions](../synthesis/README.md#1-shared-conventions)

**Abstract.** A ternary response at a tie specifies both a proposed
cube root and a target. We retain their graph relation. Its filtered
obstruction gives normalized contact in an explicit transfer window,
including leading terms erased by the ordinary cube quotient.
We prove a reverse transport formula, locate the first nonlinear
correction, and distinguish an all-length result on four parents
from a finite decoder through 27 units. The latter needs exactly
291 states even when the decoder can discard the signed ratio.
The last two sections treat one interior zero separately.

[Smallest worked example](../small-model/README.md) · Three observations distinguish an impossible jet and two normalized contacts at five units.

### 1. What the measurement retains

Work over $k=\mathbf F_3$. After any initial zeros and $2j+1$
units, $j\ge2$, put $M=3^j=3D$. Take the first two responses A,B.
By [support](../support/README.md), $x=A_{2M}\ne0$, and B starts
no earlier than $4M$. A **tie** means $s=B_{4M}\ne0$.
Measure
$$
 g=s(A+B),\quad \epsilon=sx,\quad E=sB-A^2,\quad V=g^5(g^2+E).
$$
The relative gaps $2D$ imply $\operatorname{ord}E\ge14D$.
The problem is to solve the simultaneous equations $u=E$ and
$-u^3=V$ to increasing precision. Forgetting the first equation
allows the cube root to vary freely.

Write $J_L=k[[t]]/(t^L)$ with exclusive precision. At $q=\lceil L/3\rceil$
use the complex in degrees zero and one
$$
 K_L=[J_q\xrightarrow{u\mapsto(u,-Fu)} J_q\oplus J_L],
 \qquad Fu=u^3.
$$
Two pairs differ by a boundary precisely when they differ by
$(u,-Fu)$. Take $\kappa_L=[(E,V)]$. Truncate all factors to the
indicated precisions. Filter by kernels of reduction to smaller
precisions i, using $\lceil i/3\rceil$ on both root factors
(with zero jets at i zero). This is the quotient filtration with
orders weighted 3 and 1. Indeed the unique representative with
first entry zero is $(0,H)$ where
$$
 H=V+FE=g^7+g^5E+E^3.
$$
Thus $H^0=0$ and $H^1\simeq J_L$ as filtered spaces. This split
description is a limitation and gives a direct proof of strictness.
The depth h is the first degree detected, equivalently the largest
$i\le L$ at which the obstruction still vanishes. No contact or
final-word measurement enters the differential or the filtration.

### How much Frobenius information is needed?

For $b\ge1$ allow the extra boundaries $(0,F^b v)$ from
$J_{\lceil L/3^b\rceil}$. The resulting $H^1$ is
$Q_b=J_L/F^b J_{\lceil L/3^b\rceil}$. At $b=1$ this is exactly
[Paper I](../synthetic/README.md) applied to V or H. The kernel
of $Q_{b+1}\to Q_b$ is the Paper I quotient at
$\lceil L/3^b\rceil$ embedded by $F^b$, multiplying depths by
$3^b$. This follows by injectivity at the stated precisions.
The tower loses constants throughout, harmless for H of positive
order. By the monomial basis a finite leading degree h survives
**exactly when** $3^b\nmid h$. Equivalently the
[polar dual](../duality/README.md) of the relative presentation
consists of $(C\eta,\eta)$ by transposing the boundary, with
$C^b\eta=0$ for the extra quotient. Here C denotes Cartier only
in this paragraph.

All maps commute with common substitution of an order-one series
f. Indeed Frobenius commutes with substitution and x,s are unchanged
by their even degrees. Hence depth is intrinsic to the measured
arc with its scale. The leading scalar changes by
$\operatorname{lc}(f)^h$. Only its graded line is canonical in
odd degree. No splitting into individual nonleading coefficients
is asserted to be natural.

### 2. Transfer to the final word

Here D denotes M/3. We first derive the window using the established
response bounds. The auxiliary response C in the calculation below
is distinct from the centered series used after transfer.

**Research result.** For a tie $T$ consisting of any initial zeros followed by $2j+1$ units, $j\ge2$,
put $D=3^{j-1}$ and $s=\operatorname{lc} B(T)$. Orient by $s$ and set
$$
g=s(A(T)+B(T)),\qquad E=sB(T)-A(T)^2,\qquad H=g^7+E^3+g^5E.
$$
Suppose $E$ has order at least $14D$. Append `0211022` if $s=1$
and `0122011` otherwise, giving $v$, then append `00cc` for either
unit $c$. The final orders are $(1134D,1296D)$. Whenever
$\operatorname{ord} H<48D$ the matching excess is
$$
J=\operatorname{ord}H-18D.
$$
Otherwise $J\ge30D$. The [previous calculation](../next/README.md)
stopped below $27D$. The improvement uses the unit history of the tie.

#### Where the extra precision comes from

Use weights in units of $D$, with $O(r)$ meaning order at least $rD$.
At T the [row agreement](../../chapter16/transfer/README.md#notation-and-precision)
gives $R_T=C(T)-A(T)^3=O(36)$. Here are the cutoff details.
Read digits from the right starting at index zero. At indices $2i,2i+1$
the preceding depths are at least $4D/3^i,2D/3^i$ respectively,
by [pair support](../support/README.md), except for the first unit,
preceded by a [depth-one prefix](../support/README.md#initial-zeros-and-coverage).
Multiplying by the scalar limits $9,21,27,81,189,243$ gives successive
lower bounds in weights of $36,42,36,54,84,54$. Six steps farther
left multiply those bounds by three. The exceptional first unit
costs $T_{2j}$ and the initial row costs at least $\min(T_{2j+1},3^{2j+2})$,
where $T_{k+3}=9T_k$.
Any preceding zero costs at least $3^{2j+2}$ since its preceding depth is one.
For $j=2,3,4$ the first unit costs $63,81,81$ in weights and
the initial row costs at least 81. Increasing j by three multiplies
the first cost in weights by three and the second by at least three.
Both reduction cutoffs $9d(T),3e(T)$ are at least $36D$. This proves
the assertion. The first unit estimate would give only 27 at $j=1$.

Use the oriented coordinates throughout the [seven-digit transfer](../collision/family.md#transfer-through-seven-digits).
By [the repeated formula](../entrance/README.md#2-a-tie-construction)
the first delayed response is now
$$
N=A(T022)=g^4 E+O(42).
$$
Indeed the omitted cube has weight at least 42, the auxiliary
correction at least $12+36$, and replacing the oriented first
response by g costs at least six additional weights. Here and below
suffixes in formulas are in oriented signs.

To track the other errors let $l=A(T02)=g^2+O(18)$,
$P=l^2+N$, $Q=l^3+l^4+O(66)$ at T021. At T0211 the first
response is $a=Q-P^2=g^6+O(54)$. The [two ghost corrections](../entrance/README.md#3-precision-of-the-two-ghost-corrections)
for Q and for $C-a^3=g^{27}+O(174)$ use only the successive
depths $6,12,24,36$ and the initial safe tie. In particular
$N=O(38)$ suffices. The new discrepancy is
$$
F=P^3-Q^2-P^2Q+O(108)=l^8+Nl^5+O(102)
 =g^{16}+g^{10}N+O(102).
$$
The Q error first meets weight 36, and $N^2l^3,N^3$ start at
112 and 114 or later. The repeated formula at this tie gives
$$
Y=A(v)=a^4 F-a^2g^{27}+O(246)
=-g^{39}+g^{40}+g^{38}E+O(246).
$$
The two errors limiting this step are $144+102$ and $72+174$.
At the preceding word $u$, $A(u)=g^{12}+O(90)$, so the
[double-zero entrance](../entrance/README.md#1-reviewing-the-entrance-and-predicting-the-collision)
with scale $18D$ gives $X=A(v00)=g^{36}+Y+O(270)$.

Thus $X/g^{36}=1-g^3+g^4+g^2E+O(30)$ and
$-Y/g^{39}=1-g-E/g+O(12)$. The first unit to power 26 agrees
with its inverse here by Frobenius. Cube the second before taking
power eight. Products of two corrections in either expansion have
weight at least 36. Hence
$$
(X^{26}-Y^{24})/g^{936}=-g^4-g^2E-(E/g)^3+O(30)
=-H/g^3+O(30).
$$
Removing just the common monomial preserves this leading coefficient
since $\operatorname{lc}(g)^{936}=1$. The normalized difference has
leading trit $-\operatorname{lc}(g)\operatorname{lc}(H)$ within
the window. Undoing orientation preserves both even powers. To obtain
the coefficient of $B^7+cA^8$ multiply by $-c$, since the entrance
gives $A=X^2Y^3$ and $B=-cX^6$ in original signs to relative
precision at least $162D$, and the common factor $X^{16}$ has
leading coefficient one.

Take $L=16M=48D$. We have $h\ge14M$. Append `0211022` for
$s=1$ or `0122011` for $s=2$, then `00cc` for either unit c.
The [transfer](../contact11/README.md) gives $(d,e)=(378M,432M)$.
If $h<L$, write $r=h-15M$. Then
$$
 J=h-6M=9M+r,\qquad \boxed{J/d=(9M+r)/(378M)}.
$$
If the class vanishes at L, only $J\ge10M$ follows.
Equivalently $U=E/g^2$ gives
$H=g^6(1+U)(g+U^3/(1+U))$. The graph difference has order
$3M+r$ when detected, since $1+U$ is a unit. The centered
series $C=\epsilon t^{-15M}H$ starts at or above $-M$.
The normalized difference trit is $-C_r$, and the coefficient
in the final $B^7+cA^8$ at excess J is $cC_r$ by the transfer's
factor $-c$. These signs use the original parameter.

For the explicit [word row](../blocks/README.md#the-row-and-its-valuation)
write $A/t^{2M}=x+t^M p$, $B/t^{4M}=s+t^M q'$ and $Tf=f^3$.
The [linearization](../contact13/README.md) gives
$$
 C=t^{-M}+(-x+sT)p+(s+xT)q'\pmod {t^{M/3}}.
$$
Indeed its relative tails are $xt^M p,st^M q'$ below $4D$,
and multiplication by $\epsilon$ converts the cubic part into
$sTp+xTq'$. This includes the injection at $-M$.
Outside that row window use the polynomial.

### 3. Why the graph alone need not evolve

At $M=6561$ all three rows have $x=s=2$. The replay uses direct
integer ghosts through $6M-1$ and compares the polynomial against
the entire centered row below $M/3$.

| Units | r | Normalized trit | J/d |
|---|---:|---:|---:|
| `11121112111121222` | 243 | 2 | 122/5103 |
| `11121112112121222` | 459 | 2 | 1102/45927 |
| `11221112112121222` | 459 | 2 | 1102/45927 |

At $L=15M+460=98875$ all projected H classes are zero.
Even adding Paper I's projected E at $5M+460$ gives three zeros.
Both contact depths are strictly inside the observed window.
At full precision the stronger collision fails. All have H
visibility 98900 and E visibility 33290, but the first two projected
series differ at 98954 and 33344 respectively. This refutes
same-cutoff recovery and full-window visibility alone.

At $M=9$, `011111` and `0011111` have the same x,s and the
same **entire** $\kappa_{144}$. Append `11`. At scale 27 the
first difference in C is at offset 10 with coefficients 0 and 2
(absolute degree 415 below 432). Thus even the full transfer jet
with signs does not determine the next full class. This example
distinguishes classes, without claiming unequal child depths.

#### Transport with measurements retained

There is a composable replacement. At scale m keep A below
$3m+\delta$ and B below $5m+\delta$, with a fixed integer
$0\le\delta\le3m$. Allow a zero second trit in intermediate
states. At a tie these data evaluate the graph class below
$15m+\min(\delta,m)$. Indeed if the surplus used is l,
g is known below $3m+l$, E below $5m+l$, so errors in
$g^7,g^5E,E^3$ start at least at $15m+l$.

For a pair a,b use the [two-step windows](../realize/README.md#two-unit-steps)
$$
 Y=B-aA^2,\quad X=A^3+aA^4+A^5-bY^2,\quad W=Y^3+bY^4.
$$
Return X below $9m+\delta$ and W below $15m+\delta$.
These fit the $12m,18m$ bounds. Y is known below $5m+\delta$.
The cube errors start at $9m+3\delta,15m+3\delta$.
The fourth and fifth powers of A have errors starting at
$9m+\delta,11m+\delta$, the square of Y at $9m+\delta$,
and its fourth power at $17m+\delta$. Thus the output has the
same surplus at scale $3m$. Reduction to any smaller surplus and
common substitution commute with every step. Induction handles
all paths. The available absolute surplus stays fixed while its
fraction of the scale shrinks.

More formally, on each response state space take functions into
each term of $K_L$ with pointwise differential. For fixed L,
precomposition with a pair is a filtered chain map from child
observables to parent observables, also for the extra boundaries.
Pull back on the preimage of the child tie locus. Composition
reverses path order and commutes with precision reduction.
Evaluating the pulled-back section computes the child's class.
This distinguishes transport of observables from descent on
individual class values, which failed above.

### 4. Primitive transport for arbitrary continuation length

Use T for the formal dilation variable, and g locally for the
polynomial factor of the pulled row. The four parents are the
[explicit thirteen-unit strings](../synthesis/README.md#4-a-common-arithmetic-example).
The sparse column records negative offsets. When it is annihilated,
the remaining centered series supplies the first possible hit.

#### The reverse sparse column

Work over the polynomial ring in T over the field of three
elements. At an odd stop of scale $m=3^j$, $j\ge2$, write
$x,s$ for the two leading constants. Take the
[sparse lists](../support/README.md) through index j in the
original word parameter. Form the column
$$
 X=xT^j+\sum_{i=1}^j A_i T^{j-i},\qquad
 Y=-sT^j+\sum_{i=1}^j B_i T^{j-i}.
$$
Only the second constant changes sign. At a pair p,q put
$z=s-p$, $c=px$, $e=qz$. The column transforms exactly by
$$
 N=\begin{pmatrix}T+c(1+e)&e\\cT&T\end{pmatrix},\qquad s'=z.
$$
Indeed the leading second coefficient becomes $cx-s=-z$
and the next first coefficient receives $p-qz^2$. All
remaining coefficients obey the sparse update directly.

For $s\ne0$ write $L_s=(-x+sT,s+xT)$. Its product with
the column has degree at most j. At degree j the constant
contribution is $-x^2-s^2=1$. The remaining terms give the
[K3 graph row](../contact-class/k3/sparse.py). Thus a nonzero product of
degree d gives offset $-3^d$ and its leading coefficient is
the C trit. A zero product is exactly negative silence.

#### One primitive row per prefix

Let R be the primitive row obtained from $(-Y,X)$ by dividing
out the gcd, with a fixed choice of unit. For n more pairs put
$D=N_n\cdots N_1$ and let b be the final second constant.
If b vanishes, report nontie. If the negative test vanishes,
$$
 L_b D=gR
$$
for a **nonzero polynomial** g. Indeed the polynomial
annihilator of a nonzero column is generated by its primitive
row by coprimality. Each determinant is $T(T+c)$, and $L_b$
is primitive since its two linear factors have distinct roots.
Multiplication by the adjugate therefore shows $g\mid\det D$.

Take the nonnegative centered response series a and h at the
prefix, starting at absolute degrees $3m,5m$. Let T act by
$t\mapsto t^3$. Put $P=R(a,h)^t$ and $k=\nu_T(g)$. Then
the final nonnegative C row agrees with
$$
 g(T)P \pmod {t^{3^k m/3}}.
$$

**Proof.** In the [centered pair formula](../blocks/README.md#the-row-and-its-valuation)
the same N acts on the two series. Negative monomials stay
negative under Frobenius and the extra injection is negative.
The nonlinear remainders start at $m_i/3,m_i$ for the pair
entering at $m_i=3^i m$. This follows from the gap $2m_i/3$
in each stripped series, squaring for the first correction
and cubing the second. If the downstream row is $(U,V)$,
its product with N has common valuation
$\min(\nu U,1+\nu V)$. Indeed on $(U,TV)$ the remaining
matrix has determinant $T+c$, a unit at zero. Each earlier
pair increases the common valuation by at most one. Hence
$k\le i+\min(\nu U,1+\nu V)$. Each remainder contributes
only at or above $3^k m/3$. Also $k\le n$, so the final
graph approximation is valid below this same bound.

Consequently the constant is $g(1)P_0$. If this is zero and
the first **positive** term of P is $at^r$ with $r<m/3$,
the first nonnegative hit is
$$
 (3^k r,\ [T^k]g\cdot a).
$$
If neither test yields a hit, only the lower bound is proved.
In particular the constant must be tested before using the
valuation. Different Frobenius powers all preserve constants.

#### D6 application and implementation

On the [four parents](../contact-class/k8/README.md#d8-comparison-on-the-four-parents)
$m=729$ and $x=s$. The parent is negative-silent, so take
$R=L_x$. The first term of P is $\tau t^{27}$ by
[K10](../contact-class/k10/README.md#why-the-graded-trit-changes-sign).
Hence every silent return has normalized offset
$27\cdot3^k/(729\cdot3^n)$ and trit $[T^k]g\cdot\tau$.
Here g is monic of degree n, by following the leading row
$(b,x)$ backwards through the leading matrices. The formula
identifies graded coefficients in word orientation. It does
not assert a common substitution of the entire projected jets.

For the negative test the parent column is a monic degree-five
polynomial times $(x+xT,x-xT)^t$. Its unknown factor changes
the degree by five and preserves the leading trit. Thus x and
$\tau$ alone suffice for every continuation. Necessity already
holds on the [K8 witnesses](../contact-class/k8/README.md#d8-comparison-on-the-four-parents).

### 5. The first nonlinear contribution

We now return to a nine-unit prefix. In this section D is the
transported error scale defined in the theorem.

#### Theorem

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

#### Proof

At pair i, starting with i = 0, put $m=81\cdot3^i$.
Strip the responses by $2m,4m$, writing them as
$x+P,\beta+Q$. The tails start at $2m/3$. For appended digits
p,q put $z=\beta-p$, $e=qz$, $W=Q+pxP$. The nonnegative
parts of $t^{-m}(P,Q)$ transform by the K11 matrix N plus
two remainders. By the [pair expansion](../blocks/README.md#endpoint-check-for-the-errors)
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
pair i. Write $j=k-i$. The [row valuation](../blocks/README.md#the-row-and-its-valuation)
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
[Boundary evaluation](../contact-class/k12/boundary.py) and [layer evaluation](../contact-class/k12/layer.py)
implement the two computations separately.

#### Descent along the initial zero chain

The theorem makes a distinction between determining the whole
series and determining its first term. [K6](../contact-class/k6/README.md)
gives complete input rows at zero counts 0 through 319, the
last stationary. The [check](../contact-class/k12/check.py) uses their actual signed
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
prefixes. The finite [25-unit theorem](../contact-class/k12/README.md) resolves
the overflows at that stop separately.

#### Reading the correction in forward order

At every silent tie one can read three normalized correction
coefficients with finite memory, without knowing k or the remaining
pairs. Divide the corrections at $27,45,54$ times $3^k$ by $g_k$.
Start two registers $(a,d)$ at the constant coefficients of R
and three accumulators at zero. At a pair put $c=px$ and
$$
 f=ca-d,\qquad b=d-ef.
$$
Write $A,C,H$ for the coefficients of P at $2m/3,8m/9,m$
and $B,E,L$ for those of Q. Put $W_1=B+cA$, $W_2=E+cC$,
$W_0=L+cH$. Add the following entries in order to the three
accumulators.
$$
 \left(
 -pdA^2-qfW_1^2+bqz^2,\quad
 pdAC+qfW_1W_2+bqzW_1,\quad
 pdAH+qfW_1W_0+bqzW_0
 \right).
$$
If b vanishes, return the accumulators. Otherwise set
$(a,d)=(0,b)$ and continue. The sparse and constant updates
close on these six coefficients and the two leading constants.
In particular $C'=C+cA+eW_1$, $E'=W_2$.

To prove this rule, let $r_i$ be the common order of the pulled
row just before pair i, meaning the minimum of its two orders.
Then $r_i+i$ starts at k and never decreases. Call a pair tight
when $r_i+i=k$. At a tight pair the registers give the row
coefficients at $j=k-i$, divided by $g_k$. By multiplication by N,
$$
 (a,d)=(c((1+e)f+b),ef+b),\qquad
 (f,b)=(U_j,V_{j-1})/g_k.
$$
This inverts to the stated rule since $c^2=1$. The next pair
can be tight only for $b\ne0$, when the coefficient at order
$j-1$ is exactly $(0,b)$ after normalization. For $j=0$ the
second pivot b is automatically zero. Once tightness ends both
contributing coefficients vanish at every subsequent pair.
Substitution into the two remainders proves the formulas.
The cross terms use $2=-1$ and the shift contributes its first
tail at 45.

For an all-length sufficient test suppose the positive primitive
part vanishes below 27. At integer normalized offsets from 27
through 54 the only possible correction sites are
$27,45,51,53,54$, by the two offset formulas above. A nonzero
primitive coefficient elsewhere in this interval guarantees
a hit through twice the boundary. Otherwise search the finite
graph of register states, allowing all four pairs at every
step until b vanishes. Discard repeated states. If no terminal
triple cancels the primitive entries at 27, 45 and 54, a hit
is again guaranteed. This allows paths that need never extend
to a silent tie, so reachability alone proves no overflow.

The [finite search](../contact-class/k13/profile.py) guarantees
all-length decisions for **404 of 512** prefixes with positive
initial zeros. Beyond the 376 early hits, four have a term in
a gap and 24 exclude simultaneous cancellation. For zero initial
zeros the corresponding numbers are 359, 14 and 19, giving 392.
The exceptional positive jets distinguished at 35 are covered by
the gap argument. We make no necessity claim for either family.

### 6. Exact finite contact

Take any number of initial zeros followed by nine units, with no
interior zeros. Save a measurement of the genuine word coefficients
through A254 and B416 inclusive before receiving the continuation.
At every odd stop from 11 through 27 units return nontie or the
normalized offset, centered C trit and normalized contact. Keep
K2 recognition beyond 27.

**Finite theorem.** Exactly **291 states** are necessary and sufficient
without external labels. Thus six unrestricted stored trits are sharp,
since $3^5<291\le3^6$. If the signed ratio is supplied, three
additional stored trits are sharp. Five fixed linear readings beyond
the ratio suffice to compute the label.

**Upper bound.** The [K13 calculation](../contact-class/k13/README.md)
handles stops 13, 15, 17, 19, 21, 23, 25 and 27 and later recognition.
Of the 272 classes through 25 units, thirteen split in two and three
split in three. The largest fiber over one ratio has twelve states.
Indexing within that fiber uses three trits. Alternatively enumerate
the 291 states globally, recovering the ratio from the state.

For the additional stop at 11 units, $M=243$. The [sparse test](../../audits/chapter18/states.py)
on all 2,048 unit words gives 704 nonties and respectively 940, 264,
90, 42 and 8 first hits at depths 0 through 4. No tie is silent.
The ratio therefore supplies the answer by K4 independently of the
initial zeros. At depth i return $r/M=-3^{-i}$ with the corresponding
C trit. Use [`decode_all`](../contact-class/k13/contact27.py) to include
this stop. The original `decode` retains the K13 domain starting at 13.

**Lower bound.** Start with a single class of all reachable labels.
Refine only by answers to common continuations, omitting the 11-unit
stop and later K2 questions. The [first calculation](../../audits/chapter18/README.md)
and [independent check](../synthesis/s2/quotient.py) give the following
cumulative counts.

| Last stop | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Distinct response functions | 96 | 122 | 146 | 187 | 231 | 260 | 272 | 291 |
| Classes crossing signed ratios | 16 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

Through 17 we use all 336 continuations of two to four pairs.
Every remaining class now determines one signed ratio, so later
negative hits and nonties agree within it. Compare the silent
dictionaries on their common keys. For every pair of labels whose
entries differ at a stop, select its first differing suffix in
lexicographic order. The [second calculation](../synthesis/s2/expected.txt)
uses just 48 more distinct suffixes across the five later stops.
It checks the resulting 384 tests on all 291 states with no ratio
in the answer signature. Every state is separated. This also proves
the conditional lower bound inside the twelve-state fiber. The
intermediate counts omit questions beyond the displayed horizon,
so the 260 at 23 and K11's 265 with later recognition concern
different partitions.

For example take one initial zero and either prefix
`211112222` or `211222111`. Both previously had label
`11000010`. Append `211211112111121222`. The offsets are
13122 and zero, both with trit one. The [transcript](../contact-class/k13/results.txt)
records the separating comparisons. A new state retains its old
label and a dictionary of silent suffixes. All 118 signed ratios
determine the sparse series through degree fourteen, so the
[K4 update](../contact-class/k4/future.py) handles negative
hits and nonties. Distinct labels within one ratio have either
an old separator or a common continuation with different answers.

#### Certifying the new answers

At 27 units $M=1594323$ and the exclusive graph cut is
$15M+118098$. The [sparse enumeration](../contact-class/k9/silent.cpp)
uses fourteen slots. Of the $2^{27}$ strings, 112,780 give a
tie with every negative comparison zero. Each row counts the
strings still requiring a decision, with the positive column
covering the whole positive chain.

| After this check | No zeros | Positive zeros |
|---|---:|---:|
| Negative tests | 112,780 | 112,780 |
| Primitive row, first boundary and K2 | 8,230 | 5,482 |
| Nonlinear correction through twice the boundary | 1,104 | 128 |
| Further pair calculation | 0 | 0 |

All 128 positive overflows hit strictly below $3D$. The
[precision certificates](../contact-class/k13/README.md#precision-beyond-twice-the-boundary)
use the downstream row to bound omitted terms. The largest offset
is 111537. On the four parents of §4, the sign and graded trit
still suffice for arbitrary pair length. [Paper V §2](V.md#shortest-tests-on-the-four-parents)
recovers them from a single final answer.

### 7. A separate entrance with one interior zero

**The sharp common relative cut stays 25586**, even after
withholding the sign labels and allowing either orientation.
Use arbitrary initial zeros, five units, one interior zero and
the [four cycle 42 tails](../contact42/README.md). In order,
the final thirteen digits are
$$
 b,-b,b,b,b,\ b,j,\ b,-b,\ b,-b,\ -b,-b.
$$
At eighteen units $M=13122$, $x=s=-b$. The current hit is at
197316. Its H trit and centered trit both equal $-bj$. Observe
the simultaneous substitution orbit of projected H,E below
$14M+25586$ and $4M+25586$. Withholding x,s means keeping
the already constructed jets. Constructing E still uses s.

| Labels | Linear coefficient | Classes | Classes ambiguous in b | Ambiguous in current trit |
|---|---|---:|---:|---:|
| Supplied | +1 | 72 | 0 | 0 |
| Withheld | +1 | 60 | 12 | 0 |
| Supplied | Either | 72 | 0 | 0 |
| Withheld | Either | 40 | 32 | 0 |

These are arithmetic classes at this cut. Allowing reversal
with the labels retained does not merge any two distinct
labeled tangent classes in the sample. This need not hold
after forgetting the labels.

The [orbit proof](../contact45/README.md) uses common substitution
and the [next-tie classification](../contact46/README.md) shows
that only eight of these forty classes determine the next tie.
A current contact trit can therefore survive loss of sign even
when the next recognition decision does not. These finite results
use the response windows of the cited calculations. They do not
give unrestricted transport for words with several interior zeros.

### 8. A sign that added precision cannot recover uniformly

Return to §7. The first unit of an appended pair must equal b
for a tie. Of the 40 unlabeled classes, eight determine b at
the original cut. Four more determine it at the sharp exclusive
cut 25622 by the [finite comparison](../contact47/README.md).
For the other 28 **no common finite precision suffices**.

Here is the obstruction. Let $f=-t/(1+t)$ and put
$S=[1]+[t]-[1+t]$ using Teichmüller lifts. Multiplying by
$[1+t]$ gives $S(f)=-[1/(1+t)]S(t)$. For any fixed precision N
and z initial zeros with $3^{z+1}\ge N$, that multiplier fixes
the digit contribution after coordinate zero. At every occupied
coordinate i the factor is $(1+t^{3^i})^{-1}$. Substituting f
therefore identifies the two responses with the negatives of
those for the sign-complementary word, modulo $t^N$. Since s
also negates, g,E and H agree. The [fixed-state check](../contact47/cover.txt)
places such pairs in each of the 28 original classes for arbitrarily
large z. The pair may vary with N.

At visible relative head k, retain one more coefficient of
projected A in the same parameter. Then
$$
 b=-[t^{52488+k}]E\,/\,[t^{26244+k}]A .
$$
By the [head formula](../contact47/README.md#a-minimal-extra-intrinsic-reading)
the denominator is nonzero. Both visible heads acquire the same
sign under reversal, so this ratio descends. It separates two
possible signs in each ambiguous class with one additional bit.
The common parameter matters even when only one coefficient is
requested.
