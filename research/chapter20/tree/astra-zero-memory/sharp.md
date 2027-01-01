# A sharp constant for every prescribed mask

This is a statement about the [base graph](README.md), conditional on the local argument for its application to strict survival at 35. Write $N_G(w)$ for the number of accepted words filling a finite mask $w$. Put
$$
 \alpha=(51/64)^{1/14},\qquad \lambda=2\alpha=13056^{1/14}.
$$
Then for **every** finite mask, with $s$ sign positions,
$$
             N_G(w)\ge \lambda^s .
$$
The same bound holds when requiring extendibility by zeros. At a prescribed infinite mask the fiber in the graph has dimension at least
$$
          \left(\liminf_{n\to\infty}s_n/n\right)\log_3\lambda .
$$
Both results are sharp for this graph. The number of bits guaranteed per sign is $\log_2\lambda>0.97660181$.

The example is ss0s0ss0s0ssssssss, with sign runs of lengths 2, 1, 2, 1, 8. Exactly 13,056 of its 16,384 assignments are accepted. All remain accepted on appending four zeros and all reach the initial folded state. Thus $n$ successive copies with those separators have exactly $13056^n$ assignments. This proves sharpness even if a fixed positive prefactor is allowed. For the periodic infinite mask, covers at successive period boundaries give the matching upper dimension $(\log_3 13056)/22$. The counts in this paragraph give **no upper bound** on the actual strict fibers of 35.

## Runs and contexts

[sharp.py](sharp.py) works on the same 1,164 folded states as [fibers.py](fibers.py). A single zero acts by a matrix $Z$ of zeros and ones, with columns indexed by the 97 possible live zero destinations $R$, including the entry. Write $S$ for the sign matrix on all 1,164 states. Its entries count signs, including multiplicity two. A forbidden edge contributes zero. The matrix $S^j Z$ counts assignments of the block consisting of $j$ signs followed by a zero. Adjacent zeros give $j=0$.

We need some information about **future runs**. Replace each length by the largest letter no greater than it from
$$
 0,1,\ldots,15,\ 17,19,\ldots,37,\ 40 .
$$
Let the internal nodes of a prefix tree over these letters be the empty word and all contiguous subwords in [contexts.txt](contexts.txt). Take every other one-letter extension of an internal node as a leaf. There are 688 internal nodes and 18,577 leaves. The list was found by refining prefixes with insufficient entry weight and including their subwords. It is just a choice of finite test. A context is the first leaf of the future run sequence.

The context obtained by prepending length $j$ to a suffix of context $w$ is determined by $j,w$ alone. Indeed the letter for $j$ followed by $w$ cannot itself be internal, since then its suffix $w$ would be internal. Denote the new context by $u=u(j,w)$. At an infinite tail of signs one can instead take limits of finite masks as below.

## The inequality to verify

There is a table of nonnegative real weights $v_w$ on $R$, with $v_w(0)\ge1$, all weights at most 4, and all weights at most 1 for the context of the all-zero sequence. The desired inequalities, for every $j\ge0$ and every context $w$, are
$$
       \lambda^{-j}(S^jZ v_w)|_R\ \ge\ v_{u(j,w)}.                  \tag{1}
$$
The terminal all-zero case and the entry lower bound give the finite count by applying (1) from right to left to a mask padded by zeros. The final zero can be included in the padding. Positive terminal weights give continuations by zeros, by (1) for $j=0$.

For the infinite statement we also need bounded weights **inside** runs. First define kernels $H_j$ on the full digit states with columns on $R$. Set $Q=2^{26}$, $b=1.96782485>\lambda$, and $B(H)=\lfloor SH/b\rfloor$ entrywise. Use $H_0=QZ$, $H_{j+1}=B(H_j)$ up to 40. Decrease the last table by repeated $H\gets\min(H,B(B(H)))$. Call the new table $H_{40}$, and put $H_{41}=B(H_{40})$. The code checks
$$
 H_{40}\le B(H_{39}),\qquad
 bH_{41}\le SH_{40},\qquad bH_{40}\le SH_{41}.
