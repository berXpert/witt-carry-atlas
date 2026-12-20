# Which ternary Witt order pairs are attainable?

**Research calculation · December 19, 2026**

This note gives an exact membership algorithm for any fixed pair, a complete table through 243, a classification of second orders, and exclusions for first orders. The proofs use finite computations and earlier carry results. The [second-coordinate classification in section 3](../../lean/STATUS.md#milestone-083-results) and the [minimum for 8/7](../../lean/STATUS.md#milestone-082-results) now have Lean proofs. The large paired table and the remaining exclusions in this manuscript have separate verification requirements.

## 1. Results and scope

Work over $\mathbb F_3[t]$ with formal $t$ and ordinary 3-typical Witt addition. Read the interior $w$ from low to high index. Include the empty word and all leading and trailing zeros. Let $U(w)$ be the final coordinate in $(1,w,0)+[t]$. Write
$$
A=U(w),\quad B=U(w0)-U(w),\qquad
d=\operatorname{ord}_t A,\quad e=\operatorname{ord}_t B.
$$
A first order here refers to the change in the last Witt coordinate, not an ordinary finite difference of a function evaluated on three field elements. The outer digits are excluded from all interior lengths.

* In the square $1\le d,e\le243$, precisely 903 pairs occur at some finite length. They reduce to 328 ratios. The table covers arbitrary word length. Its 118 different first orders do not exhaust the 123 possible first orders through 243, because some need $e>243$.
* The second orders are exactly the even integers at least 4 and the odd integers at least 15.
* Of the first orders 1 through 287, exactly 145 occur. The 142 missing entries include 3, 9, 27, 81 and 243. The combined case check also excludes 729. It does not settle $3^k$ for $k\ge7$, nor classify all orders between 288 and 728.
* The pair graph is a finite decision method at each fixed cutoff. I do not have a closed formula for all pairs simultaneously.

## 2. What reducing the fraction loses

| Ratio | All unreduced pairs inside the square for selected ratios |
|---|---|
| $8/7$ | $(63,72),(126,144),(189,216)$ |
| $9/4$ | $(24,54),(48,108),(72,162),(96,216)$ |
| $4/3$ | $(18,24),(36,48),(54,72),(72,96),(90,120),(108,144),(144,192),(162,216),(180,240)$ |

For $8/7$, even $(14,16)$ and $(21,24)$ fail. The smallest possible multiplier of $(7,8)$ is 9. The smaller candidates are all in the square, so this minimum is global.

For units $b=1,2=-1$ one has $U(wb)=B-bA^2$, and for a zero $U(w0)=A+B$. Only the most recent digit contribution changes in the ghost recurrence. Thus:

| Comparison | Pairs in the square | Next orders on 1 and 2 |
|---|---:|---|
| $e<2d$ | 252 | Both $e$ |
| $e=2d$ | 38 | One $2d$, the other strictly higher |
| $e>2d$ | 613 | Both $2d$ |

The zero branch has order $\min(d,e)$ except for a possible rise at $e=d$. For the unit tie exactly one sign cancels because the square of a nonzero leading coefficient is 1.

The pair alone cannot specify the next pair. Both 101 and 102 have $(4,8)$. Appending 1 gives 1011 with $(12,12)$ and 1021 with $(8,12)$. Appending 2 to 102 gives 1022 with $(13,12)$. Even knowing which sign cancels does not specify the size of the rise. For example 1001 has the same $(4,8)$, and appending 1 gives $(10,12)$.

### What would have to happen to obtain an odd first order?

In the computed graph, whenever $e<2d$ and $e\le243$, $6\mid e$. This includes paths with $d$ above the cutoff. This divisibility is an observation proved in the finite range, not a claim for all integers. It rules out direct transfer of any odd order through 243. Doubling always gives an even number. At its first appearance along a path an odd order greater than 1 in this range must therefore come from a cancellation on a unit or zero. Each of the 31 attainable odd orders above 1 through 243 has at least one witness coming specifically from a unit tie. Indeed the set of raised orders on those unit ties covers every attainable first order through 243 except $1,2,4,6,8,16$.

For $e=27,81,243$ the graph permits only $d=1$, even checking the overflow first-order label. These second orders cannot pass directly to the next first order because the square starts at degree 2. This explains one obstruction. A cancellation could in principle create a power of three without that power appearing as the previous $e$. An all-exponent proof needs to control that route too.

## 3. Classification of the second coordinate

The [Lean proof](../../lean/WittCarryAtlas/Examples/SecondSpectrum.lean) uses the certified degree-15 graph for exclusion and constructs the two families below. It works without the larger paired graph or any safety hypothesis. The [signed proof](../../lean/WittCarryAtlas/Ternary/ZeroCrossing.lean) also determines the precise continuation criterion following two zeros.

The finite graph at cutoff 27 excludes $1,2,3,5,7,9,11,13$. It has 191 explored states and 94 states after compression. All larger possibilities follow from two explicit families.

### Odd second orders

For $w=0^g$ the first order is 1 and
$$
e(0^g)=
\begin{cases}
4&g=0,\\
10&g=1,\\
2g+11&g\ge2.
\end{cases}
$$
The first three cases follow from the small graph. For the induction use the positive error rows $E_j$ defined in section 4, ignoring their common scale in order comparisons. A zero sends $A$ to $A'=A+B$ and $E_j$ to $E_{j+1}+P_j(A)-P_j(A')$, with $P_j(z)=z^{3^j}/3^j$ in unscaled notation. If $e>d$, the difference of the two divided powers starts at $e+(3^j-1)d$ with a unit coefficient. This follows from the binomial expansion, since the linear term cancels the denominator and all higher terms have larger degree.

