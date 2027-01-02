# Can two GPT-2 layers share a small adaptation budget?

**Matching the dense model's first few updates improved average scores over unchanged two-layer factors, but only one seed changed its choice.** At peak rate 0.0003, using the same 246,528 trainable coefficients, the selected split reached 47.59 test perplexity versus 48.27 for unchanged factors and 48.23 for the earlier single layer. The best fixed scale on validation reached 46.30. Training both projections densely reached 44.91.

[Projection stack and discovery](wittpath/stack.py) · [Frozen prefix](examples/stack_prepare.py) · [Training](examples/stack_run.py) · [Trajectory search](examples/stack_pilot.py) · [Full-model checks](examples/stack_verify.py) · [Replay](examples/stack_report.py)

## Matched results on pretrained GPT-2 small

Values are mean perplexities across seeds 35, 58 and 81, with lower better. Frozen GPT-2 scored 90.661 on validation and 85.157 on test. The first row is the archived single-layer baseline. The rank-64 final-only row reruns the prior factorization in this study's longer suffix. Its validation and test losses matched the corresponding archived runs within 1e-5 nats per token.

| Adaptation | Trainable | Valid at .0001 | Test at .0001 | Valid at .0003 | Test at .0003 |
|---|---:|---:|---:|---:|---:|
| Previous final-only dense | 2,360,064 | 71.722 | 67.508 | 51.328 | 49.408 |
| Both dense | 4,719,360 | 58.799 | 55.795 | 46.577 | 44.909 |
| Final only, rank 64 | 246,528 | 67.302 | 63.380 | 49.508 | 48.228 |
| Penultimate only, rank 64 | 246,528 | 78.003 | 73.593 | 60.010 | 57.262 |
| Both, rank 32 each, unchanged | 246,528 | 71.521 | 67.133 | 50.182 | 48.270 |
| Both, pairwise rotations | 246,528 | 72.145 | 67.697 | 50.429 | 48.453 |
| Both, trajectory selection | 246,528 | 65.792 | 62.060 | 49.408 | 47.585 |
| Both, fixed scale 0.25 | 246,528 | 54.240 | 51.817 | 47.872 | 46.298 |
| Both, fixed scale 0.5 | 246,528 | 66.250 | 62.405 | 48.958 | 47.485 |
| Both, fixed scale 2 | 246,528 | 68.917 | 64.670 | 49.832 | 48.022 |
| Both, fixed scale 4 | 246,528 | 58.633 | 55.456 | 48.707 | 47.013 |

At **both rates**, trajectory selection picked scale 0.25 for seed 35 and 1 for seeds 58 and 81. All improvement above the unchanged split therefore comes from seed 35. The reduction in mean test perplexity versus that split was 7.56% at .0001 and 1.42% at .0003. At the higher rate two-layer dense tuning gave the best validation and test scores. The split with a fixed quarter scale improved mean test perplexity by 4.00% over rank 64 in the last layer, with 3.09% higher perplexity than dense two-layer tuning. Scale 0.25 was a boundary of the grid. Its post hoc performance is an exploratory comparison. The best scale outside the grid and its usefulness on other tasks remain open.

To assess later behavior, we also measured the absolute difference in **pre-update training cross entropy** from the paired dense model over steps 9–100. At .0003 that mean gap was 0.1070 nats per token for unchanged factors, 0.0840 for the automatic choice and 0.0357 for a fixed quarter scale. At .0001 the corresponding gaps were 0.1281, 0.1033 and 0.0533. This checks scalar training losses on identical windows. Matching those losses would still allow the predictors to disagree on individual tokens.

## What moved

The prior GPT-2 experiment tuned a 768 by 3,072 output projection in the final MLP. We let the **last two MLP output projections** learn together. Every scored target sends a gradient through the last MLP and attention back to the earlier projection, including earlier context positions through their keys and values. The residual branches, both layer norms and the vocabulary head also participate in the forward and backward calculations. Other weights stay fixed.

The paired dense control tunes both matrices plus only the final bias, totalling 4,719,360 trainable scalars. The split control uses the top 32 singular components of each, with equally split square-root singular values and the same final bias. That is `2 × 32 × (3072 + 768) + 768 = 246,528`, exactly the prior single-layer rank-64 budget and **94.78% fewer trainable scalars** than the paired dense control. The one-layer rows tune the bias at their own location. A frozen matrix at each location keeps all residual singular directions. After folding the full model still has 124,439,808 parameters. The saving concerns gradients, Adam moments and trainable coefficients. Each adapter also holds the original module and a residual during training.

