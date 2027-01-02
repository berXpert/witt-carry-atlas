# Multiplication of implicit matrices

[Package and examples](README.md) · [Independent sparse replay](examples/ranks.py) · [Chapter 20](../README.md)

**Practical result.** On a local run two dense rules with $2^{128}$ rows and columns gave their first exact weighted product entry in 185 ms. Repeated entries took about 0.83 ms each. The critical operation was summing the weights of middle records that give the same answers. At depth nine a table of 19,683 sums did that job. An additional tree index with 29,524 sums supports fast point queries. These counts exclude permutations, temporary arrays, coefficients and Python object overhead.

**Research result.** At this same depth, changing the length of Chapter 20 words from 249 to 250 changes the eventual rank of the cancellation matrix modulo three from 1 to 73. For length 250 the library represents the trillionth power by one 83 by 83 matrix and two sparse maps. A second computation using sparse dictionaries agrees on every key pair.

## The multiplication rule

Associate a key $X(i)$ in $\{0,\ldots,3^m-1\}$ with each record $i$. Let $U_X[i,x]=[X(i)=x]$. The $U$ matrices are conceptual. Each row selects one bin. The product of $A=U_X F U_Y^T$ and $B=U_Z G U_W^T$ with optional middle weights is

$$
A\,\mathrm{diag}(w)\,B
=U_X F M G U_W^T,\qquad
M_{yz}=\sum_{i:\,Y(i)=y,\,Z(i)=z} w_i .
$$

Grouping a vector by column key, applying the middle factors in reverse order, then gathering by row key implements the product. This identity works for rectangular matrices. The code retains the factors, including when a product falls outside the original family.

* **Same labels.** $M$ is diagonal. For two equality kernels it is the entire middle calculation. For two prefix profiles, $F=\sum a_i E_i$ and $G=\sum b_j E_j$, where $E_i$ indicates agreement through $i$ trits. Each subtree stores the sum of its leaf masses. A pair of subtrees is disjoint or nested, so a point query charges the intersection to the deeper node. At a tie charge it to the left. Cumulative sums of coefficients through the common prefix give $O(m)$ operations after the keys are known. The [index](wittmatrix/tree.py) also implements an upward sum and downward accumulation for a full key vector in $O(3^m)$.
* **Different labels.** Explicit records can carry two keys. The sum is a scatter over matched pairs. Separate marginal counts lose information. For instance, the lists $(0,1)$ and $(1,0)$ have the same counts, but pairing either one with $(0,1)$ gives different matrices. In particular, $K^2$ and $KK^T$ usually differ.
* **Implicit weights.** For a word of length $L$, push the key histogram through the four letter permutations at each position, multiplying by the local weights. This costs $O(4L\,3^m)$ operations after compiling the permutations. A weight depending on neighboring letters needs the last letter as extra state and costs $O(16L\,3^m)$. For the suffix map, process positions from the opposite end, reversing transitions while preserving the meaning of the weights. [Word tests](tests/test_words.py) compare against the original sign-pair polynomials and all short words at the listed cutoffs.

In the [demo](examples/demo.py), $L=64$, $a_k=1$ and $b_k=3^k$. For the four letters $j=0,1,2,3$ the first weighting assigns $1+((i+j)\bmod4)$ at position $i$, starting at zero. The total weight is $10^{64}$. The second weighting keeps exactly $4\cdot3^{63}$ words with no equal neighbors. The entries at lexicographic indices $(32,58)$ are respectively

~~~text
104999745973642513003306486332549676743885932889166447028392240846
48071457188055178148655855440895
~~~

These are word indices. Their slope keys are computed separately. A single word key uses $O(Lm+m^2)$ scalar work here. The first query creates a subtree index. The product can also act on compact inputs without building that index.

## A family closed under multiplication

On all $3^m$ ternary keys in order with no repetitions, the middle multiplicities are uniform. Then

$$
E_i E_j=3^{m-\max(i,j)}E_{\min(i,j)} .
$$

Indeed, a shared middle key must satisfy the two prefix constraints. They agree up to the shorter prefix or there are no choices. When they agree, the longer prefix fixes exactly $\max(i,j)$ trits.

For $H_aH_b=H_c$, put $s_k(a)=\sum_{j\ge k}3^{m-j}a_j$ and $s_{m+1}=0$. Collecting equal indices once gives $c_k=s_k(a)b_k+a_k s_{k+1}(b)$. This is one pass from the leaves to the root. Solving the same equations for the identity produces rational inverses or modular inverses when all $s_k(a)$ are units. Necessity also follows by decomposing over the rationals into constants and within-parent contrasts, giving the integer determinant as a product of the suffix sums with positive multiplicities. The polynomial identity survives reduction modulo any integer. For depth 100 the exact product and inverse each fit in 101 coefficients. This counts scalar operations and storage slots. Large integers and denominators can dominate the cost.

One additional shortcut holds modulo $3^h$. Write $H=a_m I+R$. Every term of $R^j$ contains $3^{j-1}$ for $j\ge1$ by the product identity. Since $j\binom{3^h}{j}=3^h\binom{3^h-1}{j-1}$ and $j-1\ge v_3(j)$, all terms containing $R$ vanish in $H^{3^h}$. The result is $a_m^{3^h} I$. Arbitrary repetitions of keys break the uniform multiplication rule, which is why the general product retains its middle factor.

