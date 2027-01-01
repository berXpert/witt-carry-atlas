# Discovering a shared basis and using it in a Transformer

[Library guide](README.md) · [Two partners determine a family](UNIT.md) · [Model timings](#trained-transformer-inference) · [Replay](#replay)

**Several matrices can reveal coordinates that one matrix leaves ambiguous.** We found three ways to use that information. On Chapter 20 data two matrices predict an entire family of noncommuting real operators. On shuffled circular data two arrays expose a hidden ordering. In a trained encoder–decoder Transformer, twelve attention matrices identify a single rotation when the architecture encourages it.

The practical criterion is the cost of entering and leaving the shared basis. On this CPU, the recovered width-1,024 Transformer generated an eight-token answer in **6.81 ms** with caching versus 15.10 ms for its dense export. The recovered width-64 model was slower. The dense control trained without restrictions did not develop the required structure. The measurements cover short synthetic sequences on one machine.

## When two partners suffice

From [the 81-row modular partner table](../data/81.csv) let $f$ be row 1, and $A_k[i,j]=f(kij\bmod 81)$. Give the general solver only $A_1$ and $A_2$. They do not commute. A common diagonal basis is impossible. The solver identified nine real scalar directions and 36 planes. The **same basis** fit all 52 other unit multipliers. Each extra matrix occupied 153 real numbers once the dense $81\times81$ basis was known.

Even projecting the other inputs was unnecessary. The block recurrence $C_0=A_1$, $C_{t+1}=C_t A_1^\dagger A_2$ reconstructed all $A_{2^t}$ with worst held-out relative error $4.41\times10^{-14}$. This requires a known rule for ordering the predictions. The nonunit $A_3$ was a negative control and had 53.05% relative error in the frozen partition. The [proof and numerical cutoffs](UNIT.md) explain why scalar and planar pieces suffice for **any real table** modulo $3^m$ under the unit action, even with singular matrices. This is a research argument in characteristic zero. The chapter's field-of-three rank calculations concern different arithmetic.

## Three ways to learn coordinates

### General orthogonal splitting

For $L$ dense matrices form a random symmetric combination of their symmetric parts. A common orthogonal reducing projector commutes with it. With a simple spectrum the projector selects a subset of its eigenvectors. Connect directions whenever any operator couples them. Connected components yield the common blocks in exact arithmetic. The [solver](wittcommon/orthogonal.py) verifies every reconstructed matrix and handles some degeneracies with an additional Gram combination and a bounded commutant calculation. Fit costs $O(Ln^3)$ in the main path. Storing the full basis and performing two basis changes costs $O(n^2)$ even if the blocks are tiny.

### A small repeated rotation

The [local solver](wittcommon/local.py) looks for $n=gb$ and one orthogonal $g\times g$ matrix $Q$ such that

$$
A_\ell=(Q\otimes I_b)\,\mathrm{diag}(B_{\ell,1},\ldots,B_{\ell,g})\,(Q^\top\otimes I_b).
$$

Each $B$ is a free $b\times b$ matrix. They may be asymmetric, singular or noncommuting. Freeze the row and column **inside** each block at $r,s$. Across groups the resulting $g\times g$ slice has the form

$$
S_{\ell,r,s}=Q\,\mathrm{diag}(B_{\ell,1}[r,s],\ldots,B_{\ell,g}[r,s])\,Q^\top .
$$

These slices share eigenvectors even when the original operators do not. Each hidden group has a signature made from all its entries across all members. Randomly contract all the slices into one small symmetric matrix, then diagonalize it. Different signatures coincide under a continuous random contraction only on a finite union of hyperplanes. Identical signatures can be rotated freely without changing any member. In the [repeated-block test](tests/test_local.py), one matrix leaves groups 1–2 and 3–4 indistinguishable. The other leaves 1–3 and 2–4 indistinguishable. Combining them resolves all four directions up to signs and ordering.

In floating point the code tries divisors $2\le g\le32$, largest first, with two attempts per surviving candidate. It normalizes each input by its maximum magnitude, uses seed 35 by default, and requires a relative off-block Frobenius norm at most $10^{-10}$ for **each** input. A zero matrix has zero residual. The Transformer uses $10^{-5}$ on float32 exports and requires $b$ divisible by the head count. Ill-conditioned contractions can lead to a missed fit.

An inexpensive exclusion works even for approximate representations. Every slice must be symmetric, regardless of $Q$. If $\tau$ transposes just the group indices, any proposed fit has relative error at least

$$
\frac{\lVert A-\tau A\rVert_F}{2\lVert A\rVert_F}.
$$

This follows from orthogonality of symmetric and skew-symmetric parts. On the three conventionally trained models, this lower bound was at least **48.4%** across all twelve matrices and every tested group count 2, 4, 8, 16 and 32. It rules out accurate fits of this form in the specified feature order. Other permutations, structures or approximations with retraining remain open.

For one group count the verification costs $O(Lgn^2)$, plus the small eigensolve. Storage for the fitted family is $g^2+Ln^2/g$ real scalars. A chain of $k$ matrix actions takes $O(gn+kn^2/g)$ operations including both coordinate changes. One can trade cheap changes for wider blocks. The default search prioritizes compactness, with no claim of selecting the fastest plan.

### Shared ordering from ambiguous entry values

The optional [cycle adapter](wittcommon/cycles.py) extends the earlier wittbasis 0.1.0 layout. Each member may have either sign in $A[p(i),p^{s}(j)]=A[i,j]$, $s=\pm1$. Colors are now tuples of entries across matrices. A unique color in each row can give a shift or reflection of a hidden order. Two reflections can yield a shift. The search tries affine permutations, joint colors across all members, the first 16 pairs and single members. It tries up to 16 colors of each degree one and two per group. At most 128 cycles and $n^2/2$ complex coefficients per member are accepted. A full scan checks the original values before float64/complex128 Fourier arithmetic.

In the [shuffled control](examples/cycles.py) two tables encode the same random offset label modulo $b$ and $b+1$, with $b=\lceil\sqrt n\rceil$. The pair identifies the label, while each table repeats colors. A third table uses the opposite orientation. Over seven sizes (31, 47, 81, 127, 243, 257, 509), eight seeds (0–7) and both initial signs, joint search found the hidden cycle for 112/112 triples and 112/112 same-sign pairs. It succeeded on 0/112 opposite-sign pairs and the original single-matrix search succeeded on 0/336 individuals. These are finite results for the bounded searches. The construction deliberately supplies complementary information.

At side 2,048 the three-operator action took 3.438 ms in NumPy, 3.405 ms in SciPy, 0.171 ms using three separate wittbasis calls and **0.086 ms** sharing the transforms. Fitting took 69.84 ms. A cached compact product applied in 0.059 ms, compared with 0.994 ms for a cached dense product. At side 256 even the shared action took 0.029 ms versus 0.014 ms for SciPy. [Measurements](circular.txt)

## Matrix chain benchmarks

The [chain benchmark](examples/benchmark.py) plants eight independent sets of small Gaussian blocks divided by $\sqrt b$. Their common basis is either a random dense orthogonal matrix or a small random rotation repeated as above. Fit sees only the eight real float64 arrays. The number of groups is 16 at side 128 and 32 at 512 and 1,024. The timer calls the indicated solver directly. The general solver has no information about the block sizes. The local solver searches the divisors itself.

Each row shows **total milliseconds for 448 different multiplication orders** on independent vectors, seven batches of 64 after one warmup. The methods receive identical requests for each test. NumPy and SciPy BLAS apply each chain from the right. The final column adds the median of three setup timings to the actual total application time. Inputs and reference checks are outside the timer.

| Hidden coordinates | Side | NumPy | SciPy | Fit alone | Shared, including fit |
|---|---:|---:|---:|---:|---:|
| General | 128 | 6.63 | 6.98 | 2.30 | 12.00 |
| General | 512 | 135.49 | 135.50 | 57.14 | 92.99 |
| General | 1,024 | 910.74 | 908.65 | 321.99 | 456.93 |
| Repeated | 128 | 6.59 | 6.92 | 0.72 | 8.27 |
| Repeated | 512 | 150.20 | 148.63 | 6.72 | 19.59 |
| Repeated | 1,024 | 944.47 | 910.19 | 27.52 | 53.03 |

At 1,024 rows the median savings covered fitting after about 187 changing queries for the general basis and 14 for the repeated rotation. On the general family, when the order was **fixed**, a cached dense product won at 0.080 ms in SciPy versus 0.251 ms with dense basis changes. On the repeated family even a single operator could pay after setup. The eight matrices used 263,168 real coefficients, including the small basis, versus 8,388,608 in the dense input. Slot counts exclude metadata and temporary arrays.

The [raw measurements](chains.txt) include 32-column batches and fixed products. The [untimed audit](checks.txt) rechecked every measured order against NumPy. Worst relative vector error over 2,688 queries was $6.16\times 10^{-12}$. The tests do not change the complexity of multiplying general dense matrices.

## Inside an encoder–decoder Transformer

The [PyTorch model](wittcommon/transformer.py) has one pre-normalized encoder layer and one pre-normalized decoder layer, four heads, learned token and position embeddings, residual connections, GELU feed-forward networks twice the model width, and an output classifier. Encoder self-attention, causally masked decoder self-attention and cross-attention each contain four bias-free square projections. The twelve matrices share the same canonical ordering. Head number is the innermost feature index for queries, keys and values. The dense implementation packs contiguous heads once and fuses QKV or KV projections. Both paths use PyTorch scaled dot-product attention.

For the structured run we train the small blocks and one shared rotation obtained by QR of a trainable square parameter. If $b$ is divisible by the head count, the transformation mixes coordinates within each head separately. Query and key dot products are invariant since both rotate by the same orthogonal matrix. A weighted sum of values commutes with that rotation. The attention calculation therefore stays in the transformed coordinates from QKV through output projection, even with causal masks. The output returns to the physical basis for the residual stream. Layer normalization and GELU stay in their original coordinates. K and V can be cached in the transformed basis. Caching alone uses the same number of channels as in the dense model. The quadratic dependence of attention scores on sequence length remains.

**Discovery test.** We export conventional packed dense weights with no saved rotation or group count. The compressor restores the known head convention, passes the twelve matrices together to the local fitter and rebuilds a model using the recovered blocks. It receives the architecture and head count. It never sees the trained rotation. The exported dense model and its recovered version implement the same function up to rounding. Independently training a model with unrestricted projections is a separate control.

### Training and held-out evaluation

Reverse eight symbols from a 16-symbol alphabet, then shift each output by five cyclically. Token zero starts the decoder. Teacher forcing uses only the shifted target prefix. Evaluation generates all eight tokens greedily from the source and start token. Each run uses 512 distinct held-out strings excluded from its training inputs. No padding, dropout, external data or pretrained weights are involved.

The [training script](examples/train.py) uses AdamW, weight decay 0.01, global gradient clipping at 1 and learning rate $0.003\sqrt{64/d}$. At width 64 each pair shares the same data and seed (35, 58, 81), with 300 steps of 32 strings and four structured groups. Both variants produced 512/512 correct held-out strings on each seed at the final step. After 50 steps the dense model was already perfect, while the structured models produced 511, 500 and 508 correct. Median training step totals over 300 updates were 0.719 seconds dense and 1.053 seconds structured. Evaluation and setup were excluded. The smaller model saved parameters but trained more slowly. [Paired logs](trained.txt)

All three unrestricted dense models failed the fast fit and the general orthogonal search at tolerance $10^{-5}$. Only the structured runs produced compressible exports. The width-1,024 trial trained **only** the structured architecture with 16 groups, seed 35, 100 steps of 16 strings. It reached 512/512. Shifting sources by one example before generation reduced the result to 0/512 for every final model checked. [Wide log](wide.txt)

Across the four structured exports the largest per-matrix relative fit error was $5.26\times10^{-7}$. The largest absolute logit discrepancy between a dense export and recovery on the held-out teacher-forced inputs was $1.05\times10^{-5}$. Free-running generation changed zero tokens. Both saved sizes also reproduced all 512 answers with caching and the dense and recovered weights separately. Perfect accuracy on a short positioning task gives no evidence of natural-language quality, longer-context generalization or compressibility of unrelated pretrained checkpoints.

### Does learning the rotation help accuracy?

The [matched ablation](examples/ablation.py) repeats all three width-64 runs with the same initial blocks, embeddings, other weights and data per seed. Only the rotation changes. At step 50 the identity, frozen random and trained rotations respectively solved 1,518, 1,511 and 1,519 of the 1,536 held-out strings across the three runs. **All three choices solved every string by step 100.** This task provided no clear accuracy advantage for learning the rotation. The speed and storage gains arise from using the block structure once found. The value of joint discovery is that it can recover that structure even when dense export hides the coordinates. [Ablation log](ablation.txt)

### Trained Transformer inference

These measurements compare the **same weights** in the standard dense export and the automatically recovered representation. Both models encode the source once per request. Cached generation reuses projected source K/V and appends decoder K/V at each step. Each timing covers a whole batch. Forward evaluates all eight supplied decoder positions at once. Generation includes all eight autoregressive steps.

| Width | Batch | Operation | Dense PyTorch ms | Recovered ms | Dense / recovered |
|---:|---:|---|---:|---:|---:|
| 64 | 1 | Forward | 0.196 | 0.294 | 0.67× |
| 64 | 1 | Cached generation | 0.826 | 1.228 | 0.67× |
| 1,024 | 1 | Forward | 6.214 | 3.178 | 1.96× |
| 1,024 | 1 | Full-prefix generation | 31.482 | 13.667 | 2.30× |
| 1,024 | 1 | Cached generation | 15.100 | 6.815 | 2.22× |
| 1,024 | 8 | Cached generation | 27.601 | 13.041 | 2.12× |
| 1,024 | 32 | Forward | 13.289 | 12.055 | 1.10× |

Dense-to-compact discovery, verification and model repacking took 1.90 ms at width 64 and 78.46 ms at width 1,024. At batch one this gives an estimated break-even at ten cached eight-symbol requests on the wider model. The first such request including conversion costs about 85.28 ms. The saved compact checkpoint allows reuse without rediscovery. Counts below are stored float32 values, including the fixed recovered rotation. They exclude optimizer state, caches and runtime workspace.

| Width | Dense attention | Compact attention | Dense whole model | Compact whole model |
|---:|---:|---:|---:|---:|
| 64 | 49,152 | 12,304 | 86,417 | 49,569 |
| 1,024 | 12,582,912 | 786,688 | 21,043,217 | 9,246,993 |

The wide model saves **56.1%** of stored values. Dense feed-forward layers account for much of the remaining cost. [Raw timings](inference.txt) · [Inference and serialization script](examples/inference.py)

## Replay

Start from this directory with the [installation](README.md#install) complete. The experiments used Apple arm64 CPU, Python 3.12.13, NumPy 2.5.4, SciPy 1.18.0 and PyTorch 2.14.1. NumPy/SciPy ran with the four thread environment variables in the logs unset. PyTorch used float32 CPU and one intra-op thread. The inference timer warms each path, alternates order, and takes the median of nine batches targeting 5 ms each up to 100 repetitions. Conversion uses three batches. Measurements include outputs and exclude checkpoint I/O and accuracy checks. These local results depend on hardware, tensor shapes and kernels. No GPU, production inference engine or optimized compiler was tested.

~~~sh
export PYTHONPATH=.
python3 -B -m unittest discover -s tests -v
python3 -B examples/orthogonal.py
python3 -B examples/benchmark.py
python3 -B examples/cycles.py
mkdir -p dist
python3 -B examples/train.py --wide --steps 100 --seeds 35 --save dist
python3 -B examples/train.py --save dist
python3 -B examples/inference.py
python3 -B examples/ablation.py
python3 -B examples/checks.py
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
~~~

Cycle tests and benchmarks need wittbasis 0.1.0. The timing and full audit scripts need SciPy. Training, inference and the full audit need PyTorch. The core suite can run with NumPy alone and skips the optional backend tests. Training saves the exported dense weights, then the inference script saves and reloads compact checkpoints. Keep assertions enabled. The full runs passed 19 tests and the chapter quick replay. The [audit script](examples/checks.py) feeds identical queries and vectors back to both NumPy and the learned operators.

## Provenance and open questions

Base `4139cae1322ade352f797564576cad01268fa247` on fetched main, assignment `codex/vela-common-basis`. This companion package works independently of earlier branches. The optional cycle adapter uses the versioned wheel from `codex/vela-basis` at `ed9f5edc`. No source changes were made in that checkout. These are finite experiments and research arguments. No Lean files or theorems were changed.

The main open question is whether less constrained models can be trained or fine-tuned to share useful coordinates on a harder task. A useful next control would compare equal-quality, equal-budget models with and without the common rotation, varying sequence length independently of width. The present experiments only compare a short task and the cost of implementing the same function in two layouts.
