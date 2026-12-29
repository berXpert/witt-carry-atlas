# RR35 · Transport by a linear change of variables

Base `aa4e54ddb8c085d00ba480fd78ec25f694aa4f33`.
[Lean source](../../../../lean/WittCarryAtlas/RR35.lean) · [RR32](../../rr32/README.md)

## Formal statement

A chart specifies linear evaluations of a ternary variable space V
on its sites and a collection of extra degree-one readings.
Starting with the constant one in degree zero, close under differences
and multiplication by arbitrary linear forms, increasing degree by one
for each multiplication. The inductive family `Read` defines two spaces
in each degree d. The ordinary readings $C_d$ use only these rules.
The enlarged space $D_d$ also includes the extra readings in degree one.
We use the RR32 quotient construction to form $D_d/C_d$.
Distribution of multiplication over differences makes the variable
action on these classes well defined.

A change from chart A to chart B consists of a site map f from B to A
and a linear substitution L on V with $LZ=Z$. Assume that pulling back
the evaluation of u by f gives the evaluation of Lu, and that pulling
back each extra reading of A gives a member of $D_1$ on B. In particular
the latter condition permits adjustment by ordinary linear readings.

Theorem `Change.preserves` propagates both conditions through every
degree by induction on the construction of readings. The resulting
map on classes is independent of representatives. Theorems
`Change.diff`, `Change.intertwine` and `Change.homogenizer` establish
linearity on representatives and the identities

$$
T_{d+1}(u m)=(Lu)T_d(m),\qquad
T_{d+1}(Z m)=Z T_d(m).
$$

Given changes in both directions with mutually inverse site maps
and mutually inverse substitutions, `Change.equivalence` proves that
L and all $T_d$ are bijective, with a single substitution across all
degrees. The proof does not require an isomorphism of grid ideals.

## Application and limits

For the selected sites use the homogenizer evaluated at one, the raw
jets, and the six RR32 degree-one generators. Generation identifies
$D_d/C_d$ with the full child cokernel. This identification, the
concrete site and substitution checks and orbit separation remain
external to the formal theorem. The axiom audit for the equivalence,
difference and homogenizer theorems reports only `propext` and
`Quot.sound`.

## Replay from the repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR35.lean
)
```
