# Discovering different ranks in a known partition from products

**At width 65,536, 191 forward products recovered every sibling rank on three heterogeneous symmetric examples.** This includes four validation vectors. The old projection used 10,747,904 double coefficients. The new median was 3,334,048 plus about 55 KiB of index metadata. The price for this reduction on the tested CPU was a slower single product, 6.98 ms against 5.43 ms. There was no dense materialization on these runs.

The [solver](wittprobe/peel.py) needs known channel order and leaf width. It assumes a square real linear map with balanced binary subdivisions. Ranks may be different on *every* sibling rectangle, including zero, subject to a search cap. A symmetric operator needs only the forward map. For a general operator supply products with its transpose as well. The matrix has no obligation to be positive definite.

## Use

~~~python
import torch
from wittprobe.peel import peel

# Example service. The solver receives no matrix entries or kernel parameters.
n = 1024
d = torch.arange(n,dtype=torch.float64)
col = torch.exp(-d/16) + 0.25*torch.exp(-d/128)
spectrum = torch.fft.rfft(torch.cat((col,col.new_zeros(1),col[1:].flip(0))))
def apply(x):
    return torch.fft.irfft(torch.fft.rfft(x,n=2*n)*spectrum)[...,:n]

model = peel(apply,n,leaf=16,symmetric=True,max_rank=12,max_error=1e-7)
print(model.report["forward"],model.report["max_relative_error"])
print({h:max(profile) for h,profile in model.ranks.items()})
x = torch.randn(5,n,dtype=torch.float64)
torch.testing.assert_close(model(x),apply(x),atol=1e-7,rtol=1e-7)
padded = model.to_projection()
torch.testing.assert_close(model(x),padded(x))
~~~

Each callback takes CPU row batches of shape `[batch, width]`. Each row is an input vector. The forward callback computes `x @ A.T`. Use `peel(apply,n,leaf=16,adjoint=transpose_apply)` with a second callback computing `x @ A` for nonsymmetric problems. The fitting dtype defaults to float64. Keep the callback linear, deterministic and in the same dtype. The branch requiring symmetry must be requested explicitly. A callback can loop over vectors if it cannot batch them, at additional cost.

The returned `Peeled` module is trainable. It also implements `model(x,transpose=True)`. `model.ranks[h][i]` is the rank of the edge **sent** by child i at the level with h children. `model.save(path)` and `Peeled.load(path)` retain the variable shapes, buffers and original fit report. Statistics describe the fit before any later training. `model.to_projection()` makes an independent standard `witttree.TreeProjection` by padding each level to its maximum rank, still without building a dense weight. This enables prior execution backends such as `witttree.metal.pack(padded.float())` on supported Apple hardware. Exporting releases the weight-sharing constraint for future training. Metal performance was not measured here.

## Method

After recovering some of the coarsest sibling levels, subtract their responses from each new oracle product. With exact recovery the residual is block diagonal at the current parent scale. In each parent put independent Gaussian vectors on the even child and zero on the odd child. Read the residual response on the odd children. A single global probe yields all odd-output sibling products in parallel. No probe reads back an individual entry at a chosen pair.

Consider one such directed block B. Collect its samples as columns of $Y=B\Omega$. If the number of columns is at least its true rank, a Gaussian sketch spans its range with probability one for fixed B in exact arithmetic. Use a thin left basis Q of Y. Probe the transpose residual with Q on the output child, reading $B^\top Q$ on the input child. Then

$$
B = Q (B^\top Q)^\top.
$$

Apply a thin SVD to the second factor, truncate and split square roots of singular values across the two factors. In the symmetric case the forward residual itself computes this transpose product. The opposite sibling block is the transpose and reuses the factors. Otherwise repeat with the complementary input support for the other directed interactions. Peel the next level. A shared identity of width b across all leaves recovers the residual diagonal blocks with b final forward products. Symmetric leaves are averaged with their transposes.

The proof of exact recovery is an induction conditional on full range capture, correct ranks and symmetry when asserted. It assumes exact arithmetic. Kernel experiments below are finite checks. At one level, with q sample vectors and maximum detected rank r in a direction, the symmetric cost is q + r forward products. General operators pay q forward and r adjoint products **per direction**. The number of children does not enter the vector count. For bounded ranks, the number of probes grows logarithmically in the number of leaves. Sequential peeling revisits stored factors at each finer level, so reconstruction can cost more than a single tree application by an additional logarithmic factor or more as rank grows.

