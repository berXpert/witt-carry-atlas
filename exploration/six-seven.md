# The sixth discrepancy depends on C. The seventh returns to 243m.

[Previous experiment](fifth-coordinate.md) · [Normalized ghosts](residuals.md) · [Data](six_seven.csv) · [Word checks](six_seven.py) · [Scalar checks](scalar_windows.py)

Write $(A,B,C,D,E,F,G,\ldots)$ for the ternary Witt difference row at a descending word $w=zbb$, with $b=\pm1$. Let $o$ be order at zero, $e=o(B)$, $c=o(C)$ and $m=o(A(z))$. For all 1,040 sampled words $e=6m$.

| First term | Order | Coefficient |
|---|---|---|
| $F-D^3$ | $18e+3c$ | $-C_c$ |
| $G-E^3$ | $243m=81e/2$ | $[X^m]A(z)$ |

The first line means that $-B^{18}C^3$ gives the correct initial term. Higher coefficients can differ. For 1022 the first difference from this candidate occurs at degree 342, just nine degrees after the initial term.

| Word | $e$ | $c$ | Sixth order | After removing $-B^{18}C^3$ | Seventh order | Seventh sign |
|---|---|---|---|---|---|---|
| 1022 | 12 | 39 | 333 | 342 | 486 | $-1$ |
| 2011 | 12 | 39 | 333 | 342 | 486 | $+1$ |
| 101022 | 24 | 87 | 693 | 720 | 972 | $-1$ |
| 102011 | 24 | 84 | 684 | 738 | 972 | $+1$ |
| 121011 | 36 | 114 | 990 | 1008 | 1458 | $-1$ |

The last two words both end in 11. Their seventh signs are opposite. The final digit alone gives the wrong sign in 244 cases. The prefix predicts all 1,040. The factor $243=3^5$ occurs in the order of a higher difference relative to the prefix scale. The question about forbidden **first** orders $d(w)$ remains separate.

## Scope and hypotheses

This is a conditional derivation on paper, with exact scalar and finite word tests. No universal reachability statement or Lean verification is claimed. Number the coordinates from zero. Put $s_i=r_i(z)$, $x=s_0$, $T=s_1-bx^2$ and $U=D-B^3$. The following are sufficient hypotheses. Every one was tested on the sample.

1. $m>0$, and $o(s_i)$ is at least $m$ times the corresponding entry of $(1,3,6,9,18,27,54,81,162)$.
2. $o(s_6-s_4^3)>72m$, $o(s_7-s_5^3)>180m$, $o(s_8-s_6^3)>243m$.
3. At $w$, assume $o(A)>e=6m$, $3e<c<4e$, $o(T^3-B)\ge8m$ and $o(U)=27m$. In the remainder table we also use $[X^{27m}]U=[X^m]x$.

The second set asks only for bounds at the shorter prefix. No predicted order for $F-D^3$ or $G-E^3$ enters the hypotheses.

## Four finite scalar calculations

Use the normalized ghosts $a_j=g_j(r)/3^j$ from the [integral derivation](residuals.md). For $j\ge2$ put $Q_j=a_j-\phi(a_{j-2})$, with $\phi(f)=f(X^3)$. Define

$$
f_i(Y)=\frac{(b+Y)^{3^{i+1}}-b^{3^{i+1}}}{3^{i+1}}
-\frac{(b+Y)^{3^i}-b^{3^i}}{3^i},
\qquad \psi_i(Y)=f_i(Y)-f_{i-2}(Y^3).
$$

Use compatible integral lifts throughout. Congruences of rational expressions mean coefficient differences in $3\mathbb Z_{(3)}$ through the specified degree. Replacing an integral lift by one congruent modulo three inside $Y^{3^k}/3^k$ is valid by the binomial theorem. In particular $\phi(Y)$ can be replaced there by $Y^3$. All multiplications inside powers use integral lifts. We only add or subtract the resulting rational congruences.

The two equal digit updates give

$$
 Q_j(w)\equiv Q_{j+2}(z)-\psi_{j+1}(x)-\psi_j(T).
$$

The [scalar check](scalar_windows.py) compares every binomial coefficient for both signs. Cutoffs are inclusive.

| Function | Through degree in $Y$ | Surviving expression |
|---|---|---|
| $\psi_4$ | 36 | $-Y^{27}$ |
| $\psi_5$ | 90 | $-Y^{81}/3$ |
| $\psi_6$ | 180 | $0$ |
| $\psi_7$ | 243 | $-Y^{243}$ |

By hypothesis $Q_6(z),Q_7(z),Q_8(z)$ vanish through $72m,180m,243m$ respectively. To check this, expand the normalized ghosts. In $Q_6$ all divided powers have weights at least 81. In $Q_7$ only the first divided cube needs attention beyond the ordinary discrepancy. The cube difference of $s_6$ and $s_4^3$ divided by three starts strictly past weight $2\cdot54+72=180$ using matching lifts. Likewise in $Q_8$ the analogous bound is $2\cdot81+180>243$. All further divided powers are above the cutoffs. Here weight is degree divided by $m$.

Since $o(T)=2m$, substitution gives

$$
Q_4(w)\equiv T^{27}\quad(\text{through }12e),\qquad
Q_5(w)\equiv T^{81}/3\quad(\text{through }30e),\qquad
Q_6(w)\equiv x^{243}\quad(\text{through }243m).
$$

