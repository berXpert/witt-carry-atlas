# Why four long delays triple the excess of two short delays

Base `993a4173789309bfd8948ce642afe3ea7faf02cb`. Conditional research proof
and finite certificates, not yet formalized. This explains the
[length-19 contrast](../cover/README.md) and the earlier
[six-ending computation](../sixgaps/README.md).

## One test at the prefix

Use the [transfer notation](../transfer/README.md) for A, B, C and
the precision windows. Put $R=C-A^3$. Let $v=u0$, with A of order D
at both u and v. Assume

$$
\operatorname{ord} B(u)\ge5D/3,\quad \operatorname{ord} B(v)=3D,
\qquad W_2(u)\ge10D,\quad W_2(v)\ge18D,\quad W_3(v)\ge30D,\quad W_4(v)\ge48D.
$$

For a sign a put $T=A(v)$, $X=A(vaa)$ and $J=X+T^5$.
Suppose $\operatorname{ord} X=5D$ and
$\operatorname{ord}J=5D+\delta$ with $0\le3\delta<2D$.
The [repeat formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
makes X independent of a below $6D$ since its sign-dependent terms
begin with $-a B(v)^2$. Thus the hypotheses apply to both signs.

Append any of the following suffixes to v. Let s be an arbitrary sign.
Each endpoint is a tie, with delayed child a.

| Group | Suffix | Depth | Delayed order |
|---|---|---:|---:|
| L | $a,a,s,-a,-a$ | $18D$ | $45D+3\delta$ |
| S | $a,-a,-a,0,a$ | $12D$ | $39D+\delta$ |

The following certificate gives the excesses on the two sides. Subtract
the first excess from the second to get the S gap. The L gap is triple
that difference because D agrees on each pair.

| v | D | δ | δ on negative | L gap | S gap |
|---|---:|---:|---:|---:|---:|
| 12220220 | 54 | 18 | 24 | 18 | 6 |
| 122112220220 | 486 | 54 | 18 | −108 | −36 |
| 12220220220220 | 972 | 0 | 0 | 0 | 0 |
| 12221222220220 | 1458 | 54 | 81 | 81 | 27 |
| 12222222220220 | 1458 | 54 | 81 | 81 | 27 |

## Common coordinates and ghost errors

In the proof $O(k)$ means **order at least kD**. Let $U=A(va)=-aT^2+O(3)$.
Because $A(vaa)=X$, we have $B(va)=X+aU^2$ of order $4D$.
Write $A(va,-a)=X-aU^2$ in characteristic three.

First $R(va)=O(10)$. Indeed the two shifts from u give the
[scalar errors](../transfer/README.md)
$-\Delta_1(0,A(u))-\Delta_0(a,T)$, with inherited error negligible
below $10D$. Ghost two reduces to C below $12D$. Through scalar degree
nine the combined expression is $(T^9-A(u)^9)/3$ modulo
$3\mathbb Z_{(3)}$. Choose lifts with $T=A(u)+B(u)$. The linear
term in $B(u)$ has coefficient divisible by three after division
and all higher terms have order at least $10D$. The unit update yields

$$
B(va,b)=U^3+bU^4+O(10)
$$

for either sign b. Thus both have order $6D$. At $vab$ the window
$W_0\ge18D$ follows from $W_2(v)\ge18D$ and the two sign costs.
Ghost two thus gives $C(vab)=A(vab)^3+O(18)$.

Let w be the prefix after the first three appended digits in either
group, and put $P=A(w),Q=B(w)$. The unit update and the preceding
ghost comparison give

$$
\begin{array}{lll}
L:& P=U^3+aU^4+O(10),& Q=X^3+O(18),\\
S:& P=U^3+U^2 X+O(10),& Q=(X-aU^2)^3+O(16).
\end{array}
$$

Indeed in S the square $a(X-aU^2)^2$ cancels $-aU^4$.
In either case P has order $6D$. For Q the orders are $15D,12D$.

Now apply the [three-shift comparison](../amplify/README.md)
from v to w. The inherited discrepancy vanishes below $30D$.
The last two scalar defects start at least at $21\cdot2D$ and
$9\cdot4D$, and the first contributes $-\Delta_2(a,T)=T^{27}+O(30)$
modulo negligible coefficients. Ghost two reduces to C below $36D$
or better. Consequently

$$
R(w)=T^{27}+O(30),\qquad
W_1(w)\ge\min(48,81,54,84)D=48D.
$$

## Long continuation

Put $H=A(w,-a)=Q+aP^2$ and $K=B(w,-a)=P^3-aP^4+T^{27}+O(30)$.
Their orders are $12D,18D$. The child $A(w,-a,-a)=K+aH^2$ has
order $18D$. At $w,-a$ the scalar cost is $54D$ and ghost two is
valid below $54D$, so C agrees with $H^3$ below $48D$.
The unit formula followed by appending a gives the delayed response

$$
\begin{aligned}
F_L &= H^3-aK^2+H^2 K+O(48)\\
    &= Q^3-aP^5 Q+aP^3 T^{27}+O(48)\\
    &= X^9+T^{30}X^3-T^{45}+O(47).
\end{aligned}
$$

Here $H^3=Q^3+aP^6$, $-aK^2=-aP^6-P^7+aP^3T^{27}+O(48)$
and $H^2K=P^7-aP^5Q+O(48)$. In the last line
$P^5=U^{15}+O(32)=-aT^{30}+O(32)$ and $P^3=-aT^{18}+O(21)$.

## Short continuation

Put $H=A(w0)=P+Q$ and $K=B(w0)=P^3+R(w)-PQH$.
Their orders are $6D,18D$ and $A(w0a)=K-aH^2$ has order $12D$.
The zero-shift comparison gives $C(w0)=Q^3+O(48)$ since its
digit cost is $54D$ and $W_1(w)\ge48D$. Repeating a gives

$$
\begin{aligned}
F_S &= C(w0)-H^2(K-H^3)-aK^2+O(42)\\
    &= Q^3+P^4Q-aP^6-P^2T^{27}+O(42)\\
    &= U^{12}X^3-aU^{17}X-U^6T^{27}+O(40)\\
    &= T^{24}X^3+T^{34}X-T^{39}+O(40).
\end{aligned}
$$

Indeed $Q=X^3-aU^6+O(16)$ and $P^4=U^{12}+U^{11}X+O(28)$.
The three copies of $-aU^{18}$ cancel. The substitutions use
$U^{12}=T^{24}+O(27)$ and $U^6=T^{12}+O(15)$.

## The shared polynomial

Set $M=X^3+T^{10}X-T^{15}=J^3+T^{10}J$.
The two computations give $F_S=T^{24}M+O(40)$ and $F_L=M^3+O(47)$.
For positive δ the linear term in J wins. When δ is zero the two
leading coefficients of $J^3$ and $T^{10}J$ coincide, so their sum
is still nonzero in the ternary field. Hence M has order $15D+\delta$.
The strict bound on δ gives both orders in the table. In each case
the sibling differs by a nonzero multiple of the endpoint square,
whose order is strictly lower. This proves the tie and sign claims.

Run `python3 research/chapter16/triplet/check.py` with g++ and GMP.
The [replay](check.py) instruments the [prefix engine](../horizon/path.cpp)
in a temporary directory, checks the scalar coefficients with exact
fractions, computes J through the children of va, and checks the
predicted delays against the length-13 table and archived length-17
and length-19 measurements. No later prefixes enter the prediction.
