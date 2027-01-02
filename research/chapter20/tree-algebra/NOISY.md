# Recovering a shuffled hierarchy from noisy entries

At 1% RMS additive noise the [new solver](wittalgebra/noisy.py) recovered all **3,066 hidden groups** across three width-4,096 examples and inferred 3,065 of the 3,066 directed ranks when given the noise level. The mean relative output error was **0.517% against the clean operator** and **1.116% against the observed operator**. This distinction matters when the perturbation represents real structure. We also tested estimating the noise from the same observations.

## Interface and assumptions

~~~python
import numpy as np
import torch
from wittalgebra.noisy import fit_noisy_ranked

def recover(matrix):
    # In production the reader can be a function computing selected entries.
    model = fit_noisy_ranked(lambda i, j: matrix[i, j], len(matrix), leaf=8,
                             max_rank=4, seed=35)
    print(model.requests, model.noise_sigma)
    print(model.inferred[2])  # rank entering each root child
    return model.compact()
~~~

Assume balanced binary groups, one hidden permutation common to both axes, known leaf width and generic interaction factors of ranks 1 to 4. Opposite directions may have different ranks. Supply a deterministic reader accepting broadcast NumPy indices and returning a real array of matching shape. The default pilot uses the first sampled rows and columns to estimate an absolute per-entry noise standard deviation. A known positive value can be passed as `sigma`. This is in the matrix's own units. In the 1% trials sigma was 0.01 times the clean RMS entry size.

The result is a trainable `wittprobe.RankedTree` compatible with a common-order `TreeProjection`. Each level has `max_rank` slots in the padded form. Call `.compact()` before further training to retain only the inferred active slots. The `requests` field counts scalar entries. The `attempts` field stores panel counts for the main cuts, excluding the separate pilot. A difficult split raises `ValueError`. A successful return does not establish accuracy. Check new outputs against the application before use.

## What changed

One wrong pair of labels can mimic extra rank. That ambiguity defeated the first noise-tolerant attempt even at 0.1% perturbation. Such a swap tends to insert one exceptional coordinate into each strip's singular subspace. Its statistical leverage is then near one in **both** incoming and outgoing directions. Correcting these swaps before descending was essential.

1. Start with a random permutation. At each node expose up to 48 rows and matching columns, reusing all earlier observations internal to that node. Each scalar is queried at most once per fit. When a node has 48 labels or fewer, its full internal matrix is now available. The solver works from strips, allocating dense blocks for individual leaves and a factor per rank slot. The dense test reference is external.
2. Sample 2(R+2) labels from the exposed set for rank cap R. Enumerate balanced panel cuts up to exchange, 462 at R=4. On each off-diagonal rectangle of shape a by b, try ranks k from zero to R. Use the minimum squared discarded singular energy plus a penalty of 2σ²k(a+b−k). Keep three cuts with least total cost. The penalty is a heuristic charging for fitted degrees of freedom.
3. For each proposal, project row and column observations onto opposite-side singular subspaces. Assign labels by sorting the difference of residual costs to enforce equal sides. Evaluate both directions on all exposed strips. Sum the squared loadings of each label over retained right singular vectors, once for each direction. If each half contains a label with combined score at least 1.78 out of two, try swapping the largest-scoring pair. Keep the exchange only when the penalized strip cost falls. Try up to three such repairs per refinement and three refinements. Require average penalized squared cost below 2σ² within 16 panels.
4. For automatic sigma, attempt a preliminary root split using 2%, 12%, then 30% of the sampled RMS as trial scales, with six panels each. For a successful cut, sum discarded energy after rank R across its strips and divide by the sum of (a−R)(b−R). Take the square root and require between 1e−12 and 0.25 times the sampled RMS. Refit using that estimate. A bad pilot can propagate down the tree.
5. Each directed interaction gets left and right bases from SVDs of its sampled columns and rows. Keep singular values above σ(√a+√b+1) in an a by b strip. Clamp the rank to [1,R] and take the smaller supported rank. When an entire block is exposed use its truncated SVD. Otherwise fit a core M between orthonormal bases U and V. With sampled rows D, columns C and corresponding restricted bases A and B, solve

