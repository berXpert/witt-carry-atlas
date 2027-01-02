# What can an entire sequence share?

**Two independently weighted diffusion maps on 1,048,576 scrambled coordinates shared one direction per group at every scale.** We recovered both partitions from forward products alone. The compiled eight-step product used **67 MiB** including the basis and permutation. Its worst relative error against the original float64 callbacks on 15 fresh vectors was **2.41 × 10⁻⁷**. A full float32 matrix of this size would occupy 4 TiB. We did not construct one.

The fastest hand-written source control used the correct groups, combined all eight steps in the underlying order and paid for the permutation only at the two ends. It took 39.61 ms per vector. The learned product took **15.46 ms**, a **2.56×** speedup. Acquiring both operators and compiling took a median 4.45 s in a separate run. Including this setup gives a projected crossover near **185 applications** against the hand-written control.

[API and demos](README.md) · [Planner](PLANNER.md) · [Training results](SCALE.md) · [Metal results](METAL.md) · [Summary script](examples/report.py) · [Data](results/)

## Why this works

At each node, ask which linear combinations can affect another group. A second question matters just as much. Can a later operation move a local direction into one of those combinations? The [joint reduction](wittplan/nested.py) tests both questions. It builds a basis in which every generator has small, independent diagonal blocks. Products change only the blocks. Those blocks can be nonsymmetric and need not commute. The complete sequence uses one forward transform, one bank of small matrix products at each scale, and one reverse transform.

Here is the argument in exact arithmetic for compatible balanced trees with real coefficients.

1. Start with the dense leaf blocks. At the current scale, restrict **all unresolved** sibling interactions, including those from ancestors, to each node. Form a Gram matrix by summing outer products of input and output factor columns across the family. Its range spans all these directions. A tied factor only needs one copy.
2. Extend the active span until every local diagonal block and its transpose take it into itself. In exact arithmetic, adding the projected residual directions and repeating reaches the smallest such invariant extension from the chosen span. Orthogonality then implies the complement is also invariant. It receives and sends no out-of-node signal. Seal that detail block for each generator.
3. Transform the remaining interaction factors. Join the active halves and their sibling interaction into a parent block. Repeat upward. An induction gives one orthogonal coordinate map Q and block diagonal matrices Dᵢ with Aᵢ = Q Dᵢ Qᵀ. Therefore AB = Q (DₐDᵦ) Qᵀ. When all required blocks are nonsingular the inverse uses Dᵢ⁻¹ in the same coordinates. This explains why an eight-step result has the same shape as a single generator.

The implementation uses a common active width across nodes at each level, with at least one direction per node. It applies numerical eigenvalue cutoffs, pads to the largest request at that level and caps active width. It can retain more than the minimal span. The local Gram threshold is the larger of rtol² and 64 times local dimension times float64 machine epsilon, relative to the leading eigenvalue. The subsequent closure test uses rtol² on the summed residual Gram after normalizing each diagonal block by its Frobenius norm. These choices are heuristics. Scaling factors differently or adding redundant columns can change a truncated result.

**Accounting for approximation.** The discarded active-to-detail and detail-to-active blocks have disjoint locations. For a crossing rectangle UVᵀ, split both sides into retained a and discarded d coordinates. The missing squared norm is ‖U_d Vᵀ‖²_F + ‖U_a V_dᵀ‖²_F. Small Gram products give these numbers. Each later loss lives only inside previously retained spaces. Adding them gives the squared Frobenius loss before final storage rounding, up to numerical error. The [tests](tests/test_nested.py) reconstruct independent dense controls and compare this accounting at five rank caps. An input loss has no general guarantee for a long product or an ill-conditioned inverse. Check the actual calculation against independent source actions.

