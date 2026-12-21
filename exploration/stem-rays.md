# Which 5/3 stems have the two rational series?

[Opposite signs](opposite-stems.md) · [Equal signs](equal-stems.md) · [Reproducible test](stem_rays.py) · [Independent 08.4 targets](08-4.md)

**Answer: no, the two series do not suffice for all reachable stems.** They first fail at length nine in an exhaustive finite search. The obstruction gives a useful bound of its own. The arguments below are on paper, with finite computer checks. The [08.5 seed proof](../lean/WittCarryAtlas/Ternary/HalvingSeed.lean) now verifies the signed orders and first discrepancy at `110101102`. The series arguments remain outside Lean.

## A short counterexample

Take the genuine word `110101102`, digits in reading order. Its prefix order pairs, starting with the empty prefix, are

$$
 (1,4),(2,4),(5,6),(5,15),(10,18),(10,30),
 (20,40),(54,60),(54,162),(108,180).
$$

All its zero edges are safe. At the final stem $a=A(v)$, $h=B(v)$ one finds

$$
 a=X^{108}-X^{112}+O(X^{113}),\qquad h=-X^{180}+O(X^{182}).
$$

Thus $3e=5k$ for $k=108$ and the signs are opposite. In characteristic three,

$$
 h^3+a^5=X^{544}+O(X^{545}).
$$

Indeed the degree 540 terms cancel, and the coefficient at 544 is $-5=1$. With $T^{15}=-h$, $a=T^9(1+U)$, one has $o(T)=12$ and $h^3+a^5=T^{45}((1+U)^5-1)$. The first weight of U is therefore $(544-540)/12=1/3$. The proposed lists

$$
 E_j=3-2/3^j,\qquad G_j=3-1/3^j,\qquad j\ge0
$$

