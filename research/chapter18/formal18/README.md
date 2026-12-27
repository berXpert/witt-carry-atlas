# Cycle 18 · Removing the auxiliary certificate

[Lean module](../../../lean/WittCarryAtlas/Binomial/Aux18.lean) · [Audit](Audit.lean) · [Remaining inputs](check.py) · [Expected](expected.txt) · [Inner comparison](../formal17/README.md)

Base `5cc8af42cfd865de4aa57b79ccf2e2b1de4d1405`. Cutoffs on this
page are inclusive unless specified otherwise.

**Lean proves the entire auxiliary interval.** For every $z\ge0$,
take the word of $z$ zeros followed by the fourteen units
`21111212211212`. Its third difference coordinate satisfies

$$
[t^i]\,\mathrm{auxC}=0
\quad(0\le i\le14579,\quad 3\nmid i).
$$

This is `Aux18.auxiliary`. The statement has no delayed-order
hypothesis and uses no finite ghost check. It covers both earlier
requests, through 14098 with no initial zero and through 13852 with
one. It does not assert zero at multiples of three.

## Why the two exceptional powers are harmless

The predicate `Off` tests whether each rational coefficient at the
indicated indices lies in $3\mathbf Z_{(3)}$. This additive condition
is preserved by subtracting ghost contributions. An expanded row
$F(t^3)$ satisfies it immediately.

The proof starts with row agreement at index 3 after eleven units.
For the earlier rows it uses the initial high-row bound, the
opening depths and the [propagated bounds](../formal13/README.md).
Tracing the final three units gives the following scalar differences
after subtracting the expanded lower row.

| Backward position | Preceding first order at least | Terms relevant through 14579 |
|---:|---:|---|
| 2 | 486 | $-T^{27}$, with powers 28 and 29 negligible |
| 1 | 972 | None before power 21 |
| 0 | 1458 | $-T^9/3$ |

Here $T$ is an integral lift of the corresponding first response.
The [scalar theorems](../../../lean/WittCarryAtlas/Ternary/ScalarTripling.lean)
give the coefficients. For any integral polynomial $U$, $U^3$ and
$U(t^3)$ reduce to the same polynomial over $\mathbf F_3$.
[Divided-power lift stability](../../../lean/WittCarryAtlas/Witt/LiftStability.lean)
therefore permits replacing $(U^3)^{3^j}/3^j$ by
$U(t^3)^{3^j}/3^j$ modulo negligible differences. Taking $j=1$
handles the divided ninth power. Taking $j=0$ with $U=T^9$
handles the twenty-seventh power. The division is accounted for
before reduction.

To recover the auxiliary coordinate from the second normalized
ghost, remove the divided ninth and third powers of the first
two responses. The first has order at least $9\cdot2916$.
The second response agrees with the preceding first response
cubed below 5832. Its order is at least 4374. Replacing this cube
by a compatible lift leaves the divided third power unchanged
through 14579 since $5832+2\cdot4374=14580$. The same divided-power
argument now gives the result.

## Remaining finite inputs and conclusions

Only the first response of the fourteen-unit word is needed
through 3889. The table gives the hypotheses of `unprefixed` and `prefixed`
and their conditional Lean conclusions. A noncube term has degree
prime to three.

| Initial zeros | First response leading term | First noncube of that response | First noncube of inner comparison | First noncube after appending 11111 |
|---:|---|---|---|---|
| 0 | $-t^{3889}$ | follows from order | $t^{22846}$ | $-t^{101578}$ |
| 1 | $-t^{3807}$ | $-t^{3889}$ | $t^{22600}$ | $-t^{101332}$ |

The two first-response checks passed outside Lean. Deriving those
delayed terms in Lean remains open. The auxiliary theorem applies
to all initial-zero counts for this fixed unit string, while the
two endpoint deductions use the specific inputs in the table.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Aux18
lake env lean ../research/chapter18/formal18/Audit.lean
```

The targeted build passed. All 12 audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.

From the repository root run

```sh
set -eo pipefail
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o lean/.lake/aux18check
python3 -B research/chapter18/formal18/check.py lean/.lake/aux18check | diff -u research/chapter18/formal18/expected.txt -
```
