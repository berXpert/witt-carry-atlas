# A small upstream nanochat experiment

**The fitted projections ran inside the upstream GPT.** We trained the [karpathy/nanochat GPT implementation](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) at pinned commit `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`. [Experiment](examples/nano.py) · [seed 35](results/nano-35.json) · [58](results/nano-58.json) · [81](results/nano-81.json).

This was a decoder-only character model on CPU. We used the upstream GPT forward, attention fallback, feed-forward modules and initialization. Our own harness supplies the corpus, optimizer, evaluation and replacements. It uses two blocks, width 96, four query and four key/value heads, full causal attention, 64 positions and 65 characters. It does not exercise a published checkpoint, chat tuning, the standard tokenizer, Muon, mixed precision, distributed training, Flash Attention or KV-cache serving. The results allow comparisons within this pilot. The encoder-decoder uses different computation.

## Protocol

Each seed used a 900-update dense run. We observed the inputs and outputs of six maps per block, namely Q, K, V, attention output, MLP expansion and MLP reduction. The regression used no original projection weights. Embeddings, readout, value-embedding gates, residual and other parameters stay in place. We fit affine low-rank maps with [the observation library](OBSERVE.md) on 256 training windows. On 32 more training windows we measured the change in output distributions for one replacement at a time. We used 24 candidate ranks per layer, 4 through 96 in steps of four, and jointly allocated half the projection weights' scalar count including new biases. Sensitivity evaluation used 288 candidate forwards plus the reference.

Both continuations used a new AdamW optimizer for 300 updates on matching windows. Batch size 16, gradient clipping at one, decay 0.01, a 40-step linear warmup multiplied by a cosine schedule with peak scales 0.003 and 0.001 for the two phases. The input has a 32-character prefix and 31 teacher-forced continuation characters. Loss is restricted to the final 32 predictions. Sampling seeds are the model seed plus 1,000 for initial training, plus 4,000 for calibration and plus 8,000 for continuation. The pinned English character corpus and contiguous 90/5/5 split match the encoder-decoder study. Each validation and test evaluation scores 55,712 labels.

| Model | Parameters | Mean validation PPL | Mean test PPL | Batch 16 CPU |
|---|---:|---:|---:|---:|
| Dense at 900 | 239,982 | 6.6855 | 6.9873 | 3.762 ms |
| Replaced immediately | 129,198 | 6.8139 | 7.1162 | 4.018 ms |
| Dense at 1,200 | 239,982 | 6.4519 | 6.7657 | 3.816 ms |
| Fitted at 1,200 | 129,198 | 6.6279 | 6.8789 | 4.011 ms |

Means cover seeds 35, 58 and 81. The timings use one PyTorch CPU thread with one warmup, then nine calls per seed and the median of seed medians. All 63 input positions are processed. The final fitted model used 46.2% fewer trainable scalars with 1.67% higher mean perplexity and about 5% more inference time. All three fitted runs trailed the dense continuations in test perplexity. Fit and search cost are additional. Generation is often repetitive. The seed-35 replay matched test scores and checked the reloaded logits exactly.

## Running the demo

Use the bundled `dist/nano-35.pt` after installing the wheels. The upstream sources are separate. From this directory, point PYTHONPATH at a checkout containing the pinned `nanochat` package. One option is to check out [the pinned revision](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd) in `dist/upstream`. The local study used its original `__init__.py`, `common.py`, `optim.py`, `flash_attention.py` and `gpt.py` under `dist/upstream/nanochat`.

~~~sh
export NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1
export PYTHONPATH=.:dist/upstream
python3 -B -m examples.nano --prompt "What is thy name?"
~~~

To train and benchmark instead, provide the pinned corpus at `dist/shakespeare.txt` and run `python3 -B -m examples.nano`. Training writes the checkpoints, checks their logits on reload and updates the JSON records. This uses local CPU resources and no external model API.
