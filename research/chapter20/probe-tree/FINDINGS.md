# Which products reveal a hidden hierarchy?

**The symmetric case gave the clearest practical win.** A function evaluated a hidden linear map on vectors of length 1,048,576. We recovered its shuffled groups, leaf width, interaction directions and coefficients using 197–199 forward vectors. That count includes five verification vectors. With symmetry enforced, its trainable state occupied **94 MiB**. The corresponding full float32 array would occupy **4 TiB**. We never allocated that array.

This is a conditional result on three generated operators. Each has a balanced binary tree, a common unknown permutation on both axes, generic rank-one blocks between siblings and dense leaves. The fit saw the width, the product callback and the symmetry declaration. The wide results describe the cost of acquiring an operator with this structure. They give no speedup or exponent for arbitrary dense matrix multiplication.

The [API guide](README.md) shows which solver fits each kind of access. [Mixed ranks from entries](ENTRIES.md), [known partitions and kernels](PEEL.md) and [changing Transformer groups](REWIRE.md) give the separate controls. [Recompute these tables](examples/report.py) from the saved data.

## Product experiments

The prior shared-order entry study and our general rank-one trials use the same generator and shuffle protocol. The new symmetric arm ties the two directions and averages each diagonal leaf with its transpose. We withhold the tree, leaf size and all factors. Each row summarizes seeds 35, 58, 81. Setup is the median of discovery plus that fit including verification, excluding generation of the product service. Errors are the largest relative Euclidean errors rounded to three significant figures over 15 fresh Gaussian probes per method and width. Stored state includes permutations. Times are single-thread Apple silicon CPU measurements.

| Width | Access and fitted representation | Forward vectors | Transpose vectors | Setup | State | Product | Worst error |
|---:|---|---:|---:|---:|---:|---:|---:|
| 4,096 | General, forward only | 2,150–2,153 | 0 | 0.332 s | 0.438 MiB | 0.228 ms | 1.60e−7 |
| 4,096 | General with adjoint | 102–105 | 25 | 0.048 s | 0.438 MiB | 0.228 ms | 1.94e−7 |
| 4,096 | Symmetric, tied | 127–130 | 0 | 0.047 s | 0.242 MiB | 0.184 ms | 1.03e−7 |
| 65,536 | Symmetric, tied | 162–165 | 0 | 0.875 s | 4.875 MiB | 1.490 ms | 1.10e−7 |
| 1,048,576 | General with adjoint | 166–170 | 33 | 22.48 s | 176 MiB | 30.95 ms | 2.88e−7 |
| 1,048,576 | Symmetric, independent storage | 197–199 | 0 | 22.24 s | 176 MiB | 30.84 ms | 1.23e−7 |
| 1,048,576 | **Symmetric, tied** | **197–199** | **0** | **22.25 s** | **94 MiB** | **26.68 ms** | **1.20e−7** |

[Runner](examples/products.py) · [symmetric seed 35](results/products-1048576-symmetric-35.json) · [seed 58](results/products-1048576-symmetric-58.json) · [seed 81](results/products-1048576-symmetric-81.json) · [general example](results/products-1048576-square-58.json). The two symmetric fits reuse one discovery plan and use matched fitting and verification probes. Each row counts the discovery cost once. The benchmark charges individual vectors, including repeated or unsuccessful probes. A batch may cover several vectors. A single probe returns a million scalars here. At 199 probes that is about 209 million output scalars, plus the inputs. The test service operates in double precision with float32 source coefficients promoted to double. The returned model uses float32.

**Previous comparison.** The earlier `witthier` common-order method with inferred depth used 157,286,400 scalar entry requests (0.01431%), 4.63 s of setup, 176 MiB of state and 31.01 ms per product. See `learn-tree/SKETCH.md` at the commit below. Those historical timings use a different access service. Selected entries are attractive where available. Direct product access matters when the operator is an opaque routine. None of the large experiments times a dense matrix.

**Storage arithmetic.** Each million-wide trial found all 262,142 non-root groups, up to swaps within siblings and permutations within leaves. The 17 levels hold two vectors per directed interaction in the ordinary representation. Total coefficient storage is 136 MiB across levels plus 32 MiB in leaves. Add 8 MiB for the int64 permutation to get 176 MiB. This explains the earlier roughly 25,000× coefficient-only ratio (23,831× including the permutation). [Sharing each interaction](wittprobe/symmetric.py) stores one vector per child, 68 MiB, and the 36 free scalars of each symmetric 8 by 8 leaf, 18 MiB. With the same permutation, 94 MiB is **44,620× smaller than full dense storage**, or about 22,310× smaller than a packed dense triangle. These figures exclude the reference, allocator, nonpersistent leaf indexing table, optimizer, work arrays and discovery plan. The plan alone occupied 144 MiB. The timing includes unpacking the tiny leaves. Tying keeps the map symmetric during later optimization.

