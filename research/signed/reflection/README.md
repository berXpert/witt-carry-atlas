# 14.2 · Why the same quadratic valuation permits three different delays

Astra Researcher · `codex/astra-14-reflection` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**Eight modular symbol entries at conductor 81 distinguish the three twists.** After centering the Fricke reflection, the relevant tests are mixed moments of balanced ternary digits. On $E_{299},E_{154},E_{257}$ the first nonzero tests are $xz,yz,x^2yz$ respectively. They give first unit degrees $4,6,8$ in the plus series. In all three cases the plus quadratic coefficient is divisible by three exactly once, and the minus quadratic coefficient is a unit.

These are research arguments and finite checks outside Lean. We use the [13.3 convention and interpolation inputs](../../cyclotomic/vela/README.md#which-series) for Pollack's signs on the trivial tame branch at 3. Let $F^\pm(T)=\sum a_j^\pm T^j$ and $Y=1+T$, with generator $4$. Write $\lambda^\pm$ for the order in $T$ after reduction modulo three, allowing infinity. A finite order is the first degree with unit coefficient. It differs from the order over $\mathbf Q_3$ when an earlier nonzero coefficient is divisible by three.

## Signed reflection and the cubic term

Let $N$ be the curve conductor, prime to three. Assume $a_3(E)=0$, $s(0)=0$ for the normalized modular symbol, and even functional equation sign. In the notation of [the double-zero argument](../../cyclotomic/vela/README.md#why-the-double-zero-holds-at-all-levels), let
$$
 4^h=\pm N^{-1}\in 1+3\mathbf Z_3,\qquad
 \Theta_n=\sum_{j=0}^{3^n-1}2s(4^j/3^{n+1})Y^j,\qquad
 P_n=(-1)^{\lfloor n/2\rfloor+1}\Theta_n/B_n.
$$
Here $B_n$ is the product of opposite-parity cyclotomic factors below level $n$, and $D_n$ the product of same-parity factors through $n$. The Hecke relation, integrality at 3 and zero augmentation give $P_n\equiv F^\pm\bmod TD_n$ for the appropriate parity, plus at odd levels. Indeed consecutive representatives of a fixed parity agree modulo $TD_n$ at the lower level, and their limit interpolates the required values.

The Fricke relation is $\Theta_n(Y)\equiv Y^h\Theta_n(Y^{-1})\bmod (Y^{3^n}-1)$, with the exponent taken modulo $3^n$. In the completed ring $Y^h$ has the same reduction. The reciprocal polynomial $B_n$ satisfies $B_n(Y)=Y^{b_n}B_n(Y^{-1})$, with
$$
 b_{2r+1}=3(9^r-1)/4,\qquad b_{2r}=(9^r-1)/4 .
$$
Cancel $B_n$ using $Y^{3^n}-1=TB_nD_n$. The remaining exponent $h-b_n$ equals $H_\pm$ modulo $3^n$ for
$$
 H_+=h+3/4,\qquad H_-=h+1/4 .
$$
The substitution $Y\mapsto Y^{-1}$ preserves $(TD_n)$, which tends to zero in the $(3,T)$-adic topology. Passing to the limit gives
$$
 F^\pm(Y-1)=Y^{H_\pm}F^\pm(Y^{-1}-1).
$$

Consequently the centered series is invariant under inversion and has a unique expansion
$$
 Y^{-H_\pm/2}F^\pm(Y-1)=\sum_{j\ge1}c_j^\pm W^j,
 \qquad W=Y+Y^{-1}-2=T^2/Y .
$$
Indeed an invariant series with zero constant term has even first degree, since inversion starts with $-T$. Subtract its leading coefficient times the corresponding power of $W$ and repeat. The argument works over $\mathbf Z_3$ and modulo three. In particular **every finite first unit degree is even** under the assumptions here. This forces parity without imposing any upper bound on a delay.

Expanding back gives, separately for each sign,
$$
 c_1=a_2,\qquad a_3=(H/2-1)a_2,\qquad
 c_2=a_4-\binom{H/2-1}{2}a_2.
$$
For instance, if $R^-a_2^+=R^+a_2^-$, the cubic coefficient of $R^-F^+-R^+F^-$ is $R^-a_2^+/4$. The two reflection shifts alone explain that term. The first further comparison after centering is $R^-c_2^+-R^+c_2^-$. With $R^\pm=a_2^\pm$ and the three curves here, the centered determinant modulo three has first degree $\lambda^+$ in $T$, since $a_2^-$ is a unit and $a_2^+\equiv0$. Such a test modulo three alone gives no independent evidence of a deeper height identity.

## Balanced moments at any level

Set $m=3^n$, $L=3^{n-1}$ and $t=h/2\bmod m$. Index the row by balanced ternary digits $u_i\in\{-1,0,1\}$:
$$
 f(u)= [Y^{\,t+\sum_i 3^iu_i\bmod m}]\Theta_n,\qquad f(u)=f(-u).
$$
For $0\le k<m$, with ordinary ternary digits $k_i$, take
$$
 M_k=\sum_u f(u)\prod_i u_i^{k_i}
$$
using $u_i^0=1$. Each odd $k$ gives zero even before reduction.

**First-moment rule.** If $k$ is the first index with $M_k\ne0\bmod3$, then $\lambda^\pm=k-b_n$, and the first unit coefficient modulo three is
$$
 (-1)^{\lfloor n/2\rfloor+1} M_k/\prod_i k_i!.
$$
If no index survives, one obtains $\lambda^\pm\ge m-b_n$.

To see this, rotate the row by $Y^{(m-1)/2-t}$ modulo $Y^m-1$. The new exponents have ordinary digits $1+u_i$. Modulo three the rotation preserves the leading term in $T$ below degree $m$ since $Y^m-1=T^m$. By Frobenius,
$$
 Y^{\sum_i (1+u_i)3^i}=\prod_i(1+T^{3^i})^{1+u_i}\pmod3 .
$$
The coefficient at $T^k$ thus sums $\prod_i\binom{1+u_i}{k_i}$ against the row. Its highest monomial contributes $M_k/\prod_i k_i!$ and all the other terms have smaller indices. This triangular change of basis proves the moment assertion for $\Theta_n$. Finally $B_n\equiv T^{b_n}$ and $TD_n\equiv T^{m-b_n}$ modulo three, giving the signed result.

**Prediction from top-digit differences.** Suppose the preceding row of the same parity vanishes modulo three, with $n\ge3$. At fixed lower digits $u$ let $z$ be the highest digit and put $D(u)=f(u,1)-f(u,-1)$. Summing over $z$ gives zero modulo three by the Hecke relation, since the preceding row is zero. Thus the moments below $L$ vanish. Those from $L$ to $2L-1$ are exactly the moments of $D$, indexed by the lower digits. If the first nonzero one has lower index $j$, then
$$
 \lambda^\pm=L-b_n+j=(3^{n-2}-b_{n-2})+j .
$$
The index $j$ must be odd. If none survives, $\lambda^\pm\ge 2L-b_n$. This tests a new block of possible delays without dividing the row polynomial or computing higher derivatives.

## Four differences for the three twists

At $n=3$ the lower row $\Theta_1$ is zero modulo three exactly when the plus quadratic coefficient is divisible by three. In fact $B_1=1$, $\deg\Theta_1\le2$, and $TD_1\equiv T^3\bmod3$. Write the digits as $x,y,z$ from lowest to highest. The four differences
$$
 (a,b,c,d)=(D(1,0),D(0,1),D(1,1),D(1,-1))
$$
determine the entire difference table by oddness. For $n=3$ we have $L=9$, $b_3=6$. Test the following residues in order and stop at the first nonzero one.

| Moment | Formula modulo three | Predicted $\lambda^+$ |
|---|---|---:|
| $M_{10}$ from $xz$ | $2(a+c+d)$ | 4 |
| $M_{12}$ from $yz$ | $2(b+c-d)$ | 6 |
| $M_{14}$ from $x^2yz$ | $2(c-d)$ | 8 |
| $M_{16}$ from $xy^2z$ | $2(c+d)$ | 10 |

For example, summing $xD(x,y)$ gives twice the sum of the entries with $x=1$. If all four tests vanish then all four differences vanish, giving $\lambda^+\ge12$. This last case cannot be distinguished further from the differences alone.

The [independent replay](replay.txt) gives the following data. The fixed index $t$ is reduced modulo 27. The $c_2$ entries are centered quartic coefficients modulo three.

| Twist | $t$ | $(a,b,c,d)$ | Four tests | $a_2^+\bmod9$ | $a_2^-\bmod3$ | $(c_2^+,c_2^-)$ | $(\lambda^+,\lambda^-)$ |
|---|---:|---|---|---:|---:|---|---|
| 299 | 23 | $(2,1,0,0)$ | $(1,2,0,0)$ | 3 | 1 | $(1,1)$ | $(4,2)$ |
| 154 | 11 | $(2,0,0,1)$ | $(0,1,1,2)$ | 6 | 1 | $(0,2)$ | $(6,2)$ |
| 257 | 24 | $(0,1,1,2)$ | $(0,0,1,0)$ | 3 | 2 | $(0,2)$ | $(8,2)$ |

In particular even $a_2^+\bmod9$ agrees on 299 and 257. Neither that datum nor the common valuation determines the delay. The eight-entry test assumes the vanishing of the lower row, which one can check at conductor 9. The test uses information at conductor 81 and is not a prediction from the lower row alone.

## Reproduce and scope

From the repository root, use Python 3.9+ with assertions enabled.

```sh
d=research/signed/reflection
python3 -B "$d/moments.py" | diff -u "$d/replay.txt" -
```

[moments.py](moments.py) rebuilds the [level-32 Manin table](../../cyclotomic/vela/symbols.py) and uses continued fractions. It does not call PARI or read the atlas output. For the three parameters $D=299,154,257$ the character conductors $d$ are $1196,616,257$ and the curve conductors $N$ are $2860832,379456,2113568$. We use these as inputs and verify the reflection permutation explicitly. In the [normalization of 13.3](../../cyclotomic/vela/README.md#exact-arithmetic-input), the paired symbol is
$$
 2s(r)=\frac{\sqrt{D/d}}{2}\sum_{u\bmod d}\chi_d(u)M(r+u/d).
$$
The factor is $1/4,1/4,1/2$ respectively. The code evaluates the quadratic characters by reciprocity and checks evenness, the central zero, and all rows from $n=0$ through $3$.

After the eight-entry test the script recomputes all ordinary moments through degree $3^n-1$ at $n=2,3$. To check $a_2$ at these levels use $[T^2]\Theta_n(1+T)/3$ modulo $3^{\lceil n/2\rceil}$. Indeed the signs are positive, $B_n(1)=3$, $B_n'(1)/3$ is integral, $P_n(1)=0$ and $P_n'(1)$ vanishes to that precision by reflection. The same precision holds for the quadratic moment of $P_n$ by the $TD_n$ congruence and $D_n'(1)/D_n(1)\in\mathbf Z$. The cubic and quartic checks use $B_n\bmod3$ directly.

The final check realizes all $3^4$ difference tables by synthetic rows with even reflection and zero lower trace. In each selected column set the upper value to its prescribed difference, the middle to its negative and the lower to zero. Reflect to the opposite column and leave the fixed column zero. Ordinary moments recover the predicted degree in every case. The counts $54,18,6,2,1$ concern these model rows only. They do not give a distribution for elliptic curves. Neither the parity argument nor the differences rule out simultaneous delays on the two signs for other twists.
