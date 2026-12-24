# Chapter 15 · The geometry of arithmetic information in Witt carries

[Assignments and thread starters](assignments.md) · [Claim register](../CONJECTURES.md#chapter-15) · [Reproduction](../../CHECKS.md#chapter-15-baselines) · [Handoff](../HANDOFF.md#chapter-15)

**Which measurements of a single Witt response recover its input digits?** Start with two equal-length ternary words. The three finite multiplicities agree. A Cartier operation distinguishes the words, and a high coefficient of their difference records their first unequal digit.

| Word | Orders of $A_w$ at $0,-1,1$ | Cartier orders at $0,1$ |
|---|---|---|
| `11211112` | $(108,108,108)$ | $(47,53)$ |
| `11112112` | $(108,108,108)$ | $(46,51)$ |

The [Cartier pilot](../cyclotomic/continuation/cartier.md) measured the two individual responses. For the **difference**, in the order displayed, the [reconstruction pilot](baseline/check_reconstruction.py) finds highest term $+t^{19644}$. These readings give the first cycle a common example and three different questions.

**Status.** Planning base `08d0b962a5f8402497bd1df8c0791301d833b43a` on fetched `origin/main`. The experiments predate the assignments. No Chapter 15 formal theorem or independent review is claimed. Preserve [Chapters 13–14](../manuscript/README.md) for review. Only the finite-field Cartier question moves into this cycle.

## Shared conventions

Take a prime $p$, a word $w=(w_1,\ldots,w_{n-1})$ in $\mathbb F_p$, and read the digits from low to high Witt index, retaining all zeros. Define
$$
A_w(t)=\big((1,w_1,\ldots,w_{n-1},0)+[t]\big)_n,\qquad N=p^n-1.
$$
Coordinates start at zero. The [top coefficient theorem](../../lean/WittCarryAtlas/Witt/Nonvanishing.lean) gives degree $N$ and leading coefficient $-1$. For a polynomial $P$ write $o_a(P)=\operatorname{ord}_s P(a+s)$ and $o_a(0)=\infty$. In a pair comparison use $\Delta=A_w-A_v$, not the Atlas successive-coordinate difference $B_w$. Report zero polynomials separately. A zero truncation through degree $L$ only proves order at least $L+1$.

| Symbol | Measurement |
|---|---|
| $d_a(w)$ | $o_a(A_w)$, one word |
| $r_a(w,v)$ | $o_a(\Delta)$, two words |
| $r_\infty(w,v)$ | $\operatorname{ord}_u(u^N\Delta(1/u))$, using the **common** degree $N$ |
| $c_a(w)$ | $o_a(Q_w)$ after Cartier, in the $x-a$ coordinate |

## 15.1 Reconstruction at infinity

**Target C15.1.** Suppose $w,v$ first differ at $1\le i<n$. Set
$$
D(n,i)=p^n-p^i-(p-1)(n-i).
$$
Prove or refute the prediction
$$
\deg\Delta=D(n,i),\qquad [t^{D(n,i)}]\Delta=(-1)^{n-i}(w_i-v_i).
$$
It would give $r_\infty=p^i-1+(p-1)(n-i)$. In the opening example $p=3,n=9,i=3$, so $N=19682$ and $r_\infty=38$. The checker uses $u^{p^n}$ internally and therefore reads degree **39**.

**Proposed route, for audit.** Lift equal digits identically to integers. For integral output coordinates $X_j,Y_j$ let $\delta_j=X_j-Y_j$. Earlier differences vanish and $\delta_i$ is constant. The subtracted ghosts for $k>i$ give
$$
p^k\delta_k = b_k-\sum_{j=i}^{k-1}p^j(X_j^{p^{k-j}}-Y_j^{p^{k-j}}),
$$
where $b_k$ is constant in $t$. For $h=k-j$, compare the first binomial term in $\delta_j$ with all higher terms. Its predicted degree is
$$
(p^h-1)(p^j-1)+D(j,i)
=D(k,i)-\big(p^h-1-h(p-1)\big).
$$
Only $h=1$ has zero deficit. Check the leading coefficient after cancelling $p^k$ over the integers and reducing, especially at $p=2$. Ghost injectivity over the residue field would be invalid.

**Consequence to check, C15.2.** At known length, sample the $n-1$ coefficients indexed by $D(n,i)$. For each $i$, form $b$ with the recovered prefix and zeros thereafter. Subtract the same coefficient of $A_b$ and multiply by $(-1)^{n-i}$. Strict decrease of $D(n,i)$ must also handle the case $w_i=0$. If correct, this attains the counting lower bound for single $\mathbb F_p$-valued queries among $p^{n-1}$ words. Query count, truncation degree and running time are separate costs.

## 15.2 Local–global contact

Work over $\mathbb F_3$ with $\Delta\ne0$. By [reflection](../../lean/WittCarryAtlas/Geometry/Reflection.lean), $r_{-1}=r_0$. Factor out the three rational roots to get
$$
\Delta=t^{r_0}(t+1)^{r_0}(t-1)^{r_1}R,\qquad
2r_0+r_1+r_\infty+\deg R=N.
$$
Here $R(0)R(-1)R(1)\ne0$. This identity follows from degree accounting. Equality in $2r_0+r_1+r_\infty\le N$ means $R$ is constant. It is valid without C15.1. Distinct words with identical responses would refute C15.1 and must be reported before any filtering.

**Research question.** For fixed $n,i$, how small can $\deg R$ be for genuine pairs? Which pairs attain zero? Use the [reflection quotient](../geometry/README.md) to distinguish consequences of symmetry from restrictions imposed by Witt addition. Include invariant controls with the same degree. Test whether first disagreement alone predicts the remaining degree, keeping counterexamples. Substituting $D(n,i)$ for $\deg\Delta$ is conditional on C15.1. Measure it directly in every finite test.

## 15.3 Cartier separation

Use the [13.20 definition and replay](../cyclotomic/continuation/cartier.md) on $y^2=x^3-x$ over $\mathbb F_3$, with $\omega=dx/y$ and $\mathcal C(A_w\omega)=Q_w\omega$. If $p_j=[s^j]A_w(a+s)$ and $p_{-1}=0$, then
$$
c_a(w)=\min\{j\ge0:p_{3j-1}\ne p_{3j+1}\}.
$$
The curve order in uniformizer $y$ is **twice** this number. Reflection gives $c_0=c_{-1}$. For
$$
w=1^{2h}2\,1^{2(k-h)}2,\qquad 1\le h<k,\quad k\equiv0,1\pmod3,
$$
the [reviewed two-run criterion](../geometry/two-run-excess-review.md#equality-criterion) gives $d_0=d_{-1}=d_1=4\cdot3^k$.

**Target C15.4.** Prove $c_0<c_1$ on this domain or exhibit a certified counterexample. Separately test whether the pair $(c_0,c_1)$ can also distinguish placements $h$ at fixed $k$. A collision of placements and a failure of the strict inequality answer different questions. Keep `1122` and `112112` as out-of-domain controls.

## After the first cycle

| Direction | Decision before committing a new cycle |
|---|---|
| 15.4 Robust reconstruction | Fix the permitted coefficient probes, distinguish erasures from unknown errors and test the cost of losing one reading. |
| 15.5 [Missing powers](../missing-powers/README.md) | Seek an obstruction at zero that invariant control polynomials fail to satisfy. |
| 15.6 [Normalized cancellation](../arithmetic/astra/normalized-excess/README.md) | Compare growth of excess with the scale of the original order on the same words. |
| 15.7–8 [Frobenius profiles](../frobenius/conjugacy.md) and [arithmetic](../../ratios/common-series/arithmetic.md) | Specify calibration, the generation index versus $9e/d$, and the cost of returning to genuine words. |
| 15.9 [Representation complexity](../arithmetic/projective-blocks.md) | Separate shortest legal suffix length from the cost of finding one. |
| 15.10 Generalization and certification | Extend only statements with explicit prime hypotheses. Record formal results as each lands. |

[Eto §9](https://arxiv.org/html/2612.39031v1#S9) motivates comparing several measurements of a common object. No tensor inequality is assumed here. The [two-label Witt jet problem](https://hexagonmath.org/2612.03181v1) concerns a different decoding model. Check allowed inputs, observations and cost before making priority claims.
