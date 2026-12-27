# When a reading that never changes saves a multiplication

**Chapter 17 follow-up · 27 December 2026**

The minimum multiplicative depth for three ternary protection checks rises and falls as the words grow. Which readings are allowed matters as much as length. A coefficient can agree across every dangerous pair and still tell a nonlinear check how to use the other readings.

At twelve digits, two such coefficients reduce the cost to **one multiplication**. The construction uses six raw readings, the minimum possible at that cost. At sixteen and twenty digits, allowing these additional readings reduces the exact minimum depth from two to one.

The analysis used the source linked below. The publication branch starts at `a4b0703fb6df050f75b79df5df1d5832422f3183`, with the same inputs and recurrence.

## Experiment

Use both word families beginning with 120 or 210 followed only by digits 1 and 2. At every even length from 6 through 20, start with degrees 2 through the first inclusive cutoff K at which opposite cancellation flags are separated. Keep exactly three appended ternary checks. A known erasure may remove any original reading or any check. All arithmetic is over the ternary field. These are finite results. At twelve digits the [full census](https://github.com/berXpert/witt-carry-atlas/blob/8606d33e198661b2888dc9205a834419e3522918/research/chapter17/twelve/README.md) also covers the other words through the same 78 pairs. Elsewhere only the two families are claimed.

Call an opposite-flag pair at distance at most three in this window a short pair. A **changing coordinate** differs on at least one such pair. A **context coordinate** agrees within every such pair and may differ from pair to pair. Compare two input rules.

1. Use the entire set of changing coordinates, chosen separately at each length. This gives a reproducible locality rule without selecting a preferred circuit.
2. Allow any raw coordinate through K, including context. This rule includes the first.

Constants, linear combinations and fan-out are free. Products of two computed quantities, including squares, count once and may be shared. Depth counts the longest chain of products. The degree of a polynomial function is the total degree of its unique representative with each exponent at most two. Lower bounds for degree at most two apply to both functions and formal polynomials. Every displayed upper bound has a formal circuit with the indicated degree cap. The three minima in a row are separate optimization questions.

## Results

The first table gives **minimum depth** and the original pair counts. Each ledger includes every short pair, retaining the endpoints for nonlinear evaluation.

| Digits | Family size | K | Pairs at distances 1 / 2 / 3 | Changing coordinates | Depth with changing coordinates | Depth with full window |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 16 | 34 | 8 / 6 / 6 | 5 | 0 | 0 |
| 8 | 64 | 104 | 52 / 72 / 94 | 7 | 1 | 1 |
| 10 | 256 | 328 | 11 / 31 / 18 | 9 | 1 | 1 |
| 12 | 1,024 | 990 | 16 / 21 / 41 | 8 | 1 | 1 |
| 14 | 4,096 | 2,970 | 12 / 31 / 65 | 10 | 0 | 0 |
| 16 | 16,384 | 8,892 | 116 / 335 / 827 | 12 | 2 | 1 |
| 18 | 65,536 | 26,784 | 4 / 9 / 14 | 7 | 0 | 0 |
| 20 | 262,144 | 80,136 | 290 / 1,102 / 3,185 | 12 | 2 | 1 |

The second table gives **minimum degree and shared multiplication count**. An interval is a proved lower bound and a verified construction. In particular, 51 and 96 are construction costs, with no optimality claim.

| Digits | Degree, changing | Products, changing | Degree, full | Products, full |
|---:|---:|---:|---:|---:|
| 6 | 1 | 0 | 1 | 0 |
| 8 | 2 | 1 | 2 | 1 |
| 10 | 2 | 1 | 2 | 1 |
| 12 | 2 | 2 | 2 | 1 |
| 14 | 1 | 0 | 1 | 0 |
| 16 | 3 | 2–51 | 2 | 1–21 |
| 18 | 1 | 0 | 1 | 0 |
| 20 | 3–4 | 2–96 | 2 | 1–24 |

For a short pair of original distance w, a check hits when its two outputs differ. Validity for three erasures requires at most w−1 misses among the three checks. Removing one check loses at most one hit, so each shorter prefix works for its own budget. The verifier checks all three budgets explicitly. Every schedule has minimum extended distances 2, 3 and 4. Every length has a singleton witness, forcing at least three check symbols for three erasures, even without an arithmetic restriction.

## The twelve-digit result

Write $a,b,c,d$ for readings 972, 984, 988, 990. The [four-input study](../circuits/README.md) found a minimum of three products for quadratics, or two nested products for a cubic. The following rows optimize different allowed sets.

| Readings | Construction | Products | Depth |
|---|---|---:|---:|
| Original four, exact published map | Quadratic | 4 | 1 |
| Original four, substitute $d^2-c^2$ for $d^2+c^2$ | Quadratic | 3 | 1 |
| Original four, allow a cubic | Cubic | 2 | 2 |
| Add degree 978 | Quadratic | 2 | 1 |
| Add degrees 729 and 954 to the original four | Quadratic | 1 | 1 |

### Five inputs remove the need for nesting

Let $r=x_{978}$. Compute the following two products in parallel.

$$
g=(a+b)d,\qquad h=(b-d)(d+r).
$$

Use the outputs
$$
(a+b+c+d+g,\quad a+b+c+h,\quad -a+b+c-g+h).
$$

The resulting full distances 4, 5 and 6 occur on 39, 23 and 16 pairs. Even all eight changing inputs cannot achieve one multiplication.

### Six inputs remove the second product

Now discard r. Let $e=x_{729}$ and $f=x_{954}$. Both e and f agree within each of the 78 pairs. Compute

$$
\boxed{g=(d+f)(b-d+e+f)}
$$

and append

$$
\boxed{(a-b+c+g,\quad -a-b+c+g,\quad a-b-c+d+g).}
$$

Full distances 4, 5 and 6 occur on 33, 25 and 20 pairs. The expansion explains exactly what the two additional coordinates contribute.

$$
g=bd-d^2+ed+fb+ef+f^2.
$$

The last two terms disappear from every pairwise difference. The useful additions are $e\,\Delta d+f\,\Delta b$. Each pair sees its own linear adjustment to the coefficients of d and b. One factored product implements both adjustments.

### Why these input counts are sharp

The singleton witnesses force all four original inputs for any three-symbol solution. The ledger has eight changing coordinates and fifteen other coordinates that are nonzero somewhere on the endpoints. All remaining coordinates are zero on this test set. A fifth raw input therefore gives only nineteen cases, including coordinates constant over the endpoints.

With one product its factors may be homogeneous linear forms, because constant shifts add only affine terms. Normalize each factor by its first nonzero coefficient and disregard their order. An output up to scaling and a constant is linear or the product plus a linear form. The five-input replay exhausts all 7,381 factor pairs per fifth input and all eligible output combinations. None works. Four-input solutions are included by allowing zero coefficients. Six raw readings are therefore necessary and sufficient for cost one.

A second proof rules out one product on the entire set of eight changing coordinates. Retain the 51 pairs whose differences lie solely on the four mandatory axes. All eight coordinates can still enter the factors. Only four linear coefficients can affect any output difference on this subset. The C++ verifier tests all 5,380,840 unordered pairs of the 3,280 projective linear forms. No triple even covers this subset. The five-input construction is consequently optimal among all changing-coordinate circuits.

The lower bounds concern the raw readings supplied to the checks. A precomputed linear combination still uses every raw input in its support.

## Why quadratic protection fails at sixteen and twenty on changing coordinates

For a quadratic over the ternary field write $q(x)=c+\ell^T x+x^T Bx$ with B symmetric. This representation exists since two is invertible. Then

$$
q(x)-q(y)=(x-y)^T\bigl(\ell+B(x+y)\bigr).
$$

A distance-one pair on axis i forces the affine function $s_i(z)=\ell_i+B_{i,*}z$ to be nonzero at $z=x+y$. Each of the three checks must satisfy this requirement. For a distance-two pair supported on i and j the only slopes needed are $s_i,s_j$. Their cross coefficients agree by symmetry of B.

This reduces the obstruction to two rows of a quadratic matrix. For each axis separately, exhaust the $(3^{13}-1)/2=797,161$ nonzero affine coefficient vectors on twelve variables up to sign. Retain those passing every corresponding singleton. Restore both relative signs when combining the two rows and impose cross-coefficient equality.

| Length | Axes | Surviving slopes, up to sign | Two-axis pairs | Distinct sets of misses | Disjoint pairs of miss sets |
|---:|---|---:|---:|---:|---:|
| 16 | 8748, 8892 | 17 and 1 | 160 | 10 | 5 |
| 20 | 78732, 80136 | 2 and 1 | 328 | 4 | 2 |

In both cases the graph joining disjoint miss sets is a perfect matching. Every set is nonempty. Three valid checks would need three pairwise disjoint sets, hence a triangle. A matching contains none. This excludes **every quadratic triple**, even with arbitrarily many products or higher-degree intermediate values that later reduce to quadratic functions. It also excludes depth one at any cost, because a single layer of products of affine forms has degree at most two.

The proof explains the effect of additional inputs. An unchanged coordinate contributes zero to $x-y$, yet may contribute a nonzero value to $x+y$. It can change the permitted slope functions. Thus the obstruction above is specific to the changing-coordinate input rule.

## Constructions at the two larger lengths

| Length | Input rule | Raw inputs used | Degree cap | First layer | Second layer by output | Products |
|---:|---|---:|---:|---:|---|---:|
| 16 | Changing | 12 | 3 | 20 | 12, 12, 12 | 56 |
| 16 | Changing | 12 | 4 | 15 | 11, 11, 14 | 51 |
| 20 | Changing | 12 | 4 | 34 | 19, 20, 23 | 96 |
| 16 | With context | 61 | 2 | 21 | 0, 0, 0 | 21 |
| 20 | With context | 218 | 2 | 24 | 0, 0, 0 | 24 |

The cubic at sixteen proves the exact minimum degree there. The quartic construction uses five fewer products than the cubic construction found. Whether a smaller cubic exists is open. At twenty the current certificates place the minimum degree at three or four with changing inputs.

**Construction method.** Form shared products $q_i=L_iM_i$ of seeded linear forms. The interpolation columns are the original variables, $q_i$, $q_i x_j$, and, for the degree-four search, $q_iq_j$. Work with differences of evaluations on actual endpoints. Build outputs sequentially. Before each output require a hit on every row that cannot afford another miss. For earlier outputs include extra distance-two constraints. Gaussian elimination over the ternary field exposes dependencies. Select nonzero right sides on pivot rows and repair zero dependent values by flipping signs. This is a search heuristic. The resulting explicit circuits are verified independently of how they were found.

For cubics, collect one second-layer product per original variable per output. For quartics, diagonalize the second-layer quadratic form on the variables and the shared products. Pair opposite signed squares by a difference of squares. The simple identity $x^2+y^2=-(x+y)^2-(x-y)^2$ handles equal signs. Only the final circuits enter the upper bounds.

For context constructions, select seven changing axes at sixteen and eight at twenty. Multiply each selected reading by a linear function of the context coordinates for each output, plus a free linear term. These products all run simultaneously. The designs use 54 and 210 additional context coordinates respectively. They trade much wider input access for reduced depth. No claim is made that every used context coordinate is necessary.

## Small constructions and general linear lower bound

Write $x_k$ for reading k. In the eight- and ten-digit rows a,b,c,d follow the listed order.

| Length | Readings | Three checks |
|---:|---|---|
| 6 | 33, 34 | Repeat $x_{33}+x_{34}$ three times |
| 8 | 81, 96, 102, 104 | With $g=(b-d)(a-c+d)$, use $b+c-d,g-b+d,g-b+d$ |
| 10 | 306, 312, 326, 328 | $a+c+d,a+c-d,-a+b+c+d^2$ |
| 14 | 2916, 2970, 2952, 2961, 2964 as a,b,c,d,e | $a+b+c,a-b-c+d+e,a-b-c+d-e$ |
| 18 | 26568, 26649, 26784 | Repeat their sum three times |

At lengths 8, 10, 12, 16 and 20, there are two singleton axes for which both relative signs occur on two-axis differences. In three linear checks all coefficients on both axes must be nonzero. Each check cancels one sign, and two checks cancel the same sign by the pigeonhole principle. The corresponding pair cannot survive three erasures. This applies to all linear maps of the window. The counts of obstructing axis pairs at the five lengths are 3, 1, 3, 6 and 10.

## What the numbers suggest

With the window restricted to changing coordinates, depth runs **0, 1, 1, 1, 0, 2, 0, 2**. With all inputs available, depth is **0, 1, 1, 1, 0, 1, 0, 1**. The latter happens to agree with the presence of a signed two-axis obstruction throughout this finite sample. No extrapolation to arbitrary lengths follows.

The most informative next tests are whether the full-window depth-one result survives at twenty-two digits, whether changing-coordinate cubics suffice at twenty, and how few context readings are needed to restore depth one at sixteen and twenty. A successful sparse context design would measure the cost of accessing the information that changes the slopes. The present 61- and 218-input constructions leave substantial room for that experiment.

## Replay and scope

From the repository root run `sh research/chapter17/scaling/replay.sh` with Python 3.10+, NumPy, g++ with C++17 support and GMP development libraries. Allow several minutes. The script regenerates the ledgers in a temporary directory and checks their uncompressed SHA-256 digests against `ledgers.sha256`. Tested with NumPy 2.3.5. The direct verifier is independent of the randomized construction process. The deterministic synthesis replay additionally checks exact output bytes and may depend on the NumPy version.

- The temporary `data/N.tsv` lists changing degrees in the header, then the two words and their projected strings in matching order. Leading zeros matter. The distance is the Hamming distance of the two strings because every changing axis is retained. For 12, 16 and 20, `N.ctx.gz` stores the common context string for each pair in ledger order.
- `verify.py` checks flags from the digit residue, every schedule and every prefix. In `circuits.json`, `axes` orders the raw inputs. Each first-layer record is a pair of ternary coefficient strings to dot with those inputs and multiply. Each output is a linear form plus a list of product pairs, all on the concatenation of inputs and first-layer products.
- `barrier.py` checks the slope obstruction. `width.cpp` tests all eight changing readings at twelve. `five.py` checks every possible fifth reading. `synthesize.py` regenerates the five larger designs. `results.txt` records the replay.
- For a separate arithmetic regeneration from this directory run `python3 regenerate.py /path/to/new-directory`. The original run used [commit 8606d33](https://github.com/berXpert/witt-carry-atlas/tree/8606d33e198661b2888dc9205a834419e3522918/research/chapter17), g++ and GMP development libraries. The script checks the three source blob IDs and compiles in temporary storage. It widens the seed driver's length assertion in a temporary copy to admit six digits. It changes no checkout files. All eight tables and all stored context columns were regenerated and matched. See `arithmetic.txt`.

The census reuses the Atlas [ghost seed driver](https://github.com/berXpert/witt-carry-atlas/blob/8606d33e198661b2888dc9205a834419e3522918/research/chapter17/localization/seed.cpp) and [pair recurrence](https://github.com/berXpert/witt-carry-atlas/blob/8606d33e198661b2888dc9205a834419e3522918/research/chapter17/twenty/census.cpp). It sorts sparse coefficient lists, finds the latest first difference between adjacent opposite flags, and filters close pairs by four disjoint groups. Every pair with at most three differences agrees on at least one group. Exact comparison follows grouping, so hash collisions only add work. This reproduces the arithmetic under the Atlas recurrence and its [precision argument](https://github.com/berXpert/witt-carry-atlas/blob/8606d33e198661b2888dc9205a834419e3522918/research/chapter17/localization/README.md). The recurrence is shared with earlier work. These checks have no Lean verification.
