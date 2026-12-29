# RR20 · Which observations occur in optimal supports?

[Full incidence table](incidence.tsv) · [Law](law/README.md) ·
[Independent audit](review/README.md) · [Lean](formal/README.md) ·
[Chapter assessment](../ASSESSMENT.md)

Base `f8bfc1a581b2e909797c7835fd0973cfd2b60c07`. The [forecast](forecast.md)
`fe9ce21` preceded the [count](count.py) `3ebb10a`. Take each of the
[RR19](../rr19/README.md) 2,008,846,980 distinct optimal 37-site supports
of three independent quotient tests once. A change of basis, witness
order or repeated input history contributes no extra weight.
The TSV gives the [RR8](../rr8/image/README.md) 30-trit key as text,
depth, grid or residual piece and number of supports containing the key.

| Sites | Supports per site | Fraction | Sites per optimum |
|---:|---:|---:|---:|
| 26,244 | 1,071,630 | 7/13,122 | 14 |
| 42 | 382,637,520 | 4/21 | 8 |
| 36 | 558,013,050 | 5/18 | 10 |
| 6 | 1,674,039,150 | 5/6 | 5 |
| 48 | 0 | 0 | 0 |

Uniform grid incidence and absence of mandatory sites survived the
forecast. The predicted zero set was too small. All 36 observations at
32814 are absent, as are 12 at 32832. The other 12 at 32832 occur in
4/21 of supports. Depth alone also fails at 32805 and 32856.
At 32856 every optimum takes five of the six opposite-sign sites,
while each equal-sign site occurs with probability 4/21.
The [coordinate rule](law/README.md) explains these splits.

## Counting and cross-checks

The [counter](count.py) reads 122,472 RR18 keys, reconstructs the
40,824 distinct residual sets once and weights each by all three
allocations. Each allocation gives 4,374 line sets with six completions
when the three triple signs sum to zero in the field, three otherwise.
Weighting residual sets uniformly would lose this distinction.

For a grid site fix its cell $(x,D,q)$. In the [RR19 placement rule](../rr19/cells/README.md)
sum over the two signs j, the three offsets and the allowed triple
placements for each allocation and sign sum. Exactly one choice of
the six transverse trits meets the site in a matching cell. Over the
three common shifts a pair hits twice and a triple three times.
This counts all extensions without listing two billion supports.

Astra's symmetry and omission argument gives the same answer key by
key. The witness audit independently recovers 153,090 placements and
also checks 52,488 transported examples. Both computations stay within
the forecast budget. Grid and residual sums are 28,123,857,720 and
46,203,480,540, respectively 14 and 23 times the support count.
Lean proves the double count, conditional grid frequency, weighted
sign balance and numerical checks. The classification relies on the
finite research results through RR19.

Run `bash research/chapter19/rr20/replay.sh` from the repository root.