$$
(A^T A)M + M(B^T B) = A^T D V + U^T C B.
$$

This minimizes the sum of squared residuals over both strips, counting overlapping cells twice. Diagonalize the two tiny Gram matrices independently and divide by the sums of eigenvalues. Reject denominators at most 1e−12. Factor M by SVD and absorb the factors into U and V. Fully observe diagonal leaves. No additional fit queries are needed.

## Measurements

The [benchmark](examples/noisy.py) reuses the prior mixed-rank generator with float32 factors and leaf width eight. Ranks are 2, 3 and 4 for the first three levels, then independent uniform draws from 1 to 4 in each direction. Seeds 35, 58 and 81 control the model. An independent permutation hides all labels. A fixed Gaussian matrix is rescaled to the desired Frobenius norm relative to the clean matrix, then added in float64. The reader always returns the same noisy observation for a given cell. Earlier studies used simpler exact mixed-rank and noisy rank-one methods. We repeated both on the same data where applicable.

The solver receives no labels. If a 48-probe fit raises, the benchmark attempts one full restart with 96 probes. The caller must request that restart explicitly. Counts and setup times include failed work. Columns below give arithmetic means of per-seed relative output errors pooled over 16 fresh Gaussian input vectors per seed. For incomplete rows, the errors use only successful fits. Input noise and errors are percentages.

| Width | Noise | Fits passing | Exact directed ranks on matched groups | Clean error | Noisy error |
|---:|---:|---:|---:|---:|---:|
| 512 | 0.1% | 3/3 | 378/378 | 0.0507% | 0.106% |
| 512 | 1% | 3/3 | 378/378 | 0.507% | 1.058% |
| 512 | 5% | 3/3 | 378/378 | 2.534% | 5.280% |
| 512 | 10% | 3/3 | 378/378 | 4.151% | 10.097% |
| 1,024 | 0.1% | 3/3 | 762/762 | 0.0524% | 0.110% |
| 1,024 | 1% | 3/3 | 762/762 | 0.524% | 1.095% |
| 1,024 | 5% | 3/3 | 762/762 | 2.619% | 5.469% |
| 1,024 | 10% | 3/3 | 762/762 | 4.718% | 10.674% |
| 4,096 | 1% | 3/3 | 3,065/3,066 | 0.517% | 1.116% |
| 4,096 | 5% | 2/3 | 2,044/2,044 | 2.583% | 5.552% |

[Width 512](results/noisy-512.json) · [1,024](results/noisy-1024.json) · [4,096](results/noisy-4096.json). These rows use known sigma. All passing runs matched every group. At 10% noise two width-512 fits and one width-1,024 fit needed the retry. At width 4,096 and 5% noise, seed 35 still rejected at node width 16 after the retry. At 1% noise, relative errors on completely unobserved clean entries averaged 1.103% at width 512 and 1.087% at width 1,024.

**Noise inferred from data.** Without supplying sigma, **28 of 30** mixed-rank fits passed across those widths after at most one retry. All nine trials at 1% succeeded, giving the same group and rank counts and predictions as the supplied-sigma runs. Estimated sigma at 1% was between 97.3% and 99.4% of the true value. At 5% noise, width 1,024 seed 81 overestimated it by 38% but still recovered the structure. In addition to the failed width-4,096 case, width 1,024 seed 58 rejected at 10%. At width 4,096 seed 58, 5% needed a retry. [Pilot records at 512](results/noisy-estimate-512.json), [1,024](results/noisy-estimate-1024.json) and [4,096](results/noisy-estimate-4096.json).

**Additional seeds.** We selected three further seeds (12, 47 and 92) after method development. In the [width-512 automatic trials](results/noisy-holdout-512.json), every group and rank matched in all 12 fits. Mean clean errors at 0.1%, 1%, 5% and 10% were 0.0497%, 0.497%, 2.243% and 4.953%. At 5% seed 47 used the retry.

