# The exact cost of keeping the ordinary distribution of zeros

Consider the [sufficient digit graph](README.md). Let $G$ be its path set from entry 0 and let $\pi$ erase the signs, keeping their positions. Write $\nu$ for independent mask digits with probabilities $1/3$ for 0 and $2/3$ for s. Set
$$
 d_{\rm iid}(G)=
 \sup_{\mu:\ \mu(G)=1,\ \pi_*\mu=\nu}
 \inf_{B:\ \mu(B)=1}\dim_H B .
$$
Here all measures are probabilities, $B$ is Borel, and dimensions use the ternary cylinder metric. We determine this quantity and the almost sure fiber exponent by a common expectation. The [integer tests](renewal.py) bracket the answers as follows.

| Quantity for the graph | Strict lower bound | Strict upper bound |
|---|---:|---:|
| Bits per sign for $\nu$-almost every mask | 0.99946797 | 0.99947846 |
| Dimension of the corresponding fiber | 0.42039605 | 0.42040047 |
| $d_{\rm iid}(G)$ | 0.99977622 | 0.99978063 |
| Unrestricted $\dim_H G$ from the digit graph | 0.99978430171 | 0.99978430172 |

In particular keeping the iid projection costs **strictly between 0.00000367 and 0.0000081** in dimension in this graph. Its entire remaining gap to one after releasing the projection is larger than 0.00021569. These comparisons separate two sources of loss. Only the lower bounds transfer to the actual arithmetic, subject to the [local argument](arithmetic.md).

## 1. Regeneration by four zeros

Use the folded graph of [the uniform calculation](sharp.md). A sign edge counts once for each actual choice even when the two targets coincide. In particular assigning a uniform word among the allowed completions can be done at any actual vertex representing the folded state. The number of completions and their folded endpoint counts depend only on that state.

For a finite mask $w$, put $f(w)=N_G(w)2^{-s(w)}$. It lies in $(0,1]$ by the uniform result. Every path surviving four consecutive zeros is at folded state 0, as checked directly. Hence $f(uv)=f(u)f(v)$ whenever $u$ ends in four zeros. It is immaterial that a path may die while reading those zeros.

Break an iid mask into runs of $J$ signs and one zero, including runs with $J=0$. The lengths are independent with probabilities $2^j/3^{j+1}$, mean 2 for the signs and 3 for the entire run. Group the runs by fours. End a cycle at the first group with all four $J$ equal to 0. The event has probability $1/81$ in each group. The successive cycles are independent copies of a finite random mask $C$, each with $K$ runs. They have finite second moments in both runs and digits. For example the length of a failed group has exponential tails even after conditioning on failure, and the number of failed groups is geometric.

The exact common constant, using natural logarithms, is
$$
              \gamma=\frac{\mathbb E\log f(C)}{\mathbb E K}.          \tag{1}
$$
The numerator is integrable since $-s(C)\log 2\le\log f(C)\le0$. By the strong law, log retention per run tends to $\gamma$ at cycle boundaries. The maximum length of a cycle among the first $m$ cycles is $o(m)$ almost surely, by summability of the tail bounds. Hence incomplete cycles have sublinear cost. For finite prefixes this follows also from monotonicity of $f$ under extension. At **every** complete cycle boundary every counted assignment extends along the given infinite mask, by choosing one successful assignment in each future cycle. Counts of extendible prefixes are nondecreasing, so they give the same limits at intermediate times. In particular
$$
 \lim_n\frac{\log_2 N_{\rm extendible}(\omega,n)}{s_n}
 =1+\frac{\gamma}{2\log 2},\qquad
 \dim_H(G\cap\pi^{-1}\{\omega\})
 =\frac{2\log 2+\gamma}{3\log 3}                                    \tag{2}
$$
for almost every $\omega$. For the dimension lower bound choose independently at each cycle a uniform successful assignment, given the current actual vertex. At complete cycles the masses are exactly reciprocal counts and the preceding boundary controls any intermediate cylinder. The corresponding covers give the upper bound.

