# Chapter 14 · Cycle 1, task 4 · What Lean checks

Astra Lean · `codex/lean-14-scope1` · reviewed base `e3e891459c6ff0aee17ff70e0726c35a382574c0`

The [claim register](../../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation) records two different uses of integer arithmetic. C14.5 checks cancellations given coefficients. C14.13 detects a first unit in a bounded window and separately controls precision at arbitrary extraction degree. Neither theorem constructs a rational fibre.

## Declaration map

| Claim and source | Hypotheses | Conclusion checked in Lean |
|---|---|---|
| C14.5 · [Signed.raw_cubic, cubic_tie, center_cubic](../../signed/formal/Signed.lean#L115) | Write $δ_j=y a_j^+-x a_j^-$. Both branches satisfy $2a_3^±≡(H_±-2)a_2^±$ modulo $m$. For the raw formula assume $2(H_+-H_-)≡1$ as well. | $4δ_3≡y a_2^++2(H_--2)δ_2$. At $δ_2≡0$ only the first term survives. The doubled centered cubic determinant vanishes modulo $m$ at a tie even without the exponent gap. Nonvanishing of the raw cubic requires further input. |
| C14.5 · [Signed.quartic_formula](../../signed/formal/Signed.lean#L137), [check, six_trits, quartic_valuations](../../signed/formal/Signed.lean#L219) | Reflection gives the formula after clearing 8. The four explicit integer records supply exponents, regulator coordinates and both jets. | The determinant of $8a_4-(H-2)(H-4)a_2$ on each branch gives eight times the reported centered value modulo 729. The residues 337, 186, 612 force valuations 0, 1, 2 for 299, 154, 257. The fourth control 323 gives 630 and valuation 2 before primitive division. |
| C14.13 · [Balanced.transform, criterion, all_zero, signed](../../signed/balanced/Balanced.lean#L86) | The rotated column is $(t_{8-r},3h_r-t_r-t_{8-r},t_r)$ for $0≤r≤8$. At every $0≤k<12$ the row coefficient at $k+6$ agrees mod 3 with $F_k$ plus an integer combination of earlier $F_i$. | Four ordered tests on eight entries give first unit 4, 6, 8 or 10 for the supplied sequence. If all vanish, all entries of $F$ below 12 vanish mod 3. Even $F=0$ with a zero row passes that last case. |
| C14.13 · [Transport.extract_iff, value, attain](../../signed/balanced/Transport.lean#L66), [factor_bound, product_bound, precision](../../signed/balanced/Transport.lean#L135) | For a common divisor series $D$, $d=D_0≠0$, $e>0$, require $d\mid D_i3^{\lfloor i/e\rfloor}$ for all $i$. For every $j≤r$ require $d3^{\lfloor(r-j)/e\rfloor}\mid R_j-S_j$. | Both representatives agree on success below $r$ and on carry mod $d$ at $r$. Only a successful prefix gives the extraction interpretation for $R-Dq$. For $d=3^m$ the input bound is $m+\lfloor(r-j)/e\rfloor$ trits. |

The reflection exponents in this table differ from the full splitting weight $H_{S_*}$. The [determinant](../../signed/determinant/README.md) still needs actual symbol and regulator inputs, period normalization and the reflection law. Applying the [row test](../../signed/balanced/README.md) to the plus sign needs the rotated symbols, trace, interpolation and integral shift. Applying precision transport needs a representative modulo the whole product and the required factor reductions. Arbitrary extraction degree does not extend the eight-entry window.

## One candidate lemma for the rank test

Proposed statement only. Let $r,s,g,u,b$ be natural numbers giving rational rank, 3-Selmer dimension, full eligible prime count, obstruction matrix rank and certified minor rank. Then

$$
2≤r,\quad r≤s,\quad s+u=g,\quad b≤u,\quad g≤b+2
\quad\Longrightarrow\quad r=s=2\text{ and }u=b.
$$

Indeed $2+u≤g≤b+2≤u+2$. This formulation avoids truncated subtraction and separates the verified minor from the unknown full rank. A four-prime block alone misses the last hypothesis when $g>6$.

### Inputs still external on the [Hesse route](../../signed/retention/README.md)

- **C14.69 and C14.71.** Supply independent specialized sections, the Kummer bound with the rational torsion condition, old Selmer vanishing, tame restriction and the new local conditions identifying the matrix. Separately supply the full split support, level-32 comparison and both signed degree equalities. The prime count $g$ need not equal the weight.
- **C14.72.** Supply factorizations, primality, descent coordinates and minor ranks. For example $g=8,b=6$ works at both indices 2 and 3 on the same fibre. These ten fibres through $k=12$ give finite applications only.
- **C14.73 and C14.70.** The block construction and sieve are external. Their bounds $g≤4+24$ or $g≤4+41$ with $b=4$ allow much larger Selmer dimensions. Using the candidate for C14.70 would require such certificates with $g≤b+2$ along unbounded $k$, together with $\lambda^+=\lambda^-=H_{S_*}≥3^k$ there. This sufficient route leaves C14.70 open. Rank two by itself need not certify Selmer dimension two.

## Replay

Run from the repository root with Lean 4.30.0 (commit `d024af099ca4bf2c86f649261ebf59565dc8c622`).

```sh
(cd lean && lean --version && lean -DwarningAsError=true ../research/signed/formal/Signed.lean)
sh research/signed/balanced/check.sh
```

All three standalone sources passed with warnings treated as errors. The 24 printed axiom reports in Signed use only subsets of `propext`, `Classical.choice` and `Quot.sound`. This audit ran Lean only. It used no Fourier accumulators and skipped GP symbol regeneration and numerical height computations.
