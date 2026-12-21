# How long can the 32 early equal-sign stems sustain a two-zero rise?

[08.4 handoff](08-4.md) · [Companion argument for opposite signs](opposite-stems.md) · [Check the coefficients](equal_stems.py)

**Proposed paper proof with finite seed checks.** This supplements 08.4. It concerns the early stems and every continuation by whole pairs of units before appending two zeros. It leaves arbitrary new stems open.

For $v$ at $3e=5k$, $k=d(v)$, with equal first signs $\alpha=\beta$, define $G=e(v00)$. The 32 such unit-ending words through length seven give the following distribution, including leading zeros.

| $G/k$ | $46/9$ | $47/9$ | $16/3$ | $49/9$ |
|---|---:|---:|---:|---:|
| Words | 20 | 4 | 7 | 1 |

Take any of these 32 words and append any **positive** number of pairs of units, then recompute k and G. I obtain

$$
 \boxed{5<G/k<16/3<7.}
$$

Thus the original words and all these extensions satisfy the 08.3 signed progression after two zeros. The proper extensions approach $16/3$ arbitrarily closely. The maximum across the original words and all their extensions is $49/9$.

## A parameter for the equal-sign crossing

As in [the opposite-sign argument](opposite-stems.md#2-the-two-digit-dynamics-before-the-suffix), work in the perfect closure of $\mathbb F_3((X))$. Write $a=A(v)$, $h=B(v)$ and choose $T^{15}=h$ with $o(T)=k/9$. Indeed $5\mid e$ and the unit fifth root exists uniquely by recursive coefficient comparison. A cube root divides exponents by three. Write $a=T^9(1+U)$, so $o(U)>0$ by equality of signs.

Use weights in units of $o(T)$, interpreted as valuation bounds. If U starts at weight $\rho<3$ with term $pT^\rho$ then

$$
 h^3-a^5=T^{45}(1-(1+U)^5),\qquad
 G=5k+\rho k/9.
$$

The factor on U is $-5=1$. By the 08.4b window the first sign of $B(v00)$ is $\alpha p\alpha^{\operatorname{num}(\rho)}$, where the denominator of the reduced weight is a power of three and cube roots preserve the sign.

## The update

Record the U coefficients at $E_j=3-2/3^j$ and $F_j=3-1/3^j$ by $P(Z)=\sum p_jZ^j$ and $Q(Z)=\sum q_jZ^j$ respectively. Only finite truncations below a fixed weight less than 3 are interpreted in the valued field. Put $u=p_0$, $v_2=q_0$. Suppose these are the only allowed weights below 3, initially checked below.

Append $i,c=\pm1$ independently. The [corrected comparison](stem-rays.md#corrected-change-of-variable) with $\epsilon=-1$ gives
$$
 T'=T^3(1+iT^3(1+U)^2-cT^5+O(T^6)),\qquad
 U'=U^3-cT^3-icT^6(1+U)^2+O(T^9).
$$
The earlier truncation of $(1+U)^2$ missed terms of weights between 2 and 3. Keeping these terms gives the corrected update
$$
 \boxed{D_0=1-iZP,\quad P'=P/D_0-c,\qquad
 Q'=(Q-i(1+u^2 Z)P)/D_0+cZP'.}
$$
Write $P=N/B$ starting at a constant with denominator 1. Set $B'=B-iZN$ and $N'=N-cB'$. Equal degrees of nonzero N and B increase together by one. Zero P first becomes $-c$. Therefore some $p_j$ with $j\le n$ survives after n positive pairs, giving $\rho\le3-2/3^n$ and $G\le16k/3-2k_0/9$ for starting depth $k_0$.

## Starting words and sharpness

The sixteen initial words are obtained by reversing both final signs of the sixteen [opposite roots](opposite-stems.md#4-finite-starting-data). The other sixteen arise by appending one unit pair to a length-five root. For each initial word take u to be the negative of its partner's tabulated coefficient. The required identity is $U=uT+u^2T^{8/3}+O(T^3)$, hence $P=u$, $Q=u^2 Z$. With $q=T^3$, $q^5=h$, the finite test is

$$
 a^9\equiv q^{27}+u q^{30}+u^2q^{35}\pmod{X^{12k}}.
$$

The script checks these sixteen identities and compares 576 predicted orders and signs with integral ghosts for all positive pair extensions through length eleven. It tests the large pair counts separately by recurrence.

For sharpness start at `11011` with $P=Q=0$ and repeat `21` n times. The [matrix proof](stem-rays.md#repeated-pairs-and-the-corrected-rate) gives, for $q=3^{v_3(n)}$ and $s=(q-1)/2$,
$$
 \boxed{\frac{G}{k}=\frac{16}{3}-\frac{2}{3^{s+2}}.}
$$
For nine pairs the corrected formula predicts $k=354294$ and $G=1888596$. This is a recurrence evaluation. The script tests the first weights through 243 pairs without expanding Witt polynomials to those degrees.
