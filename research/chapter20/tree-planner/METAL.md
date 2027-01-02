# Fusing fitted nanochat projections on Apple silicon

**The GPU payoff came from combining operations, particularly at larger batches.** On an Apple M1 Pro, specialized prefill ran 1.92× faster than ordinary PyTorch MPS at batch 64, taking the median of paired latency ratios across 22 checkpoints. A single CPU thread was fastest for one prompt on every checkpoint.

[Inference library](wittplan/metal.py) · [Benchmark](examples/metal_compare.py) · [Raw results](results/) · [Training and quality](SCALE.md)

## Full model comparison

Each timing covers a complete 63-character prompt through the final 65-way logits at **every** position. Times in milliseconds are medians of 13 warmed measurements, then medians across seeds 35, 58 and 81. The platform is the same for each column. The two reference columns use standard PyTorch on the identical checkpoint. The two optimized columns run on MPS. Projection budgets apply to the 24 replaced maps. PPL is mean test perplexity across seeds from the separate CPU evaluation in [the scaling study](SCALE.md). Lower is better for both latency and perplexity.

| Four layers, width 192 | Budget | Test PPL | CPU, 64 | MPS, 64 | Metal blocks, 64 | Metal prefill, 64 | Prefill state bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dense | 100% | 6.3407 | 45.239 | 19.967 | 12.968 | 11.059 | 7,283,972 |
| KL | 50% | 6.5574 | 43.961 | 19.993 | 13.366 | 11.246 | 3,741,956 |
| Fisher balanced | 50% | 6.3456 | 43.970 | 20.371 | 13.166 | 11.729 | 3,741,956 |
| Fisher | 25% | 6.5982 | 40.841 | 20.277 | 11.345 | 9.757 | 1,972,484 |
| Fisher balanced | 25% | 6.4485 | 40.674 | 18.353 | 10.649 | 9.475 | 1,972,484 |
| Fisher | 12.5% | 6.6963 | 40.468 | 18.423 | 9.381 | 8.257 | 1,087,748 |
| Fisher balanced | 12.5% | 6.6351 | 39.848 | 17.497 | 9.319 | 7.779 | 1,087,748 |

The half-budget balanced model used 49% less prefill tensor state and stayed close to dense on perplexity. Its 11.729 ms improves on ordinary dense MPS at 19.967 ms, but the same optimizations also helped dense, which reached 11.059 ms. Shrinking the projection budget to a quarter or an eighth beat optimized dense at this batch size and cost perplexity. The two smallest balanced results represent about 1.17× and 1.42× the throughput of optimized dense, using ratios of the displayed medians. Small latency differences deserve a fresh measurement on the deployment device.

| Model | Batch | CPU | MPS | Metal blocks | Metal prefill |
|---|---:|---:|---:|---:|---:|
| [Earlier two-layer width-96 fit](results/metal-nano-35.json), seed 35 | 1 | 0.689 | 3.790 | 2.165 | 1.801 |
| Earlier fit | 16 | 4.214 | 4.562 | 2.834 | 2.285 |
| Earlier fit | 64 | 16.824 | 10.620 | 5.469 | 4.684 |
| Dense width 192 | 1 | 1.456 | 5.923 | 3.290 | 2.861 |
| Dense width 192 | 16 | 11.111 | 8.634 | 5.394 | 4.528 |
| Balanced 50% | 1 | 1.505 | 7.267 | 4.138 | 3.729 |
| Balanced 50% | 16 | 11.089 | 10.300 | 6.515 | 5.707 |
| Balanced 25% | 1 | 1.386 | 7.082 | 3.963 | 3.532 |
| Balanced 25% | 16 | 10.291 | 9.441 | 5.418 | 4.954 |
| Balanced 12.5% | 1 | 1.344 | 5.108 | 2.852 | 2.366 |
| Balanced 12.5% | 16 | 10.193 | 9.290 | 5.189 | 4.702 |

Both custom paths beat CPU and ordinary MPS in all 22 batch-16 and all 22 batch-64 cases. Prefill speedups over each checkpoint's own ordinary MPS run had medians 2.03×, 1.91× and 1.92× at batches 1, 16 and 64. The three-seed comparisons are small and come from one machine. Host load varied. An exploratory run during other experiments gave substantially different absolute times. This report uses one complete rerun of all eight families.

## Measurement and accuracy

