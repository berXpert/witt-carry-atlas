# Which Witt coefficients are cheapest to carry?

**Chapter 16 review · 25 December 2026 · Ternary words, numeric outputs**

For four digits, **replace degree 160 by 156** in the canonical set. All 81 words remain recoverable. This single change lowers the middle rank from seven to six. At five through seven digits the canonical choices are optimal, with many ties. The evidence for larger lengths is a conditional bound and a conjecture.

## Scope and exact minima

Use the [Chapter 16 line model](https://github.com/berXpert/witt-carry-atlas/blob/9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d/research/chapter16/cost/README.md) and the [Chapter 15 response](https://github.com/berXpert/witt-carry-atlas/blob/9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d/research/chapter15/README.md) at the linked revision. Here $n$ counts digits, $m=n+1$ is the Witt index, and

$$
f_d(w)=[t^d]\big((1,w_1,\ldots,w_n,0)+[t]\big)_m.
$$

Choose exactly $n$ distinct degrees from $0$ through $3^m-1$ in advance. Count degree sets, even if two distinct degrees give identical functions. A set is valid if its ordered readings separate all $3^n$ words, including zeros. This is equivalent to a bijection onto $\mathbb F_3^n$. Fewer scalar readings cannot suffice. Input order is fixed, with $w_1$ first. The output is the vector of readings. Decoding, nearest-neighbor time, erasures, extra readings and one-hot output are outside this optimization.

The rows at cut $j$ are indexed by prefixes of length $j$. Columns are indexed by a suffix and one reading. Write $r_j$ for the rank over $\mathbb F_3$. Cost is $\log_2\prod_j r_j$ at unit spacing. All comparisons use integer products.

| Digits | Balanced degrees | Valid sets | Minimizers | Minimum ranks | Product | Cost | Canonical product |
|---:|---:|---:|---:|:---|---:|---:|---:|
| 1 | 2 | 2 | 2 | 1 | 1 | 0 | 1 |
| 2 | 9 | 13 | 4 | 2,2 | 4 | 2.000000 | 6 |
| 3 | 17 | 90 | 90 | 3,4,3 | 36 | 5.169925 | 36 |
| 4 | 31 | 330 | 12 | 3,6,5,4 | 360 | 8.491853 | 420 |
| 5 | 58 | 19,620 | 15,728 | 3,9,8,6,5 | 6,480 | 12.661778 | 6,480 |
| 6 | 65 | 32,730 | 15,584 | 3,9,17,9,7,6 | 173,502 | 17.404593 | 173,502 |
| 7 | 86 | 948,640 | 522,720 | 3,9,27,18,10,8,7 | 7,348,320 | 22.808983 | 7,348,320 |

**Exhaustive computer-assisted result.** At each length the displayed vector attains every cut minimum simultaneously. Consequently the same sets minimize every positive weighting of the cuts. This is a statement about the tested lengths. The canonical degrees are $3^m-3^i-2(m-i)$ for $1\le i\le n$. At seven digits their interior ranks also attain the Chapter 16 conjectured upper bound.

## Two and three digits

Write $x=w_1$, $y=w_2$. Direct interpolation gives

$$
f_{19}=f_{20}=x-1,\quad f_6=y(x^2+x-1),\quad
f_{13}=x+y-1,\quad f_{16}=x^2-x-y-1.
$$

For $\{6,19\}$, recover $x=f_{19}+1$ and $y=(x^2+x-1)f_6$. The multiplier takes values $2,1,2$, each its own inverse. For this pair the first cut spans $x-1$ and the multiplier. For $\{13,19\}$ the span is $1,x$. The canonical pair also needs $x^2$. Thus two mechanisms save one dimension, a shared affine span and a multiplicative reading with no offset.

The full list consists of one degree in $\{6,11,13,14,15,16\}$ paired with 19 or 20, plus $\{11,14\}$. Only **6 or 13 paired with 19 or 20** reaches cost 2. The relative saving is $1-2/\log_2 6=22.63\%$.

At three digits every solution chooses one from each row.

| Last digit used | Degrees |
|---:|:---|
| 1 | 66, 72 |
| 2 | 61, 62, 65, 67, 68 |
| 3 | 40, 41, 43, 47, 48, 49, 50, 51, 52 |

This gives $2\cdot5\cdot9=90$. Each depth-three reading alone has first rank 3. At cut two its slope and offset span two dimensions disjoint from the two lower readings for all 90 choices. The last rank is forced by bijectivity. These finite span claims are independently testable from the coefficient tables.

## Four digits and the missing column

The distinct profiles have middle ranks 6, 7 and 8, occurring 12, 264 and 54 times. Rank 8 occurs exactly when degree 204 is selected. The best product drops from 420 to 360, so the saving is $\log_2(7/6)=0.222392$ wire units or **2.55%** of the canonical cost.

Every optimum consists of one row $(a,b,c)$ below and one additional degree from $\{226,231,232\}$. Put $z=w_3,u=w_4$, $F_q=f_a(x,y,q,0)$, $G=f_b(x,y,0,0)$ and $P=f_c(x,y,0,0)$.

| $a$ | $b$ | $c$ | Verified relation in the prefix variables |
|---:|---:|---:|:---|
| 156 | 209 | 228 | $G=1-x-P+F_1$ |
| 156 | 211 | 225 | $G=-P+F_0+F_1+F_2$ |
| 156 | 212 | 228 | $G=x+P-F_1$ |
| 157 | 208 | 225 | $G=-1-x-P+F_0-F_1$ |

In these cases the fourth-digit slope is a nonzero constant. Its differences supply 1, and the first-digit reading supplies $x$ modulo constants. The third-digit slope is also a nonzero constant. The only possible extra column from that reading is $G$. The six functions $1,x,P,F_0,F_1,F_2$ have rank six in every row. The identities show exactly why the seventh column costs nothing. The original reading is still needed because these are identities between **suffix restrictions**, not dependencies among the four output coordinates.

For a finite lower certificate split the readings at the cut into $h$ that depend on a later digit and $n-h$ that only depend on the prefix. Let $H$ span all suffix restrictions of the first group and $L$ span the second. Bijectivity makes $\dim L=n-h$. Thus

$$r_j=n-h+\dim H-\dim(H\cap L).$$

At the middle cut the complete list of $(h,\dim H,\dim(H\cap L))$ is $(2,5,0)$ 258 times, $(2,5,1)$ 12 times, $(2,6,0)$ 54 times and $(3,6,0)$ six times. This excludes rank five even for sets with two depth-three readings. The per-cut tables are in the audit files.

## Five digits

The 19,620 solutions split into nine choices of a last reading and 2,180 independent choices of a four-reading prefix code. The canonical set is $\{484,644,696,712,716\}$. Among **valid** sets the following test is exact.

| Contains 472 | Contains 621 | Count | $r_3$ |
|:---|:---|---:|---:|
| No | No | 15,728 | 8 |
| Yes | No | 1,966 | 9 |
| No | Yes | 1,712 | 9 |
| Yes | Yes | 214 | 9 |

All other ranks are $3,9,6,5$ at cuts $1,2,4,5$. At cut three, $H\cap L=0$ throughout. With two high readings $\dim H$ is 5 or 6. With three it is 6 or 7. This rules out another four-digit saving. Degrees 472 and 621 are exactly the high readings with a nonconstant slope in their last digit. Together they still cost only one extra dimension relative to the canonical set.

## General lower bounds and a slope test

**Unconditional theorem.** Any injective numeric output over $\mathbb F_3$ has $r_j\ge j+1$ for $j<n$ and $r_n\ge n$. Indeed, the $3^j$ prefix rows are distinct by fixing a common suffix. None can be zero since that would identify every suffix after that prefix. A space of dimension $j$ has only $3^j-1$ nonzero vectors. At the last cut, counting distinct output vectors gives the result, with equality for $n$ readings. Hence

$$C\ge\log_2(n\cdot n!).$$

The identity map attains this for unrestricted numeric encoders. The bound is sharp for the two-digit Witt problem.

**Last-cut criterion.** Suppose $n-1$ readings encode the prefix and the remaining reading is $a(x)w_n+b(x)$, where $x$ is the prefix. This form follows because every permutation of three field elements is affine. The slope is nowhere zero, so it is outside the span $L$ of prefix readings, all of which vanish together somewhere. The penultimate rank is $n$ precisely if $b\in L+\langle a\rangle$, and $n+1$ otherwise.

**Conditional theorem for an interior cut.** Invertible linear changes of output coordinates preserve every cut rank. In any such basis, let $i$ denote a reading's depth, the last input digit it uses. Assume every reading of depth $i>j$ has the form

$$a_d(x)w_i+b_d(x,w_{j+1},\ldots,w_{i-1}),\qquad a_d(x)\ne0$$

for every prefix $x$ of length $j$. Let $S$ span the slopes and $L$ the low readings. Let $B$ be the list of all offset functions obtained by fixing the intervening digits, one list per high reading. Then

$$
r_j=\dim(L+S)+\dim\operatorname{span}\big(B\bmod (L+S)\big)
\ \le\ \dim(L+S)+\sum_{d:\,i_d>j}3^{i_d-j-1}.
$$

This follows by taking differences in $w_i$ to isolate the slope and setting $w_i=0$ to isolate the offsets. **If the listed offsets are independent modulo $L+S$**, equality holds and

$$
\boxed{r_j\ge j+1+\frac{3^{n-j}-1}{2}.}
$$

To see this, all low readings vanish simultaneously at some prefix, so a nowhere-zero slope supplies at least one dimension beyond $n-h$. Sort depths as $i_1\le\cdots\le i_n$. Necessarily $i_k\ge k$ because $k$ jointly uniform output coordinates need at least $k$ input digits. Thus the last $n-j$ terms supply at least $1+3+\cdots+3^{n-j-1}$ offsets. Each of the $h-(n-j)$ extra high readings contributes at least one more, giving the bound. Where this exceeds the row dimension, the independence hypothesis cannot hold.

For canonical probes the slopes are constant and there is one reading at each depth. The chapter's upper count thus becomes a **lower bound under the stated independence hypothesis** even for competing sets. The four-digit identities exhibit precisely how that hypothesis can fail.

## How far does the slope test work?

**Exhaustive through seven.** At every interior cut $j\ge\lceil n/2\rceil$ for $n=5,6,7$, the slope bound is an equality for every valid set with the following single normalization. At six digits, whenever 1925 and 1934 occur together, replace the latter output by the sum of the two. This reduces its depth from five to two in all 630 such sets. The operation is invertible, costs no wire rank and is used only to analyze the selected readings. Without it the offset count overestimates the rank by two at cut three for these sets. All earlier cuts at these lengths have full row rank. This supplies a second explanation of the minima, still relying on finite verification of the hypotheses.

At six digits 15,561 optimal sets have only constant slopes above cut three. Another 23 contain the triple $\{1441,1928,2090\}$. Its three slopes all equal $2-w_1^2$. They share one dimension, exactly as three constant slopes would. The six-digit profiles below vary only at cuts three and four. The seven-digit profiles vary only at cuts four and five.

| Six-digit $(r_3,r_4)$ | Count | Seven-digit $(r_4,r_5)$ | Count |
|:---|---:|:---|---:|
| 17,9 | 15,584 | 18,10 | 522,720 |
| 18,9 | 4,457 | 19,10 | 123,420 |
| 18,10 | 9,825 | 19,11 | 262,900 |
| 19,10 | 2,864 | 20,11 | 39,600 |

At seven digits the top three choices factor from a 440-set prefix family. Of the 14, 14 and 11 options at depths 7, 6 and 5, respectively, 11, 12 and 9 have constant slopes. These give exactly $11\cdot12\cdot9\cdot440=522{,}720$ minimizers. The variable-slope options are listed in the slope audit. The slope dimension must be measured **modulo the lower readings**. For example, at cut five, 2,420 sets have a one-dimensional intersection between the high and low spans. Counting slope functions without this quotient would overcharge some solutions.

**Conjecture, open beyond seven.** For every $n\ge5$ the canonical set minimizes every cut simultaneously, with interior minimum
$\min(3^j,j+1+(3^{n-j}-1)/2)$. This combines canonical saturation with a separate assertion about every competitor. Neither follows in general from these experiments. An informative next test is to look for an offset dependence at the central cut of eight digits that actually lowers rank below 45. A dependence in an overcomplete choice of generators alone need not improve the optimum.

## Exhaustiveness and independent checks

1. **Response calculation.** Starting with $X_0=1+t$, the nonconstant part of $3^j X_j$ is the nonconstant part of $t^{3^j}-\sum_{i<j}3^i X_i^{3^{j-i}}$. Set the constant of $X_j$ to $w_j$ below $m$ and zero at $m$. The implementation accumulates all future contributions of a coordinate once using integer polynomial convolution. It keeps $X_i$ modulo $3^{m+1-i}$, sufficient because multiplication by $3^i$ in each later ghost then determines that summand modulo $3^{m+1}$. Division by $3^j$ is checked exactly. Intermediate convolution sums are bounded before multiplication, and each residual is bounded by $(m+1)3^{m+1}$ in magnitude. No floating-point ranks or polynomial products are used.
2. **Complete candidate filter.** For a bijection, every projection to $k$ chosen coordinates takes each tuple exactly $3^{n-k}$ times. Singletons must be balanced. The search appends degrees in order, dropping a branch only for failure of this necessary test or too few remaining choices. At size $n$ uniformity is sufficient.
3. **Independent decomposition.** In a remaining $i$-digit problem, if no two depth-$i$ candidates are jointly uniform, exactly one is required. The others ignore the final digit. The chosen top reading must permute each three-point fiber, and the remaining readings must biject the prefixes. Conversely those two conditions suffice. Repeat whenever possible, then exhaust the core by the uniformity search. The block sizes for digits 3, 4, 5 and 7 are respectively $9\times5\times2$, $6\times55$, $9\times2180$ and $14\times14\times11\times440$. No such initial reduction is assumed for six digits. A separate run with no peeling reproduced the same degree sets through seven.
4. **Elimination.** The main search spans prefix columns with bit-packed ternary arithmetic. A second implementation forms dense unfoldings and performs modular Gaussian elimination. It checked every valid set through five digits, each distinct profile's representative and the canonical sets at six and seven. The files record every valid set, not just winners. The checkers verify the displayed identities, rank decompositions and counts. These are reproducible finite calculations, without Lean formalization.
5. **Reference generator.** All entries matched the original [Chapter 16 generator](https://github.com/berXpert/witt-carry-atlas/blob/9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d/research/chapter16/ranks.py) through six digits. At seven its original 64-bit coefficient packing trips the size guard. A scratch copy with 96-bit slots matched all 14,348,907 entries as well. The optional comparison script widens only the in-memory cube routine. The project was read only.

## Replay

Use Python 3.10 or newer with NumPy. The review run used Python 3.12 and NumPy 2.3.5. Work in the extracted directory, with assertions enabled. No network or repository checkout is needed.

~~~sh
# Default run through five, with both checks enabled
python3 atlas_wire.py --dense-through 5 --plain-through 5
python3 verify_tables.py replay

# All seven lengths, including the slower unpeeled verification
python3 atlas_wire.py --digits 1 2 3 4 5 6 7 --plain-through 7 --dense-through 5
python3 slopes.py --results replay
python3 verify_tables.py replay
~~~

The second run can take several minutes. Omit the plain and dense flags for the faster exhaustive version. To compare against a trusted checkout at the pinned revision, pass the local path to its research/chapter16/ranks.py with the optional --repo-ranks argument. The checker verifies the source blob before loading it in memory.

The results folder contains audit JSON files with balanced degrees, depths, block sizes, profiles, witnesses, cut decompositions and SHA-256 digests of the full response tables in word-major order. Each compressed CSV lists the sorted degrees followed by all cut ranks, one row per valid set. Row order follows the search. The slope log gives the predicted bound, actual rank and count. The table verifier checks consistency and uniqueness. Recomputing the search is the completeness check.

