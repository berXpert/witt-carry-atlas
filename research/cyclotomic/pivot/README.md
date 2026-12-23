# 13.13 · Lifting the Artin power test one digit at a time

Vela integration · `codex/vela-13-13` · fetched base `a46de1d14c06f2a34e76f01c23368da5818e2d89`

For $E_{34}:y^2=x^3-1156x$ the next local exponent is determined by one ternary coordinate. The [direct computation](replay.txt) gives $j_4=14\bmod81$. Its normalized square is $43\bmod81$, agreeing with the [independent rational height](comparison.txt). **The identity $u=2$ remains open.** We prove a rule for the next actual digit under the projection of 13.12. Its agreement with the predicted digit at every level needs an additional arithmetic argument.

| $N$ | $j_n$ | $(-1)^{n-1} j_n\bmod N$ | $(j_n+j_{n-1})/(N/3)\bmod3$ | $(j_n/1360)^2\bmod N$ |
|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | — | 1 |
| 9 | 5 | 4 | 2 | 7 |
| 27 | 13 | 13 | 2 | 16 |
| 81 | 14 | 67 | 1 | 43 |

In particular a constant carry of 2 would give $-13+2\cdot27=41$. That exponent fails.

## The induction

Write $N=3^n$ with $n\ge1$ and use primes for the child. Take $[-3]T'=T$, $K=\mathbf Q_3(s(T))$ and $e=8N^2$. Use the [13.12 projection](../local/README.md#from-the-artin-functional-to-a-power-test), with $U$ the two-coset Robert product and $M$ the Miller quotient at the rational point. Start from $UM^j=y^N$ in $K$. Three calculations contribute to the lift.

