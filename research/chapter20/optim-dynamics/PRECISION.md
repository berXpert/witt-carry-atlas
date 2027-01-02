# Learning with integer dot products and FP32 AdamW

**The previous four-bit deployment result depended strongly on how we scaled the factors.** The same trained compact nanochat reached 104.942 mean test perplexity after the earlier activation calibration and 100.752 with direct four-bit packing. Both use 10.69 MB of coefficients. Simply removing that calibration recovered 4.19 points without another update. On all six seeds direct packing beat the earlier calibrated result. This observation motivated the weight analysis below.

## How much quality survives?

Each row covers the same six Tiny Shakespeare seeds. W4 or W8 specifies the weight precision of both factors. The 36 integer projection pairs use 8-bit input and bottleneck activations. The compact training runs keep their master weights and AdamW in FP32. Master PPL scores those floating-point weights. Deployment PPL scores the indicated execution path. Lower is better.

| Continuation and deployment | MB | Master test PPL | Deployment valid PPL | Deployment test PPL | Test bits/byte |
|---|---:|---:|---:|---:|---:|
| Conventional dense nanochat | 50.33 | 100.545 | 97.995 | 100.545 | 2.97016 |
| Previous compact FP32 | 29.08 | 100.241 | 97.353 | 100.241 | 2.96837 |
| Previous compact + calibrated W8 | 13.33 | 100.241 | 97.364 | 100.256 | 2.96847 |
| Previous compact + direct W8 | 13.33 | 100.241 | 97.376 | 100.259 | 2.96849 |
| All 240 updates with W8 | 13.33 | 100.865 | 97.972 | 100.875 | 2.97252 |
| Previous compact + calibrated W4 | 10.69 | 100.241 | 101.523 | 104.942 | 2.99740 |
| Previous compact + direct W4 | 10.69 | 100.241 | 97.802 | 100.752 | 2.97162 |
| All 240 updates with W4 | 10.69 | 101.612 | 97.706 | 101.453 | 2.97599 |
| Last 60 updates with W4 | 10.69 | 100.240 | 97.386 | 100.274 | 2.96863 |

**The practical candidate is the late switch to W4** when deployment size matters and retraining is available. It used 63.2% less coefficient storage than compact FP32. Test perplexity averaged 0.034 above that control, although five of six seeds got worse. Relative to packing the same FP32 control directly to W4, the late switch improved five of six seeds, with mean change −0.478. The paired differences were −0.593, −0.292, −1.479, +0.038, −0.455 and −0.088. Using W4 throughout cost 0.701 points compared with direct W4, and W8 throughout cost 0.616 versus direct W8. For a ready-made FP32 checkpoint, start with direct packing. For training speed the compact FP32 program remains preferable.

## Did the learning trajectory survive?

Each schedule changed the training loss on the first integer update and changed the final parameter digest on every seed. The late switch matched the first 180 continuation losses. To compare the last 60 updates fairly, compute the root mean square difference between paired training losses over those 60 updates. Also compare the two parameter displacements from the same initial checkpoint. The endpoint gap is the distance between final parameter vectors divided by the length of the full FP32 displacement. Cosine compares the directions of the two displacements. All three statistics are means of six per-seed values.

| Integer updates | Last 60 loss RMSE | Relative endpoint gap | Cosine |
|---|---:|---:|---:|
| W8 throughout | 0.02810 | 86.24% | 0.6197 |
| W4 throughout | 0.03504 | 95.28% | 0.5432 |
| W4 on the last 60 | 0.00560 | 5.45% | 0.9984 |

The delayed schedule reduced the endpoint gap on every seed. It also spent fewer steps in low precision, and those steps had the lowest learning rates. These measurements cannot isolate how much each factor contributed. Matching average test quality does not establish equivalent learning.

The first audit used separate vector norm and dot kernels. Subtracting nearly equal terms in the distance identity amplified their reduction differences on two late runs. Recomputing the quadratic forms from saved parameters with consistent FP64 elementwise products and sums passed the original relative tolerance of 10⁻⁹. Training and scores were unchanged.

## Why four-bit weight packing depends on the basis

The earlier calibration targeted four-bit **activations** with FP32 weights. This study instead uses four-bit **weights** and eight-bit activations. For each pair, the earlier calibration divided each row of D by a power of two and multiplied the corresponding column of U by the same factor. These factors cancel in exact arithmetic. The operation can leave the largest entries in a row of U much larger relative to their neighbors. A single scale for that row then gives coarser resolution to the smaller entries. The [checkpoint comparison](examples/precision_error.py) verifies both transformations and unchanged biases, with 5,156 of 29,152 hidden channels rescaled.

