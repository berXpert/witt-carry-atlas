# When does vulnerability disappear?

The [Lean module](../../../lean/WittCarryAtlas/Fourth17.lean) uses the
[Cycle 4 distance model](../formal4/README.md). A target can be any
function of the word. All readings are ternary. Protection against r
known erasures means every pair with unequal targets differs at more
than r positions. Copies of a checksum count as separate positions.

## How many checks?

Take a starting window L and append readings Q. The theorem
`short_before` shows that every pair still at distance at most r was
already that close in L. Suppose a check c separates all such original
pairs with unequal targets. If the new minimum unequal-target distance
is m, the exact number of additional symbols needed is

$$\max(0,r+1-m).$$

The theorem `repeat_deficit` shows sufficiency by repeating c.
The theorem `deficit_lower` uses a pair attaining m to prove necessity
even for arbitrary new observations. This lower bound alone still
holds if there is no shared separator.

## When can checks stop?

The window `through A k` reads degrees 2 through k inclusive.
The theorem `dist_mono` shows distances cannot decrease. A crossing
at degree k means exactly r differences through k − 1 and a new
difference at k. By `crossing_iff` a pair stays at distance at most r
precisely for endpoints strictly below its crossing.

Suppose every unequal-target pair still short at a base endpoint has
a crossing by K, with K at least the base endpoint. If some such pair
crosses at K, `first_protected` proves protection at an arbitrary
endpoint if and only if it is at least K. For r = 3 this makes the
latest fourth difference decisive. The earlier [eighteen-digit
replay](../prediction/README.md) supplies K = 26865 at base 26784.
The theorem applies equally when the base includes target collisions.

The hypotheses about arithmetic readings, coverage, signs and concrete
degrees are external. The six proofs concern what follows from these
hypotheses. Run from the repository root using Lean 4.30.0.

```sh
bash research/chapter17/formal5/check.sh
```

The script compiles the dependency from source in a temporary directory
and compares all six axiom reports with [the audit](axioms.txt).
Only standard Lean axioms appear.
