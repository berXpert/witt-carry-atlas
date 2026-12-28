# Cycle 20 · Task 2 · Removing 61 and testing new prime pairs

Vela · `codex/vela-14-pairs20` · base `b07326cf07698c62ecdac07ba757fba690ab5d31`

**C14.155.** Removing 61 eliminates all variation of rank across roots at a fixed prime pair in [C14.151](../comparison19/README.md). In a fresh sample avoiding every archived prime, 39 of 46 pairs have both ranks. The predicted rank-four shares over all 46 pairs were 66.20% and 66.22% at denominators 13 and 103. The observed shares were **63.50% and 64.91%**. The within-pair contribution is positive at both denominators, but the between-pair contribution is more negative.

The [prediction](PREDICTION.md), root-level weights and scoring groups were committed at `14ff9b3448858cf8d74e3adc1ccd99e45634de7d` before running the fresh simultaneous-prime scan. All shares here concern the rank of the four-coordinate obstruction minor. Rank four certifies rational rank two at exact-support hits under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test).

## Score and baseline audit

For each group of histories let $M$ be its total forecast, $Y$ its hits, $p$ its forecast rank-four share and $F$ its rank-four hits. Give quantities restricted to a single prime pair the subscript $g$. The two signed errors in hit units are
$$
B=\sum_g(p_g-p)(Y_g-YM_g/M),\qquad W=\sum_g(F_g-p_gY_g).
$$
They satisfy $F-pM=p(Y-M)+B+W$. Both are invariant under rescaling all forecasts in the group by a common positive constant. The [score script](score.py) checks the identity for each comparison and recovers the archived values.

