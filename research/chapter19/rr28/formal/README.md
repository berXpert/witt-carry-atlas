# RR28 · Restriction to supported readings

Base `c2b89475cdd9ddca209b1dd1464c5c4483367ac1`.
The [Lean module](../../../../lean/WittCarryAtlas/RR28.lean) uses the
[RR21 quotient](../../rr21/README.md) and [RR26 restriction criterion](../../rr26/formal/README.md).
The argument works in any one degree at any of the four cutoffs.

Let P index the residual sites, V the ternary coefficient space and I
the grid equations in V. Write $J_A$ for coefficients whose readings
vanish on $A\subseteq P$. For a chart U and a selection F, grant the
selection every site outside U, obtaining $A=(P\setminus U)\cup F$.
Restriction induces a surjection
$$
V/(I+J_P)\longrightarrow V/(I+J_A).
$$

* `Model.kernel` characterizes every class in its kernel. A representative
  y in $I+J_A$ can be written $y=i-k$ for a grid equation i and a
  coefficient vector k vanishing on A. Subtracting i keeps the class
  and gives a representative supported in U and zero on F. Conversely
  any such representative gives a kernel class.
* `Model.local_iff` proves that restriction is injective exactly when
  every supported reading zero on $U\cap F$ agrees on U with a
  **supported** grid reading. Matching on U suffices because both
  readings vanish off U. This is the test on the two supported
  spaces used for local bounds.
* `Model.necessary` proves that preservation by F implies this test
  on every U. Granting more sites makes the space of equations
  smaller, so the RR26 criterion still applies.
* `add_bounds` combines injections of index sets into the selected
  parts of pairwise disjoint charts. The injection of their disjoint
  union into F yields the sum of the lower bounds for finite sets.

The model assumes that evaluation respects subtraction. The concrete
carry charts, numerical bounds, attaining witnesses and comparison of
tripling at 36 and 45 are external. Passing the tests separately does
not establish that a joint selection works.

## Replay

From the repository root with the pinned Lean toolchain run

```sh
(
  set -e
  cd lean
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  mkdir "$tmp/WittCarryAtlas"
  export LEAN_PATH="$tmp"
  for mod in RR21 RR26; do
    lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
  done
  lean WittCarryAtlas/RR28.lean
)
```

The four theorems use only `propext`, `Classical.choice` and
`Quot.sound` in the axiom audit.
