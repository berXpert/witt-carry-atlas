# Infinitely many primes in the scaling blocks of 35

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Witt Carry Atlas · 31 December 2026 · Research proof and computational checks

Use extension digits in reading order, preserving zeros. The seed profiles at $0,-1,1$ for 31, 35, 58 and 62 are respectively $(10,10,e)$ with $e=18,8,18,8$. At every required stop the three orders for every seed must equal its own starting profile times one common positive factor. “Strict” requires every stop. “Checkpoint” allows at most one skipped stop between checks. The archive includes the preceding notes and the finite calculations. These arguments have not been checked in Lean.

## Main result

After 00, use the following block, with $t≥1$ copies of the middle string.

$$
B_t=1(2111)^t1\,00,\qquad
q=3^{v_3(t)},\qquad S_t=3^{2t-q}(5\cdot3^q-1).
$$

It is strict, has factor $S_t$, and returns to a state permitting any further such block. For instance $S_1=42$, $S_2=378$, $S_3=3618=54·67$. The normalized factor $S_t/9^t=5-3^{-q}$ records the exact number of factors of 3 in the repetition count. In particular, the values do not approach a single limit as $t$ grows.

The new prime 67 was tested by the direct integral ghost recursion. At 0012111211121111, before the final two resetting zeros, the observed order pairs at zero and one are $(36180,65124),(36180,28944),(36180,65124),(36180,28944)$. This is a separate check on the multiplier prediction.

**Infinitely many primes occur.** Take $t=3^k$. If the integers $5·3^{3^k}-1$ had only finitely many prime divisors, none would be 3. Fix $k_0$ large enough that $3^{k_0}$ absorbs the 3-part of the order of 3 modulo each such prime $p$ (including 2). Put $e_p=v_p(5·3^{3^{k_0}}-1)$. Passing to the modulus $p^{e_p+1}$ can only multiply that multiplicative order by a power of $p$, so its 3-part is still absorbed. Write the order as $3^a m$ with $3\nmid m$. Along an infinite arithmetic progression of $k≥k_0$ one has $3^k\equiv3^{k_0}$ modulo every one of these orders, by taking a common period modulo the finitely many $m$. All valuations $e_p$ would then be fixed while the integers grow without bound. This is impossible. The assertion concerns prime divisors of repeatable factors, without asserting that every prime occurs or is attainable alone.

## How the block stores information

The adjacent calculation refines Witt-gold.md. Its base lemmas on residuals, Z, T, L, P, G, I and returns are used here. Write $v$ for one local vanishing order. At each digit the residual changes by the Witt sum $Sr+D_a(r_0)$, with $S$ deleting the first coordinate. Digit 2 represents $-1$. For the following exponents work locally, with $o(d)$ denoting order strictly above $d$ times the current unit. A rational exponent with a power-of-three denominator may be read in the perfect closure of the local series field. The final calculations use integer exponents.

### Two extra scalar precisions

For $Q=3^h$ and a sign $b$, the scalar expansions in a variable $X$ are
$$
D_{b,2h}=-bX^{2Q}+O(X^{3Q}),\qquad
D_{b,2h+1}=bX^{4Q}+O(X^{5Q}).
$$
Use the product formula in Witt-neighborhoods.md, with coefficient valuation bound $j-⌊\log_3(k-1)⌋-v_3(k)$ at index $j$. It is positive for $2Q<k<3Q$ at even indices, and for $4Q<k<5Q$ at odd indices, since $Q$ never divides these interior integers. Earlier lifted powers start at least at $4Q$ and $6Q$ respectively. The endpoints are deliberately excluded. In particular at index 4 the coefficient of degree 27 in the even scalar is 1, whereas at index 2 the coefficient of degree 9 vanishes. The supporting scalar check covers the low indices needed separately below.

### The matrix

Start from a Z state with first coordinate $X$, positive even positions $r_{2h+2}$ of order at least $5Q$ and odd positions $r_{2h+1}$ of order at least $3Q$, in units of $v(X)$. The initial 00 works, as does the first 0 by the seed bounds in Witt-gold.md. This condition also holds after the Z plus and return transitions used in that note. Only the strict interior precisions above will be used in the matrix proof.

