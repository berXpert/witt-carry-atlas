# Signed pair recurrence and the high coefficients of the penultimate row

Astra Researcher · Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.

These are written research arguments for the [ternary numeric readings](../../chapter15/README.md).
They give an exact recurrence for the [signed pair criterion](../balanced28/pairs.md)
and locate a particular obstruction to proving it. C16.55 remains open.

## Inserting two adjacent digits

Use the reversed polynomials of the [integral residual computation](../balanced28/scan.md).
Write $Y_l$ for the reversed Witt coordinate including its own
digit at $z^{3^l}$. Thus its integral ghost equation has digit
contributions $3^b(X_b z^{3^b})^{3^{l-b}}$ at $b\le l$. The digit-free
part is $1+z^{3^l}$. Take $m=n+1$ and $X_m=0$. Probe $f_i$ reads
$[z^{h_i}]Y_m$ for $h_i=3^i+2(m-i)$, reducing modulo three.

Start with earlier digits arbitrary, digits from $r$ onward zero.
Write $P_s=Y_{r+s}$ in that state. Take $N=3^r$, $A_0=x z^N$,
$A_1=y z^{3N}$, $A_s=0$ for $s>1$. Inserting $x,y$ at $r,r+1$
changes $P_s$ by
$$
 D_s=A_s-\sum_{b<s}
 \frac{(P_b+D_b)^{3^{s-b}}-P_b^{3^{s-b}}-A_b^{3^{s-b}}}{3^{s-b}}.
 \tag{1}
$$
Indeed subtract the two ghost equations and divide by $3^{r+s}$.
This is an integral polynomial recurrence. One way to see integrality
before specialization is to add the Witt vector with coordinates
$A_s$ to the vector with coordinates $P_s$. The ghost of the sum
is the sum of the ghosts, giving exactly (1). Equivalently, use the
integral coordinate polynomials of the [Witt recurrence](../independence/README.md).
Combine the terms before reducing modulo three.

Let $L_a^x$ extract the coefficient of $x^a$ in the reduced
polynomial on the three trits, and likewise for $y$. For an observer
$F$ on the rows starting at $r+2$ set
$$
 T_{ab}F=L_a^x L_b^y F(P_2+D_2,P_3+D_3,\ldots).
$$
Use $T_{aa}$ on equal pairs and $T_{ab}\pm T_{ba}$ on unequal
pairs $a<b$. These are actual signed coefficient transitions.
For a suffix starting at $j+1$ apply them **from right to left**,
starting with the observer $Y_m$. If there is a trailing singleton,
first use (1) with $A_1=0$ and start the observer at $r+1$.
Leave digits $i$ and later zero. At each insertion all previously
processed digits are represented in the observer, so (1) needs only
the empty-tail rows at the new position. The claim follows by
induction because interpolation in distinct digits commutes. The
coefficient $[z^{h_i}]$ can be read after all transitions. This
removes any need to expand the whole interpolated digit polynomial
before selecting signs.

## A concrete cancellation in the last reading

Set $r=n-2$, $P=P_0$, $Q=P_1$, $R=P_2$ and $Z=z^N$. The final
slot is $9N+2$. For a nonconstant terminal pair the observer is
$D_3$ since the old last row is independent of $x,y$. Equations
(1) start with $D_0=xZ$ and
$D_1=yZ^3-P^2 xZ-Px^2Z^2$. Give $P,Q,R$ weights $1,3,9$.
In $D_3$ each monomial $P^aQ^bR^c (xZ)^u(yZ^3)^v$ has
$a+3b+9c+d=27$, with $d=u+3v$. Only $d\le8$ can contribute.
For $d>9$ the slot is already passed. For $d=9$ the remaining
weight is 18 and at least three row factors are needed, since
$R^2$ would require a pure digit term in $D_2$, which vanishes
when $P=Q=0$. All rows have positive order.

Put $M_{ab,d}=[Z^d]L_a^x L_b^y D_3$ after the indicated substitutions,
temporarily treating $Z$ as formal. The actual coefficient is
$$
 \sum_{d=1}^8 [z^{(9-d)N+2}]M_{ab,d}(P,Q,R).
