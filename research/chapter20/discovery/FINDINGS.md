# What can a matrix tell us about its own representation?

[Guide](README.md) · [Chapter 20](../README.md) · [Finite and large replay](examples/replay.py) · [Independent input generators](examples/chapter.py)

The most useful observation in the [arithmetic memory experiment](../notes/Witt-product-memory.md) is that a single test can separate records that otherwise behave alike. Here we turn that idea around. **Can a small set of questions expose the rule that will let us multiply a matrix?**

The [search](wittdiscover/discovery.py) sees only a square dimension and individual integer answers. It knows a menu of possible rules. It receives no family label, data provenance, hidden key maps, digit priorities, rank, basis or target product. It tries simple descriptions first, rejects them on contradictions, and selects the first smaller description consistent with its training data. It freezes that choice before looking at the independent verification entries. The result can answer new queries without retaining the original source.

## Finite Chapter 20 results

These results used seed 35. A fit count includes unsuccessful hypotheses and targeted checks. A full check reads each remaining entry exactly once. All accepted rules below passed **every** comparison. Slots count scalar payloads and explicitly stored indices. They exclude temporary probe dictionaries, object overhead, fixed shape and dispatch metadata. This measure can differ substantially from bytes, especially for bit-packed data.

| Input | Side | Fit reads | Further reads | Learned rule | Slots |
|---|---:|---:|---:|---|---:|
| Modular partners | 81 | 182 | 6,379 | Modular product | 81 |
| Shared partners | 81 | 179 | 6,382 | 85 representative pairs | 255 |
| Modular partners | 243 | 352 | 58,697 | Modular product | 243 |
| Shared partners | 243 | 345 | 58,704 | 248 representative pairs | 744 |
| Modular partners | 729 | 926 | 530,515 | Modular product | 729 |
| Shared partners | 729 | 839 | 530,602 | 735 representative pairs | 2,205 |
| Ordinary partners | 81 | 2,135 | 4,426 | 1,940 raw products | 3,880 |
| Ordinary shared partners | 81 | 873 | — | Declined | — |
| Shuffled prefix similarities | 1,024 | 6,758 | 1,041,818 | One tree map | 1,738 |
| Shuffled prefix vs. suffix | 1,024 | 14,703 | 1,033,873 | Two tree maps | 2,708 |

The [controls](tests/test_chapter.py) compare the regenerated four-trit table to [81.csv](../data/81.csv) and use the [ordinary table](../data/7000.csv) as archived. Their ranks modulo three are 57 and 80. The modular tests at widths 4, 5 and 6 regenerate the orders at zero and one via the [chapter ghost recurrence](../replay/census.cpp), with 128, 128 and 256 terms respectively. An unresolved order stops the run. Counts of ones are 3,132, 32,724 and 339,714. Dense shared-partner counts use integer matrix multiplication.

For the shuffled experiment, generate the 1,024 length-five words from the four [sign blocks](../notes/Witt-tensor.md), using the raw pair updates. The keys are the first five trits of $P(w)=g_w(0)$ and $Q(w)=g_w^{-1}(0)$. The [chapter slope replay](../replay/reach.py) agrees with every key in each orientation. Shuffle the records with NumPy seed 35. Each pair scores one plus the number of shared initial trits. The one-sided matrix uses $P,P$ and the two-sided matrix uses $P,Q$.

The two-sided rule took **1.40% of the entries** to learn. It preserved enough information to compile its square using 7,864 joint subtree counts. Its square gives 2,032 at (32,58). The one-sided square needs 3,569 counts and gives 2,010 there. We checked four direct entries per square and a whole-vector action against independent grouping by the true keys. The squared matrices themselves were not exhaustively scanned.

## The useful surprise was a missing match

A first idea was to identify a record on the opposite axis with the same key, then recover both axes around that match. It works with full coverage. In the actual two-sided control, **236** prefix keys and **215** suffix keys occur among 243 possible keys. An identical match need not exist.

The [more general search](wittdiscover/partial.py) works with the best attainable score. Here is an argument for increasing scores on a rooted tree, with each entry equal to the score of the lowest common ancestor. Scores may repeat in separate branches. The work cap can still interrupt recovery.

