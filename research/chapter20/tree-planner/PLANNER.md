# Selecting a representation by measuring the operation

**The useful representation changed with the number of vectors, even when the matrices stayed fixed.** At width 65,536, applying the previous two packed trees in sequence won for single inputs. For batches of 16, the compiled block product became worthwhile. With a 4.5% tolerance, a rank-two approximate product won the long batch workload. The best path was different again for eight applications of two diffusion operators, where the new shared basis won.

[Planner](wittplan/planner.py) · [Benchmark](examples/planner.py) · [Raw profiles and fresh probes](results/planner.json) · [Eight-step chains](results/planner-chain.json) · [Tests](tests/test_planner.py)

## API

~~~python
import torch
from wittplan.planner import dense_candidates, profile

n = 1024
idx = torch.arange(n)
a = torch.exp(-(idx[:,None]-idx).abs().float()/24)
x = torch.randn(16,n,generator=torch.Generator().manual_seed(35))
catalog = profile(lambda z:z@a.T, dense_candidates(a,ranks=(8,32)), x, batch=1)
for row in catalog.records:
    print(row.name,row.error,row.call_s,row.reason)
print(catalog.frontier(rtol=1e-5))
plan = catalog.choose(calls=10_000,rtol=1e-5,max_bytes=64*1024)
test = torch.randn(4,n,generator=torch.Generator().manual_seed(36))
print(plan.name,plan.nbytes,plan.total_s,catalog.search_s)
torch.testing.assert_close(plan(test),test@a.T,rtol=1e-5,atol=2e-5)
~~~

Supply CPU float32 or float64 row batches. A candidate accepts a batch of input vectors and returns a batch of output vectors. The workload is linear, deterministic, inference-only and free of side effects. Keep the input operators fixed. Reprofile after updates, changes of dtype, hardware, batch shape or important input distribution shifts.

- `dense_candidates(A,ranks=(8,32))` compares existing PyTorch and NumPy dense multiplication, a Toeplitz FFT when the entire matrix passes the constant-diagonal check, and randomized low-rank approximations. The latter draw rank + 8 columns, capped at the smaller dimension, project by QR and take a small SVD. No power iteration. Supply selected rank candidates explicitly to pay for those trials. For a known Toeplitz operator use `toeplitz_candidate(column,row)` directly to avoid the full dense check. A nonsymmetric Toeplitz map needs both boundaries.
- `operator_candidates(op,width,dtype)` compares the supplied map and a 32-row tiled dense expansion. The default expansion guard is 64 MiB. Pass `nbytes` if the operator itself has no storage accounting.
- `product_candidates(a,b,ranks=(2,4))` accepts two `wittalgebra.Tree` snapshots and compares sequential application, lazy composition, the compact block product, a compiled sibling tree and the requested recompressions. A hard guard of 256 MiB per predicted uncompressed product prevents large expanded builds by default. A rank cap can still require the uncompressed intermediate. Incompatible partitions retain the sequential and lazy alternatives.
- `sequence_candidates([a,b],power=4)` compares direct application of (AB)⁴ with `reduce_family` followed by multiplication and powers in one shared basis. Repeated references are charged only once. Generic operators that fail the reduction's own relative Frobenius check stay on the direct path.
- `operator_candidate(name,op)` registers an existing module or an operator with `.nbytes`. For custom construction use `Candidate(name, build, min_bytes=...)` where `build()` returns a callable with `.nbytes`, a PyTorch module, or a pair of callable and byte count. A positive `setup_s` adds prior conversion cost. Include all tensor payload an operator must retain. A PyTorch module defaults to the sum over its state dictionary.

## Reading the costs

Only candidates passing the error and state limits are eligible. For each such path i the default policy minimizes $s_i + q t_i$, the measured setup seconds plus the anticipated number of batches times median latency. `frontier()` checks the intersections of those cost lines. It returns the first integer batch count at which each winner takes over, breaking cost ties by storage, sampled error and name. The same profile can answer many decisions. `choose(setup_paid=True)` ignores setup when all candidates already exist and future call latency alone matters. No feasible option raises `ValueError` with the recorded reasons.