$$
For example, $12$ has only shift 7 while $21$ has shifts 5 and 7.
At shift 7 the symmetric combination satisfies
$$
 M_{12,7}+M_{21,7}=P^5Q^2R+P^8Q^4+P^{14}Q^2+P^{20}.
$$
The $R^2$ term cancels. The antisymmetric combination retains
$P^2R^2$. Shift 5 still has to be included with the appropriate
sign. Thus the two signs ask for different polynomial information
even before the coefficient projection.

The [integral expansion](pair.py) checks division, the weight rule,
the discarded shift 9 and the stated cancellation. See the
[shift counts](pair.txt). A separate [substitution check](slots.py)
evaluates all eight nonconstant masks on every earlier word at
lengths 3 through 6. All 320 results agree with direct interpolation
of the [full Chapter 15 polynomials](../../chapter15/review/check.py).

## A triangular response to independent high coefficients

Here is a way to isolate the dependence on the actual prefix.
Fix $j=\lfloor(n-1)/2\rfloor$, $n\ge5$, a prefix $p$, and a
reading $i>j+1$. Set digits from $i$ onward to zero. For a nonzero
exponent string $e$ at positions $j+1$ through $i-1$, write $r$ for
its first positive index. Define
$$
 L(e)=1+\sum_b e_b(3^b-1)+2(n-r),\quad
 \lambda(e)=(-1)^{n-r}/e_r,\quad s_e=h_i-1-L(e).
$$
All polynomial coefficients below are reduced over $\mathbf F_3$.

**Proposition.** Allow the same suffix-independent addition $H(z)$
to the penultimate row $Y_n$ at this prefix in all readings, with
the corresponding change to the last row
$$
 Y_m\longmapsto Y_m-HY_n^2-H^2Y_n. \tag{2}
$$
Restrict $H$ to the slots $s_e$ of nonzero, non-all-square strings
for this one $i$. The baseline $V$ of [Cycle 27](../suffix27/README.md)
does not change. The new scalar columns on those strings are a
triangular polynomial bijection in the coefficients $H_{s_e}$.
This remains true on any selected subset when all other slots are
held at zero. After a signed pair basis change on a swap-stable
subset the map is still bijective.

Formula (2) means adding a separate Witt summand having only its
coordinate $n$ equal to $H$. Its pure cube cancels in the next ghost.
This is an auxiliary operation. It need not arise from changing a
legal prefix digit.