[Distribution](../distribution/README.md) groups the nine translates using [Rubin, Theorem 7.6](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=30) and the [fixed twelfth root](../artin/README.md#the-unit). With centered weights and compatible point functions it gives $U'=U R^N$, $M'=M^{-1} F^N$. The factor $R$ records the three cyclotomic blocks of the fiber. The divisor of the point function accounts for the sign. Thus
$$
 U'(M')^{-j+Nd}=(y R F^{-j}(M')^d)^N .
$$

[Witt coordinates](../witt/README.md) give a top row $\ell_n$ on principal units modulo cubes at depth $3e/2-1$. The Miller class is supported just on that row, with coefficient $(-1)^n$. The argument proves this for every $n$ by explicit cube removals. Existence of the child exponent from the projection forces $y R F^{-j}$ modulo cubes onto the line of $M'$. Hence the unique lift is
$$
 \boxed{j'=-j+Nd\bmod 3N,\qquad
 d=(-1)^n\left(\sum_m\kappa_n(m)w_m(y)+\ell_{n+1}(R)-j\ell_{n+1}(F)\right)\bmod3.}
$$
Here $\kappa_n$ is the [divisor sum](../witt/README.md#which-lower-rows-feed-the-next-pivot). The sum is over $1\le m<3e/2$ prime to 3. The Witt note denotes $R,F$ by $C,H$, respectively. Dropping $R$ makes all three candidates fail for each of the first two lifts. Even the transfer of $y$ alone uses more than the previous top row.

[Lean](../lifting/README.md) verifies the three-block derivative arithmetic and a conditional induction through all levels. For integer rows $z$ and $y_{\rm row}$, a fiber sum $z_i+Nr_i$ contributes a correction $D_N(r)$ to the derivative carry. Exact fiber sums and fixed augmentation still allow any sequence of derivative carries in abstract rows. Lean takes the projection and calibration as external inputs.

### A single coordinate in the lower field

Combine the [cyclic descent](../distribution/README.md#a-norm-formula-in-the-lower-field) with the pivot. For its cubic extension $H/K$ and Hilbert 90 solution $A$ put
$$
 Z=\frac{y F^{-j}}{\mathrm N_{H/K}A}\in K^\times,\qquad
 Z_*=(Z/\alpha Z)^2,\qquad \alpha=[-1].
$$
Then
$$
 \boxed{d=(-1)^n\ell_n(Z_*)\pmod3.}
$$
Indeed the descent gives $[Z(M')^d]=1$ in $K^\times/K^{\times3}$ for the successful digit. As $M'=M^{-1}F^N$ with $F\in K$ and $3\mid N$, this says $[Z]=[M]^d$. To apply the principal-unit coordinate without making any valuation choice for $A$, observe that $\alpha s=-s$, so $Z/\alpha Z$ has residue $\pm1$. Also $M\alpha M$ is an $N$th power. Consequently $Z_*$ is principal with class $[Z]^4=[Z]$. The pivot proves the formula. Changing $A$ by an element of $K^\times$ changes its norm by a cube.

This last formula uses the lower field for the final coordinate. Computing the norm still requires the distribution data from the child. The finite tests use the upper field and do not assume a computed Hilbert 90 solution.

## Exact target

Write $e_P=\log_E(P)/3$, $\lambda=\log_3(4)/3$, and $q$ for the [strict height](../divided/README.md). For the chosen orientation set $b_n$ to the least nonnegative residue of $(-1)^n1360\cdot8q/(\lambda e_P)$ modulo $3^n$. The base $b_1=1$ passes. Assuming $j=b_n$, the precise missing assertion is
$$
 \ell_n(Z_*)=(-1)^n\frac{b_{n+1}+b_n}{3^n}\quad\bmod3.
$$
The congruence at every successful parent implies $j_n=b_n$ by induction. Conversely the [square criterion](../local/README.md#what-would-finish-the-proof) and the initial sign force these choices if $u=2$ under the stated height and reciprocity comparisons. The missing statement concerns the **fixed** normalized Robert function. Raising the family to $1+N$ preserves distribution and every successful exponent through $N$ but changes $d$ to $d-j\bmod3$. It changes the normalization. Neither this example nor the unrestricted Lean towers disprove the target.

## Direct calculation through 81

[pivot.py](pivot.py) starts each torsion field from scratch. It reuses the [curve, unit and field code](../local/local.py) with the orbit coefficients lifted to 243 and the square-root precision set by the series cutoff. The earlier projection and digit stripping are replaced by the following algorithms. No earlier exponent, predicted digit or height enters this script.

**Projection.** In $(\mathbf Z[i]/3N)^\times$ take $\delta=-11(1+i)$, $\tau=-44+3i$ and $\gamma=-2$. The code verifies all $8N^2$ distinct scalar residues, their norms and the short chains for $\tau^{3^l},\gamma^{3^l}$ for $n\le4$. In particular $\delta^2=-i$ and $\bar\tau=\tau^{-1}$. Arithmetic below is in the quotient by $N$th powers. With $h$ the normalized series and $x(s)=h([\delta]s)\overline{h([\delta]s)}$, the real inverse-weight product for the eight $\delta$ powers is
$$
 v(s)=\frac{h(s)}{h(-s)}\left(\frac{x(s)}{x(-s)}\right)^{11}.
$$
Its imaginary inverse-weight product is $v(-is)$ by reindexing the scalars. For $w=\tau^{3^l}$, $w^{-1}=a+bi$, replace $v$ by
$$
 v\cdot\mathrm{Norm}_c(v([w]s))^a\cdot\mathrm{Norm}_c(v(-i[w]s))^{-b}.
$$
The two conjugate factors add the two balanced choices $\pm3^l$ to the current block, preserving the same real and imaginary relation. Here $c$ fixes $s$ and conjugates $i$. In particular the conjugate of the second substitution uses $+i$.

For the cyclic direction put $L_k v=v([\gamma^k]s)^{\gamma^{-k}}$, $A_m=\prod_{k<m}L_k v$, $D_m=\prod_{k<m}(L_k v)^{-k}$. Begin with $A_1=v,D_1=1$. Splitting into thirds gives
$$
 A_{3m}=\prod_{r=0}^2 L_{rm}A_m,\qquad
 D_{3m}=\prod_{r=0}^2 (L_{rm}D_m)(L_{rm}A_m)^{-rm}.
$$
The final $U$ is $D_N^2$ since the product is real. Composition uses the four residue classes of degrees modulo 4. Both the Eisenstein polynomial $f$ and the fourth power of each substitution are polynomials in $s^4$. The code checks this before composition. All exponent reductions here preserve the power class. They need not preserve the particular root $y$ used in the descent.

**Block cube extraction.** In the field of degree $e$ use coefficients modulo $3^{n+1}$ and series cutoff $(n+1)e$. To solve $x^3=w$ begin with $x=1$. If $v_s(w-x^3)\ge3m$ and $v_s(h)\ge m$, then
$$
 (x+h)^3-x^3\equiv h^3\pmod{s^{e+m}}.
$$
Below this bound the mixed terms in $h^3$ also disappear. Recover all corrections at $m\le j<\lceil(e+m)/3\rceil$ from depths $3j$ at once, stopping the first block at $e/3$. Above depth $e$ use $s^e=3Q$ to read the shifted digits of the residual $r$ as $(r/3)Q^{-1}\bmod(3,s^e)$. Recompute the residual after each block to detect skipped depths. At $m=e/2$ the leading correction changes sign. Beyond this tie Newton correction $r/(3x^2)$ strictly increases the residual depth. Each extraction loses one coefficient trit. On the last extraction it suffices to clear the tie, since the deeper units are cubes. The code raises every successful approximate root back to the required power and verifies depth strictly above the cutoff.

Within **one fixed field**, suppose $j$ works modulo $3^{k-1}$. After $k-1$ cube roots read the final obstruction of $UM^j$ as $a$ and that of $M^{3^{k-1}}$ as $b=(-1)^n$. The script rejects any earlier obstruction. The new digit is $-a/b\bmod3$ with no sign change inside the field. At the final step it checks all three candidates independently. For $N=81$ the field degree is 52488, working depth 262440 and cutoff 236196. The candidates $14,41,68$ give residues $0,1,2$ at the final cube test. This within-field digit 0 at base 14 corresponds to the **between-field** digit 1 at base $-13$.

[compare.py](compare.py) subsequently compares the first three calculations with the exhaustive 13.12 replay, reconstructs the signed prediction from the rational points and computes the between-field carries. This extends the direct local evidence by one trit. The [54-trit analytic comparison](../numerators/README.md) is a separate calculation.

## Reproduce

From the repository root use PARI/GP 2.19.1, Python 3.10+ with `python-flint==0.9.0` and the pinned Lean toolchain. Set `FLINT_PYTHON` to the interpreter with python-flint if needed.

```sh
python3 -B research/cyclotomic/pivot/pivot.py "$(command -v gp)" 4
sh research/cyclotomic/pivot/check.sh "$(command -v gp)"
```

The second command runs the distribution, Witt and direct calculations in parallel, checks their saved transcripts, compares the signed height and checks 18 Lean results. The field proofs and computations are outside Lean.
