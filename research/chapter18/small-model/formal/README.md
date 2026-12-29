# SM1 · Five-unit affine tests in Lean

Base `0953589edec0d7ade06e585cc1c466662b8148b5`.
[Lean source](../../../../lean/WittCarryAtlas/SmallModel18.lean) ·
[Finite model](../README.md) · [Sparse update](../../support/README.md)

In namespace `WittCarryAtlas.SmallModel18`, `slots` specializes two
sparse pair steps to the five units encoded by Booleans, false for 1
and true for 2. The intermediate leading B coefficient is z and the
intermediate second A coefficient is y. The final B slot at 44 is
zero by the update. At fixed signs (2,1) this leaves the coefficients
of E at 42 and 44 equal to v + xu and xw respectively.

- `membership` proves existence of a history in this recurrence exactly
  off the line u + v = 1.
- `graph_test` proves that the expression for the first coefficient
  equals v − u − 1 and that the expression for degree 132 is nonzero
  whenever the first one vanishes on a selected history. The affine
  decoder returns the corresponding degree.
- `line` and `line_minimal` distinguish the three outcomes at u = 1 and
  force any sufficient reading there to be injective.
- `plane_minimal` excludes every single affine trit with arbitrary
  decoding. Together with `label` this gives the sharp cost of two.

The formal input consists of the specialized recurrence and coefficient
expressions. The identification with actual Witt jets, support gaps,
suffix transfer and normalized contact remain outside this Lean result.
The [integer ghost replay](../check.py) checks the arithmetic separately.

Run from the repository root with the pinned Lean toolchain. Only Std
is required.

```sh
(cd lean && lean WittCarryAtlas/SmallModel18.lean)
```
