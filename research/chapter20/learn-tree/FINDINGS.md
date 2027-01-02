# Discovering the hierarchy

**A million-wide operator can reveal its own tree.** We scrambled both axes, withheld the depth, and supplied only an entry-reading function and the width. For the previous rank-one sibling family, the solver recovered all 262,142 non-root groups on each axis in three trials. Its fitted representation took 184 MiB including indices versus 4 TiB dense. This is the strongest result of the investigation.

**On language weights, learning the groups and fitting the activations helped more than optimizing the entire tree.** At an equal 1,200 optimizer updates, the selected compact model reached 7.984 test perplexity with 56.2% less stored state than dense. With 1,500 updates, fitted global and hierarchical corrections were nearly tied. PyTorch dense execution remained faster at this width.

[Library and examples](README.md) · [Entry solver](SKETCH.md) · [Noise](ROBUST.md) · [Activation-aware fitting](ACTIVATION.md) · [Equal updates](EQUAL.md) · [Attention](ATTENTION.md)

## Recovering a tree from entries

The Chapter 20 motivation is to find which distinctions matter when two objects interact. Here, coordinates that send proportional responses to a common group reveal a partition. In a rank-one rectangle the ratio of two rows is constant over the opposite columns. Three row probes suffice to find a pair on the same side of a balanced binary split when rows and columns share labels. Additional column probes check that witness. With independent permutations we instead use five pivots per axis and match the two discovered splits. Repeating this procedure also finds where splitting stops.

