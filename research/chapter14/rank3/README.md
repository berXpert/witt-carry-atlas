# Cycle 3 · Task 1 · Fixing a second pair

Astra Researcher · `codex/astra-14-rank3` · base `36a6a103c44a2a9a380b4c3952a7710a1698dd97`

**C14.86.** On a single progression with six prescribed primes and an invertible six-prime block, $i=12334$ and $17306$ have the same full weight 16 and the same residual split $2+2$. Their 3-Selmer dimensions are two and four respectively. This finite check shows exactly what can remain undecided after fixing a successful pair.

## The entry on the four-prime progression

Use the [C14.82 progression and ordering](../rank2/README.md) with $F=(11,23,397,347)$ and residual primes $A_1,A_2,B_1,B_2$, increasing within each octic. Write $U=M_{FF}$ for the forced block of the [C14.71 obstruction matrix](../../signed/retention/README.md#parameters-and-the-rank-test). For a retained $a=A_u$ and $b=B_v$, the only entry to test is
$$
 z_{ab}=M_{ab}-M_{aF}U^{-1}M_{Fb}\quad\text{in }\mathbf F_3.
$$
Indeed the six-prime determinant is $\det U$ times the determinant of the reduced two-by-two block. In dual bases this latter determinant is $z_{ab}^2$. Independent row and column scalings preserve nonvanishing, though the GP determinant need not equal the square. By [C14.83](../rank2/README.md), deleting the other prime from each octic gives a complete test of Selmer dimension two for these supports. All residual exponents here are prime to three.

The [transcript](replay.txt) gives all eight comparisons. For the two larger primes $a=A_2,b=B_2$ the raw entries agree in the replay bases. The correction distinguishes cancellation from survival.

| $j$ | $M_{aF}$ | $M_{Fb}^t$ | Raw | Correction | $z_{ab}$ |
|---:|---|---|---:|---:|---:|
| 6313 | 0 2 1 1 | 0 1 2 2 | 2 | 2 | 0 |
| 6847 | 1 0 2 1 | 2 1 2 1 | 2 | 1 | 1 |

For the smaller primes the same test gives zero at $(239,71)$ and one at $(71,419)$ respectively. The [parent factorizations](../rank2/replay.txt) and the GP replay identify the primes without using a rank assumption.

## What the congruences fix

By C14.71, once primes and roots $s\bmod p$ are chosen, the Tate lines, the individual tame lifts up to scaling and hence every entry among those primes are fixed up to basis choices. One can compute the row, column and mutual entry above from just $F,a,b$. The mutual entry uses the global lift at $b$ evaluated at $a$. A count of unknown primes supplies no such evaluation. Lifting the residues modulo prime squares at these simple prime factors preserves valuation one.

Use the successful small pair at $j=6847$. Keep $s\equiv2290\pmod{71^2}$ and $s\equiv82997\pmod{419^2}$ by taking
$$
 j=6847+(71\cdot419)^2 i,\qquad
 s=49906377605058492126+6450256710034331065498374 i.
$$
The fixed block $U_6$ in order $(F,71,419)$ has determinant one in the replay. Divide $A(s)$ by $11\cdot397\cdot347\cdot71$ and $B(s)$ by $23\cdot419$. Both quotients are integral polynomials of degree eight. No prescribed prime divides the residual product. Outside the progression modulus one may take $s=0$ modulo the prime. Thus there is no fixed prime divisor, and the [C14.73 parent sieve](../../signed/retention/README.md#two-applications-of-the-sieve) still has combined degree 16. Its 24-factor bound gives $g\le6+24$, hence the same upper bound 24 after subtracting the forced rank six.

## Finite test and remaining support

On $0\le i\le30000$, GP `factor(x,30000)` gave a combined row count outside $\{2,4\}$ in 17,238 cases. Another 12,747 failed the probable-prime screen on a last cofactor. Composite cofactors can conceal eligible supports. This is a witness search, with no completeness claim for those misses. For all 16 hits the code proves primality, checks products and distinctness, verifies the fixed block, computes the Schur complement and compares the full matrix rank with the minor omitting the largest residual prime on each side.

* Five $1+1$ supports (including the original $i=0$) leave just $U_6$ after deletion. All certify exact rational rank two.
* Eleven four-prime supports give five successes and six failures. At $i=12334$ the first cross entry after eliminating $U_6$ is 2. At $i=17306$ the entire residual matrix after elimination vanishes. Both have two residual primes from each octic. A failure gives only $2\le r\le4$.

The same formula for $z_{ab}$ now applies with $U_6$ and a **new** pair. Prescribing the previous pair supplied an invertible block but did not force the remaining support or its entries. Even if this process were repeated at larger marks, one would still need suitable residual factors and a final nonsingular minor for unbounded marks to close C14.70 by this route.

## Replay

From the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path as needed, run

```sh
sh research/chapter14/rank3/check.sh /tmp/witt14gp/gp
```

The [script](frozen.gp) loads the original retention checks and uses their point-field routine. Both transcripts matched. The rank implications rely on the research arguments of C14.69 and C14.71. The weights sum over all eligible primes. No Fourier accumulators, new analytic computation or Lean proof enter the check.
