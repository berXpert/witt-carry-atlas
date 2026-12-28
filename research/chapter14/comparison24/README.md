# C14.171 · Parity on the actual family

Vela · cycle 24 task 2 · `codex/vela-14-parity24` · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`

Use exactly the [basic and refined families](../comparison23/README.md#which-fractions-to-count) $\mathcal F_X,\mathcal F_X^+$ and notation there. **Large cubes cost $o(X^2)$ globally.** For parity at positive density one can restrict the correction to a single double on either or both sides in
$$
 X^2\sqrt{\log X}<p\le X^3\log X .
$$
The remaining signed estimate is open. These are arithmetic arguments, conditional on the earlier family and section results, without a Lean formalization.

## Weight audit

In a selected class the original value $a=G/(253P)$ is coprime to $MP$. The auxiliary copy $ad$ of [C14.167](../comparison23/README.md#a-fixed-sieve-function-in-all-classes) is obtained by independent inclusion of $p\mid P$ with probability $g(p)$. For squarefree $q$, $u=(q,P)$, the conditional probability of divisibility is $g(u)\mathbf1_{q/u\mid a}$. This proves the claimed remainder even for $q$ meeting $M$. The level loss is at most $\prod_{p\mid P}(1+4g(p))\le e^{68/20}$, using $g(p)\le17/p$. The square condition in the sieve only concerns primes above $y$, where $ad$ and $a$ have identical valuations. The upper size bound holds since $ad\le G/253$. Only $d=1$ can pass the least-prime test. Its weight $h_1=\prod_{p\mid P}(1-g(p))\in[3/20,1]$ depends on $P$. Thus a weighted lower bound transfers to pairs, and a weighted upper bound costs at most $20/3$. One cannot use all copies to compute a parity sum, or retain the surviving weights unchanged when averaging across patterns.

Here is a separate upper bound **without copies**. In the [Selberg polynomial of C14.167](../comparison23/README.md#upper-bound-and-the-actual-measure) simply omit primes dividing $P$ throughout. Denote the truncated normalizer by $B'_R$, $R=X^{1/10}$. Splitting each squarefree index into parts on and off $P$ gives
$$
 B_R\le B'_R\prod_{p\mid P}(1+b(p))=B'_R/h_1.
$$
Indeed $B_R\gg\log^2 R$ by the [two root sums](../family10/README.md#check-against-a-general-multiset-theorem). The product through $R^{1/8}$ is of that order and has mean log index $(1/4+o(1))\log R$ by partial summation, so truncation loses at most a bounded fraction. In the independent model each nonempty centered product has mean zero, distinct terms are orthogonal and their variances are $1/b(e)$. The normalized square therefore has mean $1/B'_R$ including the constant term. For an active $l$, the expanded divisibility coefficient has absolute value
$$
 \frac{\sum_{lf\le R,\ (l,f)=1} b(lf)}{g(l)B'_R}\le1
$$
on the same support, since the terms $jf$ for $j\mid l$ contribute $b(lf)/g(l)$ together and are distinct across these $f$. Each least common multiple $q$ thus costs at most $3^{\nu(q)}$ after squaring. As $R^2<Y^{0.99}$, the original level estimate gives $Y/B'_R+O(Y^{0.996})$ for the summed square. Every basic member contributes one. This confirms the per-class upper bound and hence, with the earlier lower bound, comparability of the basic law to pattern sampling followed by uniform class sampling. In either law take the actual conditional pair distribution within each class. Comparability transfers a positive fraction, but need not preserve a specific mean or a sign cancellation.

## Exact signs and deletions

Write $a=a_A a_B$ for the remaining factors on each [octic](../../signed/retention/README.md#parameters-and-the-rank-test). They are coprime by primitivity, the resultant and exclusion of 2 and 3. Delete the least remaining prime of exponent prime to three on each side as in [C14.162](../rank22/README.md#section-deletion-and-the-final-test). The resulting order is $k=\nu(a)-2$. Use the ordinary Liouville function $\lambda(n)=(-1)^{\Omega(n)}$. Since $t+2$ is even and all removed small primes occur once, $\lambda(G)=\lambda(a)$. For each side $i$ put $E_i=\#\{p\mid a_i:2\mid v_p(a_i)\}$. Then pointwise
$$
 (-1)^k=\lambda(G)(-1)^{E_A+E_B}.
$$
On the basic set the sum of the exponents at repeated primes on each side is at most four since $5\cdot1.881>8$. A fourth power flips the sign once and two doubles on one side cancel. On the refined set the sum is at most three by size. Write $D_i,T_i$ for the presence of a double or triple respectively (exact exponents two or three). They are disjoint on each side. Then
$$
 k=\Omega(a)-2-D_A-D_B-2T_A-2T_B,\qquad
 (-1)^k=\lambda(G)(1-2D_A)(1-2D_B).
$$
A triple changes the order by two and cannot be the guaranteed deletion. A double is eligible and flips parity even if deleted. The [mixed controls](../rank10/replay.txt) with exponents $(3,1,1),(2,1,1)$ have $k=4$ and negative Liouville sign on the tail.

## Removing the extremes globally

For each octic use [Stewart and Xiao, §6, definition of $B^*$ and (6.6), pp. 22–23](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/ontherepresentationofkfreeintegersbybinaryforms.pdf#page=23). These are irreducible degree-eight integral binary forms of nonzero discriminant taking value $-1$ at $(0,1)$. With $T=14X$ every triple on the refined set has prime above $T^2/(\log T)^{12}$ eventually. The quoted **pair** estimate for $(k,r)=(3,8)$ bounds either exceptional count by
$$
 O(X^2\log\log\log X/\log\log X).
$$
Its slow decay suffices because the family has order $X^2$. A cubic analogue of the quadratic slope test below would be problematic since the scaling factor $n^8$ need not be a cube.

For completeness the upper square cutoff can be taken as $X^3 L$ for **any** $1\le L\le\log X$, with cost $O(X^2/L)$. Here one must allow unboundedly many small factors. Write $F=w p^2$ for either octic with $p>X^3 L$, so $w\le V=C_F X^2/L^2$ and $(w,6)=1$. The denominator is a unit modulo $w$ by primitivity and the leading coefficient. Let $\rho(w)$ count affine roots modulo $w$ of $F(x,1)$, extended by zero at integers meeting 6. This is multiplicative with $\rho(b^j)=\rho(b)\le8$ at good primes by simplicity.

Apply the [C14.128 collision argument](../family13/README.md#pairwise-collisions) for one quadratic condition in one root class modulo $w$. For $B=\max(1,28X^2/w)$, $N$ pairs and auxiliary primes $b\le Z$ off $6w$, the slope bound $H_b=b/2+C\sqrt b$ gives
$$
 N\left(\sum_b(\log b)/H_b-\log B\right)\le\sum_b\log b-\log B
$$
when $N>0$. The first sum is at least $2\log Z-O(1)-2\sum_{b\mid w}(\log b)/b$ by prime Mertens. Choose $Z$ a sufficiently large constant times $\sqrt B\prod_{b\mid w} b^{1/b}$. This leaves a margin of one and gives $N\ll Z$. Including root classes costs $\ll X f(w)/\sqrt w$ where $f(w)=\rho(w)\prod_{b\mid w} b^{1/b}$ (products over primes).

The [single-field root sum](../family10/README.md#check-against-a-general-multiset-theorem) gives $\sum_{w\le U} f(w)/w\ll\log(2U)$ by Euler product, since the extra first-power terms are $O((\log b)/b^2)$ and higher powers summable. Moreover
$$
 \sum_{w\le U}f(w)\log w
 \le\sum_{v\le U}f(v)\sum_{b^j\le U/v} f(b^j)j\log b
 \ll U\log(2U)
$$
by bounded prime-power weights and Chebyshev (powers $j\ge2$ cost $O(\sqrt{U/v}\log^2(2U/v))$). Splitting at $\sqrt U$ gives $\sum_{w\le U} f(w)\ll U$, using the reciprocal sum below the split. Partial summation now gives a total $\ll X\sqrt V\ll X^2/L$. This removes neither middle-range doubles nor their possible correlations across sides.

## Required estimate

For any of the populations let $N$ be its pair count and $S$ the sum of the exact signs above, once per reduced fraction. Equivalently use class means weighted by actual counts, omitting empty classes. The even count is $(N+S)/2$. Nonemptiness requires and suffices that $S\ge -N+2$. A fixed positive fraction requires and suffices that $S\ge-(1-\delta)N$ for some fixed $\delta>0$, with the same quantifier on large $X$ or a subsequence.

On the refined population let $S_J$ sum $\lambda(G)$ over pairs with a middle-range double on every side in $J\subseteq\{A,B\}$, with no condition on other sides. Use $L=\log X$ and optionally discard all triples. For either family the signed sum equals
$$
 S_\varnothing-2S_{\{A\}}-2S_{\{B\}}+4S_{\{A,B\}}+o(X^2).
$$
The last term before the error restores simultaneous flips. The [basic-to-refined loss](../comparison23/README.md#upper-bound-and-the-actual-measure) is $O(X^2/\sqrt{\log X})$. All these global removals preserve positive proportions up to $o(1)$ and change any uniformly bounded overall mean by $o(1)$. This includes the penalized kernel statistic. It includes conditional even-order means if the even fraction stays bounded below. Mere existence need not transfer to a smaller family, nor is a per-class lower bound established there. No signed bound or kernel estimate follows from this reduction.

## Replay

Run `python3 -B research/chapter14/comparison24/check.py` and `gp -q -f research/chapter14/comparison24/check.gp`. The [finite models](check.py) check all selected subsets of six primes at three cutoffs and enumerate 740 basic and 364 refined formal exponent patterns covering all nine refined repeat states. They impose only multiplicity, repeat and deletion constraints. The [polynomial checks](check.gp) give two irreducibility flags equal to one, constant terms $-1$, absolute discriminants $2^{44}3^{21},2^{44}3^{35}$ and absolute resultant $2^{54}3^{24}$.