**Timing the planner itself matters.** A profile builds and times all admitted candidates, so `catalog.search_s` includes reference evaluations, unsuccessful builds, checks and timings. `plan.total_s` is the projected cost of deploying that choice on a fresh repeat of this workload with no repeated search. The first search followed by q calls costs approximately `catalog.search_s + q * plan.call_s`. The second expression already paid build costs. Calling `select(...)` performs one search and retains just the chosen plan. If a known cheap map suffices for one operation, use it directly.

`max_bytes` at profiling time screens declared lower bounds **before** calling the builder and checks returned sizes after construction. At decision time it limits only the chosen representation. These are logical tensor-state budgets, not peak-process limits. The reusable catalog holds all successful operators. Input objects, Python overhead, shared storage, profiling probes, scratch, allocator caches and temporary training states affect observed memory. Custom builders must honor appropriate construction limits separately. The largest process peak across the main planner benchmark was about 835 MiB.

The default error check is the maximum rowwise relative Euclidean error over provided probes, with a denominator floor of 1e−300 in double precision. Failed builds, bad output shapes, nonfinite outputs and mutated inputs are recorded. Sampled agreement does not imply accuracy on every input. A [directional test](tests/test_planner.py) doubles just the first coordinate at width 4,096. Identity passes a 10% tolerance on 16 random probes, but misses the first basis vector by 50%. Including that direction in the calibration set excludes identity. Use targeted vectors and independent checks in the intended downstream application.

## Fresh-input comparison

The main experiment used three seeds, 35, 58 and 81, two batch sizes and seven workload/size combinations. Each of 42 profiles used 16 independent Gaussian rows for reference comparisons, one timing warmup and nine rotating rounds. Calibration timing groups up to 64 very short calls per sample, targeting 0.2 ms. We replayed candidate operations on 32 further Gaussian rows with nine fresh timing rounds. Each batch is a set of row vectors. Timings exclude the plan wrapper, fitting the original source and acquiring the shared input data. The machines and thread settings matter. Other experiments ran concurrently on this host.

For each request we compared the projected choice to the cheapest option meeting the same constraints on the fresh replay. This comparison reuses the setup time from the original build and substitutes the held-out timing median. The 10,000-call cost is an extrapolation. No 10,000-call timing was needed.

- Of 144 requests, 12 had no feasible option, correctly flagged in all cases. All 132 selections met the held-out tolerance and state budget.
- 111 of 132 were the fastest on replay and 125 were within 10% of the fastest. The worst selected cost was 1.50 times the best. That case compared dense PyTorch and NumPy at width 512, batch 16. It illustrates how host variability can reverse a close decision.
- The worst held-out relative error among choices under the default 1e−5 limit was 5.56e−7 or less. The benchmark does not certify this bound for other problems. Several requests reuse each profile.

The table shows medians across seeds of fresh candidate call times in milliseconds. “Many” uses 10,000 requested calls. The model selections listed below agreed for all three seeds. The final column includes the complete median search cost separately.

| Workload | Batch | Reference ms | Many, chosen path | Chosen ms | Profile ms |
|---|---:|---:|---|---:|---:|
| Toeplitz 4,096 | 1 | 2.342 NumPy | FFT | 0.096 | 309 |
| Toeplitz 4,096 | 16 | 6.043 NumPy | FFT | 0.677 | 252 |
| Nearly rank-24, 2,048, tolerance 0.002 | 1 | 0.702 NumPy | Rank 32 | 0.012 | 91 |
| Prior fitted tree 512 | 1 | 0.151 packed | Dense export | 0.016 | 13 |
| Prior fitted tree 4,096 | 1 | 3.334 dense export | Original packed | 0.299 | 409 |
| Prior pair 65,536 | 1 | 3.586 packed pair | Original packed pair | 3.586 | 1,928 |
| Prior pair 65,536 | 16 | 56.250 packed pair | Block product | 51.541 | 5,674 |
| Prior pair 65,536, tolerance 0.045 | 16 | 56.250 packed pair | Rank-two product | 44.314 | 5,674 |

