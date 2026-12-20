# Inserting b0 before a repeated pair

[Finite coverage](finite-coverage.md) · [Signed tests](insertion08.py) · [Weighted calculation](insertion_polynomial.py) · [Earlier block proof](../ternary/divisibility/witt-divisibility.md#resolving-overflow-by-a-block-identity)

[Follow-up study](insertion-boundary.md) · The calculation through degree $16m$ gives a proposed criterion on safe inputs, a reduction to three possible histories, and a period-three law for a Laurent coefficient. The unrestricted conjecture remains open.

**Research conjecture.** Let Z be empty or end in zero, and let b be 1 or 2. Put
$$
 x=A(Z),\quad Y=A(Zbb0),\quad T=A(Zb0bb0),\qquad m=o(x),\quad t=o(Y).
$$
Do T and $Y^3+x^8Y$ always have the same first nonzero term? Equivalently, for $c=[X^t]Y$ the prediction is

| Condition | Order of T | First coefficient |
|---|---:|---:|
| $t<4m$ | $3t$ | $c$ |
| $t=4m$ | $3t=8m+t$ | $-c$ |
| $t>4m$ | $8m+t$ | $c$ |

Both candidate terms have coefficient c since $c^3=c$ and every nonzero element of the field has eighth power 1. At equality they reinforce, giving $2c=-c$. This is a claim about the first term only. The entire polynomial identity would be much stronger.

| Z | b | m | Short word | Short order, sign | Long word | Long order, sign |
|---|---:|---:|---|---|---|---|
| 110 | 1 | 5 | 110110 | 18, − | 11010110 | 54, − |
| 120110 | 1 | 18 | 120110110 | 72, − | 12011010110 | 216, + |
| empty | 1 | 1 | 110 | 5, − | 10110 | 13, − |

The condition on Z matters. With Z = 12 and b = 2, $m=4$ and $t=15$ predict 45. The actual order of 1220220 is 39.

## Why the numbers end three below a power of two

Set $Z_i=(b0)^i$. If $m_i=2^i$ and the upper branch persists, then
$$
 8m_{i+1}-t_{i+1}=16m_i-(8m_i+t_i)=8m_i-t_i.
$$
The initial deficit is $8-5=3$. Hence the conditional prediction $t_i=2^{i+3}-3$, giving 5, 13, 29, 61, 125, 253 and so on. Both depth and order predictions hold for both signs through $i=10$, where $t_i=8189$. This is a different suffix from the [three-degree growth family](power-boundary.md).

## A calculation below and at the crossing

This is a pencil-and-paper argument for a restricted class, pending verification. Normalize the digit to 1 by multiplying the input rows and digits by b. The odd-power normalized recurrences respect this simultaneous sign change. Work in units of m for the weights below. Use $j=B(Z)$ and $u,v,r,s$ for normalized difference ghosts 2 to 5 at Z. All ghost comparisons are coefficientwise modulo $3\mathbb Z_{(3)}$. Combine divided powers before reduction.

Suppose $2<q\le4$, $o(j)\ge\min(3,q)$, rows u and r start at q and $3q$ with the same nonzero sign c, and v and s vanish through $2q$ and $6q$. These are natural inputs from [stateE](../lean/WittCarryAtlas/Ternary/CarryStates.lean) with $q=3h/m$ and the [strong first-zero bound](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) when $Z=w0$ follows a safe unit stem of second depth h in the low R case. Indeed $m\ge\min(d(w),h)$, with equality unless $d(w)=h$.

Use $D_i=D_i(1,\cdot)$ from [the scalar estimates](scalar-bounds.md), and $P_i(x)=x^{3^i}/3^i$. The first unit gives
$$
 V=j-x^2,\qquad C=u-D_1(x)-P_1(V),\qquad X=V+C=A(Z10).
$$
Thus V and X have weight 2 and sign −1. C has weight at least q. At $q=4$ its coefficient at 4 is $c+1$. The short response is
$$
 Y=C-V^2+v-D_2(x)-D_1(V)-P_1(C-V^2).
$$
It starts at q with sign c, including the cancellation of the two extra terms at 4.

At $Z10$ the new second polynomial J and ghosts $u',v'$ are
$$
\begin{aligned}
 J&=v-D_2(x)+P_1(V)-P_1(X)-P_2(V),\\
 u'&=r-D_3(x)+P_2(V)-P_3(V),\\
 v'&=s-D_4(x)+P_3(V)-P_4(V).
\end{aligned}
$$
Choose compatible lifts with $X=V+C$. The divided cube difference is $-V^2C-VC^2-C^3/3$. For $q<4$, J has weight $>3q/2$ and $J-X^3$ has weight $>3q-4$. For the latter bound, $-D_2(x)$ agrees with $-x^6$ through weight 8, $X^3+x^6$ starts at or above $3\min(3,q)$, and $4+q>3q-4$. At $q=4$, J starts with sign −1 at 6 and $[J-X^3]_8=-(c+1)$ with nothing earlier. Bracket subscripts here are weights.

Apply the same short calculation at $Z10$. Through weight $3q$ it gives
$$
 T\equiv u'-X^2(J-X^3)-J^2-X^6.
$$
Indeed $-D_1(X)$ contributes $X^4+X^5$ through 12, with its divided degree-six term combined with $-P_1(J-X^2)$. The pure sixth powers cancel at the denominator level, and the mixed terms start above $3q$. The second unit's square removes $X^4$. The terminal zero contributes $-D_2(X)=-X^6$ in this window. The remaining row $v'$ and the terms $D_1(J-X^2)$ and the final divided cube are later. For $q<4$ only r survives at $3q$. For $q=4$ the four contributions at 12 are $c+1,c+1,-1,-1$, giving $-c$. This explains how the sign reversal can occur without an order rise.

## The overflow cases

For the restricted upper branch, the earlier [block derivation](../ternary/divisibility/witt-divisibility.md#resolving-overflow-by-a-block-identity) can use a single short probe. The following is a conditional derivation. It still requires the normalized row comparisons and truncation justifications in that argument. Neither the calculation nor the graph is a Lean theorem.

Continue in units of m. Suppose $o(j)\ge3$, $o(u)\ge 9/2$, $o(v)\ge9$, $o(r)\ge12$, $o(s)\ge18$. Write
$$
 L=u+x^5-x^7-x^4j-x^2j-j^2-x^6,\qquad a=j-x^3.
$$
The short expansion gives $Y=L$ below weight 8. At $Z10$, $J=-x^6+O_8$, $u'=r+x^{12}+x^{15}+O_{16}$. The same short expansion applies there at scale 2. Substituting and collecting terms gives, below weight 16,
$$
\begin{aligned}
 T-(x^8-x^9)Y\equiv{}&r+(v-j^3)(-j^2-jx^2-ux^2+x^6-x^4)\\
 &-a^3ux^2-a^2x^9+a^2x^8+aux^8-aux^6-ax^{12}+ux^{10}.
\end{aligned}
$$
The [symbolic check](insertion_polynomial.py) verifies this polynomial calculation with the additive r separated. It does not prove the input bounds. All uses of u in the defect need only weights below 8 and of v below 12. When a normalized row is known only up to negligible coefficients, use integral representatives in these windows as in the original block argument.

Let $\sigma=o(a)$, $\nu=o(u)$, $\tau=o(v-j^3)$ and $\rho=o(r)$. It suffices to have
$$
 t/m < \min(8,\rho-8,\tau-4,2\sigma,\sigma+\nu-2,\sigma+4,\nu+2).
$$
Then the defect is later than $8m+t$ in actual degrees, and the leading sign transfers unchanged. In the following table $Z=w0^g$, $n=\min(e(w),2m)$, with the [finite inputs](finite-coverage.md#the-target-756-using-only-first-orders) from the first-order graph. These bounds are taken from or weakened from the earlier block argument.

| Input | $\sigma$ | $\nu$ | $\tau$ | $\rho$ | Observed $t/m$ |
|---|---:|---:|---:|---:|---:|
| $g=1$, $n/m=3/2$ | ≥3.5 | ≥4.5 | ≥10.5 | ≥13.5 | 4.5 |
| $g=1$, $n/m=9/5$ | ≥3.8 | ≥5.4 | ≥11.4 | ≥16.2 | 5.4 |
| $g=1$, $n/m=2$ | ≥4 | ≥6 | ≥12 | ≥18 | <8 |
| $g\ge2$, $n/m\ge6/5$ | ≥3 | ≥7.2 | >9 | ≥21.6 | 5 |

The strict $\tau>9$ in the last row uses $o(j)>3$ and $o(v)\ge10.8$. For one zero, the comparison $v\equiv x^9$ below $\min(13.5,9n/m)$ and $j^3=x^9+a^3$ give the stated bounds on $\tau$. This avoids distinguishing $e(w)=2m$ from $e(w)>2m$ by the graph.

## Tests and limits

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt08
python3 exploration/insertion08.py --ghost /tmp/witt08 --length 8
python3 exploration/insertion_polynomial.py
~~~

The signed scan recomputed both signs on every empty or zero-ending Z through length eight using integer ghosts. It found 520 below, 104 tied and 5,938 above, with zero disagreements. The separate order-graph test checks the root and all zero targets at degree 243. Of 770 comparisons, 210 have an exact long order and 560 have only clipped agreement. The universal signed law is open, including the possibility that the short order reaches or exceeds $8m$. No general exclusion of exceptional steps follows.
