# How much of a change of basis can trained maps share?

[Library](wittlearn/invariant.py) · [Matrix controls](examples/invariant_bench.py) · [Nanochat experiment](examples/invariant_lm.py) · [Five tests](tests/test_invariant.py) · [Replay](examples/invariant_report.py)

**Two meanings of sharing lead to quite different results.** A single orthogonal change of basis shared by the input and output of every operator can support cheap products inside small blocks. Real nanochat projections did poorly under that constraint. For simultaneous queries, keys and values we can relax it. Each layer can share only the input projection, allowing the three outputs to point anywhere. That second option keeps more of the learned function and can train directly in its factored form.

## Using the library

~~~python
import torch
from wittlearn.invariant import fit_invariants, fit_shared_inputs

torch.manual_seed(35)
q = torch.linalg.qr(torch.randn(32,32,dtype=torch.float64))[0]
w = torch.stack([q@torch.block_diag(*blocks)@q.T
                 for blocks in torch.randn(8,2,16,16,dtype=torch.float64)])
family,errors = fit_invariants(w,2,filter_steps=192)
product = family.chain([1,3,0])
x = torch.randn(12,32,dtype=w.dtype)
torch.testing.assert_close(product(x,0),x@(w[1]@w[3]@w[0]).T,atol=1e-5,rtol=1e-5)

bank = fit_shared_inputs(w[:3],8,inputs=x)
y = bank(x)                        # [12,3,32]
torch.testing.assert_close(y[:,1],bank(x,1))
print(bank.nbytes, family.nbytes, max(errors))
~~~

Functions accept real float32 or float64 CPU weights in shape [maps, output, input]. They fit in float64. When a model receives rows X it computes X Aᵀ. Calling a family without an index inserts the map axis immediately before the last output dimension. The invariant fit requires square maps. Its result keeps fixed buffers, and the factorized input bank uses trainable parameters. `dense()` materializes all fitted weights. Use `state_dict()` and the constructors to retain the basis and blocks or the two sets of factors. One-sided input sharing by itself gives no product closure.

## Discovering an approximate reducing basis

Write Aᵢ for the input maps. We seek a real orthogonal Q making each Bᵢ = Qᵀ Aᵢ Q approximately block diagonal, given the number g of equal-sized groups. In exact arithmetic each group projector would commute with every Aᵢ. Start with a symmetric Gaussian matrix X, remove the identity direction and reduce the sum of squared commutator norms ‖AᵢX − XAᵢ‖². With C = Σ(Aᵢᵀ Aᵢ + Aᵢ Aᵢᵀ), the normal operator restricted to symmetric matrices is

> L(X) = sym(C X) − Σ(Aᵢᵀ X Aᵢ + Aᵢ X Aᵢᵀ), where sym(T) = (T + Tᵀ)/2.

Indeed the associated quadratic form is the summed squared commutator norm. Bounding a squared difference by twice the sum of the two squares bounds the operator norm by 2‖C‖₂. Each filter step replaces X by X − L(X)/(2‖C‖₂), subtracts the trace component and normalizes the result. The trace-free part of a symmetric input stays orthogonal to the identity in exact arithmetic. This power iteration favors the smallest commutator energies. An exact family with a spectral gap and distinct limiting scalar labels can separate its common blocks by sorting the eigenvalues of X. Near-degeneracies, poor separation, additional symmetries and unequal block sizes can all defeat this rule.

The filter supplies Q. For Dᵢ the block diagonal of Bᵢ, the tangent gradient for one half of the retained squared energy is the skew part of Σ(Bᵢᵀ Dᵢ − Dᵢ Bᵢᵀ). We improve it with orthogonal Cayley steps and backtracking. Each accepted step increases retained energy. This is a local method with no guarantee of finding a global optimum. The fit reports each matrix’s measured relative Frobenius error after storage rounding and rejects a maximum over 10⁻⁵ by default. For diagnostics the benchmark uses `max_error=None`. Products require independent checks because small errors may compound.

The implementation takes dense inputs, avoiding the much larger n² by n² commutator matrix. For m maps of width n, a filter iteration costs O(m n³), and temporary matrix storage is O(m n²). The stored basis costs n² scalars plus m n²/g block coefficients. A single compiled product still needs that full basis unless it is already shared. The earlier million-coordinate path uses sparse nested transforms. This dense fitting method targets much smaller maps.

### Matrix experiment

Each family has 12 matrices of width 192. We specified four equal groups and used 160 filter steps and at most 56 refinement iterations. The synthetic inputs contain nonsymmetric Gaussian 48-wide blocks, scaled by 1/√48, in one hidden random orthogonal basis. We add independent entry noise with standard deviation ε/√192. The random control uses the noise alone. The learned family contains all twelve query, key and value weight matrices of four-block nanochat after 900 updates. This deliberately tests an unusually strong tying assumption across layers and roles.

