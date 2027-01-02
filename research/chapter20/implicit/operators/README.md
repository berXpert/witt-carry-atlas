# Computing with cancellation matrices without constructing them

[Summary](../README.md) · [Rank collapse proof](collapse.md) · [Implementation](atlas.py) · [Query a product](query.py)

The main distinction is between **the number of words** and **how many different answers they can require**. At precision nine an arbitrary function on the 19,683 possible slope keys can be an output. Every word with the same key gets the same answer. This gives a useful output format even when listing a single vector is infeasible.

## A pair of words

Use the [four Chapter 20 sign blocks](../../notes/Witt-tensor.md#1-the-experiment) A, B, C, D. A word is a sequence of these letters. Its length counts blocks, with four ternary digits per block. Let $g_w$ act on the ratio of the lower to upper entries of a column. In precision $z^{m+1}$, keep the $m$ coefficients of degrees 1 through $m$. Encode them as a base-three index, first coefficient most significant. Put

$$
P(u)=g_u(0),\qquad Q(v)=g_v^{-1}(0).
$$

The key $Q$ reads inverse letters in reverse order. The final lower entry of $uv$ vanishes through degree $m$ exactly when $P(u)=Q(v)$. This is the [chapter's cancellation criterion](../../notes/Witt-inheritance.md#3-what-must-cross-a-protected-tensor-cut). Vanishing to this precision leaves the later order unresolved.

Let $K_k[u,v]$ indicate agreement through the first $k$ coefficients, with $K_0$ all ones. Write $K=K_m$. The single-key indicator matrices $U,V$ for $P,Q$ would give $K=UV^T$. In practice store only the key indices.

* **Explicit weights.** Add each input $w_v$ to bin $Q(v)$ and return bin $P(u)$ for every requested row. Swapping the two key arrays applies the transpose. With $R$ rows, $C$ columns and $B=3^m$ bins, this costs $O(R+C+B)$ including all output entries once the keys are available. A traversal of the two four-way trees builds all keys in $O(R+C)$ after compiling four letter permutations and inverses. The vectorized compiler costs $O(m^2 B)$ and uses $O(mB)$ temporary storage. The implementation caps $m$ at 12. An arbitrary vector still requires reading all its values when every column affects the answer.
* **Factored weights.** If $w_v=\prod_i w_{i,v_i}$, push a histogram from zero through each position, multiplying by the four local weights on each transition. For suffixes reverse the positions and use inverse actions. This gives the exact same bin sums in $O(4LB)$ arithmetic operations and $O(B)$ working counts for $L$ sites. Integers can grow with $L$. The result is a lookup function on all rows, with $O(L)$ work for a previously unseen word. Sums of factored inputs work by linearity.
* **Why the rank can still be large.** Write $p_x,q_x$ for the numbers of rows and columns with each key. Reordering rows and columns independently leaves disjoint rectangles of ones. The rank over any field counts keys with $p_xq_x>0$ over the integers. Over the reals the nonzero singular values are $\sqrt{p_xq_x}$. These facts require no approximation. If every key is present, each of the $B$ output bins can vary independently by changing one input.

## A trillion positions with arbitrary weights

[check.py](check.py) uses ten letters per side and $m=9$. With $1,048,576$ rows and as many columns, even a bit-packed matrix needs 128 GiB. The 55,975,188 ones include all 19,683 keys. The input contains independent pseudorandom integers in $[-1000,1000]$ from NumPy seed 35.

| Step | Local median |
|---|---:|
| Compile eight permutation tables | 5.388 ms |
| Generate both key arrays | 5.330 ms |
| Apply $K$ including grouping and full output | 3.624 ms |
| Apply the dense sum of all ten thresholds, full output | 9.366 ms |

Two warmups and seven measured calls on arm64, Python 3.9.6 and NumPy 2.0.2. Separate timings exclude generating the random input and verification. The two key arrays and eight permutations occupy 9,018,464 bytes in total. This excludes input, output, Python objects, bins and temporary arrays. The ordinary result sums to −27,121,279. A separate sorted reduction checks every answer. Six full direct rows check both operators. A smaller independent test uses the raw sign-pair polynomial action on all 16,384 words of length seven, testing all thresholds through five. Also checked are signed inputs, the transpose, a dense product, integer promotion and a direct linear solve.

### Powers depend on orientation

For $G=KK^T$, each independent diagonal block is $q_x J_{p_x}$, with $J$ all ones. Its $s$th power for $s\ge1$ is $q_x^s p_x^{s-1}J_{p_x}$. Over $\mathbb F_3$, $G^4=G^2$ always. The replay finds rank 8,964 for $G^2$ at length ten and verifies the action on the input above.

For **$K^2$**, both keys come from the same middle word. A [separate argument](collapse.md) gives the rank-one result at length 243. Replacing that middle word by independent choices would invalidate the argument.

There is a second restriction on paths. The lower-left matrix entry divided by the upper-left entry gives $P$, and its negative divided by the lower-right entry gives $Q$. Both denominators start with one. Thus the two keys are simultaneously zero or have identical first nonzero index and opposite leading signs. Every directed edge in the word graph preserves that index and flips the sign unless both words are zero-key words. For odd $s$, the integer trace of $K^s$ is therefore $|Z|^s$, where $Z$ is the set of zero-key words.

At length ten the graph has **exactly ten strongly connected components**. Interpret each word as an edge from $Q$ to $P$ on the key graph. The word graph records which edges can be consecutive. In each nonzero sector the replay reaches all keys from one key and reaches it from all others. Thus any edge can lead to any other in that sector. The nine sector sizes in order are 699,051, 231,738, 78,564, 26,111, 8,658, 2,904, 1,096, 262 and 168. The remaining 24 words form the zero component. No all-length connectivity claim is needed.

## A dense product with $2^{128}$ rows and columns

[large.py](large.py) uses $L=64$ and $m=9$. Keep the base cancellation test but also measure **how long** two slopes agree. For level weights $a_k$ define $H_a=\sum_{k=0}^m a_k K_k$. With $a_k=1$ every entry is positive and equals one plus the number of initial trits in common. Put $b_k=3^k$. For a middle word $v$, value its letters A through D by $0,1,2,3$ and use $w_v=\prod_{i=0}^{63}(1+((i+v_i)\bmod 4))$. Its total mass is $10^{64}$.

The experiment computes $H_aw$ and represents the entire weighted matrix product $H_a\operatorname{diag}(w)H_b^T$. Store the suffix masses under each prefix of a slope key. This needs $1+3+\cdots+3^9=29,524$ integer sums. This figure is a count of stored sums, not the memory in bytes. The two dense factors have only a short rule and the diagonal weights have 64 local factors.

Let $S_k(x)$ be the mass in the depth-$k$ node containing key $x$. The vector value is $\sum a_k S_k(x)$. A downward cumulative pass obtains all key values in linear time in the tree size. To get the product entry at row keys $x,y$, let $d$ be their common initial length. Two selected subtrees are disjoint or nested. Charge their intersection to the deeper node, breaking ties toward $x$. This gives

$$
\sum_{k=0}^m a_k S_k(x)\sum_{j=0}^{\min(k,d)} b_j
+\sum_{j=0}^m b_j S_j(y)\sum_{k=0}^{\min(j-1,d)} a_k .
$$

An empty sum is zero. The two partial sums update along the two paths, so any single product entry costs $O(m)$ after key lookup. The 29,524 sums support other choices of both level profiles without rebuilding the tree. A full output dump still costs one write per entry.

The replay checks 25 entries against separate sums over all 19,683 middle keys, tests the threshold count against an unsplit 128-letter calculation, and checks the weighted checksum. For $C^{29}B^{35}$, the slope is $R_{35}$ because C fixes zero. Its weighted product entry against $(ABCD)^{16}$ is

~~~text
199998983894589330453843989598173965938397627213294507214632092823
~~~

## A full-rank system of the same size

Form the real, symmetric matrix $H$ using $b_k=3^k$ and **prefix keys on both sides**. Every level is a sum of outer products of group indicators, so $H$ is positive semidefinite. Set $N=4^{64}$ and solve $(I+H/N)x=f$, where $f=2$ for even D parity and zero otherwise. The identity makes the matrix positive definite and full rank. Its off-diagonal structure is still highly constrained.

For a node, suppose $t$ is the common contribution from its ancestors. Before adding the node's own contribution, let the sum of solutions below it be $F-Gt$. At the leaves $F$ is the sum of right-hand sides and $G$ the number of words. For diagonal shift $\lambda$ other than one, divide these initial values by $\lambda$. At an internal node add the child coefficients. The node's own contribution is $cX$, with $c=3^k/N$ and $X$ the solution sum there. Solving $X=F-G(t+cX)$ divides both coefficients by $1+cG$. Compute these pairs upward, then propagate potentials downward. Each output is its right-hand side minus the total potential, divided by the shift.

The two parities in each bin are counted exactly using a second factored histogram with D weight −1. The solve uses float64. The replay converts the two rounded answers in every bin to exact rational numbers with a common power-of-two denominator. It sums their interactions with integers and checks both parities across all bins. The maximum absolute residual over **every** equation was about $1.083\times10^{-15}$. Since the smallest eigenvalue is at least one, this also bounds the root mean square solution error. This structured problem gives no algorithm for an arbitrary dense linear system.
