# Witt Carry Atlas in Lean

Milestone 01 covers order at the origin and cancellation in formal polynomials.
Milestone 02 defines the experiment using mathlib Witt addition and verifies
the first ternary response.
Milestone 03 proves the recurrence and the order rules for actual words.
See [verification status](STATUS.md) for the statements and scope.

## Build and audit

With Git and Elan installed, run the following from the repository root.
Elan reads [lean-toolchain](lean-toolchain) in this directory. The first
Lake command fetches the locked packages and the requested mathlib cache.

```sh
cd lean
lake exe cache get Mathlib.Algebra.Polynomial.RingDivision Mathlib.FieldTheory.Finite.Basic \
  Mathlib.RingTheory.WittVector.Domain Mathlib.RingTheory.WittVector.InitTail \
  Mathlib.RingTheory.WittVector.Teichmuller Mathlib.Tactic.Ring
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
#check Witt.U ([0, 1] : List (ZMod 2))
#check Witt.B_eq_sub_coeff
#check Ternary.U_nil
#check Ternary.U_append_sign
#check Ternary.unique_cancelling_digit
#check Witt.d_append_zero_gt_iff

section
local instance : Fact (Nat.Prime 5) := ⟨by decide⟩
#check Witt.e ([1, 0, 2] : List (ZMod 5))
end
```

The experiment takes a proof of primality through `[Fact p.Prime]`. Lean
finds it automatically for 2 and 3. The local instance above supplies the
proof for 5 without adding any global instances.

- [Order](WittCarryAtlas/Algebra/Order.lean) uses `Polynomial.trailingDegree` for the order in `ℕ∞` and `HasOrder` for a finite value.
- [Sign](WittCarryAtlas/Ternary/Sign.lean) uses `Polynomial.C` to embed the two signs in `(ZMod 3)[X]`.
- [Examples](WittCarryAtlas/Examples/Sign.lean) checks a one-degree rise and complete cancellation.
- [Response](WittCarryAtlas/Witt/Response.lean) proves coordinate independence and change of coefficient ring for every prime and commutative ring.
- [Experiment](WittCarryAtlas/Witt/Experiment.lean) defines `Witt.U`, `Witt.A`, `Witt.B`, `Witt.d` and `Witt.e` on lists of field digits. The first list element is coordinate 1. The readout is coordinate `w.length + 1`.
- [Empty](WittCarryAtlas/Ternary/Empty.lean) proves the first ternary carry over integral polynomials, maps it to any commutative ring and specializes it to the empty word.
- [Append](WittCarryAtlas/Witt/Append.lean) reduces appending a digit to adding two Teichmüller vectors at any prime.
- [Recurrence](WittCarryAtlas/Ternary/Recurrence.lean) derives the nonzero-digit recurrence over 𝔽₃[X].
- [Children](WittCarryAtlas/Ternary/Children.lean) proves the minimum rule and classifies finite ties by comparing both child orders.
- [ZeroBranch](WittCarryAtlas/Witt/ZeroBranch.lean) proves the order rules for appending zero at any prime.

The [umbrella module](WittCarryAtlas.lean) imports all ten modules. [Audit.lean](Audit.lean)
runs separately so normal imports do not print axiom reports.
