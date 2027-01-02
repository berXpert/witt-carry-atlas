# Correcting a structured solve with original products

**A fitted inverse can be useful even when the direct answer is inaccurate.** On a width-16,384 kernel with spatially varying amplitudes, a direct solve against the learned matrix left up to 8.29e−5 relative residual against the original function. Three applications of the same inverse interleaved with three original products reduced that residual to at most 1.57e−10. This method still needs the original product service. There is no dense matrix or constructed inverse in the large runs.

[Library](wittalgebra/iterative.py) · [Benchmark](examples/iterative.py) · [Saved cases and samples](results/iterative.json) · [Tests](tests/test_iterative.py)

## Usage

~~~python
import torch
from wittprobe import peel
from wittalgebra import factorize
from wittalgebra.iterative import refine, pcg

# Replace this symmetric product function with your own.
n = 1024
c = torch.exp(-(torch.arange(n, dtype=torch.float64)/32)**2)
s = torch.fft.rfft(torch.cat((c, c.new_zeros(1), c[1:].flip(0))))
def apply(x):
    return .01*x + torch.fft.irfft(s*torch.fft.rfft(x,n=2*n))[..., :n]

model = peel(apply, n, leaf=32, symmetric=True, max_rank=24, rtol=1e-7)
f = factorize(model)
b = torch.randn(n, dtype=torch.float64, generator=torch.Generator().manual_seed(35))
result = refine(apply, b, f.solve, rtol=1e-9)
assert result.converged
print(result.iterations, result.relative_residual)
other = pcg(apply, b, preconditioner=f.solve, rtol=1e-9)
assert other.converged
~~~

Both routines accept one real floating-point vector and optional starting vector `x0`. They return `IterativeResult` with the final vector `x`, flag `converged`, iteration and product counts, inverse calls and relative residual. The stopping threshold is max(atol, rtol times the norm of b). At zero b the reported residual is absolute. A limit hit can return a nonconverged answer. Check the flag. These inference routines run without autograd.

For a fixed approximate inverse M, `refine` starts by default at zero and uses

$$x_{k+1}=x_k+M(b-Ax_k).$$

The residual is multiplied by $I-AM$ in exact arithmetic. A norm strictly below one guarantees decay. An accurate product fit alone cannot ensure that bound. Refinement also accepts nonsymmetric problems, subject to the same convergence caveat. The default limit is eight. `pcg` needs a symmetric positive definite operator and a fixed SPD preconditioner. It checks positivity on visited directions, recomputes the original residual at candidate convergence and restarts if the recursive residual was misleading. The checks can detect some invalid problems and cannot certify definiteness. The default limit is the vector length.

## Benchmark

We used two synthetic kernels on ordered integer coordinates. Define $G_s(i,j)=\exp(-((i-j)/s)^2)$. Stationary means $G_{32}+0.01I$. Varying means

$$D_1 G_8 D_1+D_2 G_{64} D_2+0.01I,$$

where the diagonal entries at index i are $0.6+0.4\sin(2\pi i/257)$ and $0.6+0.4\cos(2\pi i/257)$. Both are SPD. The Gaussian matrix is a Gram matrix by expanding $\exp(2ij/s^2)$ in nonnegative powers of the outer product and scaling each axis by $\exp(-i^2/s^2)$. Diagonal congruences preserve positive semidefiniteness and the ridge supplies strict positivity. The varying kernel mixes two length scales, and is no longer Toeplitz. This is a test on analytic kernels with no planted tree. The coordinate order is known.

The earlier `wittprobe.peel` fits from torch FFT products alone using width, leaf size 32, rank cap 24, symmetry, local cutoff 1e−7 and four held-out vectors. The new `factorize` builds the direct hierarchical solve. Both the model and factor use float64. Each seed has an independent standard Gaussian right-hand side. The solver tolerance is 1e−9. We separately check the true residual against a SciPy FFT implementation on every answer. Each refinement step uses one original product and one approximate solve. PCG includes the verification product, for four products and three solves. All 18 main trials needed three iterations for both methods.

### Median milliseconds per right-hand side

| Kernel | n | Setup | Raw fit solve | Refinement | PCG | Torch CG | SciPy CG | SciPy CG + periodic FFT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stationary | 4,096 | 46.46 | 0.47 | 1.76 | 1.88 | 61.68 | 45.80 | 1.60 |
| Stationary | 8,192 | 106.11 | 1.00 | 3.94 | 3.93 | 156.45 | 116.83 | 3.45 |
| Stationary | 16,384 | 251.17 | 1.80 | 6.89 | 7.38 | 349.06 | 321.26 | 7.82 |
| Varying | 4,096 | 76.83 | 0.81 | 3.07 | 3.30 | 115.47 | 87.98 | 9.90 |
| Varying | 8,192 | 181.75 | 1.78 | 6.69 | 7.11 | 278.78 | 226.29 | 21.55 |
| Varying | 16,384 | 376.36 | 3.63 | 13.53 | 14.37 | 538.69 | 532.04 | 51.57 |

