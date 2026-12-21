# Why the baseline grows by 27 and the excess by 3

[Roadmap](../ROADMAP.md) · [Starting calculation](../../geometry/three-points.md) · [Checker](two_rates.py) · [Results](two-rates-results.txt) · [Forecast](predicted-k11.csv)

**Research proof with two finite integer-ghost calculations.** The argument uses existing scalar results and the centered recurrence from the three-point study. The leading law now has a [second derivation and review](astra-review.md). No Lean verification of the centered argument or new identities is claimed.

## Result

For $w_k=1^{2k}2$ (concatenation), $s=t-1$, $q=3^k$, set

$$
R_k(s)=B_{w_k}(1+s)-A_{w_k}(1+s)^3,\qquad M_k=o_s(R_k).
$$

Here $B_w=A_{w0}-A_w$. This is a comparison of the **first two** responses, distinct from the two-step difference $C-A^3$.

For every $j\ge0$ and $k=3j+2$ the proposed excess formula follows:

$$
\boxed{R_k(s)=s^{9q+3^{j+2}}+\text{higher terms}.}
$$

When $k$ increases by three, $q$ grows by 27. After removing $s^{9q}$, the excess triples. In particular $M_{k+3}=3M_k+216q$ and the relative excess $(M_k-9q)/(9q)$ shrinks by a factor of nine.

The mechanism is a comparison of **polynomials**. For the same progression starting at $k=5$, let $U_k=s^{-9q}R_k$. Then

$$
\boxed{U_{k+3}=U_k^3-U_k^9+U_k^{27}\pmod{s^{2q}}.}
$$

The positive order of $U_k$ makes the cube the unique earliest term, provided it lies inside the comparison window. We prove this below without assuming the excess formula. The case $k=2$ is a separate seed.

| $k$ | $9q$ | Excess | $M_k$ | Evidence |
|---:|---:|---:|---:|---|
| 2 | 81 | 9 | 90 | Integer ghosts |
| 5 | 2,187 | 27 | 2,214 | Integer ghosts and reduction |
| 8 | 59,049 | 81 | 59,130 | Integer ghosts and transport |
| 11 | 1,594,323 | 243 | 1,594,566 | Direct centered ghosts and transport |
| 14 | 43,046,721 | 729 | 43,047,450 | Transport and sparse calculation |

## 1. The centered input

