# Cycle 19 · Task 2 · Prime-count errors between pairs and within roots

Vela · `codex/vela-14-errors19` · base `7cdce93296cfdcdda6d155769062822e25d3fe10`

**C14.151.** At numerator bound 20 billion the rank-four hit share differs from the progression-weighted share by **−1.352 percentage points** for $n=13$ and **+1.355 points** for $n=103$. The between-pair contributions have opposite signs. Within each pair, root choice contributes +0.285 and +1.030 points respectively. These are finite decompositions. No independence of histories is assumed.

## Counts and normalization

Use the [C14.147 windows](../comparison18/README.md#what-was-counted) unchanged. A history $i$ specifies one unordered pair $g=(b,c)$ and one B root at each prime. Let $a_i$ indicate obstruction rank four on $(11,23,b,c)$ and $y_i$ count simultaneous prime hits. Define
$$
\mu_i=C_n R_bR_c\sum_{m\in i}\frac1{\log p(m)\log q(m)},\qquad
R_b=\frac{b-1}{b-2r_b}
$$
using the exact trial progression through the bound, all trials before primality screening, and $r_b$ B roots modulo $b$. The factors follow [C14.139](../comparison16/README.md#progression-and-all-local-factors). This discrete version of the conjectural main term accounts for unequal lengths, the residual quotient sizes and local densities.

Write $M=\sum\mu_i$, $Y=\sum y_i$, $p_*=\sum a_i\mu_i/M$, $Y_4=\sum a_i y_i$ and $\alpha=Y/M$. Use $M_g,Y_g,p_g,Y_{4g}$ for the same quantities within a pair. Then
$$
\begin{aligned}
Y_4-p_*M &= p_*(Y-M)+B+W,\\
B&=\sum_g(p_g-p_*)(Y_g-\alpha M_g),\\
W&=\sum_g(Y_{4g}-p_gY_g).
\end{aligned}
$$
Indeed adding $p_g Y_g$ and subtracting it within each pair gives the identity since $\sum_g(p_g-p_*)M_g=0$. Thus the observed share minus $p_*$ equals $(B+W)/Y$. Both signed terms are unchanged by **any common rescaling** of $\mu_i$ within a window.

| $n$ | Bound, billions | $M$ | $Y$ | $p_*M$ | $Y_4$ | Overall $p_*(Y-M)$ | Between $B$ | Within $W$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 3 | 121.10 | 128 | 80.19 | 75 | +4.57 | −10.27 | +0.51 |
| 13 | 20 | 675.48 | 706 | 447.33 | 458 | +20.21 | −11.56 | +2.01 |
| 103 | 3 | 43.34 | 47 | 28.70 | 26 | +2.42 | −2.88 | −2.24 |
| 103 | 20 | 241.61 | 219 | 160.00 | 148 | −14.97 | +0.71 | +2.26 |

Only six of 28 pairs permit both rank outcomes. They pair 61 with one of 47, 71, 83, 107, 131 and 167. Each has 12 of 16 roots giving rank four, though $p_g$ need not be exactly $3/4$. At $n=13$ and 20 billion the pair $(59,61)$ has no full-rank roots and contributes $-7.90$ to $B$. For the same window $(61,83)$ contributes $+6.00$ to $W$ while $(47,61)$ contributes $-4.50$. The [report](report.py) prints every pair separately.

## How much variation aligns with rank?

Give history $i$ mass $\mu_i$ and set $z_i=y_i/\mu_i$, $z_g=Y_g/M_g$. Then
$$
\sum_i\mu_i(z_i-\alpha)^2
=\underbrace{\sum_g M_g(z_g-\alpha)^2}_{V_B}
+\underbrace{\sum_g\sum_{i\in g}\mu_i(z_i-z_g)^2}_{V_W}.
$$
The cross term vanishes by the weighted mean definition. The same split for $a_i$ gives $R_B=\sum_g M_g(p_g-p_*)^2$ and $R_W=\sum_g M_gp_g(1-p_g)$. The corresponding cross products are precisely $B,W$. The squared projection fractions below give the shares of the two squared errors explained by a linear fit to their respective centered rank indicators. They are descriptive and scale invariant.

| $n$ | Billions | $V_B$ | $V_W$ | $100B^2/(V_BR_B)$ | $100W^2/(V_WR_W)$ |
|---:|---:|---:|---:|---:|---:|
| 13 | 3 | 30.48 | 180.95 | 24.12% | 0.011% |
| 13 | 20 | 34.12 | 189.67 | 4.89% | 0.030% |
| 103 | 3 | 28.58 | 186.08 | 5.65% | 0.593% |
| 103 | 20 | 13.62 | 161.54 | 0.13% | 0.124% |

## Absolute scale

For clarity the absolute forecasts use an independently computed baseline $C_n$ instead of fitting the total. Set $K=\mathbf Q[x]/(x^8-54x^4+648x^2-243)$, the reciprocal B field. Away from 2 and 3 its degree-one prime count is $r_\ell$ by the discriminant and reciprocal identities. Write $f_v$ for residue degrees at every prime, including ramified ones, and $\kappa$ for the residue of $\zeta_K$ at one. With $\nu_\ell=0$ at 2, 3, $\nu_\ell=1$ at 11, 23 and $n$, and $\nu_\ell=2r_\ell$ elsewhere,
$$
C_n=\kappa^{-2}\prod_\ell (1-\nu_\ell/\ell)
\prod_{v\mid\ell}(1-\ell^{-f_v})^{-2}.
$$
This multiplies each original normalized factor by the square of the local $\zeta_K/\zeta$ factor. The latter ratio product tends to $\kappa$ before squaring. Indeed the linear log terms $(r_\ell-1)/\ell$ converge by [fixed-field Chebotarev](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5) and partial summation, since the mean fixed-point count of the transitive action is one. The higher terms converge absolutely, so taking the limit from real arguments above one gives the ordinary prime-ordered product.

Use the [analytic class number formula](https://www.mit.edu/~anser/files/18_785.pdf#page=93) with signature $(2,3)$, class number one, two roots of unity and discriminant $-143327232$. The [baseline script](baseline.gp) certifies class data and multiplies through $10^6$. For larger primes the absolute log term is at most $150/\ell^2$. After cancellation of the linear terms, the first factor costs at most $128/(\ell^2(1-16/\ell))$ by the logarithm series. The degree-one and higher-degree factors each cost at most $8/(\ell^2(1-1/\ell))$. Thus the log truncation error is at most 0.00015. The truncated values are $35.6157656$ and $38.2091466$ respectively. Arithmetic with logs and regulators is numerical. Absolute predictions are rounded using these truncations, and the tail bound does not certify the last displayed digits.

## A sufficient one-sided estimate

Along a family with $p_*\ge p_0>0$, suppose $Y\ge cM$ for some fixed $c>0$ and
$$
B+W\ge -(p_0-\eta)Y,\qquad 0<\eta<p_0 .
$$
Then $Y_4\ge\eta Y\ge c\eta M$. It suffices, for example, to bound $\sqrt{V_BR_B}+\sqrt{V_WR_W}$ by $(p_0-\eta)Y$ by Cauchy–Schwarz. The signed condition allows substantially more cancellation. The identities also apply to a weighted sample by multiplying both $y_i$ and $\mu_i$ by the same positive history weight at the outset.

Under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test), these successful exact-support hits give rational rank two. Transferring positive mass to distinct inputs requires uniqueness as here or a multiplicity bound. The two windows at a given denominator are nested. They do not supply a lower bound for total prime hits or a one-sided rank correlation estimate uniform in the lift target, sampled primes and changing progression lengths. The [C14.147 expansion](../comparison18/README.md#first-correction-and-uniformity) controls only the weights. Its coefficient follows by averaging the linear correction $-2\log(m/M_{\rm height})-(\alpha_A+\alpha_B)/8$ over the progression, where $\alpha_A,\alpha_B$ are the two leading log constants there. The average of the first term tends to two and the remaining history dependence for these fixed marks is $\log(bc)/8$. No prime-count estimate enters that computation. C14.70 stays open.

## Replay

From the repository root run

```sh
dir=research/chapter14/comparison19
gp -fq -s 512M "$dir/baseline.gp"
python3 "$dir/report.py"
gp -fq -s 512M "$dir/scan.gp" | sed -n 's/^ROW,//p' | diff - "$dir/roots.csv"
```

The [392 rows](roots.csv) from [the independent scan](scan.gp) have columns $n,b,c,r_b',r_c'$, minor rank, then trials, unscaled log sum and hits at each bound in increasing order. Primes are screened and then proved with `isprime`. GP checks distinct numerator hits within each denominator, primitive ratios, and the exact lifting valuation. Reduced fractions at different denominators are distinct. A trial may appear in several histories. The report checks the complete root sets, all four archived trial and hit counts by rank, the share comparisons and the variance decompositions. It reproduces the C14.147 shares to the displayed precision. The long replay compares GP text at its default precision.