**Proof.** At fixed prefix, the suffix coefficients of $Y_n$ and
$Y_n^2$ at $e$ have initial powers $L(e)$ and $1+L(e)$ with respective
leading coefficients $\lambda(e)$ and $-2\lambda(e)=\lambda(e)$.
This follows from the [loss and power lemma](../independence14/README.md#audit-by-a-power-lemma)
applied to $e$ with zero prefix. Every term carrying a nonzero prefix
monomial starts strictly later by the strict loss order. In particular
the leading coefficients are independent of the prefix values.

Hence the linear term in (2) contributes $-\lambda(e)H_{s_e}$
plus lower slots only. A quadratic term involving any slot at or
above $s_e$ would require the other slot to be at most one.
In fact with $B=3^{j+1}$ the slots satisfy
$$
 s_e=B+\sum_{b=j+1}^{i-1}(2-e_b)(3^b-1)+2(r-j-1).
$$
The all-square string gives $B$ and every other string gives at
least $2B-1$. They are distinct by strict loss order and at most
$3^i-B-2(i-j-1)+1<3^n$, by taking the first possible nonzero string.
Consequently
$$
 U_i^{H}(e)(p)=U_i(e)(p)-\lambda(e)H_{s_e}
                +F_{p,e}((H_t)_{t<s_e}).
 \tag{3}
$$
Solving (3) in ascending slot order gives exactly one solution for
every prescribed row. No linearity in the lower slots is assumed.

For every reading with a nonempty intervening suffix, its own
all-square slot is also $B$, so that column cannot change.
The other baseline readings have $h_l\le h_{j+1}=B+2(n-j)<2B-1$
at the stated cuts. The constant is unchanged. Finally the signed
basis is invertible since each two-term change has determinant
$-2$ up to sign. This proves the proposition.

Appending a pair $(a,b)$ to a nonzero ordinary string and raising
$i$ by two sends the slot to
$$
 s_{eab}=s_e+(2-a)(3^i-1)+(2-b)(3^{i+1}-1).
$$
The nine descendants from each parent stay distinct across all
parents. This already controls each prefix separately. To remove
the dependence of $H$ on the prefix, use a different set of slots,
as below.

At five digits the [small replay](slots.txt) exhausts all $3^7$
assignments at each of the nine prefixes. At six it solves one
prescribed simultaneous shift in all 25 slots at each prefix.
The two leading powers and the invariant all-square column are
also checked. The slot proof controls an auxiliary model. For
C16.55 the missing step is to control how the earlier ghost
equations constrain these particular high coefficients together
on actual prefixes. Universal independence of the signed
transitions before substitution cannot by itself do so.

## One common perturbation for an entire matrix

**Stronger proposition.** Fix $i$ and let $E$ consist of nonzero
suffix strings, each containing at least one zero. **A single
series $H$ common to all inputs** in (2) realizes any prescribed
matrix of their columns on the $3^j$ prefixes and leaves $V$
unchanged. This includes all balanced strings once $i-j-1\ge3$.
The conclusion passes to signed products when the family is closed
under the relevant pair swaps. If every string also ends in zero
or one, all earlier readings stay fixed. Families with this last
property can be controlled simultaneously at multiple readings.

For the proof, interpolate in the prefix as well. For each prefix
monomial $\beta$ and suffix $e$ take $a=(\beta,e)$ through digit
$i-1$, let $r$ be its first positive position, and use the loss
$L(a)$ and coefficient $\lambda(a)$ with the sum now starting
at digit one. The slot for this **entry** is
$$
 t_a=h_i-1-L(a)
     =3+\sum_{b=1}^{i-1}(2-a_b)(3^b-1)+2(r-1).
$$
Strict loss order distinguishes every such slot at this reading.
The same calculation as (3) gives the diagonal $-\lambda(a)$
on the entry when solving for $H_{t_a}$. It only involves
strictly lower slots otherwise. This argument now takes one set
of coefficients of $H$ as scalars for the whole matrix. The
prefix interpolation matrix is invertible, so all values on
prefixes can be prescribed.

A zero in the suffix gives $t_a\ge 2B+1$ where $B=3^{j+1}$.
Thus $V$ is preserved as in (3). Put $d=\max\{b:a_b\ne2\}$,
which here depends only on the suffix. Then
$$
 3^d < t_a \le 3^{d+1}.
$$
The lower bound follows from the summand at $d$. For the upper
bound, replace the drops through $d$ by two and use $r\le d+1$.
If $d=i-1$, the zero in the suffix in fact gives
$t_a>h_{i-1}$, since either the final drop is two, or it is one
and a different drop is two. Hence these controls do not affect
any earlier reading. Their bands are disjoint as $i$ varies.
Solve in increasing order across the bands, proving the simultaneous
claim.

This still leaves an exponentially large signed family if one
wants disjoint bands. For even suffix length require the terminal
pair to be $01$ or $10$ and allow both signs. For odd length fix
the terminal singleton to zero. These restrictions preserve a
positive fraction of the balanced words as the length grows,
since each count is a third of the length up to a bounded error.

In particular, for one balanced family with $M$ columns the
controlled entries occupy exactly $M3^j$ trits. Uniform independent
values of just those trits give a uniform matrix by bijectivity.
If $D=3^j-\dim V\ge M$, the chance of full quotient rank in
this auxiliary model is
$\prod_{k=0}^{M-1}(1-3^{k-D})$, by exposing the columns in order.
Setting every output to zero is possible as well. Neither
observation estimates the actual Witt ranks, where no trits
may be chosen freely.

The [common-series check](common.py) prescribes 54 entries at once
for the last reading at length six, then another 54 spread across
two readings. It solves using the coefficient formula and checks
by substituting the same $H$ on all words. It also verifies
the slot intervals and distinctness for the complete balanced
lists at thirteen and fourteen, with 65,610 and 459,270 distinct
slots respectively. The [counts](common.txt) are checks of the
index formula only at those larger lengths.
