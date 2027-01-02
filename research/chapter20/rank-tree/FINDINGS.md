# When does a hierarchy help?

**Use the tree for known or measured sibling structure. Keep the flat correction as the default for this language task.** The tree can represent many independent local interactions at low cost. A single shared direction across the entire matrix favors the previous global factor. The [fitting analysis](FIT.md) gives examples in both directions, including a matrix represented exactly by one sibling rank where every equal-budget flat correction has at least 86.6% relative error.

This experiment borrows Chapter 20's idea of asking which distinctions matter to a particular interaction. Here a subspace sends a separate summary at each split. The groups are binary channel partitions chosen for computing. No arithmetic theorem implies that language weights should respect those partitions. The results concern structured operators and one benchmark. They establish no new bound for general matrix multiplication.

## A million-wide operator

We initialized square operators directly from random factors, with 8 by 8 diagonal leaves and rank one for each directed sibling interaction. One thread on Apple M1 Pro, PyTorch float32, median of nine warm matrix-vector products. Coefficient storage excludes input, outputs, scratch, Python objects and framework memory. Dense times use the same weight in `torch.nn.functional.linear`, assembled before timing.

| Width | Levels | Stored coefficients | Dense float32 | Implicit time | Dense time |
|---:|---:|---:|---:|---:|---:|
| 4,096 | 9 | 106,496 | 64 MiB | 0.216 ms | 2.049 ms |
| 65,536 | 13 | 2,228,224 | 16 GiB | 1.616 ms | unmeasured |
| 1,048,576 | 17 | 44,040,192 | 4 TiB | 28.582 ms | unmeasured |

The largest operator used **168 MiB** of coefficients, a factor of 24,966 below the dense coefficient count. The [experiment](examples/large.py) computed every output, checked all values for finiteness and independently assembled 32 individual rows per size in float64. The largest absolute discrepancy was $3.88\times 10^{-7}$ or less. At 4,096 all outputs were also compared with the explicit weight. [Raw results](results/large.json) include the sampled row indices. The two larger matrices were never materialized. There is no claim that an arbitrary dense input can be compressed this much.

## Character prediction

One encoder layer reads 32 previous characters. One causal decoder layer receives the final source character and the first 31 continuation characters, predicting the 32 continuation targets. All variants keep the same attention, embeddings, norms, residual paths and readout at a given width. The dense reference uses ordinary PyTorch linear maps and scaled dot-product attention. Structured variants replace ten projection matrices, including each QKV stack counted as one. With the learned basis, all modules share a 4 by 4 orthogonal rotation across channel groups.

We used the previous Tiny Shakespeare corpus and [rescored 33 earlier checkpoints](results/baselines.json). The checksum, prediction stream hashes and reconstructed training sample hashes are recorded there. Character splits are contiguous 90/5/5. Each held-out split has 55,712 scored characters in 1,741 full windows. Test labels never enter the allocator. The primary runs used seeds 35, 58, 81, AdamW with decay 0.01 and norm clip 1, 50 warmup steps then cosine decay from 0.003 to 0.0003, 1,200 updates of 16 windows, 614,400 training targets. PyTorch 2.14.1, NumPy 2.5.4, Python 3.12.13, CPU float32 with one thread per run. Training instances for different seeds ran concurrently. Use the separate timing study below for speed.

Arithmetic means over seeds. PPL is the exponential of mean character cross-entropy within a seed. Lower PPL and higher accuracy are better. These comparisons are exploratory. Three seeds on one short corpus do not settle small differences.

| Width 96 unless shown | Parameters | Valid PPL | Test PPL | Accuracy |
|---|---:|---:|---:|---:|
| Conventional dense | 204,929 | 7.513 | **7.877** | 39.81% |
| Conventional dense, width 64 | 95,681 | 8.260 | 8.576 | 37.28% |
| Earlier equal rank 8, four groups | 89,745 | 8.800 | 9.063 | 35.39% |
| Earlier equal rank 8, selected groups | 89,745 | 8.639 | 8.884 | 36.16% |
| Earlier selected groups and flat ranks, joint8 | 89,745 | **7.963** | **8.270** | **38.26%** |
| Equal rank per module and split across levels, even | 89,745 | 8.402 | 8.659 | 36.76% |
| Coarsest split only, root | 89,745 | 8.294 | 8.582 | 37.29% |
| Finest split only, near | 89,745 | 8.420 | 8.706 | 36.75% |
| Fixed sibling hierarchy, tree | 89,745 | 8.183 | 8.492 | 37.52% |
| Fixed global and sibling ranks, hybrid | 89,745 | 8.178 | 8.475 | 37.60% |
| Online sibling ranks | 89,745 | 8.022 | **8.316** | 38.13% |
| Online global ranks | 89,745 | 8.131 | 8.402 | 37.78% |
| Online global and sibling ranks | 89,745 | 8.610 | 8.885 | 36.63% |
| Retrain final sibling layouts | 89,745 | 8.148 | 8.485 | 37.43% |
| Retrain final global layouts | 89,745 | 8.070 | 8.395 | 37.73% |
| Retrain final mixed layouts | 89,745 | 8.019 | 8.334 | 37.91% |

