# Chapter 14 · Signed vanishing and higher cancellation

[Atlas CSV](atlas/atlas.csv) · [Exact modular symbols](atlas/README.md) · [Balanced moments](reflection/README.md) · [Higher determinants](determinant/README.md) · [Lean](formal/README.md) · [Chapter 13 continuation](../cyclotomic/continuation/README.md)

**Two delays can occur together.** We examined the 456 positive squarefree $d\le1000$ prime to three and obtained 38 rank-two twists of $E_d:y^2=x^3-d^2x$. Of these, 18 have both signed quadratic coefficients units, 17 have one, and three have neither. The first twelve curves had suggested that at least one sign always survives modulo three at degree two. The larger sample rules that out.

Use Pollack's plus and minus series at $p=3$, with generator 4 and the least real period, as in the [Chapter 13 normalization](../cyclotomic/normalization/README.md). Here $\lambda^\pm$ denotes the first degree with a coefficient nonzero modulo three. A delay means $\lambda^\pm>2$. In particular the delay is measured after reduction, even when the series has a nonzero quadratic coefficient over $\mathbf Q_3$. These statements concern the [bounded signed series](https://arxiv.org/pdf/math/0509604#page=14) under the specified interpolation conventions. A change to sharp and flat coordinates requires a separately checked comparison.

## Three different comparisons

| Question | Curves in order | Result |
|---|---|---|
| Does fixing both quadratic valuations determine the degrees? | $299,154,257$ | All have valuations $(1,0)$ but first degrees $(4,2),(6,2),(8,2)$. |
| Does fixing the plus quadratic residue through three trits determine its delay? | $674,793,257$ | All have $a_2^+\equiv3\bmod27$ but first plus degrees $4,6,8$. |
| Can both signs be delayed? | $323,674,866$ | Yes, with pairs $(6,4),(4,4),(4,6)$. |

**14.1** records the [selection and exact arithmetic](atlas/README.md). The independent continued-fraction calculation covers the first unit degrees and coefficients on all 38 curves. It does not repeat the rank descents. Fifteen unresolved PARI rank intervals have nonzero central sums and are accounted for separately.

**14.2** explains the even degrees by signed reflection. Once the lower plus row vanishes modulo three, [four differences at conductor 81](reflection/README.md#four-differences-for-the-three-twists) read from eight entries distinguish the three focal twists. Their first nonzero balanced moments are $xz,yz,x^2yz$ respectively. The new entries matter. The shared lower valuation cannot distinguish them.

**14.3** compares $F^+R^- - F^-R^+$ with the determinant after removing the two reflection factors. The raw cubic is forced by reflection and the quadratic determinant. The [centered quartic valuations](determinant/README.md) are $0,1,2$ on $299,154,257$. Comparing the two centered series against their own quadratic vector gives an exact initial cancellation without assuming a height identity. Its additional zeros in $W=T^2/(1+T)$ are classified from finite residues. The [24 Lean results](formal/README.md) concern finite arithmetic and general implications for specified inputs.

## Research program

The first three milestones are completed experiments at the stated cutoffs. The later rows are a plan. Preserve [13.20–13.26](../cyclotomic/continuation/README.md) as the separate path to general carry theorems and the scalar problem.

| Stage | Investigation | Deliverable or next decisive test |
|---|---|---|
| 14.1 | Signed vanishing atlas | [38 rows](atlas/atlas.csv) and a reproducible sample definition. Validate proposed extrapolations on a new interval. |
| 14.2 | Equal valuation, different depths | [Moment formula and three examples](reflection/README.md). Test the next block when all four differences vanish. |
| 14.3 | Higher signed cancellation | [Eight comparisons](determinant/replay.txt), exact focal residues and [formal checks](formal/README.md). Test whether any higher coefficient has a derived-height interpretation. |
| 14.4 | Rank-zero and rank-one controls | Use [13.21](../cyclotomic/continuation/controls.md) for the reference arithmetic. Measure first unit degrees relative to the true leading degree, checking both local signs. |
| 14.5 | Rank three | Select a certified rank-three twist with good reduction at 3. Verify lower zeros, factorial loss, cubic extraction and a three-point regulator calculation independently. |
| 14.6 | Nontrivial Tate–Shafarevich groups | Use independently bounded primary groups and saturated point lattices. Compare common signed divisibility after removing regulator and local factors. Keep $E_{82}$ as a control for factors away from 3. |
| 14.7 | Common signed zeros | Begin with [the cubic character on 323](determinant/README.md#a-simultaneous-delay-at-a-cubic-character). Test the factor $\Phi_3(1+T)$ using a proof of rank growth or a nonzero residue below the precision cutoff. Compare with [Sprung, §5](https://arxiv.org/pdf/1512.09362#page=11). |
| 14.8 | Other supersingular primes | Repeat at good $p=7,11,19$. Separate the first possible denominator at degree $p-1$ from additional arithmetic cancellation. |
| 14.9 | Non-CM curves | Match rank and trace first. For $a_3=\pm3$ derive the full signed matrix change before comparing degrees. |
| 14.10 | Classification and Lean | State the exact rank, prime, sign and integrality hypotheses for each result. Formalize the general parity and moment implications and isolate all external arithmetic inputs. |

## Reproduce

Use Python 3.10+, PARI/GP 2.19.1 and the repository's pinned Lean 4.30.0. Run from the repository root.

```sh
sh research/signed/check.sh "$(command -v gp)"
sh research/signed/check.sh "$(command -v gp)" --full
```

The first command recomputes the reflection and finite Lean inputs, checks both transcripts against each other and runs the independent Python atlas audit. The second additionally rebuilds the full rank scan, the height and signed series calculations, and the $E_{323}$ contact table through layer ten. It requests up to 2048 MB of PARI stack and can take several minutes. See [the claim register](../CONJECTURES.md) for the scope of each assertion.
