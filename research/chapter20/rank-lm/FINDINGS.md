# Where low-rank connections help a language model

[Library and checkpoints](README.md) · [Fitting algorithms and proofs](FIT.md) · [Results by seed](results/check.txt) · [Reproduction](#replay)

**Spend the correction budget on the most sensitive modules first.** All three validation runs chose the decoder's self-attention and feed-forward network. On held-out text, allocating rank 20 to each of these modules and zero to the others reached 8.27 character perplexity with adaptive blocks. Spreading the same budget evenly at rank 8 reached 8.88 with adaptive blocks and 9.06 with fixed blocks. Each model stored 89,745 parameters. The main conventional Transformer reached 7.88 with 204,929 parameters. Smaller perplexity means better next-character probabilities.

**A practical compression path** was to start with a trained dense model, use the same allocation in the original coordinates and fine-tune. The result had 89,729 parameters and 7.91 perplexity versus 7.65 for a dense model given the same extra training. That path needs both a dense checkpoint and adaptation data. Starting from scratch and learning a rotation is a different experiment.

**Speed depended on width and batch size.** For one 32-character continuation on this CPU, the structured model lost at width 96. At width 768 it took 19.28 ms versus 22.33 ms with standard packed dense projections, using 61.6% fewer parameters. Dense won at batch 16. No general speedup or language quality claim follows from these runs.

## Language modeling protocol

We used the [Tiny Shakespeare text](https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt) used for [nanoGPT's character-level example](https://github.com/karpathy/nanoGPT/blob/master/data/shakespeare_char/prepare.py). The [loader](wittrank/corpus.py) pins its SHA-256 digest and derives the 65-symbol alphabet from training alone. Our split and conditional task are specific to this experiment.

* The first 1,003,854 characters form the training split. Validation and test each have 55,770 subsequent characters in separate contiguous regions.
* For any 64-character window the encoder sees indices 0 through 31. The decoder receives indices 31 through 62 and predicts 32 through 63. The last observed source character starts decoding. A causal mask prevents future target leakage. Test perplexity evaluates the observed prefixes. Timed autoregressive generation feeds back model predictions.
* Evaluation advances by 32 characters, leaving a new nonoverlapping target after each preceding context. The first 32 characters supply context and the final incomplete 26-character target is omitted. Each evaluation has 1,741 windows and 55,712 scored targets. No window crosses a split. The 32-character encoder context and character vocabulary make these perplexities specific to this task.
* The [main sweep](examples/train.py) used seeds 35, 58 and 81 for every variant. Each seed shares the same sampled windows, generated with a separate CPU generator seeded by 1,000 plus the run seed. Every model trained for 1,200 updates of 16 windows, or 614,400 target positions sampled with replacement. No early stopping. AdamW used weight decay 0.01, gradient norm clipping at 1, a 50-step warmup to 0.003, then cosine decay to 0.0003. The two low-rank factors start with an independently seeded random input factor and a zero output factor. The base weights match across a fixed layout's rank trials.
* The architecture has one pre-normalized encoder layer and one pre-normalized decoder layer, four attention heads, shared token embeddings across source and target, separate learned positions, untied readout, GELU hidden width twice the model width, residual connections and no dropout. The conventional baseline uses dense fused QKV, dense output projections and ordinary dense feed-forward layers. Both paths use PyTorch scaled dot-product attention. Embeddings, normalization and the classifier remain dense throughout.
* Every row reports arithmetic means over three seeds. Perplexity is $\exp(\mathrm{mean\ target\ NLL})$ per run. Bits per character divide that loss by $\log 2$. Standard deviations are sample deviations of perplexity across the three seeds. Validation alone determined allocations. The project explored additional controls after inspecting initial results, so this is an exploratory benchmark on one corpus. Larger confirmatory experiments need a new blind split or corpus.

## The operator

For a linear map in the shared coordinates, use

$$
y = D x + U(Vx),\qquad
D=\mathrm{diag}(D_1,\ldots,D_g),\qquad
U\in\mathbb R^{m\times r},\quad V\in\mathbb R^{r\times n}.
$$

The storage and multiply counts for an $m\times n$ map, ignoring biases and basis changes, are $mn/g+r(m+n)$. The correction can communicate between all blocks. The [matrix fitter](wittrank/fit.py) also supports implicit products. If both factors have compatible coordinates and blocks, correction widths at most add when the matrices are multiplied. Nonlinear network layers cannot be collapsed by that rule.

The [network](wittrank/model.py) learns one orthogonal change of residual-stream coordinates $Q\otimes I_{d/4}$ by QR of a shared four-by-four matrix. Every grouped module changes into that basis after normalization and returns before residual addition. The heads and GELU operate in the internal coordinates. Dense export folds the input rotation into the first projection and the output rotation into the last projection and its bias. No commutation of arbitrary rotations through GELU or softmax is assumed. The fixed-coordinate controls omit the learned rotation.

Each attention module stacks Q, K and V into a single $3d\times d$ projection, so one input factor is shared by all three corrections. Its output map is $d\times d$. The two feed-forward projections are $2d\times d$ and $d\times2d$. Each module therefore costs $4d^2/g+6dr$ weights. This equality lets us move ranks or block parameters between attention and feed-forward modules at equal total cost.

## Automatic allocation

For each seed, [calibration](wittrank/compress.py) takes the trained width-96 dense baseline. It temporarily zeros off-block coefficients of **one module at a time** with 2, 4 and 8 groups. Each measurement is the change in mean validation loss. The model is restored between measurements. The procedure needs one unmasked and 15 masked validation passes. It uses the original channel order. These scores estimate sensitivity and need not predict interactions after retraining.

The [dynamic program](wittrank/adaptive.py) minimizes the sum of the five estimated penalties at the same base parameter cost as four groups everywhere. It breaks ties in favor of fewer changes. Separately, a heuristic gives the full rank budget to the two modules most affected by the four-group mask. The dynamic program is exact for its additive score. The choice to concentrate rank in two modules is an experimental design decision.

| Seed | Encoder self | Encoder FF | Decoder self | Cross-attention | Decoder FF |
|---|---:|---:|---:|---:|---:|
| [35](results/allocation-35.json) | 8 | 8 | 4 | 4 | 2 |
| [58](results/allocation-58.json) | 8 | 4 | 4 | 8 | 2 |
| [81](results/allocation-81.json) | 8 | 4 | 4 | 8 | 2 |
| Ranks at all three seeds | 0 | 0 | 20 | 0 | 20 |

The first three rows are group counts. At width 96, two groups leave 48 channels per block and eight groups leave 12. The largest blocks went to decoder feed-forward. The top two sensitivity scores always belonged to decoder self-attention and feed-forward. The adaptive models reuse information from a separately trained dense model. They receive no dense weights in the from-scratch experiment. Their parameter counts and update counts exclude that additional calibration cost.

## Results from scratch

All grouped variants have width 96. A single rank number applies to all grouped modules. Targeted means ranks 20 and 20 in the decoder self-attention and feed-forward modules. Test perplexity is shown with its standard deviation. The [checkpoint audit](results/check.txt) includes all seed values. Files under [results](results/) use the variant name and seed.

| Model | Variant | Parameters | Valid PPL | Test PPL | Bits/char | Accuracy |
|---|---|---:|---:|---:|---:|---:|
| Conventional, width 96 | dense | 204,929 | 7.513 | 7.877 ± 0.050 | 2.978 | 39.81% |
| Conventional, width 64 | dense64 | 95,681 | 8.260 | 8.576 ± 0.204 | 3.100 | 37.28% |
| Conventional, width 52 | dense52 | 65,273 | 8.788 | 9.047 ± 0.048 | 3.177 | 35.67% |
| Four blocks in attention only | attention | 122,001 | 8.756 | 9.006 ± 0.126 | 3.171 | 35.53% |
| Four blocks throughout | block4 | 66,705 | 9.535 | 9.785 ± 0.246 | 3.290 | 33.66% |
| Two blocks throughout | block2 | 112,785 | 8.479 | 8.763 ± 0.042 | 3.131 | 36.38% |
| Four blocks, rank 4 | r4 | 78,225 | 9.160 | 9.417 ± 0.444 | 3.234 | 34.32% |
| Four blocks, rank 8 | r8 | 89,745 | 8.800 | 9.063 ± 0.330 | 3.179 | 35.39% |
| Four blocks, rank 16 | r16 | 112,785 | 8.351 | 8.645 ± 0.142 | 3.112 | 36.55% |
| Adaptive blocks, rank 8 | adaptive8 | 89,745 | 8.639 | 8.884 ± 0.369 | 3.150 | 36.16% |
| Adaptive blocks, rank 0 | adaptive0 | 66,705 | 9.399 | 9.635 ± 0.209 | 3.268 | 33.77% |
| Four blocks, rank 8, fixed coordinates | identity8 | 89,729 | 8.694 | 8.932 ± 0.264 | 3.159 | 35.84% |
| Four blocks, targeted rank | budget8 | 89,745 | 8.341 | 8.642 ± 0.231 | 3.111 | 36.75% |
| Adaptive blocks, targeted rank | joint8 | 89,745 | 7.963 | 8.270 ± 0.158 | 3.048 | 38.26% |
| Adaptive blocks, targeted rank, fixed coordinates | jointFixed | 89,729 | 8.033 | 8.335 ± 0.051 | 3.059 | 37.94% |
| Larger blocks only, same budget | wideblocks | 89,745 | 8.485 | 8.780 ± 0.208 | 3.134 | 36.48% |

**Corrections.** At the same 89,745 parameters, adaptive blocks plus targeted rank lowered average perplexity by 8.7% relative to uniform blocks and rank 8. Using the budget entirely on larger blocks reached 8.78. This control gives two groups to the three most validation-sensitive modules, four to the next and eight to the least sensitive. It lost to targeted corrections on all three seeds. At 112,785 parameters, uniform rank 16 barely beat two uncorrected groups on average and lost on one seed.

**Rotation.** Learning a shared basis changed targeted perplexity from 8.33 to 8.27. The advantage reversed on seed 81, and uniform rank 8 did better in the original coordinates on average. There is no consistent evidence here that learning the rotation improves predictions by itself.

**Feed-forward layers.** Blocking only attention saved 40.5% of parameters but reached 9.01. Extending four uncorrected groups to the feed-forward layers saved 67.4% and hurt quality further, to 9.78. The strongest from-scratch compressed result kept both feed-forward layers grouped and gave more capacity to the decoder. At 8.27 it also beat the slightly larger conventional width-64 control. The width-96 dense model still gave the lowest perplexity at this training budget.

### Are the corrections actually used?

The [removal experiment](examples/remove.py) changes weights after training without any further updates. For the cross-block test, first add each diagonal tile of the correction into its corresponding free block. Then set the correction to zero. That intervention preserves every within-block coefficient and removes only communication across blocks in the learned coordinates.

| Change to the jointly allocated model | Mean test PPL |
|---|---:|
| Intact | 8.27 |
| Remove only cross-block correction entries | 13.46 |
| Remove both correction paths entirely | 13.89 |
| Remove decoder self-attention correction | 14.25 |
| Remove decoder feed-forward correction | 9.17 |
| Shift the encoder source across examples, preserve decoder inputs | 8.45 |

[Raw diagnostics](results/remove.txt) show the largest sensitivity inside decoder self-attention. The model uses the cross-block connections. Removing a trained component measures dependence after training. Retraining can compensate, as the larger-block control illustrates. Shifting the source had only a modest effect. The observed prefix within the target already supplies much of the useful context.

## Compressing a trained conventional model

Use [calibrate and compress](wittrank/compress.py) on a trained dense checkpoint. Fit the blocks and correction separately in each projection, in the original coordinates. No rotation is supplied or learned in this recovery trial. The [fitting note](FIT.md) gives exact results for two groups, an off-block rank bound, rectangular checks and the full matrix algorithm.

At 89,729 stored parameters, **pure truncated SVD did better than a uniform rank-8 block fit** before retraining, with 9.81 versus 12.71 perplexity. Targeting blocks and ranks first reduced the corresponding projected model's perplexity to 9.22. The SVD control measures accuracy at the same factor budget. It materializes weights to evaluate the approximation and was not used as a speed baseline.

We then [continued training](examples/tune.py) on identical additional batches for every path, with fresh AdamW state. Each model received 300 updates of 16 windows, or 153,600 extra target positions. Peak learning rate was 0.001 with the same warmup, cosine ratio, clipping and weight decay. The dense and projected paths started from the same 1,200-step dense checkpoints. The directly trained path continued from the compressed fixed-coordinate architecture.

| Path | Parameters | Test PPL before | Test PPL after | After, by seed |
|---|---:|---:|---:|---|
| Dense continued | 204,929 | 7.88 | **7.65** | 7.67, 7.58, 7.71 |
| Directly trained, targeted | 89,729 | 8.33 | 8.12 | 8.05, 8.10, 8.19 |
| Dense projected, uniform | 89,729 | 12.71 | 8.48 | 8.43, 8.49, 8.51 |
| Dense projected, targeted | 89,729 | 9.22 | **7.91** | 7.88, 7.88, 7.96 |

The targeted recovery used 56.2% fewer parameters with 3.4% higher perplexity than continued dense training. It beat direct training at the same final parameter count on each seed. It still pays for dense training, calibration, matrix fitting and further updates. [Full continuation results](results/tune.txt)

A different question is whether the library can recover weights that already possess this structure. In [the repacking audit](results/postfit.txt) we supplied the rotation, block layout and rank of a structured model and hid the blocks and factors behind a float32 dense export. Fitting changed zero argmax predictions over 167,136 scored positions across seeds. This test assumes the original basis is available.

## Runtime and scale

The runs used Apple arm64 CPU, Python 3.12.13, PyTorch 2.14.1, float32 and one PyTorch intra-op thread. We measured complete calls including coordinate changes and allocations. Every speed path warms up and uses a preliminary call to size batches targeting 5 ms with a maximum of 100 repeats, then takes the median over nine batches. The means below combine the three seed medians. Single-sequence generation encodes once and autoregressively predicts 32 characters, caching decoder and encoder keys and values. A forward call scores 32 targets for each of the indicated number of sequences. Loading, training and offline conversion are excluded.

The main table uses the [separate wittcommon implementation](examples/legacy.py) as a conventional dense control. It uses standard contiguous projection weights, the same trained dense checkpoint, and an adjusted initial decoder input for the language task. We verified matching forward logits and dense generated tokens. [Paired times](results/legacy.txt)

| Width | Path | Parameters | Test PPL | Forward 1 ms | Forward 16 ms | Generate 1 ms |
|---:|---|---:|---:|---:|---:|---:|
| 96 | Conventional | 204,929 | 7.88 | **0.269** | **1.415** | **3.202** |
| 96 | Adaptive + targeted | 89,745 | 8.27 | 0.643 | 3.258 | 7.068 |
| 768 | Conventional | 11,960,897 | 11.86 | 3.076 | **12.954** | 22.331 |
| 768 | Adaptive + targeted | 4,588,113 | 11.32 | **2.048** | 17.434 | **19.283** |

**The wide experiment is a short scaling check.** For each seed it transferred the small model's validation choices, multiplied width and correction ranks by eight, and trained both models from scratch for 256 updates of eight windows at peak learning rate 0.001. That gives 65,536 target positions apiece. The models received identical windows within each pair. Their results cannot isolate the effect of width from that of the shorter budget. All three wide structured models had lower perplexity at this cutoff. Both wide models were less accurate than the longer-trained small models. A longer training run could change the ranking.

At width 768 the adaptive model used 61.6% fewer parameters and reduced generation time by 13.6% against the independent packed baseline. Batch-16 forward time increased by 34.6%. The [wide replay](results/wide.txt) also timed the same dense weights in this package. The generation comparison there was 22.98 versus 19.25 ms. A training step at batch 16, including loss, backward pass and optimizer update, took 62.35 ms dense and 62.87 ms structured. At width 96, seed 35, it took 5.17 versus 9.50 ms. [Per-variant timings and dense export](results/speed.txt) use 15 batches for training steps. Stored run times in the individual small-model JSON files include concurrent CPU load during the sweep and are not used as benchmarks.

For small models with ample memory, dense computation was faster. Folding the small structured model into a dense array took about 1.58 ms and returned generation to roughly 3.97 ms in the local implementation. It gives up the runtime parameter savings. Timings here are for eager CPU code. GPU kernels, compilation, long-context costs and natural-language production readiness were outside this test.

## Replay

From this directory install the package and, for the independent dense comparison, the earlier companion as described in the [guide](README.md). The script downloads the corpus only on request. Leave Python assertions enabled. Training writes raw JSON records under `results/` and checkpoints under `dist/`. The following replay trains sequentially. Keep other jobs idle for timings.

~~~sh
export PYTHONPATH=.
python3 -B examples/get_text.py --download
python3 -B -m unittest discover -s tests -v
for seed in 35 58 81
do
    python3 -B examples/train.py --seed "$seed"
done
python3 -B examples/fit.py
python3 -B examples/tune.py
python3 -B examples/remove.py
python3 -B examples/benchmark.py
python3 -B examples/wide.py
python3 -B examples/legacy.py
python3 -B examples/check.py
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
~~~

The installed wheel passed 24 tests with wittcommon available. Tests include gradient agreement with explicit dense weights, exact checks on mask boundaries, incremental decoding against the full causal prefix, selection against exhaustive search and a rectangular matrix fit. The [audit](examples/check.py) repeated all three allocations and rescored 48 primary checkpoints. It checked a sample of dense exports, with maximum absolute logit error $1.44\times10^{-5}$. The [full rank-8 repacking check](examples/fit.py) is separate. On this machine the Chapter 20 quick checks also passed. These results are numerical tests and research arguments. There is no Lean formalization.

The calibration pilot was the ordinary dense training run for each seed. During development an initial correction initializer reused the next layer's random stream. The final initializer draws a separate seed while preserving the stream used for all base weights. All reported low-rank runs use the final initializer. No corpus, weights, virtual environment or wheel are tracked in Git. The source, metrics, tests and regeneration commands are tracked.

Base `4139cae1322ade352f797564576cad01268fa247` on fetched main. Assignment `codex/vela-rank-lm`. The optional adapter targets the previous local wittcommon 0.1.0 package at `4cabf3e3`. Core training and compression run independently on this branch. No changes to earlier checkouts or Lean files.