For the width-65,536 pair the exact block path's worst batch-16 error was below 2.02e−7 and the approximate path reached 2.26% error. With profile overhead included, projected 10,000-batch speedups against the existing pair were 1.07× and 1.21× respectively, taking the median of ratios. For one input at a time the original pair won and profiling added work. Calibration can take thousands of applications to repay.

The Toeplitz kernel was exp(−|i−j|/24). Its FFT cost line took over at 3–4 single-vector calls, or 2 batches of 16, including the matrix structure check in setup. The full search also tested two low-rank fits. Its median 309 ms for batch 1 means over 130 calls against the quoted NumPy rates just to pay for search. Supply the FFT directly when that structure is already known.

The nearly rank-24 example was a Gaussian factor product divided by √24 with independent Gaussian entry noise of standard deviation 1e−4. The rank-32 route had worst held-out error below 2.27e−4, so the default tolerance retained dense. At 0.002 tolerance rank 32 took over after 11–12 single-vector calls in the cost model. It used exactly 512 KiB. Under a 512 KiB budget and 1e−5 tolerance there was no feasible option. A separate 512-wide unstructured Gaussian control also rejected both low ranks at tolerance 0.01 under a 128 KiB budget.

The packed trees repeat the previous study's shuffled symmetric rank-one generator with dense width-eight leaves and `wittprobe.fit_products`. Their single-vector dense export crossed over at 50–65 calls for width 512. With a 64 KiB state cap the packed version stayed selected. Width 4,096 never switched to dense. Compositions use the two previous independently fitted operators as references. Here the planner checks any additional approximation against those fits. The original fit errors must be accounted for separately. The [raw data](results/planner.json) contain discovery counts, profiles, requests and fresh measurements.

## Choosing a shared basis for a chain

The [second experiment](examples/planner_chain.py) applied two matrices four times each. The reference was the previous packed pair in the same order. We used 12 calibration and 24 fresh Gaussian vectors, one vector per call, the same three seeds, nine timing rounds, a rank cap of four and a 1e−5 tolerance. The shared builder calls the library's reduction on both matrices at once. [Raw evidence](results/planner-chain.json)

| Eight-step sequence | Direct ms | Shared ms | Shared setup ms | Cold transition | Full search ms |
|---|---:|---:|---:|---:|---:|
| Generic shuffled, 4,096 | 1.620 | Rejected | 21.8 attempted | Never | 79 |
| Diffusion, 4,096 | 1.632 | 0.250 | 14.8 | Call 11 | 78 |
| Diffusion, 65,536 | 13.358 | 1.271 | 145.4 | Calls 12–13 | 643 |

The generic shared fit lost about 79% relative Frobenius norm, so the existing path automatically remained available. For width-65,536 diffusion, shared computation took about 10.5× less time per call and stored 4,390,888 bytes versus 10,223,616 for the two packed operators. The worst held-out discrepancy was below 3.95e−7. The cost-line crossover of 12–13 calls assumes the path is known. Counting a full first profile moves the estimated crossover to about 54 calls. All six diffusion trials chose direct for one call and shared for 10,000. These experiments did not materialize a dense matrix for either chain.

## Replay

Assignment base `7c91cbed57000bd261484ec819092edbd95a63ec`, Apple silicon CPU, one thread, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, prior 0.1.0 research wheels. From the package directory with the installed dependencies and Python assertions enabled run

~~~sh
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_planner.py -v
python3 -B -m examples.planner --report
python3 -B -m examples.planner_frontier
python3 -B -m examples.planner
python3 -B -m examples.planner_chain
~~~

The report and frontier commands read previously recorded data. The frontier command independently verifies every cost-model selection using the stored lines. Running the last two commands overwrites the corresponding JSON measurements. Fresh timing choices can differ. The main benchmark uses the Unix resource module for process memory.
