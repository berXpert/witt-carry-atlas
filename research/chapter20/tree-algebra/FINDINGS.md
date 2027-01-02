# Computing with a discovered hierarchy

**We multiplied two independently fitted matrices of width 1,048,576 and stored the product in 313 MiB.** Its action differed from the original composition by less than 1.63e−7 on the 15 test vectors. The previous library's two packed applications remained faster for just one vector. Compiling the product lets us compute its entire diagonal directly, and lets us export a standard sibling tree for further operations. A dense float32 result alone would occupy 4 TiB.

**The most useful numerical result was a solve.** On a spatially varying kernel at width 16,384, three refinement steps took 13.53 ms per right-hand side once fitted, compared with 51.57 ms using SciPy CG with a periodic FFT preconditioner. Setup cost 376 ms, so the faster per-solve result matters after about ten similar right-hand sides. The kernel had no planted tree. [Setup, tolerances and failures](ITERATIVE.md)

[Library guide](README.md) · [Noisy discovery](NOISY.md) · [Learning from a running Transformer](OBSERVE.md) · [nanochat pilot](NANOCHAT.md) · [Raw records](results/)

## Million-wide controls

We repeated the previous rank-one sibling experiment on seeds 35, 58 and 81. Each generated source is a sum of symmetric dense 8 by 8 leaves and 17 levels of sibling interactions. Source factors originate in float32 and the product service uses float64. Each trial permutes the coordinates on both axes together. The fitter receives a batched forward callback, width and a declaration of symmetry. It recovers the leaf width and order. We fit a second independent set of values with seed + 100 on the same partition for the product tests. Both fits use `wittprobe.fit_products(..., symmetric=True, tie=True)`. Each consumes 197–199 forward vectors including five check vectors. We never formed wide dense inputs, products or inverses.

The arithmetic uses real float32 here. Times are medians over three seeds. Each application timing is a median of nine runs after one warmup. Construction is timed once per seed, excluding source generation. Error is the largest of five fresh relative Euclidean errors per seed. State sizes count tensor payload for the specified object, including permutation indices. Separate representations can share factors and are measured individually. The full product experiment including references and scratch reached 3,710 MiB peak resident memory. The figures are specific to these synthetic operators and this hardware.

### Which product should we use?

[Product runner](examples/compiled.py) · [35](results/compiled-1048576-35.json) · [58](results/compiled-1048576-58.json) · [81](results/compiled-1048576-81.json). Two fits together took a median 44.74 s. Converting an individual packed operator to the arithmetic snapshot took about 70 ms in the solve experiment. The table starts after acquisition and snapshot conversion.

| Method for AB | State | Build | Apply once | What it supports |
|---|---:|---:|---:|---|
| Previous packed pair, A(B(x)) | 188 MiB | Already fitted | **53.80 ms** | Fastest single vector here |
| Lazy composition of two snapshots | 216 MiB | Retain snapshots | 67.38 ms | Also supports incompatible partitions |
| [Block product](wittalgebra/local.py) | **313 MiB** | **0.740 s** | 65.39 ms | Diagonal in 28.84 ms |
| [Standard product tree](wittalgebra/algebra.py) | 1,400 MiB | 1.730 s | 173.75 ms | Further multiplication, solves, rank reduction |

The block product stores a new representation of AB. Its evaluation needs no calls to the original operators. It uses about 13,400 times less state than a full dense result and 4.47 times less than distributing every correction into a standard tree. The full tree's largest output error was 1.66e−7 or less. We validated the full product diagonal in independent small tests. At the largest scale we checked four random positions per seed by applying both reference matrices to basis vectors. The largest absolute discrepancy was below 3.15e−8. The reported diagonal timing excludes compilation.

### Algebra of the product

At a level write the remaining matrices as
$$A=D_A+U_A P_A V_A^T,\qquad B=D_B+U_B P_B V_B^T.$$
The D matrices are block diagonal over the children, and their diagonal blocks contain all finer interactions. U and V are block-diagonal stacks with one factor per child. P swaps neighboring sibling summaries of the appropriate rank. Then
$$AB=D_A D_B+(D_A U_B)P_B V_B^T + U_A P_A(D_B^T V_A)^T + U_A K V_B^T,$$
$$K=P_A(V_A^T U_B)P_B.$$

