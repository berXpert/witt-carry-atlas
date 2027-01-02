# Frozen Qwen3 with a trainable vocabulary correction

Both local 4B models supported a small, reproducible transfer experiment. On the larger sample, fitting 45,312 parameters reduced test perplexity by **5.74%** for Instruct and **6.65%** for Thinking compared with the frozen model. That was the simplest fixed rank-16 head. Its edge over the moving heads was small. The first sample suggested that pairwise rotations helped. That ordering did not repeat.

[Feature extraction](examples/qwen_cache.py) · [Training](examples/qwen.py) · [Likelihood utility](wittmove/subset.py) · [Score replay](examples/report.py)

## Test perplexity on raw text

Each entry is mean per-seed perplexity, using the checkpoint with the lowest validation loss among steps 8, 16, …, 80. For the frozen row there is one measurement per model and sample. Lower is better. Compare methods within a column. No chat template or reasoning prompt was used.

| Trainable correction | First Instruct | First Thinking | Repeat Instruct | Repeat Thinking |
|---|---:|---:|---:|---:|
| None | 48.017 | 54.915 | 52.665 | 59.290 |
| Dense | 52.600 | 58.518 | 57.854 | 64.162 |
| Rank 16, fixed | 46.488 | 52.385 | **49.643** | **55.346** |
| One gradient basis | 46.328 | 52.157 | 49.682 | 55.471 |
| Full adaptive basis | 46.357 | 52.273 | 50.140 | 56.049 |
| Pairwise | **46.219** | **52.042** | 49.684 | 55.449 |
| Scaling only | 46.295 | 52.120 | 49.654 | 55.437 |

On the first three seeds pairwise beat one-time axes on both models every time. On six additional seeds and disjoint text it did so 2/6 and 3/6 times. All low-rank adapters in the repeat reached their best validation checkpoint at step 80. Keeping the endpoint gives exactly the same low-rank results. The dense correction used 655,616 parameters. With this shared rate it often made predictions worse, including on validation. We did not tune its rate separately. A deployment decision should include leaving the readout unchanged.

## What was computed

The installed Ollama manifests for `qwen3:4b-instruct-2507-q4_K_M` and `qwen3:4b` identify Qwen3 4B Instruct 2507 and Thinking 2507 here. The script resolves each model blob read-only and checks size. The GGUF metadata and manifest digests are in the [Instruct](results/qwen-cache-repeat-instruct.json) and [Thinking](results/qwen-cache-repeat-thinking.json) records. Other installations may map these tags differently. The experiment used [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) 0.3.38 on Metal directly. The installed models and Ollama service configuration remain unchanged.

The 36-block network is frozen. Two passes give the native 2,560-dimensional last hidden state and all 151,936 next-token logits for each context. The follow-up extraction took 97.8 and 95.2 seconds respectively, on a shared host. We RMS-normalize hidden states and learn additive corrections only for the 256 most common **training** targets. In the second test, 1,678 of 2,848 targets were in that set. Every target counts.

For untouched vocabulary entries, save their log-sum-exp `L`. For the corrected logits use `z_S + delta`. Cross entropy on `[z_S + delta, L]` is exact for any selected target. For every other target y, score the final bucket and add the constant `L - z_y`. This recovers the full softmax likelihood and its gradient in delta even when the target falls outside S. The cache computes the equivalent offset by subtracting the reduced zero-correction loss from the native loss, and checks the partition function. [Tests](tests/test_transport.py) compare losses and gradients to explicit dense softmax with unsorted selected columns. The shortcut requires a frozen complement and does not remove the original model's vocabulary projection.

## Samples and training

* Use the same Tiny Shakespeare 90/5/5 splits as nanochat. Initially choose 24/6/8 evenly spread 320-character windows, with 2,032/530/737 scored next tokens. Reset between windows and omit each first token. The follow-up selects 96/24/32 windows on a 320-character grid, excluding any overlap with the original starts within 319 characters. This gives 8,181/2,164/2,848 targets. Verify native tokenization round trips. The repeated sample changes data and seeds together.
* Sample 64 cached rows with replacement for 80 AdamW updates, peak and constant rate 0.0005, norm clip 1, default weight decay 0.01. Start dense weights and bias at zero. The low-rank input factor is Gaussian scaled by reciprocal square root of width and its output and bias start at zero. All low-rank arms share the first 16 updates. At that point restart AdamW for all methods, and when specified use 12 extra training batches for one-time axes. Full adaptive changes are checked every 16 steps, pairwise and scaling every four. Changes after step 80 cannot influence the learning trajectory. All logged boundary checks on 16 training examples required maximum absolute change below 0.0001.
* First seeds 35, 58, 81. Repeat seeds 104, 127, 150, 173, 196, 219. Draw with seed + 1,000 and calibrate with seed + 12,000. The task is short-context adaptation to a literary domain. Shared test windows across seeds, possible pretraining familiarity, and a small number of excerpts limit generalization. We measured neither conversation quality nor end-to-end training or generation speed.

## Replay

`python3 -B -m examples.report --only qwen` needs only standard Python. It reports both validation-selected and final-step results. The optional extraction assumes matching local model files, the pinned source text and a compatible llama.cpp build. Hidden states, original weights and derived adapters are excluded from the distribution.

~~~sh
python3 -m pip install llama-cpp-python==0.3.38 --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/metal
python3 -B -m examples.qwen_cache
python3 -B -m examples.qwen
python3 -B -m examples.qwen_cache --replication
python3 -B -m examples.qwen --replication
~~~
