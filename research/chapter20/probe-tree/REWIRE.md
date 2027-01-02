# Compact training with changing coordinate groups

**The initial channel layout mattered more than online exchanges.** A deterministic interleaving trained directly in the earlier storage budget. It reached 8.127 test perplexity with tree factors. Learning additional exchanges by comparing their actual loss on a new training batch gave 8.156. The slightly better 8.119 result required retraining from scratch in the discovered order. None of these runs used pretrained weights.

## Mechanism

The [library](wittprobe/rewire.py) starts from grouped leaves and rank corrections. It never fits a dense teacher. Its two temporary initialization models both have compact projection weights. Only one model is optimized. The positional embeddings, normalization, input embedding and readout have the original sizes. All projection orders are integer buffers surrounding the trainable compact maps.

**Interleaving.** In a projection of width $n$ with $g$ groups, map slot $j$ to $(j\bmod g)(n/g)+\lfloor j/g\rfloor$. Use this rule for all QKV output permutations, shared across their three parts, and for both feed-forward reduction input permutations. At width 96, attention heads would otherwise each start from one or two leaf groups. The new layout gives every head access to all groups. Reduction blocks likewise mix hidden units from different expansion blocks. This rule is fixed before training. The stored coefficients, random initialization, layer shapes and index-vector size match the contiguous control.

**Learned exchanges.** Exchange two internal slots from different leaves of one projection. Either change which input channels occupy two internal slots, or change which native outputs read two internal slots. This affects leaf and low-rank paths together. Output swaps share the same permutation across Q, K and V. The indices change without moving any trainable coefficients. Adam moments and step counters stay attached to the original slots. The coefficients in those slots may acquire a different channel meaning. A swap can therefore disrupt a trained map.

**Gradient proposals.** For the internal activation matrix $Z$ and gradient $G$ of training loss with respect to $Z$, form $S=G^T Z$. Swapping columns $i$ and $j$ has first-order predicted improvement

$$S_{ii}+S_{jj}-S_{ij}-S_{ji}.$$

This follows by taking the negative inner product of the gradient with the proposed change to both columns. The hook on an internal tree's input or output aggregates these scores over the three preceding updates and all uses of a projection, including separately called Q, K and V paths. It treats the stacked output parts as additional samples. The controller keeps the best positive cross-leaf candidate per projection across both axes, then sorts the candidates globally. A single swap can be far outside the local linear regime. Three ungated proposals at each event substantially hurt performance.

**Loss gate.** Use exactly the next training minibatch before updating on it. Measure loss with unchanged coordinates, then with the top 1, 3 and 6 simultaneous changes. Commit the lowest-loss alternative only if it improves the original. The random-proposal control uses an independent CPU generator to sample an eligible pair per axis, then assigns random priorities instead of gradient scores. It still learns by exact loss selection. Its logged gain field is a random priority. A further blind control changes the same number of slots at each event using independently sampled pairs, with no loss gate. Replay initializes another training run in the final accepted layout. That experiment costs a full prior search run.

The scoring pass uses temporary square channel tables for input and output derivatives, totaling $\sum (i^2+o^2)$ scalars across observed projections of widths $i,o$. They persist over three updates and are discarded on proposal. These tables are training overhead. The method is intended for modest channel dimensions. Compact training here does not imply low peak memory for very wide channels. Gate evaluations use no gradients and assume a deterministic closure with no running-statistic or random-state changes.

## Paired language experiment

The [runner](examples/rewire.py) uses exactly the earlier 1,200-step source and target draw streams. Every run checks its complete SHA-256 stream against the previous reference. Tiny Shakespeare, seeds 35, 58 and 81, 32 input characters, 32 target characters, batch 16, 614,400 training targets. The encoder and decoder each have one layer with width 96 and four heads. We used AdamW with 0.01 weight decay, norm clipping at 1, 50 warmup steps to 0.003 and cosine decay to 0.0003. No dropout or additional examples. Each validation or test split contains 55,712 scored characters.

The fixed design shared with the previous 900 + 300 experiment uses group counts (8,4,4,8,2), budgets (0,0,18,0,18), and no learned rotation. Module order is encoder self-attention, encoder feed-forward, decoder self-attention, decoder cross-attention and decoder feed-forward. For the tree, split decoder self-attention ranks as 12 for exchanges between halves and 6 for exchanges between quarters. Feed-forward corrections use rank 18 across halves. These are design choices informed by earlier experiments. Layer weights start from scratch. The flat control uses one global rank-18 factor pair instead of sibling paths in each positive-rank projection. All new models have 87,425 trainable float32 parameters and 9,216 index bytes, totaling 358,916 bytes. Reported counts exclude optimizer state and temporary storage.

There are 43 decision points before updates 10 through 210 every 10, 225 through 600 every 25 and 650 through 900 every 50. Each gated run incurs 172 extra no-gradient forwards, on the same minibatches used for training. Thus equal updates do not imply equal work. Wall times in the records reflect concurrent runs and should not be used to compare inference performance. The shuffled start uses a different independent permutation per projection and axis. The deterministic interleaving and additional controls were exploratory follow-ups to the initial contiguous and shuffled comparisons. With three seeds on one corpus these are descriptive comparisons.

### Direct training results

