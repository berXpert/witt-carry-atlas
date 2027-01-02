# Packed integer inference on the previous nanochat checkpoints

**Use 8-bit weights and an 8-bit bottleneck for cached CPU decoding on this model.** Across the six existing deployments, packing the factors reduced coefficient storage by 54.1% relative to the compact FP32 model and 73.5% relative to conventional FP32 nanochat. The six paired shifts in test perplexity from compact FP32 ranged from −0.0044 to +0.0320. The mean shift was +0.0154. This experiment measures inference on existing trained weights. It does not test whether these quantized factors can train, or whether compression preserves a future learning trajectory.

## Quality and storage

Arithmetic means over seeds 35, 58, 81, 104, 127 and 150. Lower perplexity and bits per byte are better. W denotes both factor weights, H denotes the hidden values between them. Each native variant also quantizes the layer input to 8 bits. MB are decimal and count model coefficients, including packed padding, scales and biases. File headers, scratch space, caches and other runtime memory are excluded.

| Execution | Projection MB | Model MB | Validation PPL | Test PPL | Test bits/byte |
|---|---:|---:|---:|---:|---:|
| Conventional nanochat FP32 | 42.467 | 50.333 | 97.995 | 100.545 | 2.97016 |
| Previous compact FP32 | 21.214 | 29.080 | 97.353 | 100.241 | 2.96837 |
| Previous simulated H4 | 21.214 | 29.080 | 98.197 | 101.191 | 2.97446 |
| Native W8 H8 | 5.468 | 13.333 | 97.364 | 100.256 | 2.96847 |
| Native W8 H4 | 5.468 | 13.333 | 98.182 | 101.158 | 2.97425 |
| Native mixed W4/W8 H8 | 4.144 | 12.009 | 99.526 | 102.653 | 2.98361 |
| Native W4 H8 | 2.827 | 10.692 | 101.523 | 104.942 | 2.99740 |
| Native W4 H4 | 2.827 | 10.692 | 102.895 | 106.581 | 3.00731 |

The storage budget selected 29, 25, 21, 28, 26 and 27 of the 36 projections for 8-bit weights, respectively. Mixed precision recovered 2.29 points of test perplexity compared with W4 H8. It cost 2.40 points compared with W8 H8 for a further saving of 1.32 MB. The mixed test scores were between the two uniform scores on every seed. Local error allocation should be compared with random byte-matched choices before claiming a benefit from discovery itself. Median one-time conversion was 30.0 ms for W8 H8 and 187.5 ms including mixed calibration, excluding compilation.

## Measured CPU latency

Median of three seed medians in milliseconds. The last column covers the whole batch. These measurements use the same nanochat model code and CPU on all paths.

| Execution | Cached token | 127-token prompt | Four 127-token prompts |
|---|---:|---:|---:|
| Conventional nanochat FP32 | 3.762 | 20.166 | 56.011 |
| Previous compact FP32 | 2.589 | 12.022 | 37.594 |
| Native W8 H8 | 1.796 | 12.094 | 41.153 |
| Native W8 H4 | 1.784 | 13.171 | 45.526 |
| Native mixed W4/W8 H8 | 1.773 | 12.828 | 44.030 |
| Native W4 H8 | 1.692 | 12.887 | 44.912 |
| Native W4 H4 | 1.703 | 13.623 | 49.010 |

W8 H8 delivered **2.09× the cached token throughput of conventional FP32 nanochat and 1.44× that of the prior compact FP32 deployment** using ratios of median latencies. The corresponding per-seed W8 H8 times were 1.796, 1.781 and 1.878 ms, below both controls in each case. The advantage over the compact model disappeared for a full prompt. On four prompts W8 H8 took 9.5% longer than compact FP32. Even for one token, some individual operators lost. For example on seed 35, 384→384→384 attention Q took 43.45 µs vs 19.76 µs dense, whereas 384→384→1536 MLP expansion took 26.95 µs vs 57.16 µs dense. Kernel dispatch, activation rounding and nibble unpacking can outweigh the storage advantage. The machine was shared. Small timing differences between native variants need independent repetitions before choosing a winner on speed.