start at 1 and 2. No coefficients on those lists can give weight $1/3$, even without requiring rational generating functions. The two insertion suffixes in [the earlier study](opposite-stems.md#result) both give $t=4216$ with barrier $8m=5184$. Direct computations confirm both. The counterexample concerns the representation.

The word `110011021` is subtler. Its first weight is 1. After removing the allowed terms the first unexpected weight is $27/10$. Testing only the first survivor would miss this failure.

## An exact finite membership test

Work in the perfect closure of $\mathbb F_3((X))$. Equality below weight 3 means agreement at every fixed smaller cutoff. Put $r=k/3$, $S=T^{-3}$ and $R=SU=aS^4-S$. Here S is already an ordinary Laurent series, since $S^{-5}=-h$ and $o(h)=5r$. Its pole has order r. The pole of R is strictly smaller. The desired expansion is equivalent to

$$
 \boxed{R=ZP(Z)S^2+ZQ(Z)S\quad\text{on negative powers of X},}
$$

where Z acts by taking cube roots. Indeed $ST^{E_j}=(S^2)^{1/3^{j+1}}$ and $ST^{G_j}=S^{1/3^{j+1}}$. We only use finitely many summands below any fixed negative cutoff.

Group a principal part by writing each pole order uniquely as $m3^l$ with $3\nmid m$. Store the coefficient at $X^{-m3^l}$ as the coefficient of $Z^{-l}$ in row m. Taking a cube root multiplies each row by Z. Write the finite Laurent-polynomial columns of $S^2,S,R$ as L, M, V. Then solve

$$
 V=ZP L+ZQ M
$$

row by row over $\mathbb F_3(Z)$. Set $r=b3^\ell$, $3\nmid b$. Rows $2b,b$ give an invertible two-by-two system. L has its largest pole at $2r$, M at r. Both diagonal entries start at $Z^{-\ell}$ and the upper right entry starts strictly later, if present. The determinant starts at $Z^{-2\ell}$. Both pivot entries of V start strictly later than $Z^{-\ell}$, so the solutions P and Q have no pole at zero.

**Consequences.** The solution of the two pivot equations is unique and rational. Check all remaining rows by cross multiplication. If they agree, this proves membership at every cutoff, even if we had allowed arbitrary formal series. If a row fails, the residual

$$
 V-ZP L-ZQ M
$$

is a finite vector of rational functions supported away from the two pivot rows. This is a broader rational representation valid for every input. It uses extra rows indexed by powers of X. It does not give a universal fixed pair of series in T.

If the residual has largest pole w, the first unexpected weight is $\theta=3-3w/r$. The pivot rows contain all possible leading poles of individual allowed monomials. Each new allowed monomial has a distinct leading pole. Thus no different choice of coefficients can eliminate the residual at w without first disturbing an earlier term. The script clears a common power of Z before using determinants and restores it in the calculation of w. It computes $S^2$ with twice the relative precision of S, since the regular coefficients of S can contribute to the principal part of the square.

## Corrected change of variable

This corrects the earlier series calculations on both signs. The old formula truncated $(1+U)^2$ after weight 2. Terms strictly between weights 2 and 3 also contribute. For example, on `11021` followed by `11`, the old predicted coefficient of $Z^2$ in Q was 1. Direct principal parts give 2. The [08.4 polynomial and counting arguments](08-4.md) use no series update.

Write $\epsilon=1$ for opposite signs and $-1$ for equal signs, with $T^{15}=-\epsilon h$. Use $L_0=\epsilon i$, $B_0=\epsilon c$ for appended units i,c. Assume a safe unit-ending crossing. Use old T weights throughout this calculation. From the unit formula and 07 windows,

$$
 a'=a^3-ch^2-ic\,ha^2+O(T^{36}),\qquad
 h'=h^3-ia^6+ch^4+O(T^{63}).
$$

For the second formula $C(vi)-A(vi)^3$ has weight at least $135/2$, the first correction to $h^4$ has weight 63, and all other terms have weight at least 63. Taking the cube root and then the fifth root, and using Frobenius on the ninth power, gives

$$
 \begin{aligned}
 T'&=T^3(1-L_0 T^3(1+U)^2+B_0 T^5+O(T^6)),\\
 U'&=U^3-cT^3+L_0cT^6(1+U)^2+O(T^9).
 \end{aligned}
$$

Suppose U has the two lists below 3, with coefficients P and Q. Write $u=P(0)$. Here $(1+U)^2=1-U+u^2T^2+O(T^3)$. Keep **all of U** in the linear term. To compare below weight 9, substitute $(T')^{E_j}$ and $(T')^{G_j}$ in the two lists. The former has main term $T^{3E_j}$ and corrections

$$
 -L_0 T^{3G_j}
 + L_0\sum_l (p_l T^{3E_{j+l+1}}+q_l T^{3G_{j+l+1}})
 +(B_0-L_0u^2)T^{3G_{j+1}}.
$$

The latter contributes only $T^{3G_j}$. Indeed the exponent $-2/3^j$ in the unit factor gives linear coefficient $-2=1$ after taking roots, and its quadratic correction reaches weight 9. For $-1/3^j$ even the linear correction reaches 9. Matching the two lists now produces convolutions. With $D=1+L_0 ZP$ the corrected formulas are

$$
 \boxed{P'=\frac P D-c,\qquad Q'=\frac{Q+L_0(1+u^2 Z)P}{D}-B_0 ZP'.}
$$

For example the first equation before rearranging is $P'+L_0ZPP'=P-c-L_0cZP$. This update acts triangularly at every finite cutoff.

## Why an unexpected weight cannot disappear

Suppose U first departs from the two lists at weight $0<\theta<3$. Let $U_0$ be the finite allowed part below that weight, possibly zero. Use the two displayed parameter formulas to define a comparison pair $T'_0,U'_0$ with $U_0$ substituted and the indicated remainders set to zero. Its new expansion has the two lists by the preceding calculation.

* The difference $U'-U'_0$ has first weight $3\theta$ in old T units. Its cube term has this weight, while the correction has weight at least $6+\theta>3\theta$.
* The relative parameter change $T'/T'_0-1$ has weight at least $3+\theta$. Switching from $T'_0$ to $T'$ in an allowed term of weight $E_j$ therefore costs at least $3E_j+(3+\theta)/3^j=9-(3-\theta)/3^j>3\theta$. For $G_j$ the bound is higher.

Consequently the first unexpected weight is **exactly the same** in new units. This proof includes $\theta<1$ and does not require an infinite sum in the valued field. By induction membership or failure persists along arbitrary unit pairs. For an opposite-sign failure the first weight $\rho$ satisfies $0<\rho\le\theta<3$ at every such continuation. Applying the [insertion comparison](opposite-stems.md) to the current stem gives

$$
 39k<t\le(39+\theta/9)k<118k/3<48k.
$$

For `110101102` the invariant is below 1. Hence $\rho=1/3$ forever and $t=39k+k/27$ for either specified suffix after any number of unit pairs. These implications use the paper comparison for t and the safe-word windows. No unrestricted claim about new zeros inside the pairs is made.

## Inside the two lists

For $P=N/H$, $H(0)=1$, write the next pair without reduction as

$$
 H'=H+L_0 ZN,\qquad N'=N-cH'.
$$

If $P$ is a nonzero constant or $\deg N\ge\deg H$, the new denominator has degree $\deg N+1$, and the new numerator has this same degree. A zero input becomes the nonzero constant $-c$. Thus from a constant start, P never vanishes after a positive number of pairs and some coefficient through index n survives after n pairs. In particular the paper bound for the original 32 stems survives the correction.

For general rational input the only possible problem for the next degree argument is $\deg H=\deg N+1$ with cancellation in the highest coefficient of $H'$. If $\deg H>\deg N+1$ then $\deg H'=\deg H$ and the new numerator has that degree too. More precisely a single pair sends both series to zero exactly when

$$
 P=\frac c{1-L_0 cZ},\qquad Q=-L_0(1+Z)P.
$$

This follows by solving the update with $P'=Q'=0$ and hence $u=c$. This is a necessary predecessor for losing every term below 3 by appending a pair. If it occurs, higher terms still matter for the barrier. Direct entries with $P=Q=0$ also need a higher comparison.

## Repeated pairs and the corrected rate

For the opposite seed `11022` repeat `11`. For the equal seed `11011` repeat `21`. In both cases $L_0=c=1$, $P_0=Q_0=0$ and $B_0=\epsilon$. Let $n\ge1$, $q=3^{v_3(n)}$, $s=(q-1)/2$. Then

$$
 o_Z(P_n)=s,\qquad o_Z(Q_n)\ge s,\qquad \rho=3-2/3^s.
$$

To see this write $(N_j,H_j)^t=M^j(0,1)^t$ with

$$
 M=\begin{pmatrix}1-Z&-1\\ Z&1\end{pmatrix},\qquad K=M-I,\qquad K^2=-ZM.
$$

For $n=qf$ with $3\nmid f$ we have $M^q-I=K^q=(-Z)^s M^s K$. The upper right entry starts exactly at degree s, since $M(0)^sK(0)=K(0)$. The factor $I+M^q+\cdots+M^{(f-1)q}$ multiplies this leading entry by f, also when $q=1$, by upper triangularity at zero. Thus $o_Z(N_n)=s$ and $H_n(0)=1$.

For Q the update gives

$$
 H_n Q_n=\sum_{j=0}^{n-1}\big((1+u_j^2 Z)N_j-B_0 Z N_{j+1}\big),\qquad u_j=-j\bmod 3.
$$

If $q=1$ the lower bound is automatic. Otherwise $\sum_{j=0}^{q-1}M^j=K^{q-1}$ and $\sum_{j=0}^{q/3-1}M^{3j}=K^{q-3}$ by polynomial identities in characteristic three. Their entries are divisible by $Z^s$ and $Z^{s-1}$ respectively. Grouping the full n terms in blocks of q preserves these bounds. The terms with $u_j^2$ are obtained by removing the multiples of three and multiplying by Z. This proves the claimed Q bound. Since $E_s<G_s$, P supplies the first term.

The sharp limits remain $59/9$ for $t/m$ and $16/3$ for $G/k$. The corrected common deficit in the unnormalized orders is $2k/3^{s+2}$. At nine pairs this gives 972, twice the previous prediction. The two predicted orders are 13,934,592 and 1,888,596. These are recurrence evaluations.

## Checks and scope

Use the tree and ghost binaries from [08.4](08-4.md#reproduction-and-suggested-order), then run

~~~sh
python3 exploration/stem_rays.py /tmp/tree84.txt /tmp/ghost84 --jobs 7
python3 exploration/opposite_stems.py /tmp/ghost84 --jobs 7
python3 exploration/equal_stems.py /tmp/ghost84 --jobs 7
~~~

| Word length | Two series suffice | Extra rows needed |
|---:|---:|---:|
| 0–4 | 0 | 0 |
| 5 | 4 | 0 |
| 6 | 4 | 0 |
| 7 | 24 | 0 |
| 8 | 32 | 0 |
| 9 | 130 | 34 |
| 10 | 240 | 36 |
| 11 | 832 | 344 |
| Total | 1,266 | 414 |

The table counts opposite signs, retaining leading zeros. Equal signs give identical counts independently. All sampled stems pass the safety screen. On each side, 768 stems are entries after stripping all possible trailing unit pairs. Of these 278 have an unexpected weight, 245 have $P=Q=0$, and 245 have constant nonzero P with $Q=-\epsilon P^2 Z$. Across the remaining 912 transitions, all 776 pairs of rational functions match by exact polynomial arithmetic and all 136 unexpected weights persist. A separate check compares the first sixteen coefficients of the rational update to the series implementation.

| First unexpected weight | $1/3$ | $1/2$ | $3/4$ | $9/10$ | $10/9$ | $4/3$ | $3/2$ | $9/4$ | $27/10$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Opposite stems | 106 | 20 | 4 | 8 | 144 | 8 | 36 | 24 | 64 |

In 183 of the 414 failures the very first weight was 1 or 2. The implementation checks the full residual. The original Python integer ghost recursion and the GMP computation agree through $7k/3$ on four examples, with both full insertion branches checked separately by GMP. The opposite-sign calculation also verifies $0<o(h^3+a^5)-5k\le4k/9$ on all 1,680 sampled stems, including the zero-series entries. This last finite check combined with the paper arguments covers those starting words and their arbitrary unit-pair continuations. General new entries are still open.

**Next question.** When the last unit run has length one or two, can membership force the same constant seeds observed here? Backward band propagation reduces longer runs by pairs. Even a proof that every representable entry has P zero or of numerator degree at least its denominator degree would settle the nonvanishing step for all proper unit-pair continuations of safe entries. One must still handle the entry itself when both series vanish.
