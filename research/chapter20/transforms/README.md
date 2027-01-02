# Which layer makes a matrix easier to multiply?

[Chapter 20](../README.md) · [Slope arithmetic](../tree/35-inside-35.md) · [Reproduce](check.py)

**Start with a question about 35.** Which numbers pass with the same partners as 35? At four trits, take all 81 partners, multiply modulo 81 and append the digit 1. Each of 35, 58, 8 and 62 passes with 40 partners. The pairs (35, 8) and (35, 62) each share 24. The pair (35, 58) shares only 20, even though 35 and 58 have the same scaling future through depth ten. For this question the low three trits of 35 suggest better neighbors than its future class. This example alone gives no general rule for selecting neighbors.

Here are three ways to use different representations, plus an encoding check. The first computes every similarity score. The second explains missing blocks of a matrix. The third counts cancellations without forming the matrix.

## First try the literal matrix product

The [slope ring](../tree/README.md) gives a direct algorithm for arbitrary matrices with entries modulo 81. Encode $a$ as $R_a$ truncated modulo $z^{81}$ over $\mathbb F_3$. Replace multiplication by substitution and addition by $U\oplus V=(U+V)/(1+UV)$. The replay computes

$$
\begin{pmatrix}5&2\\35&58\end{pmatrix}
\begin{pmatrix}7&62\\3&8\end{pmatrix}
\equiv
\begin{pmatrix}41&2\\14&42\end{pmatrix}\pmod{81}.
$$

For example the first output comes from $(R_5\circ R_7)\oplus(R_2\circ R_3)=R_{41}$. This tests the idea on actual entries. The direct encoding stores 81 coefficients for a four-trit value and still needs eight scalar compositions in this example. The following experiments move the representation to the matrix indices, where many entries can share a calculation.

## 1. Compute a similarity matrix using ratios

Let $N=3^m$, $m\ge1$, and $M_f[a,b]=f(ab\bmod N)$ for $0\le a,b<N$. In [the modular table](../data/81.csv), $f$ is row 1. Its entries indicate whether the product passes the [one-digit test](../notes/Witt-product-memory.md). The integer product $M_f M_f^T=M_f^2$ counts passing partners shared by each pair. Ordinary integer **counts** here use modular **addresses** throughout.

For an entry $(a,c)$ set $d=\gcd(a,c,N)$, $q=N/d$. Handle $(0,0)$ by $N f(0)g(0)$. Otherwise at least one of $a/d,c/d$ is a unit modulo $q$. If necessary exchange the two addresses and the two functions to put the unit first. Set $t=(c/d)(a/d)^{-1}\bmod q$. As the partner varies, $x=(a/d)b\bmod q$ visits every residue $d$ times. Hence

$$
(M_f M_g)[a,c]=d\sum_{x=0}^{q-1} f(dx)\,g\big(d(tx\bmod q)\big).
$$

Cache once per $(d,t)$ and orientation. In a square the orientation disappears and a unit $t$ gives the same dot product as $t^{-1}$ by changing variables. Of the $2q/3$ units only $\pm1$ are self-inverse, since 3 cannot divide both $t-1$ and $t+1$. Together with the $q/3$ nonunits this gives $2q/3+1$ representatives per $q>1$. Over $\mathbb F_3$ every $d>1$ term vanishes.

| Product at $N=81$ | Representative dots | Positions across those dots |
|---|---:|---:|
| Direct full product | 6,561 | 531,441 |
| Direct symmetric square, upper triangle | 3,321 | 269,001 |
| Integer square using ratios | 85 | 5,041 |
| Integer mixed product using ratios | 161 | 9,841 |
| Ternary square using ratios | 55 | 4,455 |
| Ternary mixed product using ratios | 108 | 8,748 |

The entries can be returned by lookup or expanded to the full matrix. The geometric sum of the representative workloads is $O(N^2)$, even for different $f,g$. The input has only $2N$ free values. The [square exponent paper](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) concerns unrestricted formal matrix multiplication over a field. There is no change to that exponent here.

