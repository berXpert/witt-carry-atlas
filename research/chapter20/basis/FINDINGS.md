# Learning coordinates for matrix multiplication

**[Characteristic-three refinement](../tree/forced-futures/address.md)** splits the 24 lost directions at width four into primary components of dimensions 11 and 13. A residue calculation also gives a product rule when cycle lengths vanish in the field.

[Library guide](README.md) · [Chapter 20](../README.md) · [Speed comparisons](#speed-comparisons) · [Exact rank](#which-directions-disappear)

**The useful question is which coordinates interact.** A dense matrix can mix every address in its original order while coupling only a handful of directions in a learned basis. We found two routes from a real array. One infers a permutation, then changes to Fourier coordinates along its cycles. The other learns small orthogonal matrices directly from local slices of a symmetric operator. A third route reads already discovered hierarchical rules and works exactly on their contrast spaces.

For the modular Chapter 20 partner matrices of side $n=3^m$, a space of $2n-1$ complex coefficients is closed under compatible products with a sign recording frequency reversal. In this representation a square needs $(11n-9)/2-3m$ complex multiply-accumulate positions using full small blocks. These are *structural* counts. An individual matrix can have further zeros. Learning from a dense array still reads the entries, and writing the full product still costs at least $n^2$ writes.

## Starting from entries alone

Use the chapter's [modular product test](../notes/Witt-product-memory.md). A number is read with exactly $m$ low-first ternary digits, including zeros. Let $(d,e)$ be its two local orders and $(D,E)$ those after appending one. Set $f(x)=[dE=eD]$. The modular matrix is $A[i,j]=f(ij\bmod n)$, with ordinary real addition and multiplication of its entries. The [control](examples/chapter.py) regenerates the filter from truncated ghost polynomials at 0 and 1, doubling the local cutoff from 64 through at most 1,024. It stops if an order is still unresolved. [Tests](tests/test_chapter.py) verify the archived four-trit tables and match digests from the independent [GMP census](../replay/census.cpp) at widths four through eight.

We give [dense discovery](wittbasis/symmetry.py) just the entries, without $f$, the arithmetic rule, the width or a permutation. It looks for a permutation $p$ and sign $s=\pm1$ such that

$$
A[p(i),p^s(j)] = A[i,j].
$$

Here $p^{-1}$ means the inverse permutation. The fitter tests a shift and small affine maps with slopes 2, 3, 5, 7, 11 and 13 and offsets 0 and 1 where these give permutations. It also learns permutations from entries. For example, a value occurring once per row and column defines a directed edge at every vertex. Two reflections can produce a shift. Two equal offsets can describe the two neighbors of a hidden cycle. A pilot rejects early contradictions, then every surviving symmetry must pass a tiled full scan. We choose a low coupling count among the tested permutations. Search is bounded to 16 values at each of degrees one and two in the anonymous case. Failure gives no general impossibility result.

At the five tested widths 4 through 8 the chosen map is $p(i)=2i\bmod n$ with sign $-1$. Doubling the row address and multiplying the column by the inverse of two preserves their product. After squaring, the sign becomes positive. The ordinary width-four matrix, which retains higher digits, is declined. In a distinct control across seven sizes, eight shuffles, two orientations and two value patterns, all 224 shuffled circular matrices yielded a single cycle. See [symmetry tests](tests/test_symmetry.py).

## What Fourier analysis buys us

Enumerate each cycle by following $p$. On a rectangle from cycles of lengths $r,t$, put $g=\gcd(r,t)$. Simultaneously stepping by $(1,s)$ preserves $u-sv\bmod g$. Every residue has exactly one such orbit, since its size is $\mathrm{lcm}(r,t)$. Thus the whole rectangle is given by a wave $h$ of just $g$ values,

$$
A_{uv}=h[(u-sv)\bmod g].
$$

Transform each cycle by a unitary discrete Fourier transform with negative exponential. Let $H$ be the ordinary unnormalized length-$g$ Fourier transform of $h$. Substitution of the inverse transform of $h$ into the rectangle shows that frequency $a/g$ in the output couples only to $s a/g$ in the input modulo one. Its coefficient is $\sqrt{rt}\,H[a]/g$. This is a direct construction of the small blocks, so no dense Fourier matrix or dense conjugation is needed.

Group cycles that carry the same frequency $f$ into a vector $x_f$ of width $w_f$. Fractions are reduced as integer pairs before grouping. With $A_f$ the learned block and $s_A$ its sign, the rules become

$$
(Ax)_f=A_f x_{s_A f},\qquad
(AB)_f=A_f B_{s_A f},\qquad s_{AB}=s_A s_B .
$$

Taking the adjoint reads the conjugate transpose of the block at $s_A f$. Frequency reversal merely permutes input directions, so the singular values of the original matrix are the union of the singular values of the small blocks. [Implementation](wittbasis/cycles.py) · [Tests of both signs on unequal cycle lengths](tests/test_plans.py)

### Counting coefficients and work

Multiplication by two on addresses modulo $3^m$ partitions them by the number of trailing ternary zeros. The nonzero cycles have lengths $L_j=2\cdot3^{j-1}$ for $1\le j\le m$. Zero contributes one fixed point. To see the lengths, $2^2=1+3$ and cubing a number of the form $1+3^j u$ with $3\nmid u$ increases the exact power of three in its difference from one by one. Raising to a power prime to three leaves that valuation unchanged. Thus the powers of two visit all $L_j$ units at width $j$. Multiplying those addresses by $3^{m-j}$ gives the stated cycle.

Let $S_m=\sum_f w_f^2$ count the spectral entries and $W_m=\sum_f w_f^3$ count dense block multiplication work. Adding the longest cycle adds one dimension to every old frequency group since every earlier length divides the new length. It also adds previously absent frequencies of width one. With $S_0=W_0=1$, this gives

$$
S_m=S_{m-1}+2\cdot3^{m-1}+L_m=2n-1,
$$

$$
W_m=W_{m-1}+3S_{m-1}+3\cdot3^{m-1}+L_m=(11n-9)/2-3m .
$$

In particular for 6,561 rows, the largest block is 9 by 9, there are 13,121 complex spectral entries and 36,057 complex multiply-accumulate positions. Permutations, temporary arrays, FFT buffers and a lazily cached spatial form are additional storage. A vector action includes two sets of cycle transforms. A full output expansion has quadratic size.

## Which directions disappear?

The Fourier blocks suggest a rank test that avoids rounding entirely. The [integer routine](wittbasis/rank.py) works for any integer table $f$ of length $3^m$ with $f(0)=0$. Its result is rank over the rationals or reals. In particular, rank over the reals at width four is 80, whereas the archived modular matrix has rank 57 **over the field of three elements**.

Label a nonzero address by $3^a2^u\bmod 3^m$. In the rectangle indexed by valuations $a,b$, the entries are samples of the periodic sequence

$$
h_r(j)=f(3^{m-r}(2^j\bmod 3^r)),\qquad r=m-a-b,
$$

at $j=u+v$ for $r>0$. Otherwise the rectangle vanishes. The period divides $L_r$. The address zero contributes a zero row and column and hence one missing direction.

A frequency of exact order $3^k$ or $2\cdot3^k$ appears on the cycles $0\le a\le m-k-1$. The corresponding block has width $m-k$ after removing the zero address. The coefficient vanishes if $r<k+1$, so the block is anti-triangular. If the first nonzero Fourier sum at this frequency occurs at $r_0\ge k+1$, the leading square of side $m-r_0+1$ is anti-triangular with a nonzero anti-diagonal. All remaining rows and columns vanish. Thus each successive zero sum from level $k+1$ up to the first nonzero costs one rank. If no sum survives, the whole block vanishes.

To test an exact order, use $h_r(j)$ for order $3^k$, or $(-1)^j h_r(j)$ for order $2\cdot3^k$. For $k=0$ take the sum. Otherwise sum by $j\bmod 3^k$ and split the resulting integer vector into three consecutive equal parts. The Fourier sum vanishes exactly when **all three parts agree**. Indeed, for $t=3^{k-1}$ the minimal polynomial of a primitive $3^k$-th root is $1+x^t+x^{2t}$, irreducible by Eisenstein after shifting $x$ by one. A polynomial of degree below $3t$ is a multiple precisely when the three coefficient blocks agree. There are $2\cdot3^{k-1}$ frequencies of each of those two orders when $k>0$, and one each for orders one and two. This gives exact rank from a one-dimensional input in $O(nm)$ integer work and $O(n)$ storage.

The [rank controls](tests/test_rank.py) check every binary table with zero first entry at sides 3 and 9, twelve signed 27-entry tables by rational elimination, dense singular values through 243 and numerical block ranks through 6,561. A separate review checked the scaling and the anti-triangular argument and compared independent exact elimination with 261 zero-first binary tables at sides 1, 3 and 9 and 84 signed examples at 27 and 81.

### Observed ranks of the actual partner tables

The independent census gave the following inputs. Losses in the last column are **in addition** to the zero address. Order 1 means the constant frequency on each cycle. Order 2 is the alternating frequency.

| Width $m$ | Side $n$ | Ones in $f$ | Exact real rank | Additional losses by order |
|---:|---:|---:|---:|---|
| 1 | 3 | 2 | 1 | 1 at order 2 |
| 2 | 9 | 4 | 6 | 2 at order 3 |
| 3 | 27 | 13 | 23 | 1 at order 1, 2 at order 2 |
| 4 | 81 | 40 | 80 | None |
| 5 | 243 | 142 | 237 | 1 at order 1, 4 at order 2 |
| 6 | 729 | 483 | 728 | None |
| 7 | 2,187 | 1,569 | 2,179 | 1 at order 1, 6 at order 2 |
| 8 | 6,561 | 5,076 | 6,560 | None |
| 9 | 19,683 | 15,991 | 19,673 | 1 at order 1, 8 at order 2 |
| 10 | 59,049 | 50,285 | 59,048 | None |

At the tested widths $3\le m\le10$, the rank is $3^m-1$ for even widths and $3^m-m-1$ for odd widths. This is a finite finding. Width two already refutes extending the even formula to every positive width. A proof beyond the observed range would need information about the Chapter 20 filters, specifically the initial vanishing sums in each frequency order. At width ten the independent filter generation took about 456 seconds. It did not construct the 3,486,784,401-entry matrix.

## Speed comparisons

All times are **milliseconds per call**, measured locally on Apple arm64 with Python 3.12.13, NumPy 2.5.4 and SciPy 1.18.0. The [benchmark script](examples/benchmark.py) times one warmup followed by seven batches and reports the median. The warmup sets the batch length, targeting 3 ms with at most 500 calls. The two dense singular-value baselines use three batches. The timed calls include allocation of their outputs. Input generation and comparisons against reference answers are outside the timer. Dense discovery includes its full symmetry check. NumPy and SciPy BLAS start from the same float64 array, with transposed views and BLAS transpose flags to avoid layout copies.

The tables use [default thread settings](defaults.txt). The [second run](sample.txt) requests one thread through four environment variables. Actual worker counts were not instrumented. For instance, NumPy's 2,187-row square took 85.63 ms in that run. Crossovers depend on the machine, thread settings and batch size.

### Applying the operator

The setup column is a one-time cost from a dense array. Both learned application columns include the forward and inverse basis changes. A batch of 32 columns is one call.

| Side | Find basis | NumPy vector | SciPy dgemv | Learned vector | NumPy batch | Learned batch |
|---:|---:|---:|---:|---:|---:|---:|
| 81 | 0.4506 | 0.0012 | 0.0013 | 0.0526 | 0.0033 | 0.0986 |
| 243 | 0.7333 | 0.0059 | 0.0060 | 0.0662 | 0.0197 | 0.1790 |
| 729 | 1.9334 | 0.0406 | 0.0406 | 0.0906 | 0.1593 | 0.4058 |
| 2,187 | 10.2634 | 0.6879 | 0.6894 | 0.1416 | 1.2307 | 1.1293 |
| 6,561 | 44.7909 | 5.9085 | 5.9355 | 0.2767 | 16.6275 | 3.8200 |

For 6,561 rows the fitted plan applies a vector about **21.4× faster** than NumPy. The first vector including setup costs about 45.07 ms. Dividing the 44.79 ms setup by the 5.63 ms saved per vector gives an estimated break-even at **eight separate vectors**. At 2,187 rows the estimate is 19. At 729 rows the learned single-vector path loses even after setup. For the largest batch test the ratio drops to 4.35 because NumPy also benefits from batching. At 6,561 rows starting with the known one-dimensional rule costs 5.58 ms and fitting from an entry function costs 32.95 ms, including the sampled checks.

### Squaring the matrix

The first four result columns all return a complete real array. The last column has a different output contract. It produces a reusable operator, suitable for another product, a vector action or a few entry queries. It excludes setup and never writes the full answer.

| Side | NumPy full | SciPy dgemm full | Find basis + square + full | Fitted square + full | Fitted square, compact |
|---:|---:|---:|---:|---:|---:|
| 81 | 0.0085 | 0.0085 | 1.0242 | 0.5312 | 0.0131 |
| 243 | 0.1352 | 0.1302 | 1.7784 | 1.0004 | 0.0174 |
| 729 | 1.6465 | 1.6166 | 5.1198 | 3.1169 | 0.0258 |
| 2,187 | 42.7005 | 44.6863 | 30.5992 | 20.0002 | 0.0455 |
| 6,561 | — | — | — | — | 0.0994 |

At 2,187 rows the end-to-end time including discovery is **1.40× faster than NumPy**. The maximum absolute discrepancy across the full output is $4.55\times10^{-13}$. The 729-row case takes over three times as long as SciPy. We capped explicit products at 2,187 rows to limit memory. At 6,561 rows computing the compact product **and applying it** to a vector took 0.357 ms after fitting, compared with 11.794 ms for two NumPy matrix-vector products. The cost of expansion explains why a fast compact product alone says little about materializing an array.

### Singular values and controls

* [Singular values](singular.txt) show a larger gain even with setup. At 729 rows, discovery and all singular values took **2.537 ms**, compared with 53.228 ms for NumPy and 53.405 ms for SciPy. Both dense routines were run in values-only mode. This excludes singular vectors. At 81 rows the end-to-end method lost, 0.536 ms against 0.257 ms for NumPy.
* For a randomly shuffled circulant of side 2,048 the order was hidden from discovery. Fitting took 30.876 ms. An application took 0.0554 ms compared with NumPy's 0.8664 ms and SciPy BLAS's 0.8698 ms. A specialized SciPy real FFT with the correct permutation and precomputed spectrum supplied for free took **0.0227 ms**. Use the specialized transform when those coordinates are already available.
* For a synthetic 1,024-row symmetric matrix with hidden binary rotations, the relative residual was $1.63\times10^{-15}$. Fitting took 69.30 ms. SciPy's general symmetric eigensolver took 231.72 ms and returned explicit eigenvectors, a larger output. A vector took 0.0762 ms after fitting versus 0.0703 ms for SciPy BLAS. Reconstructing the full square took 44.93 ms versus 3.53 ms for SciPy BLAS. This case favors staying in the learned coordinates for many operations, with pointwise spectral multiplication taking 0.00271 ms.

## Learning continuous rotations

The [rotation fitter](wittbasis/rotations.py) assumes a real symmetric matrix of side $b^m$, $b=2$ or $3$, with eigenvectors given by a tensor product of small orthogonal matrices $Q_j$. Its $n$ eigenvalues are arbitrary. No rotations or eigenvalues are supplied to the fit.

Freeze all row and column digits except the $j$-th pair. Each resulting small slice is a weighted sum of outer products of the columns of $Q_j$. Those slices therefore share one eigenbasis. The fitter finds an informative slice by entry contrasts, computes its small eigendecomposition, and resolves a ternary two-dimensional degeneracy by projecting all slices onto the remaining plane. This can recover directions even when every single-site partial trace is zero. Signs and local ordering remain arbitrary.

After the transforms, any two distinct addresses differ in some digit. The associated slice is diagonal in that coordinate, so this off-diagonal entry vanishes under the model. The program measures the full off-diagonal Frobenius norm relative to the input. The default maximum is $10^{-10}$. Its square-input workspace is $O(n^2)$ and the work is $O(bmn^2)$, so this is a dense fitting method. An accepted operator stores $n+mb^2$ real numbers. Multiplication of two compatible spectra is pointwise after any required alignment of signs, permutations and degenerate directions. Applying the plan to a vector is $O(bmn)$. Incompatible learned bases raise an error.

## Connecting to implicit operators

The packages from earlier studies are optional. [Compatibility tests](tests/test_compat.py) exercise the actual 0.1.0 wheels. The [adapter](wittbasis/api.py) uses their public attributes to compile supported rules without expanding their arrays.

For ordered digit priorities and uniform hierarchies, let $E_j$ test the first $j$ digits and $P_j=b^{j-m}E_j$. Each $P_j$ averages within a group of size $b^{m-j}$. The constants and the differences $P_j-P_{j-1}$ are orthogonal subspaces. A kernel $\sum_j a_j E_j$ acts on space $k$ by

$$
\lambda_k=\sum_{j=k}^m a_j b^{m-j}.
$$

Multiplicity is one for $k=0$ and $(b-1)b^{k-1}$ otherwise. Thus a $3^{100}$ hierarchy can be multiplied or inverted through 101 rational eigenvalues, keeping the priority order too. No division by a nonunit in a finite ring is attempted. Existing product and orbit models instead use the cycle transform. Numerical conversion changes the arithmetic domain to floating point, while a sampled origin remains flagged.

## What the oracle checks

[Entry-only discovery](wittbasis/probe.py) tests affine generators using axis, diagonal and random pilot entries, then reads one wave per cycle pair. It accepts candidates with at most $8n$ spectral entries and 128 cycles. All fitting coordinates must agree with the raw recovered waves. The chosen rule is frozen before validation. The default check draws 512 distinct unseen coordinates uniformly, or exhausts the remainder if smaller. For a fixed source and fresh randomness the probability of missing a fraction $\epsilon$ of errors outside training is at most $(1-\epsilon)^{512}$ when 512 checks are available. This is no worst-case guarantee. The entry path is bounded to 100,000 rows. The independent dense path accepts at most 128 cycles with at most $n^2/2$ complex positions.

At width eight the entry search used 14,032 reads to fit and 512 more to check, out of 43,046,721 positions. The entire learned spectral array agreed with direct compilation of the known table. That last comparison relies on the independent generator. The sampled plan alone would not establish exact agreement. A small unseen perturbation can alter a product, and repeated floating-point powers can magnify error.

## Reproduction and scope

From the package directory with the indicated dependencies installed and assertions enabled, run

~~~sh
python3 -B -m unittest discover -s tests -v
PYTHONPATH=. python3 -B examples/spectral.py --time
PYTHONPATH=. python3 -B examples/benchmark.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python3 -B examples/benchmark.py
bash ../run.sh quick
~~~

The core tests require only NumPy. Three compatibility tests skip if the earlier libraries are absent. The timing scripts require SciPy. The optional wider census requires C++17 and GMP. In a temporary build directory on the same machine, run from this directory with compiler paths adjusted if necessary

~~~sh
work=$(mktemp -d)
c++ -std=c++17 -O3 -I/opt/homebrew/include -L/opt/homebrew/lib ../replay/census.cpp -lgmpxx -lgmp -o "$work/census"
PYTHONPATH=. python3 -B examples/extended.py "$work/census" 10
~~~

The [wider replay](examples/extended.py) uses the unmodified integrated census with one extra digit. It compares the binary filters against the independent Python recurrence at widths four through eight. The rank statement is an algebraic argument plus finite replays, reviewed separately. All timing comparisons are local measurements. The results apply to the specified structures and leave the general dense multiplication exponent unchanged.

Base 4139cae1322ade352f797564576cad01268fa247 on fetched main. The earlier discovery and matrix studies 5aa44a32 and 14aa36a9 motivated the two optional adapters. This assignment is self-contained on main. Earlier worktrees, Lean and primary checkout are unchanged. No claim of priority.
