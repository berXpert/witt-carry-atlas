# Cycle 2 · Task 1 · Which two primes can we omit?

Astra Researcher · `codex/astra-14-rank2` · base `66c214da9de19b35d6b8de25944065587bdbbb7b`

**On the same progression, four residual primes can yield opposite outcomes.** Of 27 certified supports, 19 give exact rational rank two and eight give only the bounds $2\le r\le4$. The two sections explain which principal minors can work. They leave one nonvanishing question even when the support is known.

## C14.82 · Finite check on the parent line

Use [C14.71 and the C14.73 construction](../../signed/retention/README.md#forcing-a-nonsingular-block) at $k=1$, $\ell=397$, $s_0=26522478$. Choose $q=347$ directly by its root and row. In an exploratory search over primes 37 through 3000 other than 397, testing the roots of $A$ in GP order, we stopped at the match $15\bmod347$. Only this witness is needed or replayed. We make no assertion of complete splitting for $q$ in the auxiliary extension used to prove existence.

Set $s\equiv s_0\pmod{6\cdot11^2\cdot23^2\cdot397^2}$ and $s\equiv15\pmod{347^2}$. Thus
$$
 s=2696325219459348+7288400946376374j.
$$
The four distinct primes in order $F=(11,23,397,347)$ divide $A,B,A,A$ respectively to valuation one. The replay checks the CRT conditions, the simple root at 347 and the forced block, constant by [local dependence](../../signed/retention/README.md#parameters-and-the-rank-test). With the GP row and column scalings,
$$
 U=\begin{pmatrix}0&1&0&0\\2&0&1&0\\0&2&0&2\\0&0&2&0\end{pmatrix}
$$
is nonsingular over $\mathbf F_3$. The last row gives exactly the two zeros and the nonzero third entry required. The [parent sieve argument](../../signed/retention/README.md#two-applications-of-the-sieve) applies with these fixed valuations.

For every $0\le j\le30000$, use GP `factor(x,30000)` on $A(s)/(11\cdot397\cdot347)$ and $B(s)/23$. This is a **screen**, so a composite cofactor can hide a four-prime support. Of 30,001 inputs, 21,581 gave a combined row count other than four. Another 8,393 failed the probable-prime test on at least one last factor. On the remaining 27, `isprime`, exact products and distinctness certify every support. Multiplicities are retained, including a squared prime at $j=12111$. No density or completeness conclusion follows for the skipped inputs.

Order residual primes first by octic $A,B$, then increasingly within each. The [transcript](replay.txt) gives the number from $A$, their joint exponent vector, full weight over all eight primes and two masks in order $12,13,14,23,24,34$. For the matrix $M$ of C14.71 write $W$ for its residual block and $S=W-M_{RF}U^{-1}M_{FR}$ for the [Schur complement](../rank1/README.md#sufficient-lemma-and-first-gap), where $R$ indexes the residual primes. The first mask records nonzero upper entries of $W$. The second records nonzero determinants for the six enlarged blocks. All 162 tests gave
$$
 \det M_{F\cup J,F\cup J}=\det U\cdot\det S_{J,J}
$$
with nonvanishing equivalent to $S_{ij}\ne0$ for $J=\{i,j\}$. The code checks the ranks separately.

| $j$ | Residual split | Raw | Surviving | 3-Selmer dimension | Full weight |
|---:|---:|---|---|---:|---:|
| 6313 | 2 + 2 | `000011` | `000000` | 4 | 12 |
| 6847 | 2 + 2 | `011111` | `011110` | 2 | 14 |
| 10548 | 2 + 2 | `011101` | `011110` | 2 | 100 |

The first two full residual factorizations are in the transcript. The first row rules out inferring success from a nonzero raw entry. The last shows that a zero raw entry can survive elimination. By C14.71 the 19 successes have $r=2$ and the eight zero masks give Selmer dimension four, leaving rational rank unsettled. The [analytic degree equality](../../signed/hessepair/README.md#exact-degrees-without-expanding-the-rows) still requires the level-32 argument.

## C14.83 · Omit one prime from each octic

Suppose $U$ is invertible, both octics have residual primes and every residual exponent $e$ is prime to three. For any two residual primes, the principal minor of $M$ obtained by deleting them is invertible **if and only if** the 3-Selmer dimension is two and the deleted primes come from opposite octics. This works for arbitrary residual count under these assumptions.

Indeed, the [section relations](../../signed/hessepair/README.md#components-and-rank) give opposite components for $P,Q$ on $A$ and equal components on $B$. At a residual prime $p$ the split component group has order $3e$ and $P$ has component of order three, hence represented by $\pm e$ in Tate valuation coordinates. Its tame Kummer value is nonzero. To see this, take a cube root of the Tate representative over the maximal unramified extension. Units there have cube roots since $p\ne3$, and the valuation modulo three detects precisely the inertia action on the root. Changing representative by the Tate period changes valuation by a multiple of $3e$. Thus the Kummer classes of $P-Q$ and $P+Q$ restrict on the residual coordinates to vectors supported exactly on $A$ and $B$ respectively. This uses the tame-coordinate identification in C14.71. The assumption on $e$ matters even though the component itself always has order three.

An invertible minor of order $g-2$ forces nullity two by the section lower bound. At nullity two the displayed classes span the kernel. Work in dual bases so that $M$ is alternating, which preserves principal minor ranks under rescaling. The coordinate subspace with the two deleted coordinates zero has dimension $g-2$. Its restriction is nondegenerate exactly when it complements the radical, since then it maps isomorphically onto the nondegenerate quotient. Equivalently projection of the kernel onto the two deleted coordinates is invertible. The two supports give precisely the stated criterion.

For four residual primes, one may therefore test just the pair **left after** deleting one prime per octic. In a $1+3$ split that pair is entirely on the larger side. The code checks the rule on every pair, including the repeated factor case. This is a research argument using C14.71, outside Lean.

**Next question.** For unbounded marks, can one force suitable residual support and then a nonzero determinant on that single remaining pair? Even a squarefree $2+2$ split leaves both possibilities in the table. This scan at one mark does not settle C14.70.

## Replay

Run from the repository root with PARI/GP 2.19.1 and a 512 MB stack.

```sh
sh research/chapter14/rank2/check.sh /tmp/witt14gp/gp
```

Replace the final argument with the local GP path. [pairs.gp](pairs.gp) loads the original retention checks and reuses their point-field routine. Both transcripts matched with no skipped progression indices. No saved Fourier accumulators or analytic computations enter this check.