1. Take a pivot row $r$ and a column $c$ maximizing $a=A[r,c]$ on the current rectangle. Read this row and column. The pivot path runs from the root down to their common ancestor at score $a$.
2. Label each column $j$ by $A[r,j]$ and each row $i$ by $\min(A[i,c],a)$. Each label locates where the record meets the pivot path. If two labels differ, their shared ancestor is the shallower meeting place. The lesser label is therefore the exact answer.
3. Only equal-label rectangles remain. Attach a bucket present on just one side directly to its path node. In the top bucket the pivot row is constant and can be retired. Retire $c$ as well if no row scored higher against it. Recurse on the remaining paired buckets.

At least one row disappears at each step. A terminal record attached to an internal node is legitimate. The model learns the observable cross similarities, with no claim that it recovered the unique original tree or the names of absent leaves. A flat star can require quadratic work for this procedure, so the implementation stops after a bounded number of passes.

### A probe law for balanced trees

For the faster [matched-leaf search](wittdiscover/cross.py), suppose each of $n=3^m$ leaves appears exactly once on each side in arbitrary order. Let $C_m$ count distinct probes by that fitter alone. A pivot costs $2n-1$ and leaves a pair of sibling subtrees of each height $j<m$. For a paired bucket of height $j$ write its cost $D_j$. One pivot there leaves an intact sibling and the same lower buckets as in a single tree. Thus

$$
C_m=2\cdot3^m-1+\sum_{j<m}D_j,\qquad
D_j=4\cdot3^j-1+C_j+\sum_{k<j}D_k=2\cdot3^j+2C_j .
$$

Consequently $C_0=1$, $C_{m+1}=3C_m+2\cdot3^{m+1}$ and **$C_m=n(2m+1)$**. The [test](tests/test_cross.py) checks depths 0 through 7. At depth nine this predicts 373,977 entries out of 387,420,489. The formula excludes earlier hypotheses and validation and assumes exactly one copy per leaf. It does not apply to the nonuniform 1,024-word case.

### Why multiplication survives a change of labels

A tree score telescopes into increments $\Delta_u$ along the path to a record. For two trees $A,B$, count how many middle records have their column label of $A$ below $u$ and their row label of $B$ below $v$. Denote this by $N_{uv}$, including the nodes themselves. Then

$$
(AB)_{ij}=\sum_{u\in\mathrm{path}_A(i)}\ \sum_{v\in\mathrm{path}_B(j)}
\Delta_u^A N_{uv}\Delta_v^B .
$$

The [product code](wittdiscover/paired.py) uses only record positions to form these intersections. There is no need to match learned node identifiers across trees. Separate marginal counts would lose the pairing. A query costs at most the product of the two path lengths in lookups. Applying the product to a vector instead uses two successive tree actions.

## Arithmetic structure and multiplication

For an input of size $n$, test whether $A[i,j]=A[1,ij\bmod n]$. The modular partner tables pass. Replacing the residue by the ordinary product separately explains the ordinary partner table at 81. The latter only memorizes one score per observed distinct integer product. It need not give linear storage as the side increases.

At $n=3^m$ the [orbit search](wittdiscover/arithmetic.py) also tests whether multiplying a row address by any unit $u$ and a column address by $u^s$ preserves the entry, for $s=1$ or $-1$. Modular partner tables have $s=-1$. In a product the signs multiply because the intermediate index can be relabeled by $u^{s_A}$. In particular the Gram matrix has $s=1$ and is symmetric.

At a pair $(i,j)$ let $d=\gcd(i,j,n)$ and $q=n/d$. Set aside $(0,0)$. At least one divided coordinate is a unit modulo $q$. With the unit placed first, scale it to 1 and use the scaled second coordinate as the representative. For the symmetric positive-sign case, a unit ratio and its inverse are interchangeable. There are $q/3$ nonunit ratios and $(2q/3+2)/2$ unit representatives, since only $\pm1$ square to 1 modulo $3^k$. The latter follows since at most one of two integers differing by 2 is divisible by three. This gives $2q/3+1$ representatives per stratum and $n+m$ including zero. Each stored representative uses two indices and one value.

For modular factors with first-row tables $f,g$, compute a product entry at $(d,dt)$ by