**What to benchmark.** Precompute the lookup plan once per width. Compare full overlap counts at 81, 243 and 729 with packed binary row intersections and population counts. Include input preparation, plan construction, memory, lookups and full output writes, and time a second batch reusing the plan. A dot position on binary entries can cost much less than a general scalar multiply. All figures above count work in a specified algorithm. No runtime gain or optimality is claimed.

## 2. Use the slope expansion as a basis

The [address identity](../tree/35-inside-35.md#2-multiplication-is-substitution) gives $K(R_a)=K(z)^a$. Write $u=K(z)-1$. At precision $u^N$ this is $(1+u)^a$ with $(1+u)^N=1$ in characteristic three. Take its coefficients as columns of a matrix of functions of the address,

$$
L[a,j]=\binom aj\bmod 3,\qquad T_f=L^{-1}M_fL.
$$

This is an invertible Pascal matrix. Factoring $(1+u)^a$ by the trits of $a$ gives one stage of $N/3$ three-point operations per trit, so either direction costs $O(N\log N)$ field operations per vector. Conjugation always preserves multiplication. The useful extra property here is that **every** $T_f$ is upper block triangular with blocks of size three. If a signal uses only the first $3k$ basis functions, applying any sequence of these matrices keeps it in the same $3k$ coordinates. Each update needs only the leading $3k$ square. A general full input can still use every block.

| Square over $\mathbb F_3$ | Nonzero entries before → after | Nonzero entries below the diagonal blocks after | Nonzero summands in direct square before → after |
|---|---:|---:|---:|
| [Products reduced modulo 81](../data/81.csv) | 3,132 → 1,674 | 0 | 123,984 → 22,376 |
| [Ordinary products retaining high digits](../data/7000.csv) | 3,443 → 4,260 | 2,095 | 152,889 → 224,158 |

The last column sums, over each inner index, its nonzero column count times its nonzero row count. It excludes basis conversion, indexing and additions. The replay checks both products after converting back. For a single modular square the ratio method already uses fewer positions. For arbitrary dense matrices this basis change alone gives no reason to expect savings.

**Try repeated updates.** For the particular modular table $M$ over $\mathbb F_3$, the first collision among $I,M,M^2,\ldots$ is $M^{68}=M^{14}$. Multiplying both sides by later powers proves a 54-step period from step 14. Thus $M^{10^{12}}=M^{28}$, also checked by binary powering. This finite cycle can accelerate queries for walk counts modulo three on the pass graph. It does not follow from triangularity alone. For changing filters, measure whether signals stay in a short initial part of the basis and compare against direct action, including conversion.

### Why the lower blocks vanish

Here is a finite algebra argument for arbitrary $m$. For $m=1$ there is one block. Otherwise let $n=N/3$ and write $a=a_0+3A$, $b=b_0+3B$, $j=3s+r$ with low trits $a_0,b_0,r$. By digit factorization the input column $j$ is $\binom{b_0}r\binom Bs$. For each fixed $a_0$ it suffices to show that the output, as a function of $A$, uses only $\binom Ak$ for $k\le s$. Indeed the three low-trit columns span all low-trit functions.

* **Unit rows.** For each fixed $t=ab\bmod N$, the partner $b$ is unique and its low trit is fixed. Its high part $B$ satisfies
  $$
  B\equiv \left((t-a_0b_0)/3-b_0A\right)(a_0+3A)^{-1}\pmod n.
  $$
  Choose $c$ inverse to $a_0$ modulo $n$ and represent the inverse in this formula by $c\sum_{i=0}^{m-2}(-3cA)^i$. This gives an integer polynomial $P(A)$ for $B$, affine modulo three. We can add a multiple of $n$ to keep it nonnegative on the finite domain. Since $s<n$, $\binom{P(A)}s$ modulo three depends only on $P(A)\bmod n$. In the falling factorial $Q=P(P-1)\cdots(P-s+1)$ all monomials of degree above $s$ have coefficients divisible by three. The coefficient of $\binom Ak$ in $Q/s!$ is its $k$th forward difference at zero. For $k>s$ the low monomials contribute zero and the remaining differences before division are multiples of $3k!$, since $\Delta^k A^\ell|_0$ counts surjections onto $k$ labeled points. Thus this coefficient vanishes modulo three. Sum over $t$ with the fixed weights $f(t)\binom{b_0}r$.
* **Rows divisible by three.** For $a=3A$, group partners by $b\bmod n$. Summing the top trit annihilates columns $j<2n$ because the sums of $\binom{x}{0},\binom{x}{1},\binom{x}{2}$ over the trits are $0,0,1$ modulo three. Otherwise we have exactly the size-$n$ problem with function $x\mapsto f(3x)$ and input $j'=j-2n$. By induction its largest possible index is $3\lfloor j'/3\rfloor+2\le s$, since $\lfloor j'/3\rfloor\le n/3-1$.

The checks also test every point indicator $f$ at sizes 3, 9, 27 and 81. Linearity covers every $f$ at those four sizes.

## 3. Turn cancellation into a lookup

Use the [four sign blocks](../notes/Witt-tensor.md) and the [cut between complete blocks](../notes/Witt-inheritance.md#3-what-must-cross-a-protected-tensor-cut). A prefix produces a column $P$ and a suffix a row $R$. Because $P_1,R_2$ are units, $RP$ vanishes through degree nine exactly when the nine trits of $P_2/P_1$ equal those of $-R_1/R_2$ modulo $z^{10}$. These slopes range over a different set than the address slopes in section 2.

For each suffix add its weight to the bin for its key. Each prefix then reads just one bin. This applies the implicit cancellation matrix to a vector, including arbitrary weights, using one grouping and one lookup per respective word once keys are available. Generating keys and writing the output still cost work.

For all $4^9$ prefixes and $4^{10}$ suffixes, all 19,683 bins occur on both sides. The integer dot product of the two histograms counts **14,007,708** matches among **274,877,906,944** pairs. The replay propagates counts through permutations of slopes and compares with one unsplit 19-block propagation using the same transitions. For uniform weights this unsplit computation is a competitive baseline. The result gives no classification beyond degree nine.

## 4. Keep a small correction when caching a future

The [F3 question](../ROADMAP.md#f3--minimum-supplementary-memory) supplies the future class for free. Write $x=a+3b+9c+27d$ with trits low first. One shared arithmetic tag over $\mathbb F_3$ is

$$
\big(a-c+d,\quad b-d+(c-d)(a+c+d)\big).
$$

For example 35 and 58 have tags $(0,1)$ and $(0,2)$. Using the [directed witness lengths](../data/pairs.csv), the tag separates all 120 pairs still tied at depth three. Classes only split, so it works at every greater horizon at width four. It fails on four pairs at depth two. A seven-member class at depth ten rules out one supplementary trit through that horizon. All $81^2$ pairs of linear forms leave a collision at depth ten. Adding constants cannot change a collision. Thus for depths three through ten one multiplication is optimal for a shared two-trit encoder built from affine operations and field products on the digits. The decoder can use the supplied class and a lookup. This does not reduce the four-trit cost of sending a whole factor with no side information.

## Evidence and reproduction

Source main `4139cae1322ade352f797564576cad01268fa247`. Published index `fe071ee0c4623ac8ec1f61808e45667ed991bb07` points at this same source. All 7,896 passage records were loaded from SHA-256 checked shards, including 175 Chapter 20 passages. These are research arguments and finite replays. No new Lean statements or claims of priority.

From the assignment root with Python and NumPy, leave assertions enabled.

~~~sh
bash research/chapter20/run.sh quick
python3 -B research/chapter20/transforms/check.py
~~~

The quick path checks the committed tables internally. The second command checks the small product directly on slope series. It also consumes those tables and the existing slope transitions. It checks all 6,561 entries for each ratio product, using row 1 and a second ternary function from NumPy's default generator seeded with 35. It also checks both basis changes, the power cycle, the histograms and the tag. Rebuilding the original Witt profiles is a separate [chapter replay](../CHECKS.md).
