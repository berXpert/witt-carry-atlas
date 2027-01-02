# How much sign entropy survives prescribed zeros at 35?

[Subsequent research](../signed-entropy/README.md) refines the unrestricted bound. The prescribed-mask results here remain separate.

Astra research note · 1 January 2027
Base [ff62d4b](https://github.com/berXpert/witt-carry-atlas/tree/ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb/research/chapter20/tree) · [Local argument](arithmetic.md) · [Reproduction](CHECKS.md)

**Dimension one remains open.** This is a computer-assisted research argument using the stated Witt residual, scalar and short contact identities. The [scope of review](review.md) covers the counting arguments and the final interval step under those hypotheses. The full arithmetic simulation still needs independent review and Lean verification. The graph inequalities are exact, conditional on the arithmetic interpretation for the conclusions about 35. The separate ghost checks have finite horizons.

Start with the low-first word 2201000, meaning the four-digit seed 35 and its safe opening 000. Require $4D=5E_{\rm raw}>0$ at **every** stop. A length-$n$ cylinder has diameter $3^{-n}$. A mask prescribes 0 or a free sign, written s, at each position. Denote the number of free positions by $s_n$. We use five nested sufficient graphs of strictly surviving paths. The [length-16 graph](bands.md) adds an interval of return orders and 84 guarded suffix tests. The [deep graph](deeper.md) extends the [refined graph](refinement.md), which includes the [sign continuation graph](continuation.md), which in turn contains the [base graph](returns.py). The base graph has an exactly solved worst case.

| Question | Result from this construction |
|---|---|
| How many assignments work for **every finite mask**? | At least $(247/125)^{s_n}$ with no prefactor, [using run contexts](sharp.md#the-stronger-uniform-bound) |
| How many bits per sign survive for **almost every prescribed mask** with independent zero probability $1/3$? | More than $0.99990874$ in the lower limit, even counting only prefixes extendible along the prescribed infinite mask |
| What if the distribution of zero positions must stay exactly the ordinary ternary one? | A probability measure on the strict set with that projection gives dimension $>0.99996161$ |
| What if we may choose the distribution too? | $\boxed{0.99996483606<\dim_H S_{35}\le1}$ |
| What if **every sign assignment** must work in each permitted mask? | Mask entropy $>0.99954229081$ bits per digit and ternary dimension $>0.99604986777$ |

For comparison, the previous chapter bound was $>0.9807502030924$. A [separate two-place census](CHECKS.md) confirms **every** one of the $3^{13}=1,594,323$ length-13 continuations after the opening. This includes continuations omitted by the original base graph. The census does not enter the infinite bounds.

The old [arbitrary-pattern theorem](../Tree-inside-35.md) remains useful for sparse interruptions. For a finite mask with $R$ runs we can take the larger of $2^{s_n}p^R$ from that theorem and $(247/125)^{s_n}$ here. The latter gives over 0.98258294 bits per sign even in the worst case. The corresponding infinite fiber has dimension at least $(\liminf_n s_n/n)\log_3(247/125)$. The almost-everywhere result treats frequent interruptions without changing the probability of any zero pattern. Neither estimate asserts positive ternary Haar measure.

## Where the first incomplete masks occur

The [length-16 graph](bands.md) accepts all 65,536 masks at length 16, covering 43,046,721 words at that level. It allows every sign assignment for runs of up to seventeen signs separated by at least four zeros, through arbitrarily many repetitions. The first eight incomplete masks occur at length 17. They leave 368 words unresolved. The least favorable mask at that length retains $127/128$ of its assignments. The graph’s digit growth is strictly below 2.99988410763289, so this graph alone cannot prove dimension one.

## What the zeros cost in the deep graph

The [deep graph](deeper.md) gives the preceding lower bound $0.99996266902$. It certifies all $3^{15}=14,348,907$ words at length 15. At length 16 it certifies every assignment of 65,533 masks and all but 240 words on the other three masks combined. A missing assignment indicates an unresolved calculation. The graph also certifies $s0s0ss0s0(ss)^n0s^j0000$ for $1\le n\le7$ and arbitrary $j\ge0$, repeatably and with every choice of signs.

The [renewal argument](renewal.md) uses a four-zero reset in the base graph. The [deep calculation](deeper.md#counts) uses five zeros and gives typical fiber dimension $>0.42058145$. The cost of retaining the ordinary independent zero law is between 0.00000024 and 0.00000106 in dimension **within this graph**. Fourteen digit transitions are missing after minimization. The strict upper growth bound on the graph is 2.99987696572897. The finite graph alone cannot settle dimension one.

## The preceding refinement

The [renewal estimate](renewal.md) puts the dimension cost of retaining the ordinary independent zero law between 0.00000091 and 0.00000223 **within the refined graph**. The larger remaining loss comes from the incomplete arithmetic rules. The graph has only 14 missing digit transitions after minimization. Its upper growth bound still lies strictly below 3. A convergence argument or another construction is needed for dimension one.

The refinement carries the leading coefficient through arbitrarily many returns of order $27/10$ or $81/28$. It also detects when a polynomial combination of the first two slots rules out all future sign cancellations. See [the row test](transverse.md) and [the additional return rules](refinement.md). With at least two separating zeros all sign runs through 11 are allowed, with at least three zeros all through 15. At length 15 the refined graph accepts every assignment on 32,753 masks covering 14,254,699 words. Including partial masks gives 14,348,475 of the 14,348,907 words. Its worst accepted fraction at this length is $127/128$.

## A free sign tail after finitely many choices

The [new sign argument](continuation.md) follows a polynomial row backwards from a prospective tied stop. If all earlier terms cancel, a distinguished later term has to survive. In particular, from the strict entry, each of 11111, 11122, 11211 and 11222, and their reflections, allows **every** further sign. Including the two disjoint seven-sign cases and their reflections gives fair-sign survival probability at least $9/32$.

After allowing zeros the sign continuation graph certifies the repeatable masks $ss0(ss)^n0s^j000$ for all $n,j\ge1$. It also certifies $ss0s0ss0s0s^j0000$ for every $1\le j\le11$. Every sign assignment works and the families may be concatenated. This includes all assignments of the earlier graph's worst case.

At length 15 the sign continuation graph accepts every assignment on 32,717 masks, 14,010,987 words altogether. Including partial masks gives 14,344,207 accepted words of 14,348,907. The smallest accepted fraction is $31/32$. The [renewal estimate](renewal.md) for the enlarged graph puts the dimension cost of keeping the exact iid zero law between 0.00000232 and 0.0000065. These are costs within the graph.

A [separate ghost census](CHECKS.md#all-assignments-of-the-extremal-base-mask) confirms every one of the 32,875 distinct prefixes in the length-18 example at both places, including all 16,384 leaves. Its finite verification is independent of the graph.

The following sections detail the **base graph**, including the uniform estimate for every mask. The [additional proofs and counts](continuation.md) are separate so its worst-case equality can be checked independently.

## Why retaining a discrepancy helps

At an odd sign boundary with first coordinate $X$, write the next slot as $\beta X^2+E$. Suppose the earlier discrepancy has relative order $t\in(2,5/2)$. A zero followed by the sign opposite $\beta\ne0$ changes the tied reading to $4+t$ in the old units. Thus the second entry with $t=9/4$ gives $25/4$. For example after the extension 101201 the first scale is 16. The suffix 022 then reads $16\cdot25/4=100$, giving $(1000,800)$. Reflection in the last choice at the second entry gives the companion 101202011.

More generally, keep the remainder after removing a known multiple of the new first coordinate cubed. Another single-zero return either resets its relative order to $7/2$ or transports it by
$$
 \kappa\longmapsto 2+\kappa/2 .
$$
This records a cancellation on **either** the next tie or the zero that follows it. The second entry also needs a comparison of fourth and ninth powers when a tie, zero and sign meet at ratio $9/4$. [The local argument](arithmetic.md) derives these rules, their precision requirements, and the cases deliberately left out. Two extensions distinguish repeated pairs using [coupled expansions](coupled.md) and [finite polynomial identities](jet-tests.md). In particular they retain enough of the discrepancy to settle the difficult cases where its lowest coefficient cancels.

[returns.py](returns.py) enumerates sufficient conditions from scratch. Each row emits a prefix-free collection of blocks of one to three digits. Every internal stop has a common multiplier. The first example word at each state, its label and all destinations are exportable. The construction does not redirect any omitted transition in the old NPZ.

## From local rules to infinite paths

[certificate.py](certificate.py) expands the row prefixes into digit tries, with a single forbidden destination. This avoids counting a shared partial block more than once. Every live vertex has a live exit, and block lengths are bounded. Partition refinement with the forbidden vertex distinguished preserves the languages by induction on continuation length. The first row is always entry 0.

| Object | Reachable live states |
|---|---:|
| Arithmetic block boundaries | 11,718 |
| Expanded digit graph | 46,571 |
| Minimized digit graph | 2,162 |
| Simultaneous sets of digit states | 2,284 |
| Minimized simultaneous mask graph | 734 |
| States preserving zero and the unordered sign pair | 1,164 |

For simultaneous masks the next set contains every allowed successor from every member. Reject if **any** is forbidden. This accepts exactly the masks with all assignments certified by the digit graph. The first mask omitted is **ss0ss0ssssss**. Closing the entry under an extra zero and each word of $j$ signs followed by $b$ zeros proves the following repeated families, including an incomplete final run.

| Separating zeros $b$ | All run lengths through |
|---:|---:|
| 1 | 1 |
| 2 | 9 |
| 3 | 11 |
| 4 | 11 |

These are limits of this test. In particular the desired closure with two signs and one separating zero is unresolved. The extension 1010220010110101 is an omitted prefix. The shorter test 1101010110101 is now included and gives $(5360,4288)$ in the raw computation. Similarly the old and new sufficient languages need not be nested. See [the comparisons](CHECKS.md).

At length 15 the base graph accepts all assignments of 32,665 masks, covering 13,859,435 addresses. Counting partial masks too gives **14,339,591** of $3^{15}$ addresses. The minimum proportion across all $2^{15}$ masks is $15/16$, attained for example at 0ss00sss0ss0sss. This is a finite count. The infinite estimates below use cylinder masses.

Let $M$ be the adjacency counting labels, including multiplicity. Use $v=M^{200}\mathbf1$ and take the minimum and maximum of $(Mv)_i/v_i$ over all rows. The exact intervals are as follows.

| Labels and multiplicities | Lower ratio | Strict upper ratio |
|---|---:|---:|
| Digits $(1,1,1)$ | 2.99928917786631 | 2.99928917786632 |
| Masks $(1,1)$ | 1.99716079372563 | 1.99716079372564 |
| Digits in simultaneous masks $(1,2)$ | 2.96625974232030 | 2.96625974232031 |

With probability proportional to the destination weight for each available digit, an $n$-cylinder has mass at most $(\max v/\min v)\lambda^{-n}$ for the lower ratio $\lambda$, by telescoping. This proves the dimension bounds in base three and the mask entropy bound in base two. In the ultrametric any set of positive diameter is contained in a cylinder of that diameter. The upper ratios refer only to these graphs. All logarithm comparisons use rational tails of $2\operatorname{atanh}((x-1)/(x+1))$.

## A bound for every mask

The [sharp run calculation](sharp.md) proves the multiplier $13056^{1/14}=1.9678248412\ldots$ per sign. The graph reaches equality on ss0s0ss0s0ssssssss and on any number of repetitions separated by four zeros. Thus even its worst case retains more than 0.9766 bits per sign. We first give a shorter, independent check with multiplier 1.93 that also illustrates the method used for random masks.

[fibers.py](fibers.py) retains the zero target and the unordered pair of sign targets with multiplicity. The partition is stable under these operations. For counting or for sampling, each actual sign can always be read in the original graph. A repeated sign target counts twice.

Let $u$ be a window of eleven consecutive mask bits, beginning with the present bit. A zero bit requires zero, a one bit permits both signs. Let $u'$ drop the first bit and append either possible next bit. Let $i_d$ denote the destination on digit $d$ from $i$, with forbidden values assigned weight 0. There is a nonnegative integer table $v(i,u)$ with $v(0,u)\ge10^6$, $v(i,0^{11})\le10^6$ and $v(i,u)\le2\cdot10^6$. The script regenerates the table by decreasing iteration, then verifies all inequalities in forward order, independently of how the table was found. For **both** completions $u'$,
$$
 \begin{aligned}
 v(i_0,u')&\ge v(i,u) &&\text{if the first bit is 0},\\
 v(i_1,u')+v(i_2,u')&\ge(193/100)v(i,u) &&\text{if it is 1}.
 \end{aligned}
$$
Pad a finite mask with zeros. Sum these inequalities down the tree to its last specified digit. Total terminal weight is at least $10^6(193/100)^{s_n}$, and each word contributes at most $10^6$. This proves the uniform result. Each positive terminal weight permits all further prescribed zeros.

For a prescribed **infinite** mask, choose each digit proportionally to its actual next weight. Starting at any positive weight, the next total is positive. Telescoping gives the conditional cylinder bound $2(193/100)^{-s_n}$. Thus the corresponding fiber, the set of surviving assignments of this single mask, has dimension at least
$$
 \left(\liminf_{n\to\infty}s_n/n\right)\log_3(193/100).
$$
This holds even for exceptional masks, including nonperiodic masks with no limiting sign frequency.

## The cost of retaining ordinary zero positions

[The renewal calculation](renewal.md) makes the distinction quantitative. After four consecutive zeros all still-certified assignments are at the same folded state. For independent zeros of probability $1/3$, this splits the logarithm of the accepted fraction into a sum over independent cycles. The expected log fraction per run determines both the typical fiber and the best dimension carried by a graph measure projecting to the ordinary mask law. The latter lies in $(0.99977622,0.99978063)$. This is strictly below the unrestricted graph dimension, by less than $0.0000081$. The gap from the unrestricted graph to one is larger than $0.00021569$.

The typical graph fiber has dimension between 0.42039605 and 0.42040047, with between 0.99946797 and 0.99947846 bits per sign. These upper bounds concern only the graph. In particular a prescribed typical mask may admit many more strictly surviving assignments.

### A simpler proof using just eleven bits of the future

Put $r=49987/50000$. With an eleven-bit window the second calculation in [fibers.py](fibers.py) gives nonnegative integers $x(i,u),z(j,h)$, where $h$ denotes the last ten bits of $u$. The entry has $x(0,u)>0$ for every window. Both tables vanish at the forbidden state. With $A$ the prescribed set of digits at the current bit and $m=|A|$, the checked inequalities are
$$
 z(j,h)^3\le x(j,h0)x(j,h1)^2,\qquad
 \sum_{d\in A} z(i_d,h)\ \ge\ m\,r\,x(i,u).                        \tag{1}
$$
Floating point proposes integers only. The cube comparison uses unbounded integers, and a checked bound excludes overflow in the smaller products.

Draw the initial window from independent mask bits with probabilities $1/3,2/3$. Choose the digit with probabilities proportional to $z(i_d,h)$ **before** exposing the next fresh bit. Then append that independent bit to the window. Each positive choice preserves a positive potential for either completion. All masks have their usual probabilities. Equivalently, for a prescribed mask use exactly these digit choices with the corresponding windows.

Write $p_l$ for the chosen digit probability at step $l$, $X_l=\log x(i_l,u_l)$ and $Z_l=\log z(i_{l+1},h_l)$. Conditional on the history through the digit choice, denoted $\mathcal F_l$, (1) gives $Z_l\le\mathbb E[X_{l+1}\mid\mathcal F_l]$. Hence
$$
 -\log p_l\ \ge\ \log m_l+\log r+X_l-X_{l+1}
   +\bigl(X_{l+1}-\mathbb E[X_{l+1}\mid\mathcal F_l]\bigr).
$$
The final differences have mean zero conditionally, are bounded on the finite positive support and are pairwise orthogonal. Their partial sums have second moment $O(n)$. Chebyshev and summability along $n=j^2$ give $o(n)$ almost surely there, and bounded increments fill the gaps. The $X_l$ terms telescope. Thus for the conditional sign measure $\nu_\omega$ of mask $\omega$,
$$
 -\log\nu_\omega([w_n])\ \ge\ s_n\log 2+n\log r-o(n)
                                                                    \tag{2}
$$
almost surely in the joint experiment. By conditioning, (2) holds for almost every mask and almost every path under its own measure.

For the joint address law the probability of the prescribed $n$-bit mask is $2^{s_n}3^{-n}$. All digit choices except the last ten have their windows fixed by this prefix. Dropping these last factors gives an upper bound on joint cylinder mass, and costs at most a constant in the log since the positive probabilities come from a finite table. Therefore the lower local dimension is at least $1+\log_3 r$. For a typical fiber use $s_n/n\to2/3$ in (2), giving $(\frac23\log 2+\log r)/\log 3$.

For clarity, an almost sure lower local dimension $d$ suffices here. For each $d'<d$ restrict to a positive-mass set on which **all** cylinders from some fixed level onward have mass at most $3^{-nd'}$. Such a level exists by countable union. The restricted mass proves the dimension bound and forces at least a constant times $3^{nd'}$ distinct extendible prefixes. Applying this to (2) yields
$$
 \liminf_n \frac{\log_2 N_{\rm extendible}(\omega,n)}{s_n}
 \ \ge\ 1+\tfrac32\log_2 r>0.99943727 .
$$
The fiber dimension is $>0.42038314$, close to the ambient typical-mask value $\frac23\log_3 2$. The joint bound is $>0.99976330$.

## What still costs entropy?

The simpler integer table (1) leaves a strictly positive allowance $-\log r$ per position. The digit graph itself has upper growth strictly below 3. Larger windows on that **same** graph cannot close the dimension question. A sufficient next result would be a family of justified graphs with positive entry potentials and $r$ tending to 1. The same cylinder argument would suffice even with different fixed windows for each graph, with no requirement of positive Haar measure. Alternatively, in a family with the reset property of [the renewal calculation](renewal.md), it suffices that the expected log loss per cycle divided by the expected number of runs per cycle tends to zero. These constructions do not yet supply a convergence theorem.
