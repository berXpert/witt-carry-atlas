# Which changes to a representation preserve how it learns?

**A model can discover new scales while keeping its training path intact.** We changed execution scales 27,288 times across six nanochat runs. Every final parameter digest matched its earlier fixed reference. Folding the same scales into the weights before optimizing led to different predictions after a single step.

The distinction matters when choosing a practical default. For compact training, start with a minimum budget for each block. For reduced activation storage, calibrate the execution scales when you need to store the activations. Repeated discovery was most useful for serving intermediate checkpoints. The lookahead search did not reliably improve the final language model.

[Library](README.md) · [Trajectory mechanism](TRAJECTORY.md) · [Setup and replay](REPLAY.md) · [Recorded results](results/)

## 1. Matched nanochat learning

One shared 120-update dense prefix per seed, then 240 matched optimizer updates. These are six short runs of the [upstream nanochat GPT](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd) architecture with our tokenizer, CPU optimizer and Shakespeare windows. The dense, fixed, pairwise and full-rotation rows are pinned measurements from the preceding study. Lower perplexity is better. The automatic selectors choose among the global, 50% and 90% block allocations using only training data. Their table entries reuse the corresponding complete continuations for each seed.

| Representation or decision | Parameters | Validation PPL | Test PPL |
|---|---:|---:|---:|
| Dense nanochat | 12.58M | 97.995 | 100.545 |
| Previous compact, one-time axes | 7.27M | 101.224 | 104.880 |
| Previous compact, pairwise changes | 7.27M | 101.132 | 105.139 |
| Previous compact, full changes | 7.27M | 106.066 | 110.526 |
| New execution scales, previous allocation | 7.27M | 101.224 | 104.880 |
| **Reserve half of an equal share per block** | **7.27M** | **97.353** | **100.241** |
| Reserve 90% of an equal share | 7.27M | 101.141 | 104.100 |
| Choose by initial agreement with dense | 7.27M | 101.224 | 104.880 |
| Choose by agreement after one update | 7.27M | 99.343 | 102.349 |
| Choose by trajectory at updates 1, 4 and 12 | 7.27M | 101.188 | 104.567 |
| Choose by training probe loss after 12 updates | 7.27M | 101.444 | 104.606 |

**Where the rank goes matters.** Under the 50% rule each of six blocks gets at least one twelfth of the total projection budget. The other half remains freely allocatable. The result used the same exact number of coefficients as the earlier compact network within each seed. It improved over the previous global allocation on five of six seeds. Two seeds accounted for most of the improvement. A separate follow-up also requiring minimum ranks per projection reached 101.710. See [the block study](BUDGET.md).

The 50% rule saved **42.2% of final parameters** relative to dense. It beat dense on three seeds and lost on three. The mean difference was −0.304 PPL with paired sample SD 2.941. The result supports approximate parity on this task. All six runs used one corpus and a short schedule. Scale, convergence, other text and chat quality remain open.

### When a better fit predicts the wrong outcome

The global allocation gave the closest initial logits on all six probes. Its estimated penalty was much smaller than that of the 50% rule. Yet their starting mean test perplexities were almost identical, 208.579 and 208.582. The ordering reversed after training.

[Automatic selection](examples/select.py) compared centered logit **changes** from a dense teacher and each compact model. At each horizon, divide the squared discrepancy of the changes by the squared norm of the teacher's change. Average over the horizons, weighting them equally. Models take the same auxiliary training steps, and a separate training probe measures the responses. The live models never receive these trial updates. The three-horizon decision required 48 auxiliary updates per seed. Its median search time excluding candidate construction was 18.2 seconds on a shared CPU.

| Seed | Initial fit | One update | Three horizons | Trial loss |
|---|---|---|---|---|
| 35 | global | 50% | 90% | 90% |
| 58 | global | global | 50% | 90% |
| 81 | global | 50% | global | 50% |
| 104 | global | global | global | global |
| 127 | global | global | 50% | global |
| 150 | global | global | global | 50% |

The one-update choice outperformed the three-horizon choice here. This was mainly a seed-35 effect. Whole-trajectory similarity to a larger teacher and minimum held-out loss are distinct objectives. The fixed block rule remains the more useful result.

## 2. A practical reason to preserve the trajectory