## Choosing a representation before training

For each fitted projection let `W = B + U D`, where B stays fixed. Setting `U' = s U` and `D' = D / s` leaves W unchanged. When s is 0.25, for example, the output factors shrink fourfold and the input factors grow fourfold. A step of given size in U now has four times the first-order effect on W, and a step in D has one quarter. Gradient clipping and Adam normalization also intervene. The same function can train differently.

The search uses the same scale in both layers. For each seed and rate, start from identical pretrained predictions and run independent copies of the paired dense control and the five split variants with scales 0.25, 0.5, 1, 2 and 4. Use **eight disposable updates** with 32 new training windows. After steps 1, 4 and 8, compare full softmax distributions on the same eight other training windows. Minimize the sum over checkpoints of mean per-token KL divergence from dense to candidate, in nats over all 50,257 tokens. This is a local criterion. No held-out labels, test losses or future training minibatches are available to the pilot. The teacher, trial copies and their optimizers are discarded before the real run. The extra cost is 48 training steps, 18 probe forwards and setup. Timing records include that separately.

We ran the candidate grid to the full horizon as well. Each selection reuses the deterministic run for the exact scale chosen at initialization. All five scales had the same number of trainable coefficients. The same schedule and optimizer updates were used for every real run. The candidate grid is an exploratory follow-up to the two-layer split experiment.

## Library use

The model must have independent affine submodules on CPU and start frozen, with any stale gradients cleared. The example assumes a loaded Hugging Face GPT-2 small model. Use ordinary `nn.Linear` modules without the `transposed` option. Biasless layers keep a frozen zero intercept. For compatible input-dtype casting subclasses of `nn.Linear` such as nanochat's, list the paths in `linear_like` and keep inputs and weights at the same dtype. GPT-2's Conv1D matrices are stored input by output.

~~~python
import torch
from wittpath.stack import ProjectionStack, rescale_stack_

model.eval().requires_grad_(False)
model.zero_grad(set_to_none=True)
paths = ("transformer.h.10.mlp.c_proj", "transformer.h.11.mlp.c_proj")
stack = ProjectionStack(model, {name: 32 for name in paths},
                        transposed=paths, train_bias=[paths[-1]])
# Optionally use a selected scale before building the optimizer.
rescale_stack_(model, 0.25)
optimizer = torch.optim.AdamW(stack.parameters(), lr=0.0003)
# Train the model, then discard the optimizer before merging.
~~~

After optimization, call `stack.merge_()` to write the merged values back into the original affine modules. Rebuild any optimizer after changing the module structure. The [pilot](examples/stack_pilot.py) shows the search API. Its optimizer factory must give each copy the same step semantics and learning-rate schedule. Inputs must support deep copying and deterministic evaluation. Large models benefit from sharing a fixed prefix through a cache and limiting the search to a live suffix.

## Data, controls and validation

- This experiment uses the original [OpenAI GPT-2 small weights and tokenizer](https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e) and the same contiguous 90/5/5 Tiny Shakespeare split as the previous study. Its vocabulary differs from nanochat's. Compare perplexities within this GPT-2 task only. The SHA-256 digests of the three local model files, corpus and sampled tensors are in the [cache record](results/stack-cache.json). The [archived scores](results/stack-controls.json) are from the previous `wittmove` study at `821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea`. This assignment started at `7c91cbed57000bd261484ec819092edbd95a63ec`.
- Sample 512 training, 128 validation and 128 test windows, uniformly spaced at multiples of 64 within each split. For each 65-token window predict its last 16 tokens given up to 64 predecessors. Score all 2,048 targets per evaluation split. Perplexity is exp(mean negative log-likelihood in nats). Across seeds use arithmetic means of perplexities.
- Use a seeded permutation of 512 windows. Entries indexed 0–399 supply 100 iterations of four windows, totalling 6,400 targets. Entries 400–431 supply the search support and 432–439 its probe. The rest are unused. Match the previous stream hashes and seeds 35, 58, 81. CPU float32, one PyTorch thread per job, evaluation mode throughout with dropout disabled. AdamW at zero-based step j uses peak rate times `min(1,(j+1)/5) × (0.55+0.45 cos(πj/100))`, weight decay 0.01 and gradient clipping at norm 1. The moving-pairs control uses the previous default 0.08 radians and 0.08 cutoff every five steps. Its last check can no longer affect training.
- Cache the 64 residual vectors per example immediately before the penultimate MLP. Recompute both MLPs, the intervening attention, final normalization and tied output head. Only the scored positions need the last block's post-attention projection and MLP. We compare frozen and merged final hidden states on four training windows per run with relative L2 tolerance 1e-5. The copied model configuration and manual suffix are specific to this GPT-2 checkpoint.

