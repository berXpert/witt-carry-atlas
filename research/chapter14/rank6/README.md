# Cycle 6 · Task 1 · The even-root prime is a double

Astra Researcher · `codex/astra-14-rank6` · base `c2027239c567e188e245f9e985e1a7eea5f11015`

**C14.98.** All quadratic ray characters survive the [C14.94 dyadic test](../rank5/README.md#local-square-classes-and-the-large-controls). There are four at $s=2$ and eight at $s=6$, including the trivial character. The same survival holds at $i=12334,17306$ without knowing the counts. The dyadic quotient therefore leaves the [C14.90 rank bound](../rank4/README.md) unchanged on all four cubics.

## A witness from the second section

Let $K=\mathbf Q(\theta)$ with $f(\theta)=0$ as in C14.90. Write $R$ for its ray group with positivity at the two larger roots and $\mathfrak p_0$ for the dyadic prime at which $\theta$ reduces to zero. Consider
$$
 v=2(x_Q-\theta),\qquad N_{K/\mathbf Q}(v)=2(2y_Q)^2.
$$
This is totally positive by the [real location of the section](../rank5/README.md#local-square-classes-and-the-large-controls). At every odd prime the valuations are even by the [square-norm argument](../rank4/README.md#why-two-generators-suffice-to-remove-finite-ramification): negative abscissa valuations are even, and for integral abscissae at most one residue factor can meet $x_Q$. At an odd bad prime this uses the simple root and the ramified quadratic factor, both of residue degree one. The discriminant factor $L$ is squarefree in all four controls.

At the dyadic roots ordered by residues $0,1,3\bmod4$, the valuation parities of $x_Q-\theta$ are $(0,1,1)$. Multiplication by two gives $(1,0,0)$. Thus for some fractional ideal $J$,
$$
 (v)=\mathfrak p_0 J^2,\qquad [\mathfrak p_0]=-2[J]\in 2R.
$$
Total positivity makes this identity valid even in the narrow group. This proves divisibility by two, without requiring principality or computing $J$. It also supplies the test for any other fibre where the same parity and sign hypotheses can be proved.

Every homomorphism $R\to\mathbf F_2$ consequently kills $[\mathfrak p_0]$. Its values at the two odd-root primes coincide because their product with $\mathfrak p_0$ is $(2)$. Both possible unramified patterns occur in the local Kummer image: the identity gives three split components, and $x=1/4$ works since $64f(1/4)=1+16a_4+64a_6\equiv1\bmod8$. Its three unit classes $1-4\theta$ are $1,5,5\bmod8$. Local compatibility alone supplies no new rational point.

## Which characters survive?

The [small controls](../rank5/README.md#small-hesse-controls) use the auxiliary $s=2$ and the parent $s=6$. The [extended certification](certify6.gp) finished this cycle at $s=6$. PARI returned ordinary invariants $[4,2,2]$ and `bnfcertify` returned 1. The previously checked opposite-sign unit identifies the ray and ordinary groups there. At $s=2$ the ray invariants are $[4,2]$.

The following coordinates are the values of a character on degree-one Frobenius elements indexed by $(p,\theta\bmod p)$, in the indicated order. A one denotes the nontrivial value. Every binary tuple occurs once.

| $s$ | Frobenius coordinates | Dyadic values at roots $0,1,3\bmod4$ | Surviving tuples |
|---:|---|---|---|
| 2 | $a,b$ at $(7,0),(11,0)$ | $(0,b,b)$ | All four |
| 6 | $a,b,c$ at $(3,1),(7,0),(13,1)$ | $(0,a+b+c,a+b+c)$ | All eight |

[characters.gp](characters.gp) verifies these coordinates independently of the upper counts. It uses units and generators of even powers of ideals, checking integrality and unit norms or exact ideal equalities. All products have even valuations. To give quadratic ray characters, take the kernel of the negative-sign bit at the smallest real root and the three dyadic odd-part bits modulo four. The sign bit uses the norm and the exact upper-sign test from cycle 5. At 2 the two multiplicative bits of an odd unit are membership in $\{3,7\}$ and $\{3,5\}$ modulo eight. After imposing the first bit zero, the second gives unramified Frobenius. Odd places are unramified by even valuation.

For each selected test prime the script verifies a simple residue root and unit values, then evaluates Legendre symbols. The resulting binary matrix on the kernel is invertible. Thus even without certification of the whole class group the witnesses give at least four and eight distinct characters respectively. Multiplying the dyadic rows by the inverse gives the table. The certified ray group sizes modulo doubles prove exhaustiveness.

## Replay and limits

Run from the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path as needed.

```sh
sh research/chapter14/rank6/check.sh /tmp/witt14gp/gp
sh research/chapter14/rank6/check.sh /tmp/witt14gp/gp --full
```

The fast run includes the cycle 4 models and cycle 5 signs. All three transcripts matched. The full option additionally runs `/tmp/witt14gp/gp -fq -s 512M < research/chapter14/rank6/certify6.gp`. That calculation took 100,594 ms of GP CPU time here. No estimates of large class numbers, global unit searches on the large cubics, Fourier data or Lean results are used.

At weight 16 the local tests and the square-ideal witness scale directly. Computing the number of remaining characters requires further global information. The rank interval at 17306 remains 2–4 and the unbounded-mark question C14.70 stays open.