The new fit stores 147,456 float32 scalars including Q, exactly one third of the original 442,368. Twelve independent truncated SVDs of rank 32 take the same storage, with singular values absorbed in the factors. The previous `wittplan.reduce_family` control receives full-rank SVD exports of the same dense weights in a fixed four-leaf tree, with a 41-direction cap and the approximation gate turned off. This gives the older approach a comparable state budget. The block labels are hidden. A failed tree fit here describes this particular partition and cap.

The following values are medians across seeds. The first five columns give the relative Frobenius norm of the total weight error. Identity uses the first four diagonal blocks in the supplied coordinates. Filter uses the commutator search before refining. The last column compares the fitted product A₀⋯A₇ against eight original float64 applications on 64 independent Gaussian rows. The product of learned matrices is a linear diagnostic. It is **not** an attention forward pass.

| Family or ε | Identity | Filter | Refined | SVD | Previous tree | Refined product |
|---|---:|---:|---:|---:|---:|---:|
| 0.0 | 86.64% | 2.8e-05% | 2.8e-05% | 72.67% | 82.30% | 5.2e-05% |
| 0.001 | 86.64% | 0.08% | 0.08% | 72.67% | 82.29% | 0.24% |
| 0.03 | 86.64% | 2.54% | 2.54% | 72.67% | 82.28% | 7.34% |
| 0.1 | 86.64% | 8.55% | 8.44% | 72.68% | 82.30% | 24.29% |
| 0.25 | 86.65% | 20.89% | 20.56% | 72.69% | 82.32% | 55.87% |
| random | 86.66% | 81.07% | 74.20% | 72.80% | 82.26% | 99.92% |
| learned | 86.62% | 80.66% | 72.54% | 61.88% | 76.51% | 100.11% |

The previous tree used 146,432 scalar equivalents, including 64-bit order indices counted as two float32 values each. The planted case reached below 2.83 × 10⁻⁷ total relative error in all three fits. At ε = 0.03 the change of basis still captured the structure, but even 2.54% matrix error led to 7.34% error in the eight-map sequence. On the learned family the 72.54% fit error and 100.11% product error rule out this approximation for practical use. Independent SVD also left considerable error. A different search, different blocks or a weaker objective could do better.

For the planted case, fitting took a median 1.77 s. Evaluating the full eight-step sequence on 64 rows took 0.272 ms with direct PyTorch multiplications, 0.135 ms with the compiled block product, and **0.034 ms** with a precomputed dense product, excluding build costs. At width 192 a full dense result is cheap, and a single dense multiply beats two changes of basis.

## A weaker structure for actual query, key and value matrices

Because Q, K and V see the same input within a layer, place their three weights into one vertical stack W and seek W ≈ U V of rank r. For calibration rows X, the weighted objective is

> ‖(W − UV) Xᵀ‖²_F / rows(X) + λ ‖W − UV‖²_F.

The ridge λ is 10⁻⁶ times the mean square of X. If LLᵀ = XᵀX / rows(X) + λ I, this objective is the squared error of approximating W L. Take its leading r singular components and solve a triangular system on the right to undo L. This gives the global optimum of this linear reconstruction objective at a fixed rank in exact arithmetic. The test suite checks the optimum independently using the singular values of an augmented design. Without calibration the method uses the ordinary SVD of W. Equalizing corresponding column and row norms preserves the fitted map and prepares it for a fresh optimizer. The optimization objective does not include attention, the downstream loss or other nonlinear layers.

### Controlled nanochat comparison

We started at the same three dense step-900 checkpoints from the preceding four-block, four-head, width-192 [upstream nanochat model](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py). Only the 12 Q/K/V weights change, leaving both the attention outputs and the MLP projections dense. All rows except the previous allocator and the dense reference store 147,456 Q/K/V scalars. This is a **two-thirds reduction on Q/K/V**, or **16.2% of the entire network**. A common rank-48 input projection and three rank-48 outputs per block cost precisely as much as three independent rank-32 projections. The invariant control stores all its subspace tensors as buffers. Use `qkv_elements` in the records for this comparison, since trainable parameter counts omit buffers.