## Why structure and values have different costs

The Chapter 20 partner tests motivate asking which actions distinguish two candidates. Here a query returns a real vector. An order can be identifiable while many choices of input coefficients still agree with all observed products.

**Find groups and incoming directions.** At a node take the first three local columns. Two pivots must lie in the same half. On every row of the other half their responses are proportional. Under generic nonzero factors, that ratio identifies exactly half the rows. One of the two central order statistics of the ratios has that value. We try each pair, require a gap in the sorted proportionality residuals and check pivot membership. A column on each side gives the opposite incoming direction. If all three pivots sit on one side, add a pivot across the inferred cut. This assumes no accidental competing proportionalities. A level with no valid splits ends depth discovery. Inconsistent partial levels raise an error.

**Share probes across nodes.** At depth d there are 2^d nodes. Group consecutive nodes into runs of length 2^b, exciting one common offset per run. Within each run the inactive half sees its own incoming direction from the active half and d−b known directions shared with the active node. Solve for these coefficients by QR on inactive rows. Subtract just the d−b common terms from the active response. It now contains a local column, since no other node in that run was excited. Repeat for the other offsets. This is conditional on the restricted directions being independent. The [implementation](wittprobe/forward.py) chooses the smallest run with at least 2(d−b+1)+2 inactive coordinates, or probes each node separately. It samples at most 3(d−b)+10 inactive rows per run. All directions are permuted as the tree is refined.

**Fit values with an adjoint or symmetry.** Each column lies in a known space of dimension leaf width plus depth. Its own leaf supplies coordinate axes. Each sibling along its path supplies one known direction with disjoint support. Apply the transpose to Gaussian vectors, using the forward product itself for symmetric operators. The resulting observations are linear equations for each column. Inputs within one leaf share a design matrix. The [batched QR fit](wittprobe/fit.py) uses eight extra rows. At the largest width that gives 8 + 17 + 8 = 33 probes after discovery. Independent Gaussian tests of the final stored model reject relative errors over 1e−5 by default. These randomized checks do not certify a worst-case norm.

**General forward-only limit.** Fix the query transcript of a deterministic algorithm on one such nonsymmetric matrix. With fewer than n/2 queries, the restrictions of the inputs to the left half cannot span it. Choose a nonzero vector perpendicular to every restriction. Add a small multiple to the input factor of the block going from left to right, leaving its output factor fixed. This preserves rank one and every observed product. Inductively even adaptive queries have the same transcript. The matrices differ on another input. The same argument applies after fixing random coins, as a limit on uniform exact identification for that transcript. It does not bound typical approximate error or establish a randomized average-case lower bound.

Our forward-only fit uses n/2 **additional** probes for depth at least two. Excite one coordinate in each half simultaneously. On the untouched quarter of either half, the output combines the top incoming direction with one nested direction. Project off the latter and solve for the top amplitude, assuming independence. Remove that term to separate both columns. Each remaining sibling coefficient follows by taking a dot product with its unit direction. For one level the fallback uses all n columns. Workspace is batched, but vector traffic is quadratic. We stopped this arm at 4,096. At a million it would need 524,288 extra probes. The large nonsymmetric demonstration uses the adjoint explicitly.

**Numerical failures.** Rare near-zero responses in the simultaneous probe calculation spoiled otherwise clean splits. We added an absolute floor of 1e−5 times the local maximum scale to the relative residual denominator. A remaining failure at node width 64 on the million-wide general seed 58 led to retries with three isolated probes per ambiguous node, limited to at most 16 nodes and half the level. Retries are counted. Weak or repeated directions, unequal trees, noisy responses or a different permutation per axis can defeat this solver. A false symmetry declaration and a wrong transpose both failed verification in the [independent dense tests](tests/test_products.py).

### Related work