$$
d\sum_{k=0}^{q-1} f(dk)g(d(tk\bmod q)).
$$

The middle sum repeats $d$ times. Swapping the two factors handles reversed representatives. The implementation streams batches of ratios and uses fixed-width accumulation only when the entire dot product fits. Larger data take the Python-integer path. The replay checks that direct discovery of each Gram gives exactly the same table as multiplication of the two learned factors.

## Learning from very large entry functions

These [two synthetic experiments](examples/virtual.py) use deterministic scalar functions and seed 35. Each has a budget of 4,096 reads. Each learned matrix carries sampled status. Separately, the experimenter compares its parameters to the hidden generator. This last step establishes agreement for these particular constructions and would generally be unavailable to an oracle client.

### A scrambled hierarchy on $3^{100}$ records

The source uses a permutation of the 100 trits and assigns 101 distinct, nonmonotone scores. It returns the score of the first different trit in that order, or the final score for equality. For a proposed radix $b$, a comparison of zero with $b^j$ reveals the score of position $j$. To compare positions $i$ and $j$, change both at once, using $b^i+b^j$. The answer singles out the earlier of the two. This is a comparison oracle for sorting the positions when the scores are distinct. It needs $O(m\log m)$ probes for a known compatible radix. Repeated scores can make the comparator ambiguous. The code also tries both natural directions.

The search learned the entire hidden order and all scores in 1,003 reads plus 512 checks. The first eight positions were 70, 42, 96, 16, 95, 43, 19 and 36, counting from the least significant trit. The representation uses 100 position indices, 101 scores and one radix.

Let $E_i$ indicate equality on the first $i$ positions in the recovered order. The middle address must meet both prefix constraints, so
$E_i E_j=b^{m-\max(i,j)}E_{\min(i,j)}$.
When the two matrices have the same priority order, collecting the products into suffix sums computes all coefficients in a linear pass. The replay independently counts the squared diagonal by the number of addresses with each first mismatch.

### Two dense matrices on $2^{128}$ records

Both sources are products of 128 hidden integer two-by-two factors with unequal local weights. Given a nonzero anchor, fix all but a single digit pair and read the resulting small square. This slice is proportional to the corresponding factor. Dividing by the greatest common divisor of the slice entries yields a primitive integer factor up to sign. The anchor value fixes the residual total scale, folded into the first factor. The argument assumes a genuine tensor product and the correct radix layout. The [fitter](wittdiscover/kron.py) also tries adjacent-digit cuts and tests mixed changes. Sparse cases can hide all nonzero anchors or interactions.

Each input used **509 fitting reads and 512 withheld checks** and stored 512 integers. Both ordered factor lists matched the generators. The product uses the identity that summing over all middle digit tuples factorizes into one local matrix multiplication per digit. All 128 output factors and an action on a factored vector agreed with a separate NumPy integer calculation. Neither source was used during multiplication.

## What validation can establish

A single unqueried coordinate rules out an unconditional exact certificate for an unrestricted entry oracle. Change just that coordinate and leave every response to the adaptive algorithm unchanged. Both sources produce the same transcript. They cannot both agree everywhere with the learned matrix.

In the four-trit modular table, flip cell (32,58) from 0 to 1. With seed 35 the original 182 fitting reads and 512 fresh checks all still pass. Full validation stops at read 2,689 with the first counterexample. The accepted sampled rule would give the wrong answer for that entry.

For a fixed deterministic source and a frozen model let $\epsilon$ be the incorrect fraction among the $N$ entries outside the training set. With $k$ uniform checks without replacement, the chance of zero observed errors is at most $(1-\epsilon)^k$ by multiplying the successive conditional probabilities. After zero misses a one-sided 95% bound is $1-0.05^{1/k}$, about **0.5834%** at 512 checks. This is a frequentist bound under fresh random sampling. It gives no worst-case entry guarantee, no upper bound on how large an individual error is and no similar guarantee on a subsequent matrix product. A predictable replay seed cannot protect against an input tailored to the probes.

