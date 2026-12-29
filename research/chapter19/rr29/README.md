# RR29 · Seven slice profiles across three minimum-support problems

[Plan](plan.md) · [Opposite chart](bounds/README.md) · [Equal and mixed](review/README.md) · [Joint calculation](classify.py) · [Output](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**Every RR28 witness shares its minimum size with other slice profiles.**
There are 378 minima at 36, 972 at 45 and 1,134 in the zero-shift
control. At actual 45 the extra pair splits between the two nonzero
slices in 648 minima. In the other 324 it lies entirely at zero.

Base `0476aa402d502eb52f3b0d93436b436b4162e525`. Use the
[RR28](../rr28/README.md) 56 histories, fixed grid and distinct
observations through absolute degrees $6561+c$ and $10935+c$.
At 45 the control resets the final U and V coordinates on E,
changing twelve sites. Count subsets without identifying symmetries.

## All sizes and projected defects

Slice by $a=-U_c$ in order 0, 1, 2. Drop the last U and V and take
the distinct parents in each slice. Each profile below measures the
parent compatibility quotient against the grid at $c-3$. The two
nonzero slices always have equal sizes and equal defects.

Write Q for the parent defect on the opposite-sign chart alone.
At 36 it is $(1+t)(1+t+t^2)^2$ and at both 45 cases it is
$(1+t)(1+t+t^2)^3$. **Add Q to each of the two polynomial columns**
to obtain the full projected defects. The entire parent defect is
$Q+2t+4t^2+3t^3+t^4$.

| Case | Parents in slices 0, 1, 2 | At zero above Q | At each nonzero value above Q | Minima | Distinct triples of kernels |
|---|---|---|---|---:|---:|
| 36 | 38, 18, 18 | $2t+4t^2+3t^3+t^4$ | 0 | 126 | 1 |
| 36 | 32, 21, 21 | $t+2t^2+t^3$ | 0 | 252 | 2 |
| 45 | 70, 57, 57 | $2t+3t^2+2t^3+t^4$ | $t$ | 324 | 1 |
| 45 | 66, 59, 59 | $2t+2t^2$ | $t$ | 324 | 1 |
| 45 | 64, 60, 60 | $t+t^2$ | $t$ | 324 | 2 |
| 45 control | 74, 54, 54 | $2t+4t^2+3t^3+t^4$ | 0 | 378 | 1 |
| 45 control | 68, 57, 57 | $t+2t^2+t^3$ | 0 | 756 | 2 |

At actual 45 even the largest zero slice loses a quadratic and a
cubic class. Neither nonzero slice recovers the full parent defect.
The child nevertheless retains its entire defect.

## Why the list is exhaustive

RR28 forces a complete half of O, six additional O sites (eight
at actual 45), fourteen sites on E and M together, and none on the
special chart. The [equality proof](bounds/README.md) forces the
six to have $U_c=Ax$ with $x=U_{-2187}$, where A is fixed.
At actual 45 the additional two have $U_c=Cx$ with $C\ne A$.
Both signs occur equally often. The full half contributes 18 or 54
per slice. The [fourteen-site choices](review/README.md) contribute
$(14,0,0)$ at 36 and in the control, and $(10,2,2)$ at actual 45.
This explains the three possibilities at 45 in table order
$A=0$, $C=0$, or neither. The two points always have opposite signs,
so they cannot both lie in the same nonzero slice.

Every combination of the two local choices passes the joint test.
The counts are $18\cdot21$, $324\cdot3$ and $54\cdot21$.
The checker eliminates first on the compulsory half of O and computes
the additional ranks on the selected columns in degrees one through
four. Constants survive, and the half already attains every cost from
degree five through saturation at ten. For each profile and sign
a direct rank calculation also checks a representative. The checker
deduplicates whole supports, finds each RR28 witness and computes
the parent ranks of every distinct projected slice through saturation.

## Which classes disappear?

The [formal slicing argument](formal/README.md) gives surjections
from the parent quotient to the slice quotient and then to the
quotient on O. For the second map the key input is that O and the
grid carry full horizontal lines. The slice need not contain O.

The last table column compares the kernels of the **first** map,
ordered by slice, as subspaces of the same parent quotient within
each case. Both nonzero slices have one common kernel across all
minima in that case. In the rows with two triples, the zero-slice
kernel depends on the forced half $\sigma=xV_0$. Each half accounts
for exactly half of the row. The linear form

$$
L_\sigma=U_0+V_0+2\sigma U_9
$$

has zero class in the zero slice for that half, while $L_{-\sigma}$
survives. Equal dimensions can therefore hide different lost classes.

For the exact comparison take the parent readings supported off O
modulo supported grid readings. These span the parent-to-O kernel by
[RR28](../rr28/formal/README.md), of dimensions 2, 4, 3, 1 in degrees
one through four and zero otherwise. The checker fixes a basis in
each degree, restricts it to the slice and enumerates all combinations
that lie in the restricted grid readings by ternary elimination.
It checks the kernel dimensions against the separate rank calculation
and compares the entire sets of coefficient vectors.

Run `bash research/chapter19/rr29/replay.sh` from the repository root.
The finite classification uses the RR28 census and ternary arithmetic.
Lean proves the conditional slice-to-chart surjection and its kernel
criterion. The concrete charts, counts and kernel comparisons are
external research results.