For storage between two factors, we measured how well each representation tolerates rounding the intermediate activation. All training stayed in FP32. Evaluation simulates per-token symmetric rounding in all 36 factorized projections, including the 4-bit rows below. The 8-bit check found essentially no penalty even without scaling.

| Allocation and calibration | Validation PPL | Test PPL |
|---|---:|---:|
| Global, FP32 reference | 101.224 | 104.880 |
| Global, 8-bit, unchanged | 101.229 | 104.880 |
| Global, 4-bit, unchanged | 105.560 | 110.178 |
| Global, 4-bit, scales fixed at update 120 | 108.364 | 112.534 |
| Global, 4-bit, current snapshot every 60 updates | 102.317 | 106.083 |
| Global, 4-bit, three-step lookahead every 60 updates | 102.322 | 106.093 |
| Global, 4-bit, calibrate once at the end | 102.249 | 105.922 |
| Half-share floor, FP32 reference | 97.353 | 100.241 |
| Half-share floor, 4-bit, unchanged | 100.966 | 104.430 |
| **Half-share floor, 4-bit, calibrate once at the end** | **98.197** | **101.191** |

The last comparison was added after the allocation experiment. Calibration improved all six paired test results relative to rounding without calibration. An independent [packing check](examples/deploy.py) wrote two codes per byte and a float32 scale for each token in each layer. The combined payload shrank by a median factor of **7.55**. For seed 35 it fell from 9,786,112 to 1,296,416 bytes across a batch of four 127-token inputs. These tensors occur at different times. The sum measures bytes across layers. Peak memory depends on the execution schedule. It excludes model weights, workspaces, the KV cache and allocator overhead. We did not implement integer matrix kernels or claim a quantization speedup.

## 3. Pretrained models

| Matched experiment | Test PPL | Trainable |
|---|---:|---:|
| GPT-2, previous final projection | 48.228 | 246,528 |
| GPT-2, two layers, trajectory-selected scales | 47.585 | 246,528 |
| GPT-2, two layers, fixed quarter scale | 46.298 | 246,528 |
| GPT-2, both projections dense | 44.909 | 4,719,360 |
| Qwen3 4B Instruct, frozen | 52.665 | 0 |
| Qwen, previous output correction | 49.643 | 45,312 |
| Qwen, internal rank two | 46.762 | 27,136 |
| Qwen, internal rank four | 46.150 | 51,712 |
| Qwen, internal rank four with moving pairs | 46.020 | 51,712 |

**Compare within each model only.** Tokenizers, context budgets and windows differ. For [GPT-2](STACK.md), the table uses the higher of two tested peak rates, 0.0003. The automatic choice changed only one seed, and the fixed quarter scale was identified after testing several values. This comparison deliberately changes the optimizer's coordinates to imitate a different teacher. The two-layer trainable count is 94.78% below dense adaptation of those projections. The pretrained model size is unchanged.

On [local Qwen3](INTERNAL.md) moving the correction into the last feedforward block was more important than rotating its factors. A restricted control with only the previous 256 logits eligible to change also improved. We checked one updated adapter by inserting it into a live native forward pass. The other measurements used a cached frozen network and a differentiable vocabulary head. No installed checkpoint was modified.

## CPU time

We interleaved runs on a single Apple M1 Pro thread after parallel training ended. Values are medians over three seeds. Each forward uses four inputs of length 127. Each step includes forward, backward, clipping and AdamW. The separate [timer](examples/speed.py) runs 12 measured forwards after three warmups and 24 updates from fresh optimizers. The block-floor model is a final checkpoint used to measure its shape. Scores above use the full training protocol.

| Execution | Median forward ms | Mean training step ms |
|---|---:|---:|
| Dense | 25.33 | 90.45 |
| Previous compact, fixed | 22.27 | 76.03 |
| Compact, scales inside training graph | 22.64 | 77.33 |
| Compact, scales folded for inference | 22.26 | — |
| Compact, half-share floor | 22.23 | 76.07 |

The half-share shape took 15.9% less time per step than dense. Dynamic execution added 1.7% over fixed execution during ordinary steps. The initial three-step calibration took a median 0.343 seconds separately. Running the search every 60 steps adds cost. Initial projection fitting, rank selection, data preparation, validation, quantization and auxiliary control runs are excluded. These timings cannot establish total training time savings.
