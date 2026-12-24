# 14 · Signed vanishing, rank and the Tate–Shafarevich group

[Contents](README.md) · [Chapter 13](chapter-13.md) · [Claims and sources](evidence.md)

## 14A. Equal valuations, different delays

Write $F^\pm=\sum_j a_j^\pm T^j$ in the conventions of Chapter 13. Define
$$
 \lambda_*^\pm=\min\{j:a_j^\pm\not\equiv0\bmod3\},
 \qquad \min\varnothing=+\infty.
$$
This definition tests the original integral series. Dividing out a positive power of three first would answer a different question. A rank-two series may have a nonzero quadratic term over $\mathbf Q_3$ and its first unit much later.

**Counterexample 14A (C14.2–5).** The following three twists have identical ordered quadratic valuations. Their first plus units occur at three successive even degrees. The final column measures a determinant defined in 14B.

| $d$ | $(v_3(a_2^+),v_3(a_2^-))$ | $(\lambda_*^+,\lambda_*^-)$ | $v_3([W^2]Q)$ |
|---:|---:|---:|---:|
| 299 | (1,0) | (4,2) | 0 |
| 154 | (1,0) | (6,2) | 1 |
| 257 | (1,0) | (8,2) | 2 |

Even fixing $a_2^+\equiv3\bmod27$ permits degrees $4,6,8$ on $674,793,257$. On $323,674,866$ both signs are delayed. These examples motivate using the full row.

**How to locate the first unit.** Under [signed reflection](../signed/reflection/README.md), rotating each row to its center makes the first and last thirds reversals of one another. Let $X_n$ be the rotated signed quotient, $L=3^{n+1}$, $U$ the last block at layer $n+2$ and $U^*=Y^{L-1}U(Y^{-1})$. The trace fixes the middle block. Substitution gives the [two-level recurrence](../signed/recursive/README.md)
$$
 X_{n+2}=Y^L X_n+\epsilon_{n+2}TD_n
 \big(U-U^*+(Y^L-1)U\big).
$$
Rotation is a unit and $TD_n$ reduces to $T^{3^n-\deg B_n}$. Thus a nonzero reduced quotient identifies the first unit within this range. A zero quotient gives only a lower bound. Each step uses new entries of $U$. The [eight-entry Lean test](../signed/balanced/README.md) covers the specified level-three hypotheses through degree ten. The general row recurrence is a research argument.

## 14B. Removing the forced cubic

For conductor $N$, take $4^h=\pm N^{-1}$ with the sign chosen in $1+3\mathbf Z_3$. Write $H_+=h+3/4$ and $H_-=h+1/4$. Reflection with a double zero gives $a_3^\pm=(H_\pm/2-1)a_2^\pm$. Even when the quadratic determinant vanishes, the two different multipliers can leave a cubic. We therefore compare the centered series in the coordinate $W$.
$$
 W=Y+Y^{-1}-2=T^2/Y,\qquad C^\pm(W)=Y^{-H_\pm/2}F^\pm(T).
$$
With $A=(a,b)=(a_2^+,a_2^-)$ put $Q=[C,A]$ and $D_R=[C,R]$. The coefficient $[W]Q=[A,A]$ vanishes identically. The assertion $[W]D_R=0$ uses the arithmetic comparison. If $A=uR$ then $Q=uD_R$.

**Criterion 14B (C14.14–15, C14.30).** With $(x,y)=(a_4^+,a_4^-)$, subtracting the two binomial corrections in the centered series gives
$$
 [W^2]Q=(xb-ya)+(5-2h)ab/16.
$$
Unequal valuations select the smaller one. At a tie, divide both terms by the common power of three and add their unit parts until the first nonzero trit. The [conductor calculation](../signed/criterion/README.md) gives valuations three and two on $386$ and $731$ even though both degree pairs are $(6,2)$. On $265$ and $1003$ the two terms cancel for four extra trits. A [character trace](../signed/fourtrits/README.md) accounts for those digits. A zero of this determinant expresses dependence of two vectors. A common zero of both signed series imposes two equations.

## 14C. Common zeros and rank

Let $L_n/\mathbf Q$ be the layer of degree $3^n$ in the cyclotomic $\mathbf Z_3$-extension. The two original rank-two samples have **74** twists, a subset of the 94 arithmetic comparisons. Explicit points give lower bounds. The cited CM signed main theorem, interpolation and control supply upper bounds in the [tower arguments](../signed/cubictower/README.md).