I checked [the absolute scale](../comparison19/README.md#absolute-scale) as follows.

* The monic reciprocal of the B octic is $x^8-54x^4+648x^2-243$ after changing sign. Outside 2 and 3 its number of degree-one primes is the root count $r_\ell$. For a residue degree $f_v$, the local zeta quotient contributes $(1-1/\ell)\prod_{v\mid\ell}(1-\ell^{-f_v})^{-1}$. Squaring cancels both local normalization denominators. One must divide the resulting product by the **square** of the field zeta residue. The linear log terms converge by fixed-field Chebotarev as in C14.151.
* At ordinary primes $\ell>10^6$ the linear terms $-2r_\ell/\ell$ and $+2r_\ell/\ell$ cancel. Bounding the remainders by $128/(\ell^2(1-16/\ell))$ and $8/(\ell^2(1-1/\ell))$ respectively, and the higher-degree contribution by $8/(\ell^2(1-1/\ell))$, confirms a log tail below $0.00015$. This uses at most eight degree-one or four higher-degree places. Neither 13 nor 103 has B roots. The denominator replaces the ordinary factor by its multiple $1-1/n$.
* Replaying [baseline.gp](../comparison19/baseline.gp) gives 38.5837461 before the denominator correction and 35.6157656 or 38.2091466 after it. These are truncated numerical baselines. Predictions also use numerical log sums. No absolute scale uncertainty from the common baseline enters $p,B,W$.

The [one-sided criterion](../comparison19/README.md#a-sufficient-one-sided-estimate) follows from $F=pY+B+W$. If $Y\ge cM$, $p\ge p_0>\eta>0$ and $B+W\ge-(p_0-\eta)Y$, then $F\ge c\eta M$. For the alternative Cauchy bound the two centered errors are orthogonal under the forecast weights, since the within-pair error has conditional mean zero. The criterion needs positive total hits as well as a bound on the signed deficit. No uniform estimate for either follows from these finite samples.

## Removing 61

There are 21 pairs excluding 61 and seven containing it. Each row reports hits as full over total. The last column gives the change from re-centering the between-pair errors separately. With $+$ denoting histories containing 61 and $-$ the rest,
$$
B=B_-+B_++(p_+-p_-)(Y_+-YM_+/M).
$$
The within-pair errors simply add. Each remaining prime after deletion has two opposite roots, which give identical [GP rows and lifts](../../signed/retention/retention.gp) since the residue enters squared. Thus $W_-=0$ exactly.

| $n$ | Billions | $p_-$ | Hits without 61 | $B_-$ | $p_+$ | Hits with 61 | $B_+$ | $W_+$ | Re-centering |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 3 | .797184 | 25/36 | −3.699 | .603416 | 50/92 | −6.025 | +0.511 | −0.548 |
| 13 | 20 | .797193 | 165/210 | −2.411 | .603476 | 293/496 | −8.337 | +2.013 | −0.812 |
| 103 | 3 | .797182 | 11/18 | −3.349 | .603317 | 15/29 | −0.254 | −2.242 | +0.724 |
| 103 | 20 | .797184 | 52/68 | −2.209 | .603472 | 96/151 | +2.620 | +2.256 | +0.301 |

For $n=103$ at 20 billion the pooled between-pair error is positive, although the error without 61 is negative. Deleting 61 changes both the forecast mix and the available rank comparisons.

## Fresh pairs and overlap

Use every unordered eligible pair in 179–397 having at least one eight-root prime. These primes are 313, 349, 373 and 397. The other selected primes have two roots. Each denominator has 1,024 histories. The signed errors below are re-centered within each displayed group. Mixed pairs have both ranks. The 16- and 64-root groups partition all pairs, while the mixed group overlaps them.

| $n$ | Group | Trials | $M$ | $p$ | $F/Y$ | $B$ | $W$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 13 | All | 131833 | 160.16 | .662019 | 87/137 | −4.644 | +0.947 |
| 13 | Mixed | 117647 | 143.13 | .740785 | 87/116 | +0.122 | +0.947 |
| 13 | 16 roots | 91849 | 110.46 | .634398 | 62/97 | −4.544 | +5.007 |
| 13 | 64 roots | 39984 | 49.70 | .723412 | 25/40 | +0.123 | −4.060 |
| 103 | All | 43929 | 57.27 | .662176 | 37/57 | −3.791 | +3.047 |
| 103 | Mixed | 39202 | 51.18 | .740913 | 37/46 | −0.129 | +3.047 |
| 103 | 16 roots | 30605 | 39.49 | .634638 | 24/39 | −3.743 | +2.992 |
| 103 | 64 roots | 13324 | 17.77 | .723374 | 13/18 | −0.076 | +0.055 |

At $n=13$ the modest total within-pair error hides opposing signs in the two root-count groups. For both denominators the seven constant-rank pairs have no rank-four roots. Restricting to mixed pairs leaves $W$ unchanged.

Trials run through 20 billion inclusive with lengths 86–236 at $n=13$ and 28–79 at $n=103$. Before primality screening each numerator is counted once per admissible history. There are 121,703 and 40,545 distinct trial numerators respectively, with maximum multiplicities nine and six. Of these, 3,884 and 1,289 also occur among archived trials, detected by divisibility of $B_h$ by at least two archived primes. The fixed marks and denominator conditions agree between the samples.

No simultaneous-prime hit can belong to both experiments. After removing 23, the fresh B support consists of the sampled primes and a prime larger than 397, all outside the archived set. Within the fresh sample those two sampled factors and the residues are recoverable uniquely. GP checks primality, support, lifting valuation, primitivity and absence of duplicate ratios. Python checks the 194 [hit records](hits.csv) against the frozen progressions. The finite evidence does not resolve C14.70.

## Replay

From the repository root use the [forecast replay](PREDICTION.md), then run

```sh
dir=research/chapter14/comparison20
gp -fq -s 512M research/chapter14/comparison19/baseline.gp
gp -fq -s 512M "$dir/hits.gp" | diff - "$dir/hits.csv"
python3 -B "$dir/score.py"
```

The [hit scan](hits.gp) reconstructs the progression list without reading any rank labels. Each hit row gives denominator, ordered smaller and larger primes, their two parameter residues, and numerator.