The [weight diagnostic](wittdyn/precision_error.py) computes the exact Frobenius error of the idealized weight-only product in FP64 arithmetic, up to floating-point error, using rank-sized products. For two factors and their rounded versions V, E, expand the error as

~~~text
UD − VE = (U − V)D + V(D − E)
⟨AB, CD⟩_F = ⟨AᵀC, BDᵀ⟩_F
~~~

This gives the norm of the operator and of the change without constructing either full operator. Example use is `norm, error = packed_weight_error(layer, weight_bits=4)`. For each checkpoint, sum squared errors over its 36 pairs and divide by the sum of squared unrounded norms, then take the square root. This relative error averaged **22.30% direct and 45.29% calibrated**. It increased on 196 of 216 pairs, decreased on 8 and stayed equal on 12. The calculation excludes activation rounding and int32-to-FP32 conversion. It is a diagnostic prompted by the observed deployment gap. A smaller weight discrepancy alone cannot establish better future learning.

## Update time and arithmetic

| Continuation | First measurement, ms | Reversed order, ms |
|---|---:|---:|
| Conventional dense nanochat | 277.66 | 144.05 |
| Compact FP32 | 206.46 | 114.45 |
| Previous compact FP32 with stable suffix | 198.61 | 114.67 |
| W8 integer forward | 241.01 | 148.22 |
| W4 integer forward | 258.05 | 156.74 |

The host load changed substantially. The second run repeated all five paths with reversed initial order. Compare methods **within each column**. W8 added 16.7% and 29.5% per step relative to compact FP32. W4 added 25.0% and 36.9%. Both were slower than compact FP32 in every paired seed. Against dense FP32, both were faster on the first aggregate measurement and slower on the repeat. For a switch on the last quarter of updates, a weighted average of FP32 and W4 medians projects 6.2% to 9.2% overhead versus compact FP32. That estimate assumes the timed steps are representative.

For the 36 pairs and the output head, an ordinary compact update uses 8.650 billion FP32 multiply-accumulates on average. Here 2.684 billion move to integer products. Recomputing the intermediate adds 1.115 billion FP32 multiply-accumulates, leaving 7.081 billion FP32 plus the integer work. The count excludes attention mixing, optimizer steps, gates, nonlinearities, bias, quantization and memory traffic. Dynamic weight packing and recomputation both cost time. A useful next implementation would expose the quantized bottleneck or the original intermediate from the native kernel for a measured comparison of gradient error, speed and memory.

## What changes during training

The [library functions](wittdyn/precision.py) apply to a CPU float32 model with unsliced, two-factor `IOProjection` instances. The integer pass uses the existing `wittstep` C++17 kernel. The first call compiles it. On this Apple M1 Pro the recorded backend was `arm64-dotprod`. On other supported CPUs the compiler can select the scalar reference. No GPU or mixed hardware result is implied.

~~~python
from wittdyn.precision import integer_training
from wittstep.native import backend, native_model

backend()  # Compile once before timing.
model.train()
for inputs, targets in batches:
    optimizer.zero_grad(set_to_none=True)
    with integer_training(model, weight_bits=4, hidden_bits=8):
        loss = criterion(model(inputs), targets)
        loss.backward()
    optimizer.step()

deployed = native_model(model.eval(), weight_bits=4, hidden_bits=8)
~~~

`integer_forward(layer, x, weight_bits=4)` applies the same operation directly to one factor pair. A `select(name, layer)` predicate on the context manager limits conversion to chosen pairs. The scope temporarily overrides the selected forward methods, restores them on exceptions and keeps parameter objects and optimizer state intact. Use an unshared eager model with no concurrent calls. Keep recomputations inside the scope. Code that directly reads the parameters and bypasses the forward methods also bypasses quantization. In particular this experiment uses regular full-context nanochat calls, since the previous suffix implementation can substitute its own final-block linear operations.

For each call `X` enters a pair of affine factors `D, U` with a final intercept. The current FP32 weights are rounded to signed row-scaled 8-bit or packed 4-bit values. Each input row is quantized to 8 bits. The kernel computes integer dots with int32 sums, restores the scale, requantizes the bottleneck to 8 bits, then applies the second integer product, restores its scale and adds the intercept. All 36 projection pairs across six blocks run this way during every integer update. Repacking on every call accounts for all optimizer changes. Attention, gates, embeddings, the output head, gradients and AdamW remain FP32. The deployment coefficient count includes the packed factor buffers, scales, intercepts and remaining FP32 coefficients. The training snapshot stores all FP32 masters.

### Surrogate derivative

Let `G` denote the incoming gradient after the integer forward. Each backward uses the unrounded affine pair's Jacobian at its current master weights and at the input that entered this layer. In row notation,

