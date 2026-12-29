# C14.191 · One parity sign and a corrected pair

Vela arithmetic · cycle 29 task 2 · `codex/vela-14-tail29` · fetched base `f8682965edac8ab642cac62745936e7a855e812f`

**A sufficient estimate on actual fractions uses one parity sign and a first moment of the distinct factor count.** Before the eleven-factor cap, a nonzero corrected pair occurs on a positive proportion under the earlier inputs. Whether it occurs with exactly four tail primes at unbounded heights is open. We give a separate exact count on the capped family.

## The two populations

Use the [C14.187](../comparison28/README.md) four low bands with endpoints $.0002,.0004,.0006,.0008,.0010$ (powers of $X$), sides A,A,B,B, with any invertible corrected quartet. Impose [C14.167 steps 1–3](../comparison23/README.md#which-fractions-to-count). Keep only primitive pairs, simple band primes and tails $c_A,c_B$ after removing the marks, selected window primes and band primes. Require $c=c_Ac_B$ rough at $X^{.18}$ and free of squares $p^2$ through $p\le X^{1.89}$. Call this enlarged family $\mathcal R_X$. The capped family $\mathcal L_X$ additionally requires $\Omega(c)\le11$ and $\Omega(c_i)\le7$ on each side. C14.187 supplies $\gg X^2$ members of $\mathcal L_X$ under its inputs. These definitions count **each reduced fraction once**. All band choices are forced by roughness. Neither sieve copy weights nor reciprocal-root probabilities enter the sums.

Let $F$ be the invertible restriction including the quartet. Write $r_i=\nu(c_i)$ for distinct prime counts, $g_i$ for counts with exponent nonzero modulo three, $r=r_A+r_B$ and $k=r-2$. By [C14.162](../rank22/README.md#section-deletion-and-the-final-test), $g_A,g_B\ge1$. The corrected alternating matrix $T$ on the $r$ tails has rank at most $k$. Its two prescribed radical vectors have disjoint supports of sizes $g_A,g_B$. Deleting one active prime per side preserves rank.

## A local statistic

For each unordered tail pair $p<q$ put
$$
 b_{pq}=[M_{qp}-M_{qF}M_{FF}^{-1}M_{Fp}\ne0],\quad
 W=\sum_{p<q} b_{pq},\qquad B=[W>0].
$$
Here $M$ is the [C14.71 obstruction matrix](../../signed/retention/README.md#parameters-and-the-rank-test). Each test uses only $F,p,q$ and the corresponding slope residues. It is the [C14.183 local test](../comparison27/README.md#the-event) of the lift at $p$ corrected against $F$, evaluated at $q$. Its zero status is independent of row and column scalings. There is no need to know a final deletion or to assign joint signs.

At $k=0$ the certificate always succeeds. At $k=0,1$ we have $T=0$ by the rank bound and parity. At $k=2$ write $D$ for the success indicator after deletion. Then
$$
 B=D,\qquad W=g_Ag_B D.
$$
Indeed a nonzero edge gives an invertible principal plane, forcing rank two. Conversely at rank two, a complementary pair can be omitted precisely if projection of the radical onto that pair is onto. This is exactly one active deletion per side. Thus there are $g_Ag_B$ surviving nonzero edges. The formula includes inactive coordinates. Set $D=0$ off order two.

## A sufficient estimate without the cap

Put $\epsilon=(-1)^k$ and take $U=W$, $B$, or any nonnegative subcount of the edges. Pointwise,
$$
 (4-k)(1+\epsilon)U \le 4DU .
$$
The left side vanishes below order two, at odd orders and at order four. It is negative at even orders above four when $U>0$. Hence the following **one-sided estimate**, on either family or any specified subset, suffices along an unbounded sequence:
$$
 \sum (4-k)U+\sum (4-k)\epsilon U>0 .
$$
Equivalently, among even rows the $U$-weighted mean of $r$ must be strictly below six with positive total weight. For $W$, the left side equals $2\sum(6-r)$ over even rows and their nonzero corrected pairs, with each pair counted once. This pays for other even orders, so it can miss isolated successes. A positive gap of size $\delta X^2$ in the displayed sum yields at least $\delta X^2/16$ successful fractions for $W$, since $g_Ag_B\le4$ at order two. Each successful fraction gives rank two and zero signed excess under the earlier comparisons. The minimum splitting weight tends to infinity with the selected window count.

**A positive supply of nonzero pairs before the cap.** On $\mathcal R_X$ the rows with $B=1$ number $\gg X^2$ under the moving-field and sieve inputs of C14.183 and C14.186. Prescribe two more simple primes $p,q$ on A,B in $(X^{.19},X^{.20}]$ and $(X^{.20},X^{.21}]$. Require both the four- and six-prime extensions of the small block to be invertible. By the [C14.186 prefix law](../rank28/README.md#moving-prime-transfer) their joint pre-sieve mass tends to $(52/81)(2/3)=104/243$. After a full quartet the next coordinate necessarily gives nullity one, then the last row detects its generator with mass $2/3$. The Schur test is $b_{pq}=1$.

Apply the [C14.183 aggregate count](../comparison27/README.md#counting-actual-fractions) to these six bands with squarefree auxiliary integers as there. Here $Q_6\le X^{.0028+.20+.21}=X^{.4128}$, all six bands are disjoint above the window, and the total main parameter is still $Y_*\asymp X^2(\log y)^2$. Keep $\tau=5/8,\ \mu_0=13,\ u=2,\ v=7$. The combined modulus bound is now $X^{1.26+.4128}$, below the previous $X^{1.932}$, with the same per-prime absolute coefficient bound because a prime lies in at most one band. The size bound $O(X^{16})$ and squarefree condition are unchanged. The sifted cutoff $Y_*^{1/7}>X^{.28}$ forces the six primes and leaves only the auxiliary copy with divisor one. At origins the multiplicity is at most $8^6$. Common factors cost $o(X^2)$ since they lie above $X^{.0002}$. After reduction remove squares from $X^{.0002}$ through $X^{1.89}$ at cost $O(X^{1.89}+X^{2-.0002})$ by [slope separation](../comparison23/README.md#multiplicity-and-uniform-lower-bound). Restoring $p,q$ to the tail now gives actual members of $\mathcal R_X$ with a nonzero edge. This argument does not give the eleven-factor cap simultaneously. It also leaves the parity correlation open. On this special subset the remaining two sides after removing $p,q$ would still each have to be a prime power for $r=4$.

## Exact filters and repeats

On $\mathcal L_X$ we have $0\le k\le9$. The [modulus-eight filter](../family28/README.md#a-shorter-occurrence-filter) for $D$ can instead use just the parity character with a cubic weight. The companion quartic counts the two-prime route:
$$
\begin{aligned}
96D &= (1+\epsilon)(4-k)(6-k)(8-k) B,\\
768[k=0] &= (1+\epsilon)(2-k)(4-k)(6-k)(8-k).
\end{aligned}
$$
Indeed odd orders vanish, $B=0$ at zero, and the remaining unwanted even orders are roots. Replacing $B$ by $W$ in the first line counts $96g_Ag_B D$ instead. This version expands into sums over individual corrected entries. The cubic has minimal degree for a parity selector required to be zero at all three unwanted even orders $4,6,8$ and nonzero at two. This trade uses higher moments instead of more frequencies.

Let $m=\Omega(c)$, $h=m-r$ and $\lambda(c)=(-1)^m$. On the entire family substitute $k=m-2-h$ and $\epsilon=\lambda(c)(-1)^h$. Equivalently the exact order-two success count is
$$
 \sum_{h=0}^{7}\ \sum_{\substack{\Omega(c)=4+h\\\Omega(c)-\nu(c)=h}} B .
$$
The $h=0$ term is squarefree. Repeats can contribute with either parity. Triples cannot be deleted as active marks.

For a positive-proportion question we can clean either family by the [C14.175 global exclusions](../comparison25/README.md#audit-of-the-exceptional-sets). Those estimates concern primitive pairs for the same two octics, independent of the extra band restrictions. They discard $o(X^2)$ rows, excluding squares through $X^2\sqrt{\log X}$, all larger cubes, and squares above $X^3\log X$. At most one middle double per side remains since $c_i\ll X^8$. Denote their indicators by $d,e$. A singleton side is simple since $c_i\gg X^{8-.0005-.0028}$ whereas a lone double is at most $X^6\log^2 X$. Thus order zero on this cleaned family requires two primes. For order two the exact count is
$$
 \sum_{j=1}^3\ \sum_{\substack{0\le d,e\le1\\d<j,\ e<4-j}}
 \ \sum_{\substack{\Omega(c_A)=j+d,\ \Omega(c_B)=4-j+e\\
                    \text{double flags }(d,e)}} B .
$$
There are three squarefree cells, four with one double and one with two. In the signed first moment the contribution in each flag class is exactly
$$
 \sum (6-m+d+e)\big(1+(-1)^{d+e}\lambda(c)\big)U .
$$
One may also restrict the sufficient estimate to any flag class alone. No bound eliminating middle doubles has been assumed. All displayed summands are bounded independently of $X$ by size and roughness. Cleaning therefore preserves a positive gap up to $o(X^2)$ but may remove a sparse witness. Nonnegative occurrence in a subset suffices for the larger set even when its signed first moment fails there.

## Finite replay

From the root with Python 3.9+ run

~~~sh
python3 -B research/chapter14/comparison29/check.py | diff -u research/chapter14/comparison29/report.txt -
~~~

The [checker](check.py) verifies the filters, 27 normalized four-tail pullbacks and eight cleaned cells. It takes every adaptively accepted row in the [C14.188 fixed-window ledgers](../family28/README.md#population-and-replays) and computes $W$ on the raw residual matrix after quartet elimination. The [report](report.txt) gives 28 successful four-prime tails among 39 and 10 among 14 separately. Their signed first moments for $W$ are 396 and 132. No positive even order above four occurs in these samples, so the signed lower bound incurs no penalty there. These finite ledgers do not sample the growing bands. The remaining arithmetic estimates for C14.70 remain open.
