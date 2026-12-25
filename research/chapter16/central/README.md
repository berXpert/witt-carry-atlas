# Two central rank tests

Base `e5074cf83ce1ec52b608ad8c166fa1b21f1eb0be`.
[Replay](../../../CHECKS.md#cycle-fourteen) · [Witness indices](witnesses.txt)
· [One-half criterion](limit.md)

For [C16.47](../cost/README.md) write $a=\lfloor(n-1)/2\rfloor$,
$b=a+1$. The [Lean theorem](../propagate/README.md) propagates
both central equalities once known at a given length. Here we give
finite determinant certificates and sufficient tests for future proofs.
Universal nonvanishing of these minors has not been proved.

## Left test

Form the matrix with $3^a$ prefix rows. Read the last numeric probe
at each suffix, then the penultimate probe at each suffix. Full row
rank here suffices since the other probes can only increase rank.
At length seven the final probe alone gives rank 26. Adding the
penultimate one reaches 27. This invalidates a proposed shortcut
using only the final probe at every length. The weaker [asymptotic
criterion](limit.md) tolerates such a loss.

## Right test

Each reading has the form $f_i=c_i X_i+g_i(X_1,\ldots,X_{i-1})$.
Let G consist of the restrictions of $g_i$ for $i>b$, ordered by i
then by the intervening string in numeric order. Extract them from
the response table by setting digit i and all later digits to zero.

For any column h, split its argument into the first b−1 digits u
and the last digit x. Use the linear operation

$$
(Lh)(u,x)=h(u,x)-h(u,0)-x\big(h(0,1)-h(0,0)\big).
$$

Discard rows with x zero and the row (0,1) since those vanish
identically. The kernel consists of functions of u plus a constant
multiple of x. This kills the constant and the first b readings.
Those b+1 functions are independent by triangularity. Consequently
if LG has full column rank then the full generator family is
independent. This gives the required right equality by
[the reduction](../middle/reduction.md). The test is sufficient.
Its kernel can contain more functions than the earlier span, so
a singular LG would not by itself refute C16.47.

## How to check the witnesses

[Driver](central.py) checks the distinct input count, every triangular
slope, both determinant certificates and all actual cut ranks. It uses
the [existing residual extractor](../high/README.md) for the data.
Words are in lexicographic order. Indices in the witness file start
at zero. Each left minor takes every row and the specified columns.
Each right minor takes the specified rows after discarding the zero
rows described above, and every column. Indices are sorted before a
second elimination computes the determinant modulo three. The full
rank calculation uses a separate byte-packed routine. The certificates
share the generated coefficient values and do not verify the ghost
generator independently.

## Ten-digit result

The six-digit suffixes at cut four provide an 81 by 81 minor
of the last reading with determinant 2 over the ternary field.
At cut five the 161 by 121 difference matrix contains a 121 by 121
minor of determinant 1. Adding the six earlier dimensions gives 127.
The full rank calculation matches all nine internal predictions.

| Length | Left rank | Last reading alone at left | Right rank | Numeric cost | Full cost | Ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 27 | 26 | 18 | 22.809 | 44.379 | 51.40% |
| 8 | 27 | 27 | 45 | 28.879 | 57.059 | 50.61% |
| 9 | 81 | 81 | 46 | 35.772 | 71.323 | 50.15% |
| 10 | 81 | 81 | 127 | 43.267 | 87.173 | 49.63% |

The [strict bound](limit.md#a-strict-result-from-length-ten-onward)
explains why the ratio cannot rise above half again in this model.
A scalar rank lower bound of the right exponential rate would settle
convergence. The [synthetic control](control.py) shows why knowing
both edges and a dense term alone cannot supply that lower bound.
