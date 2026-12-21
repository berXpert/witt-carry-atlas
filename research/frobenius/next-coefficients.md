# The second survivor and the first nonlinear correction

[Review of Astra's argument](astra-review.md) · [Original two-rate law](two-rates.md) · [Direct checks](signed-results.txt)

**Research proof, pending independent review.** Let $k=3j+2$, $q=3^k$, $E=3^{j+2}$, $s=t-1$ and $w=1^{2k}2$. Define $R_k=(B_w-A_w^3)(1+s)$ and $U_k=s^{-9q}R_k$. Here $U_k$ is the discrepancy with the baseline removed. In this note $O(N)$ means terms of $s$-degree at least $N$.

## The first four nonzeros

For every $j\ge0$,

$$
U_k=s^E+s^{5E/3}+s^{19E/9}-(j+1)s^{3E}+s^{31E/9}
   +O(31E/9+1).
$$

The coefficient at $3E$ is read modulo three. When $j\equiv2\pmod3$ it vanishes, so the fourth survivor switches to $31E/9$. The absolute degrees of $R_k$ are obtained by adding $9q$.

| $k$ | First | Second | Third | Fourth |
|---:|---:|---:|---:|---:|
| 2 | 90 | 96 | 100 | 108 (−) |
| 5 | 2,214 | 2,232 | 2,244 | 2,268 (+) |
| 8 | 59,130 | 59,184 | 59,220 | 59,328 (+) |
| 11 | 1,594,566 | 1,594,728 | 1,594,836 | 1,595,052 (−) |

**Proof.** The first two rows are finite seeds from [the driver](centered_audit.cpp). For $k\ge5$ the [signed transport](two-rates.md) holds strictly below $2q$, which exceeds $31E/3$ since $E/q\le1/9$. Cubing transfers every displayed term. The negative ninth power contributes only at $9E$ in this window since $9(5E/3)>31E/3$. The 27th power contributes nothing. Thus the coefficient at three times the new excess decreases by one at every step. All other displayed coefficients propagate unchanged, including the gaps.

### Astra's normalized difference has a seed exception

Let $x=x_k,y=y_k$ be the two all-ones coordinates of [Astra's proof](https://github.com/berXpert/witt-carry-atlas/blob/1411f4b49dd91dd7f1f9003cd2ffaebeff2dc035/research/frobenius/astra/README.md), with $v=y-x^2$ and $\mathcal V=v^{1/q}/s^4$. For $j\ge1$ its first two terms are

$$
\mathcal V=-s^{1+9^{-j}}-s^{1+(5/3)9^{-j}}+\cdots .
$$

Indeed $R_k=-x^2v+O(12q)$ as shown below, and $x^2/s^{4q}=1+O(2q/3)$. The second term lies strictly before any change of coefficient caused by that unit. At $j=0$ its gap equals the unit cutoff. The direct seed gives $v=-s^{54}+s^{60}+O(61)$, hence $\mathcal V=-s^2+s^{8/3}+\cdots$. The second **sign** changes. This exception does not affect the second term of $U_k$.

## The first error of the additive operator

Write $\mathcal T(u)=u^3-u^9+u^{27}$. For every $k=3j+2$,

$$
\boxed{U_{k+3}=\mathcal T(U_k)+s^{3q}U_k^6+O(5q).}
$$

For $k\ge5$ the first disagreement with the purely additive law is therefore **exactly at shift $3q+6E$ with difference $+1$**, since $3q+6E<5q$. The baseline for this shift is $9\cdot3^{k+3}$. At $k=2$ the correction is out of range.

| Transition | Earlier strict cutoff | First linear mismatch | New strict cutoff | Mismatches after correction |
|---|---:|---:|---:|---:|
| 5 to 8 | 486 | 891 | 1,215 | 0 |
| 8 to 11 | 13,122 | 20,169 | 32,805 | 0 |

For $k=8$ the output coefficient at 20,169 is $-1$ while the linear prediction is $+1$. Their difference is $+1$ in the field. Neither mismatch contradicts the earlier estimate.

## Proof of the correction

We use the two windows (1) of the [earlier derivation](two-rates.md#1-the-centered-input), in particular the strict $12q$ precision for the first update. The exact sibling expression and that update give

$$
R_k=-x^2v-xv^2+O(12q)=-x^2v+O(12q),
$$

since $o(x)=2q$ and $o(v)=5q+E$ by the [audited argument](astra-review.md). The combination $2x^5-x^3y-xy^2=-xv^2$ is responsible for the gain in precision.

Give $x,v$ weights 2 and 5 in units of $q$. Put $P=x_{k+1}$, $Q=y_{k+1}$ and $T=x_{k+2}$. Substituting $y=x^2+v$ in the two windows gives

$$
\begin{aligned}
P &=x^3-x^2v+v^2+x^5+O(12q),\\
Q &=-x^6+x^5v+v^3-x^3v^2+x^8+O(17q).
\end{aligned}
$$

In $Q=P^2+y^3-y^4+O(18q)$ the two negative copies of $x^8$ sum to $+x^8$. For the next first coordinate retain one additional weight:

$$
\begin{aligned}
P^3 &=x^9-x^6v^3+O(29q),\\
-P^4&=-x^{12}+x^{11}v-x^9v^2-x^{14}+O(29q),\\
Q^2&=x^{12}+x^{11}v+x^6v^3-x^9v^2+x^{14}+O(29q),\\
T&=x^9-x^{11}v+x^9v^2+O(29q).
\end{aligned}
$$

Here $P^5$ starts at weight 30. Squaring $T$ and adding $Q^3$ cancels $x^{18}$, and $Q^4$ starts at 48. Consequently

$$
y_{k+2}=x^{20}v+x^{15}v^3+v^9-x^{18}v^2+O(47q).
$$

The last monomial has weight 46. It is the first omitted term needed for the new comparison.

Put $\xi=-x/s^{2q}=1+O(2q/3)$, $Z=v/s^{5q}$ and $D=y_{k+2}/s^{45q}$. We have $U_k=-\xi^2Z+O(3q)$ and

$$
D=\xi^{20}Z-\xi^{15}Z^3+Z^9-s^q\xi^{18}Z^2+O(2q).
$$

Since $\xi^9=1+O(6q)$, the first three terms agree with $-U_k+U_k^3-U_k^9$ below $2q$. For the last term, replacing $\xi^{18}Z^2$ by $U_k^2$ costs at least $2q/3$ in relative precision. Thus

$$
D=-U_k+U_k^3-U_k^9-s^qU_k^2+O(5q/3).
$$

Finally $U_{k+3}=-D^3+O(18q)$ by the [return to genuine words](two-rates.md#4-return-to-genuine-words) at helper index $k+2$ and scale $9q$, since $o(y_{k+2})\ge45q$. Cubing in the field proves the formula with strict precision $5q$.

## Reproduction

From the repository root, using GMP, a C++17 compiler and Python 3:

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered-audit
OMP_NUM_THREADS=6 python3 research/frobenius/signed_audit.py /tmp/centered-audit
~~~

Omit the OpenMP flag for a serial build. The optional argument `--through 8` skips the large case. The [checker](signed_audit.py) compares all coefficients in each stated window, including zeros. To generate its data the driver computes the ordinary lifted ghosts at $1+s$, using $-1+s$ as representative of the zeroth output and keeping the input constant 1. Their nonconstant difference has even coefficients $2\binom{3^i}{2h}$ in degree $2h$. Store just even powers. Every ghost division is checked. With at most 23 interior digits, each multiplication uses at most 1,000,001 entries and modulus at most $3^{26}$, giving a bound below $2^{128}$ per packed slot. The stored powers are recubed at increasing precision. Parallel tasks act on disjoint rows. The original forecast remains unchanged.