## When a power shrinks

Use the [four sign blocks](../notes/Witt-tensor.md) A through D in order 2111, 2112, 2211, 2212. Their projective maps $g$ come from matrices congruent to the identity at $z=0$ over $\mathbb F_3$. Use slopes through degree $m$, starting with degree one. A word acts by applying its letters in order. Write $P(w)=g_w(0)$ and $Q(w)=g_w^{-1}(0)$. [Cancellation](../notes/Witt-inheritance.md) through this precision is the matrix $K_L[u,v]=[P(u)=Q(v)]$ on length-$L$ words.

$$
K_L^e=U_P B_L^{e-1}U_Q^T,\qquad
B_L[x,y]=\#\{w:Q(w)=x,\ P(w)=y\}.
$$

This table counts **one** shared word. A power of $B_L$ counts walks between keys. One specific length family lets us replace the table by a much shorter calculation.

### Why the middle word can shorten

Let $T$ sum the four simultaneous pullbacks on functions of pairs of slopes, so $(Tf)(X,Y)=\sum_g f(g(X),g(Y))$. Then $B_L[x,y]=(T^L \mathbf1_{(0,y)})(x,0)$. For $g(X)=(c+dX)/(a+bX)$,

$$
g(X)-X=\frac{c+(d-a)X-bX^2}{a+bX},\qquad
g(X)-g(Y)=(X-Y)\frac{ad-bc}{(a+bX)(a+bY)} .
$$

The first numerator has an explicit factor $z$ throughout. The ratio multiplying $X-Y$ has constant term one. Off the diagonal, fix the degree $r$ and value $e$ of the leading difference and write $X=Y+z^r(e+D)$ with $D$ starting at degree one. This part of the pair space is invariant. Each trit of degree $i$ in $Y,D$ changes by a polynomial of weight at most $i-1$ when a degree-$j$ trit has weight $j$. This follows by expanding unit denominators and using the explicit $z$ in each correction.

Every function of the trits over the field has a polynomial representative with individual exponents at most two. Substitution preserves the leading term by weight. Four copies sum to one modulo three. Thus $T-I$ strictly lowers weight. The maximum weight on this part is $m(m+1)+(m-r)(m-r+1)\le2m^2$. On the diagonal it is $m(m+1)$. For the first power $q$ of three strictly above $2m^2$, the characteristic-three binomial identity gives $T^q=I$ modulo three. Cubing an integral matrix $I+3^j A$ increases its guaranteed precision by one trit for $j\ge1$. Hence

$$
B_L=B_{L\bmod(q3^{h-1})}\pmod{3^h}.
$$

Only the middle shortens. Both exterior key maps keep their full word lengths. This is a sufficient period. Its minimality is open here. The proof requires the unweighted four-letter sum. The [direct two-trit test](tests/test_bridge.py) checks an independent pair recurrence at lengths 0, 3, 5, 29 and 83 across several moduli.

### Finite evidence at depth nine

Here $q=243$. The [replay](examples/ranks.py) checks both key maps are onto at length ten, with minimum counts 24 and 14. C fixes zero, so padding the prefix words on the left and suffix words on the right proves full coverage for all longer lengths. Each exterior selector then has a one-sided inverse over the field. The rank of $K_L^e$ is exactly the rank of $B_L^{e-1}$. The first power has rank 19,683 in every row below.

| $L$ | Rank of square | Rank of cube | Eventual rank | First power at that rank |
|---:|---:|---:|---:|---:|
| 243 | 1 | 1 | 1 | 2 |
| 244 | 3 | 1 | 1 | 3 |
| 245 | 9 | 1 | 1 | 3 |
| 246 | 33 | 1 | 1 | 3 |
| 247 | 129 | 1 | 1 | 3 |
| 248 | 507 | 19 | 1 | 4 |
| 249 | 1,929 | 374 | 1 | 8 |
| 250 | 6,492 | 3,340 | 73 | 37 |

The replay enumerates $4^r$ residual words for $r=0,\ldots,7$, builds sparse counts, multiplies and performs exact elimination modulo three. It stops at the first equal consecutive ranks, with a cutoff at $B^{100}$. Nested images of equal dimension coincide, so the rank stays constant thereafter. The last required comparison is $B^{36}$ against $B^{37}$. For lengths 243 through 249 the resulting table has a single 1 at $(0,0)$, giving a block of ones on the words that cancel by themselves. For length 250, $K^{37}\ne K^{38}$. Rank stabilization alone cannot replace further powers by the same matrix.

### Compiling the trillionth power

For the sparse table $B$ remove a key from the middle if there is no length-$t$ walk into it or no length-$t$ walk out of it. Call the remaining set $S_t$. Every interior vertex of a walk of length $d\ge2t$ that is at least $t$ steps from each end must be in $S_t$. Therefore

$$
B^d=B^t[:,S_t]\,(B[S_t,S_t])^{d-2t}\,B^t[S_t,:].
$$