Setup covers discovery and factorization. It includes 300–301 forward vectors for the largest varying cases. Their median factor state was 33.18 MiB. The count excludes model and FFT buffers, Python objects and fitting workspaces. Raw fit solves met a 6.21e−12 residual against the fitted matrices across the main sweep, but all missed 1e−9 against the original kernels. The older study timed products, which cannot be compared directly with inverse actions.

At width 16,384 on the varying kernel, SciPy CG took 678–681 iterations without a preconditioner and 55–56 with the periodic one. **Reusing the factor for refinement was 39.3× faster than plain SciPy CG and 3.81× faster than the periodic baseline.** With construction included the single-solve time was approximately 390 ms, versus 52 ms for the periodic baseline. From these medians, 10 similar right-hand sides amortize the factor against the periodic baseline. This is an estimate assuming independent sequential calls. The supplied periodic preconditioner is particularly effective on the stationary family and should be preferred for a small number of such solves.

**Baselines.** SciPy CG uses a SciPy FFT LinearOperator. The extra periodic preconditioner replaces each Gaussian by a circulant using the shortest wrapped distance and each squared amplitude by its spatial mean. It sums their spectra, adds the ridge and applies reciprocal Fourier multipliers. This control uses knowledge of the kernel. Torch CG uses the library CG loop with no preconditioner on the same torch FFT as refinement. Kernels and FFT spectra are cached in all cases and their initial construction excluded, including the specialized preconditioner. The independent answer check is outside timings.

For the stationary family, SciPy `solve_toeplitz` took 27.22, 124.63 and 472.50 ms at successive widths. For the width-4,096 check only, we also built the dense matrix, tested its product against the FFT, computed a SciPy Cholesky factor and solved via two `solve_triangular` calls. This was faster on the host than `cho_solve` in preliminary checks. Matrix build and factorization took 24.8 and 754.1 ms for stationary, 44.3 and 754.8 ms for varying. Reusing the factor took 11.49 and 11.59 ms. The worst relative solution error against these dense answers was below 7e−11 for refinement and below 3.1e−11 for PCG. The larger comparisons verify residuals only.

## How tight should the fit be?

The model can fail as a preconditioner even if its forward error seems small. In the separate stationary width-1,024 control we checked the full fitted model by dense Cholesky. A loose local cutoff of 1e−3 gave up to 0.00128 relative product error, but all three fits failed Cholesky and refinement diverged. We skipped PCG for those indefinite fits. At cutoff 1e−5 the fits passed Cholesky, with maximum raw solve residual 0.0100. Refinement took 6–8 steps and PCG took 5–7. At 1e−7 they both took three steps. For larger tests we did not build dense matrices to certify SPD. Curvature checks are local safeguards.

A [second sweep](results/iterative-budget.json) varies the local cutoff on the same 16,384-wide varying problems. These medians come from an independent timing run. Columns headed “worst” take maxima over the three seeds.

| Local cutoff | Setup ms | Factor MiB | Worst direct residual | Steps | Refined ms | Worst refined residual |
|---|---:|---:|---:|---:|---:|---:|
| 1e−5 | 364 | 24.68 | 4.55e−3 | 8 | 27.97 | 3.10e−9 |
| 1e−7 | 415 | 33.18 | 8.29e−5 | 3 | 14.32 | 1.57e−10 |
| 1e−9 | 531 | 41.43 | 1.41e−6 | 2 | 10.45 | 4.95e−11 |
| 1e−11 | 626 | 49.81 | 7.11e−9 | 2 | 9.38 | 1.40e−13 |
| 1e−13 | 649 | 52.05 | 3.47e−9 | 2 | 9.47 | 1.37e−13 |

One of three solves at cutoff 1e−5 missed the requested residual after eight steps. Even the tightest direct fit missed it on at least one seed. A moderately tighter fit reduced the cost for repeated use by saving one inverse application. An aggressive cutoff did not eliminate the need to check answers. The 1e−7 choice is a reasonable memory compromise here. Measure the workload, especially when requesting original products is expensive.

## Reproduction

Base `4139cae1322ade352f797564576cad01268fa247`. One CPU thread per process on the Apple silicon host. NumPy 2.5.4, PyTorch 2.14.1, SciPy 1.18.1, threadpoolctl 3.8.0, wittprobe 0.1.0. The benchmark and summary require SciPy and threadpoolctl. The iterative library and tests use PyTorch and the study dependencies. Seeds 35, 58 and 81 control the probes, with seed + 1,000 for NumPy right-hand sides. A seed-dependent rotation changes timing order. Each solve has one warmup and five measured runs. Setup is measured once per case. Tables show medians across seed medians. Concurrent work can affect host timings. SciPy and Torch CG use a 5,000 iteration limit. PCG uses the width and refinement uses eight. The small stationary cutoff diagnostic uses the same algorithm settings and an explicit 1,024-wide matrix solely for the definiteness check.

~~~sh
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_iterative.py -v
python3 -B -m examples.iterative
python3 -B -m examples.iterative --budget
python3 -B -m examples.iterative --report
~~~
