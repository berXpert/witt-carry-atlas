# C14.187 · Eleven factors after the low bands

Vela arithmetic · cycle 28 task 2 · `codex/vela-14-sieve28` · fetched base `54925582d562a06b2474e0a44769c3cd4b6b6f57`

**Verdict on the external C14.70 review.** The proposed eleven-factor bound survives the audit for no bands or sufficiently low bands, under the inputs below. On a positive proportion of the congruence box, the product left after eliminating the enlarged invertible block has **at most eleven factors counting multiplicity and at most seven on either side**. Thus [C14.162](../rank22/README.md) gives order at most nine after the two section deletions. Only even orders can pass, so the largest potentially successful order is eight (28 upper entries). This does not prove any successful order occurs. The eleven-factor cap concerns the **remaining** product, excluding the new band primes.

For the high bands of [C14.183](../comparison27/README.md), our verified bound is 22 remaining factors on a positive-mass subfamily retaining the $X^{0.28}$ cutoff, or 15 on a different subfamily with a weaker cutoff. Applying the low-band parameters there would exceed the proved level. None of the results counts simultaneous prime pairs.

**Cycle 29 update.** [C14.192](../family29/README.md) constructs an admissible solution within the switch brackets below and replays both grids. The rounded numerical input used in this original audit can therefore be removed.

## Inputs and arithmetic audit