The online tree used **56.2% fewer parameters** than dense width 96. It beat the smaller dense model on all three seeds despite using 5,936 fewer parameters. It trailed joint8 by 0.046 PPL on average. The individual differences were +0.080, +0.148 and −0.091. The previous joint8 is the stronger mean result.

### Matching the budget

The module order is encoder attention, encoder feed-forward, decoder self-attention, decoder cross-attention, decoder feed-forward. The earlier validation-based grouping gave (8,8,4,4,2) for seed 35 and (8,4,4,8,2) for the others. These decisions are reused, so runs with selected groups inherit an earlier calibration cost. The original joint8 spends its 40 rank units as (0,0,20,0,20). Each unit buys one rank for both maps in a module. That costs $6d$ coefficients for either attention or feed-forward at width $d$. At any split, more children mean proportionally smaller factors, keeping the same price.

The fixed tree splits the 20 self-attention ranks equally over levels 2 and 4. The decoder feed-forward module has two groups, so all 20 go to level 2. For two groups the flat and sibling families have identical expressive power at this rank. Each cross block has its own factor pair, and free diagonal leaves can absorb any induced same-side terms of the flat factor. Optimization trajectories can still differ. The hybrid divides the same budget over all eligible levels including a global factor, assigning remainders in ascending level order.

### Which interactions earned rank?

The [controller](witttree/allocate.py) begins with eight units per module. At updates 100 through 800 in increments of 100 it reconstructs each full projection gradient from the current training batch. For each candidate level and rank it sums squared singular values at that index over the directed rectangles and both maps. It divides by the largest current score and exponentially smooths with 60% weight on the previous scores. It moves up to five units from the lowest-scoring final direction to the highest-scoring next direction while the score increases. The budget stays constant. Shrinking keeps the strongest paired rank-one terms and their Adam moments. Growing adds random input factors and zero output factors. Newly appended slots share the old tensor's Adam step counter when that tensor already existed.