After the first sign $s$, set $Y=-sX^2$ and $β=s$. At successive boundaries after pairs of signs replace $Y$ by $Y^3$. For $i≥1$ put
$$
r_i^*=\tfrac12(1-3^{-i}).
$$
Use power series $C,D$ which are finite sums of $Y^{r_i^*}$ with ternary coefficients. Interpret a column of polynomials $P(z)=(1+\sum c_i z^i,\sum d_i z^i)^T$ as this pair of sums, with $c_i,d_i$ the respective coefficients. Set $A=Y(1+C)$ and $E=Y^2D$. At every boundary the following congruences hold in units of $v(Y)$,
$$
r_{2h}=A^Q+O(3Q/2),\qquad
r_{2h+1}=(β A^2+E)^Q+O(5Q/2).
$$
Here $O(x)$ denotes terms of order at least $x$ in the indicated units. The odd initial precision requires positive even positions of Z of order at least $5Q$. This stronger condition holds for the seed opening zero (at least $5.4Q$), Z plus and Z return. Use the matrix only at such starts. The weaker clean states in the old graph continue to use its earlier rule. Thus $P=(1,0)^T$ initially.

Take signs $a,c$ in order. Set $b=β-a$ and $l=a-cb^2$. After the first sign the even and odd entries are respectively
$$
(bA^2+E)^Q+O(5Q/2),\qquad
(A^3+aA^4)^Q+O(9Q/2).
$$
For the second application the new even entries are powers of
$$
A'= A^3 + l A^4 + c b A^2 E \pmod{O(9/2)}.
$$
The odd ones are powers of $bA^6+E^3$ modulo $O(15/2)$ at the base scale. Indeed the scalar odd contribution starts at 8. Carry orders into the first intermediate positive even and odd positions are at least $3Q$ and $6Q$, respectively, using the lower bounds on both inputs before cancellations. At the second step they are at least $6Q$ and $9Q$. These bounds follow from weighted homogeneity. Since $E$ has order at least $7/3$, its square can be omitted from the expression for $A'$. Subtracting $b(A')^2$ gives
$$
E'= E^3 + b l A^7+c b^2 A^5 E \pmod{O(15/2)}.
$$
In these formulas unknown endpoint terms in $A,E$ only affect the excluded endpoints or higher orders. The actual new first coordinate may therefore replace $A'$ in subsequent expansions to the same precision.

Divide by $Y^3$ and $Y^6$ respectively. Since $C,D$ have orders at least $1/3$, quadratic corrections multiplied by $Y$ are beyond relative order $3/2$. Cubing a term retains its index in the new variable. Multiplying by $Y$ moves it from index $i$ to $i+1$, since $(1+r_i^*)/3=r_{i+1}^*$, with $r_0^*=0$. Thus the exact update on these coefficients is
$$
\boxed{P' = \left[I+z\begin{pmatrix}1\\ b\end{pmatrix}
\begin{pmatrix}l&cb\end{pmatrix}\right]P,\qquad β'=b.}
$$

If the next sign equals $β≠0$, the leading terms cancel and the first coordinate exposes $E$. If the second polynomial has first nonzero term at index $j$, the order ratio at this stop is exactly
$$
2+r_j^*=\frac{5·3^j-1}{2·3^j}.
$$
If the polynomial vanishes, the matrix alone does not decide the stop. A nontied sign gives ratio 2. Each pair reaches triple order even across an undecided first stop.

### Repetition law

Start with sign 1. One 2111 block uses pairs $(2,1),(1,1)$ and returns $β$ to 1. In the field its matrix is
$$
M=(I+zF_2)(I+zF_1),\quad
F_1=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad
F_2=\begin{pmatrix}0&1\\0&1\end{pmatrix}.
$$
In particular $L=F_1+F_2$ has $L^2=I$ and lower-left entry $-1$. Write $t=qu$, $q=3^{v_3(t)}$. As $M=I+N$, characteristic three gives $M^q=I+N^q$. The leading term of $N^q$ is $z^qL$ because $q$ is odd. Hence the second coordinate of $M^t(1,0)^T$ starts at degree $q$ with coefficient $-u≠0$. The last sign 1 is a tie. Multiplication of the entering order $2·3^{2t}$ by the exposed ratio gives exactly $S_t$. No intermediate sign in any of the 2111 blocks is tied at the first of its two steps.

