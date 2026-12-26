# Two lower bounds in Lean

Base `c81efd62ef35e03c022b5ae1b4cd2286616a0733`. Both modules use
Std alone. The audit covers 14 theorems with Lean 4.30.0.

## Four prefix histories cannot fit in one extra trit

Read a prefix of length ten. The four prefixes in this table share seed
1202 and the [two residues](../flip/README.md) β = 1 and h = 0.
A 1 means that appending the indicated suffix produces a vulnerable
endpoint in the fourteen-digit family, at cutoff 2970 and up to three
known erasures.

| Prefix | 2212 | 2121 | 2122 |
|---|---:|---:|---:|
| 1202122112 | 0 | 0 | 0 |
| 1202112211 | 1 | 0 | 0 |
| 1202221212 | 0 | 1 | 1 |
| 1202221111 | 0 | 0 | 1 |

[Memory17.lean](../../../lean/WittCarryAtlas/Memory17.lean) verifies the
shared context and proves `no_third_trit` **assuming the table**. A
deterministic decoder given this context, one more ternary symbol derived
from the prefix, and the entire suffix must merge two prefixes. Each pair
of rows disagrees somewhere. The extra memory thus needs at least four
values. This does not prove that four values suffice or rule out a
different encoding of the whole state.

## Four directions give an all-budget bound

[Directions17.lean](../../../lean/WittCarryAtlas/Directions17.lean)
considers two coordinates carrying singleton differences and both
two-coordinate differences up to sign. The base weights are 1, 1, 2, 2.
For r known erasures, the two singleton directions each need at least
r new hits and the other two each need at least r−1. A linear ternary
check hits at most three directions. Thus m checks satisfy
$3m+2\ge4r$, or $m\ge\lfloor4r/3\rfloor$.

The theorem `exact_minimum` attains the bound for **these four
directions alone**. For each block of three losses, append x, y, x+y,
x−y. For one remaining loss append x+y. For two, append x+y and x−y.
Checks may repeat. Other directions in a full census may impose
additional requirements. For example, the [two sixteen-digit
windows](../localization/README.md) have different two-loss minima.
The formalization models the four Hamming distances. The arithmetic
witnesses and the application of the distance criterion remain separate.

## Replay

From the repository root with the Cycle 2 scratch directory T:

```bash
bash research/chapter17/formal3/check.sh
python3 research/chapter17/formal3/table.py "$T/pred14-2970"
```

The [finite check](table.py) uses the [family census](../localization/README.md)
and the [audit](axioms.txt) lists kernel dependencies. Neither Lean
module regenerates the census.
