# Prime triples with a prescribed cube factor

Fix any prime $\ell>5$ with $\ell\equiv5\bmod8$. Infinitely many $m,n>0$ with $(n,6\ell)=1$, $m\equiv7\bmod8$ give three distinct primes greater than 5, different from $\ell$,
$$
 p=m/\ell^3,\qquad q=(m+16n^2)/729,\qquad r=(m+25n^2)/72.
$$

This is the prime input for the [rank-two construction](README.md#an-infinite-rank-two-family). Ordinary prime progressions with equal coefficients on the free variable cannot simply be invoked after these three different divisions. Here is a derivation using [Matthiesen, Teräväinen and Wang, Propositions 3.1 and 4.6](https://arxiv.org/pdf/2405.12190). The constants and the threshold for the count can depend on the **fixed** prime $\ell$.

## Passing to the sieve model

Use $1\le n\le X$, $1\le m\le X^2$ with integer $X$ large. Insert the indicator $(n,6\ell)=1$ as the allowed weight on the shift parameter. For $(c_i,d_i)=(0,\ell^3),(16,729),(25,72)$ put
$$
 f_i(y)=\mathbf1_{1\le y\le H_i,\ d_i\mid y}\,\Lambda(y/d_i),
 \qquad H_0=X^2,\quad H_1=H_2=26X^2 .
$$
Take the product at $y=m+c_i n^2$, summing over $m\in\mathbf Z$. For odd $n$, integrality of the last argument after division already enforces $m\equiv7\bmod8$.

Let $w=\exp((\log X)^{1/20})$. Replace $\Lambda$ in all three functions by the common Siegel model of [Definition 4.4](https://arxiv.org/pdf/2405.12190#page=10),
$$
 \Lambda_w^*(z)=\prod_{t\le w,\ t\ {\rm prime}}
 \frac{\mathbf1_{t\nmid z}}{1-1/t}\cdot(1-\chi(z)z^{\beta-1}),
 \qquad z>0 .
$$
Here $\chi$ is zero in the absence of an exceptional character. Otherwise it is primitive real of conductor $D\le w$ with a real zero $\beta$ as specified there. In either case the weight is nonnegative and $O(\log X)$ by Mertens.

The change in the sum divided by $X^3$ is $O_A((\log X)^{-A})$ for every fixed $A$. To see this, telescope one function at a time. Translate $m$ for each $n$ to make one of the unchanged arguments the origin. The other shifts are constant multiples of $n^2$ with different nonzero coefficients. Place the difference last. Thus [Proposition 3.1](https://arxiv.org/pdf/2405.12190#page=6) applies with a fixed sufficiently large support constant and bounded coefficients, after dividing all three functions by $C\log X$. Its right side costs a fixed power of the Gowers norm plus a power saving in $X$. For each required fixed order $s$, the **unnormalized** $U^s(\mathbf Z)$ norm of the difference extended by zero equals that of
$$
 (\Lambda-\Lambda_w^*)\mathbf1_{[1,\lfloor H_i/d_i\rfloor]} .
$$
Indeed for every contributing cube, its base and all steps are divisible by $d_i$, by considering the base and its neighbors. Scaling gives a bijection. The interval normalization costs a bounded factor. [Proposition 4.6](https://arxiv.org/pdf/2405.12190#page=12) gives $O_s(\exp(-(\log w)^{c_s}))$ on each of the three intervals since their lengths are comparable to $X^2$. This absorbs every fixed power of logarithm.

## A positive lower bound even with an exceptional character

We give the details to avoid assuming an ineffective term in the model is negligible. Take $D=1$ when $\chi=0$. Otherwise $D$ tends to infinity along exceptional scales since finitely many fixed real characters have zeros bounded away from 1. Its odd part is squarefree and its 2-part divides 8. We impose congruences modulo
$$
 B=64\cdot3^7\ell^4\prod_{t\mid D,\ t\nmid6\ell}t
$$
where the product is over primes. Thus $B=X^{o(1)}$. Use $n$ coprime to $B$, leaving a proportion $\gg 1/\log w$ by Mertens and counting complete periods.

For each such $n$ impose on $m$
$$
 m\equiv8-25n^2\bmod16,\quad m\equiv729-16n^2\bmod3^7,\quad
 m\equiv\ell^3\bmod\ell^4 .
$$
These make the divisions integral with all three quotients units at $2,3,\ell$. At 2 choose any one lift of the displayed residue to modulus 64 to fix all the unit residues modulo 8 after division by 72. At each remaining $t\mid D$ avoid at most three residues of $m$ to keep all arguments units.

If exceptional, reserve the largest prime $t_0\mid D$ until last. It tends to infinity and eventually avoids $2,3,5,\ell$. At $t_0$ the local character is quadratic. We can prescribe the three signs so that all three **global** character values are $-1$. Indeed the affine functions of $m$ modulo $t_0$ have distinct roots $0,-16n^2,-25n^2$. Expanding the three quadratic sign indicators gives $t_0/8+O(\sqrt{t_0})$ solutions, after excluding roots. The single sums vanish, pair sums have absolute value one and the triple sum is bounded by $2\sqrt{t_0}$ by Hasse's bound on the nonsingular cubic. Thus a positive proportion survives at this prime. By CRT the permitted $m$ classes modulo $B$ have proportion $\gg_\ell(\log w)^{-3}$, using $\prod_{5\le t\le w}(1-3/t)\gg(\log w)^{-3}$ over primes. Each character multiplier is at least one on these classes.

Finally sieve the remaining primes $t\le w$, $t\nmid B$ in each such class. At most three residues are forbidden at each. For clarity, truncate inclusion-exclusion at the first odd integer $J\ge(\log\log X)^2$. This gives a lower bound. Replacing counts by densities costs at most $(1+3w)^{J+1}=X^{o(1)}$ per class, whereas the class size is $X^{2-o(1)}$. In the product of densities the discarded tail has absolute value bounded by
$$
 \sum_{j>J}\frac{(3\sum_{t\le w,\ t\ {\rm prime}}1/t)^j}{j!}
 =o((\log w)^{-3}).
$$
The product is itself $\gg(\log w)^{-3}$. This proves a lower bound $\gg_\ell X^3(\log w)^{-7}$ for the model sum, since every surviving local weight is at least one. The replacement error is smaller.

A higher prime power in any slot accounts for $O(X^2\log X)$ pairs before weighting, by counting such powers through $26X^2$ for each $n$. Fixed small primes and $\ell$ account for $O_\ell(X)$ pairs. Equality of any two quotients determines at most one $m$ per $n$. Even with three logarithmic weights these exceptions cannot exhaust the lower bound. This proves the assertion and gives infinitely many distinct tuples. The argument does not require an estimate uniform in $\ell$.