For resetting, use half the incoming T order as the unit. The tie produces order $m=5-3^{-q}$ strictly between 4.5 and 5. The following coordinate has order 6, positive even positions have orders above $12Q$, and odd positions have order $6Q$ as in the P calculation in Witt-gold.md. The first zero retains $m$ and produces G with odd orders above $12Q$ and positive even orders $18Q$. A second zero retains $m$ and gives Z plus. Its first positive coordinate has order greater than $3m$ and its second greater than $5m$. Moreover the bounds on all positive even coordinates exceed $5mQ$. This proves free concatenation and allows the older blocks that also reset to Z plus.

### Further memory consequence

No finite deterministic machine with fixed multiplicative transition and final weights can compute these factors. Repeating 2111 would eventually cycle with some period $p$, making $S_{t+p}/S_t$ constant on each sufficiently late residue class modulo $p$. Along $t=p·3^k$ this ratio varies since $v_3(t+p)=v_3(p)$ and $v_3(t)$ grows. This is a new witness for the multiplier obstruction from the earlier notes. It does not rule out finite Boolean memory. On this family the Boolean output is always yes.

## The remaining gold and the dimension calculation

On the old 11-digit picture there were 42,083 strict successes, 34,727 of them previously certified. The matrix refinement and the limited endpoint rule below bring the certified count to **36,045**. The 1,318 new words are in newgold, leaving 6,038 open. At depth 12 the corresponding totals are 104,941 certified among 126,235 strict successes. The computation checks all eight local orders at every predicted stop. The exact finite graph used for dimension bounds keeps less information than the uncapped formula.

**Limited endpoint rule.** At a plus Z let its odd positions begin with $(jX^3)^Q$ up to strictly higher order, with $j=0$ or $-1$, and its positive even orders exceed $5Q$. This follows at a zero from Z by shifting the positive even bounds. At a zero from G with $m<6$ the shifted orders are $18Q>3mQ$. In the plus case with $m=6$, the odd leading terms are minus the cubes and their powers by the W expansion in Witt-gold.md. These are all the plus entries used. With $A$ now the actual first coordinate after sign $s$, its first odd error is $H\sim(1-j)X^5$ and the next odd error begins with $H^3$. Its index 2 agrees with $A^3$ through degree 9. These statements use the low scalar checks in scalar.py at degrees 5, 9 and 15. For example $A=-sX^2+jX^3+o(3)$, so $sA^2=sX^4+jX^5+o(5)$. The shifted index 3 contributes $jX^9$ into index 2, as required. After exactly one pair with $bl=0$, the base odd error through the endpoint is $H^3+c b^2 A^5 H$, with coefficient $(1-j)(1-s c b^2)$ at degree 15. If nonzero, the next tied sign gives ratio 5/2. The immediate tie on entering plus also gives 5/2 in T units. After more pairs the code discards this endpoint test. It would be unjustified to extrapolate the degree-9 scalar cancellation at higher indices. The main theorem uses only exponents strictly below this endpoint.

The additional G transitions have $14/3≤m≤5$. Their sign leads to the I regime with even and odd orders $(2m,18)Q$ alternating ratios $9/m$ and $m/3$. A zero leads to clean Z if the current ratio exceeds $14/9$ and plain Z otherwise. All other transitions are the earlier ones.

For a finite sufficient graph truncate $P$ modulo $z^5$, keeping a flag via the stored length for loss of endpoint information. Discard any tie the retained coefficients do not settle, except for the explicitly permitted checkpoint recoveries. These are conservative omissions. Each digit gives at most one outgoing edge. For the reachable adjacency matrix $M$, spectral.py uses $v=M^{90}\mathbf1$ and bounds the spectral radius between the smallest and largest ratios $(Mv)_i/v_i$ using rational arithmetic. The usual cylinder counting and positive eigenvector mass argument in Witt-gold.md gives dimension $\log_3\rho$ for each graph.