Reconstructing structured matrices with carefully chosen product probes is established work. See [Halikias and Townsend on structured matrix recovery](https://arxiv.org/abs/2212.09841) and [near-optimal hierarchical approximation from products](https://arxiv.org/abs/2407.04686) for projection and robust peeling approaches. The empirical question here adds a hidden common permutation to the product interface. We make no priority claim or transfer of published approximation guarantees to this partition search.

## Discovering variable ranks

**Hidden order, symmetric products only.** [blind_symmetric](wittprobe/blind.py) combines the entry study's rank-deficient panels with product peeling. We supply leaf size eight and a cap of four. The solver starts with the whole set of labels. At each level it randomly selects up to 4(cap + 1) + 8 pivot coordinates per node, using one probe per pivot position across all nodes. Subtract interactions already recovered at coarser levels. Each remaining response provides a local column and symmetry provides the corresponding row. These are internal strips with no entry callback.

Sample 2(cap + 1) pivots from each strip. Find a balanced panel cut with deficient cross matrices. A spanning cross determines the factors by a truncated SVD and pseudoinverse, and projection residuals classify the other labels. Validate balanced membership and the entire sampled off-diagonal strip. Up to 96 panels can be tried per node. A preliminary width-16,384 trial exhausted the search at a node of width 128. We allow two additional strip draws per failed level and count all draws. Finally eight simultaneous probes fill the leaves and five check the padded model. The benchmark checks five further independent vectors against the compact model, outside the acquisition budget.

| Width | Forward vectors in seed order | Setup incl. compaction | Compact state | Product | Worst compact error |
|---:|---|---:|---:|---:|---:|
| 512 | 169 / 169 / 169 | 0.077 s | 0.084 MiB | 0.207 ms | 2.77e−7 |
| 4,096 | 253 / 253 / 253 | 0.571 s | 0.903 MiB | 0.481 ms | 5.58e−7 |
| 16,384 | 309 / 337 / 309 | 2.44 s | 4.243 MiB | 1.073 ms | 5.39e−7 |
| 65,536 | 421 / 393 / 421 | 11.56 s | 19.438 MiB | 3.449 ms | 4.79e−7 |

The [generator and checks](examples/blind.py) used ranks 2, 3 and 4 at the first three levels, then drew each pair's rank uniformly from 1 through 4. All groups and ranks matched the reference in all 12 trials, including [16,382 non-root groups per trial at the largest width](results/blind-65536.json). When the tree is unknown, panel enumeration grows combinatorially. The code caps this mode at eight and requires a smaller rank cap than the leaf width. Generic, well-conditioned, nonzero interactions matter. This does not solve unrestricted rank or noisy discovery.

**Other access models.** These tests use different planted operators, so query counts should be read within each row.

| Interface | Largest test | Outcome |
|---|---:|---|
| [Selected entries, directed ranks](ENTRIES.md) | 131,072 | Recovered 32,766 groups and ranks 1–4 per trial with a median 0.568% of dense scalar requests. Compact state 41.36 MiB. At 0.1% RMS noise all controls rejected. |
| [Known order, symmetric products](PEEL.md) | 65,536 | Recovered all ranks 0–6 in 191 forward vectors. Tied variable ranks saved memory and ran slower than the original padded tree. |
| [Known order, forward and adjoint](PEEL.md) | 65,536 | All directed ranks recovered in 216–220 forward and 146–151 transpose vectors. |
| [Known order, inverse-distance kernel](results/peel-kernels.json) | 8,192 | No planted tree. The tight fit reached 1.57e−9 worst relative error. At seed 35 the maximum rank per level fell from 20 to 11. |

For the same inverse-distance kernel at width 4,096, dense PyTorch took 5.03 ms, the fitted tree 0.875 ms and the original FFT 0.077 ms. Keep the FFT when its shift-invariant structure is available. The value of this library is recovering a reusable representation from restricted access. Check fit cost and the speed of the original service before replacing it.

## Can compact training discover a better grouping?

**Fixed interleaving is the practical choice in this study.** Train all 1,200 steps with compact weights. Distribute each leaf's outputs across attention heads and mix expansion groups at feed-forward reduction. The [training study](REWIRE.md) includes 57 runs, testing gradient proposals, random proposals, blind swaps, retraining in learned orders and fixed layouts. The interleaved layout scored best on mean validation perplexity (7.8053) and beat contiguous and shuffled initialization on test in all three paired trials. Random proposals chosen by training loss added 172 forwards and slightly worsened mean test perplexity. Starting over in that learned order reached 8.1189 after a second training run. We keep exchange learning opt-in.

Tiny Shakespeare, 65 characters, contiguous 90/5/5 split. Width 96, four heads, one encoder and one decoder layer. Each seed saw 614,400 training targets with identical draw hashes. Test perplexity is the arithmetic mean across three seeds, each scoring 55,712 characters. Lower is better. Each row covers 1,200 optimizer updates, with different calibration and search overhead. Results are exploratory on one corpus. The small models can repeat text.

| Model | State bytes | Test PPL | CPU batch 16 | Apple GPU batch 16 | CPU generate 32 |
|---|---:|---:|---:|---:|---:|
| Conventional dense PyTorch | 819,716 | **7.8770** | **1.476 ms** | **1.423 ms** | **4.108 ms** |
| Previous flat joint8 | 358,980 | 8.2703 | 3.390 ms | 2.563 ms | 7.299 ms |
| Previous online ranks | 358,980 | 8.3160 | 4.465 ms | 2.670 ms | 13.467 ms |
| Previous 900 dense + 300 compact | 358,916 | 7.9843 | 3.909 ms | 1.939 ms | 10.623 ms |
| Direct contiguous | 358,916 | 8.3741 | 4.146 ms | 1.980 ms | 10.655 ms |
| **Direct interleaved** | **358,916** | **8.1269** | **4.011 ms** | **1.899 ms** | **10.647 ms** |
| Interleaved, loss-gated random swaps | 358,916 | 8.1565 | 3.995 ms | 1.866 ms | 10.596 ms |

[Timing code](examples/speed.py) · [all 21 re-scored checkpoints and raw samples](results/speed.json). Batch 16 means a 32-character source and 32 teacher-forced targets per example. Generation uses one source and a cached greedy decoder. CPU uses one thread. GPU uses MPS for dense and the prior packed Metal kernels for compact paths. Timings exclude loading, packing and transfers. Two warmups precede nine rotating timed calls per workload, synchronizing the GPU before and after each. We take the median of the three seed medians. Maximum absolute logit discrepancy across evaluated alternatives was under 1.4e−5 and no greedy IDs changed on the timing input. Sample times are machine-specific. Other work on the host may affect measurements, particularly matrix fitting and training.

The direct interleaved model used 56.2% fewer stored bytes than dense and had 3.2% higher perplexity. It outperformed our earlier two direct compact models on quality. The prior dense-first procedure retained better quality with the same final state. At this scale dense PyTorch still wins on speed. Materializing the interleaved model as dense weights for CPU serving gave 1.463 ms for batch 16 and 4.116 ms for generation, at the cost of the expanded representation. Compact storage does not imply a lower training peak or inference latency.

## Replay

Assignment `codex/vela-probe-tree`, integrated starting point `origin/main` at `4139cae1322ade352f797564576cad01268fa247`. This extension uses the following version 0.1.0 research wheels as explicit dependencies. Their studies are in separate worktrees. The present branch contains no merge of those histories and no Lean changes. The mathematical arguments are conditional. Measurements are finite checks.

| Package | Source branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |

Python 3.12.13, NumPy 2.5.4, PyTorch 2.14.1 on arm64 macOS. The summary needs only the standard library. The demo bundle includes all four research wheels and two seed-35 compact checkpoints. For source replay, use the sibling layout below and generate the older wheels and checkpoints via the corresponding FINDINGS.md if absent. Tiny Shakespeare SHA-256 `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. Leave Python assertions on. From this package directory in an activated environment, run

~~~sh
python3 -B -m examples.report
lm=../../../../witt-vela-rank-lm/research/chapter20/rank-lm
tree=../../../../witt-vela-rank-tree/research/chapter20/rank-tree
prev=../../../../witt-vela-learn-tree/research/chapter20/learn-tree
python3 -m pip install "$lm"/dist/wittrank-0.1.0-py3-none-any.whl "$tree"/dist/witttree-0.1.0-py3-none-any.whl "$prev"/dist/witthier-0.1.0-py3-none-any.whl '.[lm]'
mkdir -p dist results
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo --mixed
python3 -B -m examples.products
python3 -B -m examples.blind
python3 -B -m examples.entries
python3 -B -m examples.peel
python3 -B -m examples.peel_kernels
cp "$tree/dist/shakespeare.txt" dist/
python3 -B -m examples.rewire
python3 -B -m examples.rewire --family flat --names static interleave interleave_random
python3 -B -m examples.rewire_report --checkpoints
python3 -B -m examples.speed
python3 -B -m examples.report
python3 -B -m examples.demo --prompt "What is thy name?"
bash ../run.sh quick
python3 -m pip wheel --no-deps -w dist .
python3 -B -m examples.bundle
~~~

Replay rewrites JSON records and generates local checkpoints. The full models for `examples.speed` need the previous studies' checkpoints. Use `--cpu-only` to skip GPU timings. The peak-memory experiments use the Unix resource module. Use `examples.products --widths 256 4096` for a small run. In large runs the general forward-only fit is automatically omitted above width 4,096. Products are still used to find its groups at all sizes.

The highest-priority follow-up is testing unknown-order recovery on noisy operators with ground-truth error budgets. Until then, use a trusted order with `peel` for approximate problems and reject a fit if fresh outputs or the target workload disagree.