Each `results/metal-<family>-<seed>.json` records checkpoint and corpus digests, model configuration, preparation, sizes and individual measurements. We used three warmup rounds and rotated backend order across rounds. Input IDs were already on device and we synchronized MPS before and after every timed GPU forward. Device transfers, checkpoint loading, packing, shader compilation and first-call warmup are outside the reported latency. Median prefill preparation was 14.8 ms across checkpoints, with the shader library cached after initial compilation. State bytes sum the tensors in each prepared state dictionary. This excludes temporary activations, compiler and allocator memory, nonpersistent rotary tables and Python scalars. Keep the original model only if needed, as the packed copy consumes additional memory.

For each batch size a fresh seed-42 generator chose windows from the Tiny Shakespeare training split. These repeated windows measure implementation agreement. They do not extend the held-out language evaluation. All 112,266 position comparisons per backend against the same CPU checkpoint retained the top prediction. Maximum absolute logit differences were 2.20e−5 or less on ordinary MPS, 1.58e−5 for Metal blocks and 1.69e−5 for Metal prefill. The benchmark checks every logit with absolute tolerance 1e−4 and relative tolerance 1e−5. This is a finite check of inference arithmetic. Compression error relative to the original dense network is separate.

## What the specialization computes

In each [pinned nanochat GPT](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) block the query, key and value projections consume the same normalized token rows. If a fitted projection is `(x @ D.T) @ U.T + b`, stack the three D factors vertically. Include the small value-embedding gate rows after padding them with zeros. One PyTorch linear call computes all the short vectors. Their ranks can differ. The shader reads the corresponding transposed U and intercept for each branch without building its original dense matrix.

A 32-lane SIMD group processes a head by pairing the two halves of each rotary vector. It applies rotary position, RMS normalization and scale 1.2 for queries and keys, or gated value addition for values. When the token count is divisible by four, a fitted path reuses the same coefficients across four tokens. A scalar path handles all other lengths. The dense control stacks the original Q/K/V weights and skips the up projections. Both use PyTorch causal scaled dot product attention, output projection and feed-forward projections. Additional kernels combine residual addition with RMS normalization and compute squared ReLU.

- `backend="metal"` replaces the blocks and retains the surrounding upstream forward.
- `backend="prefill"` also precomputes normalized embedding rows and their learned gate. It fuses neighboring-token mixing, residual coefficients with normalization, and the final logit soft cap into specialized kernels. It accepts token IDs and returns every position's logits.
- `backend="cpu"` and `backend="mps"` keep the original PyTorch computation. `"auto"` selects the block path when the layout and Metal compiler support it, otherwise CPU. This checks availability. Pick a backend by timing the actual batch size if speed matters.

The prepared model is an independent frozen copy. Repack after training. The supported contract is the pinned GPT in float32 with full causal attention, equal Q/K/V head counts, even head width at most 64, and either three single-part fitted projections or three bias-free dense projections in each block. Use valid int64 token IDs on the selected device. The prefill path accepts 2 through the configured context length. KV caching, sliding windows, mixed precision, gradients and training are outside this implementation. Keep the original checkpoint for serialization. The prefill module stores some scalar coefficients outside the state dictionary.

## Replay

Assignment base `7c91cbed57000bd261484ec819092edbd95a63ec`, Apple M1 Pro, macOS 27.3.1, Python 3.12.13, PyTorch 2.14.1. From this package directory with the research dependencies installed, use the pinned upstream checkout at `dist/upstream`, Tiny Shakespeare at `dist/shakespeare.txt`, the previous study's `dist/nano-35.pt` and the current scaled checkpoints. For just the balanced example use the corresponding seed 35 checkpoint.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
.venv/bin/python -B -m unittest discover -s tests -p test_metal.py -v
.venv/bin/python -B -m examples.metal_compare --report
.venv/bin/python -B -m examples.metal_compare --families scale-balanced --seeds 35
~~~

The report reads existing results for all available seeds of each selected family. Omit arguments to rerun all 22 checkpoints. The benchmark overwrites matching JSON files. If needed, regenerate the scaled checkpoints with `-m examples.scale_prefix` followed by `-m examples.scale --modes dense fit quarter eighth balanced balancedquarter balancedeighth`. The [five tests](tests/test_metal.py) exercise fallback, packing, normalization, block output and complete upstream logits. GPU cases skip on hosts without the required Metal support.

~~~python
import torch
from examples.scale_model import reload_model
from wittplan.metal import prepare_nanochat

model, alphabet = reload_model("dist/scale-balanced-35.pt")
engine = prepare_nanochat(model, backend="prefill")
ids = torch.arange(32, device="mps")[None]
logits = engine(ids)
torch.testing.assert_close(logits.cpu(), model(ids.cpu()), atol=1e-4, rtol=1e-5)
~~~
