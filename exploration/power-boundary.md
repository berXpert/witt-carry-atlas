# A three-degree gap at the growth boundary

[Displacement test](internal-powers.md) · [Exact checks](power_boundary.py) · [Residual notation](six-seven.md)

**Paper derivation, pending review.** This uses the [tripling lemma](../ternary/cancellation/cancellation.md#tripling-lemma) from the cancellation manuscript and the scalar windows below. The finite checks are independent of the induction. No Lean proof is claimed.

Take $w_j=2(02)^j$ in reading order, where parentheses indicate repetition, and set $x=2^{j+1}$. The proposed result is

$$
(d,e)(w_j)=(x,2x),\qquad (d,e)(w_j111)=(9x-3,9x).
$$

Thus $d(w_j111)/Q(w_j)=9/2-3/(2x)$. The constant in the three-digit bound cannot be lowered if this argument holds. This is sharpness of a local bound, with no assertion of sharpness for a particular scalar source.

| Prefix | $x$ | After 111 | Boundary |
|---|---:|---:|---:|
| `2` | 2 | 15 | 18 |
| `202` | 4 | 33 | 36 |
| `20202` | 8 | 69 | 72 |
| `2020202` | 16 | 141 | 144 |
| `202020202` | 32 | 285 | 288 |
| $2(02)^9$ | 1,024 | 9,213 | 9,216 |

## Controlling the high rows

Write $a,h,C,D,\ldots$ for the difference coordinates at a prefix. Write $p_k$ for their normalized ghosts, $P_i(z)=z^{3^i}/3^i$ and $\phi f=f(t^3)$. Use
$$
L_k=p_k-\phi p_{k-2},\qquad \psi_k(b,Y)=D_k(b,Y)-D_{k-2}(b,Y^3),
$$
where $D_k=F_{k+1}-F_k$ is the scalar correction. The coordinate $D$ has no subscript. Work modulo the additive subgroup $3\mathbb Z_{(3)}$ coefficient by coefficient. An order bound on a rational row means all lower coefficients belong to that subgroup. Use integral lifts preserving zero coefficients in every divided power. The [lift rule](residuals.md) permits substituting $Y^3$ for $\phi Y$ inside these scalar expressions.

Appending a digit $b$ sends $L_k$ to $L_{k+1}-\psi_k(b,a)$. At the empty word $L_k=\psi_k(0,t)-\psi_k(1,t)$. The required scalar comparisons are

$$
\psi_2(-1,Y)\equiv -Y^9/3+Y^{10}-Y^{11}\quad(\deg<12),\qquad
o(\psi_3(-1,Y))\ge18,\quad o(\psi_4(-1,Y))\ge24 .
$$

These follow by the binomial formula, checked in `power_boundary.py`. The same last two bounds hold for sign $+1$ by $D_k(1,Y)=-D_k(-1,-Y)$. For $k\ge5$ the tripling lemma gives vanishing through $3\cdot2^{k-1}$. For zero the first possible degree is $3^{k-1}$ directly.

Put $c_3=9,c_4=12,c_{k+2}=2c_k$. Then $o(L_k)\ge c_k x$ for all $k\ge3$ at $w_j$. To start at `2`, the empty row $L_{k+1}$ and scalar at $a=-t-t^2$ both have order at least $2c_k$. For the step `02` put $T=a+h$. The new row is
$$
L'_k=L_{k+2}-\psi_{k+1}(0,a)-\psi_k(-1,T).
$$
The three bounds are at least $2c_k x$ since $o(T)=x$ and $3^k\ge2c_k$. The doubling of $x$ will follow below. In particular, when $o(h)=2x$ and $o(C)=3x$, expanding $L_3$ gives $D\equiv h^3$ in degrees below $9x$. The omitted terms include $C^3/3$ and $\phi(a^3/3)$, both starting at $9x$.

## The term that keeps the gap fixed

For $j\ge1$ maintain over the prime field
$$
a=t^x+\cdots,\quad Z=h+a^2+a^3=-t^{4x-3}+\cdots,\quad
C=a^3-a^5+O(t^{6x}).
$$
Here $O(t^r)$ includes degree $r$. The base `202` has $x=4$, $Z=-t^{13}+\cdots$ and $C\equiv t^{12}+t^{15}-t^{20}-t^{22}-t^{23}\pmod {t^{24}}$, as obtained by integer ghosts. In particular $h=-a^2+O(t^{3x})$. The case `2` and its continuation `2111` can be checked directly.

After the zero write $T=a+h$, $J=C-ahT$ and $U$ for the first three coordinates. The [zero formula](fourth-coordinate.md) gives $U=D+O(t^{10x})$. The following digit 2 gives
$$
a'=T^2+J,\qquad h'=U-T^4+T^5-T^7+T^8-T^2J^2-T^4J.
$$
Thus $a'$ starts with $t^{2x}$ and $h'$ starts with $-t^{4x}$. To compute $C'$ below $12x$, use $L'_2$. The divided powers beyond $C'$ start at $12x$ or later. Also $L_4$ vanishes below $12x$ and $\psi_3(0,a)$ agrees there with $a^9/3$. Hence
$$
C'-(a')^3\equiv (T^9-a^9)/3-T^{10}+T^{11}\pmod{t^{12x}}.
$$
The divided difference vanishes in this comparison. Terms with one or two copies of $h$ have coefficients divisible by three after division, and all the others start at $12x$ or later. Since $J=T^3+O(t^{4x})$, $(a')^5\equiv T^{10}-T^{11}$ in this range. This proves the next $C$ estimate.

For $Z'$ one needs less precision. Below $8x$ the exact expansion gives
$$
Z'\equiv D+T^2(T^3-J)+J^2+T^6-T^7-T^4J.
$$
Here $D\equiv-a^6$, $T^2(T^3-J)\equiv a^4h+a^7$, $J^2\equiv a^6+a^5h$, and $T^4J\equiv a^7$. Substituting $h=-a^2+O(t^{3x})$ in $a^5h$ yields
$$
\boxed{Z'=a^4 Z+O(t^{8x}).}
$$
The new first degree is $4x+(4x-3)=8x-3$ with coefficient $-1$. This closes the induction.

## Why three ones reveal the gap

Let $a_1,a_2$ be the first responses after one and two ones. For $j\ge1$ the one-digit formulas give
$$
a_1=a^2-a^3+Z,\qquad
a_2=C+a^4+a^5-a_1^2+O(t^{6x})
    =a^3-a^5+a^2Z+O(t^{6x}).
$$
Now expand $p_3-D_2(1,a)-D_1(1,a_1)-D_0(1,a_2)$ below $9x$. The terms are $-a^6,-a^6,+a^8,-a_2^2$, respectively. Since $a_2^2\equiv a^6+a^8-a^5Z$, only $a^5Z$ remains. Its first degree is $9x-3$.

For the second response the normalized row is $p_4-D_3(1,a)-D_2(1,a_1)-D_1(1,a_2)$. All three corrections start at $12x$ or later. By $L_4$ the row agrees with $\phi p_2$ below $12x$. Its first term comes from $C(t^3)$ at $9x$. The divided cube of the new first response starts later, so $e=9x$. The ghost calculation in `power_boundary.py` checks the orders and both signs through $j=9$.