This is a heuristic about gradient energy. It temporarily uses dense gradients and SVDs. The [fixed-weight optimality result](FIT.md#why-the-allocation-is-optimal) concerns a different objective. Mixed global and sibling scores can also double-count the same region.

| Seed | Encoder ranks | Decoder self, levels 2 / 4 | Cross, levels 2 / 4 / 8 | Decoder FF, level 2 | Online test | Retrain test |
|---:|---:|---:|---:|---:|---:|---:|
| 35 | 0, 0 | 16 / 9 | 2 / 1 / — | 12 | 8.280 | 8.419 |
| 58 | 0, 0 | 15 / 9 | 2 / 1 / 1 | 12 | 8.307 | 8.320 |
| 81 | 0, 0 | 14 / 9 | 3 / 2 / 1 | 11 | 8.361 | 8.715 |

All three runs retained encoder leaf blocks and moved every correction to the decoder. The online hierarchy improved on both its starting layout and its final layout trained from scratch on every seed. Thus copying the final counts alone missed some of the benefit. The replay also changes the initial factors and optimizer trajectory, so it cannot isolate a single cause. The mixed online variant was unstable, reaching 10.059 on seed 81. We retained that run.

Removing the earlier group selection gives a useful control. With four groups everywhere, earlier flat ranks (0,0,20,0,20) scored 8.642. The evenly spread tree scored 9.012, the fixed decoder tree 8.592, online tree 8.594 and online global 8.607. The online advantage over the fixed tree disappeared. In this study **where the groups are placed** mattered at least as much as how ranks were adjusted.

## Wider model, short budget

The scaling check deliberately reuses the earlier width-768 experiment. We multiplied small ranks by eight, kept the same group counts and trained for 256 updates of eight windows, 65,536 targets, at peak rate 0.001. The transferred layout came from the width-96 online allocator. No ranks were selected on the wide test split.

| Width 768 | Parameters | Valid PPL | Test PPL | Accuracy |
|---|---:|---:|---:|---:|
| Dense | 11,960,897 | 11.722 | 11.857 | 27.89% |
| Previous joint8 | 4,588,113 | 11.135 | 11.324 | 29.48% |
| Fixed hierarchy | 4,588,113 | 11.137 | 11.328 | 29.42% |
| Transferred online layout | 4,588,113 | 11.160 | 11.349 | 29.40% |

The fixed tree used 61.6% fewer parameters than dense. It beat dense on every seed at this training budget. Against the old flat correction, differences of +0.044, −0.040, +0.006 are much too small to claim a win. These models were trained for about one tenth as many targets as the narrow ones. No conclusion about convergence or longer training follows.

## Compressing a trained model

We also fit the width-96 dense checkpoints in fixed coordinates and ran the same additional 300 updates as the earlier recovery study. All compressed models use 89,729 parameters. The [fitting report](FIT.md) covers the mathematics, a [wider set of fits](results/fits.txt) and the [recovery runs](results/recovery.json).

| Representation | Immediately after fit | After 300 extra updates |
|---|---:|---:|
| Dense, no fit | 7.877 | 7.652 |
| Earlier flat fit | 9.220 | **7.909** |
| Even sibling ranks | 9.921 | 7.969 |
| SVD-selected sibling ranks | 9.874 | 7.960 |

All numbers are test PPL. The continued dense figure uses the earlier `results/tune.txt` dense rows (7.66739, 7.57843, 7.71064). We replayed all nine compressed recoveries. The chosen hierarchy beat even on each seed and trailed flat on each. Recovery gives better compact models here at the cost of training a dense model first. Greedy output can still be repetitive. The README example on seed 35 repeated “the” after “To be, or to be ”.

## Full-model speed

Median of three seed medians in milliseconds, nine timed calls after two warmups per seed, same machine as above. The [benchmark](examples/speed.py) uses fixed inputs sampled with seed 42, preloaded weights and device-resident input IDs. It synchronizes MPS before and after every timed call. Forward columns include both encoder and decoder for 32 source and 32 target positions. Generation includes one encoding and 32 cached greedy steps for one prompt. The CPU training column measures a fixed-layout AdamW step, including backward and clipping, batch 16 at both widths. It excludes the occasional online allocator and its SVDs. Timings exclude conversion, compilation, QR preparation and disk I/O.

| CPU, one thread | Forward 1 | Forward 16 | Generate 32 | Train 16 |
|---|---:|---:|---:|---:|
| Dense 64 | 0.297 | 1.18 | 3.85 | 4.02 |
| Dense 96 | 0.323 | 1.45 | 4.00 | 5.26 |
| Previous joint8 96 | 0.652 | 3.28 | 6.99 | 9.72 |
| Fixed tree 96 | 0.814 | 3.65 | 9.83 | 10.65 |
| Online tree 96 | 1.071 | 4.31 | 12.78 | 12.50 |
| Recovered flat 96 | 0.503 | 2.06 | 5.58 | 6.61 |
| Recovered tree 96 | 0.667 | 2.44 | 8.48 | 7.54 |
| Dense 768 | 3.052 | 12.99 | 22.92 | 62.62 |
| Previous joint8 768 | 2.053 | 17.51 | 19.14 | 63.27 |
| Fixed tree 768 | 2.242 | 18.72 | 23.97 | 67.48 |
| Transferred tree 768 | 2.650 | 21.05 | 29.75 | 72.63 |

At width 768 a single CPU forward was 1.36 times as fast for the fixed tree as for dense. The previous flat path was faster still. Batching, generating and training did not show the same tree advantage. At width 96, dense consistently ran faster on CPU. Folding the online model into dense weights restored a 0.319 ms forward there, while giving up compact weight storage at inference.

| Apple GPU, float32 | Forward 1 | Forward 16 | Generate 32 |
|---|---:|---:|---:|
| Dense 96 | 1.55 | 1.49 | 20.86 |
| Previous joint8 96, eager MPS | 3.40 | 3.40 | 49.34 |
| Previous joint8 96, packed Metal | 2.07 | 2.42 | 29.87 |
| Online tree 96, eager MPS | 41.83 | 40.25 | 949.89 |
| Online tree 96, packed Metal | 2.23 | 2.70 | 34.82 |
| Recovered flat 96, packed Metal | 1.43 | 1.52 | 18.46 |
| Recovered tree 96, packed Metal | 1.19 | 1.58 | 18.37 |
| Dense 768 | 2.10 | 4.28 | 24.71 |
| Previous joint8 768, eager MPS | 4.01 | 7.82 | 50.27 |
| Previous joint8 768, packed Metal | 2.77 | 9.42 | 35.77 |
| Fixed tree 768, eager MPS | 30.08 | 37.67 | 684.72 |
| Fixed tree 768, packed Metal | 2.78 | 9.47 | 35.33 |
| Fixed tree 768, dense export | 1.95 | 4.28 | 24.47 |

The [Metal implementation](KERNEL.md) combines all projections to rank space in one dispatch and all expansions, leaf blocks and bias in another. For blocks alone it needs one dispatch. We kept ranks unpadded for the full models. Packed state retained the same number of stored scalars. GPU and dense-export logits on the timing batch were within $2.01\times10^{-5}$ of each model's CPU predictions. All timed paths agreed with their own CPU model on the 32 generated IDs for the sampled prompt.

The packed tree avoids a severe eager MPS slowdown. Its size varies with the layout. For example the three eager width-768 fixed tree generation medians were 115, 732 and 685 ms. Replacing the sibling swap by a cached index in a separate seed-35 online probe left single-forward latency near 52 ms in both cases. That probe ran during other CPU work. We have no definitive attribution for the eager slowdown. The packed width-768 tree still loses to dense MPS. The recovered width-96 tree, which has no learned rotation, showed a smaller GPU latency than dense on the single forward and generation here. Running that same recovered model on CPU was faster again. Measure the target batch and hardware before choosing a backend.

Full samples and numerical checks for [35](results/speed-35.json), [58](results/speed-58.json) and [81](results/speed-81.json) include dense exports. The [projection microbenchmark](KERNEL.md) measures a different workload.

## Replay

Assignment `codex/vela-rank-tree` starts at `4139cae1322ade352f797564576cad01268fa247`. The two unmerged earlier studies are used as versioned local dependencies. The previous rank-lm reference is `b249d1df5fb11008b97d0c00c938408926daefe1`, the common-basis adapter is `4cabf3e359b24008bb8935ffc655c00d9058c332`. The core wheel installs separately. No Lean changes or proof claims.

From this directory, `python3 -B -m examples.report` checks and summarizes the recorded data without training or installing PyTorch. For a full replay use the sibling checkouts at the specified commits. If their ignored wheels or checkpoints are absent, build the two wheels and follow the previous rank-lm `FINDINGS.md` replay first. It supplies the pinned corpus, the reference checkpoints and the prior run logs. Existing local data were reused here.

~~~sh
previous=../../../../witt-vela-rank-lm/research/chapter20/rank-lm
common=../../../../witt-vela-common-basis/research/chapter20/common-basis
python3 -m pip wheel --no-deps -w "$common/dist" "$common"
python3 -m pip wheel --no-deps -w "$previous/dist" "$previous"
python3 -m pip install "$common"/dist/wittcommon-0.1.0-py3-none-any.whl "$previous"/dist/wittrank-0.1.0-py3-none-any.whl '.[replay]'
mkdir -p dist results
cp "$previous/dist/shakespeare.txt" "$previous/dist/dense-35.pt" "$previous/dist/joint8-35.pt" dist/
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.baselines --previous "$previous"
python3 -B -m examples.train
python3 -B -m examples.train --wide
python3 -B -m examples.fit --checkpoints "$previous/dist"
python3 -B -m examples.recover --checkpoints "$previous/dist"
python3 -B -m examples.large
python3 -B -m examples.demo "What is thy name?"
for seed in 35 58 81
do
    python3 -B -m examples.speed --previous "$previous" --seed "$seed"
done
python3 -B -m examples.report --verify
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
~~~

Keep Python assertions enabled. Training overwrites its corresponding result files and local checkpoints. The recorded timings used Apple GPU access. On other machines the speed script records CPU results only. Run `python3 -B -m examples.kernel` separately on a compatible Apple GPU. Keep other heavy work idle for timing. The optional `--verify` flag reloads all 51 training checkpoints and recomputes both held-out scores. The baseline checker independently evaluates float64 log probabilities from float32 logits, while the training harness uses float32 cross-entropy. Rounding differences at this precision are expected.
