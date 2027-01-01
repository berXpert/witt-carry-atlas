# Compression with 1,200 total optimizer updates

The selected hierarchy reached **7.9843 mean test perplexity** with the same number of gradient updates as the conventional width-96 model (7.8770). It beat the previous compact flat model (8.2703) and the paired fixed tree (8.0132) on all three test runs. The difference from the fixed tree is small. Most of the gain over the flat model was already present in the fixed-tree procedure.

| Width 96 | Updates | Mean valid | Test 35 | Test 58 | Test 81 | Mean test | Test accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Previous dense | 1,200 | 7.5130 | 7.9145 | 7.8208 | 7.8956 | 7.8770 | 39.81% |
| Previous flat joint8 | 1,200 | 7.9631 | 8.2002 | 8.1594 | 8.4514 | 8.2703 | 38.26% |
| Dense with optimizer restart | 900 + 300 | 7.4830 | 7.8758 | 7.8059 | 7.8572 | 7.8463 | 39.96% |
| Fixed tree with activation fitting | 900 + 300 | 7.6922 | 8.0185 | 8.0168 | 8.0042 | 8.0132 | 39.23% |
| Selected tree with activation fitting | 900 + 300 | 7.6602 | 8.0057 | 7.9508 | 7.9964 | 7.9843 | 39.39% |
| Continued dense, extra budget | 1,200 + 300 | 7.3054 | 7.6674 | 7.5784 | 7.7106 | 7.6522 | 40.56% |

Entries except accuracy are character perplexity on Tiny Shakespeare. Each split scores 55,712 characters per seed. The 900 + 300 dense restart also improved on uninterrupted dense, so the restarted dense control gives the fairest estimate of the quality cost of compression. Selected compression raised perplexity by 0.1380 relative to that control and reduced coefficient and index storage by 56.2%. Compared with the fixed tree, the selected model improved test perplexity by 0.0128, 0.0660 and 0.0079. With three seeds the size of that advantage is uncertain.

## What is held constant

1. Start fresh on each seed. Train dense for 900 updates, following the first 900 learning rates from the original 1,200-step schedule. Batch size is 16, with 32 source and 32 continuation characters. Sampling uses a dedicated generator seeded with 1000 plus the model seed.
2. Collect uncentered activation moments on eight batches of 32 training windows sampled with seed 9000 plus the model seed. Neither validation nor test input enters fitting. Group counts are (8, 4, 4, 8, 2) for every seed, and ranks are (0, 0, 18, 0, 18). These are shared design choices from the previous studies. No 1,200-step checkpoint is used for fitting. Each compressed model uses activation-aware fitting in fixed coordinates or selects between fixed and discovered coordinates per projection on calibration error. The selected model changed 29 of 30 possible projection orders over the three seeds.
3. Fork the dense, fixed and selected models from that same 900-step state. All three get a fresh AdamW and the same sequence of the remaining 300 training draws. Their rates are the 300-step recovery schedule with peak 0.001. Both phases use weight decay 0.01, global gradient clipping at 1 and 50 warmup steps. All three trajectories use 614,400 training targets. Their actual source-plus-target stream hashes match the earlier checksums for all seeds. The first nine logged training losses also match the earlier dense runs to six decimal places.
4. Independently load the earlier uninterrupted dense and joint8 models, rescore both splits and check them against their logs. Run another 300 updates on that original dense model with the earlier additional stream (seed 8000 plus the model seed). The resulting 1,500-step scores reproduced the earlier continuation log to within 0.00001.

**Equal updates do not imply equal compute.** Both compressed variants spend 900 updates training dense, then incur calibration, fitting and, for selection, search costs. A compact model trained from scratch has different compute and memory requirements. The calibration forward passes see an additional 256 sampled training windows without gradient updates. Stored coefficients plus indices total 358,916 bytes (87,425 float32 parameters and 9,216 int32 index bytes), versus 358,980 bytes for joint8 and 819,716 bytes for dense. The fixed variant also stores its identity maps here. Sizes exclude temporary workspaces, optimizer state, checkpoint metadata and caches.

## Replay

The [experiment](examples/equal_steps.py) uses the same corpus and sibling study files as the main benchmark. The [seed 35](results/equal_steps-35.json), [seed 58](results/equal_steps-58.json) and [seed 81](results/equal_steps-81.json) results include changed projections, trace values, stream fingerprints, parameter counts and split metrics. The trained model files are written under `dist/equal-{method}-{seed}.pt`. Use `HierarchyLM.load` for fixed and select, and `LanguageModel.load` for dense and dense1500. Each fresh checkpoint was reloaded and checked against its in-memory logits before scoring.

~~~sh
python3 -B -m examples.equal_steps
~~~

Base `4139cae1322ade352f797564576cad01268fa247`, CPU float32, one PyTorch thread per seed. Seeds ran concurrently. These are finite language-model measurements.