## Cost and comparison

At 1% noise, automatic-sigma fits used the following resources. Times are medians over three seeds, in each case one warmup followed by the median of nine single-vector calls for the float32 product. For NumPy we use the native dense array and for PyTorch a contiguous dense tensor. The same observed matrix and vector define both. Setup includes ordering and fitting with query tracking. Model state includes permutation and index buffers. Times are host-specific, with other jobs sharing the host.

| Width | Entries observed | Fit time | Dense NumPy | Dense PyTorch | Padded tree | Compact tree |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 37.23% | 0.444 s | 0.0098 ms | 0.0088 ms | 0.128 ms | 0.216 ms |
| 1,024 | 23.20% | 0.938 s | 0.0341 ms | 0.0360 ms | 0.171 ms | 0.312 ms |
| 4,096 | 8.12% | 3.713 s | 2.861 ms | 2.860 ms | 0.356 ms | 0.539 ms |

At width 4,096 the padded tree used 1.28 MiB and the compact form a median 0.904 MiB, versus 64 MiB dense. The measured speed advantage at this size requires repeated use and acceptance of the approximation. Taking the setup time divided by the difference between dense and padded product times gives a rough crossover of 1,480 products if the dense operator is already available. This calculation excludes generation of the test matrix. The smaller sizes favored dense execution.

**Earlier solvers and controls.** At width 512, the preceding exact mixed-rank method recovered all clean cases in a median 0.052 s and rejected every 0.1% perturbation. The earlier noise-tolerant rank-one procedure reached 72.14% mean clean output error on mixed ranks at 1% noise. A dense PyTorch truncated SVD limited to the compact tree's state budget (median rank 21, all entries visible) had 87.55% error. Its median setup time was only 0.023 s and a product took 0.0042 ms. Its global rank budget severely limits accuracy on these locally structured operators.

On the earlier width-1,024 **rank-one** family, with cap one and known sigma, our solver and the earlier noise-tolerant procedure respectively attained mean clean errors of 0.313% and 0.370% at 1% noise. At 10% these became 3.11% and 12.06%. The earlier method missed 52 groups in one trial. It had a lower median setup time at 10% (0.431 versus 0.787 s) and sampled fewer distinct entries. Our 243,090 scalar requests were all distinct on the median case. The earlier 309,248 requests included repeats and about 181,000 distinct coordinates.

**Failure controls.** On width 512 at 1% perturbation, switching off the leverage repair led to rejection on every seed, as did a cap of three for the mixed family and unstructured Gaussian matrices with the same small supplied sigma. Overstating sigma by 25% preserved all ranks in these trials. Understating by 25% caused two rejections. The remaining case identified all groups but only 88 of 126 ranks. A low held-out error does not certify individual ranks. No evidence here establishes robustness to adversarial or correlated noise, severe ill-conditioning or unknown leaf size.

## Reproduction

Assignment base `4139cae1322ade352f797564576cad01268fa247`. See the main replay instructions for dependencies. Python 3.12.13, NumPy 2.5.4, PyTorch 2.14.1, CPU, one PyTorch thread. The [five tests](tests/test_noisy.py) check independent dense generation, masks and single reads, automatic pilot estimation, rank labels, unseen entries, gradients, compaction, leaves larger than the sample and rejection. The experiment seed for label and rank generation is the model seed plus 1,000. The discovery seed and held-out vector seed both use model seed plus 2,000 in separate NumPy and PyTorch generators. The perturbation generator uses plus 3,000. The clean comparison in the 0.1% control uses a clean reader and evaluates against both the clean and perturbed targets.

~~~sh
python3 -B -m unittest discover -s tests -p test_noisy.py -v
python3 -B -m examples.noisy
python3 -B -m examples.noisy --estimate
python3 -B -m examples.noisy --holdout
~~~

These are finite numerical experiments. No inference about performance at a million coordinates follows from this sweep.
