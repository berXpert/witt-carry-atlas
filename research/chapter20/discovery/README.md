# wittdiscover

Give the program a square integer array or an entry function. It searches for a compact rule, tests the proposed rule and returns a matrix you can multiply. The result retains no input array, oracle or training cache.

[Experiments and derivations](FINDINGS.md) · [Chapter 20 replay](examples/replay.py) · [Large examples](examples/virtual.py) · [Stress tests](examples/sweep.py)

## Start with an array

Install from this directory with `python3 -m pip install .` in an environment with Python 3.9 or later. NumPy is the only runtime dependency.

~~~python
import numpy as np
from wittdiscover import discover

i, j = np.indices((81, 81))
data = ((i*j % 81)**2 + 5) % 13
report = discover(data, verify="full", seed=35)
print(report.status, report.queries)    # exact 6561
A = report.model
print(A.kind)                          # modular-product
C = A @ A.T
print(C.kind, len(C.rule.values))      # unit-orbit 85
assert C[32, 58] == data[32] @ data[58]
assert np.array_equal(C @ np.arange(81), data @ (data.T @ np.arange(81)))
~~~

The search tested different entry rules. It found that a single row determines every entry. The resulting Gram matrix has an additional symmetry. At size 81 it takes 85 representative values plus their indices.

## Start with an entry function

~~~python
from wittdiscover import discover

def entry(i, j):
    return 2**bin(i & j).count("1")

report = discover(entry, n=2**128, budget=4096, checks=512, seed=35)
if report.model is None:
    print(report.status, report.reason, report.witness)
else:
    A = report.model
    print(report.status, A.kind, A.slots)    # sampled kronecker 512
    C = A @ A.T
    assert C[0, 0] == 2**128
    assert C[2**128-1, 2**128-1] == 5**128
    vector_factors = C.apply_factors([(1, -1)]*128)
~~~

Here the size and the scalar function are the only information about the data supplied to the program. Each bit pair contributes a local factor of either 1 or 2. That gives a separate algebraic explanation for why this example works. The library itself reports sampled evidence.

## Interpreting the report

| Field | Meaning |
|---|---|
| `model` | An executable matrix, or `None` if no candidate passed. Use `model.rule` to inspect the learned parameters. |
| `status == "exact"` | Every cell of this fixed input was compared to the rule. |
| `status == "sampled"` | One candidate matched all fitting entries and an additional uniform sample drawn without replacement from their complement. Errors elsewhere remain possible. |
| `status == "rejected"` | The search found no compact match or a validation entry disproved the candidate. Other representations may exist. |
| `status == "budget"` | Insufficient query allowance. The report includes the number of actual reads. |
| `fit_queries`, `checked`, `queries` | Counts of distinct entries used for selection, independent validation and the total. |
| `reason`, `witness` | On a validation mismatch, the first witness is (row, column, true value, predicted value). |
| `error_bound(0.95)` | A one-sided confidence bound for the **fraction** of incorrect entries outside the fitting set under independent, uniform sampling. It gives no bound on error magnitude or on the product of two sampled matrices. |

Choose `verify="full"` when a single incorrect entry is unacceptable. A successful full check needs $n^2$ reads. `verify="auto"` checks up to 1,048,576 cells exhaustively when the budget permits and samples larger inputs. `verify="sample"` requests only the holdout, unless there are too few remaining entries, in which case all are checked. If all pilot entries are identical in sampling mode the search declines to infer a constant matrix.

The default holdout has 512 entries. A user-specified `budget` covers fitting and validation together. The default cap is 2,000,000 reads or fewer and is 4,096 for dimensions above one million. To request full verification beyond the cap, explicitly set `budget=n*n`. Use a fixed `seed` for replay. Leave it unset to draw fresh independent samples. The input must stay fixed throughout a run.

## What the search recognizes

* **Digit priorities.** A comparison may read base-2 through base-9 digits in a hidden order. The first differing position determines the answer. Single and paired digit changes can recover the order even for nonmonotone scores.
* **Kronecker products.** One pair of digits at a time reveals small integer factors. The search tries small prime radices and a greedy refinement through radix nine.
* **Arithmetic tables.** The rule can depend on the modular product, modular sum or difference, or raw integer product. At powers of three, it also tests invariance under simultaneous unit multiplication or inverse scaling.
* **Hidden trees.** Records may occur in any order, with duplicated or missing leaves. Two-sided discovery also handles different row and column populations. It assumes increasing scores along a path. The symmetric fitter also permits decreasing scores.
* **Low rank.** The fallback uses up to four pivot rows and columns with exact rational corrections. A sampled low-rank extrapolation can give rational values outside the observed cells.

The first compact rule passing the training probes is frozen for validation. This is a search over a limited set of models, with no guarantee of minimum storage or fastest execution. The package targets exact integer data. It does not round a floating-point input or automatically choose an error tolerance.

## Using an accepted model

`A[i,j]`, `A.T`, `A @ v` and `A @ B` use zero-based indices and integer vectors. The matrix stores only the inferred rule. `A.shape`, `A.kind` and `A.slots` describe it. Slots count numeric values and explicitly stored coordinates, excluding object overhead, fixed metadata and temporary arrays. Measure actual memory for your data.

Compatible digit and tensor products stay in their original family. Compatible arithmetic models compose through representative pairs. Tree products compile subtree intersections when feasible. Other products can stay as a chain of actions on a vector up to one million entries. Unavailable large products raise before allocating that workspace. An explicit vector still costs at least one read per entry. For a tensor product, `A.apply_factors(vectors)` accepts one small integer vector per factor and returns the output in the same form.

A product made with a sampled factor stays marked `sampled`. Validate the original inputs separately if you need a guarantee about the product. A full fit on a small table does not prove the same rule for another size.