| Twists within the 74 | Count | Rank on every positive layer | Signed gcd up to a unit |
|---|---:|---:|---|
| Remaining twists | 69 | 2 | $T^2$ |
| $299,731,1073,1178$ | 4 | 4 | $T^2$ |
| $323$ | 1 | 6 | $T^2\phi_1$ |

The middle row shows why the gcd alone misses a cubic rank gain. On [323](../signed/cubic/README.md) the individual ideals have generators $T^2\phi_1^2$ and $T^2\phi_1$. Two further rank-six towers, [119323 and 424099](../signed/tower424099/README.md), lie outside the 74. Among the rank-three additions, [2774 and 4199](../cyclotomic/atlasextension/README.md) reach five. At this snapshot the cubic rank on 4895 is three or five.

**Finite threshold for the CM family (C14.37).** Write $d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(E/L_n)$ for the ordinary Selmer group and $b_n=\deg B_n=(3^n-2+(-1)^n)/4$. Under the [CM and finite Fitting inputs](../signed/unbounded/README.md), for rational rank two, $n\ge1$ and $0\le j\le3^n+1-2b_n$,
$$
 \lambda_*^{s(n)}\ge j\quad\Longleftrightarrow\quad d_n\ge b_n+j .
$$
For instance $b_5=60$ and the cutoff is 124. A plus degree of exactly 30 requires $d_5=90$, by applying the test at 30 and 31. The non-CM examples below require a separate argument.

## 14D. Two curves with the same signed degrees

Use the [Hesse pencil](../signed/degree30/README.md)
$$
 H_{a,b,d}:\quad y^2=x^3-d^2(b^4+18a^2b^2-27a^4)x+4d^3ab(b^4+27a^4).
$$
Here $a,b$ are pencil parameters. Take $(a,b)=(3,23)$ and $d=91,97$. The common flexes identify the residual representations with those of the corresponding CM twists. Under the absolute modular-symbol transfer hypotheses, the two new split primes $37,1297$ contribute $3,27$ to both degrees. Thus both curves have $(30,30)$.

**Tower comparison (C14.45–50).** The [early obstruction computations](../signed/earlylayers/README.md) give the first three dimensions. [Selmer transport](../signed/selmertransport/README.md) gives blocks of lengths $b_n,3,27$ from layer four. The [independent rank argument](../signed/rank97/README.md) gives rank two throughout. Since there is no $3$-torsion over these layers, the Kummer exact sequence subtracts two from each ordinary dimension to give the dimension of $\mathrm{Sha}[3]$.

| Layer $n$ | Selmer 91 | Selmer 97 | $\mathrm{Sha}[3]$ 91 | $\mathrm{Sha}[3]$ 97 |
|---:|---:|---:|---:|---:|
| 1 | 2 | 4 | 0 | 2 |
| 2 | 6 | 6 | 4 | 4 |
| 3 | 12 | 12 | 10 | 10 |
| 4 | 50 | 50 | 48 | 48 |
| 5 | 90 | 90 | 88 | 88 |
| $n\ge4$ | $b_n+30$ | $b_n+30$ | $b_n+28$ | $b_n+28$ |

Thus fixing both signed degrees and the entire rank sequence still leaves room for different cubic $3$-torsion dimensions in Sha. Independent character nonvanishing and Kato's theorem give finiteness of the $3$-primary part at each finite layer under the [stated inputs](../signed/rank97/README.md#independent-rank-test-and-finiteness-of-3-primary-sha). The table measures the subgroup killed by three. At the cubic layer [Theorem B](README.md#4-cubic-specialization) goes further. With its period input the full $3$-primary parts are zero on 91 and $(\mathbf Z/3)^2$ on 97. The higher-layer exponents remain separate.

## 14E. How long can both signs vanish?

[Kim's construction](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=8) already allows simultaneous growth of signed Selmer invariants at 3 in this pencil with rank unrestricted. We distinguish exact analytic degrees in that comparison family from the fixed-rank existence argument in [Zywina's family](specialization.md). See the [scope of the two Selmer bounds](prior-work.md).

