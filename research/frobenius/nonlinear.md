# Pascal coefficients in the nonlinear correction

[First nonlinear term](next-coefficients.md) · [Rescaled profiles](profiles.md) · [Checker](nonlinear_audit.py) · [Results](nonlinear-results.txt)

**Research proof for independent review.** The argument uses the centered windows of [the two-rate proof](two-rates.md), the signed leading law and a finite seed. It concerns the unperturbed family only. No Lean certification is claimed.

## What delays the next error?

Work over $\mathbb F_3$ at $s=t-1$. Let $k=3j+2$, $q=3^k$, $E=3^{j+2}$, and write $O(N)$ for terms of degree at least $N$. For $w_k=1^{2k}2$ set

$$
U=U_k=s^{-9q}(B_{w_k}-A_{w_k}^3)(1+s),\qquad
\mathcal T(U)=U^3-U^9+U^{27}.
$$

The [previous approximation](next-coefficients.md) was $\mathcal T(U)+s^{3q}U^6$. For $j\ge1$ put $n=3^{v_3(j+1)}$. The first term of the **actual output minus this approximation** is

$$
\boxed{
-\frac{j+1}{n}\,s^{\,6q-3q/3^n+6E}.
}
$$

Divide the integers before reducing the sign modulo three. Add $243q$ to the shift to obtain the degree in the unnormalized output. The seed $j=0$ has first error $-s^{81}$.

| Input $k$ | $j+1$ | $n$ | Shift | Sign | Evidence |
|---:|---:|---:|---:|---:|---|
| 5 | 2 | 1 | 1,377 | + | Direct |
| 8 | 3 | 3 | 39,123 | − | Direct |
| 11 | 4 | 1 | 887,193 | − | Prediction |
| 26 | 9 | 9 | $6q-3q/19683+6E$ | − | Prediction |

The delay at $k=8$ is the first case of a hierarchy. Whenever $3^a$ exactly divides $j+1$, the first nonconstant index is $3^a$. The relative shifts approach six along $j+1=3^a$.

## 1. A second occurrence of the Frobenius operator

