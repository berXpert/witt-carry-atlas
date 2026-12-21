# Arithmetic directly on finite ternary words

[Implementation](word_ops.py) · [Independent tests](verify_word_ops.py) · [Output](word-ops-results.txt) · [Earlier limiting arithmetic](../common-series/arithmetic.md)

**Research note.** Write $r(w)=e(w)/d(w)$ for the oriented ratio of the two response orders of a finite ternary interior word. This note uses the unscaled ratio, with no factor of 9. There are three useful meanings of arithmetic on words.

| Input | Operation | Scope |
|---|---|---|
| Recognizable word families | Copy and replace digits | Exact identities from 10.1, plus small witnesses |
| Constructor words | Pull comparisons backwards through the blocks | Both operations without first evaluating either input ratio |
| General words | Compose the response polynomials | Both operations at the level of order ratios, then search for a word |

[Milestone 10.3](../../lean/STATUS.md#milestone-103-results) proves existence of representatives for sums and products of ratios at least one and for any quotient at least one. The [fixed addition suffix](../../lean/WittCarryAtlas/Ratios/Arithmetic.lean) is also verified on admissible words. The remaining comparison, substitution and algorithmic correctness arguments below are proposals supported by independent tests. The first group of rules is independent of 10.2. For the latter two methods, each successful result is justified by the block rules. The proposed proof of unbounded search termination uses the [verified arithmetic descent](descent.md). This work requires no 3-adic limiting assumptions.

## 1. Short exact rewrites

### The first example

| Word | $d$ | $e$ | Ratio |
|---|---:|---:|---:|
| 11 | 5 | 6 | $6/5$ |
| 12 | 4 | 6 | $3/2$ |
| 1101 | 10 | 18 | $9/5$ |
| 11010111 | 60 | 162 | $27/10$ |

For these inputs append 01 to 11 for the product. Append 0111 to the product for the sum. The last two orders follow from [finish_single](../../lean/WittCarryAtlas/Ratios/Blocks.lean) and [finish_triple](../../lean/WittCarryAtlas/Ratios/Ending.lean). In the first step $1<6/5<4/3$. The product then lies in the interior range $(4/3,2)$ and ends in a unit. Both steps multiply by $3/2$. The sum works because $x+3/2=9x/4$ exactly at $x=6/5$.

More generally, for any interior word $w$, appending 0111 multiplies its ratio by the ratio of 12. For a legal reciprocal pair $F_k,G_k$ or $E_k,D_k$ on a common input, one arm ends in a single extra 1. Their product is always represented by 10, of ratio 3. The strict G guard is essential.

### A fixed addition by changing the suffix

For any admissible input $w$, including 121, write $x=r(w)$. From [10.1](../../lean/WittCarryAtlas/Ratios/Blocks.lean),

$$
 r(F_1(w))=\frac89+\frac{x}{3}\in(4/3,14/9].
$$

This is strictly below $5/3$. The [two-zero law](../../lean/WittCarryAtlas/Ratios/Tails.lean) triples the result. Thus

$$
 \boxed{r(w\,010110101100)=r(w)+\frac83.}
$$

The word 1021111 represents $8/3$ with orders $(36,96)$, verified by integer ghosts. The rewrite simply copies $w$ and appends twelve fixed digits. Additional zeros after those twelve add two per zero.

The admissibility hypothesis matters. The two inputs 1 and 121 both have ratio two. The verified [endpoint obstruction](../../lean/WittCarryAtlas/Ratios/Tails.lean) gives $r(F_1(1))=348/216=29/18$. The same two zeros then give $29/6$, whereas the admissible answer is $14/3$. Equality of ratios is not preserved under arbitrary suffixes.

### Two varying operands with a common prefix

Let $T(u)=u\,0111$ and $Z(u)=u\,00$. For every admissible $w$ and $k\ge2$,

$$
 \boxed{r(T(F_k(w)))+r(F_{k+1}(w))
       =r(Z(F_1(F_{k-1}(w)))) .}
$$

Remove the two prescribed endings and keep one copy of the common prefix. Use one fewer 10 repetition in the first F block, then append the twelve-digit addition suffix above. No order computation appears in this rule.

Indeed set $p_i=r(F_i(w))=16/9+(x-8/3)/(3\cdot2^{i-1})$. The left side is $3p_k/2+p_{k+1}=p_{k-1}+8/3$, exactly the fixed addition rule. This is a structural identity for related inputs. The next two sections handle unrelated words.

### Integer arithmetic with zero tails

Put $O_a=1\,0^a$ for $a\ge1$ and $J_b=12011\,0^b$ for $b\ge2$. Their ratios are $2a+1$ and $2b$ by 10.1.

| Inputs | Sum word | Product word |
|---|---|---|
| $O_a,O_b$ | $J_{a+b+1}$ | $O_{2ab+a+b}$ |
| $O_a,J_b$ | $O_{a+b}$ | $J_{2ab+b}$ |
| $J_a,J_b$ | $J_{a+b}$ | $J_{2ab}$ |

To produce $2ab$ zeros, emit two copies of the second tail for each zero in the first. This also proves a limitation. A one-pass transducer that emits a bounded number of digits per consumed input symbol and a bounded final string has linear output length. It cannot implement multiplication with these prescribed outputs. This length argument makes no lower-bound claim for alternative representations of the same integers.

## 2. A general method using only the parsed blocks

The function `programs(u,v,op)` handles the language produced by [witt.py](witt.py). It uses only the two digit strings and the operation. Its intermediate data are signed integers representing comparison tests. It never calls the rational constructor or builds either input's order pair.

Parse the initial 121 and the following blocks $0(10)^k$ followed by 1101011, 110101, 1222011 or 122201 for F, G, E or D. The shorter ending is distinguished by the next digit being zero or the end of input. The optional finishes are 011, 0111 and allowed zero tails. The special small words and integer families are handled separately. For a G block the strict guard always holds for $k\ge2$ and at $k=1$ requires $r>11/6$ on the preceding input. This guard is checked by a backwards comparison. The parser rejects an unqualified two-zero tail at exactly $5/3$, where signs matter.

Write $s=2^k$. A matrix $(a,b;c,d)$ acts by $(ax+b)/(cx+d)$. The F and E maps on the **unscaled** ratio are

$$
 M_F=\begin{pmatrix}6&16(s-1)\\0&9s\end{pmatrix},
 \qquad M_E=\begin{pmatrix}3&18s-8\\0&9s\end{pmatrix}.
$$

For G or D swap the rows of the respective matrix and multiply the new top row by three. The finishes act by $2/x$, $3x/2$, and $\min(3x,5)+2g$ for a qualified tail of $2+g$ zeros. Each denominator is positive on its domain.

Let the unknown input ratios be $x,y$. To compare $a(x+y)+b$ or $axy+b$ with zero start with

$$
 K_+=\begin{pmatrix}0&a\\a&b\end{pmatrix},
 \qquad K_\times=\begin{pmatrix}a&0\\0&b\end{pmatrix}.
$$

These are the coefficients of $(x,1)K(y,1)^\mathsf{T}$. Read one block from the **right** of each input and replace

$$
 \boxed{K\gets M_{\rm left}^{\mathsf T} K M_{\rm right}.}
$$

Use the identity on an exhausted side. Positive denominators preserve the sign. After all blocks are removed, contract the final matrix with the two fixed seed vectors. A common positive integer factor may be removed at every step. This gives a sign oracle for the answer. Although no input ratio is calculated first, the method does use integer arithmetic and its coefficients can grow.

### An example involving 17/9

The actual digit strings for $E_1(121)$ and $F_1(121)$ have ratios $17/9$ and $14/9$. The sum returned by the search is $G_3(121)$ followed by 011 and two zeros.

| Role | Interior | Orders |
|---|---|---|
| First input | 1210101222011 | $(648,1224)$ |
| Second input | 1210101101011 | $(648,1008)$ |
| Sum | 121010101011010101100 | $(7776,26784)$ |

The last ratio is $31/9$. All three pairs were recomputed from the integer ghost equations. This is a finite identity, separate from the earlier two limiting representations of 17.

## 3. A polynomial method for arbitrary interior words

Let $(A,B)$ and $(C,D)$ be the genuine first and second response polynomials of $u,v$. The [nonvanishing theorem](../../lean/WittCarryAtlas/Witt/Nonvanishing.lean) supplies positive finite orders. For any such pair define $\rho(A,B)=o(B)/o(A)$. Then

$$
 \begin{aligned}
 (A,B)\boxplus(C,D)&=(A\circ C,\;(B\circ C)(A\circ D)),\\
 (A,B)\boxtimes(C,D)&=(A\circ C,\;B\circ D).
 \end{aligned}
$$

These formulas use only substitution and ordinary polynomial multiplication in $\mathbb F_3[t]$. In particular there is no danger of two equal leading terms cancelling in the sum rule. For $o(f)=i$ and $o(g)=j>0$, the first term of $f\circ g$ is $f_i g_j^i t^{ij}$. Consequently

$$
 \begin{aligned}
 \rho((A,B)\boxplus(C,D))
 &=\frac{o(B)o(C)+o(A)o(D)}{o(A)o(C)}
 =r(u)+r(v),\\
 \rho((A,B)\boxtimes(C,D))
 &=\frac{o(B)o(D)}{o(A)o(C)}
 =r(u)r(v).
 \end{aligned}
$$

This establishes exact arithmetic for the **order ratio** of the resulting pair. It does not assert that the combined polynomials are themselves the responses of a genuine Witt word. Indeed there is a simple obstruction. For $u=v=1$ the first polynomial of either result has degree $8\cdot8=64$, whereas every genuine first response has degree $3^n-1$. No such $n$ gives 64. The two ratios are both four, realized for example by 1201100. The product operation on polynomial pairs is associative under literal composition. Commutativity and the arithmetic laws for both operations follow on passing to ratio classes.

For 11 and 12 the combined orders are $(20,54)$ for the sum and $(20,36)$ for the product. Section 1 exhibits genuine representatives at other scales. The general search returns 121010101101010111 for the sum and 12101010110101 for the product. The two short rewrites and these two longer outputs were checked independently by integer ghosts.

To ask for the sign of $a\rho+b$ given combined polynomials $(P,Q)$, handle like signs immediately. For opposite signs compare the first surviving degrees of $Q(t^{|a|})$ and $P(t^{|b|})$, reversing the comparison if $a<0$. The implementation reads both stretched series in increasing degree, skipping gaps. This uses neither input's individual order pair. Because all substituted polynomials have positive order, truncation before the operations preserves all coefficients through the cutoff. If either combined polynomial is zero to that precision the implementation reports insufficient precision. The mathematical construction can always increase the cutoff since neither polynomial vanishes. The supplied GMP driver is limited to interiors of length at most 28 for two rows and cutoff below 200,000. The simple Horner implementation is intended for small examples.

## 4. From comparisons to a finite output word

Both methods supply the same kind of function returning the sign of $aR+b$, where $R$ is the desired sum or product. The search never asks for a reduced fraction. Work with a current quantity $x=(aR+b)/(cR+d)$, keeping the denominator positive. Comparing $x$ to $p/q$ for $q>0$ uses the single sign query with coefficients $(qa-pc,qb-pd)$.

First select a finish, reducing to the central interval $4<x\le6$ where $x$ denotes three times the needed central ratio.

| Target $R$ | Starting $x$ | Finish |
|---|---|---|
| $1$ or $4/3$ | Direct words 1011 or 12011 | None |
| $1<R<4/3$ | $6/R$ | 011 |
| $4/3<R\le2$ | $3R$ | None |
| $2<R<3$ | $2R$ | 0111 |
| $R\ge3$ | Write $R=s+2g$ with $3\le s<5$ by comparisons | See below |

For $s=3,4$ use the odd and even integer families. For $3<s<4$ use $18/s$, then 011. For $4<s<5$ use $s$ directly. In the latter two cases append $2+g$ zeros to a unit-ending result of ratio $s/3<5/3$. Targets below one are outside this search domain.

At each stage try the affine inverse at $x$, and also at $27/x$ if $9/2<x<6$. For that second choice mark the block as G instead of F or D instead of E. Skip the affine inverse at $16/3$. For the current choice $z$ set $c=16$ below $16/3$ and 18 above it. Double $t$ from one until $t(c-3z)\ge2$, using sign comparisons throughout. The next value is $8-t(c-3z)$. This is the [arithmetic descent](descent.md) with the reciprocal and affine steps grouped. At 6, replay the blocks from the seed in reverse search order and add the finish.

Breadth-first search is finitely branching. Any legal program in this grammar can be traversed backwards since the affine branch and index are determined by its unswitched output. Equal matrices up to positive scaling have the same continuation choices. This proves completeness relative to the existence of such a program. The default search budget is 30,000 distinct matrices. Set it to None for unbounded search. Budget exhaustion gives no evidence of impossibility. Fewest central blocks with the selected finish need not mean shortest digit string.

There are two different questions here. Verification of a successful path requires only its local transformations and the sign comparisons. The [realization theorem](../../lean/WittCarryAtlas/Ratios/Realization.lean) supplies genuine representatives for all targets at least one. The link to this particular search implementation remains to be formalized. Because the method returns some representative, equality of sums and products refers to ratios and need not hold as literal string equality.

## 5. Reproduction

From this directory, with Python 3.10+, C++17 and GMP, run

~~~sh
g++ -std=c++17 -O3 ../common-series/ghost.cpp -lgmp -o ghost
g++ -std=c++17 -O3 direct.cpp -lgmpxx -lgmp -o direct
python3 verify_word_ops.py
~~~

~~~python
from word_ops import block, rewrite, programs, responses

assert rewrite("11", "12", "*") == "1101"
assert rewrite("11", "12", "+") == "11010111"
a = "121" + block("E",1)
b = "121" + block("F",1)
assert programs(a,b,"+") == "121010101011010101100"
assert responses("11","12","*") == "12101010110101"
~~~

The [test suite](verify_word_ops.py) uses the older rational constructor to generate block **inputs** and an independent forward evaluator of the unreduced block formulas for outputs. The [arithmetic engine](word_ops.py) has no dependence on that constructor.

* All 3,528 ordered sums and products on 42 inputs with reduced numerator at most eleven passed. The answers used 796 distinct output words of length at most 177.
* For the 40 interiors of length zero through three, 2,832 ordered operations met both the target restriction and the combined precision bound 128. All passed. This test uses integer ghosts for input coefficients and the block evaluator for the emitted words.
* A separate direct GMP computation checked 73 distinct words, including the explicit examples, with maximum tested order 26,784. The large block results were not all expanded by integer ghosts.
* The local rules passed 1,152 integer tail cases, 17 fixed additions, 119 related-pair additions and the reciprocal tests. The tests reject an illegal G block and an insufficient degree cutoff.

### Suggested Lean order

Complete the remaining suffix and integer identities as corollaries of 10.1. Prove the polynomial composition and product identities independently, using cross-products to express ratio equality. Next prove the comparison-matrix invariant and soundness of finite output traces. Separate that from completeness via the arithmetic descent. None of these steps needs the proposed limiting-series arithmetic.