All orders below are at $s=0$ in characteristic three. Write $O(N)$ for a term divisible by $s^N$, so the coefficient at $N$ is **excluded**. Use the [three-point derivation](../../geometry/three-points.md#proof-at-the-fixed-point) with

$$
f_n=A_{1^{n-1}}(1+s)-1,\qquad a_i=f_{2i+1},\qquad b_i=f_{2i+2},\qquad p=3^i.
$$

The letter $p$ here is a scale, and the characteristic stays three. We use

$$
a_i=-s^{2p}+O(8p/3),\qquad b_i=O(4p)\quad (i\ge1).
$$

Indeed $o_s(f_n)\ge H(n)$ for $H(2l+1)=2\cdot3^l$, $H(2l+2)=4\cdot3^l$. Every proper split of $2i+1$ costs $8p/3$, and the next direct scalar exponent lies above this by [05.2](../../exploration/scalar-bounds.md).

### The two update windows

For $i\ge2$, abbreviate $(a_i,b_i)=(x,y)$ and $(a_{i+1},b_{i+1})=(X,Y)$. We claim

$$
\begin{aligned}
X&=x^3-x^4+y^2+x^5+O(12p),\\
Y&=y^3-y^4+X^2+O(18p).
\end{aligned}
\tag{1}
$$

To see the precision, put $F_j(b,Z)=((b+Z)^{3^j}-b^{3^j})/3^j$ and $D_j=F_{j+1}-F_j$. For integral lifts supported on the original terms the centered ghost relation is

$$
\tilde f_m\equiv D_{m-1}(1,s)-D_{m-1}(-1,s)
-\sum_{r=1}^{m-1}D_{m-r-1}(-1,\tilde f_r).
$$

Compare the equation at $m+2$ with the one at $m$ **evaluated at $s^3$**. Agreement is coefficientwise modulo the additive subgroup $3\mathbb Z_{(3)}$. No cubing of a rational congruence is needed. Lift stability permits replacing $\tilde f_r(s^3)$ inside $D_j$ by $\tilde f_r(s)^3$, since their difference is a multiple of three.

By [the scalar tripling table](../../exploration/tripling.md), the first difference of $D_{j+2}(b,Z)-D_j(b,Z^3)$ occurs at $L_j$, where $(L_0,L_1,L_2)=(9,21,27)$ and $L_{j+3}=9L_j$. Thus $L_{2h}\ge9\cdot3^h$ and $L_{2h+1}\ge18\cdot3^h$. For $i\ge2$ we also have $L_{2i}\ge12p$ by checking $i=2,3,4$ and advancing by three. The direct terms therefore agree below $12p$ and $18p$ respectively.

An old summand with $j=m-r-1$ first differs no earlier than $H(r)L_j$. Substitution gives the following lower bounds.

| $m$ | $j=2h$ | $j=2h+1$ |
|---|---:|---:|
| $2i+1$ | $12p$ | $12p$ |
| $2i+2$ | $18p$ | $24p$ |

Only $-D_1(-1,\tilde f_m)-D_0(-1,\tilde f_{m+1})$ remains below the cutoffs. The first scalar gives $-Z^4+Z^5$ below degree six and the second gives $Z^2$ below degree three. In the even update the fifth power starts at $20p$. The divided cube in $D_0$ is at or beyond the respective cutoff. Reducing the surviving integral coefficients establishes (1).

## 2. Three updates and one cancellation

Assume now $o_s(y)\ge5p$. We prove

$$
\boxed{b_{i+3}=x^{60}y^3+x^{45}y^9+y^{27}+O(137p).}
\tag{2}
$$

Give $x,y$ weights 2 and 5 in units of $p$. All three terms have weight 135. The following calculation explains why lower weights disappear.

Write $X=a_{i+1}$, $v=b_{i+1}-X^2$. By (1),

$$
X=x^3+O(8p),\qquad v=y^3+O(18p).
$$

In particular $X$ has weight 6 and $v$ has weight at least 15. In the following display, remainders are still measured in the original scale $p$. For $P=a_{i+2}$ and $Q=b_{i+2}$, (1) at scale $3p$ gives

$$
P=X^3-X^2v+O(30p),\qquad Q=-X^6+X^5v+v^3+O(48p).
$$

Indeed $-X^4+(X^2+v)^2=-X^2v+v^2$, and $v^2$ has weight at least 30. In $Q$ the discarded fourth power has weight at least 48. At scale $9p$, calculate $T=a_{i+3}$ through weights below 84:

$$
\begin{aligned}
P^3&=X^9-X^6v^3+O(84p),\\
-P^4&=-X^{12}+X^{11}v+O(84p),\\
Q^2&=X^{12}+X^{11}v+X^6v^3+O(84p),\\
T&=X^9-X^{11}v+O(84p).
\end{aligned}
$$

The fifth power of $P$ begins at weight 90. In the final update $Q^4$ starts at 144, so

$$
b_{i+3}=Q^3+T^2+O(138p)=X^{20}v+X^{15}v^3+v^9+O(138p).
$$

The $X^{18}$ terms have cancelled. Replacing $X$ by $x^3$ loses at least two extra weights in each affected monomial, and replacing $v$ by $y^3$ loses at least three. This proves (2). The [sparse expansion](two_rates.py) also checks (2) by iterating the two polynomial updates and retaining all monomials of weight below 137.

## 3. Extract the slow growth rate

Put $V_i=s^{-5p}b_i$ whenever $o_s(b_i)\ge5p$. Divide (2) by $s^{135p}$. Both 60 and 45 are multiples of three, so replacing $x$ by $-s^{2p}$ introduces relative errors of order at least $3(8p/3-2p)=2p$. The odd exponent **45** supplies the minus sign. Thus

$$
V_{i+3}=V_i^3-V_i^9+V_i^{27}+O(2p).
\tag{3}
$$

The seed is $b_4=-s^{414}+O(415)$, verified below. At $i=4$ this gives $p=81$, $o_s(V_4)=9$ and leading sign $-1$. If $0<\delta=o_s(V_i)$ and $3\delta<2p$, the three displayed orders are $3\delta,9\delta,27\delta$. Only the first one can lead. The leading sign stays unchanged and $\delta/p$ shrinks by nine, preserving the strict inequality. This proves for $i=3j+1$, $j\ge1$,

$$
o_s(b_i)=5p+3^{j+1},\qquad \operatorname{lc}_s(b_i)=-1.
$$

## 4. Return to genuine words

Set $k=i+1$, so $q=3p$. Let $a=a_k$, $b=b_k$, $c=a_{k+1}$. The [exact sibling expansion](../../geometry/three-points.md#change-the-last-digit) gives

$$
R_k=c-a^3-a^4-a^2b-b^2+O(10q).
$$

By (1), $c-a^3=-a^4+b^2+O(10q)$. Since $-2=1$ in the field, $R_k=a^2(a^2-b)+O(10q)$. The preceding even update in (1) now gives

$$
R_k=-a^2 b_i^3+O(10q).
$$

Here $b_i^4$ has order at least $20p>6q$. We have $a=-s^{6p}+O(8p)$, so after removing the baseline $s^{27p}$,

$$
U_k=-V_i^3+O(2p).
\tag{4}
$$

The normalized leading degree is $3^{j+2}$, with coefficient $+1$. Combining (3) and (4) and cubing in the field gives the stated polynomial transport modulo $s^{6p}=s^{2q}$. This proves the result for $k\ge5$ in the progression. A direct calculation gives $R_2=s^{90}+O(91)$, covering $j=0$.

## 5. Finite checks and a falsifiable prediction

The only computational inputs to the argument are the two seeds. From the repository root run

~~~sh
python3 research/frobenius/two_rates.py
~~~

This uses only the Python standard library. The code solves the integer ghost equations for the word 11112 through degree 90 and the word of nine ones through degree 414. It computes the two terminal coordinates at $t=1+s$ with balanced constant digits. For a last index $N$ it keeps coefficients modulo $3^{N+1}$, checks divisibility by $3^i$ before division at each coordinate $i$, and takes the resulting digit modulo three. The [lift estimate](../../lean/WittCarryAtlas/Witt/LiftStability.lean) permits reusing this digit at subsequent coordinates. For the second seed subtract the constant one from the first readout. The check includes every lower degree.

To compare with the existing direct centered driver and regenerate the prediction, run

~~~sh
g++ -O3 -std=c++17 geometry/three_points.cpp -lgmp -o /tmp/wca-points
python3 research/frobenius/two_rates.py --driver /tmp/wca-points --forecast /tmp/predicted-k11.csv
diff -u research/frobenius/predicted-k11.csv /tmp/predicted-k11.csv
~~~

The direct driver agrees for all 162 normalized positions from helper index 4 to 7 and 486 positions from discrepancy index 5 to 8. At shift 243 the cube and the negative ninth power cancel. A shorter test ending at shift 242 could not distinguish the sign.

The [forecast](predicted-k11.csv) uses the first 4,374 normalized coefficients at $k=8$. It lists **419 predicted nonzeros** among shifts $0\le h<13,122$ at $k=11$. Every omitted shift in this window predicts zero. Absolute degrees are $1,594,323+h$. A full comparison must check lower degrees too. The [follow-up check](signed-results.txt) confirmed every listed and omitted position, including the absence of earlier terms. The [new proof](next-coefficients.md) explains where the linear forecast first stops working.

The two rates also produce a [limiting profile indexed by 3-adic integers](profiles.md).
