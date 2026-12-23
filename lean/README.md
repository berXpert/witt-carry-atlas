# Witt Carry Atlas in Lean

Milestone 01 covers order at the origin and cancellation in formal polynomials.
Milestone 02 defines the experiment using mathlib Witt addition and verifies
the first ternary response.
Milestone 03 proves the recurrence and the order rules for actual words.
Milestone 04a verifies the orders and first coefficients for `1`, `11` and `12`.
Milestone 04b compares both parents `101` and `102` and their four nonzero
children. It proves an identity for the difference between any two repeated
continuations `w11` and `w22`.
Milestone 04c completes the finite positive separation law and verifies both
zero children `10110` and `10220`. A difference-row identity characterizes
the remaining conjecture for words with $d>e$.
Milestone 04d verifies both nonzero children of each zero branch and
determines the exact degree where their second responses first differ.
Milestone 04e proves the second response after a unit, predicts cancellation
on two equal units and gives sufficient conditions for a coefficient symmetry.
Milestone 04f proves the exact highest terms and finite positive orders
of both responses for every prime.
Milestone 05.1 proves the normalized residual identities, stability under
changes of integral lifts and finite positive orders for the entire
difference row and its two-step discrepancies.
Milestone 05.2 proves the ternary scalar bounds and the exact first
two surviving degrees at every positive index for both signs.
Milestone 05.3 proves the signed run law for normalized ternary words,
including the cancellation criterion and a bound at every normalized
ghost index. Tracked internal powers are displaced when $2d<3W$.
Milestone 05.4 proves the quantitative gap, the exact signed boundary
test and the nonzero digit restriction for powers of three. It also
proves a necessary condition for $9W/8<d<7W/6$.
Milestone 05.5 proves the converse with a cancelled center of length
at least four, the signed first term and both exact ratio families.
Every positive index occurs in each family on genuine words. Every
order in the open interval is even.
Milestone 06.1 proves the strict power gap, all three scalar tripling
endpoints and the unconditional R, C, E, O induction. It retains the
special odd comparison from index zero and allows exceptional zeros.
Milestone 06.2 excludes consecutive cancellations for every word.
In R it proves the signed table, exact first returns along units and
the even-length depth law from a tie or above. From a tied R start,
the last-digit cancellation fraction at odd lengths tends to one third.
Milestone 06.3 proves the signed gap transitions and exact trapped returns.
It characterizes the exceptional step without assuming its absence and
proves the arbitrary-prefix count recurrence from length two onward.
Milestone 07 proves the analytic divisibility reduction with five strict
row comparisons. On safe words the second orders below twice the first
are exactly three times the safe unit-ending tie depths. Milestone 08.1 checks full arrays at degrees 5, 13 and 15.
For every word with $e<2d$ and $e\le72$, `Ternary.Rows.six72` proves
$6\mid e$. The target 756 remains open.
Milestone 08.2 proves [the minimum multiplier of 9 for 8/7](WittCarryAtlas/Examples/MinimumScale.lean),
four signed witnesses and the exact safe spectrum in the stated range.
The all-word multiplier rule uses the 08.1 cutoff only at the final stage.
Milestone 08.3 classifies the second orders at arbitrary lengths and proves
the two-zero sign test for $3e=5d$. The [independent signed tests](../exploration/08-3.md#checks)
use the GMP suffix program.
Milestone 08.4 proves [sign balance](WittCarryAtlas/Ternary/SignBalance.lean)
and the [four-branch expansion](WittCarryAtlas/Ternary/FourBranches.lean).
The [population estimates](WittCarryAtlas/Ternary/RiseCounts.lean) count
all digit choices over one safe unit-ending crossing.
Milestone 08.5 classifies short opposite-sign entries and proves
[the eight returns](WittCarryAtlas/Ternary/ReturnLaw.lean). The
[seed](WittCarryAtlas/Ternary/HalvingSeed.lean) uses the existing certificate
for `11`. The [counts](WittCarryAtlas/Ternary/HalvingCounts.lean) distinguish
terminal run length and first sign.
Milestone 08.6 proves the [signed collision](WittCarryAtlas/Ternary/SignedCollision.lean)
and the [residual reduction](WittCarryAtlas/Ternary/Reduction17.lean).
The [two witnesses](WittCarryAtlas/Ternary/Witness17.lean) use a degree-45
certificate. [Mixed returns](WittCarryAtlas/Ternary/Family17.lean) give
weights approaching four from above.
Milestone 08.7 proves [isolation along safe runs](WittCarryAtlas/Ternary/Compare17.lean),
the [27-state law](WittCarryAtlas/Ternary/Pivots17.lean) and
[finite input criteria](WittCarryAtlas/Ternary/FineTest17.lean) for
unbounded pair continuations. The search records remain experimental.
Milestone 09.1 proves [scalar precision](WittCarryAtlas/Witt/PrimeScalar.lean)
and the [quadratic correction](WittCarryAtlas/Witt/QuadraticCarry.lean)
for every prime at least five. Milestone 09.2 propagates the
[row bounds](WittCarryAtlas/Witt/DoublingRows.lean) and proves
[doubling](WittCarryAtlas/Witt/DoublingLaw.lean) and
[uniform first coefficients](WittCarryAtlas/Witt/Population.lean).
Run `python3 foundations/doubling_check.py` from the repository root
for independent finite checks.
Milestone 09.3 proves the [binary sibling trichotomy](WittCarryAtlas/Binary/Branches.lean)
and transfers a [seven-state table](WittCarryAtlas/Binary/CubicRows.lean)
to arbitrary words. [SmallOrders](WittCarryAtlas/Binary/SmallOrders.lean)
and [Counts](WittCarryAtlas/Binary/Counts.lean) classify the first three orders,
their populations and persistence above three. The independent regression command
is `python3 -B foundations/binary_regression.py` at the repository root.
See [verification status](STATUS.md) for the statements and scope.

Milestone 10.1 proves the [rational block laws](WittCarryAtlas/Ratios/Blocks.lean),
[convergence of the F₁ family](WittCarryAtlas/Ratios/Families.lean) and
[zero-tail criterion](WittCarryAtlas/Ratios/Tails.lean).
For independent checks with GMP installed, run from the repository root.

```sh
c++ -std=c++17 -O3 ratios/rational/direct.cpp -lgmpxx -lgmp -o lean/.lake/ratio-direct
python3 lean/tools/ratio_cases.py lean/.lake/ratio-direct
```

Milestone 10.2 proves [abstract reachability](WittCarryAtlas/Ratios/Reachability.lean)
and [termination with local budgets](WittCarryAtlas/Ratios/Termination.lean).
The [exit checker](WittCarryAtlas/Ratios/Routes.lean) and
[coverage tree](WittCarryAtlas/Ratios/PrefixTree.lean) use kernel reduction.
The CSV renderer is outside the proof. To check the literal table against
the CSV and run both independent verifiers from the repository root, use

```sh
python3 lean/tools/exit_rows.py --check
(cd ratios/rational && python3 verify_certificate.py && python3 descent.py)
```

Milestone 10.3 proves [universal rational realization](WittCarryAtlas/Ratios/Realization.lean).
The main declarations are `WittCarryAtlas.Ratios.realize`, `realize_nat` and
`realize_orders` in the same namespace. [Arithmetic](WittCarryAtlas/Ratios/Arithmetic.lean)
gives closure and one explicit suffix. [FixedFamily](WittCarryAtlas/Ratios/FixedFamily.lean)
proves that iterating E₁ at 28/15 gives distinct words of that ratio.

## Signed binomial cancellation

[11.1](WittCarryAtlas/Geometry/Reflection.lean) proves odd-prime reflection for positive Witt coordinates, both readouts and the full difference row. `Geometry.orderAt a f` is the trailing degree of the Taylor polynomial at a, with infinity allowed. [Boundary checks](WittCarryAtlas/Examples/Reflection.lean) cover the binary and coordinate-zero exclusions.

After D1, [12.1](WittCarryAtlas/Binomial/Precision.lean) controls common powers and [12.2](WittCarryAtlas/Binomial/Iterate.lean) iterates signed six-digit returns. The public [12.3 theorem](WittCarryAtlas/Binomial/Prescribed.lean) is `WittCarryAtlas.Binomial.prescribed_orders`. Its stronger form `prescribed_sign` also accepts a minimum first order. Independently, [12.4](WittCarryAtlas/Binomial/Identity.lean) proves `identity_iff` for arbitrary natural first exponent, positive second exponent and a nonzero sign. See the [verification record](STATUS.md#milestone-123-results) for the hypotheses and exact signatures.

## Build and audit

With Git and Elan installed, run the following from the repository root.
Elan reads [lean-toolchain](lean-toolchain) in this directory. The first
Lake command fetches the locked packages and the requested mathlib cache.

```sh
cd lean
lake exe cache get Mathlib.Analysis.SpecificLimits.Basic Mathlib.Algebra.Polynomial.RingDivision Mathlib.FieldTheory.Finite.Basic \
  Mathlib.RingTheory.WittVector.Domain Mathlib.RingTheory.WittVector.InitTail \
  Mathlib.LinearAlgebra.Matrix.CharP Mathlib.LinearAlgebra.Matrix.Determinant.Basic Mathlib.Tactic.FinCases \
  Mathlib.RingTheory.WittVector.Teichmuller Mathlib.Tactic.Ring Mathlib.Tactic.LinearCombination
lake build
lake env lean Audit.lean
cd ..
python3 check.py
python3 exploration/tripling.py
python3 exploration/coverage08.py --extended
python3 lean/tools/coverage_table.py --check
python3 exploration/scale_nine.py
(cd ternary/cancellation && python3 verify.py)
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
#check Ternary.Rows.six72
#check Ternary.Safe.band_nine
#check Ternary.safe_scale_spectrum
#check Examples.minimum_seven_eight
#check Examples.unique_reduced72
#check Examples.second_spectrum_e
#check Examples.even_second_word
#check Ternary.unitEnd.signed_crossing
#check Ternary.stateR.next_signed_iff
#check Witt.U ([0, 1] : List (ZMod 2))
#check Witt.B_eq_sub_coeff
#check Witt.response_top
#check Witt.ghost_row_advance
#check Witt.normalized_append
#check Witt.carryRow_eq
#check Witt.carryRow_advance
#check Witt.wordRow_top
#check Witt.discrepancy_bounds
#check Ternary.scalarD_coeff_product
#check Ternary.scalarD_even
#check Ternary.scalarD_odd
#check Ternary.scalarD_boundary
#check Ternary.scalarD_two_exact
#check Ternary.scalarD_odd_sharp
#check Ternary.scalarD_even_survivors
#check Witt.d_bounds
#check Witt.e_bounds
#check Ternary.B_sibling_separation_word
#check Ternary.repeated_separation_word
#check Ternary.U_nil
#check Ternary.U_append_sign
#check Ternary.unique_cancelling_digit
#check Witt.d_append_zero_gt_iff
#check Certificates.check_sound
#check Examples.branch_coeffs
#check Examples.witness_11
#check Ternary.repeated_difference_order
#check Examples.first_split
#check Examples.witness_1022
#check Ternary.repeated_separation
#check Ternary.B_append_zero
#check Ternary.zero_iff_aux_gt
#check Examples.witness_10110
#check Examples.witness_10220
#check Ternary.first_of_square_lt
#check Ternary.B_sibling_first
#check Ternary.B_sibling_separation
#check Examples.witness_101101
#check Examples.witness_101102
#check Examples.witness_102201
#check Examples.witness_102202
#check Ternary.B_append_sign
#check Ternary.A_repeat_sign
#check Ternary.repeat_gt_iff
#check Ternary.symmetry_from_predecessor
#check Examples.neither_1110
#check Ternary.selected_exists
#check Ternary.center_first
#check Ternary.opposed_ratio
#check Ternary.narrow_iff
#check Ternary.narrow_no_power
#check Ternary.all_ratios
#check Ternary.power_strict_gap
#check Ternary.tripling_sharp
#check Ternary.lift_tripling
#check Ternary.carry_prefix
#check Ternary.stateR.invariants

section
local instance : Fact (Nat.Prime 5) := ⟨by decide⟩
#check Witt.e ([1, 0, 2] : List (ZMod 5))
end
```

The experiment takes a proof of primality through `[Fact p.Prime]`. Lean
finds it automatically for 2 and 3. The local instance above supplies the
proof for 5 without adding any global instances.

- [Order](WittCarryAtlas/Algebra/Order.lean) uses `Polynomial.trailingDegree` for the order in `ℕ∞` and `HasOrder` for a finite value.
- [OrderBounds](WittCarryAtlas/Algebra/OrderBounds.lean) gives lower bounds and the product coefficient at their sum, including zero factors.
- [Sign](WittCarryAtlas/Ternary/Sign.lean) uses `Polynomial.C` to embed the two signs in `(ZMod 3)[X]`.
- [Examples](WittCarryAtlas/Examples/Sign.lean) checks a one-degree rise and complete cancellation.
- [Response](WittCarryAtlas/Witt/Response.lean) proves coordinate independence and change of coefficient ring for every prime and commutative ring.
- [Experiment](WittCarryAtlas/Witt/Experiment.lean) defines `Witt.U`, `Witt.A`, `Witt.B`, `Witt.d` and `Witt.e` on lists of field digits. The first list element is coordinate 1. The readout is coordinate `w.length + 1`.
- [Nonvanishing](WittCarryAtlas/Witt/Nonvanishing.lean) proves the integral and reduced highest terms and finite bounds for every word.
- [FiniteSiblings](WittCarryAtlas/Ternary/FiniteSiblings.lean) gives both ternary separation formulas directly from the word.
- [Empty](WittCarryAtlas/Ternary/Empty.lean) proves the first ternary carry over integral polynomials, maps it to any commutative ring and specializes it to the empty word.
- [Append](WittCarryAtlas/Witt/Append.lean) reduces appending a digit to adding two Teichmüller vectors at any prime.
- [Recurrence](WittCarryAtlas/Ternary/Recurrence.lean) derives the nonzero-digit recurrence over 𝔽₃[X].
- [Children](WittCarryAtlas/Ternary/Children.lean) proves the minimum rule and classifies finite ties by comparing both child orders.
- [Siblings](WittCarryAtlas/Ternary/Siblings.lean) compares opposite digits at two successive Witt coordinates and derives the exact difference between repeated continuations.
- [Difference](WittCarryAtlas/Ternary/Difference.lean) constructs the auxiliary coordinate from the Witt difference of the terminal suffix and its Verschiebung.
- [ZeroPrediction](WittCarryAtlas/Ternary/ZeroPrediction.lean) proves the exact criterion for the proposed second order and sign when $d>e$.
- [UnitResponse](WittCarryAtlas/Ternary/UnitResponse.lean) proves the second Teichmüller carry and the exact unit and repeated-digit formulas.
- [RepeatPredictor](WittCarryAtlas/Ternary/RepeatPredictor.lean) locates the first possible repeated-digit cancellation using `K = B − A³`.
- [ZeroSymmetry](WittCarryAtlas/Ternary/ZeroSymmetry.lean) derives the zero transition of the difference row and a sufficient predecessor criterion for symmetry.
- [ZeroBranch](WittCarryAtlas/Witt/ZeroBranch.lean) proves the order rules for appending zero at any prime.

The [umbrella module](WittCarryAtlas.lean) imports these modules and the modules below. [Audit.lean](Audit.lean)
runs separately so normal imports do not print axiom reports.

## Working with residuals

- [Residual](WittCarryAtlas/Witt/Residual.lean) defines `row`, `wordRow` and `advance` and proves the denominator-free update. [IntegralWord](WittCarryAtlas/Witt/IntegralWord.lean) connects genuine integral lifts to field words.
- [Normalized](WittCarryAtlas/Witt/Normalized.lean) defines `carryF`, `residual` and `normalized` in rational polynomials. [CarryRows](WittCarryAtlas/Witt/CarryRows.lean) identifies the manuscript rows and gives the exact error when changing lifts. [Ternary projection](WittCarryAtlas/Ternary/Residual.lean) recovers the index-zero responses.
- [LiftAgreement](WittCarryAtlas/Witt/LiftAgreement.lean) gives additive agreement through a degree. [LiftStability](WittCarryAtlas/Witt/LiftStability.lean) proves the stronger global comparison for compatible integral representatives. Apply `LiftEq.agree` to restrict it to a cutoff.
- [RowDegree](WittCarryAtlas/Witt/RowDegree.lean) proves the integral degree bound. [RowNonvanishing](WittCarryAtlas/Witt/RowNonvanishing.lean) proves the highest terms and finite positive orders after reduction.

Run `python3 exploration/row_checks.py` from the repository root with
SymPy for the independent full-degree checks at primes 2, 3 and 5.

## Scalar corrections

[Scalar](WittCarryAtlas/Ternary/Scalar.lean) defines `Ternary.scalarD r b`
as $F_{r+1}-F_r$ in the formal variable `Polynomial.X` for integral $b$.
The normalized update subtracts this polynomial. For either integer
sign, [ScalarBounds](WittCarryAtlas/Ternary/ScalarBounds.lean) provides
the inclusive `AgreeThrough` estimates, their sharp two-term extensions
and the corresponding exact survival criteria. The proofs use
[local rational arithmetic](WittCarryAtlas/Witt/LocalRationals.lean),
[precision of finite products](WittCarryAtlas/Ternary/ScalarPrecision.lean)
and [exceptional coefficients](WittCarryAtlas/Ternary/ScalarCoefficients.lean).
See [the scalar note](../exploration/scalar-bounds.md) for the independent
Python checks and the distinction from word orders.

## Checking a coefficient prefix

[Ghost](WittCarryAtlas/Certificates/Ghost.lean) proves the checker sound for
any ternary word, coordinate bound and degree bound. [Orders](WittCarryAtlas/Certificates/Orders.lean)
extracts orders and first coefficients. [SmallWords](WittCarryAtlas/Examples/SmallWords.lean)
contains the first three witnesses. [BranchCertificates](WittCarryAtlas/Examples/BranchCertificates.lean)
checks the common prefix, both parents and one second response per parent.
[PairedBranches](WittCarryAtlas/Examples/PairedBranches.lean) derives all four
child witnesses and the first differing coefficient.
[The auxiliary checker](WittCarryAtlas/Certificates/Difference.lean) reads three
coordinates from one table. [ZeroCertificates](WittCarryAtlas/Examples/ZeroCertificates.lean)
certifies the two auxiliary orders used by [ZeroContinuations](WittCarryAtlas/Examples/ZeroContinuations.lean).
[NextCertificates](WittCarryAtlas/Examples/NextCertificates.lean) checks
one second response per parent. [NextPairs](WittCarryAtlas/Examples/NextPairs.lean)
transfers it to the sibling and proves the two separation degrees.
[NeitherSign](WittCarryAtlas/Examples/NeitherSign.lean) verifies the
prefix `1110` where both repeated digits stop at order 36.
Building the library requires no Python generation step.

From `lean/`, regenerate the candidate tables on standard output with

```sh
python3 tools/ghost_table.py 1 11 12 --cutoff 6
python3 tools/ghost_table.py 10 --cutoff 7
python3 tools/ghost_table.py 101 102 --cutoff 13
python3 tools/ghost_table.py 1011 1022 --cutoff 12
python3 tools/ghost_table.py 10110 --cutoff 36
python3 tools/ghost_table.py 10220 --cutoff 39
python3 tools/ghost_table.py 101101 102201 --cutoff 36
python3 tools/ghost_table.py 11100 --cutoff 36
```

The [generator](tools/ghost_table.py) preserves leading zeros and lifts digit
`2` to `-1`. Cubing then keeps all constant terms in $\{0,1,-1\}$.
Each table includes both terminal coordinates for computing $A$ and $B$.
The generator supplies no trusted facts. Lean uses `decide +kernel` to
verify the integral equations, and `Certificates.check_sound` connects
that check to ordinary Witt addition. An all-zero prefix proves an order
strictly above the cutoff. This can include infinity for arbitrary
polynomials. For normalized words `Witt.d_bounds` and `Witt.e_bounds`
supply finite upper bounds even when the prefix is too short.

To try a larger certificate without editing the library, run after `lake build`

```sh
{
  echo 'import WittCarryAtlas.Certificates.Ghost'
  echo 'open WittCarryAtlas.Certificates'
  python3 tools/ghost_table.py 120102 --cutoff 36
} > .lake/Probe.lean
lake env lean .lake/Probe.lean
```

This checks the table through degree 36. Claiming a particular order
also requires the coefficient tests in `first_of_prefix`.

## Independent search for zero-branch counterexamples

From `lean/`, run `python3 tools/zero_search.py` with assertions enabled.
The script uses the stored graph at 243 to select words and recomputes the
terminal responses with [ghost.py](../ternary/pairs/ghost.py), raising the
cutoff to resolve overflow. This experiment is separate from the Lean
library and the standard quick checks.