For fixed leaf width and bounded active width, deployed transforms and coefficient banks use O(n) state. Application and blockwise products also cost O(n). The implementation visits the remaining factors of the input tree at every scale. With fixed sibling ranks this takes O(n log n) work for a fixed number of input operators. An unconstrained active width can grow to the full dimension. This is a conditional reduction, with no claim about a general dense multiplication exponent. Related work includes [asymmetric multiresolution matrix factorization](https://arxiv.org/abs/1910.05132) and [learning multiresolution matrix factorization](https://arxiv.org/abs/2111.01940). Our evidence concerns this implementation and these inputs.

## Finding the groups with one vector per level

The [generator](examples/chain.py) uses weighted undirected paths within width-eight leaves. Each edge weight is uniform in [0.03, 0.13). At each level a node exchanges a fraction of its value with the average of the opposite sibling, with a common rate per sibling pair drawn from [0.06, 0.14) divided by the depth. Its diagonal compensates for transport so constants survive. The rates and local paths differ between A and B. The actions do not commute. On the ordered million-wide data the largest sampled relative difference between ABx and BAx was 1.42%.

The shared scalar across each sibling rectangle also makes a more specialized [discovery algorithm](wittplan/uniform.py) possible. It requires a known leaf width, a balanced binary partition, equal constant entries in the two directed rectangles for each sibling pair, and sufficiently separated pivot responses. The leaves themselves can be nonsymmetric. The fitter receives a row-batched forward callback returning float64, the dimension and leaf width. It sees no entries, labels, edges or adjoints.

* Place one pivot of value one at the first available coordinate of every current node, all in one input vector. Contributions from other nodes add an offset e constant across this node. The opposite half has response v = c + e where c is this pair's entry value.
* Find the half-size cluster excluding the pivot using the two middle order statistics. Reject missing or ambiguous splits. The default matching threshold is 10⁻¹³ times max(1, |v|). Recover c = v − e. At the next level every other node contributes twice as many pivots, plus there is one new pivot in the sibling, so the offset for both children is 2e + c = e + v.
* At the leaves, eight parallel input vectors probe the same relative slot across all groups. Subtract the known offsets. Validate the rounded representation on five new Gaussian vectors. With 17 splits this costs **17 + 8 + 5 = 30** forward vectors per map. Vector count differs from callback count because probes can be batched.

[The shuffled study](examples/shuffled.py) applies the same unknown random permutation to both axes of both matrices. Each matrix is discovered independently. Every fitted group agreed with the hidden hierarchy up to sibling swaps and within-leaf order at all levels in all 18 fits across widths 4,096, 65,536 and 1,048,576. The group labels are used only for evaluation. A separate five-vector test per pair checked the complete chain against (AB)⁴ with B acting first. Shuffled million-wide records are [35](results/shuffled-1048576-35.json), [58](results/shuffled-1048576-58.json) and [81](results/shuffled-1048576-81.json).

This exact-cluster method can fail on tied values, noisy products, a wrong leaf width or nonuniform off-diagonal factors. An identity callback, for example, does not identify a particular tree. The older general blind experiment used 197–199 probes for rank-one factors, discovering the leaf width as well. That problem had weaker assumptions. No general probe-count improvement follows from this special case.

## Matched speed comparisons

Single-vector timings are in milliseconds. The [same-precision comparison](examples/baselines.py) uses float32 evaluation throughout. NumPy and PyTorch receive contiguous dense weights for free. The precomputed columns use three dense matrix multiplications, AB, its square and its fourth power, in float64 before conversion back to float32. Timings exclude setup. The hand-written reference knows the correct groups. All five widths used scrambled labels. [Full timing and error records](results/baselines.json)

| Width | NumPy 8 calls | PyTorch 8 calls | NumPy precomputed | PyTorch precomputed | Hand-written 8 steps | Shared basis |
|---:|---:|---:|---:|---:|---:|---:|
| 256 | 0.0206 | 0.0212 | 0.0026 | 0.0027 | 0.633 | 0.0917 |
| 1,024 | 0.295 | 0.292 | 0.0255 | 0.0257 | 0.834 | 0.130 |
| 4,096 | 16.352 | 16.343 | 2.039 | 2.048 | 1.122 | 0.199 |
| 65,536 | — | — | — | — | 3.608 | 1.101 |
| 1,048,576 | — | — | — | — | 39.609 | 15.457 |

Dense precomputation wins at the two small widths. At 4,096, shared evaluation was about 10.2× faster than precomputed NumPy. The NumPy build took 1.95 s in float64. A first experiment with all three dense products in float32 took 0.457 s but reached **4.24 × 10⁻⁵** relative error, above our 10⁻⁵ comparison target. The float64 setup brought this below 3.70 × 10⁻⁷. Both versions are in the records. Dashes mark cases we skipped because a single dense float32 matrix would require 16 GiB or 4 TiB.

The separate shuffled discovery run needed 2.16 s for two acquisitions and 2.30 s for joint reduction and compilation at the largest width. The median of whole setup times was 4.45 s. Eight applications of the two recovered scalar trees took 55.74 ms. Applying their compiled result took 15.86 ms in that run. The pair of recovered trees used about 81 MiB, including two orders. The final operation used approximately 42 MiB for the basis and order plus 25 MiB for the coefficients. This is about **62,600×** less stored tensor data than a single full float32 matrix. The process high-water mark for the shuffled run was 1,297 MiB, including callbacks, validation, temporary arrays and runtime.

### Previous library on identical inputs

For a direct comparison with the earlier packed implementation, [the ordered run](examples/chain.py) supplied the same two diffusion maps in tree order. The earlier `peel` routine used 80 forward vectors per map at width 1,048,576, with known order, leaf width eight and rank cap one. The two acquisitions together took 9.59 s. We converted both to the previous tied float32 packed representation, then fed those same objects to the new reduction. Its 2.37 s cost is shared across all following operations. The largest observed ordered-process peak was 1,681 MiB. [35](results/chain-1048576-35.json) · [58](results/chain-1048576-58.json) · [81](results/chain-1048576-81.json)

| Task | Previous ms | Shared ms | Speed ratio | Previous state | Shared result | Additional shared build |
|---|---:|---:|---:|---:|---:|---:|
| ABx | 66.51 | 15.57 | 4.27× | 188 MiB | 67 MiB | 24 ms |
| (AB)⁴x | 240.53 | 15.62 | 15.40× | 188 MiB | 67 MiB | 69 ms |
| Solve Ax = b | 41.02 | 16.17 | 2.54× | 178 MiB | 67 MiB | 72 ms |

The shared family containing both generators occupies 92 MiB. A deployed result can discard the two generators. The solve used unshifted A, whose diagonals here exceed the sum of all off-diagonal magnitudes. The prior factor build took 753 ms. Maximum fresh residual was 1.30 × 10⁻⁷ for the new solve. The 15.4× result is relative to **eight packed applications on this family**. The original float64 source timing in the logs serves as a diagnostic. Use the float32 matched table for comparisons with a custom implementation.

In the earlier study the generic million-wide two-matrix block product occupied 313 MiB and took 65.39 ms per vector, versus 53.80 ms for two packed applications. Those independently varying rank-one factors are harder. Directly comparing the earlier 313 MiB with the current 67 MiB would confound the algorithms with two different inputs.

## What went wrong, and why the planner matters

[Control generator](examples/controls.py) · [35](results/controls-35.json) · [58](results/controls-58.json) · [81](results/controls-81.json)

- **Rank-one interactions alone failed.** On the older random shuffled generator at width 4,096, the median two-step relative errors at caps 1, 2, 4, 8 and 16 were 68.6%, 79.7%, 91.4%, 91.9% and 91.2%. Different caps change the coordinate maps at later levels. Increasing one is no monotonic guarantee. Forcing these fits required disabling the per-matrix error gate. The planner retained the existing sequence at both tested tolerances.
- **A single coupling direction was insufficient.** A two-field example sends only the first field across groups. Local mixing transfers information between the two. Omitting the invariance step produced up to 8.864% eight-step error. Including the step discovered exactly two active directions per group at all levels and brought the maximum below 7.2 × 10⁻¹⁵ in float64.
- **Small losses accumulate.** We subtracted ε times independent absolute standard normal variates from the diagonal. At ε = 0.001 and cap one, median per-map loss was 0.0379%. The two-, eight- and 32-step discrepancies were 0.0553%, 0.215% and 0.552%. At ε = 0.05 the 32-step discrepancy was 26.1%. The planner chose the original sequence for 10⁻⁵ accuracy and a shared approximation for 1% accuracy over 1,000 calls at ε = 0.001.
- **Sometimes a different basis is better.** For a 32-step asymmetric periodic stencil, the optional cyclic FFT route won at 1,000 calls. It infers the entire transfer function from one impulse response. Probe checks are essential because one column alone cannot establish cyclic structure. The controls use eight calibration vectors and 16 independent checks. All one-call decisions used the original sequence.

The [broader planner study](PLANNER.md) includes approximate products, dense export, low rank, Toeplitz FFT and storage caps. The [training study](SCALE.md) and [GPU measurements](METAL.md) ask a different question about representing neural network weights. Activations and attention between linear projections preclude collapsing an entire Transformer with the matrix-product identity above.

## Replay

Branch `codex/vela-tree-planner` started from fetched `origin/main` at `7c91cbed57000bd261484ec819092edbd95a63ec`. The five previous research packages were used through versioned wheels from their separate assignments. The earlier algebra demo supplies all five. The parent chapter index is the only edit outside this directory. These are numerical experiments and conditional arguments. No Lean files changed.

| Research wheel 0.1.0 | Branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |
| wittprobe | codex/vela-probe-tree | `0b850e2d550493f9449e7a9faef1e6185e9f1c9d` |
| wittalgebra | codex/vela-tree-algebra | `4dca5e0d774edda3c67befdcecc6d464b5afe0c9` |

Apple M1 Pro, 16 GiB, macOS arm64, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1 and threadpoolctl 3.8.0. CPU measurements used a single thread per process. Some separate studies ran concurrently. Timings are local measurements. The operator studies used seeds 35, 58 and 81 and second-map seeds offset by 100. Single-vector medians used one warmup and seven timed calls per seed, eleven for the matched dense comparison. Tables give medians across seeds. Setup was measured once per seed excluding source generation. Break-even is the median of per-seed setup divided by per-call savings, rounded up. The component medians need not sum to the median total. State counts logical coefficients and indices. Process high-water marks are cumulative and include scratch. Relative errors compare Euclidean norms against the double-precision reference, except in the stated controls comparing against previous fits.

From this directory, use the sibling research bundle or the five matching wheels. With Python assertions enabled, the following reproduces the operator results. The full replay writes new results under the same filenames. The quick demo requires no external data.

~~~sh
prev=../../../../witt-vela-tree-algebra/research/chapter20/tree-algebra
mkdir -p dist results
unzip -o "$prev/dist/wittalgebra-demo.zip" 'wheels/*' -d dist
python3 -m pip install dist/wheels/*.whl '.[bench]'
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m examples.demo --plan
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.chain
python3 -B -m examples.shuffled
python3 -B -m examples.baselines
python3 -B -m examples.controls
python3 -B -m examples.report
bash ../run.sh quick
~~~

The memory measurements need Unix. The chain and shuffled scripts accept `--widths 4096` for a smaller check. The summary reads the complete stored grid. The [planner](PLANNER.md#replay), [training](SCALE.md#replay) and [GPU](METAL.md) studies have separate replay instructions. The training example uses [nanochat GPT](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat) (the package initializer, gpt, common, flash_attention and optim modules) under `dist/upstream` and [Tiny Shakespeare](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) at `dist/shakespeare.txt`. The optional previous pilot checkpoint comes from the same algebra demo. Neither upstream source nor corpus is included in this distribution.

With the four balanced seed-35 checkpoints present, build the local demo with `python3 -m pip wheel --no-deps -w dist .` followed by `python3 -B -m examples.bundle`. An extracted demo already contains the complete set of wheels. The wheel, distribution zip and checkpoints stay under the ignored dist directory.
