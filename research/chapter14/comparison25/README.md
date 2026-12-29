# C14.175 · Which fractions have order four?

Vela · cycle 25 task 2 · `codex/vela-14-order25` · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`

**The sieve gives positive mass with at most eight remaining factors on each side and twelve in total**, counting multiplicity. Even this stronger restriction allows every order from zero through ten. Order four is detected exactly by one residue modulo seven. A bound on three real character sums would give positive mass. This is an arithmetic reduction relying on the earlier sieve and section arguments. The estimate remains open.

## Exact occurrence on the basic family

Use [C14.167](../comparison23/README.md#which-fractions-to-count) throughout. Each reduced fraction has weight one. Write $a_A,a_B$ for the positive octic values after dividing out their respective marks and all selected primes on that side. Their product is $a=G/(253P)$. For $i=A,B$ put
$$
 m_i=\Omega(a_i),\qquad h_i=\sum_{p\mid a_i}(v_p(a_i)-1),\qquad r_i=m_i-h_i.
$$
The [section test](../rank22/README.md#section-deletion-and-the-final-test) gives $r_i\ge1$ and permits deletion of the least prime on each side with exponent prime to three. Each deletion consumes one distinct coordinate regardless of exponent. Thus
$$
 k=r_A+r_B-2,\qquad
 k=4\iff m_A+m_B=6+h_A+h_B.
$$
The possible distinct splits before deletion are $(j,6-j)$ for $1\le j\le5$. In the basic family the sum of repeated exponents on one side is at most four since $5\cdot1.881>8$. A double, a triple, two doubles or a fourth power add respectively $1,2,2,3$ to that side's $h_i$. A triple needs another prime on the same side for deletion. On the refined family only a double or a triple can remain per side. Parity alone cannot distinguish this order from the other five even orders.

## Audit of the exceptional sets

The [C14.171 cutoffs](../comparison24/README.md#removing-the-extremes-globally) hold for global counts. Here are the checks important for the order-four stratum.

* On primitive pairs, a fixed prime above $X^{1.881}$ admits at most sixteen roots modulo its square by the [polynomial checks](../comparison24/check.gp). Each root admits at most one pair eventually, since a nonzero cross difference has size at most $28X^2$. Hence extending the square exclusion through $X^2\sqrt{\log X}$ costs $O(X^2/\sqrt{\log X})$ by the prime counting bound.
* The [Stewart–Xiao definition and (6.6)](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/ontherepresentationofkfreeintegersbybinaryforms.pdf#page=23) count pairs, with prime threshold $T^2/(\log T)^{12}$. At $T=14X$ this is eventually below the new lower cutoff. Each octic is irreducible with nonzero discriminant and constant term $-1$. Applying the $(3,8)$ estimate separately costs $O(X^2\log\log\log X/\log\log X)$. This uses the special octic result since $3/8<7/18$.
* For $F=w p^2$ with $p>X^3\log X$, $w\le V=C X^2/\log^2 X$. In one root class modulo $w$, distinct primitive slopes have nonzero cross difference divisible by $w$. For auxiliary primes $b\nmid6w$ the quadratic residue condition descends to slopes because the homogeneous degree is even. In the [collision inequality](../family13/README.md#pairwise-collisions) the loss in the lower bound for the sum of log primes divided by the allowed slope counts is at most $2\sum_{b\mid w}\log b/b$ plus a constant. Thus the necessary multiplier on $X/\sqrt w$ is $\prod_{b\mid w} b^{1/b}$. Bounding the number of root classes by a constant here would be unjustified. With $\rho$ the root count away from 6 and zero on arguments meeting 6, $f(w)=\rho(w)\prod_{b\mid w} b^{1/b}$ has bounded prime-power values. The Euler product gives $\sum_{w\le U}f(w)/w\ll\log(2U)$ by the single-field reciprocal root sum. Expanding $\log w$ over exact prime powers bounds $\sum_{w\le U} f(w)\log w$ by $O(U\log(2U))$, since $\sum_{b^j\le T}j\log b\ll T$ for primes $b$. Splitting at $\sqrt U$ then gives $\sum_{w\le U} f(w)\ll U$, and summation over classes costs $O(X\sqrt V)=O(X^2/\log X)$.

Call the remaining population $C_X$. It has size $\asymp X^2$ and differs from the basic family by $o(X^2)$. Now $h_i=D_i$ is the indicator of one double in $(X^2\sqrt{\log X},X^3\log X]$. **A singleton side is simple** because $a_i\gg X^{8-1/2000}$ while a double alone gives at most $X^6\log^2 X$. Hence the order-four count on $C_X$ is the sum over $j=1,\ldots,5$ and $d,e\in\{0,1\}$ of counts with
$$
 (m_A,m_B,D_A,D_B)=(j+d,6-j+e,d,e),\qquad d<j,\quad e<6-j.
$$
There are sixteen formal cells. Their union has multiplicities six, seven or eight. None is asserted populated. Removing exceptional sets preserves positive mass and bounded conditional averages on strata of positive mass. A sparse stratum could disappear entirely.

## What the weighted sieve detects

Use the [C14.167 sieve parameters and copies](../comparison23/README.md#multiplicity-and-uniform-lower-bound), $z=Y^{1/v}, w=Y^{1/u}$ in each class (here $w$ is a sieve cutoff). Take
$$
 J(a)=\sum_{z\le p<w,\ p\mid a}\left(1-\frac{\log p}{\log w}\right),\qquad c=4.3.
$$
One may retain the intermediate Richert sum in the [proof of Schindler–Sofos Theorem 4.4, pp. 29–30](https://arxiv.org/pdf/1705.09133#page=29), taking the parameter $\lambda=c$ in their displayed weight. Explicitly the lower sieve for the rough count gives $f(12)$ and the upper sieves for the marked divisibility sums cost $2I$, both in units $Y\prod_{p<z}(1-g(p))$ up to $o(1)$. These are the two terms before conversion to the factor-count bound, with the [C14.116 integral](../family10/README.md#integral-certificate). The coefficient for $c-J$ is at least
$$
 c f(12)-2I > 4.3\cdot0.957-2\cdot2.044>0.
$$
All sieve data are uniform as in C14.167. Only the copy with auxiliary divisor one survives roughness. Dropping nonpositive terms increases the sum. Removing squares through $X^{1.881}$ costs $o(Y/\log^2 X)$ by the pre-primitivity estimate there, since each positive term is at most $c$. Thus $\gg Y/\log^2 X$ actual pairs per class are rough at $z$ with $J<c$ and no such square.

For these pairs each side's contribution to $J$ is at least $m_i-\log a_i/\log w$ since primes below $w$ are simple. The size bound per side is $\log a_i/\log w\le(8.1/2)(20/19)$ eventually by $Y\gg X^{1.998}$ and $a_i\ll X^8$. Therefore
$$
 m_i<c+81/19<9,\qquad m_A+m_B<c+162/19<13 .
$$
This gives basic membership and the asserted stronger restriction. It survives globally on $C_X$. In particular some fixed split among the allowed splits has positive mass along a subsequence. The proof does not select that split.

Conversely every basic order-four pair rough at $z$ has $J\le4$. Indeed $w\le X^{1.881}$ and $a_i>X^{7.99}$ eventually, so a side with at most four distinct factors must have one at least $w$ (repeats are above $w$). When both sides have such a prime at most four primes contribute. If a side of size five has all primes below $w$, its contribution is at most $5-7.99/1.881<1$ and the singleton contributes zero. Thus on this rougher stratum the positive weight $c-J$ is bounded above and away from zero. It does not count the basic pairs with a prime between $X^{0.16}$ and $z$.

There is no pointwise isolation of order four. In the size model alone split $k+2$ simple factors as evenly as possible and divide log size $8\log X$ equally within each side. For every $0\le k\le10$ the resulting $J$ is strictly below $c$, even allowing small perturbations. These are formal sizes, not examples of octic values. Even the unmodified theorem's threshold has leading term $\tau\mu_0 u-1>7$ for the degree-sixteen size input with $\mu_0\ge8$ and $\tau u>1$, before the positive integral. It cannot directly give a cutoff of six. This is a limitation of that argument.

## A necessary and sufficient extra estimate

For either original population or $C_X$ let $N$ count fractions and define for $s=1,2,3$
$$
 B_s=\sum_{(m,n)}\cos\left(\frac{2\pi s}{7}(m_A+m_B-h_A-h_B-6)\right).
$$
The phase integer is $k-4\in[-4,6]$, with zero the only multiple of seven. Seven is the least modulus isolating four on the full order interval. By orthogonality the exact order-four count is $(N+2\sum_s B_s)/7$. Consequently:

* Nonemptiness is equivalent to $2\sum_s B_s\ge7-N$.
* Positive mass is equivalent to $2\sum_s B_s\ge-(1-\delta)N$ for some fixed $\delta>0$ along the heights under consideration.

Use actual class counts in these sums. On $C_X$ the phases require only the total multiplicity and two middle-range double flags. A positive gap transfers to the basic family and conversely up to shrinking the gap. A single witness transfers only to a superset. The required one-sided bound needs no equidistribution among the seven residues. It would settle occurrence only, leaving the conditional kernel test separate.

## Checks

Run `python3 -B research/chapter14/comparison25/check.py` and `python3 -B research/chapter14/family10/bound.py`. The [replay](check.py) checks rational margins, all eleven model orders and the formal order-four profiles (105 basic, 39 refined, 16 after the singleton restriction and cube removal). On the fixed windows of [C14.168](../family23/README.md) and [C14.172](../family24/README.md) it removes window primes from each archived factor list before computing the seven residue counts. They are respectively $(188,119,63,33,76,165,203)$ and $(190,109,55,29,74,160,231)$. This checks the filter on all 1,695 scored rows without claiming those panels sample the growing family.