Calibrated fits used 256 training windows of 63 tokens each (seed + 4,000), followed by 32 separate training windows for measuring activation errors. The previous allocator fits independent affine maps with its regularized energy objective, allocating ranks in steps of eight under the same cap, followed by norm balancing. For the three selected continuation arms, we reset AdamW and replay the same 300 continuation updates as the conventional dense model. Warmup, cosine schedule, weight decay, training batch size, gradient clipping and sampling are identical. The [replay](examples/invariant_report.py) checks the stream hashes against the earlier dense run. All evaluations use the same 90/5/5 Tiny Shakespeare split with 55,712 predicted characters per evaluation split. Calibration and training use only the training split. These exploratory seeds do not establish statistical equivalence or generalization to a larger language model.

| Q/K/V treatment | Scalars | Activation error | Logit error | Immediate test PPL | Final valid | Final test |
|---|---:|---:|---:|---:|---:|---:|
| Conventional nanochat | 442,368 | 0 | 0 | 6.6064 | 5.8315 | 6.3407 |
| One four-block basis | 147,456 | 51.78% | 28.53% | 8.4392 | — | — |
| Independent SVD | 147,456 | 23.91% | 9.62% | 6.7239 | — | — |
| Shared input SVD | 147,456 | 16.39% | 5.42% | 6.6551 | — | — |
| Previous energy allocator | 146,688 | 9.36% | 4.15% | 6.6414 | 5.8584 | 6.3598 |
| Independent, activation-weighted | 147,456 | 9.18% | 4.23% | 6.6380 | 5.8632 | 6.3575 |
| Shared input, activation-weighted | 147,456 | **5.15%** | **2.23%** | **6.6287** | **5.8496** | **6.3568** |

Each entry is a mean over seeds 35, 58 and 81. Activation error averages the twelve per-map relative output norms, on the same dense-teacher inputs. Logit error compares each complete modified model with the teacher. Immediate scores precede continuation. Dashes denote arms with no subsequent training. The conventional final scores come from the [previous recorded dense continuations](results/invariant-history.json).

Sharing a rank-48 input basis reduced the activation discrepancy by **44%** relative to three separately calibrated rank-32 inputs. The improvement in the initial transfer did not translate into a clear advantage after 300 updates. The shared method had lower test perplexity than the independent fit on just one of three seeds after continuation. Its mean was 0.25% above conventional dense. The teacher-compressed students had 1,524,610 parameters, or 1,523,842 with the previous budget allocator. This control uses considerably more total state than the earlier all-projection half-budget experiment because every MLP matrix and attention output stays dense.

### Speed checks

Both the original upstream Q/K/V calls and an efficient dense control with the three weights prepacked vertically are relevant. For one layer the new bank accepts a single input and returns all three outputs, so the common input multiply runs once. We timed the fitted step-900 models before any continuation. Bank times aggregate all four layers and three seeds. Full-model times use one complete 63-character forward per prompt and take the median over seeds. Every timing is a median of eleven rotating rounds following one warmup. The training script’s incidental timings are **excluded** from this table.

| Workload | Batch | Dense ms | Prepacked dense ms | Independent calibrated ms | Shared calibrated ms | Previous allocator ms |
|---|---:|---:|---:|---:|---:|---:|
| One Q/K/V bank | 1 | 0.080 | 0.058 | 0.063 | 0.043 | — |
| One Q/K/V bank | 16 | 0.915 | 0.723 | 0.651 | 0.380 | — |
| Complete model | 1 | 3.565 | — | 3.244 | 3.643 | 3.274 |
| Complete model | 16 | 27.344 | — | 26.196 | 26.506 | 26.716 |

The isolated common-input bank ran about 1.9× faster than prepacked dense at batch 16. The full upstream model still calls the three projections separately. Our adapter shares parameters while repeating the small input multiply at each site, so it cannot realize the entire gain. A complete model with a fused Q/K/V call is an open experiment. The full-model differences are small enough to be sensitive to other jobs on this host. Compare paths within these runs only. [Raw control and timing data](results/) include each seed, setup time and the large synthetic product errors.

## Reproduction

Assignment base `7c91cbed57000bd261484ec819092edbd95a63ec`. The original step-900 checkpoints and dense records come from `codex/vela-tree-planner` at `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d`. With the earlier wheels installed, the matching upstream package under `dist/upstream`, the verified corpus in `dist/shakespeare.txt`, and `dist/scale-900-{35,58,81}.pt` available, run these commands from this package directory. The training and benchmark commands overwrite the corresponding JSON records. Keep assertions enabled.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_invariant.py -v
python3 -B -m examples.invariant_lm
python3 -B -m examples.invariant_bench
python3 -B -m examples.invariant_report
~~~

The final command uses only the standard library and the saved records. Running it with `--history` instead refreshes the previous dense data from the named sibling worktree. Python 3.12.13, PyTorch 2.14.1, Apple M1 Pro, float32 inference, one CPU thread. Other experiments shared the host. Exact timings and approximate optimizer trajectories may vary.