The same choice, first drawing $\omega$ from $\nu$, gives a joint probability. At a complete cycle boundary of length $n$ the mass of any such digit cylinder is exactly $3^{-n}/f(\omega_{1:n})$. The fact it is a boundary is determined by that prefix alone. This gives lower local dimension $1+\gamma/(3\log 3)$ by the same argument. Conversely, on the full-measure set of masks where $\log f(\omega_{1:n})/n\to\gamma/3$, for each $\epsilon>0$ eventually $N_G(\omega_{1:n})\le 2^{s_n}\exp(n(\gamma/3+\epsilon))$. Summing over applicable masks at each fixed level uses $\sum_w 2^{s(w)}=3^n$. Cover separately for each level beyond which the estimate holds, then take their countable union. This bounds the entire preimage in $G$ of that full-measure set. Consequently
$$
                       d_{\rm iid}(G)=1+\frac{\gamma}{3\log 3}.      \tag{3}
$$

## 2. Two finite bounds on the expectation

Let $R$ be the 97 live states immediately after a zero, including entry. Let $S,Z$ be as in [the uniform calculation](sharp.md) and put
$$
              A_j=2^{-j}(S^j Z)|_R .
$$
These nonnegative matrices carry the row of normalized counts through one run. The total mass of the row starting at entry after reading $m$ runs is their $f$. Its expected logarithm divided by $m$ tends to $\gamma$. Indeed the convergence in §1 holds at run boundaries and is uniformly integrable, by the second-moment bound on the average number of signs in $m$ runs.

A context is a short prefix of the future mask **before** a run. In this section a 1 bit means s. If the next 58 bits are all signs use the single tail context $1^{58}$. Otherwise read through the first zero, a prefix $1^j0$. Count cost one per sign and five per zero. Continue until the total cost is at least 36, stopping immediately if it already is. These 38,762 contexts form a complete prefix code. After removing the current run the leftover word $h$ is a prefix of the next context. Indeed if nonempty its cost is at most 35. In the tail case expose the actual run up to its zero and take $h$ empty. Bits yet to be exposed are independent with their original probabilities.

For each context $u$ let $x(u)$ be a nonnegative column on $R$ with entry component 1 and entries bounded by 4. Use two different tables, denoted by superscripts $-$ and $+$. Extend each one to internal nodes of the prefix tree by columns $z(h)$, with $z(u)=x(u)$ at leaves. The verified conditions are
$$
\begin{aligned}
 z^-(h)^3 &\le z^-(h0) z^-(h1)^2, &
 3z^+(h)&\ge z^+(h0)+2z^+(h1),\\
 A_j z^-(h) &\ge r^-(u)x^-(u), &
 A_j z^+(h)&\le r^+(u)x^+(u).
\end{aligned}                                                       \tag{4}
$$
The first row is componentwise. The second applies for $u=1^j0h$, with the separately specified tail below. All $r^\pm$ are positive. The upper support contains the lower support.