**Cached and full logits can differ.** Over the three 96-token comparisons, cached W8 H8 changed the highest-scoring token once compared with its own full forward. Every other variant changed it zero times. The maximum relative logit norm discrepancy over the three seeds was 0.204% for W8 H8, 1.40% for W8 H4 and below 0.00004% for either FP32 control. Small floating-point differences in surrounding attention and residual computations can move a row across a quantization threshold. The quality table uses full forward passes. These cache checks use forced inputs and give no guarantee about identical generated sequences.

## Using the CPU backend

The [wrapper](wittstep/native.py) compiles `wittstep/native.cpp` into a private temporary directory on the first native call in each process. Call `backend()` before timing. The optional backend requires a C++17 compiler on macOS or Linux. The measured Apple arm64 build uses NEON signed dot products. Other supported CPU builds fall back to the scalar reference when the compiler does not define the ARM dot product feature. No binary is downloaded. The library imports without invoking the compiler.

~~~python
import torch
from wittstep.native import backend, native_model, mixed_native_model

# compact is an existing CPU FP32 model with factorized IOProjection layers.
print(backend())
uniform = native_model(compact.eval(), weight_bits=8, hidden_bits=8)
mixed, plan = mixed_native_model(compact, lambda m: m(training_inputs))
with torch.inference_mode():
    logits = mixed(prompt)
print(plan["packed_bytes"], plan["choices"])
~~~

Both functions return independent inference copies. Every eligible unsliced two-factor `IOProjection` becomes a `NativeProjection`. The direct wrapper supports one part, arbitrary leading input dimensions, and widths 1–131,056. Use ordinary finite CPU float32 tensors. Keep the caller and result in eval mode. At deployment the scales are fixed. The original modules can still train separately. There is no backward implementation. A native model stores weights and scales as buffers. If saving a state dictionary, persist configuration and mixed precision choices too, then re-create matching modules before loading.

### What actually runs

For each factor, round each output row to the nearest signed code after dividing by its largest magnitude over 127 or 7. Zero rows use a positive floor at the smallest normal float. Store one float32 scale per row and the original float32 intercept. Tile each matrix into groups of eight output channels, pad the dot length to a multiple of 16, and lay out consecutive groups of four coefficients per output. In four-bit weight mode, pair outputs 0 and 4 through 3 and 7 within each tile. The code assignment uses the signed range −7 to 7 and reserves −8. Input rows are dynamically rounded with a peak-derived reciprocal step to signed 8-bit values. Each accumulator is signed int32. Multiply results by the input scale, then the output row's weight scale, and add the final intercept only after the second factor.

The first projection produces a floating-point temporary for a panel of up to 48 rows. It is requantized row-wise to signed 8-bit or packed 4-bit values before the second projection. Four-bit activation rows store two adjacent channel codes per byte. The kernel sign-extends nibbles in registers as needed and applies integer dot products. The 6-row tile reuses weights across rows. The 1-row kernel uses four independent partial sums. Python makes the input contiguous and allocates the output. A single binding call handles both factors and dynamic activation conversion. The bound on widths prevents overflow of the int32 dot even for full signed int8 storage. The implementation never expands a full factor matrix to FP32 during inference.

This quantizes Q, K, V, attention output and both MLP projections of all six blocks. Token, value and output embeddings, the language-model head, residual weights, attention itself and the KV cache remain at their original precision. The earlier `wittpath` experiment rounded the intermediate activation alone. It retained FP32 matrix products. Here both factor products execute natively at low precision. Training and evaluation still produce floating-point logits.

### How mixed precision is chosen

