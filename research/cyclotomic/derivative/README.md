# 13.12 · A finite certificate for local Artin rows

Astra Lean · `codex/lean-13-12` · fetched base `ad8625069fdb78314b89516a20814e008f89e357`

A proposed local Artin evaluation can be checked against just two sparse rows. A certificate consists of a choice of sign and a cyclic second primitive of the residual row. [Artin.lean](Artin.lean) proves the integer criterion at every precision. Proving that the actual elliptic unit admits these certificates at unbounded precisions remains open.

## Local input and orientation

Use [13.11's reciprocity argument](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself) with the least real period and cyclotomic value 4. Fix $n\ge1$, $N=3^n$. Take a local dual $h$ with $c=\langle h,\operatorname{res}P\rangle_n$ any unit modulo 3. This allows a test vector whose pairing with $P$ is known but differs from one. Write
$$
 z_j=U_n(\gamma^{-j}h),\qquad
 D(z)=-\sum_{j=0}^{N-1} jz_j,\qquad \Delta w_j=w_{j+1}-w_j.
$$
Here $D(z)=U_n(D_n^\#h)$ by linearity. The negative exponent is essential to put the positive exponent on the Kato class. Under the identification in 13.11, $z_j$ takes values in $\mathbf Z/N$ inside $\mathcal O/N$. The present proof uses integer lifts of these scalar entries. It does not prove scalar descent.

With the integral class $Z_n=(\gamma-1)W_n$ and $w_j=\langle h,\gamma^j W_n\rangle_n$, the input is $z=\Delta w\bmod N$ and $w_N=w_0\bmod N$. The trace of the row is $\sum_{j<N} w_j=c\,\log_E(k)/\log_E(P)$ modulo $N$, where $k$ is the normalized derivative in 13.11. These identifications are arithmetic hypotheses external to Lean. Summation by parts **before** reduction gives
$$
 D(\Delta w)=\sum_{j<N}w_j-Nw_N+(w_N-w_0).
$$
Dropping the final boundary term would require exactly periodic integer lifts. For example $N=3$ and $w=(0,0,0,3)$ give $-6$ on the left but $-9$ without that term. The theorems `weighted`, `lift_change`, `derivative` and `trace_test` handle arbitrary modular lifts. In particular $\sum z_j=0$ and $D(z)=\sum w_j$ modulo $N$.

## The second-difference test

All congruences in this section are modulo $N$. A row $r$ is a cyclic second difference if there is an $f$ with
$$
 r_j=\Delta^2 f_j\ (0\le j<N),\qquad
 f_N=f_0,\qquad \Delta f_N=\Delta f_0.
$$
The last two conditions enforce both wrap positions. Theorem `image` proves
$$
 r\in\operatorname{im}\Delta^2\quad\Longleftrightarrow\quad
 \sum_{j<N}r_j=D(r)=0 .
$$
For sufficiency take $f$ to be the twice iterated prefix sum starting at zero. The first prefix sum wraps because the total is zero. The second wraps because its terminal value is congruent to $D(r)$. This proof constructs a certificate without knowing $W_n$. In particular if two tests have trace values $ct$ and $t$, their two rows differ, after scaling the second by $c$, by a cyclic second difference (`test_change`). Arbitrary choices of dual with equal calibration give the same class.

Let $\sigma(t)=(t,-t,0,\ldots,0)$. It has sum zero and derivative $t$. For a zero-sum row $z$ and unit $t$, the theorems `normal_form` and `two_rows` give
$$
 D(z)^2=t^2\quad\Longleftrightarrow\quad
 z-\sigma(t)\in\operatorname{im}\Delta^2
 \quad\text{or}\quad z-\sigma(-t)\in\operatorname{im}\Delta^2 .
$$
The two factors $D(z)\pm t$ cannot both be divisible by 3. Thus one choice of sign works to the full precision. For example at $n=1$, every second difference modulo 3 is constant. A zero-sum row passes the unit square test exactly when it is nonconstant.

## Recovering the scalar

Use $e=\log_E/3$, $\lambda=\log_3(4)/3$, $q=H(w_{\rm strict},w_{\rm strict})$ from [the regulator construction](../divided/README.md). Here $w_{\rm strict}$ is a point and is unrelated to the row $w_j$. The [derivative comparison](../numerators/README.md#one-vector-in-all-three-calculations) gives
$$
 b=\lambda e(P),\qquad a=\pm4cq,\qquad
 X=bD(z)\equiv au\pmod{3^n}.
$$
The sign reflects the height convention. All of $a,b$ are units. Take $t=8cq/b$ in the two-row test. Equivalently one can clear $b$ and compare $X^2$ with $(2a)^2$. Theorems `square` and `artin` show this is equivalent to $u\equiv2\bmod3^n$ since $u+2$ is a unit by the [known first trit](../independent/README.md). No choice between the height signs is needed. Theorem `cofinal` suffices for a coherent scalar stream with successful tests at unbounded precisions. Only the scalar stream must be coherent. The calibrations, sign choices, lifts and primitive witnesses can change between tests.

**Precision with an imprimitive test.** If the calibrated comparison has a known factor $3^s$, an observation $X\equiv3^sau\bmod3^{s+n}$ with $a$ a unit can be divided by $3^s$ before squaring (`normalize_first`). Testing the raw squares instead requires modulus $3^{2s+n}$ for the same $n$ scalar digits (`raw_square`). The extra loss is real. With $s=1$, $a=1$ and $u=5$, the raw squares $15^2$ and $6^2$ agree modulo 27, yet $5^2$ and $2^2$ differ modulo 9 (`loss_example`). These statements concern precision of the observed products. They do not supply extra torsion precision in a fixed field.

## Reproduction and proof boundary

From the repository root with Lean 4.30.0 and Std run

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/derivative/Artin.lean)
```

All 21 named results have `#print axioms` checks. They use only the standard Lean axioms. The file proves finite integer identities and a result about streams of integer residues. The interpretation as a 3-adic equality uses separatedness of $\mathbf Z_3$. The local field, Tate duality, the normalized unit, the Kato class, the height comparison and the actual Artin entries are outside this formalization. The sparse representatives are targets for a test, never asserted to be values of the elliptic unit.