| Graph | States | Growth rate, rounded | Lower bound on true Hausdorff dimension |
|---|---:|---:|---:|
| Strict | 59,497 | 2.9093882594 | 0.97208346 |
| Checkpoints | 59,951 | 2.9739658571 | 0.99206642 |

The graph sizes are not memory minima. The same estimates apply to persistent splits after a shortest split witness. To see the start-state issue, W000 reaches plus. All transitions from the special opening seed Z are also available from plus, with the same polynomial column and possibly additional endpoint successes. Induction on the digit word gives inclusion of the seed language. The earlier result on full Assouad dimension still applies. Full Hausdorff dimension and measure remain open.

## Three zeros and protection

The p10 table covers **every** suffix of length through 10 after 000. There were 88,573 stops including the padded starting point and no failure. All 29,524 overlapping stops agreed with the earlier census. As an independent input model using the same arithmetic kernel, start the residual at the formal vector $[X]$. The compatible suffix vector is $\sum_{i≥0}V^i[X]$, used in pure.cpp. Its first-coordinate order for each suffix exactly predicts the multiplier observed for the four real seeds. The largest formal orders by suffix length 1 through 10 are 2, 5, 6, 15, 18, 45, 54, 141, 162 and 423. Agreement to this horizon does not imply permanent safety.

Let $K(n)$ be the fewest opening zeros such that all continuations of length $n$ pass every stop, with no requirement about longer padding. The exact values are 1 for $n=1$, 2 for $2≤n≤7$ and 3 for $8≤n≤10$. Without padding the first signs fail. With one zero, 11 and 22 are the first bad suffixes. With two zeros there are four shortest bad suffixes, 12221112, 12222112, 21111221 and 21112221. A first failure under 000 must now have total length at least 14.

A uniform bound for *all* larger padding lengths follows cheaply. After $k≥1$ zeros the positive coordinates at index $j$ have orders at least $(2j+2k-3/2)d$ in original seed units. For $k=1$ this follows from Z. For the induction use the digit-sum carry argument in Witt-gold.md. A shifted factor at index $i<j$ leaves weight $3^j-3^i$, requiring at least $2(j-i)$ other factors each of order at least $d$. Thus if $M_n$ is the largest formal first order through depth $n$, any $k$ with $2k+1/2>M_n$ protects the whole finite tree. For instance every $k≥212$ works at depth 10. This is only a sufficient bound. The calculation for exactly three zeros is much stronger at that particular starting prefix.

As a separate stress test high.cpp compares $[X]$ with a residual modified at coordinate 1 by $±X^7$. All 2,752 length-14 sign strings starting in 1 whose last step is tied by the leading sign rule gave equal final orders in these three models. This does not test the entire tail of the true seeds, so it is not an extension of the exhaustive depth-10 result.

## Diagonal pairs

Compare exact scale or the failure symbol on (31,62) and (35,58). The entire new 000 subtree has common scales and hence no diagonal disagreement. To target nonuniform arithmetic, classify all length-12 words by four bits recording disagreement of normalized orders within each diagonal at each independent place. There are nine observed nonzero masks. In each mask choose the two histories with smallest maximum local order, using lexical tie-breaking. Test all three children of each. Of these 54 deliberately selected length-13 words, 48 fail for all seeds and six split with only 31 and 62 scaling equally. No diagonal verdict or scale differs. This is a targeted test, not a full thirteenth level.

The infinite block theorem gives a common scaling action on any local profiles in the requisite starting state. In particular one can choose a shortest split W such as 10111221 and append 000 followed by any sequence of the new blocks. The two successful seeds retain their common scale and the other two retain their mismatches. This constructs infinite families on both sides of the diagonal split. Equivalence within the pairs on arbitrary words remains a conjecture.