To justify the direction of these bounds, let $c$ be the normalized row before the run and $c'=cA_j$. Conditional on the exposed bits, the lower comparison gives
$$
 \log(c x^-(u))+\log r^-(u)
 \ \le\ \log(c'z^-(h))
 \ \le\ \mathbb E[\log(c' x^-(u_{\rm next}))\mid h,\text{past}].
$$
The last inequality is the weighted Hölder inequality at each bit of the tree. In fact the sum of componentwise geometric means with weights $c'$ is at most the geometric mean of the two weighted sums. Each positive lower value forces positivity for both completions. The upper table gives the reversed inequalities using the arithmetic mean and concavity of log. Positivity of both logarithms follows by induction from entry and the support check. These arguments only use the conditional distribution of the unseen bits, so the overlap of successive contexts causes no independence assumption on the contexts themselves.

Sum expectations over $m$ runs. Each current context has the same marginal law. The last log potential differs from $\log f$ by $o(m)$ in expectation. For the upper bound on that difference use the cap 4. For the lower bound, at the latest completed cycle all surviving paths are at entry. At least one extension since that point contributes a positive terminal weight at least $2^{-49}$, with extra cost at most $\log 2$ times the number of signs since then. That number has uniformly bounded expectation, by the geometric number of consecutive failed groups and the finite conditional mean length of each. Therefore
$$
                   \mathbb E\log r^-\le \gamma\le\mathbb E\log r^+.  \tag{5}
$$

## 3. Infinite tail and directed rounding

All weights $x,z$ are integers divided by $2^{49}$. At $1^{58}$ use an indicator for $x^-$ and the all-ones column for $x^+$. The lower indicator requires at least one path after $j$ signs and a zero to a positive component of $z^-(\emptyset)$, for **every** $j\ge58$. The Boolean preimage computation in tail_support checks the support for successive lengths until it becomes fixed, including the first length 58. Thus (4) holds with $r^-=2^{-j-49}$ and $r^+=4$ for each such $j$. The event probability is $(2/3)^{58}$ and its conditional mean $j$ is 60.

Floating point proposes both leaf integers and internal geometric-mean entries. Exact inequalities certify every accepted proposal. The geometric comparisons use unbounded integer cubes. The linear products use exact counts, signed 64-bit products only when their row-sum bound suffices and Python integers otherwise. The non-tail rates are rounded outwards to multiples of $10^{-11}$ by integer division. Each prefix probability is $2^{s(u)}3^{-|u|}$. For each logarithm in this part, sum the first 15 odd powers of $(r-1)/(r+1)$ in the expansion of $2\operatorname{atanh}$ using signed floors at scale $10^{15}$. The absolute argument is at most $1/3$, so the remaining series costs less than one unit at that scale. Allow all 15 floor errors in the upper direction. This proves
$$
              -0.00073754<\gamma<-0.000723014.
$$
The comparisons in (2) and (3) use the unrounded rational bounds from (5).

## 4. The enlarged digit graph

Run the same [verifier](renewal.py) with the extended option for the [sign continuation graph](continuation.md). It contains the first graph's paths as proof choices, so the uniform positivity premise still holds. Its folded graph has 2,198 live vertices and 157 live destinations of a zero. The four-zero test is repeated on this graph. With the same 38,762 contexts the integer inequalities give
$$
 -0.000555737 < \gamma < -0.000542013.
$$
Using the unrounded rational expectation bounds gives the following results.

| Quantity for the enlarged graph | Strict lower bound | Strict upper bound |
|---|---:|---:|
| Bits per sign for almost every prescribed mask | 0.99959912 | 0.99960902 |
| Dimension of the corresponding fiber | 0.42045121 | 0.42045539 |
| $d_{\rm iid}$ | 0.99983138 | 0.99983555 |
| Unrestricted dimension | 0.99983787532 | 0.99983787533 |

Thus the cost of keeping the exact ordinary mask law is strictly between 0.00000232 and 0.0000065 in this graph. Both sufficiency arguments still leave a gap to one.

## 5. The refined graph

For [the refinement](refinement.md) the verifier uses **five** consecutive zeros as a reset. Every surviving assignment is back at folded state 0 after five zeros. In §1 group the runs by fives, with success probability $1/243$ per group. This changes the cycle distribution, preserving independence, finite second moments and the identities per run. No other change in the argument is needed. The 2,402 live folded states have 198 live destinations of a zero. With the same 38,762 contexts the two-sided inequalities give
$$
                 -0.000282762 < \gamma < -0.000278493 .
$$
Using the full rational expectations yields these strict bounds.

| Quantity for the refined graph | Lower | Upper |
|---|---:|---:|
| Bits per sign for almost every prescribed mask | 0.99979603 | 0.99979911 |
| Fiber dimension for those masks | 0.42053404 | 0.42053534 |
| $d_{\rm iid}$ | 0.99991420 | 0.99991551 |
| Unrestricted dimension | 0.99991642417 | 0.99991642418 |

In this graph keeping the ordinary iid projection costs more than 0.00000091 and less than 0.00000223 in dimension. Most of the remaining gap already exists before imposing the projection. No positive cost for the actual strict set follows from an upper bound on the graph.

## 6. The deep graph

[Deep graph counts](deeper.md#counts) give the five-zero version of this calculation and its exact cutoffs. Use the updated reset length throughout the conditioning step, as in the code. The additional edges of [the length-16 graph](bands.md) can only increase the set of available histories. We retain the uniform and iid lower bounds proved on the deep graph. Its upper bounds on growth and on typical retention apply specifically to that graph.
