# C14.173 · The order-four threshold

Astra Lean · Cycle 24, task 4 · `codex/lean-14-planes24` · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`

## Order four

[Planes.lean](Planes.lean) takes the six upper entries $a,b,c,d,e,f$
of an alternating matrix over $\mathbf F_3$ in lexicographic order.
It enumerates the 40 first-nonzero-one vectors and counts those satisfying
all four row equations ($L$). It also enumerates the 130 normalized
six-tuples with $af-be+cd=0$ and counts the vanishing dot products ($H$).
The interpretation of the latter list as plane coordinates uses the
[Plücker argument in C14.166](../rank23/README.md#orders-two-and-four).

For all 729 inputs `identities` checks
$$
 L=4\mathbf1_{af-be+cd=0}+36\mathbf1_{T=0},\qquad
 27L+480=12H.
$$
Thus the possible pairs $(L,H)$ are $(0,40),(4,49),(40,130)$.
The zero matrix contributes forty lines. Treating it as an ordinary
singular matrix loses thirty-six.

[Counts.lean](Counts.lean) sums these identities by list induction.
For any finite list including repetitions, `threshold` proves
$$
\sum L<4n\iff\sum H<49n\iff
9\#\{T=0\}<\#\{af-be+cd\ne0\}.
$$
For positive $n$ division gives the mean and probability versions.

## Equal marginals

The normal $(1,1,1,1,2,1)$ has full support and passes the plane test.
The theorem `fiber` checks that for any missing coefficient $c\ne0$,
known partial sum $b$ and target $s$, exactly one digit solves
$b+cx=s$. Thus projecting a uniform slice onto any five coordinates
gives the uniform law. Further projection preserves agreement, as does
adding identical point mass to both laws. These distributional deductions
use elementary counting outside Lean.

| Slice | Size | Zero matrices | Total lines | Mean with $1/16$ mass added at zero |
|---|---:|---:|---:|---:|
| 0 | 243 | 1 | 432 | $25/6$ |
| 1 | 243 | 0 | 324 | $15/4$ |

The mixture takes fifteen copies of each slice entry and 243 additional
zero matrices, for 3888 entries. `slice_totals`, `mixed_totals` and
`means` check the counts and exact comparisons after clearing denominators.
Agreement on all proper marginals therefore permits opposite decisions.

## Replay and scope

Run from the repository root with Lean 4.30.0 and Std.

```sh
sh research/chapter14/formal24/check.sh
```

Warnings are errors. The exhaustive `identities` step uses
`native_decide`, so it and the results that use it trust compiled Lean
evaluation. The script prints axiom dependencies. The sizes, scalar
fiber check, support, predicted slice sums and numerical mean comparisons
are checked directly by the kernel.

The result concerns alternating coordinates. The identification of
corrected lifts, omission rule, normalization of GP rows, section and
Selmer comparison and actual sampling measure remain external. Neither
mixture is asserted to describe arithmetic inputs. The needed bound on
the growing family in [C14.167](../comparison23/README.md) remains open.
