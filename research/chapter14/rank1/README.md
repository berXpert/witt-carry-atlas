# Cycle 1 · Task 1 · Retaining rational rank two

Astra Researcher · `codex/astra-14-rank1` · reviewed base `e3e891459c6ff0aee17ff70e0726c35a382574c0`

**C14.70 remains open.** One rational fibre of rank two for each of an unbounded set of marks $k$ suffices. The obstruction matrix gives a stronger sufficient condition that can be tested without computing descent columns for one large prime from each octic in the examples. The sieve controls the size of the remaining matrix, but cannot by itself certify its rank.

## Dependencies

In the [register](../../CONJECTURES.md), write $r$ for the Mordell–Weil rank over $\mathbf Q$, $g$ for the number of distinct prime divisors of the coprime homogeneous octics $A_h,B_h$, and $H$ for the sum of $3^{v_3(p^2-1)-1}$ over **all** these primes. The [section and local calculations](../../signed/hessepair/README.md#components-and-rank) identify the full eligible split set. The [level-32 transfer](../../signed/hessepair/README.md#exact-degrees-without-expanding-the-rows) supplies the analytic equality $\lambda^+=\lambda^-=H$ throughout. These are research arguments, outside Lean.

| Claim | Inputs | Consequence and limit |
|---|---|---|
| [C14.69](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) | Component maps, Kummer specialization at zero and trace on the quadratic cover. The mark $\ell$ persists in $A_h$. | Rank two over $\mathbf Q(s)$ and $\mathbf Q(w)$. Every rational fibre of the marked cover has $r\ge2$ and $H\ge3^k$. The generic upper bound does not specialize. |
| [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) | Vanishing old 3-Selmer group, tame restriction and the new local conditions. | $2\le r\le\dim\mathrm{Sel}_3=g-\mathrm{rank}_{\mathbf F_3}M$. The matrix counts constraints, without weighting primes. A larger Selmer dimension alone cannot rule out rank two. |
| [C14.72](../../signed/retention/README.md#exact-fibres) | Certified prime factors and nonsingular minors of order $g-2$, then C14.69 and C14.71. | $r=\dim\mathrm{Sel}_3=2$, hence trivial rational 3-primary Sha, with $H\ge3^k$ for the ten examples covering $1\le k\le12$. No density conclusion. |
| [C14.73](../../signed/retention/README.md#two-applications-of-the-sieve) | A forced invertible block at $11,23,\ell,q$ and at most 24 or 41 residual prime factors counted with multiplicity. | For each $k$, infinitely many fibres with $H\ge3^k$ and $2\le r\le24$ on the parent line, or $2\le r\le41$ on each fixed marked surface. Pigeonholing on the line gives an unspecified fixed rank. |

## Sufficient lemma and first gap

In either C14.73 construction put the four forced primes first. In dual bases C14.71 gives an alternating matrix over $\mathbf F_3$ of the form
$$
 M=\begin{pmatrix}U&V\\-V^t&W\end{pmatrix},\qquad
 T=W+V^t U^{-1}V,\qquad n=g-4 .
$$
Here $U$ is invertible and $n$ counts distinct residual primes. Eliminating the first four coordinates in $Mx=0$ identifies its kernel with $\ker T$. In particular $n\ge2$ and $\mathrm{rank}(T)\le n-2$. Independent row and column scalings in the replay preserve minor ranks. With arbitrary scalings use the usual Schur complement $W-M_{21}U^{-1}M_{12}$.

**Missing hypothesis.** For arbitrarily large $k$, some fibre in either construction has an invertible principal submatrix of $T$ of order $n-2$, allowing the empty matrix. This implies $\dim\mathrm{Sel}_3=2$ by elimination and the lower bound. Choosing strictly increasing such $k$ gives $H\to\infty$ and both excesses zero at $r=2$. This criterion requires neither a uniform height bound nor a positive proportion of successful fibres.

The unsupported step is to deduce that minor from the bound on $n$. Odd $n$ cannot work for this certificate because alternating rank is even. For $n=2$ the certificate is automatic. For $n=4$ the exact test is that some off-diagonal entry of $T$ survives. Indeed a nonzero entry gives an invertible pair while $T=0$ gives Selmer dimension four. Both the zero matrix and a single alternating pair with two zero rows satisfy the dimension bounds at $n=4$. These are linear algebra controls, not assertions of arithmetic realization.

**Next test.** On one progression with the four forced primes, isolate inputs with exactly four distinct residual primes. For each residual pair compute the principal minor on that pair and the forced block. Its determinant is $\det(U)$ times the corresponding two-by-two determinant of $T$. This tests all six pairs without confusing a nonzero raw entry of $W$ with a surviving obstruction. Track the cases where all six vanish and which octic supplied each prime. An infinite argument would still have to produce suitable residual supports and a surviving pair for unbounded marks, or bypass this certificate. The saved examples do not assume the forced block.

## Replay log

From the repository root, with PARI/GP 2.19.1 (512 MB stack) and Python 3.9.6, assertions enabled, the following commands passed with no transcript mismatch. The local GP executable was `/tmp/witt14gp/gp` on `PATH`.

```sh
sh research/signed/retention/check.sh "$(command -v gp)"
python3 -B research/chapter14/rank1/check.py
```

The [GP code](../../signed/retention/retention.gp) checks the fixed pair at 11 and 23, certifies the factorizations and computes the minor ranks and full weights. The [Python check](check.py) reads the [transcript](../../signed/retention/replay.txt), reconstructs $s=s_0+(6\ell)^2w^2/(1+6\ell w^2)$ exactly, groups by $s$ and compares the entire payload after each repeated row index.

```text
Verified Hesse retention for k=1..12.
12 rows, 10 rational parameters, repeats (2,3) and (10,11), final weight 1594328
```

The two repeated marks have $1297-1=16\cdot3^4$ and $8503057-1=16\cdot3^{12}$. Each meets both adjacent divisibility thresholds $3^{k+1}\mid\ell-1$. The root, CRT representative and $w$ stay fixed in each pair, yielding weights 36 and 177150 respectively. The minor orders on the ten distinct parameters in first-occurrence order are $2,6,2,4,2,4,4,2,2,2$. In each case $g$ exceeds that order by two. No Fourier accumulators enter. The witness replay excludes the discovery scan and any recomputation of the analytic transfer.
