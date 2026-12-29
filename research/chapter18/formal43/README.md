# Cycle 43 · Signed reachability at exactly 17 steps

Base `1b3f59581c2189e2aa73400ba966b4a021628b6a` on
`codex/lean-18-reverse43`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse43.lean)
discharges the graph hypothesis of [Reverse42](../formal42/README.md).

## Certificate

`graph` proves `∀ s t, Walk 17 s t` for the signed states of Reverse42.
It checks all 2,304 ordered pairs, including the diagonal. The proof
only needs witnesses at length 17. It makes no minimality claim.

The internal numbering runs over the second constant, the eight
nonzero midpoint vectors in lexicographic order, and the two surviving
offset scalars. Lean verifies that the numbering covers every signed
state. The two successor tables provide legal outgoing edges, repeating
one when necessary. No completeness claim about those tables is needed.

Each source i has one packed natural number with 18 fields of 48 bits.
Bit j of field n represents a walk of exactly n edges from i to j.
The kernel checks these identities with `decide +kernel`.

* Field zero has just bit i.
* Fields 1 through 17 are the bitwise union of fields 0 through 16
  of the two selected successors.
* Field 17 has all 48 bits.

An induction on n turns any set bit into a walk by prepending a
certified edge. The [generator](rows.py) supplies data only. The
kernel checks the data independently.

## Arithmetic consequence

`recognition` specializes the [signed path test](../synthetic2/README.md#36-which-shifted-ratios-are-arithmetic)
to unrestricted starting support after at least 17 steps from a nonempty
base level at degree at least two. For a six-pair base this gives the
test at $n\ge j+23$ for a suffix of length j. The model still requires
entry at the chosen degree, projection of each realized update and
extension along every legal edge. The proof does not establish those
word-level assumptions or nonempty seeds for the individual deficits.

## Replay

From the repository root, check the exact generated block and then
build and audit the Lean module.

```sh
set -eo pipefail
python3 -B research/chapter18/formal43/rows.py | diff -u - <(
  sed -n '/^-- BEGIN rows.py$/,/^-- END rows.py$/p' lean/WittCarryAtlas/Binomial/Reverse43.lean | sed '1d;$d'
)
cd lean
lake build WittCarryAtlas.Binomial.Reverse43
lake env lean ../research/chapter18/formal43/Audit.lean
```

The block comparison and targeted build passed. Both public theorems
in the [audit](Audit.lean) depend only on `propext`, `Classical.choice`
and `Quot.sound`.