**Identifiability limit.** In the general directed case, suppose a deterministic procedure sees zero responses to fewer than half the width in forward queries. Their restrictions to the first half have a nonzero common orthogonal vector v. A root map sending the first half to the second with block $u v^\top$ and every other block zero generates the same transcript for any nonzero u. This also applies to a fixed realization of the queries. It prevents a uniform exact-recovery guarantee over all such matrices from those forward queries. It is not a randomized average-case lower bound. Transpose access or additional structure changes the problem.

### Rank and error controls

The default two oversampling slots start each direction with up to four random columns. Double the count while the largest estimated rank leaves fewer than two unused columns. Stop at child width or `max_rank + oversample`, whichever is smaller. The initial sampled singular values are divided by the square root of the probe count. The cutoff is the larger of `rtol` times the largest singular value in that rectangle and `atol` plus a roundoff guard. The guard is machine epsilon times $(24+16\sqrt n)$ times the maximum root-mean-square unpeeled response magnitude per probe for that parent over the current direction's batches. The exact projected singular values receive the same type of cutoff before capping their count. The reverse sweep uses the largest sampled rank in a direction, so smaller blocks may temporarily get padded directions. Same-rank blocks are then collected into compact batches.

The guard is heuristic. In a preliminary width-65,536 run, using child width alone in a smaller guard misclassified several zero-rank rectangles at the two finest levels through subtraction roundoff, even though relative output error was below $10^{-14}$. The reported runs use the revised guard. Very low-energy components can be dropped. The `over_cap` counts flag evidence of a cap violation during either estimation pass, subject to finite sampling. They do not certify a rank. The local relative cutoff is not a global approximation guarantee.

`report["forward"]` counts vectors, including validation. `fit_forward` excludes validation. `adjoint` counts transpose vectors. Keys ending in `_calls` count callback invocations. Default `verify=4` draws fresh Gaussian test probes and reports relative output error pooled over probes and the worst single-vector ratio. Pass `max_error` to raise on excess worst-case sampled error. These probes do not cover every possible input. Test the downstream distributions separately.

## Hidden heterogeneous ranks

[Benchmark](examples/peel.py) and [raw records](results/peel.json). Float64, one PyTorch CPU thread, seeds 35, 58, 81. The previous `witttree` layout generated Gaussian factors with six slots per edge and effective ranks from zero through six. We zeroed unused components and tied opposite factors in the symmetric examples. The first source per level had prescribed rank three at the root and six at finer splits. Leaf width was eight. The new solver was given a cap of ten, no rank labels, and independent probe seeds 2000 plus each model seed. We counted actual products and checked all directed ranks. Each run also checked five independent held-out vectors after fitting. Error is the maximum ratio of Euclidean norms of output difference to reference output across those vectors and seeds.

| Width | Mode | Forward vectors | Adjoint vectors | Median fit | Worst error |
|---:|---|---:|---:|---:|---:|
| 512 | Symmetric | 93 | 0 | 12.94 ms | 2.81e−15 |
| 512 | General | 104–108 | 62–63 | 22.39 ms | 2.63e−15 |
| 4,096 | Symmetric | 135 | 0 | 72.45 ms | 4.00e−15 |
| 4,096 | General | 152–156 | 96–103 | 137.13 ms | 3.75e−15 |
| 65,536 | Symmetric | 191 | 0 | 1.581 s | 7.55e−15 |
| 65,536 | General | 216–220 | 146–151 | 2.915 s | 5.15e−15 |

All 18 fits recovered every rank. At width 65,536 there were 16,382 directed sibling rectangles per trial. The symmetric callback saw 41 batches. Its median state size was about 25.5 MiB versus 32 GiB dense at float64. The general case used a median of 5,967,296 coefficients and roughly 110 KiB index buffers. The process including reference operators and scratch peaked at 572 MiB across the full sweep.

| Width 65,536 | New coefficients | Uniform rank per level with same symmetry treatment | Old six-slot coefficients | New matvec | Old matvec |
|---|---:|---:|---:|---:|---:|
| Symmetric | 3,334,048 | 5,439,488 | 10,747,904 | 6.98 ms | 5.43 ms |
| General | 5,967,296 | 10,747,904 | 10,747,904 | 6.68 ms | 5.52 ms |

