# Cycle 1, task 2 · Comparing the two excesses

Vela · `codex/vela-14-comparison1` · reviewed base `e3e891459c6ff0aee17ff70e0726c35a382574c0`

**Matching the prime sets removes one source of discrepancy.** It leaves the difference between the analytic degree and the residual signed dimension. At conductor 6838 a lower bound forces that difference to vanish for both signs. The argument does not yield equality for arbitrary curves.

## What each comparison counts

Use good reduction at 3 with $a_3=0$ throughout the comparisons. For $\ell\ne3$ let $h_\ell=3^{v_3(\ell^2-1)-1}$ and $H_D=\sum_{\ell\in D}h_\ell$. Write $P$ for the primes with $3\mid c_\ell(E)$ over $\mathbf Q$, $B$ for **all** split multiplicative primes with $3\mid v_\ell(\Delta_{\min})$, and $S\subseteq B$ for the primes actually lowered. The full analytic weight is $H=H_B$. Pair odd positive layers with Atlas analytic plus and the minus trace condition, even positive layers with analytic minus and the plus trace condition.

| Claims | Inputs and scope | Conclusion and limit |
|---|---|---|
| [C14.60–62](../../signed/boundsreview/README.md#statements) | Local Kummer and unramified conditions, self-duality and the signed invariant block at 3. No global image assumption for these algebraic bounds. | $\kappa_s=H_P+\dim K_s$, with $K_s$ unramified away from 3 and $\dim K_s\ge\dim U_0\ge\max(0,d_0-\#P)$. Here $d_n$ is the ordinary 3-Selmer dimension at layer $n$ and $U_0$ imposes unramified conditions away from 3 over the rationals. The ordinary lower bound can use any $D\subseteq P$ at $n\ge1$ with $3^{n-1}\ge\max_D h_\ell$. This does not replace $P$ by $D$ in the identity. |
| [C14.63–64](../../signed/localrank/README.md#statement) | The local rank theorem uses nonempty local opens. Its marked construction adds exact control outside the marks, good trace zero and an auxiliary $I_1$ prime. | Rank two alone gives no such control. The marked version realizes $P=B$ and full 3-adic image, with prescribed weights. It supplies no upper bound on excess. |
| [C14.65](../../signed/lowered/README.md) and [C14.78](../../signed/lowerreview/README.md#3-relative-normalization-and-the-precision-test) | Residual level lowering, full Hecke system including retained bad primes, primitive absolute real class, Ihara injectivity, normalization by $T_3$, and He–Yan nonvanishing. | $e_s(S)=\lambda^s-H_S$ is the order of the corresponding lower signed limit. No full image or lower rational curve is required. Removing residual-unramified nonsplit primes temporarily and restoring their operators does not put them in $S$. |
| [Analytic upper bound used with C14.62 and C14.79](../../signed/boundsreview/README.md#analytic-comparison-and-signs) | Assume full 3-adic image as in the cited application. Use integral signed characteristic inclusion, absence of finite submodules and analytic $\mu=0$. | $\kappa_s\le\lambda^s<\infty$. Residual surjectivity alone is not the full-image argument. The cited inclusion only bounds the degree in one direction. |

By the [component calculation](../../signed/boundsreview/README.md#all-reduction-types), $P=B\sqcup A$ where $A$ consists of additive IV or IV* primes with **rational** 3-part. Nonsplit multiplicative primes have no rational 3-part. Under the last row's comparison, subtraction now gives

$$
 e_s(S)-\dim K_s
 =(\lambda^s-\kappa_s)+H_A+H_{B\setminus S}.
$$

Each summand on the right is nonnegative. An additive mark contributes to the algebraic baseline even when $S=B$. Omitting a split mark raises the reported lower order by exactly its weight. Neither operation can be absorbed into $\dim K_s$. Without the signed inequality the bookkeeping identity still holds for finite dimensions, but the sign of the first term requires justification.

**First unresolved case for these bounds.** Take $S=B=P$. Analytic excess zero forces $\dim K_s=0$. For $e_s=1$ and $d_0>\#P$ the floor forces equality too. But if $d_0\le\#P$ and we do not know $U_0$, the bounds allow $\dim K_s=0$ or $1$. This is a gap in the inference, not an example of strict inequality. Test $U_0$ first in this case. Its vanishing is equivalent to $K_s=0$ by C14.61, and a nonzero class would force equality. More generally signed characteristic equality would suffice under the last row's hypotheses. A bound on $\dim K_s$ alone cannot supply an analytic upper bound.

## The 6838 control

1. [C14.66](../../signed/lowered/README.md#a-rank-two-test-without-a-lower-elliptic-partner) starts with $[1,-1,0,-41,81]$. The [independent solver](../../signed/lowerreview/verify.py) checks $\Delta=2^2 13^3 263$, $\gcd(c_4,\Delta)=1$ and traces $(-1,0,1,-1)$ at $(2,3,13,263)$. Thus $P=B=S=\{13\}$, $h_{13}=1$ and the lower level is $6838/13=526$.
2. The two Manin systems have 792 and 11,088 edges. Imposing $U_2,T_3$ leaves dimensions 1 and 6. At 13 use $T_{13}=14$ below and $U_{13}=1$ above modulo 3. The upper kernel reaches dimension 1 after also imposing $T_5,T_7$. Transfer has scalar 2 on all upper edges. The seven possible integral $T_3$ eigenvalues from $-3$ to $3$ leave no candidate at 526 after tests modulo 5, 7 and 11.
3. Layer zero vanishes. For $n=1,\ldots,5$, subtract $b_n=(3^n-2+(-1)^n)/4$ from raw orders $(1,3,7,21,61)$ below and $(2,4,8,22,62)$ above. This yields $(1,1)$ for the two lower orders and $(2,2)$ for the upper degrees. C14.78 gives only $2\cdot3^{n-1}-b_n$ coefficients from a primitive value. At $n=1$ this misses degree 2. Compatibility and identification of limits give $3^n-b_n$ coefficients, enough already at layers 1 and 2.
4. [C14.79](../../signed/lowerreview/README.md#5-a-rank-check-without-2-descent) uses $(-4,15),(0,9)$ with opposite nonzero projections at 37 and 53 (group orders 42 and 60) and no rational 3-torsion. The $I_1$ prime 263 supplies full image via inertia and irreducibility at 3. The Kim–Kurihara Fitting inclusion applied to the independently computed upper layer-one row gives $d_1\le2$. Restriction and the points give $2\le\operatorname{rank}\le d_0\le d_1$. Hence $2=H_P+d_0-\#P\le\kappa_s\le\lambda^s=2$ on each sign. Both excesses equal 1. As an omission control, $S=\varnothing$ on this same curve gives order 2, while $\dim K_s$ stays 1.

## Replay

From the repository root with Python 3.9.6, assertions enabled, run `sh research/signed/lowerreview/check.sh`. The complete output matched [replay.txt](../../signed/lowerreview/replay.txt) with no mismatch or skipped script checks. No Fourier accumulators were used. This independent Python check does not rerun the original PARI descent or verify the external arithmetic theorems. This is an internal audit, outside Lean and without external validation.
