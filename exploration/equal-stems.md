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

Append $i,c=\pm1$ independently. From the unit computation in 08.4c, retaining one more term for h,

$$
 a'=a^3-ch^2-ic\,ha^2+O(T^{36}),\qquad
 h'=h^3-ia^6+ch^4+\text{terms of weight }>60.
$$

Here the cube of $h-ia^2$ gives the first two terms of $h'$, and its fourth power supplies $h^4$ at 60. Put $J=-c+i(u^2-v_2)$. Taking the cube root and then the fifth root gives

$$
 \begin{aligned}
 T'&=T^3(1+iT^3-iuT^4+JT^5+\text{terms of weight }>5),\\
 U'&=U^3-cT^3-icT^6(1-uT+(u^2-v_2)T^2)+O(T^9).
 \end{aligned}
$$

For the second line the relative correction to $(T')^9$ begins at 27. Modulo weight 9, the change of parameter gives

$$
 (T')^{E_j}\equiv T^{3E_j}+iT^{3F_j}-iuT^{3E_{j+1}}+JT^{3F_{j+1}},
 \qquad (T')^{F_j}\equiv T^{3F_j}.
$$

Indeed in the factor with exponent $-2/3^j$ the linear correction has coefficient $-2=1$ and the quadratic correction reaches weight 9 or later. With exponent $-1/3^j$ the linear term already reaches 9. This triangular change of basis gives closure of the allowed list at each finite cutoff. Reading off coefficients gives

$$
 \boxed{P'=\frac{P}{1-iuZ}-c,\qquad Q'=Q+(-i-JZ)P'-ic-ic(u^2-v_2)Z.}
$$

Write $P=N/B$ with $B(0)=1$, $\deg N\le\deg B$. If $u\ne0$ then $P/(1-iuZ)$ is nonzero and strictly proper, so subtracting c gives a nonconstant function. If $u=0$, subtracting c preserves nonconstancy and sends zero to a nonzero constant. Starting at a constant, P is therefore nonzero after every positive number n of pairs. Its unreduced denominator has degree at most n and so does its numerator. Some $p_j$ with $j\le n$ survives. Since the weights interlace, $\rho\le3-2/3^n$. For starting depth $k_0$ this yields $G\le16k/3-2k_0/9$, $k=3^n k_0$.

## Starting words and sharpness

The sixteen initial words are obtained by reversing both final signs of the sixteen [opposite roots](opposite-stems.md#4-finite-starting-data). The other sixteen arise by appending one unit pair to a length-five root. For each initial word take u to be the negative of its partner's tabulated coefficient. The required identity is $U=uT+u^2T^{8/3}+O(T^3)$, hence $P=u$, $Q=u^2 Z$. With $q=T^3$, $q^5=h$, the finite test is

$$
 a^9\equiv q^{27}+u q^{30}+u^2q^{35}\pmod{X^{12k}}.
$$

The script checks these sixteen identities and compares 576 predicted orders and signs with integral ghosts for all positive pair extensions through length eleven. It tests the large pair counts separately by recurrence.

For sharpness start at `11011`, $P=Q=0$, and repeat `21`. One pair sends the constants to $(u-1,v_2+u)$, so three return them to zero. Composing the update three times from zero constants gives

$$
 P\mapsto AP+B,\quad Q\mapsto Q+LP+B,\qquad
 A=\frac1{1-Z^2},\quad B=\frac Z{1-Z},\quad
 L=\frac{Z+Z^2-Z^3}{1-Z^2}.
$$

For $n=3^j$ pairs with $j\ge2$ let $N=n/3$ and $S=(A^N-1)/(A-1)$. Iteration gives $P=BS$ and $Q=NB+LB(S-N)/(A-1)$. The scalar N vanishes in the field. By Frobenius $A^N-1$ starts in degree $2N$, so P and Q start at indices $2N-1$ and $2N-2$. Thus the first occupied weight is $F_{2N-2}$ and

$$
 \boxed{\frac{G}{k}=\frac{16}{3}-\frac{1}{3^{2\cdot3^{j-1}}}.}
$$

For nine pairs, the formula predicts $k=354294$ and $G=1889082$. These large values are deductions from the recurrence. The script compares first weights with the predicted formula through 243 pairs without expanding Witt polynomials to those degrees.