The middle column is the calculated coefficient count at the maximum true rank of each level. Symmetry and rank heterogeneity both reduce storage. Gathering nonuniform buckets incurs time. Kernel times are medians of nine calls after one warmup, then medians across seeds. They exclude fit time and can be affected by other work on the host. The prior model uses one uniform width per level without symmetry tying. At width 512 we also gave the old optimal per-level SVD allocator the largest integer rank budget affordable from the new coefficient count, allowing a symmetry discount where applicable. Its mean relative matrix error was 18.86% symmetric and 18.48% general. Per-rectangle ranks fit these planted examples much better.

**Where it fails.** On symmetric width-512 controls a cap of two led to 73.2% mean relative output error, shuffled unknown coordinates to 188.6%, and an independent symmetric Gaussian matrix to 188.3%. Relative Gaussian matrix perturbations of 0.1% and 1% yielded about 0.309% and 3.086% prediction error against the perturbed operator. Looser relative thresholds 0.01 and 0.1 respectively saved coefficients but increased these errors to 0.575% and 6.914%. Inaccurate recovery at one level contaminates subsequent residuals. Use rejection on fresh products whenever the assumptions are uncertain.

## Distance kernels supplied only as products

The [separate kernel experiment](examples/peel_kernels.py) uses a symmetric Toeplitz convolution service implemented by an FFT circulant embedding. The solver receives only batched products, width and a chosen leaf size of 32. No tree factors were planted. The cap is 32. Let d be absolute index separation. The inverse kernel is $1/(1+d)$, Gaussian is $\exp(-(d/250)^2)$, single is $\exp(-d/32)$ and triple is $\exp(-d/2)+0.5\exp(-d/80)+0.2\exp(-d/500)$. The three seeds vary the probing vectors. The worst relative output errors cover 16 independent fresh vectors per seed. [Raw records](results/peel-kernels.json).

| Width | Kernel | rtol | Median forward vectors | Median coefficients | Worst error | Tree ms | FFT ms |
|---:|---|---:|---:|---:|---:|---:|---:|
| 4,096 | Inverse | 1e−9 | 300 | 539,520 | 1.69e−9 | 0.875 | 0.077 |
| 8,192 | Inverse | 1e−5 | 241 | 859,072 | 9.58e−6 | 1.72 | 0.161 |
| 8,192 | Inverse | 1e−9 | 351 | 1,246,720 | 1.57e−9 | 1.77 | 0.161 |
| 8,192 | Gaussian | 1e−5 | 146 | 554,240 | 2.92e−5 | 1.15 | 0.163 |
| 8,192 | Gaussian | 1e−9 | 202 | 737,536 | 4.23e−9 | 1.55 | 0.161 |
| 8,192 | Single | 1e−9 | 76 | 327,680 | 1.33e−15 | 0.743 | 0.161 |
| 8,192 | Triple | 1e−9 | 124 | 458,752 | 3.92e−15 | 0.958 | 0.161 |

The strongest test of numerical rank variation was the inverse kernel. At seed 35 and the tighter cutoff the maximum ranks across successive levels were 20, 19, 17, 16, 14, 13, 12 and 11. The rank estimates for the single and triple exponential kernels were one and three at every level. This is expected because each exponential separates into a product on disjoint ordered intervals.

At width 4,096, dense PyTorch took 5.03 ms for the inverse kernel against 0.875 ms for the tight tree. The specialized FFT was faster than either. The dense comparison explicitly formed the small matrix only after recovery and confirmed the oracle against it. Where the Toeplitz kernel is known and the FFT is available, use that specialized structure.

## Reproduction

From the package directory using the pinned dependencies and Python assertions enabled, run

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_peel.py -v
.venv/bin/python -B -m examples.peel
.venv/bin/python -B -m examples.peel_kernels
~~~

[Five tests](tests/test_peel.py) cover a separate dense construction, symmetric and directed ranks, probe counts, native and transposed outputs, zero and float32 cases, gradients, checkpoint reload, padded export and rejection controls. Assignment base `4139cae1322ade352f797564576cad01268fa247`. These are conditional derivations and finite checks.
