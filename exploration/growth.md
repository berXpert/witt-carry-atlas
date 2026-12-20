# Two digits, three digits and an exceptional zero

[Internal powers](internal-powers.md) · [Sharp family](power-boundary.md) · [Finite checks](growth-checks.md) · [Zero-rise problem](../OPEN-QUESTIONS.md#can-a-zero-raise-the-order-by-half-or-more)

**Research proof on paper.** The claims below have not been checked in Lean. The normalized carry identities and scalar estimates are the [05.1 and 05.2 inputs](../lean/STATUS.md#milestone-051-results). The universal zero-rise bound and three-digit inequality remain open.

For a genuine normalized ternary word write $x=d(w)=o(A)$ and $h=e(w)=o(B)$. A unit is either nonzero digit. Write R for unit-ending words and Z for words ending in zero, including the empty word by convention. Use the scales
$$
\begin{array}{c|cc}
 & P & Q\\ \hline
\emptyset&4&2\\
w\in R&\min(3x,2h)&\min(2x,h)\\
w=v0&\min(4x,3e(v))&2\min(d(v),e(v)).
\end{array}
$$

The two proposed inequalities and a third statement are
$$
\begin{aligned}
G_2:&\quad Q(wab)\le3Q(w),\\
G_3:&\quad 2d(wabc)<9Q(w),\\
Z_*:&\quad w\in R,\quad d(w)=e(w)=H\ \Longrightarrow\ 2d(w0)<3H.
\end{aligned}
$$
All words and all appended digits are quantified. The main reduction is
$$
\boxed{G_3\ \Longrightarrow\ G_2\ \Longleftrightarrow\ Z_* .}
$$
In particular a proof of $G_3$ alone would suffice for the displacement argument in the earlier note. There is no claimed implication from $G_2$ to $G_3$.

## 1. Exact transitions before the first exceptional zero

For either unit $b$, the proposed identities are
$$
(P(wb),Q(wb))=(3Q(w),P(w)).
$$
For zero, writing $X=d(w0)$,
$$
(P(w0),Q(w0))=(\min(4X,3h),2\min(x,h))\le(3Q(w),P(w)).
$$
The inequalities are componentwise. These formulas hold on every path until a zero violates $Z_*$. The formulas for the new scales and the weak inequalities still hold on the exceptional edge itself. The next step needs separate analysis.

Consequently **two successive units multiply both scales by exactly three**. The sign choices can affect $d$, but they disappear from this pair of scales. There is an unconditional special case of this paper argument. Along a word made entirely of units no exceptional zero is possible, so at length $2k$ the scales are $3^k(4,2)$ and at length $2k+1$ they are $3^k(6,4)$. Thus $Q$ equals the next [run factor](../ternary/orders/run-law.md) $H(|w|+1)$ on every such word.

| Word | $(d,e)$ | $(P,Q)$ |
|---|---|---|
| `1` | $(2,4)$ | $(6,4)$ |
| `11` | $(5,6)$ | $(12,6)$ |
| `12` | $(4,6)$ | $(12,6)$ |
| `111` | $(6,15)$ | $(18,12)$ |

The sign that raises 4 to 5 has no effect on $P,Q$. In matrix form the update is
$$
T=\begin{pmatrix}0&3\\1&0\end{pmatrix},\quad
T^2=3I,\qquad \frac{P'}{Q'}=\frac{3}{P/Q}.
$$
This connects the old ratio pairs to the growth problem. On R, $P/Q$ is $3/(e/d)$ clipped to $[3/2,2]$. In the interior this is the familiar two-cycle. Outside that interval the scales discard the excess. In particular the rule does not say that the raw $(d,e)$ always triple in two steps.

Here is the entire equality test in the absence of an exceptional zero, with $b,c$ units.

| Digits | When $Q(wab)=3Q(w)$ for the displayed pair |
|---|---|
| $bc$ | Always |
| $0b$ | $w\in R$ and $3h\le4x$ |
| $b0$ | $w\in R$ and $d(wb)\ge3x$ |
| $00$ | Never |

Indeed $Q(w0b)=P(w0)$. For $w\in R$ this is $\min(4x,3h)$, even at $h=x$ because $X\ge x$. For $w\in Z$ it is $4x<3Q(w)$. For $b0$ use $2\min(d(wb),e(wb))$ and the unit comparisons below. For $00$ use $2X$ and the strict zero bound at equality.

### A scalar shortcut for controlling the rows

Write $p_j$ for the normalized difference ghosts, with $p_0=A$ and
$$
p_j=\sum_{i=0}^j r_i^{3^{j-i}}/3^{j-i},\qquad r=(A,B,C,D,\ldots).
$$
Use compatible integral lifts and compare coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. A lower order bound means all coefficients strictly below it are negligible. Keep divided powers until excluded by degree. Put $\phi f=f(t^3)$, $L_j=p_j-\phi p_{j-2}$ for $j\ge2$, and
$$
\psi_j(b,Y)=D_j(b,Y)-D_{j-2}(b,Y^3).
$$
Subscripted $D_j$ is the scalar correction. The 05.1 update gives $L'_j=L_{j+1}-\psi_j(b,A)$ in this comparison, by lift stability. Initially $L_j=\psi_j(0,t)-\psi_j(1,t)$.

For a unit we only need
$$
o(\psi_{2k})\ge3\cdot3^k,\qquad
o(\psi_{2k+1})\ge6\cdot3^k\qquad(k\ge1).
$$
For even rows the first terms cancel by 05.2, including the $D_0$ formula at $k=1$. For odd rows extend the scalar window strictly below $6q$, $q=3^k$. In the [product formula](scalar-bounds.md#ordinary-indices) every denominator index $i<6q$ has valuation at most $k+1$, so the product difference is divisible by $3^k$ locally. A degree not divisible by $q$ is negligible after dividing. All remaining positive degrees below $6q$ are covered by the sharp 05.2 result through $5q$. For $k=0$ the window is already complete. This leaves exactly the same two terms after tripling the argument exponents of the earlier odd row. For zero the first possible degree of $\psi_j$ is $3^{j-1}$.

### Simultaneous induction

Carry these bounds at every good prefix:
$$
\begin{aligned}
o(L_{2k+1})&\ge (3/2)3^k Q &&(k\ge1),\\
o(L_{2k})&\ge (3/2)3^{k-1}P &&(k\ge2),\\
o(L_2)&\ge 3P/2 &&(w\in R).
\end{aligned}
$$
At Z also maintain $h>2x$, $Q>4x/3$, $P>2x$, $o(C)\ge P$, with equality when $P<4x$. At the empty word the bounds follow from the initial scalar formula, $x=1$, $h=4$, and $o(C)=6$ by row two.

Once $P'\le3Q$ and $Q'\le P$ are shown, the shifted terms satisfy all required bounds. For the corrections use $P'\le6x$, $Q'\le4x$ on a unit and $P'\le4x$ or $P'\le3x$ on zero (the latter suffices when $x=h$), $Q'\le2x$. In particular $o(\psi_2(b,A))\ge9x$ for a unit. For the last scale bound at a unit use $3P'/2\le9x$. The zero correction to $L_2$ needs no estimate because that bound is required only at R. The higher zero corrections suffice starting with $3^2 x$ for $L_3$ and $3^3 x$ for $L_4$.

Here are the order arguments giving the scale inequalities and updating Z. At R expand $L_2$. Since $3h,9x\ge3P/2$,
$$
C=A^3+O(t^{3P/2}),\qquad o(C)\ge3\min(x,h).
$$
At both R and Z one has $D=B^3+O(t^{9Q/2})$ by expanding $L_3$. Indeed $3o(C),9x,9h,27x$ are all at least $9Q/2$. In Z use $P\ge3Q/2$, immediate from the scale definitions. These are field comparisons after all lower divided powers have been excluded. Fractional cutoffs mean every integer degree strictly below the cutoff.

* **R to a unit.** The one-digit formula gives $B'=C+O(t^{\min(4x,2x+2h)})$, retaining the possible contribution of $bA^2B^2$ when $h<x$. If $h\ge3x/2$, then $e'=3x$. If $h<3x/2$, then $3\min(x,h)$ and both correction bounds exceed $2h$, so $e'>2h$. Use $d'=\min(2x,h)$ except at a cancelling tie where $d'>2x$. In all cases $Q'=P,\ P'=3Q$.
* **Z to a unit.** Here $d'=2x$ and $B'=C+bA^4+O(t^{5x})$. Hence $Q'=P$ even if the terms cancel at $4x$. Also $P'=\min(6x,2P)=3Q$, using $Q=2\min(x,e(v))$ at $w=v0$. This last identity follows from the zero rule, including a rise.
* **R to zero.** $X=\min(x,h)$ unless $x=h$. The definition gives $P'\le3Q,\ Q'\le P$. On a good edge $X<3\min(x,h)/2$. Hence $Q'>4X/3$ and $P'>2X$. The zero rule $B'=C-AB(A+B)$ gives $e'\ge3\min(x,h)>2X$.
* **Z to zero.** $X=x$, $P'=4x\le3Q$, $Q'=2x\le P$. The same formula for $B'$ gives $e'>2X$.
* **Third coordinate on either zero edge.** With $F=AB(A+B)$, the [exact formula](fourth-coordinate.md) is
$$
C'=D+F\left(C(C-F)-(A^2+AB+B^2)^3\right).
$$
  At R the correction has order at least $9\min(x,h)\ge9Q/2$. Thus $C'$ agrees with $B^3$ strictly below $9Q/2$, which suffices since $P'\le3Q$. In particular when $x=h$ a rise can put $4X$ beyond the comparison range, but $P'=3h$ still lies inside it. At Z the correction has order strictly greater than $8x$ and $9Q/2>6X$, so the agreement holds through $6X$. In either case $o(C')\ge P'$ with equality if $P'<4X$.

This closes the induction. It uses no assumption on the size of a unit cancellation.

## 2. The converse, including the exact threshold

Suppose a first exceptional zero occurs at $w$ with $x=h=H$ and $X=d(w0)\ge3H/2$. The preceding table shows that $w=vb$ came from an R tie $d(v)=p$, $e(v)=2p$, with $b$ cancelling and $H=3p$. Indeed the Z to unit case has $e'\ge P>2x=d'$, and all R cases other than a cancelled tie have $e'>d'$.

The zero formulas at this first exception give $e(w0)\ge3H$ and $o(C(w0))=3H$. More precisely $C(w0)$ agrees with $B(w)^3$ below $9H/2$. Thus for either unit $c$,
$$
d(vb0c)\ge3H=9Q(v)/2.
$$
This contradicts $G_3$ even at equality. It proves $G_3\Rightarrow Z_*$.

If $X>3H/2$, then $Q(w00)=2\min(X,e(w0))>3H=3Q(w)$, violating $G_2$. If $X=3H/2$, the two zeros give only equality. Another pair of digits resolves this case.

1. At $z=w00$, $d(z)=3H/2$, $Q(z)=3H$ and $e(z)=3H$ by the leading $C(w0)$ term. Also $o(C(z))\ge9H$. For the latter, the shifted bounds at $w0$ still give $o(L_3(w0))\ge9H$ by $Q(w0)=2H$. In its expansion $B(w0)^3$ and $C(w0)^3/3$ both start at least at $9H$, giving $o(D(w0))\ge9H$. The zero correction is later.
2. Choose the unique cancelling unit $a$ at $z$. Then $d(za)>3H$ and $e(za)=6H$ from $aA(z)^4$. To control $C(za)$, note that at $w0$ the shifted even bound is $o(L_4(w0))\ge(9/2)P(w0)=27H/2$, since $P(w0)=3H$. Thus $o(L_3(z))\ge27H/2$ by the zero correction at $9X$. The next unit correction starts at $9X$ as well, giving $o(L_2(za))\ge27H/2$. Expanding yields $o(C(za))>9H$.
3. For either unit $b$, $d(zab)=6H$ and $e(zab)>9H$. Hence $Q(zab)>9H=3Q(z)$.

So even the equality case forces a two-step violation. This proves $G_2\Rightarrow Z_*$. Section 1 supplies the reverse implication.

**Finite consequence.** Subject to the [earlier graph and block calculation](../ternary/divisibility/witt-divisibility.md#3-checking-the-remaining-finite-cases), the first exception requires $H\ge252$. Immediately after it $Q=2H$, and all later first and second orders are at least $3H/2$ and $3H$ respectively by the carry bounds in that calculation. No later prefix has $Q<252$. If the exception is the last of the two digits the weak bound still holds, and if it is the first then the starting scale is $H$. Thus $G_2$ holds at all lengths for $Q<252$ on those inputs.

## 3. Which triples still need work?

Assume $Z_*$ throughout this section. If $u=wab$ then $Q(u)\le3Q(w)$. A final zero gives $d(u0)<3Q(u)/2$ by the zero rule. A final unit after a zero gives $2d(u)<3Q(u)/2$. A unit after a unit gives $Q(u)$ except at a cancelling tie. **Only a final unit cancellation with a unit immediately before it needs further study.**

For three units, $Q(wab)=3Q(w)$ exactly. At a tie at $wab$ the child has $e(wabc)=3d(wab)=9Q(w)/2$. Away from a tie the unit transition gives $d(wabc)<e(wabc)$. Thus the all-unit part of $G_3$ is precisely the assertion that every word ending in at least three units has $d<e$.

The remaining triples have form $0bc$ with $b,c$ units. The following list is sufficient. A test on a cancelling digit always means the unique raised child, when there is one.

| Starting prefix | Remaining test |
|---|---|
| R, $3h=4x$ | Test the cancelling child of $w0b$ if tied, against $6x$. |
| R, $h=2x$ | For the sign $b=-[t^{2x}]B(w)$ test $d(w0bb)<9x$. |
| Z, $w=v0$ with $3d(v)=4e(v)$ and $v$ in R | Test the repeated signs at $w0bb$ against $9x$. |

Here is the reduction. Let $T,J,U$ denote $A,B,C$ at $w0$ and $m=o(T)$. For a repeated sign the [one-digit formula](../lean/WittCarryAtlas/Ternary/RepeatPredictor.lean) gives
$$
A(w0bb)=U-T^2(J-T^3)-bJ^2-T^7-bT^8+bT^2J^2-T^4J.
$$

For R with $3h<4x$ we have $3h<4m$ since an equal-pair rise has $m\ge x$. Then $o(U)=3h$ and the next pair cannot tie. For $3h>4x$, $m=x$, $o(U)>4x$, and only $c=b$ cancels. Here $J-T^3=C-A^3-ABT-B^3$. For $4x/3<h<2x$ its order is strictly above $3h-2x$, and $o(J)\ge3x$. The $U$ term therefore gives $3h<9Q(w)/2$. For $h>2x$ the order of $J-T^3$ exceeds $4x$ and $o(U)>6x$, hence the response starts at $6x$. At $h=2x$, writing $\ell=[t^{2x}]B$, the terms $U$ and $-T^2(J-T^3)$ each give $\ell$ at $6x$, and $-bJ^2$ gives $-b$. Thus only $b=-\ell$ can rise above $6x$. In these comparisons use $U=B^3$ below $9Q/2$ by the zero formula.

For Z, $m=x$, $o(U)>6x$ from $h>2x$ and $9Q/2>6x$. Only a repeated sign needs testing. If $o(J)<3x$ the degree is $2x+o(J)$ and if $o(J)>3x$ it is $5x$, both below $9Q/2$. At the empty prefix $o(J)>3x$ follows from $o(C)=6$. Otherwise write $w=v0$. The comparison for $C(w)$ above shows that $o(J)=3x$ requires $e(v)=x$, so $v$ is in R with $d(v)\ge x$. Then $h\ge3x$, $Q(w)=2x$, and $J-T^3=-A(v)^3$ below $9x/2$. Indeed $C(w)$ agrees with $B(v)^3$ there, the product in $J$ starts at least at $5x$, and $T=A(v)+B(v)+B(w)$. Consequently $d(v)<4x/3$ gives degree $2x+3d(v)$ and $d(v)>4x/3$ gives $6x$. Only the equality case remains.

These reductions do not presume the experimental suffix classification. A proof of the three-digit bound would also establish the strict zero-rise bound and, via the earlier divisibility argument, $e<2d\Rightarrow6\mid e$.
