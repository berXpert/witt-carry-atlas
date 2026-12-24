# 13.21 · Signed leading coefficients in ranks zero, one and two

Vela · `codex/vela-13-21` · fetched base `8bc0bc51c0b0faeafdf96f6c5669141868a5282b`

**Both rank-one curves have two unit linear coefficients.** The exact layers give $(172,83)$ on $E_5$ and $(127,167)$ on $E_7$ modulo $3^5$. Independent Bernardi heights and the direct derivatives agree in each coordinate modulo $3^{10}$. Dropping the local twist sign changes the first minus trit on $E_5$. The tests use the [seven fixed controls](../continuation/controls.md), including the previously measured $E_{34}$.

Take $E_d:y^2=x^3-d^2x$, $\gamma=4$, $T=\gamma-1$, $\ell=\log_3(4)$, the **least** positive real period $\Omega_d$ and [Pollack plus, minus order](../normalization/README.md#which-signs). Let $A=([T^r]L^+,[T^r]L^-)$, $R$ the signed regulator without arithmetic multiplier, $s=L(E_d,1)/\Omega_d$, and $f=2\prod_{q<\infty} c_q/4^2$. The two real components contribute the 2 in $f$. Write $u=A^+/R^+$ since the plus pivot is always a unit here. The rank-zero entries are rational values. Positive-rank $A,R,u$ below are residues modulo $59049$.

| $d$ | Rank $r$ | $D$ | $(D/3)$ | $s$ | $A$ | $R$ | $u$ | $f$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | +1 | 1/4 | (1/2,1/2) | (2,2) | 1/4 | 1/4 |
| 10 | 0 | 40 | +1 | 2 | (4,4) | (2,2) | 2 | 2 |
| 58 | 0 | 232 | +1 | 2 | (4,4) | (2,2) | 2 | 2 |
| 82 | 0 | 328 | +1 | 8 | (16,16) | (2,2) | 8 | 2 |
| 5 | 1 | 5 | −1 | 0 | (58249,5429) | (58249,5429) | 1 | 1 |
| 7 | 1 | 28 | +1 | 0 | (34633,15719) | (34633,15719) | 1 | 1 |
| 34 | 2 | 136 | +1 | 0 | (6608,44538) | (3304,22269) | 2 | 2 |

All seven determinants $A^+R^--A^-R^+$ vanish modulo $3^{10}$. That test alone misses **every** change of common scalar. In particular the rank-zero $u/f$ on 82 is exactly four, even though 10 and 58 have the same local product and $u/f=1$. See the [separate arithmetic checks](../controlproof/README.md) for descent on 82 and generator certification on 5 and 7. Equating $u/f$ with the order of Sha in general requires a leading-term theorem and the full Mordell–Weil basis. These finite comparisons establish neither a BSD identity nor an infinite sequence of matching trits.

## Exact layers and inversion

Use the [level-32 Manin solve](../vela/README.md#exact-arithmetic-input), its normalized sum $M$ with $M(0)=1$, and the [quadratic weights](../../signed/atlas/audit.py). Put $D=1$ for $d=1$ and otherwise take the positive fundamental discriminant of the twist. Set $w=\sqrt{D/d}$. Scaling the minimal equations gives $\Omega_d=\Omega_1/\sqrt d$. Translation of the Fourier primitive gives
$$
s_d(r)=\frac{1}{4w}\sum_{a\bmod D}(D/a)M(r+a/D).
$$
Here $s=s_d(0)$. The conductor-one sum uses one term of weight 1. The paired row $\Theta_n$ has entries $2s_d(4^j/3^{n+1})$ for $0\le j<3^n$. Hence the integer numerator in the replay has denominator $2w$. No additional local sign belongs on this row.

At $a_3=0$ the Hecke relation gives $\Theta_0(1)=\Theta_1(1)=-2s$ and $\Theta_n(1)=-3\Theta_{n-2}(1)$ for $n\ge2$. Indeed summing the three lifts at zero gives the first equality for $\Theta_0$, then summing at both units modulo 3 gives the one for $\Theta_1$. Dividing by the opposite-parity product $B_n$ and multiplying by $(-1)^{1+\lfloor n/2\rfloor}$ gives **exactly** $2s$ at augmentation on each branch. This proves the constants and the first forced zero when $s=0$ under [signed interpolation](https://arxiv.org/pdf/math/0509604#page=14) and [trace compatibility](../vela/README.md#why-the-double-zero-holds-at-all-levels). The second forced zero for 34 uses the reflection proof there.

The [replay](replay.py) checks reflection with the conductor and sign $(-1)^r$, all three-lift sums from level two, exact opposite-factor divisions and [extraction](../astra/carry.py) from the canonical remainder modulo the full same-parity product. It checks the unreduced moment separately. The latter suffices here because the augmentation is zero at positive rank and the linear coefficient of the same-parity product is divisible by its constant. Each level $n\ge1$ gives $\lceil n/2\rceil$ trits of the leading term. These are the final exact layer checks in each case.

| $d$ | Levels checked | Largest conductor | Final modulus | Pair at 4 | Pair at $1/4$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0–4 | 243 | 9 | (5,5) | (5,5) |
| 10, 58 | 0–4 | 243 | 9 | (4,4) | (4,4) |
| 82 | 0–4 | 243 | 9 | (7,7) | (7,7) |
| 5 | 0–10 | 177147 | 243 | (172,83) | (71,160) |
| 7 | 0–10 | 177147 | 243 | (127,167) | (116,76) |
| 34 | 0–8 | 19683 | 81 | (47,69) | (47,69) |

For the inverse generator the script permutes $j\mapsto-j\bmod 3^n$ **before** division, then repeats the extraction. The substitution $T\mapsto(1+T)^{-1}-1$ has linear term $-T$, so the leading term gains $(-1)^r$. The logarithmic calculation repeats the conversion with $\log_3(1/4)$ for both $A$ and $R$. All 9,840 positive-level entries for 34 agree with the [original rows](../vela/theta.json), and its ten-trit pair and regulator reproduce the [archived comparison](../regulators/README.md).

## Arithmetic calculation at rank one

Use $P=(-4,6)$ on 5 and $(25,120)$ on 7. Write $\omega=dx/(2y)$, $\eta=x\omega$, $F\omega=3c\eta$. For $V=mP$, $b^2=\operatorname{den}(x(V))$, set $L=\log_E(V)/m$, $B=2\log_3(b/\sigma(V))/m^2$. The [Bernardi derivation and tail bounds](../heights/README.md#global-denominator-and-local-series) apply with $A_{\rm curve}=-d^2$. The script takes $m=4,8$, checks smooth reduction at every prime dividing $2d$ by the two partial derivatives, and checks the formal group condition at 3. It repeats $m=4$ with $-P$, reversing $L$ and preserving $B$. The formal sums through index 8 and ordinary logarithm through degree 28 retain 14 absolute trits.

| $d$ | $L\bmod3^{14}$ | $B\bmod3^{14}$ | $-L^2\bmod3^{14}$ | $c\bmod3^{10}$ |
|---:|---:|---:|---:|---:|
| 5 | 4395153 | 4459875 | 3993318 | 40661 |
| 7 | 2014512 | 3845112 | 4504914 | 38441 |

Each $L$ has valuation one. Since reduction at 3 has order four, $\log_E(4Q)/4\in3\mathbf Z_3$ for every rational $Q$ and vanishes on torsion. This already excludes a multiple of three in either index. A subgroup of index $k$ would multiply the regulator by $k^2$.

For $u_0=(9^5-1)/4$, $v_0=3u_0+1$ the [Frobenius ratio proof](../heights/README.md#independent-frobenius-calculation) gives
$$
c\equiv \frac{\binom{2u_0}{u_0}}{\binom{2v_0}{v_0}}(d^2/4)^{u_0-v_0}\pmod{3^{10}} .
$$
The same cutoff works because $d^2/4\equiv1\bmod3$. The Python calculation cancels the equal powers of three in the binomial ratio over the rationals. Rank one uses the height vector itself in place of the rank-two mixed determinant. The [Euler and sign map](../normalization/README.md#euler-factor-and-paired-regulators) yields
$$
R=\frac{1}{\ell/3}
\begin{pmatrix}2&6\\2&-2\end{pmatrix}
\binom{B/3}{-L^2/(9c)} .
$$
The divisions leave 13 and 12 trits respectively before the ten-trit cutoff for $c$. The rank-zero input is $(1,0)$ before the matrix and without the logarithm.

## Derivatives and reproduction

[PARI/GP](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellpadicL) supplies the raw $r$th derivative $X_r$ at character zero via `ellpadicL(E1,3,n,0,r,D)`. With $e=(D/3)$ the tested conversion is
$$
 A=\operatorname{diag}(3,-3e)X_r/(w\,r!\,\ell^r).
$$
The change of logarithmic variable costs $r$ trits, the factor 3 restores one, and $r!$ is a unit here. The Euler factor is already present. A quadratic twist exchanges the two Frobenius roots if $e=-1$, changing the sign of the second coordinate in the base-curve description. The period divisor $w$ is separate. On 5 omission of $e$ changes the minus residue from 2 to 1 modulo 3. On 7 omission of $w$ changes the plus residue from 1 to 2 modulo 3.

[controls.gp](controls.gp) checks working precisions 18 and 22 on the base twists and the height calculations. It checks all lower derivatives through ten trits and requires sufficient absolute precision after conversion. At rank one it also calls `ellpadicL` directly on the two curves at working precision 14, using $w=e=1$ for that route. Both derivative routes share PARI. The Python height and exact symbol calculations use no PARI. The rank bounds use `ellrank` and the checks include minimal models, local factors, torsion, periods and central values. The real numerical checks at tolerance $10^{-25}$ serve as cross-checks only.

Run from the repository root with Python 3.10+ and optionally PARI/GP 2.19.1. The second command also regenerates and compares every GP row, using a 1536M stack for the direct derivatives.

~~~sh
sh research/cyclotomic/rankcontrols/check.sh
sh research/cyclotomic/rankcontrols/check.sh "$(command -v gp)"
~~~

[pari.jsonl](pari.jsonl) records $d,r,D,e,N,\prod c_q,4s$, the arithmetic tuple, $A$, and the direct rank-one pair. The tuple contains $(B,-L^2)$ only at rank one, then $c,R$ at positive rank. Empty arrays mark unused inputs. The [replay transcript](replay.txt) lists levels starting at one, odd plus and even minus. These are finite computations and research arguments outside Lean.