**A finite example (C14.53).** On $H_{270,137,1}$ the old signed degrees are zero. The split primes $4967,3070547$ contribute $9,19683$, and the nonsplit prime $11$ contributes zero. The [transfer calculation](../signed/fixedrank/README.md#finite-witness) gives
$$
 34454-14762=63978-44286=19692
$$
at layers ten and eleven respectively. Both reduced rows have a surviving coefficient. The curve has rational rank two. With $S=\{4967,3070547\}$, the excess $\lambda^s-H_S$ is $19692-(9+19683)=0$ for each sign. This gives a benchmark for the [sharpness question](../OPEN-QUESTIONS.md). A single equality does not provide a sequence with bounded excess.

**An infinite family (C14.51–52).** Let $H$ have good trace-zero reduction at three. Select split multiplicative primes $\ell\ne3$ with $3\mid v_\ell(\Delta_{\min})$ and put $h_\ell=3^{v_3(\ell^2-1)-1}$. Once $3^{n-1}\ge\max h_\ell$, the [single-curve lower bound](../signed/fixedrank/README.md#a-lower-bound-without-an-old-curve) gives
$$
 d_n\ge\min\left(3^{n-1},\,b_n+\sum_\ell h_\ell\right).
$$
With surjective $3$-adic representation the weak Fitting inclusion yields $\lambda_*^\pm\ge\sum h_\ell$ by taking arbitrarily large layers of both parities. The [prime construction](../signed/fixedrank/primes.md) and two-isogeny descent on Zywina's model produce rank-two examples with both series zero modulo $(3,T^{3^k})$ for every prescribed $k$.

**Finite degrees at fixed rank (C14.55–58).** A zero series passes every prefix test. [He–Yan, Corollary 3.12](https://arxiv.org/pdf/2612.21606#page=40) supplies $\mu^+=\mu^-=0$. The [cusp calculation](../signed/nonvanish/README.md) gives an alternative argument. Combining it with the preceding construction proves [Theorem A](README.md#3-fixed-rank-and-a-second-proof-via-signed-selmer-groups) at the level of a research argument. Both first unit degrees can be finite and arbitrarily large simultaneously at rational rank two. The [two-section Hesse family](../signed/hessepair/README.md) achieves $3^{20}+3^{42}=109418989134999143610$ in one example. Infinitely many suitable prime pairs in that family and unboundedness in the original CM twist family remain open.

## 14F. How close is the lower bound?

The [local specialization](../signed/localrank/README.md) prescribes the full eligible set at exact rank two. The [Selmer audit](../signed/boundsreview/README.md) and [lowered symbol proof](../signed/lowered/README.md) give separate finite tests for algebraic and analytic excess. Here $S$ includes **every** eligible prime.

| Rank-two example | $H_S$ | $(\lambda^+,\lambda^-)$ | Excess |
|---|---:|---:|---:|
| $H_{270,137,1}$ | 19692 | (19692,19692) | (0,0) |
| $H_{15,101,5}$ | 729 | (730,730) | (1,1) |
| $H_{39,115,13}$ | 83 | (86,84) | (3,1) |
| $H_{18,1,14}$ | 243 | (244,246) | (1,3) |
| $H_{54,59,34}$ | 82 | (84,86) | (2,4) |
| [Conductor 6838](../signed/lowered/README.md#a-rank-two-test-without-a-lower-elliptic-partner) | 1 | (2,2) | (1,1) |

The [Hesse and prime-triple ledger](../signed/excess/ledger.csv) records the precision and unit on each exact row separately from eleven lower bounds. The last example above uses a separate calculation at level 526, which has no rational weight-two cuspidal eigenform. The [independent Manin calculation](../signed/lowerreview/README.md) recovers both levels and proves $d_0=d_1=2$ at conductor 6838.

| Family | Full weight | Excesses | Evidence |
|---|---:|---:|---|
| Original prime triples | $h_\ell$ | both odd and at least 3 | [Two local tests](../signed/excessone/README.md) |
| Zywina, conductor 602329208 | 1 | $(3,3)$ | [Period input and interval check](../signed/excessone/README.md#certifying-the-surviving-units) |
| Zywina, conductor 232530200 | 3 | $(3,7)$ | Same period input |
| Marked Hesse surface, $k=12$ | 1,594,328 | $(0,0)$ | [Four primes and a rank-two minor](../signed/retention/README.md#exact-fibres) |

On the full-image Zywina family [the section argument](../signed/sectiondivision/README.md) excludes an infinite one-mark sequence of excess one. On the [Hesse surfaces](../signed/excess/README.md) ten rational fibres now realize the generic rank two through $k=12$. The [uniform bound](../signed/retention/README.md#two-applications-of-the-sieve) leaves a rank interval for unbounded $k$.

[Evidence and appendix plan](evidence.md)
