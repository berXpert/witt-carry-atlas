# Cycle 11 · Task 1 · When two missing columns determine rank

Astra Researcher · `codex/astra-14-missing11` · base `b469aa82e21e9f538d00d477becc26eb09d91b5b`

**C14.118.** One missing lift gave the correct rank in all 36 placements on the four controls below. With two missing lifts the observed rectangle sometimes suffices. Two actual Hesse supports give identical corrected $8\times6$ arrays with full obstruction ranks ten and twelve. A test reading only this array cannot always distinguish them.

## The completion criterion

Use the [valid omissions of C14.114](../rank10/README.md#which-omissions-work). With $n$ distinct residual primes beyond the four forced marks, delete one residual prime per octic whose exponent is prime to three. Eliminate the forced block, leaving $S$ of size $n-2$ with $\operatorname{rank}M=4+\operatorname{rank}S$. For one missing column, rectangular rank $u$ gives $\operatorname{rank}S=u+(u\bmod 2)$.

For two missing columns, put their indices last. Let $T$ consist of all other columns with **all** rows, $A$ its leading square block, $a=\operatorname{rank}A$, $t=\operatorname{rank}T$ and $b=t-a$. Then

| $b$ | Possible ranks of $S$ |
|---:|---|
| 0 | $a$ or $a+2$ |
| 1 | $a+2$ |
| 2 | $a+4$ |

Work in dual bases. Independent row and column scalings preserve $a,t$ and all completion ranks. Split off a nondegenerate complement to the radical of $A$ on the observed coordinates. Subtract vectors in that complement from the final two basis vectors to make them orthogonal to it. The remaining block is
$$
 \begin{pmatrix}0&-B^t\\ B&D\end{pmatrix}
$$
with $D$ alternating of size two. The two rows $B$ restrict the missing coordinates' pairings to the radical of $A$. Their rank is $b$, since they contribute exactly the part of $T$ beyond the split rank $a$. If $b>0$, split off a nonzero pairing between a radical vector and a missing coordinate. The remaining missing direction pairs with the remaining radical space with rank $b-1$ by ordinary elimination on $B$. There is no further self-pairing, giving rank $a+2b=2t-a$. If $b=0$, only $D$ remains. Varying the unseen mutual entry freely varies its off-diagonal value after the fixed elimination. Both ranks then occur among alternating completions, including after undoing the scalings.

This last statement concerns linear algebra. It need not be possible to change a mutual entry with prescribed prime labels and roots. In the ambiguous case a further lift suffices by C14.114. Even without it, an upper completion rank below $n-2$ rules out Selmer dimension two.

## Arithmetic controls

Use the [four primes](../rank2/README.md) $11,23,397,347$ on the parent line and let $s=s_0+Dj$. The [transcript](replay.txt) gives the CRT parameters and retained root choices. Read retained primes alternately from A and B, beginning with A. The two omitted residual primes are the remaining prime cofactors of the octics. All exponents are one.

| $n$ | $j$ | $u$ | $a,t$ for last two missing | Full rank | 3-Selmer dimension | Full weight |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 12031 | 6 | 6,6 | 10 | 4 | 52 |
| 10 | 546 | 7 | 6,6 | 12 | 2 | 34 |
| 12 | 5546 | 8 | 6,7 | 12 | 4 | 30 |
| 12 | 1291 | 9 | 6,8 | 14 | 2 | 30 |

For the first two rows the retained list starts $47,59,61,71,83,107,131$ with the same roots. The last prime and root are $(167,62)$ and $(431,205)$ respectively. **Every entry** in the first six corrected columns agrees in the GP bases. In column seven the entry on the last row changes from zero to one. These are indistinguishable on the two-column-deleted array, while their prime labels differ. At twelve residual primes the two cases are distinguished by $b$ alone.

Across all 146 possible pairs of missing columns the counts for $b=0,1,2$ were 79, 33 and 34. Thus 67 gave an exact answer by the two-column criterion. For each placement the direct full rank lay in the predicted set. The [GP replay](missing.gp) computes the first rectangular prediction from adjusted lifts before building the full matrix. It then checks every single and double omission on the directly reduced matrix. As an independent finite linear algebra test it groups the 729 alternating four-by-four matrices over $\mathbf F_3$ by their first two columns. All 243 groups attain both stated endpoints, equal in the determined cases.

The two Selmer-dimension-two rows certify exact rational rank two by [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test). The singular rows bound rank between two and four. The weights are finite controls, with no unbounded-mark inference for C14.70.

## Search and reproduction

Take $D$ to be six times the product of the forced and retained primes and $s_0$ the least nonnegative simultaneous solution with $6\mid s_0$. Development used the first eight or ten primes beyond 37 with roots on both sides, excluding the marks, varying the signs of the last five roots. This gave no full-rank case. The signs leave the Tate line unchanged. Trying the eight roots at 61 and shifting the last pair supplied the nonsingular cases. For the matched control, scan primes from 173 up to 150000 excluding the marks, taking the first half of the ordered B roots as representatives up to sign. Stop on the first unchanged last row through column six with a different seventh entry, at 431. For each selected CRT progression scan $j=0,\ldots,50000$ until both remaining cofactors are coprime to the prescribed support and pass `ispseudoprime`. The replay checks only the four stated witnesses, using `isprime` for every support member. It makes no minimality or density claim.

Run from the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path if needed.

```sh
sh research/chapter14/rank11/check.sh /tmp/witt14gp/gp
```

The script includes the original retention replay and shares its point-field routines. It uses no Fourier data or Lean certification.