Means of per-seed character perplexities, lower is better. The final column gives accepted exchanges in seeds 35 / 58 / 81. Replay runs begin with the final permutations and make no further changes.

| Factor family and start | Update policy | Validation | Test | Swaps |
|---|---|---:|---:|---|
| Tree, contiguous | Fixed | 8.0762 | 8.3741 | 0 |
| Tree, contiguous | Gradient, no gate | 8.9957 | 9.2201 | 129 / 129 / 129 |
| Tree, contiguous | Gradient, loss gate | 8.1778 | 8.4653 | 17 / 25 / 15 |
| Tree, contiguous | Replay gradient order | 8.0770 | 8.3676 | 0 |
| Tree, contiguous | Random, loss gate | 8.0786 | 8.3638 | 54 / 65 / 63 |
| Tree, contiguous | Replay random-gated order | 7.9876 | 8.3030 | 0 |
| Tree, shuffled | Fixed | 7.8831 | 8.2113 | 0 |
| Tree, shuffled | Gradient, loss gate | 7.9575 | 8.2788 | 15 / 22 / 16 |
| Tree, shuffled | Random, loss gate | 7.9358 | 8.2081 | 65 / 51 / 44 |
| Tree, shuffled | Blind, matched counts | 7.9182 | 8.2626 | 65 / 51 / 44 |
| Tree, shuffled | Replay random-gated order | 7.8876 | 8.1576 | 0 |
| Tree, interleaved | Fixed | **7.8053** | **8.1269** | 0 |
| Tree, interleaved | Gradient, loss gate | 7.8729 | 8.1920 | 16 / 17 / 25 |
| Tree, interleaved | Random, loss gate | 7.8665 | 8.1565 | 75 / 53 / 26 |
| Tree, interleaved | Blind, matched counts | 7.8680 | 8.1580 | 75 / 53 / 26 |
| Tree, interleaved | Replay random-gated order | 7.8308 | 8.1189 | 0 |
| Global, contiguous | Fixed | 8.1062 | 8.4193 | 0 |
| Global, interleaved | Fixed | 7.8139 | 8.1505 | 0 |
| Global, interleaved | Random, loss gate | 7.8363 | 8.1529 | 66 / 67 / 30 |

The **fixed interleaving** had the best mean validation result, used no trial forwards and scored 8.1296 / 8.2077 / 8.0434 on the test split. It beat its contiguous control and shuffled control on every seed. The global interleaved and sibling interleaved models were close. Dynamic proposals were less reliable, even with a strict loss gate. A short-term improvement on a minibatch need not improve future training. Blind count matching tracked random-gated performance closely for interleaving. Static replay can improve predictions but requires a second training run. We recommend static interleaving for this direct-training protocol and leave online rewiring experimental.

The earlier width-96 dense model scored 7.8770, flat joint8 8.2703 and online-rank tree 8.3160. The older dense-first protocol in the preceding study’s `learn-tree/EQUAL.md` used 900 dense and 300 compact updates to reach 7.9843 in the same 358,916 bytes. The present interleaving experiment used compact projections for all 1,200 updates. Its gap to dense was 0.250 and to the dense-first procedure 0.143. The earlier joint8 and online controls used 358,980 bytes and a validation-informed group allocation. The gate's extra evaluations and the dense-first model's training and calibration overhead are different costs.

## Usage

~~~python
import torch
from wittrank import Config
from wittprobe.rewire import compact_lm, Rewire

torch.manual_seed(35)
cfg = Config(groups=(8,4,4,8,2), rotation=1)
model = compact_lm(cfg, ({},{},{2:12,4:6},{},{2:18}), start="interleave")
controller = Rewire(model)
optimizer = torch.optim.AdamW(model.parameters(), lr=0.001)
~~~

For optional exchanges, wrap training forward and backward in `with controller.observe():`. Finish clipping and the usual AdamW step. On a subsequent training batch call `changes, info = controller.choose(loss)` with a callable computing its scalar loss, then perform the normal forward, backward and update on that batch. A CPU `torch.Generator` supplied as `random_generator` uses randomized proposals. Keep the decision between complete training steps. The [runner](examples/rewire.py) gives a complete loop and the [tests](tests/test_rewire.py) independently check the directional derivative, optimizer moments, interleaving, rollback and persistence.

## Replay

Base `4139cae1322ade352f797564576cad01268fa247`, previous `witttree` 0.1.0 at `3c074dda` and `witthier` 0.1.0 at `236f823a`. The corpus and rank-tree reference logs need to be available in the earlier sibling layout as in the main report. PyTorch 2.14.1 on CPU, one thread per seed. Training writes each checkpoint to `dist/rewire-{family}-{name}-{seed}.pt` and records scores, fingerprints, events and optimizer-step loss samples under [results](results/). Use `witthier.model.HierarchyLM.load(path)` to restore the current orders and learned weights. The runner reloads each model and compares its logits before scoring. The additional check reconstructs all final layouts using only initial permutations and exchange logs.

~~~sh
python3 -B -m unittest discover -s tests -p test_rewire.py -v
python3 -B -m examples.rewire
python3 -B -m examples.rewire --family flat --names static interleave interleave_random
python3 -B -m examples.rewire_report --checkpoints
~~~