At width 1,048,576 the previous [structured family](SKETCH.md#measurements) has 17 levels and dense leaves of width eight. Medians over three seeds follow. Requests include repeats and fitting. Both solver timings exclude constructing the hidden reference.

| Information given | Requested fraction of dense entry count | Discovery + fit | Matvec | Stored state |
|---|---:|---:|---:|---:|
| Original factors in known order | — | — | 28.27 ms | 168 MiB |
| Shared shuffle, depth unknown | 0.01431% | 4.63 s | 31.01 ms | 176 MiB |
| Independent shuffles, depth unknown | 0.02117% | 9.56 s | 31.76 ms | 184 MiB |

The final row is a **22,795-fold storage reduction**. On 15 fresh input vectors the worst relative Euclidean error was below 0.0000007. The roughly 25,000-fold figure in the previous study counted coefficients alone. The new rows include one or two int64 permutations. The independent-order benchmark process peaked at 1.49 GiB including the hidden source, query service and temporary arrays. Some timing runs overlapped other host work. No 4 TiB dense array was built or timed.

These are controlled recoveries of a structured family. The solver assumes balanced partitions with generic rank-one interactions between siblings, and random entry access. The callback has the hidden parameters so it can synthesize a requested entry. The solver receives no factors or labels. A black box that only multiplies vectors would require another approach. The result says nothing about the exponent of general dense matrix multiplication.

**Noise boundary.** The exact solver failed at 0.1% additive noise in the small controls. The separate [robust estimator](ROBUST.md) recovered all 254 groups through 5% noise on six width-1,024 examples, using a known leaf size and a common order. At 1% noise it visited 17.3% of unique entries and achieved 0.366% mean clean-output error. At 10% noise it recovered all groups on three seeds and average product error reached 11.46%. We did not test million-wide noisy recovery.

## Discovering a tree in a dense weight

Ordinary trained weights lack exact proportionality. The [dense discovery routine](witthier/search.py) can handle different input and output dimensions. The user specifies a power-of-two number of leaves and a rank budget. All additional choices use the weight or training activations. A learned tree is a pair of channel permutations, interpreted as nested equal-size intervals.

1. Sum squared weights over stacked parts such as QKV. For a balanced split, assign signs −1 or +1 to rows and columns. The sum of weights retained on the same side equals half the total affinity plus half the bilinear form of those signs against the affinity matrix.
2. Center row and column offsets, then initialize from up to four right singular directions and 12 random directions. Alternate exact balanced assignments on each axis for up to 16 iterations. Recurse on the paired children.
3. Improve leaf membership with at most six sweeps over pairs of leaves, exchanging rows and columns only when the in-leaf affinity increases. This step and the initial grouping are heuristic.
4. For fixed paired leaves, enumerate balanced sibling topologies through eight leaves. Child flips are equivalent, leaving 1, 3 and 315 alternatives at two, four and eight leaves. For each level, one additional rank buys one direction in every directed sibling rectangle. Its saved squared error is the sum of the corresponding squared singular values. Its cost is input width plus stacked output width, independent of level. Since the rectangles are disjoint, taking the best marginal gains gives the optimal level ranks for each topology. Cache spectra by subsets of leaves. Select the topology with greatest total saved energy.
5. Gather inputs into tree order before applying the compact layer, then restore output order. This preserves native channel semantics, including attention heads and split calls for query and key/value. Any bias is applied in native order.

The topology optimum concerns squared weight error for the given leaves, fixed rank budget and one common rank per level. It excludes arbitrary groupings, activation loss and global factors. For larger leaf counts the code keeps the recursive order after the leaf exchanges. Fitting uses a dense weight and offline CPU SVDs. Use the entry solver above for the enormous structured case.

### Hidden rectangular matrices

The [blind experiment](examples/partitions.py) independently scrambles 128 inputs and 96 outputs per part with eight leaves and planted ranks (2,1,1). We tested one and three stacked parts and seeds 35, 58 and 81. The [24 records](results/partitions.json) give relative Frobenius errors, order controls and exact group counts.

* At unit-variance leaves and sibling-entry standard deviation 0.04, all six trials recovered all groups. Shuffled fits had errors 0.825–0.884. The recursive leaf order left 0.064–0.076. Topology search brought the predicted SVD residual below $6\times10^{-17}$. The tests also check the actual reconstructed QKV weight.
* Adding independent Gaussian noise of standard deviation 0.01 retained every group, with residual 0.0247–0.0259. Increasing the sibling standard deviation to 0.32 instead made single-part grouping fail on all three examples. The three-part weights still recovered exactly to roundoff.
* On independent Gaussian weights, residuals stayed above 0.79. No general compression guarantee follows from optimizing the order.

## Transformer protocol

Tiny Shakespeare with the earlier contiguous 90/5/5 split, 65 characters, one encoder layer and one decoder layer, width 96, four heads, 32 past characters and 32 causal predictions. All results report arithmetic means over seeds 35, 58 and 81. Each split scores the same 55,712 labels per seed. Lower character perplexity is better. See the [full quality records](results/quality.json), [equal-update checks](EQUAL.md) and [table generator](examples/report.py). These are exploratory results from one short corpus. The greedy examples can be repetitive.

### Equal total updates

| 1,200 updates | Stored bytes | Test PPL |
|---|---:|---:|
| Previous dense | 819,716 | 7.8770 |
| Previous flat joint8 | 358,980 | 8.2703 |
| Dense with optimizer restart at 900 | 819,716 | **7.8463** |
| Fixed hierarchy with calibration | 358,916 | 8.0132 |
| Selected hierarchy with calibration | 358,916 | **7.9843** |

The final three rows share the first 900 dense updates. We branched into three models, reset AdamW and used exactly the original last 300 training draws. All sample hashes matched. The selected hierarchy beat the fixed one on all three seeds, with mean gain 0.029. Its gap to the restarted dense control was 0.138. It has 87,425 float32 parameters plus 9,216 bytes of index vectors. Storage excludes temporary buffers, optimizer state and checkpoint serialization. Compression adds 256 training-only calibration windows and fitting costs. Equal update counts do not imply equal compute.

### Compressing a trained checkpoint

The following experiment starts from each earlier 1,200-step dense checkpoint. It uses 300 extra updates, 153,600 targets per model, with identical training streams seeded at 8000 plus the model seed. AdamW, batch 16, 50-step warmup to 0.001, cosine decay, weight decay 0.01 and gradient clipping at 1 match the earlier recovery. The [new runner](examples/train.py) captures layer inputs from 256 training windows with seed 9000 plus the model seed. It averages the two calls to the cross-attention QKV layer by sample count. The separate [activation study](ACTIVATION.md) uses a different calibration stream and weights the three parts equally for that layer.

The earlier validation-selected groups are (8,8,4,4,2) at seed 35 and (8,4,4,8,2) otherwise. Module rank budgets are (0,0,20,0,20), in encoder attention, encoder feed-forward, decoder self-attention, decoder cross-attention and decoder feed-forward order. This tuning cost is inherited. Only decoder self-attention has both a positive budget and more than two groups. The experiment therefore gives a stronger test of leaf discovery than deeper topology. No held-out labels are used by the new search or regressions.

| Method | Immediately after fit | Valid after recovery | Test after recovery |
|---|---:|---:|---:|
| Dense continued | 7.8770 | 7.3054 | **7.6522** |
| Previous flat | 9.2198 | 7.6359 | 7.9088 |
| Previous fixed tree | 9.8739 | 7.6972 | 7.9603 |
| Random order tree | 9.8308 | 7.6563 | 7.9440 |
| Discovered leaves, recursive order | 9.6018 | 7.6205 | 7.9080 |
| Discovered tree, optimized topology | 9.6285 | 7.6131 | 7.9029 |
| Fixed tree, activation fit | 8.2945 | 7.5122 | 7.8320 |
| Random order, activation fit | 8.2440 | 7.4810 | 7.7872 |
| Learned leaves, activation fit | 8.2305 | 7.4625 | 7.7713 |
| Learned tree, activation fit | 8.2357 | 7.4737 | 7.7797 |
| Selected tree, activation fit | 8.2200 | 7.4601 | **7.7690** |
| Search four-leaf topologies by calibration | 8.2506 | 7.4707 | 7.7824 |
| Add global candidates to that search | 8.2506 | 7.4707 | 7.7824 |
| Fixed flat, activation fit | 8.2056 | 7.4876 | 7.7938 |
| Learned groups and flat, activation fit | 8.1997 | **7.4434** | **7.7664** |
| Selected tree, equal bytes | 8.3171 | 7.4885 | 7.7870 |
| Add global and topology choices, equal bytes | 8.3066 | 7.4910 | 7.7900 |

The original fixed tree reproduced the prior scores. Standard new models cost 89,729 parameters plus 9,216 bytes of permutation metadata, totaling 368,132 bytes. The previous recovery models took 358,916 bytes. Reducing the two active budgets to 18 pays for the indices exactly. The equal-byte selected tree improved on both previous recovery models on every seed. The learned flat and selected tree results at equal parameter count differ by 0.0026 PPL. Their ordering changed across seeds. Neither has a convincing edge.

**What helped?** The largest change came from replacing weight error with regularized output regression. In an isolated test, held-out relative output error fell from 0.4875 to 0.3188 even as weight error increased. The `select` policy keeps the better of the original and discovered order on unregularized calibration output error for each layer. For a stronger control the [flat fitter](witthier/flat.py) uses the same second moments, alternating a global low-rank SVD in whitened coordinates and free-block regressions for four sweeps. The `task` policy also compares the three four-leaf trees, and `auto` additionally admits global factors. At the standard budget it selected sibling corrections for all positive-rank maps. Its slightly lower relative calibration error (0.2842 vs 0.2844 for select) failed to translate into better language predictions. Choosing projections independently ignores errors propagated from earlier layers.

During development a stacked QKV row-order error in the new flat control produced anomalously high perplexity. We fixed the conversion from grouped rows to part-first order, added a direct matrix check to every flat fit plus a separate QKV test, and reran all affected experiments. The table contains the corrected runs.

## Dynamic source attention

The [routing study](ATTENTION.md) keeps causal decoder self-attention exact. Each head and query can open selected eight-token blocks in the encoder and cross-attention. Unopened blocks contribute means weighted by their size. The salient variant also checks a large-norm key in each block. It helps when a strong individual match is hidden by the mean.

| Selected tree at 358,916 bytes | Scores per window | Test PPL |
|---|---:|---:|
| Full attention | 10,304 | 7.7870 |
| Open one fixed block | 5,184 | 7.8599 |
| Open one dynamically | 5,184 | 7.8157 |
| Dynamic with salient-key check | 6,208 | 7.8003 |
| Open two dynamically | 7,232 | 7.7950 |

The salient policy reduced logical score count by 39.8% and cost 0.0133 PPL in this experiment. It still increased wall time. An isolated 4,096-token synthetic head showed a speed benefit for dynamic selection but substantial errors on random inputs. Long-context language quality remains untested.

## End-to-end speed

Milliseconds on Apple silicon, float32, one CPU thread. Medians of the three seed medians. Each timing used two warmups and nine calls in rotated order, synchronizing MPS on both sides. Forward 1 and 16 are complete encoder-decoder passes on batches of that size. Generation includes encoding and 32 cached greedy steps. Inputs were already on device. [Measurements](results/latency.json) exclude fitting, model loading, packing and compilation.

| Model after 1,500 updates | CPU forward 1 | CPU forward 16 | CPU generate | GPU forward 1 | GPU forward 16 | GPU generate |
|---|---:|---:|---:|---:|---:|---:|
| Conventional dense | 0.320 | 1.458 | 3.97 | 1.386 | 1.411 | 20.70 |
| Previous recovered flat | 0.504 | 2.077 | 5.72 | 1.206 | 1.501 | 18.14 |
| Previous recovered tree | 0.672 | 2.450 | 8.51 | 1.211 | 1.590 | 18.13 |
| Learned groups and global factor | 0.692 | 3.412 | 7.76 | 1.487 | 1.797 | 22.41 |
| Selected tree, equal bytes | 0.834 | 3.767 | 10.05 | 1.486 | 1.880 | 22.43 |
| Same with dynamic attention | 1.036 | 4.885 | 12.12 | 2.353 | 3.466 | 35.00 |
| Same with salient-key attention | 1.077 | 5.083 | 12.63 | 2.587 | 3.805 | 38.69 |

GPU uses PyTorch MPS for dense and the previous packed Metal kernels inside the channel permutations for compact models. The largest absolute logit discrepancy from each corresponding CPU model was 0.000021 or less. All timed paths reproduced the 32 sampled greedy IDs of their corresponding CPU path. Folding the equal-byte model back into a dense CPU model gave 0.322 ms single forward and 3.96 ms generation. Use dense export when latency dominates and dense runtime storage is affordable.

## Replay

Branch `codex/vela-learn-tree`, base `4139cae1322ade352f797564576cad01268fa247`. This is a new package consuming the local research wheels from `codex/vela-rank-lm` at `b249d1df5fb11008b97d0c00c938408926daefe1` and `codex/vela-rank-tree` at `3c074ddab8530bd591bc597856fec50a51579f47`. Both are version 0.1.0. No changes to those branches or Lean files. All claims here are conditional arguments or finite experiments.

Python 3.12.13, NumPy 2.5.4, PyTorch 2.14.1. Use `python3 -B -m examples.report` to check and summarize the saved data with the standard library. For full replay start in the package directory. Build the prior wheels and regenerate their ignored checkpoints and pinned corpus using their FINDINGS.md files if missing. The Tiny Shakespeare checksum is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`.

~~~sh
tree=../../../../witt-vela-rank-tree/research/chapter20/rank-tree
lm=../../../../witt-vela-rank-lm/research/chapter20/rank-lm
python3 -m pip install "$tree"/dist/witttree-0.1.0-py3-none-any.whl "$lm"/dist/wittrank-0.1.0-py3-none-any.whl '.[lm]'
mkdir -p dist results
cp "$tree/dist/shakespeare.txt" dist/
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.partitions
python3 -B -m examples.sketch
python3 -B -m examples.sketch --infer
python3 -B -m examples.sketch --axes
python3 -B -m examples.robust
python3 -B -m examples.activation
python3 -B -m examples.train
python3 -B -m examples.equal_steps
python3 -B -m examples.attention
python3 -B -m examples.attention --probe
python3 -B -m examples.attention --salient
python3 -B -m examples.attention --speed
python3 -B -m examples.compare
python3 -B -m examples.compare --speed
python3 -B -m examples.report
python3 -B -m examples.demo --prompt "What is thy name?"
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
~~~

Leave Python assertions enabled. Replay writes result records and local checkpoints. The large benchmark uses the Unix resource module. On hosts without Metal compilation, the GPU test skips and the latency comparison records CPU results. The full-model speed study ran separately from the training jobs.
