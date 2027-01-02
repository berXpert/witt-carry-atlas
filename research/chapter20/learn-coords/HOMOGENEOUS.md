# Can a different scaling help conventional dense nanochat?

[Reusable function](wittlearn/homogeneous.py) · [Paired experiment](examples/homogeneous.py) · [First-step check](examples/homogeneous_probe.py) · [Tests](tests/test_homogeneous.py) · [Raw records](results/)

**Choosing each unit's scale to predict progress on a different training batch lowered mean dense test perplexity from 6.34596 to 6.34030 across six initializations.** This is a small 0.089% difference, at unchanged parameter count. The direction held on five of six seeds. Minimizing batch-gradient sensitivity slightly worsened test perplexity. Reassigning those same scales at random within each layer put the mean back at 6.34582. The learned assignment beat the permutation on five seeds.

## Which coordinates can change without changing logits?

The [pinned nanochat MLP](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) has the form B f(Ax), with bias-free linear maps and f(z) = ReLU(z)². For a coordinatewise activation with f(tz) = tᵖ f(z) for t > 0, we may multiply a row of A by t and its partner column of B by t⁻ᵖ. This preserves the entire function in real arithmetic. In this model p = 2. The change uses no extra model weights and requires no new inference code. The optimizer sees different partial derivatives. A fixed step in the scaled A row acts like a step of size 1/t in the original coordinates, while the matching B column gets a multiplier tᵖ.

~~~python
import torch
from torch import nn
from wittlearn.homogeneous import reparameterize_mlp_

class Square(nn.Module):
    def forward(self,x):
        return x.square()

torch.manual_seed(35)
model = nn.Sequential(nn.Linear(12,24,bias=False),nn.ReLU(),Square(),
                      nn.Linear(24,8,bias=False)).eval()
x = torch.randn(16,12)
before = model(x).detach()
change = reparameterize_mlp_(
    model, [("0","3")], degree=2, objective="sensitivity",
    calibration=[torch.randn(16,12) for _ in range(8)],
    loss=lambda net,b:net(b).square().mean(),
)
torch.testing.assert_close(model(x),before)
print(change.before,change.after)
optimizer = torch.optim.AdamW(model.parameters(),lr=.001)
~~~

The function updates a deterministic CPU model in place. The caller supplies compatible pairs and the activation degree. Use only when the first output has no other consumers and the intervening map is coordinatewise positive homogeneous. GELU, SiLU and normalizing or mixing across hidden units generally invalidate this shortcut. Apply before creating a fresh optimizer. The operation leaves existing gradients and optimizer state untouched. Existing optimizer state generally belongs to the previous coordinates.

## Three automatic criteria

Each criterion searches one scale per hidden unit in [1/√2, √2]. This bounds the equivalent step multiplier on the outgoing weights between one half and two. The default bound is adjustable.

* **weights** minimizes the paired squared norms. With L and R the squared incoming row and outgoing column norms, minimize L t² + R t⁻²ᵖ. The solution before clipping is (p R/L)^(1/(2p+2)).
* **sensitivity** minimizes the mean squared gradient norm over the paired parameters on supplied batches. The incoming and outgoing derivatives transform by 1/t and tᵖ. With L and R now the mean squared norms of these gradients, minimize L/t² + R t²ᵖ. The solution before clipping is (L/(p R))^(1/(2p+2)). This measures first-order sensitivity to isotropic parameter perturbations. AdamW updates need not follow that noise model.
* **alignment** estimates the first-order improvement on one batch after a normalized update based on the other batches. For each held-out batch k, compute the inner product between its gradient and the sign of the sum of the other batch gradients. Average these for each row and column to get L and R. A positive rescaling preserves signs. Maximize L/t + R tᵖ by checking both boundaries, the identity, and the interior stationary point when both coefficients are negative. The first AdamW gradient update from zero state resembles a sign step. This objective omits epsilon, weight decay and second-order effects, and ignores the later evolution of moments. It caches one set of paired gradients per batch.

If either energy vanishes, the norm-based policies leave that unit unchanged. The alignment criterion resolves ties in favor of the identity where possible. The source computes these criteria by analytic minimization or maximization. The [tests](tests/test_homogeneous.py) independently recompute the objectives from transformed parameters and fresh derivatives on a small network, check finite precision agreement, zero components, interval boundaries, invalid inputs and degree-one activations.

## Matched dense experiment

We loaded the earlier study's dense checkpoint after 900 AdamW updates for each seed. Each of four blocks contains 768 hidden MLP units, giving 3,072 independent choices. The width is 192 and all 1,819,522 trainable parameters are retained. The three rules, degree and bound were fixed before running the six seeds. After observing early results, we added a permutation control. With seed + 36,000 we randomly reassigned the alignment scales among units in each layer, leaving the complete scale distribution per layer fixed. This is a follow-up check. The first group is 35, 58 and 81. The second is 104, 127 and 150, held back from the first group's analysis. All six initializations and dense controls already existed from the prior study. They share one 65-character Tiny Shakespeare corpus with a contiguous 90/5/5 split.