## Numerical and runtime checks

The [merged-model replay](results/stack-verify.json) loaded the full pretrained network, inserted the two folded projections from seed 35's unscaled split at .0003, and recomputed the outputs without the prefix cache. On four training windows the maximum relative gradient error across both projection weights and the final bias was 8.22 × 10⁻⁶. All 4,096 validation and test top tokens agreed. Maximum absolute logit error was below 0.000184 and the per-token loss difference was below 1.64 × 10⁻⁷ nats. This check covers one adapted checkpoint. All runs separately check the product before and after factor merging.

The [biasless nanochat check](examples/stack_smoke.py) installed rank-16 factors into both final MLP outputs of the prior seed-35 step-300 dense model. After eight AdamW steps at .0003 on training batches of 16, all four factors had received nonzero gradients. The relative logit errors on four separate training examples were 7.49 × 10⁻⁸ on installation and 6.89 × 10⁻⁸ on merging. This is an integration check, separate from the nanochat learning benchmarks. To reproduce it, supply the pinned upstream module and `dist/scale-300-35.pt`, then run `NANOCHAT_DTYPE=float32 PYTHONPATH=.:dist/upstream python3 -B -m examples.stack_smoke`.

The GPT-2 prefix pass took 25.56 seconds once. At .0003 the median 100-step training times were 7.40 seconds for both dense projections, 6.65 for the unchanged split and 14.61 for the quarter scale. The two split runs do identical work per update and ran at different host loads. Timings exclude cache construction, initial factorization, data indexing and evaluation. These figures indicate costs in this shared environment and cannot establish a speedup. The pilot alone took a median 11.42 seconds at .0003 and 17.48 seconds at .0001, in addition to a real training run.

For a direct speed comparison the [interleaved timer](examples/stack_speed.py) repeats the first 25 updates at .0003 for seed 35 in a rotating execution order, with five warmups. The table gives milliseconds on one Apple M1 Pro CPU thread per model. All variants use the same cache at the penultimate MLP, including the last-only arm. One sequence per arm, host load and intermittent rotation work limit precision. The quarter and unchanged split share identical training operations, so their timing spread indicates measurement noise.

| Variant | Median step ms | Mean step ms |
|---|---:|---:|
| Both dense | 81.38 | 87.17 |
| Final only | 60.81 | 64.75 |
| Both split | 65.51 | 67.24 |
| Both quarter | 68.77 | 75.66 |
| Both pairs | 68.49 | 85.34 |

## Reproduce

The [saved result audit](examples/stack_report.py) runs with standard Python and no checkpoint. From the experiment directory, execute `python3 -B -m examples.stack_report`. To regenerate the previous snapshot, pass `--archive /path/to/moving-basis/results`.

For a full rerun use the library environment, the pinned `dist/shakespeare.txt` and a local directory containing `model.safetensors`, `config.json` and `tokenizer.json` at the pinned GPT-2 revision. The preparation and uncached checks use Transformers, tokenizers and safetensors. The suffix training loop uses PyTorch and the research libraries. A full rerun overwrites the corresponding records and local caches.

~~~sh
python3 -m pip install transformers==5.19.0 tokenizers==0.23.3 safetensors==0.8.0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
python3 -B -m unittest discover -s tests -p test_stack.py -v
python3 -B -m examples.stack_prepare /path/to/gpt2
python3 -B -m examples.stack_pilot
python3 -B -m examples.stack_run
python3 -B -m examples.stack_run --lr .0001
python3 -B -m examples.stack_verify /path/to/gpt2
python3 -B -m examples.stack_speed
python3 -B -m examples.stack_report
~~~

The pretrained model, hidden states and adapted weights stay local. The public records include measurements, settings and sample indices. The same text was used for every seed. These short runs do not establish broad language capability, independent-corpus generalization or full-model throughput.