Use the centered all-ones coordinates $x=x_k=f_{2k+1}$ and $y=y_k=f_{2k+2}$ of [the centered recurrence](two-rates.md#1-the-centered-input), where $f_m=A_{1^{m-1}}(1+s)-1$. Put

$$
v=y-x^2,\qquad \xi=-x/s^{2q},\qquad Z=v/s^{5q}.
$$

The earlier arguments give $\xi=1+O(2q/3)$, $o(v)=5q+E$, and $U=s^E+\cdots$. The complete part of the unit below degree $q$ is

$$
\boxed{\displaystyle
\xi=\sum_{r=0}^{j+1}\binom{j+1}{r}s^{q(1-3^{-r})}+O(q).
}
$$

**Proof.** The seed at $k=2$ is $\xi=1+s^6+O(9)$ from the centered ghosts of 1111. Write $T=x_{k+2}$ and $Y=y_{k+2}$. The [previous expansion](next-coefficients.md#proof-of-the-correction) gives $T=x^9+O(27q)$ and $Y=O(45q)$. The odd update at scale $9q$ gives

$$
x_{k+3}=T^3-T^4+Y^2+T^5+O(108q)
       =x^{27}-x^{36}+O(81q).
$$

Divide by $-s^{54q}$. Then $\xi_{k+3}=\xi^{27}+s^{18q}\xi^{36}+O(27q)$. In the shifted term write $\xi^{36}=\xi^9\xi^{27}$ and replace the second factor by one, as its error starts at $18q$. In units of the new scale $27q$, the first summand preserves each relative exponent and the second sends $u$ to $2/3+u/3$. That moves $1-3^{-r}$ to $1-3^{-(r+1)}$. The two contributions add by Pascal's rule. Terms at the excluded endpoint stay outside.

**Operator interpretation.** Relabel the coefficient at relative exponent $1-3^{-r}$ by the monomial $L^{3^r}$ in a separate variable. This is a linear relabelling on this support. It does not preserve products. With $F(P)=P^3$, the resulting polynomial is

$$
C_j(L)=(1+F)^{j+1}L,\qquad C_{j+2}=(1+F)^2 C_j=S C_j .
$$

Thus the same $S$ acting on the limiting profiles occurs exactly after two steps on this coefficient list. This identifies a common operator on specified data. It leaves open a corresponding action on the entire Witt word or on the rational block matrices.

There is a direct digit readout. In characteristic three, if $j+1=\sum d_a3^a$, expand $(1+z)^{j+1}=\prod_a(1+z^{3^a})^{d_a}$. The coefficient of $z^{3^a}$ is $d_a$, since smaller factors have combined degree at most $3^a-1$. Thus the unit coefficients at indices $1,3,9,\ldots$ recover the ternary digits of $j+1$. The first nonconstant coefficient is at $r=n$ and equals $(j+1)/n$ modulo three.

## 2. The larger comparison

The unit $\xi$ below now denotes the genuine normalized all-ones coordinate. Its Pascal truncation alone need not suffice throughout the larger window. The extended result is

$$
\boxed{\begin{aligned}
U_{k+3}={}&\mathcal T(U)+s^{3q}\xi^{42} U^6
              -s^{6q}\xi^{57} U^3\\
          &-s^{9q}U^{12}
              +s^{12q}(\xi^{33}U^9-\xi^6U^{15})+O(15q).
\end{aligned}}
$$

Here is how this implies the first error formula. The leading correction in $\xi^{42}-1=(\xi^{14}-1)^3$ is at $3q(1-3^{-n})$ with sign $-(j+1)/n$. Since $U$ has leading coefficient one, the first change in $s^{3q}\xi^{42}U^6$ has the claimed degree and sign. It precedes $6q+3E$ because $q/3^n>E$ for $j\ge1$. Indeed $n\le j+1<2j$ for $j>1$ and $n=1$ for $j=1$. This inequality reverses at the seed, where the cubic correction wins.

For $j\ge1$, after replacing the original sixth-power coefficient by $\xi^{42}$, the next three omitted groups first contribute at $6q+3E$, $9q+12E$ and $12q+9E$, with signs $-, -, +$. These degrees strictly increase since $E/q\le1/9$.

## 3. Two extra weights in the centered recurrence

We prove the larger comparison for $k\ge5$ and check the seed separately. Let $P=x_{k+1}$, $Q=y_{k+1}$. In the following expansion a weight of one means degree $q$. We need

$$
\begin{aligned}
P &= x^3-x^4+y^2+x^5-x^6-x^4v+O(14q),\\
Q &= y^3-y^4+P^2+x^9+O(20q).
\end{aligned}
$$

To justify the extra coefficients, repeat the [integral comparison](two-rates.md#1-the-centered-input) with $m=2k+1,2k+2$ respectively. For an old split at $r$ put $l=m-r-1$ and $\Delta_l(Z)=D_{l+2}(-1,Z)-D_l(-1,Z^3)$. Its contribution is $-\Delta_l(\tilde f_r)$. Congruences here are additive modulo $3\mathbb Z_{(3)}$. The [tripling table](../../exploration/tripling.md) and $o(f_r)\ge H(r)$ give these lower bounds in weights.

| Old index $l$ | Odd update | Even update |
|---|---:|---:|
| 0 | 15 | 18 |
| 1 | 14 | 28 |
| 2 | 12 | 18 |
| 3 | 18 | 36 |
| 4 | 28 | 42 |
| 5 | 18 | 36 |

The odd $l=0$ bound uses $o(y_{k-1})\ge5q/3$ from the helper law, also valid at $k=5$ by its seed. Increasing $l$ by six multiplies the generic bounds by three, using 12 for the generic odd $l=0$ bound. The direct scalar terms are outside both windows by $L_{2k},L_{2k+1}$ at $k=5$ and scaling by 81 when $k$ increases by three.

The only old coefficients needed are
$\Delta_0[9]\equiv-1/3$, $\Delta_2[27]\equiv-1$ and $\Delta_2[28],\ldots,\Delta_2[31]\equiv0$. They follow by substituting the indicated degrees in
$[Z^d]D_l(-1,Z)=(-1)^{d+1}(\binom{3^{l+1}}d/3^{l+1}-\binom{3^l}d/3^l)$.
The checker uses exact fractions. Higher degrees lie beyond the cutoffs.

- For odd $m$, the old $l=2$ term is $y_{k-2}^{27}=-x^6+O(14q)$. Indeed the earlier $Q$ expansion at $k-3$ gives $y_{k-2}=-x_{k-3}^6+O(15q/27)$. Both $x_{k-3}^{162}$ and $x^6$ agree with $s^{12q}$ below $14q$ by Frobenius and the unit bound.
- For even $m$, the same split gives $x_{k-1}^{27}=x^9+O(20q)$ by the unit bound. The old $l=0$ term contributes $\tilde x^9/3$.

The new splits are $-D_1(-1,\tilde f_m)-D_0(-1,\tilde f_{m+1})$. The odd update has divided terms $(28\tilde x^6-\tilde y^3)/3$. Choose $\tilde y=\tilde x^2+\tilde v$ with supported lifts of $x,v$. The $27\tilde x^6/3$ part vanishes modulo three. Only $-x^4v$ survives below weight 14. The other mixed term starts at 14 and the remaining divided cube at 15. In the even update the combination $(\tilde x^9-\tilde P^3)/3$ has order at least $21q$ on choosing $\tilde P=\tilde x^3+O(9q)$, possible by the odd update. Lift stability applies to each whole scalar before separating its terms. This proves the two expansions.

## 4. Substitution and return to the word

The [exact sibling expression](../../geometry/three-points.md#change-the-last-digit) now gives

$$
R_k=-x^2v-xv^2-x^6+O(14q).
$$

In particular the $x^4v$ from $-x^4y+x^2y^2$ cancels the one in $P$. With $h=s^q$ this becomes
$U=-\xi^2 Z+h^3(\xi Z^2-\xi^6)+O(5q)$.

Use $T=P^3-P^4+Q^2+P^5+O(36q)$ and $Y=Q^3-Q^4+T^2+O(54q)$. Errors in $P,Q$ first affect $T$ at weight at least 32, since $P^3$ is Frobenius and the cross terms in $P^4,Q^2$ cost at least $18+14,12+20$. Squaring $T$ raises 32 to 50. The retained monomials are

| Weight | Contribution to $Y$ |
|---:|---|
| 45 | $x^{20}v+x^{15}v^3+v^9$ |
| 46 | $-x^{18}v^2$ |
| 47 | $x^{21}v$ |
| 48 | $x^{14}v^4+x^{19}v^2+x^{24}$ |
| 49 | $-x^{12}v^5+x^{22}v$ |

The checker expands these two polynomial steps independently. Divide by $s^{45q}$ to obtain $D$. Write $U_0=-\xi^2Z$ and $W=\xi Z^2-\xi^6$, so $U_0=U-h^3W+O(5q)$. The first row becomes $-U_0+U_0^3-U_0^9$ to this precision, since $\xi^9=1+O(6q)$. The next two rows give $-h\xi^{14}U_0^2+h^2\xi^{19}U_0$.

Substitution adds $W$ to the coefficient of $h^3$ and $+\xi^{16}ZW$ to that of $h^4$. At $h^3$ only $\xi^{14}Z^4$ remains modulo $O(2q)$, since $\xi^{18}=1+O(6q)$. At $h^4$ the sum is $-\xi^{12}Z^5+\xi^{17}Z^3$. Hence

$$
\begin{aligned}
D={}&-U+U^3-U^9-h\xi^{14}U^2+h^2\xi^{19}U\\
    &+h^3\xi^6 U^4+h^4(\xi^2U^5-\xi^{11}U^3)+O(5q).
\end{aligned}
$$

The [return comparison](two-rates.md#4-return-to-genuine-words) at scale $9q$ gives $U_{k+3}=-D^3+O(18q)$. Cubing the display proves the result. The factor $\xi^{18}$ multiplying $U^{12}$ may be replaced by one at the strict $15q$ cutoff.

## 5. Reproduction and limits

From the repository root with Python 3, GMP and a C++17 compiler, run

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered-audit
OMP_NUM_THREADS=6 python3 research/frobenius/nonlinear_audit.py /tmp/centered-audit
~~~

Omit the OpenMP flag for serial execution. Use the option --through 5 for the finite seed or --through 8 for the first two comparisons. The checker requests $\xi$ below $4q$, $U$ below $5q$ and the output below absolute degree $258q$. Each omitted input starts outside the requested window after its shift and Frobenius power. The [driver](centered_audit.cpp) uses centered integer ghosts independently of these recurrences and stores even powers. The checker compares all shifts, with missing coefficients treated as zero only inside the computed bounds.

| Transition | Old prediction | Full sixth power | Add cubic | Add twelfth power | Add both final terms |
|---|---:|---:|---:|---:|---:|
| 2 to 5 | 81 (−) | 81 (−) | None | None | None |
| 5 to 8 | 1,377 (+) | 1,539 (−) | 2,511 (−) | 3,159 (+) | None |
| 8 to 11 | 39,123 (−) | 39,609 (−) | 60,021 (−) | 79,461 (+) | None |

Each entry is the first remaining error and its sign, with “None” restricted to the strict window. The [raw results](nonlinear-results.txt) include all three comparisons. The largest checks 98,415 shifts, including 89,146 zeros. The bound $15q$ is sufficient. Its sharpness remains open. A useful next question is whether the coefficients of $\xi$ above the Pascal window can be eliminated from the transport using only $U$ and the index.
