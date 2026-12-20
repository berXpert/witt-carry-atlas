# Witt Carry Atlas in Lean

Milestone 01 covers order at the origin and cancellation in formal polynomials.
See [verification status](STATUS.md) for the statements and scope.

## Build and audit

With Git and Elan installed, run the following from the repository root.
Elan reads [lean-toolchain](lean-toolchain) in this directory. The first
Lake command fetches the locked packages and the requested mathlib cache.

```sh
cd lean
lake exe cache get Mathlib.Algebra.Polynomial.RingDivision Mathlib.FieldTheory.Finite.Basic
lake build
lake env lean Audit.lean
cd ..
python3 check.py
```

The cache step is optional. Without it, Lake can compile the dependencies
from source. The [Python checks](../CHECKS.md) need Python 3.10 or newer
with assertions enabled. They are independent of the Lean build.

Lean and mathlib are both v4.30.0. [lakefile.toml](lakefile.toml) pins mathlib
to `c5ea00351c28e24afc9f0f84379aa41082b1188f`.
[lake-manifest.json](lake-manifest.json) locks the transitive Git revisions.
Keep the manifest under version control and leave `.lake/` untracked.

## Using the library

```lean
import WittCarryAtlas

open Polynomial WittCarryAtlas

#check HasOrder.lt_sub_iff
#check Ternary.unique_cancelling_sign
```

- [Order](WittCarryAtlas/Algebra/Order.lean) uses `Polynomial.trailingDegree` for the order in `ℕ∞` and `HasOrder` for a finite value.
- [Sign](WittCarryAtlas/Ternary/Sign.lean) uses `Polynomial.C` to embed the two signs in `(ZMod 3)[X]`.
- [Examples](WittCarryAtlas/Examples/Sign.lean) checks a one-degree rise and complete cancellation.

The [umbrella module](WittCarryAtlas.lean) imports all three. [Audit.lean](Audit.lean)
runs separately so normal imports do not print axiom reports.