The [stress test](examples/sweep.py) uses seeds 0 through 31. At each seed it constructs one shuffled order on 81 addresses, one 64-row tensor, one 64-row two-sided tree with missing leaves, one 67-row rank-three construction, and one independent random integer array of side 64. Full checks recovered all 128 structured inputs in the intended families and rejected all 32 random controls. With uniform random flips to 1 or 66 distinct cells of the 81-square modular table, the sampled search accepted an incorrect model in **28/32** and **0/32** runs respectively. These are finite stress tests. They do not measure generalization to arbitrary data.

## Practical costs

[Benchmark](examples/benchmark.py) on arm64, Python 3.9.6 and NumPy 2.0.2. Fixed input data, one warmup, then medians of five calls, three for full discovery, 21 for vector or short product operations and 101 for indexed entries. The code specifies each count. Times exclude generating the input and verifying the timed output.

| Operation | Local median (ms) |
|---|---:|
| 729 partners, sampled fit and validation | 1.6603 |
| 729 partners, full fit and validation | 262.0696 |
| 729 shared partners, sampled fit and validation | 4.0592 |
| 729 shared partners, multiply learned factors | 2.0852 |
| 729 shared partners, NumPy int64 dense result | 128.4815 |
| 729 shared partners, NumPy float64 dense result | 1.3345 |
| 1,024 shuffled two-sided records, sampled discovery | 65.5750 |
| Compile the learned square's joint counts | 9.3857 |
| One entry from 1,024 direct summands on the source | 5.6025 |
| One entry using two learned vector actions | 0.4878 |
| One entry using the joint counts | 0.0065 |
| Apply the learned square to an explicit vector | 0.4782 |
| $2^{128}$, discover the first factorized matrix | 49.6775 |
| $2^{128}$, multiply both learned matrices | 0.4559 |
| $2^{128}$, one product entry | 0.0285 |
| $3^{100}$, learn the order and scores | 46.9990 |
| $3^{100}$, square the learned matrix | 0.0487 |

The first Python scalar implementation of the modular Gram took about 232 ms. Batched arithmetic brought it down to 2.1 ms. NumPy on already converted float64 data remains faster here and all sums of at most 729 bits fit exactly. A compact representation is most useful for reuse and for dimensions that cannot be materialized. With both tree factors already learned, the measured cost of the joint index is recovered after about 20 entry queries compared with two tree actions per entry. If only one vector is needed, apply the factors successively.

## Limits and replay

* The search order is fixed. Some inputs admit more than one explanation. Small noisy changes can cause rejection or an undetected error. A rejected rule does not prove incompressibility. The ordinary shared-partner table is a concrete failure to find a rule even though its two source factors have compact descriptions.
* Radices 2 to 9 are tried for digital order. Tensor discovery first tries prime factors from 2, 3, 5 and 7 and a local refinement through radix 9. The arithmetic family stops above 100,000 rows, ordinary product lookup above 1,024. The exact rational cross approximation attempts at most four pivots through 50,000 rows.
* A tree can require storage linear in the number of records. These fitters stop above one million. They cap path work at 2, 4 or 6 times $n\lceil\log_2 n\rceil$ for the symmetric, matched two-sided and partial procedures, with additional pilot and diagonal checks for the first. Tree products skip index compilation above two million path pairs or if the number of distinct intersections exceeds the smaller of 200,000 and $\lfloor n^2/3\rfloor$. The alternative chain needs one vector of working size per action. Scalar counts exclude the growth of integers and rational denominators.
* The fitted rules reduce representation size. General matrix multiplication bounds, numerical approximation and automatic selection of the fastest backend remain outside these results. The digit and tensor laws can be verified against the synthetic generators. There is no general method here for proving a hidden source follows one of the laws.

Run from this directory with Python assertions enabled and NumPy installed.

~~~sh
python3 -B -m unittest discover -s tests -v
PYTHONPATH=. python3 -B examples/replay.py
PYTHONPATH=. python3 -B examples/sweep.py
PYTHONPATH=. python3 -B examples/benchmark.py
bash ../run.sh quick
~~~

Build a local wheel with setuptools and wheel installed.

~~~sh
python3 -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir dist .
~~~

Base 4139cae1322ade352f797564576cad01268fa247 on fetched main. The earlier operator and matrix studies c4a22958 and 14aa36a9 motivated the experiments. This package stands alone and imports neither branch. The mathematical arguments, finite checks and timings are research evidence. No Lean changes or claims of priority.