The two gradient policies use eight training batches of 16 windows apiece, sampled with replacement using seed + 16,000. Each input is 63 characters long. The objective is mean cross entropy on the last 32 predictions. A further 16 training windows check logit preservation independently. No validation or test targets participate in coordinate selection. The weight criterion uses no calibration batches. After the transformation we follow the earlier 300-update continuation with a fresh AdamW, seed + 8,000, clipping at one, weight decay .01 and base learning rate .001 with 40-step warmup and cosine decay. The [earlier dense controls](results/homogeneous-history.json) preserve data and revision identifiers and training window hashes, which we compare for each run. The [shared model runner](examples/model.py) scores 55,712 held-out characters per split. Each number is an arithmetic mean of per-seed character perplexities. Lower is better.

| Choice | First three test | Held-back three test | Six-seed test | Six-seed valid | Lower test PPL than dense | Median setup |
|---|---:|---:|---:|---:|---:|---:|
| Conventional dense | 6.34071 | 6.35121 | 6.34596 | 5.85600 | — | — |
| Weight norm | 6.33971 | 6.34910 | 6.34440 | 5.85422 | 5 / 6 | 6.28 ms |
| Gradient sensitivity | 6.34188 | 6.35344 | 6.34766 | 5.85508 | 1 / 6 | 286 ms |
| Cross-batch alignment | 6.33185 | 6.34875 | 6.34030 | 5.85259 | 5 / 6 | 616 ms |
| Permuted alignment | 6.34043 | 6.35121 | 6.34582 | 5.85358 | 4 / 6 | 520 ms |

The alignment run preserved starting logits to within 2.57 × 10⁻⁷ relative Euclidean error on the independent check. After 300 further updates the paired test perplexity differences were −0.01059, −0.00888, −0.00712, −0.00221, +0.00039 and −0.00558. Mean improvements shrank from 0.00886 to 0.00247 between groups. Each validation perplexity moved down slightly. The much cheaper weight criterion came close to alignment on the second group of three, and also improved test perplexity for five of six initializations. The setup timings include the coordinate selection and application, excluding data loading and the independent output check. They are measured once per seed with other jobs on the host. The shuffled run also copies the original model. It ran later with different contention, which can explain its lower median setup cost. The parameter count and operations per forward are unchanged.

The calibration score for alignment rose from 7.04 to 13.62 on average. The sensitivity rule reduced the measured quantity from 0.05662 to 0.05211. These objectives refer only to the paired MLP weights. A decrease in one objective is no general performance guarantee. With a single corpus, three policies and six seeds, these numbers are exploratory. A larger trial with held-out tasks would be needed to show reliable benefit.

## How well does the first update predict later training?

The [probe](examples/homogeneous_probe.py) uses a new set of eight training batches, seed + 26,000. We hold out each batch in turn and average gradients on the other seven. Starting from the same transformed weights each time, we take one actual AdamW step across the whole network with clipping at one, learning rate .001/40 and weight decay .01. We measure how far cross entropy drops on the held-back batch. These virtual steps do not affect the 300-update runs and use a larger effective training batch than those runs. There are eight folds for each of six seeds. Folds share data within a seed.

[Fresh-batch measurements](results/homogeneous-probe.json) are averaged across the six seed means. The first two columns use only the paired MLP weights. The loss change includes every trainable parameter.

| Choice | Squared gradient norm | Alignment score | Loss decrease, nats per character | Relative change in decrease |
|---|---:|---:|---:|---:|
| Conventional dense | 0.05506 | 6.182 | 0.00034549 | — |
| Weight norm | 0.05896 | 6.459 | 0.00035192 | +1.86% |
| Gradient sensitivity | 0.05188 | 5.885 | 0.00033858 | −2.00% |
| Cross-batch alignment | 0.09418 | 7.669 | 0.00038016 | +10.04% |
| Permuted alignment | 0.08854 | 7.101 | 0.00036668 | +6.13% |

The alignment choice increased the one-step loss decrease over dense on every seed. The shuffled version also improved this immediate metric on every seed, yet almost all its average 300-update test gain disappeared. The gradient-sensitivity proxy fell on new data while the one-step improvement shrank. These observations help distinguish local progress, robustness to parameter noise and longer-horizon quality. A 10% change in the first-step loss decrease does not establish faster training or 10% better final perplexity.

## Replay

Assignment base `7c91cbed57000bd261484ec819092edbd95a63ec`. Prior checkpoint and control source `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d` on `codex/vela-tree-planner`. Apple M1 Pro, float32 CPU, one thread for this study, Python 3.12.13, PyTorch 2.14.1. Other studies ran concurrently. Use the package environment and `dist/upstream` with the pinned nanochat source at `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`, the matching Tiny Shakespeare at `dist/shakespeare.txt` and the six step-900 dense checkpoints at `dist/scale-900-{seed}.pt`. The previous study's `examples.scale_prefix` can regenerate them. Replaying trials replaces the corresponding result files.

~~~sh
python3 -B -m examples.homogeneous_report
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_homogeneous.py -v
python3 -B -m examples.homogeneous
python3 -B -m examples.homogeneous_probe
python3 -B -m examples.homogeneous_report
~~~

The report uses the standard library and included records only. To refresh historical controls in a sibling checkout, pass `--history` to the experiment before replaying it.
