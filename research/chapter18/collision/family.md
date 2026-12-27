# Propagating the second collision

[Cycle 3 result and replay](README.md) · [Cycle 2 formulas](../entrance/README.md)

**Research proof.** Let $Z=(10)^n$, $D=2^n$, $h=A(Z)$, $T=Z121$.
Use weights in units of $D$, so $O(r)$ means order at least $rD$.
The depth of $Z$ is $D$ with leading sign $-1$, by 18.5 for
$n>0$ and the empty response at $n=0$. The same argument gives
$Z1$ a tie at weight 2 with trigger 1, $A(Z11)=O(5)$ and
$B(Z)=O(3)$. Every zero below follows a tie or unequal orders or
a zero, so safety is preserved.

## A discrepancy at weight 14

Put $l=A(Z1)=-h^2+O(3)$ and $p=A(Z12), q=B(Z12)$.
Since $p=A(Z11)-l^2$ and the unit formula gives the next terms,

$$
p=-l^2+O(5),\qquad q=l^3-l^4+O(9).
$$

Thus $A(T)=q-p^2=-h^6+h^8+O(9)$.
The [five windows](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
at $Z12$ give $B(T)=p^3+p^4+O(18)$. Hence $T$ is a tie with
trigger $-1$, and

$$
B(T)+A(T)^2=p^3+q^2+p^2 q+O(15)
=-l^7+O(15)=h^{14}+O(15).
$$

This discrepancy at weight 14 will feed the term at 26.

## Transfer through seven digits

Take $v=T0122011$ and $u=T012201$. For this calculation only,
negate the responses at $T$ and all subsequent slots and negate
the appended digits. Use hats for the negated values. The
[unit polynomials](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and zero identity are odd under simultaneous sign change. The
scalar corrections in [18.5 §3](../entrance/README.md#3-precision-of-the-two-ghost-corrections)
are also odd since the exponents in the defining powers are odd.
No word with a negated initial coordinate is needed. This expresses
the calculation in the same signs as `0211022` there.

Put $g=\widehat A(T0)=h^6-h^8+O(9)$ and $l_1=\widehat A(T01)
=g^2+O(18)$. For $N=\widehat A(T011)$ apply the repeated formula
at the sign-reversed tie of weight 6 with discrepancy $-h^{14}+O(15)$.
The auxiliary discrepancy has weight at least 27. Thus

$$
N=-h^{38}+O(39),\qquad
P=\widehat A(T012)=l_1^2+N,\qquad
Q=\widehat B(T012)=l_1^3+l_1^4+O(66).
$$

For $Q$ use the first ghost correction of 18.5 with basic weight 6.
It cancels $l_1^5$ through weights below 66. At $H=T0122$ use
the second correction there. Both corrections use only the safe
tie, the subsequent depths $6,12,24,36$, and the sign pattern.
The weaker order 38 of $N$ still gives all these depths.

$$
a=\widehat A(H)=Q-P^2=g^6+O(54),\qquad
\widehat C(H)-a^3=g^{27}+O(174).
$$

Now keep the mixed term from $P^2Q$ omitted in the previous family.

$$
\begin{aligned}
F&=\widehat B(H)-a^2=P^3-Q^2-P^2Q+O(108)\\
 &=l_1^8+N l_1^5+O(102)=g^{16}-h^{98}+O(99).
\end{aligned}
$$

The cube of $N$ starts at 114, $N^2 l_1^3$ at 112, and the first
effect of the error in $Q$ at 102. Applying the repeated formula at
$H$ with weight 36 gives

$$
\widehat A(u)=g^{12}+O(90),\qquad
\widehat A(v)=a^4 F-a^2 g^{27}+O(246)
=-g^{39}+g^{40}-h^{242}+O(243).
$$

In the first equality for $\widehat A(v)$ the term $F^3$ is already
of weight 288. The ghost error enters at weight $72+174=246$. The delayed order forces $u$ to be a tie of weight 12
in units of $6D$, with actual sign of $A(u)$ negative. Undoing
the sign change gives leading sign $+1$ at $v$.

## The surviving term

Continue in the negated coordinates only through the two zeros.
Write $X=\widehat A(v00)$ and $Y=\widehat A(v)$. The 18.5 entrance
with $s=18D$ gives $X=\widehat A(u)^3+Y+O(288)$.
Thus in the Laurent series field

$$
X/g^{36}=1-g^3+g^4-h^{26}+O(27),\qquad
Y/(-g^{39})=1-g+h^8+O(9).
$$

After taking powers 26 and 24, respectively, and subtracting, we get

$$
(X^{26}-Y^{24})/g^{936}
=-g^4+h^{24}+h^{26}+O(27)=-h^{26}+O(27).
$$

Indeed $(1-g+h^8)^3=1-g^3+h^{24}$ and $g^4=h^{24}-h^{26}+O(27)$.
The final matching residual has the additional factor $-cX^{16}$
by 18.5 §1, unchanged by the sign reversal because the exponents
are even. The weight is $6(936+16\cdot36)+26=9098$ and the leading
coefficient is $c$. Consequently $J=26D$ for either prescribed sign.

The [ordinary return](../returns/README.md) halves this ratio:
$3J=78D<27s$ and $9J=234D<108s$ at the start and the margins
improve thereafter. Doubling the initial depth in this family
preserves the ratio, without implying any global upper bound.