~~~text
Z = X Dᵀ           R = G U
dX = R D           dD = Rᵀ X
dU = Gᵀ Z          db = sum_rows(G)
~~~

This straight-through approximation does not differentiate through rounding or the scale choices. It recomputes `Z` once in FP32. Thus the update adds floating-point work to the integer forward. No full input-to-output matrix is formed. The local Jacobian agrees with ordinary affine autograd when the incoming gradient and input are held fixed. The network's activations and incoming gradients change in the quantized run. The [unit tests](tests/test_precision.py) separately check integer outputs, local derivatives, parameter identity, FP32 moments, repacking after optimization, exception safety and serialization.

## Controls and cutoffs

* The branch `codex/vela-optim-dynamics` starts at `7c91cbed57000bd261484ec819092edbd95a63ec`. The [control loader](examples/precision_control.py) reads the earlier `codex/vela-compact-path` revision `0d2c21e8ae8c2739e0c85adb855113f8c98002bc`. It verifies initial and final parameter digests against the previous exact replay, the token stream digest and the archived validation and test scores. The earlier exact replay used the suffix optimization and matched the earlier ordinary compact final model. The dense controls come from the same [previous records](results/previous.json). The upstream nanochat commit is `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`.
* [Training](examples/precision_train.py) continues the six compact Tiny Shakespeare checkpoints after 120 dense prefix updates. Seeds 35, 58, 81, 104, 127 and 150 use the same per-seed 1,024-token BPE and half-share rank floor as before. All arms see identical ordered batches within a seed. Each of 240 continuation updates reads four windows of 127 inputs and predicts the last 64 positions in each. AdamW starts fresh at the compact checkpoint with the previous global learning-rate schedule, weight decay 0.01 and gradient norm clipping at 1. The late switch keeps the same optimizer state through the transition. The schedules were fixed in advance.
* Every run saves the master checkpoint, evaluates it, then evaluates the packed copy directly. Validation scores 24,448 targets and testing scores 24,832. Test bits per byte use 55,600 source bytes. There is no test-based selection or tuning. Aggregate perplexity is the arithmetic mean of per-seed perplexities. Model MB are decimal coefficient bytes with padding, scales and biases, excluding temporary buffers, optimizer state and caches.
* [Timing](examples/precision_speed.py) uses one PyTorch thread and BLAS thread limits of one on a shared machine. For each of seeds 35, 58 and 81, five models start from matched checkpoints, take five warm-up updates and run 20 timed updates each in rotating order on pre-drawn paired windows. Timers cover loss, backward, clipping and AdamW as well as forward and repacking. Compilation, data loading and evaluation are excluded. The second run reverses the initial model order and then rotates again. The audit checks that losses and final parameters agree between timing runs. Reported latencies are medians of the three seed medians for each run. These measure individual continuation updates and exclude the shared dense prefix. The raw 240-step traces ran concurrently under varying host load. Use the interleaved timings for speed comparisons.

## Reproduce

The [JSON audit](examples/precision_report.py) uses the Python standard library. It recomputes each held-out score, checks schedule boundaries, matches timing-run losses against the first 25 full-run losses, and cross-checks endpoint distances against inner products.

~~~sh
python3 -B -m examples.precision_report
~~~

For complete runs, use the package environment, pinned CPU nanochat source, tokenizer data, previous `run-full-*.pt` FP32 snapshots, corresponding `deploy-*.pt` checkpoints from `codex/vela-trajectory` at `aa396c731b9ae3a7704b0b1c98fc0150144cd70d`, and the six exact starting checkpoints. Test the native dependency with a C++17 compiler. The commands below overwrite the matching result files. The final distance step needs both the local master checkpoints and the earlier full replay checkpoints. The control, training, factor analysis and distance commands accept `--seeds 35` for a short check. Pass that flag to the speed and audit commands too when checking only seed 35.

~~~sh
export NANOCHAT_DTYPE=float32 PYTHONPATH=.:dist/upstream TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
previous=../../../../witt-vela-compact-path/research/chapter20/compact-path
python3 -B -m unittest discover -s tests -p 'test_precision*.py' -v
python3 -B -m examples.precision_control --source "$previous"
python3 -B -m examples.precision_error --source "$previous" --trajectory ../../../../witt-vela-trajectory/research/chapter20/trajectory
python3 -B -m examples.precision_train
python3 -B -m examples.precision_control --source "$previous" --distance
python3 -B -m examples.precision_speed
python3 -B -m examples.precision_speed --reverse
python3 -B -m examples.precision_report
~~~

The audit targets the measured backend and exact replay environment. Numerical checks on a different CPU, compiler, PyTorch or BLAS may differ. These are finite experiments on one model family and one training stream per seed. No claim is made about larger corpora, additional training, quantized optimizer states or training memory savings.
