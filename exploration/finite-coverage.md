# A small first-order certificate for the divisibility cutoff

[08.1 assignment](08-1.md) · [Full rows](coverage08.py) · [16-state example](coverage05.json) · [Projected audit](overflow08.py) · [Insertion calculation](insertion.md)

Milestone 07 is [verified](../lean/STATUS.md#milestone-07-results). The [Lean certificates](#lean-certificates) verify three cutoffs. The Python runs and projected calculations remain independent research. A state is read after the interior word, with the initial digit 1 understood. The cutoff K is inclusive. A stored label K+1 means **strictly above K**.

## The certified implication

By [firstExceptional.shape](../lean/WittCarryAtlas/Ternary/FirstException.lean), a first exceptional stem is a word $vb$ with $b$ a unit, $v$ ending in a unit, and
$$
 p=d(v)>0,\quad 2\mid p,\quad d(vb)=3p,\quad 2d(vb0)\ge9p.
$$
The theorem supplies more information than this test uses. For a target $H=3P$ it suffices to exclude the displayed pattern for every even $p<P$. Require $P-2\le K$ for even P. At each vertex with first label p, inspect both unit edges. Discard an edge if its target differs from $\min(3p,K+1)$. Otherwise require its zero successor to have label $t\le K$ with $2t<9p$. An overflowing zero successor is unresolved. A passing test proves the hypothesis of `six_through` once graph soundness is established, giving
$$
 e<2d,\quad e\le 9P\quad\Longrightarrow\quad 6\mid e.
$$
This test can ignore reachability by a final unit, safety and even the tie predicate. Every extra vertex makes the test more conservative. The pilot uses **all** vertices. For the larger graph we restrict to targets of unit edges, retaining all possible such arrivals.

## Exact finite rows

Use [wordGhost_empty, wordGhost_append and wordGhost_zero](../lean/WittCarryAtlas/Ternary/WordRows.lean). Write $a_j$ for the unscaled normalized difference ghost. Choose $S$ the largest power of three at most K, $M=3S$, and $L$ the first index with $H_{\rm run}(L)>K$, using [Runs.H](../lean/WittCarryAtlas/Ternary/Runs.lean). Here $H_{\rm run}(0)=1$, $H_{\rm run}(2s+1)=2\cdot3^s$, $H_{\rm run}(2s+2)=4\cdot3^s$.

Store $S a_j$ modulo M through degree K for $0\le j<L$. Two observations simplify the proof.

1. The omitted row L is negligible through K by [wordGhost_at](../lean/WittCarryAtlas/Ternary/RunLaw.lean). Its stated weight is at least $H_{\rm run}(L)$ since the closed weight is positive and H increases. This avoids proving a separate stabilization theorem for the binomial products.
2. The coefficient of degree $i>0$ in $F_j(b,Z)=((b+Z)^{3^j}-b^{3^j})/3^j$ is $\binom{3^j-1}{i-1}b^{3^j-i}/i$ when $i\le3^j$, zero otherwise. Its only possible denominator in reduced form is a power of 3, since the original denominator was $3^j$. Hence S clears every denominator through K. Composition with a zero-constant integral lift needs only those degrees.

Use $D_j=F_{j+1}-F_j$. Initialize with $S(D_j(0,X)-D_j(1,X))$. Read $U$ by taking residues of row zero in $[0,M)$ and dividing by S. Reachable coefficients are multiples of S. For each $b=0,1,-1$ shift left one row, append a zero row and subtract $S D_j(b,U)$ coefficientwise modulo M. Polynomial lifts use digits 0,1,2. Digit 2 in the word uses $b=-1$.

A useful simulation relation is $a_j[i]-r_{ji}/S\in3\mathbb Z_{(3)}$ for every slot. It avoids dividing congruences by 3. Shifting, adding the scalar correction and replacing an integer by its residue preserve this relation. At index zero agreement with the integral lift implies both exact divisibility of the slots by S and equality of U with A modulo 3. Read B if desired as $A(w0)-A(w)$ by the zero identity. This avoids another division in the checker.

## What the checker must establish

The example is JSON with 0-based rows $[d,e,z,x,y]$, successor IDs in digit order 0,1,2 and root 0. In [verify](coverage08.py), assign the initial **full** array at the root. On first discovery assign the computed child array. On every revisit check equality of the entire array, including on loops. Validate both labels and every index. A Lean version can supply the assigned arrays explicitly or reconstruct them from a spanning tree. In either case the soundness proof needs only a root witness, correct labels and three commuting transitions per vertex. Induction on words then gives coverage. State uniqueness and minimality are unnecessary. Reachability of every vertex matters for claims of attainment.

At K=5 the two unit children of the root have the same labels $(2,4)$ but different arrays. Redirecting one edge to the other must fail. The tests also corrupt a label, a loop and an index. At K=12, `1022` has label 13, then `10220` has label 12. The first label alone does not specify any exact degree. Cutting off exploration at an overflowing first label is unsound.

| K | L | Full states | Edges | First unresolved even p | Candidate H | Inclusive e cutoff |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 4 | 12 | 2 | 6 | 18 |
| 5 | 3 | 16 | 48 | 4 | 12 | 36 |
| 12 | 5 | 292 | 876 | 4 | 12 | 36 |
| 13 | 5 | 319 | 957 | 6 | 18 | 54 |
| 15 | 5 | 490 | 1,470 | 8 | 24 | 72 |
| 27 | 6 | 8,067 | 24,201 | 8 | 24 | 72 |

At K=5 no unit extension of depth 2 reaches 6. At K=13 the branch with $(p,3p)=(4,12)$ has next depth 13, below 18. At K=15 both elevated unit-child depths from 6 are at most 15. The pilot tests are conservative. Their first unresolved p is **not** a witness to an exception.

## Lean certificates

[08.1](../lean/STATUS.md#milestone-081-results) verifies the rows at K = 5, 13 and 15, all listed edges and labels, and the first-order tests at P = 4, 6 and 8. The [generator](../lean/tools/coverage_table.py) changes the pilot scale to $S=3^L$ by multiplying each entry by the scale ratio. This clears all denominators up to $F_L$ directly. The Lean model uses 2 in place of −1 by lift stability and computes each power by exact natural evaluation with a proven digit bound. It reduces after each cube to keep the low digits. See [PackedRows](../lean/WittCarryAtlas/Ternary/PackedRows.lean) and [FiniteRows](../lean/WittCarryAtlas/Ternary/FiniteRows.lean).

The [checker](../lean/WittCarryAtlas/Ternary/RowChecker.lean) accepts the arrays only after recomputing them in the kernel from the initial condition and all three edges at every vertex. Its proof works on a graph with unused vertices. It makes no claim about minimality or attainment. The [degree-five tests](../lean/WittCarryAtlas/Ternary/SmallCoverage.lean) deliberately redirect an edge to index 16 whose default state matches the correct all-zero target. Even that case fails the index check.

## The target 756 using only first orders

[overflow08.py](overflow08.py) re-minimizes the [existing order graph](../ternary/orders/automaton.txt) after clipping its labels. It reads no second orders. For $P=84$ test $p=2,4,\ldots,82$. At K=240, even $3p>K$ is handled by comparing to the clipped label. A backward traversal from the remaining stem states finds only the endings `01011` and `02022`. It excludes any shorter root path and follows zero predecessors to closure, including vertices that also admit unit arrivals. The calculation retains p with the stem.

| K | States | Candidate (stem,p) pairs | Unresolved pairs | Distinct (source,p,5-digit suffix) triples |
|---:|---:|---:|---:|---:|
| 240 | 1,357 | 67 | 3 | 86 |
| 243 | 1,368 | 68 | 3 | 84 |

The same five-digit test fails at 239. Merging overflow histories loses suffix information. This is a limitation of this particular test.

Write the remaining stem as $Zb0bb$, $Z=v0^g$ with $g\ge1$ and v ending in a unit. Put $m=d(v)=d(Z)$, so $p=4m$. By the [unit-child rules](../lean/WittCarryAtlas/Ternary/Children.lean),
$$
 n=\min(d(v1),d(v2))=\min(e(v),2m).
$$
The labels recover all needed inequalities even when $e(v)>2m$. Put $t=d(Zbb0)$. The graph reads t exactly in every remaining case.

| Case | Finite input | Short order t |
|---|---|---|
| $g\ge2$ | $5n\ge6m$, $m=20$ | 100 |
| $g=1$, $n<2m$ | $(m,n)=(20,30),(20,36)$ | 90, 108 respectively |
| $g=1$, $n=2m$ | $m=16,18,20$ | $t<8m$ |

Under the [restricted insertion estimate](insertion.md#the-overflow-cases), the long order is $8m+t<16m<18m=9p/2$. Thus the graph and this estimate would suffice for 756 without certifying the entire paired classification. Two obligations remain essential, namely proving that the large order graph covers genuine words and proving the restricted estimate with its actual inputs. A minimized graph alone supplies no full-row simulation. The 110 independent word checks across both projections test examples only.

## Reproduction from the repository root

~~~sh
python3 exploration/coverage08.py --extended
python3 lean/tools/coverage_table.py --check
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt08
python3 exploration/overflow08.py --ghost /tmp/witt08
~~~

The extended pilot compares all six tables with the clipped degree-27 paired graph by reachable product traversal and independently recomputes every representative's two labels using [integer ghosts](../ternary/pairs/ghost.py). Use `--write` only to regenerate the small fixture. The large audit and pilot have separate trust boundaries.