The first term recurses. The two middle terms are sibling interactions. **The last term stays inside each child** because the two swaps return to the starting side. It only needs a small rectangular matrix per child. We keep that term at its current scale, store the two transformed factor arrays, and form the small leaf products. The diagonal follows by rowwise inner products of the factors of these within-child terms plus the leaf diagonals. The method allows nonsymmetric matrices and different ranks at different levels.

To export a standard tree we restrict every within-child update to both subchildren. At a finer off-diagonal block, contributions arrive from every ancestor. For inputs with rank allowances a and b at a given level, the new sibling factor width is at most a + b plus the sum of the smaller rank allowances at all coarser levels. Here the stored widths run from 2 to 18. These are factor widths, possibly larger than numerical rank. With bounded ranks and fixed leaf size, the block representation has O(n log n) storage. The uncompressed export can grow to O(n log² n). The current implementation revisits subtrees to transform columns, so even building the compact product can take O(n log² n) work.

**Recompression.** For each off-diagonal rectangle, take thin QR factorizations of both factors, decompose the small triangular product by SVD and restore balanced factors. These rectangles and the dense leaves have disjoint supports. Summing all omitted squared singular values gives the squared Frobenius truncation loss in exact arithmetic. The reported fraction is relative to the computed product and excludes discovery error and floating-point roundoff. The implementation uses a common rank per level, chosen by the most demanding block. A hard cap overrides the relative tolerance.

| Rank cap at width 65,536 | State | Relative Frobenius loss | Fresh vector error | Apply |
|---:|---:|---:|---:|---:|
| 1 | 9.0 MiB | 25.74% | 25.74% | 1.93 ms |
| 2 | 15.5 MiB | 2.196% | 2.210% | 3.55 ms |
| 4 | 27.0 MiB | 0.1556% | 0.1561% | 4.25 ms |
| 8 | 44.0 MiB | 0.00126% | 0.00128% | 6.45 ms |

Each number is a median across seeds. Fresh error uses the pooled norm of five vectors per seed. Keeping the original rank one was a poor approximation. The rank sweep stops at 65,536. The untruncated block product took 15.56 MiB and 3.60 ms at this width, making it preferable here when a standard tree is unnecessary.

## Solving and inverting

[Solver](wittalgebra/factor.py) · [Experiment](examples/wide.py) · [35](results/wide-float32-1048576-35.json) · [58](results/wide-float32-1048576-58.json) · [81](results/wide-float32-1048576-81.json)

We solve **(A + 16I)x = b**. We chose the positive shift for a controlled, well-conditioned benchmark. The generator's unshifted symmetric matrix can be indefinite. For each fitted operator we verified an upper bound below 16 on the spectral norm by adding the maximum leaf Frobenius norm to the sum of per-level maximum products of sibling factor norms. Thus every shifted fitted diagonal subtree is positive definite. Five new random solutions per seed generate right-hand sides with the original double-precision callback. Residuals and solution errors are checked against those originals.

| Operation at width 1,048,576 | Time | Tensor state |
|---|---:|---:|
| Prior packed matvec on A, repeated here | 26.99 ms | 94 MiB |
| Discovery including validation | 23.93 s | 94 MiB returned |
| Snapshot conversion | 70.43 ms | 108 MiB |
| Reusable factorization | 734.83 ms | 178 MiB |
| Each subsequent solve | **37.45 ms** | Reuse factor |
| Extract all inverse diagonal entries | 338.61 ms | Reuse factor plus output and scratch |
| Expand inverse as sibling tree | 1.218 s after factorization | 1,264 MiB |
| Apply expanded inverse | 168.75 ms | Reuse expanded tree |

The old report measured 26.68 ms per packed multiplication. Applying the new inverse costs about 1.39 of the remeasured original products here. Both worst relative solution error and worst residual were below 1.47e−7. The expanded inverse stayed below 1.78e−7 residual. Four inverse diagonal entries per seed agreed with individual solves to float32 precision. No million-wide dense timing was attempted.