At the empty word $E_j$ has order at least $H(j+1)$ for $j\ge2$, by the scalar leading-order estimate in tail/proof/run-law.md. Here $H(2s+1)=2\cdot3^s$ and $H(2s+2)=4\cdot3^s$. At 00 the bound for $j\ge2$ is consequently
$$
\min\{H(j+3),4+3^{j+1}-1,10+3^j-1\}>15+2(j-1).
$$
At $j=2$ the minimum is 18. The inequality persists with increasing index by the displayed formulas. Whenever all $E_j$ for $j\ge2$ are strictly later than $e+2(j-1)$, the $j=1$ equation gives the new order $e+2$, and the higher bounds persist since $3^j-1>2j$ for $j\ge2$. This proves the progression. In particular every power $3^k$ for $k\ge3$ occurs as a second order, with $g=(3^k-11)/2$.

### Even second orders

For $a\ge1$, take $v_a=(10)^{a-1}1$. Put $m=2^a$. The pairs are
$$
(d,e)(v_a)=(m,2m),\qquad
(d,e)(v_a0^g)=(m,(2g+1)m),\quad g\ge1.
$$
Here is a verification using the unscaled residual rows $a_j$ of section 4. Before a unit, at order $x$, require $\operatorname{ord}a_{2s}>(4/3)3^sx$ for $s\ge1$ and $\operatorname{ord}a_{2s+1}>(8/3)3^sx$ for $s\ge0$. These hold at the empty word from the initial row formula. On 1 the scalar corrections win strictly. The first order becomes $m=2x$, positive even rows have orders $3^s m$, and odd rows have orders $2\cdot3^s m$. This gives $e=2m$. On zero, the order stays $m$, the positive even rows have orders at least $2\cdot3^s m$, and odd rows at least $3\cdot3^s m$. This restores the required strict bounds. The new zero change has order exactly $3m$ because the old row 2 starts there and $P_1(A)-P_1(A')$ starts at $4m$.

For the following zeros the second order after two zeros is $5m$, since the old row 3 at the end of $v_a$ starts at $6m$. More generally after $g$ zeros the change equals
$$
a_{g+1}(v_a)-P_{g+1}(A_0)
+\sum_{j=1}^g[P_j(A_{g-j})-P_j(A_{g-j+1})],
\qquad A_i=U(v_a0^i).
$$
For $g\ge2$ the $j=1$ term starts at $(2g+1)m$. For $j\ge2$ the other differences start later since $3^j-1>2j$. The old row orders at $g=2,3$ are $6m,9m$, then triple every two steps, hence are later as well. This proves the formula by induction. To realize an even integer $2^a u$ with $u\ge3$ odd, take $g=(u-1)/2$. Pure powers of two at least 4 use $v_{a-1}$ with no extra zero.

## 4. Deciding an arbitrary pair

For any finite query choose a cutoff $K=3^m\ge\max(d,e)$ with $m\ge1$, scale $S=K$, modulus $3S$, and $L=2m+1$. All arrays are truncated through degree $K$. As in tail/proof/README.md, use scaled residuals $R_j$ from the Witt ghost equations, with $a_0=R_0$ and $a_j=R_j-R_{j-1}$ for positive $j$. Let $A$ be the coefficientwise lift of $a_0/S$ modulo 3. Write $P_j(A)=SA^{3^j}/3^j$ in scaled notation. Terms starting beyond the cutoff are discarded. Write $E_j=a_j-P_j(A)$ for $j>0$. Then $E_1/S$ reduces to $B$. Read the leading degrees of $a_0,E_1$ with an overflow sentinel $K+1$.

The usual residual shift on digit $b$ is $a'_j=a_{j+1}-f_{b,j}(A)$ with $a_L=0$. The formulas and denominator bounds are in the bundled earlier proof. They apply for every such $K$. For clarity, let $F_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i$. Then $f_{b,j}=S(F_{j+1}-F_j)$, including $F_0=z$. The initial $a_j$ are $f_{0,j}(t)-f_{1,j}(t)$. Coefficients after scaling are integral at 3 because the denominator at degree $i$ divides $i$ up to a unit at 3. At levels at least $L$ the normalized binomial coefficients stabilize to the required precision by the product formula. These facts justify the finite rows. Changing a lift by a multiple of 3 leaves the scaled transition unchanged modulo $3S$.

There are finitely many arrays over this finite modulus. Traverse all three continuations of each new array, including overflow states. This gives a terminating membership decision for any fixed pair without a bound on word length. The unoptimized size is prohibitive for large queries. The supplied C++ specialization is for $m=3,4,5$ and uses fixed-width integers. The abstract algorithm uses arbitrary precision if required.

### Precision used for the paired search

The program shadow.cpp computes transitions on the $a$ rows but caches states on $(a_0,E_1,E_2,\ldots)$. Its key includes the two capped orders and enough initial coefficients to preserve all continuation labels. Start with degrees $d,e$ capped at $K$ for the first two rows. For a child requesting precision $h_j$, request $h_j$ from parent error row $j+1$ if present. When a lower bound on an order is given by the overflow label, using $K+1$ is conservative.

For a zero write $l=\min(d,e)$. The row difference $P_j(A)-P_j(A+B)$ is homogeneous of degree $3^j$ and has at least one factor $B$. Thus request degree $h_j-(3^j-1)l$ in $B$ and $h_j-(3^j-2)l-e$ in $A$, plus $h_0$ in both. For a unit the new error is
$$
E_{j+1}+P_{j+1}(A)-f_{b,j}(A)-P_j(A').
$$
The direct request in $A$ is $h_j-(\min(3^{j+1},\operatorname{ord}f_{b,j})-1)d$. Also request $u=\max(h_0,\max_{j>0}(h_j-(3^j-1)d'))$ in the new response, where $d'$ is its capped order. Since $A'=B-bA^2$ modulo 3, this requires $u$ in $B$ and $u-d$ in $A$. Take maxima across every branch, discarding negative requests. Self-loops use the fixed point. Coefficientwise lifts may be chosen consistently through the requested degrees. Fractions in the unscaled expressions are combined before reducing.

For $3\nmid d$ the invertible parameter substitution in tail/proof/README.md reduces the required first-row precision. It applies unchanged to the positive error rows since these commute with substitution modulo $3S$ by lift invariance. Full retained strings are compared, so a hash collision cannot merge unequal keys. The paired graph at 243 has 3,569,879 explored states, reduced to 1,954 by iterating the signatures consisting of the two labels and three successor classes. A different calculation on raw residual rows agrees through 81. The complete first-order projection agrees with the earlier 243 graph on all paths, as checked by a traversal of corresponding states. The independent integer ghost recurrence checks each of the 903 pair witnesses.

## 5. Extending first orders and closing the case 729

The run law gives the lower bound $W=\prod H(l)$ over lengths of maximal nonzero runs. Without cancellation $d=W$. With cancellation $d\ge9W/8$. For $m$ nonzero digits, if $a$ counts odd runs plus twice the number of even runs, $W=2^a3^{(m-a)/2}$. In particular nonempty $W$ is even and the all-zero interior has $d=1$. A power of three above 1 therefore needs cancellation. The bound in tail/proof/run-law.md gives $m\le 2k-2$ for $3^k$.

| Nonzero digits | Weights relevant to 729 | Combined exclusion |
|---|---|---|
| 0–6 | all | Maxima $1,2,5,13,29,65,169$ |
| 7 | all | Maximum 377 |
| 8 | 108, 144, 192, 256 | Maxima 145, 261, 507. The earlier weight-256 calculation excludes 729 |
| 9 | 216, 288, 384, 512 | Maxima 361 and 585 for the first two. The other two exclude 729 |
| 10 | 324, 432, 576 | All three exclude 729 |

The last row omits larger weights ruled out by $9W/8$. The folders under prior contain the earlier case calculations as separate archives. The combination relies on those earlier results. The large earlier searches were not all rerun in this pass.

**New checks at eight nonzero digits.** For weights 108 and 144 traverse the 243 graph on every run shape, closing each gap under arbitrarily many permitted zeros. The only shape admitting overflow is $(5,1,2)$, of weight 144. Requiring at least two zeros in either internal gap bounds the output by 234 or 180. Thus both gaps must have length one to exceed 243. At cutoff 270, 135 leading zeros suffice since the positive error orders start at least at $2j$ and rise under the zero update to at least $2j+2g$ after $g$ zeros. At that point the state agrees with the stationary template $(SA,P_1(A),\ldots)$, with $A$ of order 1. Substitution of any such $A$ preserves the orders along all suffixes. The terminal run has length two. Before trailing zeros the row bounds are $e_1\ge3W/2$, $e_2\ge3W$ by the run estimates in tail/precision.md. After one trailing zero the next change is at least $3W>270$, and the bounds are nondecreasing. Therefore checking zero or one trailing zeros suffices. The 136 leading lengths, 256 sign choices and two endings give 69,632 checks. Only 252, 258 and 261 occur above 243 here. The result agrees with a separate reverse calculation. The two full spectra are

* $108:\ 108,126,132,135,137,141,145$.
* $144:\ 144,162,168,180,192,196,198,204,206,207,210,216,222,225,228,231,234,252,258,261$.

**Seven nonzero digits.** The folder seven adapts the weight-192 procedure in prior to all seven-digit run shapes, including arbitrary zero gaps. Forward closure records attainable shapes at each vertex. Reverse traversal starts from overflow, taking all predecessors compatible with the nonzero count. Zero tails are covered by the checked overflow stabilization in reverse_check.cpp. The comparison with a stationary suffix and the backward precision test are explained in tail/comparison.md and tail/precision.md. Their numerical counts refer to the older weight-192 run. Here 1,534 successful product comparisons have both factors exact, with maximum product 377. The other branches lead to 2,436 distinct suffixes. Expanding the first gap yields 15,864 words before leading zeros. The leading gap calculation checks 226,036 explicit cases plus the stabilized tails. All 464 shape-order witnesses are checked by integer ghosts. This refines the earlier seven-unit maximum to a list of exact orders.

**Other gaps through 287.** Beyond the 243 projection use the seven-unit spectrum, the eight-unit spectra for weights 108, 144 and 192, the uncancelled 256, and weight 216 at nine units. Weight 256 with cancellation starts at 288, and other omitted weights for nine units or more are at least 288. Ten units have minimum weight 324 and adding more units cannot lower this minimum. The resulting new gaps are

$$245,247,249,251,254,255,257,259,262,263,265,267,269,271,273,275,277,278,281,283,286,287.$$

The 145 affirmative examples through 287 were all checked directly. No monotonicity of the missing set under multiplication by 2 or 3 is assumed. For example 7 is missing while 14 occurs, and 11 is missing while 33 occurs.