$$
Continue by period two from index 40. Thus $H_j/Q\le\lambda^{-j}S^jZ$ for all $j$. All contexts have the same update for lengths at least 40, so two checks prove this whole tail of (1).

For $j<40$ use the actual weight vector $Y_{j,w}=\lambda^{-j}S^jZ v_w$ at a digit with $j$ signs left before the next zero, where $w$ is the context after that zero. For $j\ge40$ use $Y_{j,w}=H_j v_w/Q$. We verify that **these** weights majorize $v_{u(j,w)}$ on $R$. The vectors have a uniform finite bound because only finitely many occur. Moreover $S Y_{j-1,w}\ge\lambda Y_{j,w}$. At a zero use $Y_{0,w}=Z v_w$ and the majorization on $R$ at the next position. Starting at the entry, choose actual digits proportionally to their next weights on the given mask. The cylinder mass is at most $C\lambda^{-s_n}$ by telescoping, with a constant independent of the mask and the length. This argument works directly with infinitely many zeros. For a last infinite string of signs, approximate the mask by prefixes padded with zeros and extract a diagonal subsequence of cylinder probabilities. Consistency, support and the same bound pass to the limit. The mass argument in [the overview](README.md) proves the claimed dimension.

## How equality survives the integer check

Five contexts have nonzero exponents $e_w$. They are the suffixes of $(2,1,2,1,8,0)$ beginning before the last zero, with $e_w$ the sum of that suffix. For them $e_w$ is respectively $14,12,11,9,8$. Put
$$
       v_w=\frac{a_w}{2^{24}\alpha^{e_w}}
$$
for nonnegative integer columns $a_w$. If $e_u>0$, the context check gives $j\in\{1,2,8\}$ and $e_u=e_w+j$. In (1) the irrational powers cancel. The direct test is exactly
$$
                 S^j Z a_w|_R\ge 2^j a_u .
$$
This avoids a rounding loss on the extremal word. In all other cases $e_u=0$ and we check the stronger inequality
$$
                 H_j x_w|_R\ge Q a_u,\qquad
                 x_w=\lfloor c_w a_w\rfloor ,
$$
where $c_w^{14}(51/64)^{e_w}\le1$ and $c_w>0$. We take $c_w=1$ for $e_w=0$, $64/51$ for $e_w=14$, and an explicit dyadic lower bound on $(2/b)^{e_w}$ otherwise. The root check uses $x_w(0)\ge 2^{24}$. All comparisons use only integers or rational powers with integer exponents.

The search uses caps, rounds small values down to zero and skips unchanged columns. The final verifier tests all 75,682,698 row inequalities directly, in input order, with no reliance on that iteration converging to an optimum. The matrix steps include explicit signed 64-bit bounds. The sharp upper example is counted separately on the folded digit graph.

## The stronger uniform bound

Use the [deep graph](deeper.md) with $\lambda=b=247/125$. For every finite mask with $s$ signs this gives
$$
          \boxed{N_{\rm surviving}\ge(247/125)^s}.
$$
In particular each sign contributes at least $0.98258294$ bits on average within **every** mask. For any prescribed infinite mask the same argument yields fiber dimension at least $(\liminf_n s_n/n)\log_3(247/125)$, even at an exceptional mask. We make no optimality claim for this multiplier.

Keep $Q$, $Z$, $S$ and the definitions of the kernels and contexts above, using [45 seeds](deep_contexts.txt) and the new graph. There are 2,717 folded states, 293 possible live destinations after zero, 355 internal nodes and 9,586 leaves. All exponents $e_w$ are zero. Thus [uniform.py](uniform.py) can use the same integer proof, now with $x_w=a_w$ and $v_w=a_w/2^{24}$. It checks the bounds on entry and terminal weights, both inequalities for the tail, and
$$
                H_j a_w|_R\ge Q a_{u(j,w)}\qquad (0\le j\le41)
$$
for all contexts and rows. There are $42\cdot9586\cdot293=117965316$ comparisons in the last step. The candidate table was found after 63 decreasing passes. A trial at 1.977 with longer contexts lost the entry lower bound in the search. That failure supplies no upper bound on the graph or the arithmetic.