[Calibration](examples/native_mixed.py) draws one four-window training batch using seed + 61,000. For each layer, take 64 evenly spaced input rows from the floating-point run. Try both packed weight widths with 8-bit activations and compute squared output discrepancy divided by squared FP32 output norm, floored at 10⁻³⁰. A layer keeps the same width for both its factors. Feed all 36 error tables, the exact storage per bit and the fixed scale/bias bytes to the previous library's `allocate_blocks` solver as a single budget group. The ceiling is halfway between the two uniform packed byte counts. Calibration uses no test labels. The summed local proxy ignores interactions between layers, and the optimizer of this discrete proxy need not minimize network loss. A caller can also provide an explicit `budget` in bytes.

### Protocol and checks

* Reused the prior `deploy` snapshots at `aa396c731b9ae3a7704b0b1c98fc0150144cd70d`, including the half-share rank floor and final scale calibration. The [source records](results/native-source-35.json) identify checkpoints, tokenizer, corpus, upstream commit and dense, compact and simulated baselines. Seed 35 was rerun in FP32 and matched both prior held-out scores exactly. Every native precision uses the same serialized input for each seed.
* [Loss measurement](examples/native_eval.py) covers validation and test with nonoverlapping target windows. Each sequence has 127 inputs, scoring the final 64 predictions. Validation contains 24,448 targets, test 24,832. Per-seed perplexity is exp(total nats / scored tokens). Test bits per byte use 55,600 source bytes. The JSON also records relative logit displacement and KL divergence from the FP32 checkpoint on the first eight test windows as diagnostics only.
* [Timing](examples/native_speed.py) uses seeds 35, 58 and 81. Each round rotates model order. Inputs and weights are already in memory. Compilation, packing, calibration, sampling and tokenization are excluded. The timed path includes Python dispatch, dynamic activation conversion, allocation and all other GPT operations through logits. Each model fills a private KV cache with 31 tokens and receives the same next 96 forced tokens, one at a time. Cache updates and positional lookup are included. Prompt timings use direct full forward passes on 127 tokens, batch sizes one and four. Three warmups precede 14 single-prompt rounds and seven four-prompt rounds. Standalone layer tests use the largest rank found in each of three projection classes, 21 samples of ten calls for one row and two calls for 127 rows. Times are measured on a shared Apple M1 Pro host using one PyTorch thread, Accelerate and OpenBLAS thread limits of one, float32 nanochat and Apple clang 21.0.0 with C++17, `-O3 -mcpu=native -ffp-contract=off`.
* [Native tests](tests/test_native.py) compare both the ARM and scalar implementations with independent unblocked arithmetic. Integer coefficient products and sums use float64 in the reference, with exact values under the tested limits. Tests include all four precision combinations, odd shapes, noncontiguous inputs, all-zero rows, 48-row panel boundaries, single-row decode, inference serialization, invalid inputs, and the mixed solver against exhaustive enumeration.

## Reproduction

The score and speed audit uses standard Python. Add `--resolve` in the installed environment to re-solve all six mixed allocation problems.

~~~sh
python3 -B -m examples.native_report
python3 -B -m examples.native_report --resolve
python3 -B -m unittest discover -s tests -p test_native.py -v
~~~

For full remeasurement provide the pinned nanochat module and corpus, tokenizers, and the prior local checkpoint directories. Numeric checks assume the archived CPU and compiler environment. The audit checks for the measured arm64 dot product backend. The portable scalar implementation serves as a correctness reference. These commands overwrite corresponding JSON records.

~~~sh
prev=../../../../witt-vela-trajectory/research/chapter20/trajectory
dense=../../../../witt-vela-moving-basis/research/chapter20/moving-basis
export NANOCHAT_DTYPE=float32 PYTHONPATH=.:dist/upstream TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m examples.native_eval --source "$prev"
python3 -B -m examples.native_mixed --source "$prev"
python3 -B -m examples.native_speed --source "$prev" --dense "$dense"
python3 -B -m examples.native_report --resolve
~~~

The dense comparison uses the pinned `large-dense` checkpoints at `821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea`. The previous `examples.deploy` and `examples.large` commands regenerate compact and dense inputs in their respective worktrees. The `--seeds 35` option on all three native runners and the audit selects a short reproduction.
