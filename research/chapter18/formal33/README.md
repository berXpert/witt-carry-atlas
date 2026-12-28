# Cycle 33 · a certificate for the mixed parent lists

Base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70` on
`codex/lean-18-lift33`. [Lift33.lean](../../../lean/WittCarryAtlas/Binomial/Lift33.lean)
connects the two mixed signatures in the [cycle 28 census](../lifts28/expected.txt)
to the [canonical joint cubic](../formal32/README.md).

## Finite inputs

Each six-point row of the census has one listed history representative.
The first digit of the signature is the nonzero sign s. The order of
the two rows defines labels 0 and 1.

| Signature | Label | Example history | Tails |
|---|---:|---|---:|
| 1110000 | 0 | 021221111122 | 6 |
| 1110000 | 1 | 21221111122 | 6 |
| 2110000 | 0 | 012112222211 | 6 |
| 2110000 | 1 | 12112222211 | 6 |

The Lean list stores the sign, label and every ternary coefficient from
405 through 431. [check.py](check.py) compares all entries in order
with the archived table and checks both child headers. Each parent has
the supplied earlier polynomial s(X^324 − X^402). Each child has the
four terms of Lift32 plus X^1270 + X^1286 − X^1288.

## Verified consequences

Theorem `certificate` checks the list by kernel reduction. It recovers
u and b at 405 and 414, verifies u and s are units, and compares all
27 trits with the template. In particular 426 reads b−s. The readings
at 423 and 429 both equal zero on label 0 and −us on label 1.

Theorem `decode` evaluates the template after substitution, using the
entire list. Theorem `membership` places each listed parent in the
specified translated set after the same substitution. Taking f = X
gives membership at the displayed representatives.

For order-one f, `child_prefix` shows that the extra three child terms
cannot affect any compressed entry through 423 (raw degree 1269).
Theorem `invertible` extends Lift32 from tangent f to all order-one
ternary polynomial parameters by absorbing the linear sign into u.
Theorem `listed` proves the joint reading returns the indicated label
on each listed pair under every such common substitution.

The finite certificate does not derive the entries from the example
words or prove that the list exhausts arithmetic histories. The early
parent coefficients, the census and its stabilizer computation remain
external inputs. The file comparison is a Python check. The Lean
theorem concerns the literal list and the displayed polynomials.

## Replay from the repository root

```sh
python3 -B research/chapter18/formal33/check.py
cd lean
lake build WittCarryAtlas.Binomial.Lift33
lake env lean ../research/chapter18/formal33/Audit.lean
```

The file comparison and targeted build passed. All 13 audited declarations
use only propext, Classical.choice and Quot.sound.
