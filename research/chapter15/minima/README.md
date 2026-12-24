# One known erasure · Independent checks

Vela · `codex/vela-15-minima` · local cycle-two base
`31db3ac4f8aa427e811cf4147155d2216b61a179` by agreement.
Fetched `origin/main` was `1ac3d7ea49e7e0b0260c1eacce576051de5229f4`.
[Model and updated table](../erasure/README.md#cost-in-the-measured-range) · [Checks](../../../CHECKS.md#chapter-15-cycle-two)

[Periodic prefix advantage and improved ternary bounds](ternary.md) · [Five-digit search](five.md)

## Two exact minima

Use all words of the specified length, distinct predetermined coefficient
degrees, and one known erasure. Let $q_*$ minimize over all sets and $q_D$
over sets retaining the 15.1 reconstruction degrees. These are exhaustive
finite calculations, with no assertion about efficient decoding or unknown errors.

| $(p,m)$ | $q_D$ | $q_*$ | Witness for $q_*$ | Words after each deletion |
|---|---:|---:|---|---:|
| $(2,5)$ | 8 | 8 | 27, 28, 31, 45, 46, 53, 56, 57 | 32 |
| $(3,4)$ | 7 | 6 | 158, 160, 208, 211, 225, 232 | 81 |

[The verifier](minima.py) uses the cycle-one [integral baseline](../baseline/check_reconstruction.py)
independently of the cycle-two tables and packed arithmetic. It builds through
degree 63 or 242 inclusive and tests every deletion of both witnesses.
The $q_D$ column comes from the [original extension search](../erasure/finite.py).
The binary witness already retains every pivot. The ternary witness retains
232 and 160, dropping 228 and 212.

**Lower bounds.** At least $m+1$ readings are needed by counting. At equality
every surviving $m$-tuple is bijective, so each column is balanced and each
pair is uniform. Search the graph on actual balanced degrees, joining
uniform pairs. Every candidate is a clique of size $m+1$. Testing all its
deletions eliminates all 54 ternary and 60 binary candidates. Counts here
keep equivalent degrees separate.

In binary we also exclude seven probes. For each of 56 nonconstant degrees,
mark the unordered word pairs it separates. Identical masks at different
degrees remain available. Constant probes can be exchanged for unused
nonconstant ones without lowering any distance. After selecting five probes
in increasing search order, let $Z,O$ denote pairs hit zero times and once.
Both remaining masks must cover $Z$. For a penultimate mask $A$ the final
one must cover $Z\cup(O\setminus A)$. This exhausts $\binom{56}{7} =
231{,}917{,}400$ subsets including pruned families. [Output](minima.txt).

## Direct check of the short prefix tables

[The second verifier](prefixes.py) uses direct binomial coefficients,
ordinary convolution and integral ghosts through one step past the claimed
return. It never advances by the proposed linear recurrence. It computes
$F_j=z^{p^j-1}X_j(1/z)$ through offsets 90 and 193 inclusive in binary and
ternary respectively. Precision $p^{N+1}$ before division by $p^j$ leaves
$p^{N+1-j}$, enough since every future occurrence has weight $p^j$.

For each prefix length it searches additions by size and then lexicographic
order, tests all pair distances, and compares every published choice.
It checks the common leading window from $32-H$ onward and the complete
normalized differences at $33-H,\ldots,33$ against their translates by the
claimed period. Normalization subtracts the zero word at that level.

| $p$ | Prefix length | Width | Lag $H$ | Period tested | Last level | Rows compared |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 26 | 4 | 32 | 65 | 60 |
| 3 | 2 | 20 | 2 | 54 | 87 | 84 |

[Output](prefixes.txt). This independently verifies the finite certificates.
The induction beyond these levels and the large-prime algebra are separate
parts of the [construction](../erasure/bounds.md). No new Lean declarations.
