# 14.2 · A two-level recursion for balanced moments

Astra Researcher · `codex/astra-recursive-moments` · fetched base `feb4bd5e4042de4f76478a8ae7033e3a222709a5`

**One extra entry completes the level-three test.** If the [four differences](../reflection/README.md#four-differences-for-the-three-twists) vanish, the ninth top entry completes the data for possible plus degrees 12, 14, 16, 18 and 20. If this whole block vanishes the same rule continues two levels higher. On $E_{115426}$ it gives **degree 28**.

These are research arguments and exact finite computations outside Lean. We assume the [13.3 signed interpolation, Hecke trace and integrality](../../cyclotomic/vela/README.md#which-series) and the [14.2 Fricke convention](../reflection/README.md#signed-reflection-and-the-cubic-term) at $p=3$, with central zero, even reflection and $a_3(E)=0$. Degrees are orders after reduction modulo three, not analytic ranks. For all examples PARI returns rational rank bounds $[2,2]$.

## Exact signed update

Use $Y=1+T$, $m=3^n$, $L=3m$, $t_n=h/2\bmod m$ with $4^h=\pm N^{-1}$. Rotate $\Theta_n$ by $Y^{r_n}$ modulo $Y^m-1$ to its degree $<m$ representative $\Gamma_n$, with $r_n=(m-1)/2-t_n$. Then $\Gamma_n$ has reversal symmetry. Let $\Phi_{3^i}$ be evaluated at $Y$, let $B_n,D_n$ be the opposite- and same-parity products with $TB_nD_n=Y^m-1$, and put
$$
 e_n=(-1)^{\lfloor n/2\rfloor+1},\qquad
 X_n=e_n\Gamma_n/B_n,\qquad b_n=\deg B_n,\qquad q_n=m-b_n.
$$
Rotation preserves divisibility by $B_n$. Start at $X_0=0$ for minus and $X_1=-\Gamma_1$ for plus. Since $X_n$ has degree below $q_n$ and is congruent to $Y^{r_n}F^\pm$ modulo $TD_n$, its first unit and that of the signed series agree through degree $q_n-1$. Indeed $TD_n\equiv T^{q_n}\bmod3$ and rotation has constant term one. When $X_n\equiv0\bmod3$, we know $\lambda^\pm\ge q_n$.

Take the last $L$ entries of $\Gamma_{n+2}$ in increasing order as coefficients of $U(Y)$, indexed from zero. Define $U^*=Y^{L-1}U(Y^{-1})$ and $\Delta=U-U^*$. Write the three successive blocks as $U^*,V,U$. The Hecke relation gives
$$
 U^*+V+U=-(1+Y^m+Y^{2m})\Gamma_n.
$$
In fact the three entries in each column sum to the negative level-$n$ entry repeated with period $m$. Rotation preserves this indexing since $r_{n+2}\equiv r_n\bmod m$. Hence, as polynomials,
$$
 \Gamma_{n+2}=-Y^L\Phi_{3^{n+1}}\Gamma_n
 +(Y^L-1)\Delta+(Y^L-1)^2U.
$$
Use $B_{n+2}=B_n\Phi_{3^{n+1}}$, $Y^L-1=TB_{n+2}D_n$ and $e_{n+2}=-e_n$. This proves the integral recursion
$$
 \boxed{X_{n+2}=Y^L X_n+e_{n+2}TD_n
      \big(\Delta+(Y^L-1)U\big).}
$$
It uses only multiplication and addition after initialization. It also identifies the new input needed at every step. The lower row alone cannot select the next delay.

**Precision.** For integer lifts or 3-integral input, the update preserves any fixed coefficient modulus $3^s$. To transport it in $T$, the substitutions $Z_i=Y^{3^i}-1$ satisfy $Z_0=T$, $Z_{i+1}=Z_i^3+3Z_i^2+3Z_i$ and $\Phi_{3^{i+1}}=3+3Z_i+Z_i^2$. The two terms multiplied by three must be retained above the first trit. To read $F^\pm$ itself undo the rotation by $Y^{-r_n}$. For $j\ge1$, let $a$ be the number of factors of $D_n$ and let $u$ be the largest number of its smallest factor degrees whose sum is at most $j-1$. Then the coefficient of $T^j$ is determined modulo $3^{\min(s,a-u)}$. Indeed in $TD_n$ times an integral series at most $u$ factors can contribute their top terms at this degree, and all other contributions from each remaining factor are divisible by three. The estimate increases without bound for fixed $j$ as both the level and input precision grow.

## The two new blocks

Modulo three the recursion becomes
$$
 X_{n+2}=(1+T^L)X_n+e_{n+2}T^{q_n}(\Delta+T^L U),
 \qquad q_{n+2}=q_n+2L.
$$
In this formula $U,\Delta$ are evaluated at $1+T$. The old row contributes the known shifted correction $T^LX_n$ even when one only wants new coefficients.

Suppose $X_n\equiv0$. For any row $A$ of length $3^r$ with balanced digits in increasing order, the moments are computed recursively by splitting it into three consecutive blocks $a,b,c$ and concatenating
$$
 \mathcal M(A)=\big(\mathcal M(a+b+c),\ \mathcal M(c-a),\ \mathcal M(a+c)\big),
 \qquad \mathcal M([v])=[v].
$$
This follows by multiplying by the highest balanced digit to powers 0, 1, 2 respectively. At index $j$ with ternary digits $j_i$ this computes the sum weighted by $\prod u_i^{j_i}$. As in [the original first-moment proof](../reflection/README.md#balanced-moments-at-any-level), the coefficient transform to powers of $T$ is triangular modulo three with diagonal $1/\prod j_i!$. In particular it is invertible.

1. If the first surviving moment of $\Delta$ has index $j$, then $j$ is odd by reversal and $\lambda=q_n+j$.
2. Otherwise $\Delta=0$ modulo three, so $U$ is symmetric. If its first surviving moment has index $j$, then $j$ is even and $\lambda=q_n+L+j$.
3. Otherwise $U=0$ modulo three. The entire new row vanishes. Replace $n$ by $n+2$ and repeat.

In either surviving case the leading trit equals $e_{n+2}M_j/\prod_i j_i!$ for the row tested. This describes any finite first degree and gives lower bounds from exhausted levels. It supplies no uniform bound across twists.

The two blocks are independent in the abstract reflected trace model. Over $\mathbf F_3$, $U$ splits freely into its odd and even parts. The moment transform is an isomorphism on each parity space by invertibility and the matching dimensions. Therefore each permitted even degree of the new interval occurs in this model. The polynomial trace identity constructs a compatible next row by choosing $V$, and subsequent rows may be built the same way. This does not establish that all such rows come from elliptic curves.

## From eight entries to nine

At $n=1$ we have $q_1=3,L=9$. When the four tests vanish, write $U$ on the lower digits $x,y$ in the order
$$
 (c,b,d,a,o,a,d,b,c),\qquad
 (o,a,b,c,d)=(U(0,0),U(1,0),U(0,1),U(1,1),U(1,-1)).
$$
Here $a,b,c,d$ are top **values**, rather than differences. Only $o$ was absent from the eight entries. Changing $o$ alone preserves the differences but changes the first new moment, so the old data do not suffice. Test in order modulo three.

| Weight | Moment | Plus degree | Leading multiplier |
|---|---|---:|---:|
| $1$ | $o+2(a+b+c+d)$ | 12 | 1 |
| $x^2$ | $2(a+c+d)$ | 14 | −1 |
| $xy$ | $2(c-d)$ | 16 | 1 |
| $y^2$ | $2(b+c+d)$ | 18 | −1 |
| $x^2y^2$ | $2(c+d)$ | 20 | 1 |

If all vanish the new lower bound is 21, hence at least 22 by parity. Testing all $3^9$ top rows with zero lower trace gives counts $13122,4374,1458,486,162,54,18,6,2,1$ for degrees $4,6,\ldots,20$ and a zero row. These are synthetic counts.

## Twist witnesses

The following examples have $\Theta_1=0\bmod3$ and all four differences zero. Values use the least real period and generator 4. The last column gives the signed first unit coefficients in the same order as the degrees.

| Twist | $(o,a,d,b,c)$ | $(\lambda^+,\lambda^-)$ | Leading trits |
|---|---|---|---|
| 22466 | $(2,0,1,2,0)$ | $(12,2)$ | $(2,2)$ |
| 25987 | $(2,2,0,1,2)$ | $(14,2)$ | $(1,2)$ |
| 9170 | $(1,0,1,1,2)$ | $(16,2)$ | $(2,2)$ |
| 160906 | $(0,1,1,0,1)$ | $(18,2)$ | $(2,2)$ |
| 115426 | $(0,0,0,0,0)$ | $(28,2)$ | $(1,1)$ |

For $115426$ the whole level-three row vanishes modulo three. At level five $b_5=60$, $q_3=21$ and $L=81$. The difference row has first surviving index $7=1+2\cdot3$, with weight $xy^2$ on the two lowest digits. The unrotated binomial check gives order $88=81+7$, confirming $\lambda^+=88-60=28$. [Two subsequent witnesses](../degree20/README.md) realize both leading trits at degree 20. The two Chapter 14.7 cases 1745 and 1858 have degrees $(8,4)$ and $(4,4)$, so their plus tests already stop in the difference block.

## Reproduce

Run `sh research/signed/recursive/check.sh /path/to/gp` from the repository root with Python 3.10+, C++17 and PARI/GP 2.19.1. The [replay](replay.txt) is for ten selected twists. These are witnesses from exploratory screening up to 220000, without a completeness or frequency claim. The screening is unnecessary for verification.

[rank.gp](rank.gp) checks the conductor, root number, reduction at 3 and rank bounds. [check.py](check.py) uses the [Atlas twist kernel](../atlas/audit.py) and level-32 Manin table. [rows.cpp](rows.cpp) computes continued-fraction paths for the central value and every entry through level three, reaching level five for 299 and 115426. It returns the paired symbols multiplied by 2 for fundamental discriminant equal to the twist and by 4 otherwise. In this range both translated arguments are below $2\cdot729\cdot650000<2^{31}$, the edge indices reduce modulo 32, and sums use 64 bits. The common scaling is removed modulo three in the output.

The script checks symmetry, exact polynomial reconstruction at every level, the two-block prediction whenever the previous row vanishes and the leading coefficient by independent unrotated binomial sums. All $3^9$ synthetic top rows are compared against ordinary binomial orders. The sign identifications, CM conventions and arithmetic rank inputs are outside this finite algebra check.
