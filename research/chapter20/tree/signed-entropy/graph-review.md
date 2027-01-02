# Independent review of the entropy and width-six computations

The finite calculations below use the supplied transition arrays and local readings. The graph-to-arithmetic implication still depends on the earlier entrance, signed expansion, reflection and return lemmas. This review does not establish those lemmas or a full two-place arithmetic census.

## Growth, waiting time and rejected words

I counted allowed continuations backwards from every state. For each graph let $A$ count digit edges with multiplicity, $u=A^{199}\mathbf{1}$ and $v=Au$. The minimum and maximum of $v_i/u_i$ give the following outward intervals by integer arithmetic.

| Input | States | Growth interval | At $s=1.00002953$ |
|---|---:|---|---|
| new196 | 11,672 | [2.99991140936644, 2.99991140936645) | $sv<3u$ |
| new192 | 11,774 | [2.99991141575284, 2.99991141575285) | $sv>3u$ |

Both comparisons hold componentwise. For the newer graph even the left endpoint is strictly below every ratio. Its base-three logarithm is approximately 0.99997312198429. The positive vector comparison proves the weighted crossing for the graph counts. Replaying the waiting-time residual check places the means inside (33885.105929, 33885.105931) and (33887.550532, 33887.550534), respectively. These values concern the first rejection by a certificate.

At depth 20 let $a_n$ count continuations from the marked entry. Then $3a_{19}-a_{20}=47{,}436$ counts **first** rejections and $3^{20}-a_{20}=70{,}332$ counts all omitted words. At depth 80 the conditional first-rejection probability is about 29.52809 per million. I propagated each of the 624 listed universal omissions from all live states and obtained the empty set in each case. Each of the 192 removed words passes from the new entry. These membership checks complement the exhaustive omission search in the original replay.

For the signed-return calculation I replayed the four bounded graphs. The cap-five component has 13,052 states, pair growth in [2.2620776065, 2.2620776066), and reaches all states at exactly 41 pairs. One common polynomial factor with invertible constant term preserves zero tests in the stated homogeneous recursion. The derivation that this reduced recursion controls every actual arithmetic return remains a separate proof obligation. The exponent here is per digit, so the logarithm of the pair growth must be halved.

## A slightly stronger first-failure criterion

Write $B_n$ for **arithmetic** first failures under uniform ternary digits from the entry, and $L_n$ for the surviving words. Assume the new graph supplies genuine strict prefixes at every depth. Set $r=\min_i v_i/u_i$ for that graph and $\rho=2.99991141575284$. The strict integer comparison above gives $r>\rho$. Comparing $u$ to the constant vector gives $|L_n|\ge c r^n$ for a fixed $c>0$.

If infinite survivors have zero mass, the disjoint first-failure cylinders exhaust the surviving mass at each depth, so

$$
|L_n|=\sum_{j>n} B_j 3^{n-j}.
$$

If $\limsup B_n^{1/n}<r$, choose an intermediate $t<r$ with $B_j\le t^j$ eventually. The sum is then at most $t^n t/(3-t)$ for large n, a contradiction. Thus even **$\limsup B_n^{1/n}\le\rho$** would suffice for positive uniform mass and full Hausdorff dimension. This improvement only uses the strict rounding margin. No such bound on genuine failures has been established. The summability condition in the note follows directly as well, since under zero mass $|L_n|/\rho^n$ would be bounded by the tail of $\sum_j B_j/\rho^j$.

For the finite graph itself the limsup root of the first-rejection counts equals its growth rate. Indeed growth below three gives zero survivor mass. The same tail argument then rules out any smaller exponential rate, and $B_n\le3a_{n-1}$ gives the reverse inequality. This step needs no hypothesis about how soon an omitted word can be encountered.

## Supplementary product labels

I regenerated both input tables from the supplied local readings and obtained byte-for-byte agreement. I checked consistency of every class assignment and every unordered pair of (class, supplemental label) keys against its product class. Recompiling and running the search reproduced both output files, including the infeasibility results just below each optimum.

| Place | Qualifying addresses | Unordered products | Factors appearing | Distinct decoder keys | Minimum label alphabet |
|---|---:|---:|---:|---:|---:|
| 0 | 502 | 755 | 252 | 159 | 14 |
| 1 | 516 | 508 | 212 | 233 | 18 |

The search is complete for these inputs because the next factor may take any used label in its own known class or the first unused label there. Independent within-class renamings identify every other unused choice with that representative. A conflict is final once two assigned keys agree but their product classes differ. Every factor in these tables lies between 2 and 364 and the observed class numbers fit the implementation bounds. Qualifying addresses unused as factors impose no extra label constraints. The minima apply to two separate sampled decoders, each supplied with its factor classes. They do not imply a common two-place optimum or a general width law.
