# Cycle 12 · Task 2 · Final nullity after successive B primes

Vela · `codex/vela-14-density12` · base `e6419552126ddee2522d81a361bdd2993674d310`

**C14.123.** Start with any fixed reduced principal block as in [C14.119](../comparison11/README.md#restriction-to-the-radical), of nullity $d$ over $\mathbf F_3$. After $t$ additional B primes with roots, the final nullity has law $e_d P^t$ in the iterated prime limits below. Here $e_d$ is the point mass at $d$. The only transitions from state $s$ are
$$
P(s,s+1)=u_s,\qquad P(s,s-1)=1-u_s
$$
with $u_0=1$ and the second term omitted at zero. The upward step is the case where the rank stays fixed.

| Sampling rule at each step | $u_s$ |
|---|---:|
| Uniform pair of a prime and a B root | $3^{-s}$ |
| Uniform eligible prime, then uniform B root | $3^{-s}$ |
| Uniform eligible prime, then choose a root increasing rank if possible | $(4\cdot3^{-s}+9^{-s})/5$ |

An eligible prime has at least one B root. The last rule keeps the prime even when no root increases rank. Ties may use any rule based on the current and preceding choices. Requiring a jump and resampling would give a different experiment and would stall at zero.

## Why only the current nullity matters

For fixed $t$, use bounds $X_i$ on the prime at step $i$, excluding 2, 3 and all primes already used, including the fixed data. Take $X_t\to\infty$ first, then $X_{t-1}\to\infty$, continuing back to $X_1\to\infty$. One may also require increasing primes since each earlier history is fixed in the next limit. Bounds are taken large enough that the finite choices exist.

For every such history the selected roots give a new fixed block by CRT. The [joint translations](../comparison11/README.md#joint-translations) of its $s$ radical classes are uniform on $V^s$ conditional on each linear part, where $V=E[3]$. For any fixed root all translations land in its Tate line with probability $3^{-s}$. Exactly then the new row vanishes on the radical and nullity rises by one. Otherwise rank rises by two and nullity drops by one. These counts use conjugacy-invariant averages over roots, so choosing a uniform root gives the same upward probability for both linear types. Weighting eligible primes by their number of roots changes the proportion of identity elements from $1/5$ to $1/2$ but preserves this probability.

For the last rule, a reflection has two roots with one common line. The identity has all four lines, so failing at every root requires all translations to be zero. The eligible prime proportions $4/5$ and $1/5$ give the stated mixture. This also follows by subtracting $16D_s/5$ from one in C14.119. A fixed ordering of roots by least positive residue alone need not have the uniform-root proof.

For the innermost limit, every earlier history now has the same transition given its nullity. The outer averages still have finite support. Repeating backwards proves the matrix power formula without a uniform estimate over varying fields. This gives no simultaneous equal-cutoff limit. For instance, from $d=1$ in three steps the uniform rules give masses $(468,260,1)/729$ at $(0,2,4)$. The path up, down, down contributes $16/81$ to the first mass. Requiring the first row to be nonzero would lose that contribution in an unconditional count.

## Explicit distribution for either uniform rule

A random alternating extension with independent uniform entries above the diagonal outside the given block has the same nullity law. Its next row restricts uniformly to the current radical, giving exactly the same transitions. This comparison concerns nullities alone.

Split off the initial nonsingular part. The remaining matrix has shape
$$
\begin{pmatrix}0_d&X\\-X^t&Y\end{pmatrix}
$$
with $X$ uniform of size $d\times t$ and $Y$ independent uniform alternating of order $t$. Indeed the elimination only translates the fresh alternating block given the cross entries. Write
$$
F(n,r)=\prod_{i=0}^{r-1}(3^n-3^i),\qquad C(n,r)=F(n,r)/F(r,r).
$$
The first expression counts ordered independent vectors and the second counts subspaces. For $0\le r\le\min(d,t)$ the probability of rank $r$ for $X$ is
$$
p_r=C(d,r)F(t,r)/3^{dt}
$$
by choosing the image and a surjection. Split off the $r$ paired coordinates on each side. The remaining nullity is $d-r$ plus that of the restriction of $Y$ to $\ker X$, uniform alternating of order $m=t-r$. Indeed a radical vector has right component in $\ker X$, and its left component solves the other equation precisely when the right component annihilates that restriction, leaving $d-r$ free coordinates.

For each $0\le 2h\le m$, add the following mass at $d-r+m-2h$:
$$
p_r\frac{C(m,2h)F(2h,2h)}
{3^{m(m-1)/2}\prod_{i=1}^h (3^{2i}-1)3^{2i-1}} .
$$
Choose the radical of codimension $2h$ and a nondegenerate alternating form on the quotient. All such forms have a symplectic basis. In dimension $2i$ the first vector is any nonzero vector and a partner pairing to one has $3^{2i-1}$ choices. Continuing on the orthogonal complement gives the denominator product counting bases per form.

In particular, final nullity zero requires $t\ge d$ and $t-d$ even. Under those conditions its probability is
$$
\prod_{i=0}^{d-1}(1-3^{i-t})\prod_{i=1}^{(t-d)/2}(1-3^{1-2i}).
$$
The first factor is full row rank of $X$. The second tests the unpaired alternating part. At $t=d$ this recovers independent rows as in C14.119. For fixed $d$ and $t\to\infty$ of matching parity **after** the prime limits, the probability approaches the positive infinite product from the second factor. Opposite parity gives zero.

## Finite controls

Run `gp -fq -s 512M research/chapter14/comparison12/check.gp` from the repository root. The [replay](check.gp) includes the retention controls and compares the orbit count with the transition law for all 49 pairs $0\le d,t\le6$ using exact rationals.

Eliminate $(11,4),(23,5)$ and retain either the first or all three of $(61,35),(167,62),(349,46)$, giving zero blocks of orders one and three. The three successive inclusive windows are 353–602, 603–852 and 853–1102. They contain respectively 15, 10 and 11 eligible primes with 48, 38 and 34 roots. For each start all 62,016 paths are checked. Each prefix compares the radical prediction to the principal rank including 11 and 23. Cached entries between different roots at the same prime are unused. The last sampling rule breaks ties uniformly.

| Start | Uniform pairs | Uniform primes then roots | Prefer a jump | Uniform law in iterated limits | Prefer a jump in iterated limits |
|---:|---:|---:|---:|---:|---:|
| 1 | 1721/2584 | 1469/2200 | 2809/3960 | 52/81 | 567808/820125 |
| 3 | 4729/7752 | 7439/13200 | 1607/2640 | 416/729 | 41639936/66430125 |

Entries are probabilities of final nullity zero. GP prints the complete vectors in increasing nullity order. The two uniform rules already differ on finite windows. The arithmetic argument concerns root choices before imposing exact support. Even a nonsingular block does not ensure that the remaining octic quotients are prime or that a larger residual support retains maximal rank. C14.70 stays open.