At $L=250$ the residual length is seven. With $t=18$ the set has **83 keys**. The end factors have 1,138 and 3,004 nonzero entries. Binary powering uses the 83 by 83 middle. This size comes from path support. Cancellations and linear dependencies over the field reduce the stable rank further.

For $d=10^{12}-1$, the replay separately squares and multiplies the original sparse residual table. It finds 203 nonempty rows and **7,167 nonzero key pairs**. It decodes the optimized plan independently and checks dictionary equality, covering zero entries too. This checks every entry of the implied $2^{500}$ by $2^{500}$ product conditional on the period argument and the key maps. The test uses the same word generator as the library. It does not enumerate length-250 words.

## Local benchmarks

[Benchmark script](examples/benchmark.py), arm64, Python 3.9.6, NumPy 2.0.2. One warmup per operation, then five measured calls, or 21 for repeated entry queries and the uniform case. Times are medians in milliseconds. They exclude random input generation and result validation. Rerun locally before making performance decisions.

| Input and operation | ms |
|---|---:|
| 512 rows, assign three key arrays and compose | 0.040 |
| 512 rows, apply implicit product to explicit float64 vector | 0.053 |
| 512 rows, dense NumPy (A @ B) @ v | 0.621 |
| 512 rows, dense NumPy A @ (B @ v) | 0.072 |
| 1,000,000 rows, assign three key arrays and compose | 6.111 |
| 1,000,000 rows, apply to explicit float64 vector with full output | 3.863 |
| $2^{128}$ rows, weighted product through first exact entry | 185.274 |
| $2^{128}$ rows, repeat entry including both word keys | 0.828 |
| $2^{128}$ rows, apply to 19,683 integer sums with keyed output | 13.701 |
| $2^{128}$ rows, exclude repeated neighbors through first entry | 554.858 |
| $2^{500}$ rows, compile trillionth power modulo three | 56.944 |
| $2^{500}$ rows, apply to 19,683 sums modulo three | 9.029 |
| $3^{100}$ rows, exact uniform product | 0.129 |
| $3^{100}$ rows, rational inverse of the all-unit profile | 0.702 |

The 512-row control uses depth four. The million-row experiment uses depth nine. Both use random preassigned integer keys, NumPy seed 35 and real hierarchical profiles. Dense timings start with both matrices already expanded. At 512 rows the two dense matrix-vector products together cost less than building **and** applying an implicit product once. The case for grouping gets stronger when data arrive grouped, the product is reused, or the dense matrices exceed memory. A single dense million-square float64 array needs 8 TB. The million-row comparison checks all outputs against sequential application. The 512-row case additionally checks against NumPy's dense product.

## Boundaries and failed guesses

* Compact entry rules alone do not guarantee a compact product. A mismatched middle needs a joint distribution. At depth nine, the **integer** length-64 product with opposite middle orientations is refused. The transposed, aligned product works. Products of two dense profiles need not give another profile on nonuniform keys.
* The implementation caps a sparse bridge at ten residual letters, with a dense pair recurrence up to depth five as a fallback. Its working table then has $3^{2m}$ entries. The path search tests up to 32 steps and admits cores up to 96 keys. It stops early if the first overlap exceeds 4,096. Sparse end compilation stops above 65,536 entries. These are engineering choices. Failing a shortcut says nothing about impossibility.
* Graded cross-orientation powers also have a shortcut through at most three residual letters. The general key-space power path handles up to 81 keys. Otherwise powers may retain repeated factors. A high power of an already composed **pure** cancellation matrix is flattened to the original base. Arbitrary composed products lack that simplification.
* Tree solves work in float64 for positive shifts and nonnegative single profiles. Directly subtracting the solved potential can turn a small answer into zero at large populations. The public solver propagates subtree means and residuals. The tests include a population of $2^{128}$ and an equality coefficient of $10^{20}$. Conditioning, underflow and overflow remain concerns. Uniform inverses are available separately in exact arithmetic.
* Explicit records and arbitrary supplied vectors still cost at least one read each. A request for all entries still costs one write per entry. The key count grows exponentially with precision. Exact integers grow with word length and exponent. The 512 MiB estimate on some diagonal powers limits the digit payload only. There is no global memory bound. No result here changes the exponent of general dense multiplication.

## Reproduce

From this directory, with NumPy installed and Python assertions enabled, run

~~~sh
python3 -B -m unittest discover -s tests -v
PYTHONPATH=. python3 -B examples/demo.py
PYTHONPATH=. python3 -B examples/ranks.py
PYTHONPATH=. python3 -B examples/benchmark.py
bash ../run.sh quick
~~~

To build a local wheel with setuptools and wheel already installed, run

~~~sh
python3 -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir dist .
~~~

Base `4139cae1322ade352f797564576cad01268fa247` on fetched main. The earlier implicit operator study `c4a22958` motivated the period argument and the 64-letter example. The implementation and replay here run from the integrated chapter without importing that branch. The results above combine algebraic arguments, finite checks and local measurements. A separate code review exercised small dense controls and flagged nested powers for the regression suite. No Lean files changed and no claim of priority is made.