### Why the factorization works

Starting at the leaves, let D collect the already solved child blocks, W = D⁻¹U and S = I + PVᵀW. A block Woodbury update solves the parent by
$$y=D^{-1}b,\quad x=y-W S^{-1}P V^T y,\quad \det A=\det D\det S.$$
We use pivoted LU on the small leaves and coupling matrices, store their inverse actions and accumulate determinant signs and log magnitudes. At each level we also update all unused ancestor columns. For fixed ranks the cost is O(n log² n) to build, O(n log n) to store and apply. To export an inverse tree, use the transposed child inverse on V and distribute the low-rank correction as in the product. For just the diagonal, retain only each child's self-interaction.

There is no global pivoting. For example, a matrix that exchanges two halves has a valid inverse and singular diagonal children. The factorization rejects it. Severe ill-conditioning can amplify acquisition error or defeat local inversion even with nonsingular children. A diagonal shift changes the problem. Use [residual correction](ITERATIVE.md) if the original callback is available and the fit is approximate.

These are applications of established hierarchical low-rank arithmetic. See [Massei, Robol and Kressner on HODLR and HSS operations](https://arxiv.org/abs/1909.07909) and [Ambikasaran and colleagues on fast structured solves and determinants](https://arxiv.org/abs/1403.6015). Our finite experiments connect such operations to hidden-order recovery. They do not establish a new dense multiplication exponent.

## Conventional library controls

[Benchmark](examples/dense.py) · [256](results/dense-256.json) · [1,024](results/dense-1024.json) · [2,048](results/dense-2048.json) · [4,096](results/dense-4096.json)

These controls use seed 35, float64 throughout, the same two-operator family and original dense references materialized solely for comparison. We measured one CPU thread with Accelerate and OpenBLAS thread limits, PyTorch set to one thread, a warmup and the median of three construction or nine application times. All times below are milliseconds. The dense result contains every entry. The two new outputs retain factors and do not include any conversion to a dense output. Reading every entry still costs quadratic work.

| Width | Discover both | Build block product | Exported product, total build | Dense NumPy A @ B | Dense PyTorch A @ B |
|---:|---:|---:|---:|---:|---:|
| 256 | 14.06 | 0.359 | 0.503 | **0.104** | **0.103** |
| 1,024 | 28.68 | 0.809 | 1.151 | 7.31 | 7.30 |
| 2,048 | 48.74 | 1.269 | 1.908 | 77.20 | 73.88 |
| 4,096 | 97.08 | 2.162 | 3.406 | 651.62 | 649.26 |

For 4,096 the sum of the two fits and block-product construction was 99.24 ms. This sum excludes snapshot conversion, generation of the product services and reference materialization. The synthetic callbacks can already multiply efficiently. A slow callback can dominate discovery. The dense control assumes the two dense inputs are already available.

| Width | Factor shifted A | Reused solver | Reused SciPy Cholesky | Reused PyTorch Cholesky | NumPy solve incl. setup |
|---:|---:|---:|---:|---:|---:|
| 256 | 0.498 | 0.0768 | 0.0297 | 0.0361 | 0.189 |
| 1,024 | 0.929 | 0.118 | 0.319 | 0.529 | 5.10 |
| 2,048 | 1.421 | 0.157 | 1.917 | 3.080 | 38.37 |
| 4,096 | 2.410 | **0.229** | 11.462 | 14.180 | 411.86 |

The solver also supplies a signed log determinant. SciPy reuses a Cholesky factor with two triangular solves. PyTorch calls cholesky_solve. Their separate 4,096 Cholesky construction times were 811 and 913 ms on this machine. The first 4,096 fit cost 48.93 ms. These local timings are sensitive to library build, hardware and layout. Direct dense methods were faster on small inputs. At 4,096 the compact product applied in 0.428 ms against 0.524 ms for the old pair and 10.14 ms for two NumPy products. At the same width the relative errors against dense products and solves were below 8e−15 on the test vector. At a million the old packed pair was faster than the new compiled product, as shown above.

## Noisy discovery and neural observations

**Noisy entries.** The [entry solver](NOISY.md) estimates a noise scale and learns separate directed ranks. At width 4,096 and 1% RMS independent Gaussian perturbation it used 8.12% of entries and recovered all 3,066 groups and 3,065 ranks across three seeds. Mean prediction error was 0.517% relative to the clean operator and 1.116% relative to the noisy one. Earlier exact recovery rejected the 0.1% controls. The new automatic pilot passed 28 of 30 primary trials and all 12 additional width-512 trials with one retry allowed. It needs entry access. Stronger noise can defeat it.

**Running network.** We fitted low-rank affine maps to observed inputs and outputs and used logit sensitivity to distribute the rank budget. The [full study](OBSERVE.md) covers both immediate replacement and retraining. The matched 900 + 300 comparison has identical optimizer draw streams and an optimizer restart. The new compact model reached mean test perplexity 7.8562 versus 7.8463 dense and 7.9843 for the previous selected hierarchy. CPU batch-16 times were 1.492, 1.432 and 3.810 ms respectively. Our model and the previous hierarchy both use 358,916 bytes, compared with 819,716 dense. The separate previous compact-from-start model scored 8.1269 after 1,200 compact updates and used no dense prefix. These comparisons have different fitting and training costs.

The new network method needs intermediate activation hooks and a running teacher during acquisition. It copies untouched layers and uses independent low-rank maps. Its gain cannot be attributed to the tree solver. The [upstream nanochat test](NANOCHAT.md) successfully replaced all 12 block projections in a two-layer character GPT. The fitted network had 46.2% fewer parameters and 1.67% higher test perplexity, and took about 5% longer per batch. This establishes a local integration path. Production-scale speed and quality remain open.

## Replay

Branch `codex/vela-tree-algebra` started from fetched `origin/main` at `4139cae1322ade352f797564576cad01268fa247`. We used versioned wheels and records from the following prior research branches as dependencies. They remain separate from this branch.

| Research wheel 0.1.0 | Branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |
| wittprobe | codex/vela-probe-tree | `0b850e2d550493f9449e7a9faef1e6185e9f1c9d` |

Apple M1 Pro, macOS arm64, 16 GiB RAM, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1 and threadpoolctl 3.8.0. Some work overlapped on the host. The observations are finite tests, and the algebraic derivations are conditional on the stated structure. No Lean files changed.

The installed demo instructions are in [README](README.md). For full replay in a checkout use the sibling worktrees and their archived checkpoints and corpus, or regenerate them from their study guides. From the package directory with assertions enabled and a Python environment active, run

~~~sh
python3 -B -m examples.report
prev=../../../../witt-vela-probe-tree/research/chapter20/probe-tree
mkdir -p dist results
unzip -o "$prev/dist/wittprobe-demo.zip" 'wheels/*' -d dist
cp "$prev/dist/shakespeare.txt" dist/
python3 -m pip install dist/wheels/*.whl '.[bench]'
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo
python3 -B -m examples.wide
python3 -B -m examples.compiled
python3 -B -m examples.dense
python3 -B -m examples.iterative
python3 -B -m examples.iterative --budget
python3 -B -m examples.noisy
python3 -B -m examples.noisy --estimate
python3 -B -m examples.noisy --holdout
python3 -B -m examples.observe
python3 -B -m examples.observe_equal
NANOCHAT_DTYPE=float32 PYTHONPATH=.:dist/upstream python3 -B -m examples.nano
python3 -B -m examples.report
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
python3 -B -m examples.bundle
~~~

For the optional nanochat run see [upstream setup](NANOCHAT.md). The package itself does not import nanochat. The bundle builder expects both seed-35 checkpoints. Use `--widths 4096` on the wide and compiled experiments for small checks. The runner for the large experiments uses the Unix resource module. Replaying experiments replaces the corresponding JSON files and local checkpoints. The wheel and bundle live in the ignored dist directory. The [tests](tests/test_algebra.py) use independent small dense constructions, changed sibling orders, incompatible orders, rank-zero cases, gradient checks on the right-hand side, import of earlier modules, signed determinants, singular children, inverse identities and truncation losses.