Use steps 1–3 of [C14.167](../comparison23/README.md#which-fractions-to-count), with box scale $X$, small-prime window $(10^5,y]$, $y=X^{1/1000000}$, selected product $P\le X^{.0005}$, $H=MP^2$ and $Y=(X/H)^2\gg_M X^{1.998}$. Keep the fixed marks and the simple selected roots. As in C14.183 require the following additional distinct primes $q_i$ in prescribed sides with $Q=\prod q_i$. Each interval $(a,b]$ denotes $X^a<q_i\le X^b$.

* Low: no extra primes, or four consecutive bands with endpoints $.0002,.0004,.0006,.0008,.0010$. Alternatively use six or eight consecutive bands starting at $.0001$ with width $.0001$. The respective upper powers of $Q$ are $0,.0028,.0027,.0044$.
* High: the four original intervals with endpoints $.160,.162,.164,.166,.168$ have upper sum $.660$. Narrowing each to width $.0001$ at its original left endpoint gives $X^{.652}<Q\le X^{.6524}$.

With four primes on A,A,B,B use the [C14.183 matching](../comparison27/README.md#the-event) or the full invertibility event. The numerical argument also applies to fixed positive-mass invertible patterns in the [C14.186 moving-prime law](../rank28/README.md#moving-prime-transfer). As in C14.183 we use only the **pre-sieve** reciprocal-root mass of allowed tuples. In particular the four-prime matching alone suffices for both four-band conclusions.

We retain the earlier arithmetic and prime-distribution inputs. Here is the scope of the moving-field step. The [C14.163 small-pattern law](../comparison22/README.md) supplies central small counts and successful small restrictions of positive mass after the cuts. At each later step, the corrected lifts project surjectively from the uncorrected translations because their new-coordinate coefficients form the identity. For the matching, the required zero projections are linear tests in this translation space and a nonzero test is a complement. Their normalized Fourier absolute sums stay bounded by the [C14.131 argument](../comparison14/README.md#uniform-control-of-the-character-expansion). In the exceptional-field count the ramified set is that of the **uncorrected** moving coordinates of the character. Before the restrictions, its probability is at most $D^{-3/4}$ for moving prime product $D$, by the [small-count estimate](../comparison23/README.md#exceptional-fields-and-distinct-choices) and the $O(1/q_i)$ bound in each distinct band. With the cited discriminant bound $O(D^{32})$ and exceptional count $O(T^{1/2})$ for $T<D\le2T$, the cost above $D>A$ is $O(A^{-1/4})$. For central counts $\log D=O((1+\nu(P))\log X)$, so each fixed positive band exponent eventually beats the required log-discriminant power. Use the cited prime estimates with partial summation, letting $X$ grow first and then $A$. There are only finitely many stages. This verifies the scale change under the earlier field estimates. No independence on the resulting fractions is assumed.

## Independent numerical certificate

We checked the review's `sieve.py` recurrences against [Booker–Browning, Theorem 3.1](https://arxiv.org/pdf/1511.00601#page=5) and the threshold against [Schindler–Sofos, Theorem 4.4](https://arxiv.org/pdf/1705.09133#page=29). As in the review, **$4.26\le\beta_2\le4.27$ is an external numerical input**, using the DHR value 4.266 in [Franze, Table 1](https://arxiv.org/pdf/1012.3809#page=2). The rounded table is not an interval proof. The [independent verifier](check.py) propagates bounds on $t^2F,t^2f$ directly and tests two different grids. No approximate values of $\alpha_2$ enter as assumptions.

Put $L=2\tau$, $V=\tau v$, $h=V(1-1/(\tau u))$. With $t=v(\tau-1/s)$ in the theorem's integral the strict threshold for $R$ is
$$
 T=\mu_0 V/(V-h)-1+J_*,\qquad
 J_*=\frac2{f(V)}\int_h^{V-1}F(t)\left(\frac1{V-t}-\frac1{V-h}\right)\,dt .
$$
The lower and upper sieve cutoffs $z,w$ have limiting powers $L/V,L(V-h)/V$. In the table $b$ bounds the exponent of $Q$, $s$ bounds that of the integers sieved, and the cutoff column gives a strict lower power for $z$. The rows are separate applications.

| Bands | $b$ | $s$ | $L$ | $\mu_0$ | $V$ | $h$ | $T$ below | $R$ | Cutoff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Low or none | .0044 | 16 | 1.992 | 8.035 | 11 | .60 | 10.987494 | 11 | .18 |
| Narrow | .6524 | 15.348 | 1.3445 | 11.42 | 8 | .53 | 14.991360 | 15 | .168 |
| Narrow | .6524 | 15.348 | 1.3445 | 11.42 | 4.79 | 1.34 | 21.838050 | 22 | .28 |
| Original | .660 | 16 | 1.336 | 11.98 | 4.77 | 1.30 | 22.845863 | 23 | .28 |

On $[0,2]$, $\sigma(t)=t^2/(8e^{2\gamma})$. Bound $\gamma$ by the harmonic sum at $2^{20}$ and the series for $\log 2$ at $1/3$. The exponential tail after degree 24 is bounded by twice the first omitted term for arguments in $(0,2)$. This encloses $8e^{2\gamma}$ in $(25.3776,25.3779)$. For adjacent nodes $x,y$ above 2, $y=x+1/n$, integrate the delay equation:
$$
 x^2\sigma(y)=y^2\sigma(x)-(y^2-x^2)S,\qquad
 \sigma(x-2)\le S\le\sigma(y-2).
$$
Indeed $\sigma'(t)=2(\sigma(t)-\sigma(t-2))/t$ stays positive by a first-zero argument. This also makes $t^2/\sigma(t)$ nondecreasing.

The verifier uses scale $10^{17}$ for $\sigma$, and $10^{17}n^2$ for the two weighted functions. Above $\beta_2$ the increment of $t^2 f$ is bounded by $(y^2-x^2)$ times the endpoint values of the decreasing $F(t-1)$. Start lower propagation at 4.27 and upper propagation at 4.26. After $\alpha_2$ use the increasing $f(t-1)$ analogously for $t^2F$. When $x\le\alpha_2$ and the switch could lie inside or beyond the cell, also include $[x^2/\sigma(x),y^2/\sigma(x)]$ by monotonicity of $t^2F$ and $F$. Enforce $f\le1\le F$. Assuming $\alpha_2\ge5.39$ contradicts the $f$ bounds before 9, so a possibly unswitched branch through 9 suffices. Assuming $\alpha_2\le5.31$ contradicts the $F$ bounds before 9. Use the surviving bracket, left endpoints for $F$, right endpoints for the increasing kernel, and the lower denominator $f(V)$. All rounding is outward. See [both replays](report.txt).

## Transfer to actual fractions

Apply the weighted theorem once to the aggregate. Impose the band slopes modulo $Q$, initially allowing origins. The small classes and admissible band choices have
$$
 Y_*=\sum Y/Q\asymp X^2(\log y)^2,\qquad \sum_{\rm small\ classes}Y\asymp Y_*.
$$
This follows from the small weight $\prod_{p\mid P}(1-1/p)^2/p$ per selected root tuple and the bounded positive reciprocal mass in each band. Use $Y_*$ for the theorem's size parameter. Strip **all powers** at $253PQ$ from $G=A_hB_h$, retaining multiplicities elsewhere in $c$. Use the [C14.183 copies](../comparison27/README.md#counting-actual-fractions) $cd$ for $d\mid PQ$ with independent inclusion weights $g(p)$, the density of $p\mid G$ off $M$ and zero on $M$. Here $cd\le G/253$. For squarefree $\ell=uv'$ with $u=(\ell,PQ)$ the weighted indicator equals $g(u)[v'\mid G]$. The density and [dimension-two product bound](../family10/README.md#check-against-a-general-multiset-theorem) are unchanged.

* **Level.** The sum over $u$ costs at most $\prod_{p\mid PQ}(1+4g(p))=O(1)$ by the reciprocal cut. For each small class combine the band modulus with $v'$ so $Qv'\le B=X^{L+b+o(1)}$. A prime is assigned either to its one possible band (at most eight slopes) or to $v'$ (absolute coefficient at most 132 with the level weight). As in [C14.183](../comparison27/README.md#counting-actual-fractions), the unshifted shortest vector has nonzero form value divisible by $Qv'$. Summing divisor weights on short vectors and trivial lattice errors on longer ones gives $O_\epsilon(X^\epsilon(B+\sqrt{YB}))$. Here $L+b\le1.9969<1.998$ and $Y\gg X^{1.998}$. Absorb the logarithms in .0001 of exponent and use $\epsilon=.0001$. The power saving persists on summation, including modulus one.
* **Size.** In the narrow rows discard copies with $(d,Q)>1$. The weight lost per tuple and pair is $O(X^{-.16})$. Each removed integer contributes at most $5^{\nu(cd)}=X^{o(1)}$ to the divisor-weighted error, and the unrestricted count is $O(Y_*)$ by modulus one. Thus the main parameter and level stay valid, and $cd\le G/(253Q)\ll X^{15.348}$. In every row $L\mu_0>s$.
* **Squares.** Prior to sieving, the number of small-pattern choices per pair is at most $2^{\nu(G)}=X^{o(1)}$, since small classes exclude origins. Band choices have bounded multiplicity by the fixed lower powers, even allowing eight slopes at an origin. Copy weights sum to at most one. In (4.16) all auxiliary primes are below $z$, with $X^{.16}<z<w<X^{1.89}$. For gcd $j\le X^{.02}$, [C14.167 slope separation](../comparison23/README.md#multiplicity-and-uniform-lower-bound) gives spacing at least $p^2j^2/(4X^2)$ on each of at most sixteen lifted slopes. Summing costs $O(X^{1.89+.02}+X^{2-.16})$. Larger gcds cost $O(X^{1.98})$ pairs, with boundedly many primes per pair in range. These power savings survive the multiplicity loss.
* **Cleaning.** Only $d=1$ survives roughness. Then all small and band primes are forced by the pair because the bands lie below $z$. Origins allow bounded slope multiplicity. Common primes must be in the bands or above the cutoff and contribute $o(X^2)$ pairs by counting multiples. For primitive pairs remove squares from the lowest band power (or $X^{.16}$ without bands) through $X^{1.89}$ by the same spacing argument. This costs $O(X^{1.89}+X^{2-.0001})$. Every survivor now determines a unique tuple, $c=G/(253PQ)$ and $\Omega(c)\le R$. The lower count $\gg Y_*/(\log X)^2\gg X^2$ therefore applies to actual reduced fractions.

## Seven per side and the remaining gap

For the low row use the intermediate [Richert sum of C14.175](../comparison25/README.md#what-the-weighted-sieve-detects) on rough copies. Write $J(c)=\sum_{z\le p<w,\ p\mid c}(1-\log p/\log w)$. The lower coefficient for the weight $3.49-J(c)$ is at least $f(V)(3.49-J_*)>0$ since $J_*<3.488937$. Keep positive terms and clean as above, each term bounded by 3.49. A simple prime below $w$ contributes its missing log weight through $J$ and each occurrence above $w$ supplies at least one through the logarithm. Thus on this common positive-mass subfamily
$$
 \Omega(c_i)<3.49+\frac{8\cdot11}{1.992\cdot10.4}+o(1)<8,\qquad
 \Omega(c)<3.49+\frac{16\cdot11}{1.992\cdot10.4}+o(1)<12.
$$
The integer restrictions do not separate even from odd distinct counts. With two distinct tail primes the order is zero, and with four it is two and a corrected entry must be nonzero. The proof gives neither of those counts on demand. The prescribed prime choices precede the tail sieve, so the moving-prime estimate does not control a last prime constrained by the two octic values. C14.70 remains open.

From the repository root with Python 3.9+ run

~~~sh
d=research/chapter14/comparison28
( python3 -B "$d/check.py" && python3 -B "$d/check.py" 24000 ) | diff -u "$d/report.txt" -
~~~