## Isolating the sixth coordinate

Write $P=T^{27}$ and $L=P-B^9$ over the field. Then $o(L)\ge12e$ by Frobenius. Use the lift $P=B^9+L$ in the divided cube. The fourth normalized difference gives

$$
E-C^3+\frac{D^3-B^9}{3}\equiv P\quad(\text{through }12e).
$$

Put $D=B^3+U$ before expanding. The term $U^3/3$ lies beyond $12e$. Thus $E$ has order $9e$, and writing $Z=E-B^9$ gives

$$
Z\equiv C^3-B^6U+L-B^3U^2\quad(\text{through }12e).
$$

For the next calculation use an integral lift of $Z$ matching this expression through that degree. Through $30e$ the fifth normalized difference says

$$
F-D^3+\frac{E^3-C^9}{3}+\frac{D^9-B^{27}}9\equiv \frac{P^3}3.
$$

The remaining divided powers have order above $30e$. Expand the last fraction on the left to get $B^{24}U+4B^{21}U^2$ through the cutoff. On the right we get $B^{27}/3+B^{18}L$. Substitute $E=B^9+Z$. The fractions $B^{27}/3$ cancel. The term $B^{18}Z$ cancels the $L$ and linear $U$ contributions, and the remaining multiple of $3B^{21}U^2$ drops out. This leaves

$$
F-D^3\equiv-B^{18}C^3-B^9Z^2-\frac{Z^3-C^9}{3}.
$$

In the square one can replace $Z$ by $C^3-B^6U$ since $o(Z)>9e$ and the error has order at least $12e$. Expanding the last divided cube with the same lifts leaves only $-B^6UC^6$ inside the fraction through $30e$. We obtain the stronger polynomial comparison

$$
\boxed{F-D^3\equiv-B^{18}C^3-B^9(C^3-B^6U)^2+B^6UC^6
\pmod{X^{30e+1}}.}
$$

For $3e<c<4e$ the first term starts at $18e+3c<30e$. The square term has order at least $9e+2\min(3c,21e/2)$, strictly larger. The last term starts at $21e/2+6c$, also strictly larger. Since $B_e^{18}=1$, the first coefficient is $-C_c$.

## The remainder splits at 7e/2

After removing the candidate polynomial, set $R=F-D^3+B^{18}C^3$. The square now decides the order through $30e$. Let $u=[X^{27m}]U$.

| Condition | $o(R)$ | Count |
|---|---|---:|
| $2c<7e$ | $9e+6c$ | 737 |
| $2c>7e$ | $30e$ | 121 |
| $2c=7e$ and $C_c\ne u$ | $30e$ | 56 |
| $2c=7e$ and $C_c=u$ | $>30e$ | 126 |

When $2c=7e$, both $C^3$ and $B^6U$ begin at $21e/2$. Their initial coefficients are $C_c$ and $u$. Equal signs erase the square contribution through $30e$. In all three finite predictions in the table the first coefficient of $R$ is $-B_e$.

## Why the seventh coordinate is different

In $Q_6(w)$ the correction $(F^3-D^9)/3$ starts past $45e$ by the sixth result, using $o(D^3)=9e$ and $o(F-D^3)>27e$. The other divided powers start at or above $81e$. Therefore

$$
\boxed{G-E^3\equiv x^{243}\pmod{X^{243m+1}}.}
$$

The coefficient is $x_m^{243}=x_m$. The fourth discrepancy $U$ begins at $27m$ with coefficient $x_m$ under the stated sign comparison. Thus the two discoveries can also be read together.

$$
G-E^3\equiv (D-B^3)^9\pmod{X^{243m+1}}.
$$

For 1022, the fourth discrepancy starts at degree 54 with coefficient $-1$. Its ninth power starts at $9\cdot54=486$ with the same sign. This only identifies the initial term.

The exponent comes from the first surviving scalar term of $\psi_7$. The dependence on $c$ in the sixth coordinate comes from a mixed term of a divided cube.

## Reproduction

From the repository root, use Python 3.10+ with assertions enabled. The small checks use only the standard library. The full run uses the optional [GMP accelerator](fast_suffix.cpp), a C++17 compiler with 128-bit integer support and GMP development headers.

~~~sh
python3 exploration/scalar_windows.py
python3 exploration/six_seven.py --limit 4
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt-fast-suffix
python3 exploration/six_seven.py --fast /tmp/witt-fast-suffix --jobs 8 --csv /tmp/six_seven.csv
cmp /tmp/six_seven.csv exploration/six_seven.csv
~~~

Two full runs reproduced the same CSV byte for byte. The stronger polynomial check passed on all 1,040 words. The run combines the [960 original words and 80 previously capped descents](fifth-coordinate.md#what-was-tested), using the same selection code. It reconstructs nine prefix coordinates through $243m$ and seven descendant coordinates through $42e$. It checks the full polynomial comparison through $30e$ and the seventh discrepancy through $243m$. The accelerator first compares 18 small cases to the Python implementation. The [CSV](six_seven.csv) preserves words as digit strings. Import that column as text. Signs refer to the first surviving coefficients. The remainder column records $o(R)$ and prefix6 and prefix7 record $o(s_i-s_{i-2}^3)$ at the indicated indices. A blank order means no survivor through its cutoff. These bounds and the sample selection do not certify every reachable descending word.
