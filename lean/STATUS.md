# Verification status

**[Milestone 12.3 is proved](#milestone-123-results).** At any reduced rational slope $a/b\ge1$, [prescribed_orders](WittCarryAtlas/Binomial/Prescribed.lean) gives finite residual order at least $ad+H$ for any prescribed nonzero sign and positive $H$. The construction permits an independent minimum depth.

**[Milestone 12.4 is proved](#milestone-124-results).** Exact signed power identities with positive second exponent occur only on the empty word. The proof uses point evaluations and root multiplicities independently of 12.3.

**[Milestone 12.2 is proved](#milestone-122-results).** The six-digit return
preserves the open band on safe unit endings. Arbitrary signed iterations
give growing individual gaps and exact excesses in the strict regime.
Both signed 8/7 families are proved for genuine words.

**[Milestone 12.1 is proved](#milestone-121-results).** Signed binomial orders,
normalization, common exponent factors and precision transfer are polynomial
theorems. The empty identity and the distinct excesses at `121` and `122`
are proved for genuine words.

**[Milestone 10.3 completes the rational realization proof](#milestone-103-results).**
For every rational $r\ge1$ a finite ternary word has positive finite orders
with $e/d=r$. The [public statements](WittCarryAtlas/Ratios/Realization.lean)
cover rational targets, natural cross-products and the original polynomial orders.
The [arithmetic corollaries](WittCarryAtlas/Ratios/Arithmetic.lean) concern
existence of representatives. General minimum scales and verification of the
experimental word arithmetic algorithms remain open.

**[Milestone 10.2 is proved](#milestone-102-results).** Every rational x in (4,6]
has a [finite legal program](WittCarryAtlas/Ratios/Reachability.lean).
The [cycle-free proof](WittCarryAtlas/Ratios/Four.lean) uses unreduced
denominators. A separate [bounded descent](WittCarryAtlas/Ratios/Termination.lean)
proves termination with at most 10b+34 moves per odd-base segment at exponent zero.

**[Milestone 10.1 is proved](#milestone-101-results), including the finishing rules.**
The four [block maps](WittCarryAtlas/Ratios/Blocks.lean) apply to genuine
ternary words. The endpoint 121 qualifies, while 1 gives a
[certified counterexample](WittCarryAtlas/Ratios/Tails.lean) to using the order ratio alone.
Iterating F₁ gives a [rational limit of 4/3](WittCarryAtlas/Ratios/Families.lean).

**[Milestone 09.3 is proved](#milestone-09-results).** The binary sibling responses sum to their parent.
Only `110` and `111` in coordinate order give order three.
The [binary counts](WittCarryAtlas/Binary/Counts.lean) hold at every length from two onward.
An order above three either drops immediately to two on both branches
or stays above three on every continuation.

**[Milestones 09.1 and 09.2 are proved](#milestone-09-results).**
For every prime $p\ge5$, a nonzero initial digit gives order $2^k$
at a positive readout index with $k$ nonzero interior digits.
The [population theorems](WittCarryAtlas/Witt/Population.lean) count
every order and first coefficient, including the silent inputs.
The deferred 08.8 research is independent of this proof.

**[Milestone 08.7 is proved](#milestone-087-results).** A safe unit-ending
$17/9$ position with $9o(R)\ge157d$ forces every later $17/9$ position on
that uninterrupted unit run strictly below the threshold. The first
position may violate it. The [finite input tests](WittCarryAtlas/Ternary/FineTest17.lean)
give bounds for every pair continuation under explicit coefficient
hypotheses. The 4,160 individual inputs and search coverage remain experimental.

**[Milestone 08.6 is proved](#milestone-086-results).** The signed tie occurs.
A [degree-45 certificate](WittCarryAtlas/Ternary/Small17.lean) suffices to
verify the 81-degree delay. The [return family](WittCarryAtlas/Ternary/Family17.lean)
approaches weight four from above, with [exact counts](WittCarryAtlas/Ternary/Counts17.lean)
for each length, weight and final sign within the construction.
The universal residual bound and the insertion barrier remain open.

**[Milestone 08.5 is proved](#milestone-085-results).** Both short entry
classes and the eight returns have signed polynomial proofs. Starting at
`110101102`, the [construction](WittCarryAtlas/Ternary/HalvingFamily.lean)
gives $8^n$ distinct safe words of length $9+6n$ and weight $1/(3\cdot2^n)$.
The signed source tie is characterized and 08.6 proves reachability.
The formal results use neither fractional series nor insertion comparisons.

**[Milestone 08.4 is proved](#milestone-084-results).** Safe trapped words
split evenly by sign, even with zero positions fixed. At $3e=5d$ each safe
unit-ending prefix has at least three unit-pair continuations with the signed
zero progression. [The population theorem](WittCarryAtlas/Ternary/RiseCounts.lean)
counts digit choices. The two formal series studies remain separate.

**[Milestone 08.3 is proved](#milestone-083-results).** The [complete second-order spectrum](WittCarryAtlas/Examples/SecondSpectrum.lean)
is every even integer from 4 and every odd integer from 15. This holds
at arbitrary word lengths without a safety assumption. The [signed crossing](WittCarryAtlas/Ternary/ZeroCrossing.lean)
at $3e=5d$ and the exact $7d$ threshold for signed continuation are proved.
The large paired graph and insertion conjecture remain separate.

**[Milestone 08.2 is proved](#milestone-082-results).** The global minimum
multiplier of $(7,8)$ is 9. The [minimum theorem](WittCarryAtlas/Examples/MinimumScale.lean)
covers words of arbitrary length. In $2e<3d<3e$ the multiplier of two
factors prime to three is divisible by nine on safe words, and for all
words through $e=72$. The [three-source spectrum](WittCarryAtlas/Ternary/ScaleSpectrum.lean)
is exact on safe words when $e=6m$ and $3\nmid m$.

**[Milestone 08.1 is proved](#milestone-081-results).** For every genuine ternary
word with $e<2d$ and $e\le72$, [`Rows.six72`](WittCarryAtlas/Ternary/Coverage15.lean)
proves $6\mid e$. The first exceptional depth, if one occurs, is at
least 24. Independent smaller certificates give cutoffs 36 and 54.
The proposed bound through 756 remains open.

**[Milestone 07 is proved](#milestone-07-results).** A safe word has no completed
exceptional edge. Every safe word with $e<2d$ satisfies $6\mid e$ and has a
safe unit-ending tie witness of depth $e/3$ no longer than the word itself.
The global result requires the no-exception hypothesis. The parameterized cutoff
requires a lower bound on first exceptional depths. Unrestricted exclusion of
exceptions or powers remains open.

[06.3](#milestone-063-results) is proved. Signed zero-gap transitions,
the repeated orders and both trapped return maps are verified. The
[exceptional-step tests](WittCarryAtlas/Ternary/TwoZeros.lean) are
equivalences on unit-ending stems. The occurrence question remains open. For any prefix the last-digit recurrence starts
at length two. The certified counterexample at length one is 10110.

[06.2](#milestone-062-results) is proved for genuine ternary words.
Consecutive cancellations are impossible at every tie, including a possible
tie ending in zero. In R, which holds after any unit, the next tie along
units occurs exactly two steps after declining or four after cancelling.
The count starts at a tied R word and samples the last digit at odd lengths.
It converges to one third. The gap results below use this unit-run analysis.

[06.1 is proved](#milestone-061-results) for normalized ternary Witt words.
The [strict power gap](#strict-power-gap) gives $6d>7W$ whenever $d=3^k$ with $k\ge1$.
The sharp scalar tripling comparison, its transport through integral lifts
and all four unconditional carry states are verified. The [five comparisons](WittCarryAtlas/Ternary/DivisibilityWindows.lean)
now give the additional estimate needed for the analytic reduction.

[05.5](#milestone-055-results) classifies opposed contributions.
The interval $9W/8<d<7W/6$ is equivalent to opposition with a cancelled
center of length at least four. Every order there is even. The possible
ratios are exactly $37/32-1/(16f3^j)$ for $f\in\{1,2\}$ and $j\ge1$.
[05.4](#milestone-054-results) gives the preceding boundary results.
Strict rise forces $8d\ge9W$. Equality is classified by digits and forces
$18\mid d$. A putative order $3^k$ for $k\ge1$ requires $k\ge2$ and
at most $2k-2$ nonzero digits. [05.3](#milestone-053-results)
determines the signed coefficient at the run weight. [05.2](#milestone-052-results)
gives both scalar windows and their sharp endpoints. [05.1](#milestone-051-results)
proves the residual identities, lift stability and highest terms of the
whole difference row at every prime. The higher-coordinate order predictions remain open.
[04f](#milestone-04f-results) covers the original pair. Every normalized
word has nonzero $A,B$ and finite positive orders. [04e.1 and 04e.2](#milestone-04e-results) are proved. In 04e.3 Lean
proves the coefficient symmetry from explicit predecessor conditions.
Its extension to all qualifying words remains open. The earlier
[04d sibling witnesses](#milestone-04d-results) are complete.
The general auxiliary bound in [04c.3](#milestone-04c-results)
remains open. For every ternary word and either sign,
Lean proves $U(wb)=B(w)-bA(w)^2$ from genuine Witt addition. At a finite tie
exactly one sign raises the order. The two milestone 01
examples remain polynomial examples, with no claim of realization by a word.
All proved results have only the displayed hypotheses and no unresolved dependencies.

| Milestone | Depends on | Scope | Status |
|---|---|---|---|
| 01 | mathlib polynomials | Finite orders and the unique cancelling sign | Proved for polynomials |
| 02a | mathlib Witt vectors | [Response](WittCarryAtlas/Witt/Response.lean), locality and change of ring | Proved for every prime and commutative ring |
| 02b | 01, 02a | [Word encoding and orders](WittCarryAtlas/Witt/Experiment.lean) | Proved for Witt words over every prime field |
| 02c | 01, 02a, 02b | [Empty ternary response](WittCarryAtlas/Ternary/Empty.lean) and its order | Proved for the empty Witt word |
| 03a | 02a–02c, 01 sign definition | [Append a digit](WittCarryAtlas/Witt/Append.lean) and [derive the recurrence](WittCarryAtlas/Ternary/Recurrence.lean) | Proved for Witt words |
| 03b | 01, 03a | [Classify the two nonzero children](WittCarryAtlas/Ternary/Children.lean) | Proved for ternary Witt words |
| 03c | 01, 03a zero continuation | [Zero branch](WittCarryAtlas/Witt/ZeroBranch.lean) | Proved for Witt words at every prime |
| 04a | 01–03 | [Orders, first coefficients and cancellation for `1`, `11`, `12`](WittCarryAtlas/Examples/SmallWords.lean) | Proved for Witt words |
| 04b.1 | 03b, 04a checker | [Parents `101` and `102`](WittCarryAtlas/Examples/BranchCertificates.lean) and their cancelling digits | Proved for Witt words |
| 04b.2 | 02–03, 04a checker, 04b.1 | [Sibling identities](WittCarryAtlas/Ternary/Siblings.lean), [children and first difference](WittCarryAtlas/Examples/PairedBranches.lean) | Proved for Witt words |
| 04c.1 | 04b.2 | [Full finite separation law](WittCarryAtlas/Ternary/Siblings.lean) for positive first order | Proved for Witt words |
| 04c.2 | 03c, 04b.2, 04c.3 identities and checker | [Zero continuations `10110` and `10220`](WittCarryAtlas/Examples/ZeroContinuations.lean) | Proved for Witt words |
| 04c.3 | 01–03, 04a checker | [Difference coordinates](WittCarryAtlas/Ternary/Difference.lean) and [zero criterion](WittCarryAtlas/Ternary/ZeroPrediction.lean) | Equivalence proved, universal auxiliary bound open |
| 04d | 03b, 04a checker, 04b.2, 04c.2 | [Two sibling pairs](WittCarryAtlas/Examples/NextPairs.lean) and [exact separation of their second responses](WittCarryAtlas/Ternary/Siblings.lean) | Proved for Witt words |
| 04e.1 | 02–03, 04c.3 coordinates | [Exact second response after a unit](WittCarryAtlas/Ternary/UnitResponse.lean) | Proved for Witt words |
| 04e.2 | 01, 04e.1, 04a checker for example | [Repeated-digit predictor](WittCarryAtlas/Ternary/RepeatPredictor.lean) and [neither sign at 1110](WittCarryAtlas/Examples/NeitherSign.lean) | Proved for Witt words |
| 04e.3 | 04c.3 coordinates, 04e.1–2 | [Sufficient predecessor conditions](WittCarryAtlas/Ternary/ZeroSymmetry.lean) | Conditional proof complete, general reachability open |
| 04f | 01, 02a–b, integral ghosts, 04c–d for corollaries | [Highest terms and finite bounds](WittCarryAtlas/Witt/Nonvanishing.lean), [sibling laws](WittCarryAtlas/Ternary/FiniteSiblings.lean) | Proved for every prime, sibling laws for ternary words |
| 05.1a | 02, 03a | Suffix and difference-row updates and integral ghost recurrence | Proved for all primes |
| 05.1b | 05.1a, 04c difference coordinates for ternary projection | Exact normalized ghost and carry rows for actual lifts | Proved for all primes, explicit ternary projection |
| 05.1c | 05.1b, mathlib prime divisibility | Changes of representatives and additive comparisons | Proved for all primes |
| 05.1 extension | 04f, 05.1a | Highest terms and finite positive orders of all difference coordinates and two-step discrepancies | Proved for all primes |
| 05.2a | 05.1b | [Exact scalar formulas](WittCarryAtlas/Ternary/Scalar.lean) | Proved for ternary signs and zero |
| 05.2b | 05.1c, 05.2a | [Local arithmetic](WittCarryAtlas/Witt/LocalRationals.lean), product precision and exceptional coefficients | Proved for rationals and ternary scalar polynomials |
| 05.2c | 05.2b | [Run-law cutoffs and sharp two-term windows](WittCarryAtlas/Ternary/ScalarBounds.lean) | Proved for ternary scalar polynomials |
| 05.3a | 05.1b–c, 05.2a | [Integral substitution](WittCarryAtlas/Witt/Substitution.lean) and [normalized word update](WittCarryAtlas/Ternary/WordRows.lean) | Proved for all primes with ternary specialization |
| 05.3b | List and natural number arithmetic | [Maximal runs, weights and signed multipliers](WittCarryAtlas/Ternary/Runs.lean) | Proved for ternary lists |
| 05.3c | 05.3a–b, 05.2c | [Signed run law](WittCarryAtlas/Ternary/RunLaw.lean) and cancellation equivalences | Proved for genuine ternary Witt words |
| 05.3 extension | 05.3c, 04f, 05.2c | [Internal powers](WittCarryAtlas/Ternary/InternalPower.lean) | Source bounds proved, displacement under $2d<3W$ |
| 05.4a | 05.3a–c | [Quantitative costs and starting windows](WittCarryAtlas/Ternary/RunGaps.lean) | Proved for ternary words |
| 05.4b | 05.4a, 05.2c, 04f | [Polynomial windows](WittCarryAtlas/Ternary/RunWindows.lean) and [gap](WittCarryAtlas/Ternary/RunBlocks.lean) | Proved for normalized ternary words |
| 05.4c | 05.4b, 05.3c | [Digit restriction and exclusion of order three](WittCarryAtlas/Ternary/RunPowers.lean) | Proved for normalized ternary words |
| 05.4d | 05.4b–c, 05.3c | [Signed endpoint](WittCarryAtlas/Ternary/Boundary.lean) and [digit classification](WittCarryAtlas/Ternary/BoundaryDigits.lean) | Proved, including open-interval necessity |
| 05.5a | Polynomial arithmetic, 05.3b encoding | [Formal transfer](WittCarryAtlas/Ternary/OpposedTransfer.lean) | Proved independently of Witt comparison |
| 05.5b | 05.1–05.5a | [Wider windows](WittCarryAtlas/Ternary/OpposedWindows.lean), [center orders](WittCarryAtlas/Ternary/OpposedOrders.lean) | Proved on genuine words |
| 05.5c | 05.4, 05.5b | [Right neighbor](WittCarryAtlas/Ternary/OpposedRight.lean), [ratio classification](WittCarryAtlas/Ternary/OpposedRatio.lean) | Proved on genuine words |
| 05.5d | 05.5a, 05.5c | [Returning blocks](WittCarryAtlas/Ternary/OpposedLoops.lean), [index construction](WittCarryAtlas/Ternary/OpposedIndices.lean) | Both families at every positive index |
| 05.5 corollary | 05.4–05.5 | [Strict power gap](WittCarryAtlas/Ternary/PowerGap.lean) | Proved |
| 06.1a | 05.1, 05.2 | [Sharp tripling](WittCarryAtlas/Ternary/ScalarTripling.lean) | Proved for scalar polynomials |
| 06.1b | 05.1–05.3, 05.5b, 06.1a | [Row agreement](WittCarryAtlas/Ternary/RowAgreement.lean) and [updates](WittCarryAtlas/Ternary/RowUpdates.lean) | Proved for genuine ternary rows |
| 06.1c | 06.1b | [States and unit steps](WittCarryAtlas/Ternary/CarryStates.lean), [zeros and induction](WittCarryAtlas/Ternary/CarryZeros.lean) | Unconditional on every ternary prefix |
| 06.2a | 03, 06.1 | [Signed table](WittCarryAtlas/Ternary/RunTransitions.lean) | Proved in R |
| 06.2b | 06.1, 06.2a | [Separation](WittCarryAtlas/Ternary/NoConsecutive.lean) | Unconditional |
| 06.2c | 06.2b | [First returns](WittCarryAtlas/Ternary/TieReturns.lean) | Proved in R |
| 06.2d | 06.2c | [Unit pairs](WittCarryAtlas/Ternary/RunPairs.lean) and [populations](WittCarryAtlas/Ternary/TieCounts.lean) | Exact in R for e ≥ 2d, odd-step fraction from ties |
| 06.3a | 06.1–2 | [Traps](WittCarryAtlas/Ternary/TrapRuns.lean), [openings](WittCarryAtlas/Ternary/GapOpen.lean) | Signed, arbitrary positive gap |
| 06.3b | 06.3a | [Two zeros](WittCarryAtlas/Ternary/TwoZeros.lean) | Equivalent tests, no exclusion |
| 06.3c | 04e, 06.1, 06.3a | [Rows](WittCarryAtlas/Ternary/TrapRows.lean), [coefficients](WittCarryAtlas/Ternary/GapCoefficients.lean), [returns](WittCarryAtlas/Ternary/GapReturns.lean) | Exact for trapped stems |
| 06.3d | 04c, 06.2, 06.3a–b | [Suffix counts](WittCarryAtlas/Ternary/SuffixCounts.lean), [defect](WittCarryAtlas/Ternary/FirstDefect.lean), [populations](WittCarryAtlas/Ternary/GapCounts.lean) | Arbitrary prefixes, threshold tests on unit-ending stems |
| 07a | 06.1–3 | [Safety and scales](WittCarryAtlas/Ternary/DivisibilityScales.lean) | Safe inputs, zero bounds include the exceptional edge |
| 07b | 06.1, 07a | [Five comparisons](WittCarryAtlas/Ternary/DivisibilityWindows.lean) | Safe inputs, including the next edge |
| 07c | 07a–b, 06.3b/d | [Source and divisibility](WittCarryAtlas/Ternary/SixDivides.lean) | Safe words, global corollaries conditional |
| 07d | 06.1, 07a–c | [First exception](WittCarryAtlas/Ternary/FirstException.lean) | Shape, suffix bounds and parameterized cutoff |
| 07e | 06.2, 07a–d | [Safe tie spectrum](WittCarryAtlas/Ternary/TieSpectrum.lean) | Explicit witnesses, length bound and converse |
| 08.1a | 07d | [Coverage and test](WittCarryAtlas/Ternary/FiniteCutoff.lean) | Any relational certificate |
| 08.1b | 05.3, 06, 08.1a | [Packing](WittCarryAtlas/Ternary/PackedRows.lean), [finite rows](WittCarryAtlas/Ternary/FiniteRows.lean) | Proved |
| 08.1c | 08.1a–b | [Checker](WittCarryAtlas/Ternary/RowChecker.lean), [degree five](WittCarryAtlas/Ternary/SmallCoverage.lean) | Proved |
| 08.1d | 08.1b–c | [Degree 13](WittCarryAtlas/Ternary/Coverage13.lean), [degree 15](WittCarryAtlas/Ternary/Coverage15.lean) | Proved |
| 08.2a | 04e, 06.3, 07b | [Shift and two zeros](WittCarryAtlas/Ternary/GapScale.lean) | Proved with explicit safety |
| 08.2b | 04b–c, 07d, 08.1d, 08.2a | [Four signed witnesses](WittCarryAtlas/Examples/ScalePairs.lean) | Proved |
| 08.2c | 07c, 08.2a–b | [One zero](WittCarryAtlas/Ternary/ScaleSingle.lean), [sources](WittCarryAtlas/Ternary/ScaleSource.lean), [factor nine](WittCarryAtlas/Ternary/ScaleNine.lean), [minimum](WittCarryAtlas/Examples/MinimumScale.lean) | Safe laws and unconditional minimum |
| 08.2d | 08.2a–c | [Safe spectrum](WittCarryAtlas/Ternary/ScaleSpectrum.lean), [uniqueness](WittCarryAtlas/Examples/ScaleClassification.lean) | Exact safe classification and unconditional finite corollaries |
| 08.3a | 08.1d | [Small exclusions](WittCarryAtlas/Ternary/SecondExclusions.lean) | Proved |
| 08.3b | 05.1, 06.1, 06.3 | [Error rows and zero tails](WittCarryAtlas/Ternary/ZeroTail.lean) | Proved |
| 08.3c | 05.2, 08.1b, 08.3b | [Odd orders](WittCarryAtlas/Ternary/OddSeconds.lean) | Proved |
| 08.3d | 06.1, 08.3a–c | [Tail threshold](WittCarryAtlas/Ternary/ZeroBounds.lean), [exact spectrum](WittCarryAtlas/Examples/SecondSpectrum.lean) | Proved |
| 08.3e | 08.3b, 08.3d | [Signed two-zero crossing](WittCarryAtlas/Ternary/ZeroCrossing.lean) | Proved with sharp continuation test |
| 08.4a | 06.3, 07, 08.3 | [Sign balance](WittCarryAtlas/Ternary/SignBalance.lean) | Proved |
| 08.4b | 07, 08.3 | [Two-zero expansion](WittCarryAtlas/Ternary/CrossingWindow.lean) | Proved |
| 08.4c | 04e, 06.3, 08.3, 08.4b | [Four branches](WittCarryAtlas/Ternary/FourBranches.lean) and [signed cut](WittCarryAtlas/Ternary/CrossingCut.lean) | Proved |
| 08.4d | 06.2, 06.3, 08.4c | [Pair populations](WittCarryAtlas/Ternary/RiseCounts.lean) | Proved |
| 08.5a | 07, 08.2, 08.4 | [EntrySource](WittCarryAtlas/Ternary/EntrySource.lean) | Proved |
| 08.5b | 04e, 04f, 07, 08.5a | [EntryWindows](WittCarryAtlas/Ternary/EntryWindows.lean) · [EntryDiscrepancy](WittCarryAtlas/Ternary/EntryDiscrepancy.lean) | Proved |
| 08.5c | 08.2, 08.4, 08.5a–b | [ReturnWindows](WittCarryAtlas/Ternary/ReturnWindows.lean) · [ReturnLaw](WittCarryAtlas/Ternary/ReturnLaw.lean) | Proved |
| 08.5d | 04a, 08.5a–c | [HalvingSeed](WittCarryAtlas/Ternary/HalvingSeed.lean) · [HalvingFamily](WittCarryAtlas/Ternary/HalvingFamily.lean) | Proved |
| 08.5e | 08.5c–d | [HalvingCounts](WittCarryAtlas/Ternary/HalvingCounts.lean) | Proved |
| 08.6a | 05.2, 06.1, 07, 08.5 | [CollisionAux](WittCarryAtlas/Ternary/CollisionAux.lean) · [CollisionMid](WittCarryAtlas/Ternary/CollisionMid.lean) · [CollisionSource](WittCarryAtlas/Ternary/CollisionSource.lean) · [SignedCollision](WittCarryAtlas/Ternary/SignedCollision.lean) | Proved |
| 08.6b | 04f, 08.5b, 08.6a | [Reduction17](WittCarryAtlas/Ternary/Reduction17.lean) | Proved |
| 08.6c | 08.1, 08.5b, 08.6a–b | [Small17](WittCarryAtlas/Ternary/Small17.lean), [SeedWindows](WittCarryAtlas/Ternary/SeedWindows.lean), [Pivot17](WittCarryAtlas/Ternary/Pivot17.lean), [Witness17](WittCarryAtlas/Ternary/Witness17.lean) | Proved |
| 08.6d | 08.4, 08.5d, 08.6b–c | [Return17](WittCarryAtlas/Ternary/Return17.lean), [Family17](WittCarryAtlas/Ternary/Family17.lean) | Proved |
| 08.6e | 08.6d | [Counts17](WittCarryAtlas/Ternary/Counts17.lean) | Proved |
| 08.7a | 07, 08.4, 08.6d | [Sharp17](WittCarryAtlas/Ternary/Sharp17.lean) | Proved |
| 08.7b | 08.7a, mathlib derivative | [Model17](WittCarryAtlas/Ternary/Model17.lean) | Proved |
| 08.7c | 08.6b,d, 08.7a–b | [Parameter17](WittCarryAtlas/Ternary/Parameter17.lean), [Compare17](WittCarryAtlas/Ternary/Compare17.lean) | Proved |
| 08.7d | 08.7a,c | [State17](WittCarryAtlas/Ternary/State17.lean), [Pivots17](WittCarryAtlas/Ternary/Pivots17.lean), [Graph17](WittCarryAtlas/Ternary/Graph17.lean) | Proved |
| 08.7e | 08.6d, 08.7a–c | [FineParameter17](WittCarryAtlas/Ternary/FineParameter17.lean), [FineTransport17](WittCarryAtlas/Ternary/FineTransport17.lean), [FineModel17](WittCarryAtlas/Ternary/FineModel17.lean), [FineTest17](WittCarryAtlas/Ternary/FineTest17.lean) | Proved |
| 08 | Further certificate and transition proofs | Larger graphs, overflow identities and minimal scales | Open |
| 09.1 | 05.1, 05.2 product identity, 05.3 substitution | [DoublingBounds](WittCarryAtlas/Witt/DoublingBounds.lean), [PrimeScalar](WittCarryAtlas/Witt/PrimeScalar.lean), [QuadraticCarry](WittCarryAtlas/Witt/QuadraticCarry.lean) | Proved |
| 09.2 | 01, 02, 04f, 05.1, 09.1 | [DoublingRows](WittCarryAtlas/Witt/DoublingRows.lean), [DoublingLaw](WittCarryAtlas/Witt/DoublingLaw.lean), [DigitCounts](WittCarryAtlas/Witt/DigitCounts.lean), [Population](WittCarryAtlas/Witt/Population.lean) | Proved |
| 09.3a | 01–04f, 05.1, 05.3 substitution, 09.2 endpoints | [Branches](WittCarryAtlas/Binary/Branches.lean), [Precision](WittCarryAtlas/Binary/Precision.lean), [CubicTable](WittCarryAtlas/Binary/CubicTable.lean), [CubicRows](WittCarryAtlas/Binary/CubicRows.lean), [SmallOrders](WittCarryAtlas/Binary/SmallOrders.lean) | Proved |
| 09.3b | 09.3a, 09.2 finite sums | [Counts](WittCarryAtlas/Binary/Counts.lean) | Proved |
| 10.1a | 04a, 06.1–06.3 | [Admissible](WittCarryAtlas/Ratios/Admissible.lean) | Proved |
| 10.1b | 10.1a, 04e and the signed row comparisons | [Opening](WittCarryAtlas/Ratios/Opening.lean), [Drift](WittCarryAtlas/Ratios/Drift.lean), [Endpoint](WittCarryAtlas/Ratios/Endpoint.lean), [Factor](WittCarryAtlas/Ratios/Factor.lean), [PrefixWindow](WittCarryAtlas/Ratios/PrefixWindow.lean), [Repetition](WittCarryAtlas/Ratios/Repetition.lean) | Proved |
| 10.1c | 10.1b and 06.3 | [Fork](WittCarryAtlas/Ratios/Fork.lean), [Bridge](WittCarryAtlas/Ratios/Bridge.lean), [Right](WittCarryAtlas/Ratios/Right.lean), [Blocks](WittCarryAtlas/Ratios/Blocks.lean) | Proved |
| 10.1d | 10.1a, 10.1c and mathlib limits | [Families](WittCarryAtlas/Ratios/Families.lean) | Proved |
| 10.1e | 10.1b–c, 04b, 06.3 and 08.2 | [Ending](WittCarryAtlas/Ratios/Ending.lean), [LowRows](WittCarryAtlas/Ratios/LowRows.lean), [Tails](WittCarryAtlas/Ratios/Tails.lean) | Proved |
| 10.2a | Rational arithmetic and powers in mathlib | [Affine](WittCarryAtlas/Ratios/Affine.lean), [Programs](WittCarryAtlas/Ratios/Programs.lean) | Proved |
| 10.2b | 10.2a and integer maxima | [Maxima](WittCarryAtlas/Ratios/Maxima.lean), [Four](WittCarryAtlas/Ratios/Four.lean) | Proved |
| 10.2c | 10.2a–b and kernel reduction | [Intervals](WittCarryAtlas/Ratios/Intervals.lean), [Routes](WittCarryAtlas/Ratios/Routes.lean), [ExitSound](WittCarryAtlas/Ratios/ExitSound.lean), [ExitRows](WittCarryAtlas/Ratios/ExitRows.lean) | Proved |
| 10.2d | 10.2c and lists | [PrefixTree](WittCarryAtlas/Ratios/PrefixTree.lean) | Proved |
| 10.2e | 10.2a–d | [Itinerary](WittCarryAtlas/Ratios/Itinerary.lean), [Reachability](WittCarryAtlas/Ratios/Reachability.lean) | Proved |
| 10.2e extension | 10.2a–d and the walk lemmas of 10.2e | [Budget](WittCarryAtlas/Ratios/Budget.lean), [RouteCost](WittCarryAtlas/Ratios/RouteCost.lean), [Phases](WittCarryAtlas/Ratios/Phases.lean), [LocalBound](WittCarryAtlas/Ratios/LocalBound.lean), [Termination](WittCarryAtlas/Ratios/Termination.lean) | Proved |
| 10.3a | 10.1a–d, 10.2a and 04f | [BlockRatios](WittCarryAtlas/Ratios/BlockRatios.lean), [Interpret](WittCarryAtlas/Ratios/Interpret.lean) | Proved |
| 10.3b | 10.3a and 10.2e | [Central](WittCarryAtlas/Ratios/Central.lean) | Proved |
| 10.3c | 10.3b, 04b and 10.1e | [UnitRange](WittCarryAtlas/Ratios/UnitRange.lean) | Proved |
| 10.3d | 10.3c and the 10.1e signed zero-tail law | [UpperRange](WittCarryAtlas/Ratios/UpperRange.lean) | Proved |
| 10.3e | 10.3c–d and 04f | [Realization](WittCarryAtlas/Ratios/Realization.lean) | Proved |
| 10.3f | 10.3e for arithmetic, 10.1 and 10.3a–d for the explicit suffix | [Arithmetic](WittCarryAtlas/Ratios/Arithmetic.lean) | Proved |
| 10.3g | 10.3a–b, 10.3f and rational square reflection | [FixedRatios](WittCarryAtlas/Ratios/FixedRatios.lean), [FixedFamily](WittCarryAtlas/Ratios/FixedFamily.lean), [ReciprocalFixed](WittCarryAtlas/Ratios/ReciprocalFixed.lean) | Proved |
| 12.1a | 01, 05.5 | [Order](WittCarryAtlas/Binomial/Order.lean) | Proved for polynomials |
| 12.1b | 12.1a, 08.7 | [Normalize](WittCarryAtlas/Binomial/Normalize.lean) | Proved for polynomials |
| 12.1c | 12.1b, mathlib | [Precision](WittCarryAtlas/Binomial/Precision.lean) | Proved for polynomials |
| 12.1d | 04a, 04f, 06.3, 12.1b | [Examples](WittCarryAtlas/Binomial/Examples.lean) | Proved for Witt words |
| 12.2a | 07, 08.2, 08.4 | [Block](WittCarryAtlas/Binomial/Block.lean) | Proved for Witt words |
| 12.2b | 12.1b, 12.2a | [Return](WittCarryAtlas/Binomial/Return.lean) | Proved for Witt words |
| 12.2c | 12.1c–d, 12.2b | [Iterate](WittCarryAtlas/Binomial/Iterate.lean) | Proved for Witt words |
| 12.2d | 04b–c, 08.2, 12.2c | [Seed](WittCarryAtlas/Binomial/Seed.lean), [Families](WittCarryAtlas/Binomial/Families.lean) | Proved for Witt words |
| 12.3a | 10.3, 12.2 | [SafeProgram](WittCarryAtlas/Binomial/SafeProgram.lean) | Proved for Witt words |
| 12.3b | 12.3a | [Jets](WittCarryAtlas/Binomial/Jets.lean), [TieGap](WittCarryAtlas/Binomial/TieGap.lean), [Middle](WittCarryAtlas/Binomial/Middle.lean), [Endpoints](WittCarryAtlas/Binomial/Endpoints.lean), [DividedCube](WittCarryAtlas/Binomial/DividedCube.lean) | Proved for Witt words |
| 12.3c | 12.3b | [TailGap](WittCarryAtlas/Binomial/TailGap.lean), [HighGap](WittCarryAtlas/Binomial/HighGap.lean), [SignedGap](WittCarryAtlas/Binomial/SignedGap.lean) | Proved for Witt words |
| 12.3d | 04f, 12.3c | [Prescribed](WittCarryAtlas/Binomial/Prescribed.lean) | Proved for Witt words |
| 12.4 | 04f, 05.3, 12.1d | [IdentityValues](WittCarryAtlas/Binomial/IdentityValues.lean), [Identity](WittCarryAtlas/Binomial/Identity.lean) | Proved for Witt words |

## Scope and interpretation

- **Experiment** refers to [README, The experiment](../README.md#the-experiment).
- **Classification** refers to [Ternary Witt carries, Classification](../ternary/cancellation/cancellation.md#classification) and its [tie definition](../ternary/cancellation/cancellation.md#the-result).
- **Examples** refers to [the proof plan](../LEAN-PLAN.md), milestone 01, item 3.
- **Setup** refers to [the run law, Setup](../ternary/orders/run-law.md#setup) and [the response definition](../foundations/witt-response-proof.md#result).
- **Lift** refers to [the response proof, §1](../foundations/witt-response-proof.md#1-make-the-carry-polynomial-precise) and the empty-word target in [the proof plan](../LEAN-PLAN.md), milestone 02.
- **Carry** refers to [the divisibility note, §1](../ternary/divisibility/witt-divisibility.md#1-a-carry-estimate-with-a-larger-range-of-agreement), specifically the formula for the next response.
- **Witnesses** refers to [the proof plan](../LEAN-PLAN.md), milestone 04 items 1 and 3, and the [independent Python examples](../ternary/divisibility/examples.py).
- **Paired branches** refers to [the pair classification, section 2](../ternary/pairs/witt-pair-classification.md#2-what-reducing-the-fraction-loses), milestone 04 items 2–3 of [the plan](../LEAN-PLAN.md) and the 04b extension to both signs. The exact identities below are additional derivations.
- **Zero continuations** refers to milestone 04 items 2–3 in [the plan](../LEAN-PLAN.md), the [carry rows](../ternary/cancellation/cancellation.md#carry-rows-for-the-general-proof), and the 04c question about $d>e$.
- **Next pairs** refers to [the 04d handover](../exploration/HANDOVER.md#why-one-more-certificate-should-suffice) and [the plan](../LEAN-PLAN.md), milestone 04 items 2–3.

Write $o(f)$ for `f.trailingDegree` and $f_i$ for `f.coeff i`. The
parameter $t$ is `Polynomial.X`. In the notes, “leading” at the origin
means the **lowest** nonzero coefficient. For $o(B)=2d$ this is $B_{2d}$,
which is `B.trailingCoeff`. Mathlib's `B.leadingCoeff` refers to the highest
degree. For instance, $t^4-t^5$ has first coefficient $1$ and highest
coefficient $-1$.

A strict rise permits $o(0)=∞$ by `Polynomial.trailingDegree_eq_top`.
The checked example $A=t^2$, $B=t^4$, $b=1$ shows why finite input
orders alone cannot guarantee a finite new order. No milestone 01 claim
required a correction.

**Scope of the order rules.** The general polynomial rules include infinity.
For normalized Witt words [04f](#milestone-04f-results) excludes infinity
for both responses, including the child after a strict rise. The spacing
laws and the [open conjectures](../OPEN-QUESTIONS.md) remain separate.

## Milestone 01 results

The field $K$ is arbitrary in [Order](WittCarryAtlas/Algebra/Order.lean).
All indices are natural numbers, including zero. In [Sign](WittCarryAtlas/Ternary/Sign.lean)
and [Examples](WittCarryAtlas/Examples/Sign.lean), $K=𝔽_3$ and $P_b=B-bA^2$.
Dependencies list key lemmas, including private helpers where relevant.
The [exact signatures](#exact-signatures) include the binders.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Experiment | `WittCarryAtlas.HasOrder` | $o(f)=n$ as an equality in $ℕ∞$ | `Polynomial.trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.not_hasOrder_zero` | Zero has no finite order | `trailingDegree_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.HasOrder.coeff_ne_zero` | $o(f)=m ⇒ f_m≠0$ | `not_hasOrder_zero`, `coeff_natTrailingDegree_ne_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.hasOrder_iff` | $o(f)=m$ iff all lower coefficients vanish and $f_m≠0$ | `HasOrder.coeff_ne_zero`, `Finset.le_min`, `trailingDegree_le_of_ne_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.lt_order_iff` | $m<o(f)$ iff $f_i=0$ for every $i≤m$ | `coeff_eq_zero_of_lt_trailingDegree`, `WithTop.coe_lt_iff`, `HasOrder.coeff_ne_zero` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.mul` | $o(f)=m, o(g)=n ⇒ o(fg)=m+n$ | `trailingDegree_mul` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sq` | $o(f)=m ⇒ o(f^2)=2m$ | `HasOrder.mul` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.coeff_sq` | $o(f)=m ⇒ (f^2)_{2m}=f_m^2$ | `coeff_mul_natTrailingDegree_add_natTrailingDegree` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sub_of_ne` | $o(f)=m, o(g)=n, m≠n ⇒ o(f-g)=\min(m,n)$ | `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sub_of_coeff_ne` | $o(f)=o(g)=m, f_m≠g_m ⇒ o(f-g)=m$ | `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.lt_sub_iff` | If $o(f)=o(g)=m$, then $m<o(f-g)$ iff $f_m=g_m$ | `lt_order_iff`, `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Experiment | `WittCarryAtlas.Ternary.IsSign` | $b=1$ or $b=-1$ in $𝔽_3$ | `ZMod 3` | Definition |
| Classification | `WittCarryAtlas.Ternary.order_of_ne` | $o(A)=d, o(B)=e, e≠2d, b=±1 ⇒ o(P_b)=\min(e,2d)$ | `HasOrder.sub_of_ne`, `scaled_sq_order` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.cancels_iff` | If $o(A)=d$, for arbitrary $B,b$, $(P_b)_{2d}=0$ iff $b=B_{2d}$ | `scaled_sq_coeff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.unique_cancelling_sign` | $o(A)=d, o(B)=2d ⇒$ exactly one sign kills $(P_b)_{2d}$ | `cancels_iff`, `sign_of_ne_zero`, `HasOrder.coeff_ne_zero` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.order_gt_iff` | For $o(A)=d, o(B)=2d, b=±1$, $2d<o(P_b)$ iff $b=B_{2d}$ | `HasOrder.lt_sub_iff`, `scaled_sq_order`, `scaled_sq_coeff` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.order_of_other_sign` | $o(A)=d, o(B)=2d, b=±1, b≠B_{2d} ⇒ o(P_b)=2d$ | `HasOrder.sub_of_coeff_ne`, `scaled_sq_order`, `scaled_sq_coeff` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.tie_iff_orders_ne` | If $o(A)=d, o(B)=e$, then $e=2d$ iff $o(P_1)≠o(P_{-1})$ | `order_of_ne`, `order_gt_iff`, `order_of_other_sign`, `sign_of_ne_zero` | Proved for polynomials |
| Examples | `WittCarryAtlas.Examples.one_step_rise` | $A=t^2, B=t^4+t^5$ give $o(P_1)=5, o(P_{-1})=4$ | `trailingDegree_X_pow`, `HasOrder.sub_of_ne`, `order_of_other_sign` | Proved for polynomials |
| Examples | `WittCarryAtlas.Examples.complete_cancellation` | $A=t^2, B=t^4$ give $P_1=0, o(P_1)=∞, o(P_{-1})=4$ | `trailingDegree_eq_top`, `trailingDegree_X_pow`, `order_of_other_sign` | Proved for polynomials |

The private helpers `sign_of_ne_zero` and `scaled_sq_coeff` use
`ZMod.pow_card_sub_one_eq_one` at $p=3$. The former uses `sq_eq_one_iff`,
and the latter uses `HasOrder.coeff_sq` and `coeff_C_mul`.
`scaled_sq_order` uses `HasOrder.sq`, `trailingDegree_mul` and `trailingDegree_C`.

## Milestone 02 results

For a prime $p$, write $[t]$ for `WittVector.teichmuller p t` and
$u_n(x,t)=(x+[t])_n-x_n$. Subtraction here is in the coefficient ring $R$.
The proof splits $x$ into a prefix and a tail. The tail is an $n$-fold
Verschiebung, so its contribution at $n$ is additive. Removing that contribution
leaves only the prefix, even when the terminal digit is nonzero.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Setup | `WittCarryAtlas.Witt.response` | $u_n(x,t)$ for any commutative $R$, $x∈W_p(R)$, $t∈R$, $n∈ℕ$ | Witt addition, `teichmuller` | Definition |
| Lift | `WittCarryAtlas.Witt.map_response` | Any ring homomorphism $f:R→S$ takes $u_n(x,t)$ to $u_n(W_p(f)x,f(t))$ | `WittVector.map_coeff`, `map_teichmuller` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.coeff_add_of_zero_below` | If $y_i=0$ for $i<n$, then $(x+y)_n=x_n+y_n$ | `eq_iterate_verschiebung`, `coeff_add_verschiebung_iterate`, `add_coeff_zero` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.response_congr` | Agreement at every $i<n$ gives equal responses at $n$ for fixed $t$ | `response_init`, `coeff_add_of_zero_below` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.add_teichmuller_coeff_congr` | Agreement at every $i≤n$ gives equal raw sums at $n$ for fixed $t$ | `response_congr` | Proved for Witt vectors |

A word $w$ is a list of elements of $ℤ/pℤ$. Write $L$ for its length,
$x$ for its padded input and $s=x+[X]$. The encoding alone works for
any natural modulus. The Witt operations and orders below use a prime $p$.
The length is part of the experiment. In particular, the padded vector alone
cannot distinguish $w$ from $w0$. Their readout positions differ by one.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Experiment | `WittCarryAtlas.Witt.input` | $x=(1,C(w_0),…,C(w_{L-1}),0,0,…)$ | `WittVector.mk`, list lookup, `Polynomial.C` | Definition |
| Experiment | `WittCarryAtlas.Witt.input_zero` | $x_0=1$ | `input` | Proved for Witt words |
| Setup | `WittCarryAtlas.Witt.input_interior` | $i<L ⇒ x_{i+1}=C(w_i)$ | `List.getElem?_eq_getElem` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_padding` | $L≤i ⇒ x_{i+1}=0$ | `List.getElem?_eq_none` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_append_zero` | $w0$ and $w$ have identical padded inputs | `input_padding`, `List.getElem?_append_left` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_nil` | The empty list encodes Witt one for every prime | `input_zero`, `input_padding`, Witt one coefficients | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.U` | $U(w)=u_{L+1}(x,X)$ | `input`, `response` | Definition |
| Experiment | `WittCarryAtlas.Witt.A` | $A(w)=U(w)$ | `U` | Abbreviation |
| Experiment | `WittCarryAtlas.Witt.B` | $B(w)=U(w0)-A(w)$ | `U`, `A` | Definition |
| Experiment | `WittCarryAtlas.Witt.d` | $d(w)=o(A(w))$ in $ℕ∞$ | `A`, `trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.Witt.e` | $e(w)=o(B(w))$ in $ℕ∞$ | `B`, `trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.Witt.d_eq_iff` | For $n∈ℕ$, $d(w)=n$ iff `HasOrder (A w) n` | `d`, `HasOrder` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.e_eq_iff` | For $n∈ℕ$, $e(w)=n$ iff `HasOrder (B w) n` | `e`, `HasOrder` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.U_eq_coeff` | $U(w)=s_{L+1}$ | `input_padding`, `response` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.B_eq_sub_coeff` | $B(w)=s_{L+2}-s_{L+1}$ from one sum | `input_append_zero`, `U_eq_coeff` | Proved for Witt words |
| Setup | `WittCarryAtlas.Witt.response_append` | For any suffix $v$, $u_{L+1}(\mathrm{input}(wv),X)=U(w)$ | `response_congr`, `List.getElem?_append_left` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.response_one` | $p=3$, any commutative $R$, $t∈R ⇒ u_1(1,t)=-t-t^2$ | `teichmuller_carry` at $a=1$ | Proved for Witt vectors |
| Lift | `WittCarryAtlas.Ternary.U_nil` | $p=3 ⇒ U([])=-X-X^2$ in $𝔽_3[X]$ | `input_nil`, `response_one` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.d_nil` | $p=3 ⇒ d([])=1$ | `U_nil`, `HasOrder.sub_of_ne`, `trailingDegree_X_pow` | Proved for Witt words |

### Integral calculation and future comparisons

Milestone 03 generalizes the empty-word calculation to two inputs.
For $s=[a]+[b]$, `integral_carry` expands `ghostComponent 1` to get
$3s_1+(a+b)^3=a^3+b^3$ and cancels 3 in a characteristic-zero integral
domain. Applying this to variables in `MvPolynomial R ℤ` and using
`map_response` along `MvPolynomial.counit R` gives $s_1=-a^2b-ab^2$
in any commutative ring $R$. Taking $a=1$ and $b=X$ in $𝔽_3[X]$
recovers $-X-X^2$. This uses neither division in characteristic three
nor injectivity of a ghost map.

The definition of the experiment uses ordinary Witt addition. Any alternate response $F_p(w)$ must
satisfy $F_p(w)=U(w)$ for every prime and word in its claimed domain.
For a recurrence defined on every coordinate the corresponding goal is
$F_p(x,t,n)=u_n(x,t)$ under its stated input hypotheses. A recurrence
using integral lifts also needs integrality and independence of lift
where applicable. Milestone 04a proves such a comparison for exact integral
prefix certificates. Milestone 05.1 proves the general change of lifts
for the manuscript expressions. The Python implementation itself remains outside Lean.

## Milestone 03 results

### 03a · Appending a digit

Let $N$ be the old terminal index, $V$ Verschiebung, and $x$ the padded
input. Appending $b$ adds $V^N[C(b)]$ to $x$ since the coordinate supports
are disjoint. Reassociate the Witt sum so that the digit is added after
the perturbation. Dropping the first $N$ coordinates of $x+[X]$ gives
a vector starting at $A(w)$. By locality, the change one coordinate
later depends only on that first entry. Thus the entire correction to
$U(w0)$ is coordinate one of $[A(w)]+[C(b)]$. In the ternary case this
is $-bA^2-b^2A$. For either sign, $b^2=1$ cancels the linear term of
$U(w0)=A+B$. This derives the recurrence directly from Witt addition
without requiring any agreement theorem for higher ghost residuals.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Setup | `WittCarryAtlas.Witt.coeff_add_verschiebung_iterate` | Any prime and commutative ring, $(x+V^n y)_{n+k}=(\mathrm{shift}_n(x)+y)_k$ | `init_add_tail`, `eq_iterate_verschiebung`, `iterate_map_add`, `coeff_add_of_disjoint` | Proved for Witt vectors |
| Experiment | `WittCarryAtlas.Witt.input_append_digit` | Any prime and digit, $x(wb)=x(w)+V^N[C(b)]$ | `input_padding`, `coeff_add_of_disjoint`, `iterate_verschiebung_coeff` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.U_append_zero` | Any prime, $U(w0)=A+B$ | Definition of `B` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.U_append_digit` | Any prime and digit, $U(wb)=U(w0)+u_1([A],C(b))$ | `input_append_digit`, `coeff_add_verschiebung_iterate`, `response_congr`, `U_eq_coeff` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.teichmuller_carry` | $p=3$, any commutative ring, $u_1([a],b)=-a^2b-ab^2$ | `integral_carry`, `map_response`, `MvPolynomial.counit` | Proved for Witt vectors |
| Classification | `WittCarryAtlas.Ternary.U_append_sign` | $p=3$, $b=±1 ⇒ U(wb)=B-bA^2$, no order hypotheses | `U_append_digit`, `U_append_zero`, `teichmuller_carry`, `sq_eq_one_iff` | Proved for Witt words |

### 03b · Nonzero children

Here $p=3$, $b$ is either sign, and $d,e$ are the orders of the parent.
A **finite tie** means $d=n$ and $e=2n$ for a natural number $n$. Using
$e=2d$ alone in extended orders would also include $d=e=∞$, where both
terms vanish and the children have identical responses. This is a logical
edge case excluded for genuine words by 04f. The original tie proof
allows full cancellation at the polynomial level.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Classification | `WittCarryAtlas.order_sub_of_ne` | Any field, $o(f)≠o(g) ⇒ o(f-g)=\min(o(f),o(g))$, including infinity | `HasOrder.sub_of_ne`, `trailingDegree_eq_natTrailingDegree` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_of_ne` | $e≠2d ⇒ d(wb)=\min(e,2d)$ | `U_append_sign`, `order_sub_of_ne`, `trailingDegree_mul` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_eq_top_iff` | $d(wb)=∞$ iff $B=bA^2$ | `U_append_sign`, `trailingDegree_eq_top` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_gt_iff` | At a finite tie, $d(wb)>2n$ iff $b=B_{2n}$ | `U_append_sign`, `order_gt_iff` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_other_sign` | At a finite tie, $b≠B_{2n} ⇒ d(wb)=2n$ | `U_append_sign`, `order_of_other_sign` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.unique_cancelling_digit` | At a finite tie, exactly one sign gives $d(wb)>2n$ | `unique_cancelling_sign`, `cancels_iff`, `d_append_sign_gt_iff` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.children_ne_iff_finite_tie` | For every word, the two sign orders differ iff the parent has a finite tie | `d_append_sign_of_ne`, `U_append_sign`, `tie_iff_orders_ne` | Proved for Witt words |

### 03c · Zero child

All four rules hold for every prime. At equal finite orders the criterion
is necessary and sufficient. It supplies no upper bound on the rise.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Carry | `WittCarryAtlas.Witt.d_append_zero_eq_top_iff` | $d(w0)=∞$ iff $A=-B$ | `U_append_zero`, `trailingDegree_eq_top` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_of_ne` | $d≠e ⇒ d(w0)=\min(d,e)$ | `U_append_zero`, `order_sub_of_ne`, `trailingDegree_neg` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_gt_iff` | For $d=e=n∈ℕ$, $d(w0)>n$ iff $A_n=-B_n$ | `U_append_zero`, `HasOrder.lt_sub_iff`, `coeff_neg` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_of_coeff_ne` | $d=e=n∈ℕ$, $A_n≠-B_n ⇒ d(w0)=n$ | `U_append_zero`, `HasOrder.sub_of_coeff_ne`, `coeff_neg` | Proved for Witt words |

## Milestone 04a results

All three statements concern genuine ternary Witt addition, with no
hypotheses on the orders or coefficients. A first coefficient means the
coefficient at the least nonzero degree in $𝔽_3[X]$.

| Interior word | $d$ | $e$ | $[X^d]A$ | $[X^e]B$ |
|---|---:|---:|---:|---:|
| `1` | 2 | 4 | −1 | 1 |
| `11` | 5 | 6 | −1 | −1 |
| `12` | 4 | 6 | −1 | −1 |

### Why the two signs differ

The checked parent coefficients give $A(1)=-X^2+X^3$ through degree 3
and $B(1)=X^4$ through degree 5. Consequently $A(1)^2=X^4+X^5$ through
degree 5 since $2(-1)(1)=-2=1$ in the field. The recurrence gives

$$
[X^4]A(1b)=1-b,\qquad [X^5]A(1b)=-b.
$$

Thus $b=1$ kills degree 4 and leaves $-1$ at degree 5. For $b=2=-1$,
degree 4 already has coefficient $-1$. Both first orders follow from
the parent and milestone 03. The child tables certify the second orders
and their coefficients independently of any general spacing claim.

### Why finite tables suffice

Let $x$ be the normalized input lifted to integer constants, $y=x+[X]$
the genuine Witt sum over $ℤ[X]$, and $T(i,r,k)$ a supplied integer.
The intended value is $[X^k]y_i^{3^r}$. For coordinate bound $m$ and
degree bound $N$, [the checker](WittCarryAtlas/Certificates/Ghost.lean)
checks every diagonal $i+r=n≤m$ and every $0≤k≤N$.

1. For $r>0$, check the entry by cubing the previous column using convolution.
   Products at degree $k$ only depend on degrees through $k$.
2. Check the integral ghost equation
   $\sum_{i=0}^n 3^i T(i,n-i,k)=[X^k]\left(\mathrm{ghost}_n(x)+X^{3^n}\right)$.
   The preceding cubing checks determine all terms with $i<n$. The last
   unknown is multiplied by $3^n$, which is cancellable over $ℤ$.
3. Induction therefore identifies $T(i,0,k)$ with the exact integral
   coefficient. Apply `WittVector.map` to reduce modulo three. No division
   or ghost injectivity in characteristic three is needed.

The generator uses signed representatives. The soundness theorem allows
**any integer lifts**. It checks the polynomial coefficients directly,
including degree zero. An all-zero prefix gives $o(f)>N$, allowing $∞$.
A finite order requires a nonzero coefficient within the checked range.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Classification | `WittCarryAtlas.HasOrder.coeff_sq_succ` | Over any field, $o(f)=m ⇒ (f^2)_{2m+1}=2f_m f_{m+1}$ | `hasOrder_iff`, `coeff_mul`, `Finset.sum_subset` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Certificates.Table` | Integer lists indexed by coordinate, cubing count and degree | `List` | Abbreviation |
| Witnesses | `WittCarryAtlas.Certificates.entry` | $T(i,r,k)$, with missing entries treated as zero and checked as such | `Table` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.conv` | $\sum_{i=0}^k a_i b_{k-i}$ | `total` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.conv_coeff` | For integer polynomial prefixes correct through $N$, convolution gives product coefficients through $N$ | `coeff_mul`, `total_eq` | Proved for polynomials |
| Lift | `WittCarryAtlas.Certificates.digit` | Prepend one to the integer list, then zero-pad | List lookup | Definition |
| Witnesses | `WittCarryAtlas.Certificates.check` | Verify the triangle through coordinate $m$ and degree $N$ | `entry`, `cube`, `target` | Definition |
| Lift | `WittCarryAtlas.Certificates.word` | Map integer digits into $𝔽_3$ in order | `Int.cast`, `List.map` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.check_sound` | If the check passes, every $i≤m,k≤N$ gives the actual sum coefficient $T(i,0,k)\bmod 3$ | `diagonal`, `reduce_input`, `map_teichmuller`, `coeff_map` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.A_coeff` | Passing check at $m=L+2$, $k≤N ⇒ A_k=T(L+1,0,k)\bmod 3$ | `check_sound`, `U_eq_coeff` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.B_coeff` | Same bounds, $B_k=(T(L+2,0,k)-T(L+1,0,k))\bmod 3$ | `check_sound`, `B_eq_sub_coeff` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.first_of_prefix` | Correct prefix through $N$, vanishing below $n≤N$, $f_n=c≠0 ⇒ o(f)=n$ and $f_n=c$ | `hasOrder_iff` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Certificates.above_of_prefix` | A correct prefix vanishing through $N$ implies $o(f)>N$ | `lt_order_iff` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Examples.witness_1` | `1` has $(d,e,A_d,B_e)=(2,4,-1,1)$ | `table1_ok`, `A_coeff`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Classification | `WittCarryAtlas.Examples.branch_coeffs` | Either sign $b$ gives coefficients $1-b,-b$ at degrees 4 and 5 of $A(1b)$ | `witness_1`, `square_1`, `U_append_sign` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Examples.witness_11` | `11` has $(d,e,A_d,B_e)=(5,6,-1,-1)$ | `branch_coeffs`, `d_append_sign_gt_iff`, `table11_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Examples.witness_12` | `12` has $(d,e,A_d,B_e)=(4,6,-1,-1)$ | `branch_coeffs`, `d_append_other_sign`, `table12_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |

### Practical limits and next checks

- **Checked finite certificates.** The three private `table*_ok` proofs use
  `decide +kernel` through degree six. The [generator](tools/ghost_table.py)
  reproduced all three inputs exactly. In a separate negative test, changing
  the final degree-six entry of the `1` table from −10956 to −10955 failed
  the check at six and preserved the check at five. An empty table also failed.
- **Larger certificates.** A [local test](README.md#checking-a-coefficient-prefix) of
  `120102` through coordinate 8 and degree 36 passed in about 14 seconds,
  including Lean startup. This measures a single table check. The two new tables in
  04d also suffice at degree 36.
- **08.** The triangle stores $(m+1)(m+2)(N+1)/2$ integer entries.
  Exact integer sizes grow, and the current nested convolution recomputes
  square coefficients. For larger cutoffs, first cache and check square
  rows, then consider modular precision with a separate proof of lift
  invariance. A single-word certificate does not establish graph closure,
  all-length coverage, or minimum scale.

## Milestone 04b results

### 04b.1 · Two parents with the same orders

[BranchCertificates](WittCarryAtlas/Examples/BranchCertificates.lean) proves
the parent rows. [PairedBranches](WittCarryAtlas/Examples/PairedBranches.lean)
uses the finite tie theorem `d_append_sign_gt_iff` to show that for each
$b\in\{1,2\}$, $d(101b)>8$ iff $b=1$, and $d(102b)>8$ iff $b=2$.
Here $2=-1$ in $\mathbb F_3$. The first coefficient of either square is $1$,
so the degree-eight coefficient of the other child is respectively
$1+1=-1$ and $-1-1=1$.

| Word | $d$ | $e$ | $A_d$ | $B_e$ |
|---|---:|---:|---:|---:|
| `101` | 4 | 8 | −1 | +1 |
| `102` | 4 | 8 | +1 | −1 |
| `1011` | 12 | 12 | +1 | −1 |
| `1012` | 8 | 12 | −1 | −1 |
| `1021` | 8 | 12 | +1 | +1 |
| `1022` | 13 | 12 | −1 | +1 |

### 04b.2 · Why the cancellations end at different degrees

The following coefficients follow from `terms_101`, `terms_102` and the
milestone 03 recurrence. Each output vanishes below degree 8.

| Polynomial | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| $B(101)$ | 1 | −1 | 0 | −1 | −1 | 0 |
| $A(101)^2$ | 1 | −1 | 0 | −1 | 1 | 1 |
| $A(1011)=B(101)-A(101)^2$ | 0 | 0 | 0 | 0 | 1 | −1 |
| $B(102)$ | −1 | 1 | 1 | −1 | 0 | −1 |
| $A(102)^2$ | 1 | −1 | −1 | 1 | 0 | 0 |
| $A(1022)=B(102)+A(102)^2$ | 0 | 0 | 0 | 0 | 0 | −1 |

- **Degree 6.** $A(101)+A(102)=-B(10)$ first becomes nonzero.
- **Degree 10.** The parent squares first differ, since their difference is
  $-B(10)A(10)^2$ of order $6+2\cdot2$. The sum $B(101)+B(102)$ also
  starts at 10. At degree 10 one branch has two zero terms and the other
  cancels $1+(-1)$. Both outputs still vanish through degree 11.
- **Degree 12.** The first output difference is $(-1)-1=1$ on `1011`
  versus $0+0=0$ on `1022`. Both outputs then have coefficient $-1$ at 13.
  This establishes finite orders even though the general strict rise allows infinity.

### Exact identities for any ternary prefix

Write $A=A(w)$ and $B=B(w)$. [Siblings](WittCarryAtlas/Ternary/Siblings.lean)
proves these identities without any finiteness or symmetry hypothesis.

$$
\begin{aligned}
 A(w1)+A(w2)&=-B, & A(w1)-A(w2)&=A^2,\\
 B(w1)-B(w2)&=A^8-A^4-A^2 B^2,\\
 A(w11)-A(w22)&=A^8+(1-A^2)B^2.
\end{aligned}
$$

For the second response, subtract the two ghost equations at index 2
after adding $[1]$ and $[-1]$. Cancel 9 in a characteristic-zero integral
domain. Apply the identity to a lift over an integer polynomial ring and
map back to characteristic three. Shifting the sum to the readout coordinate
gives the $B$ difference. Applying the recurrence again cancels the fourth powers.

For finite $(d,e)=(n,m)$ with $m<4n$, the repeated difference has order
$2m$ and coefficient $+1$ there. In particular `10` has $(2,6)$, so
through degree 15 the difference is given by $B(10)^2$ alone.
Its coefficient at 12 is $(-1)^2=1$. Its coefficient at 13 is
$2B(10)_6 B(10)_7=0$ by `coeff_sq_succ`. Thus the split follows from
the common prefix and the coefficients of just one repeated continuation.
The identity compares the outputs and does not by itself fix their individual orders.

### Proof dependencies

In this table $n,m,k$ are natural numbers. For coefficient bounds on words,
$n=d(w)$ and $m=e(w)$ are finite. For the coordinate identity write
$a=x_0$, $c=x_1$ and $\Delta_2=(x+[1])_2-(x+[-1])_2$.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Paired branches | `WittCarryAtlas.Certificates.square_prefix` | Integer prefix equal to $f$ modulo 3 through $N$ gives $(f^2)_k$ by convolution for $k≤N$ | `mul_prefix`, `pow_two` | Proved for polynomials |
| Paired branches | `WittCarryAtlas.Ternary.second_difference` | Any commutative ring of characteristic 3 and Witt vector $x$, $\Delta_2=a^8-a^4+a^2-a^2(c-a)^2$ | `integral_difference`, `WittVector.map_surjective`, `MvPolynomial.counit` | Proved for Witt vectors |
| Paired branches | `WittCarryAtlas.Ternary.A_sibling_sum` | Every $w$, $A(w1)+A(w2)=-B$ | `U_append_sign`, characteristic 3 | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.A_sibling_difference` | Every $w$, $A(w1)-A(w2)=A^2$ | `U_append_sign`, characteristic 3 | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.B_sibling_difference` | Every $w$, $B(w1)-B(w2)=A^8-A^4-A^2B^2$ | `second_difference`, `shifted_second`, `U_append_sign` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.repeated_difference` | Every $w$, $A(w11)-A(w22)=A^8+(1-A^2)B^2$ | `B_sibling_difference`, `U_append_sign` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.B_sibling_coeff` | $k<\min(4n,2n+2m)$ implies $B(w1)_k=B(w2)_k$ | `B_sibling_difference`, `high_terms`, `order_four` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.repeated_difference_coeff` | $k<\min(8n,2n+2m)$ implies $A(w11)_k-A(w22)_k=(B^2)_k$ | `repeated_difference`, `high_terms` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Ternary.repeated_difference_order` | Finite $(n,m)$ with $m<4n$ gives order $2m$ and first coefficient $1$ for $A(w11)-A(w22)$ | `repeated_difference_coeff`, `HasOrder.coeff_sq`, `ZMod.pow_card_sub_one_eq_one` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.prefix_10` | `10` has $(d,e,B_6,B_7)=(2,6,-1,0)$ | `table10_ok`, `A_coeff`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_101` | `101` has $(d,e,A_d,B_e)=(4,8,-1,1)$ | `table101_ok`, `A_coeff`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_102` | `102` has $(d,e,A_d,B_e)=(4,8,1,-1)$ | `table102_ok`, `A_coeff`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.terms_101` | `101` has the displayed $(B,A^2)$ coefficients at $8+i$ for $i<6$ | `table101_ok`, `B_coeff`, `square_prefix`, `A_coeff` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.terms_102` | `102` has the displayed $(B,A^2)$ coefficients at $8+i$ for $i<6$ | `table102_ok`, `B_coeff`, `square_prefix`, `A_coeff` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.second_1011` | `1011` has $(e,B_e)=(12,-1)$ | `table1011_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.second_1022` | `1022` has $(e,B_e)=(12,1)$ | `table1022_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.cancels_101` | For a sign $b$, $8<d(101b)↔b=1$ | `witness_101`, `d_append_sign_gt_iff` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.cancels_102` | For a sign $b$, $8<d(102b)↔b=2$ | `witness_102`, `d_append_sign_gt_iff` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.parent_sign_break` | $o(A(101)+A(102))=6$ | `A_sibling_sum`, `prefix_10`, `trailingDegree_neg` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.comparison_break` | $o(B(101)+B(102))=o(A(101)^2-A(102)^2)=10$ | Both parent witnesses and `terms` tables, `parent_sign_break`, `A_sibling_difference`, `prefix_10` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.first_split` | $D=A(1011)-A(1022)$ has $(o(D),D_{12},D_{13})=(12,1,0)$ | `prefix_10`, `repeated_difference_order`, `repeated_difference_coeff`, `HasOrder.coeff_sq_succ` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_1011` | `1011` has $(d,e,A_d,B_e)=(12,12,1,-1)$ | `cancels_101`, `coeff_1011`, `second_1011` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_1022` | `1022` has $(d,e,A_d,B_e)=(13,12,-1,1)$ | `witness_1011`, `first_split`, `HasOrder.lt_sub_iff`, `coeff_1011`, `second_1022` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_1012` | `1012` has $(d,e,A_d,B_e)=(8,12,-1,-1)$ | `witness_101`, `d_append_other_sign`, `terms_101`, `second_1011`, `B_sibling_coeff` | Proved for Witt words |
| Paired branches | `WittCarryAtlas.Examples.witness_1021` | `1021` has $(d,e,A_d,B_e)=(8,12,1,1)$ | `witness_102`, `d_append_other_sign`, `terms_102`, `second_1022`, `B_sibling_coeff` | Proved for Witt words |

### Finite checks and remaining work

- The five private certificates use `decide +kernel` at degree 7 for `10`,
  13 for `101` and `102`, and 12 for `1011` and `1022`. Each sibling pair
  has matching $B$ coefficients below 16 by `B_sibling_coeff`, so `1012`
  and `1021` need no additional tables. The [generator](tools/ghost_table.py)
  reproduced all five tables exactly. The independent Python response
  calculation agreed on all six witnesses. Neither computation enters the proofs.
- [Milestone 04c](#milestone-04c-results) uses these first coefficients
  to compare both zero continuations. No general bound on cancellation
  depth follows from these witnesses.

## Milestone 04c results

### 04c.1 · Unconditional separation law

For any ternary word with finite $d=n>0$ and finite $e=m$ (even $m=0$
is allowed by the original statement, though excluded by 04f), put $D=A(w11)-A(w22)$ and $k=\min(8n,2m)$.
[`repeated_separation`](WittCarryAtlas/Ternary/Siblings.lean) proves the full table.

| Condition | $o(D)$ | $D_k$ |
|---|---:|---:|
| $m<4n$ | $2m$ | $+1$ |
| $m=4n$ | $8n=2m$ | $-1$ |
| $m>4n$ | $8n$ | $+1$ |

In $D=A^8+B^2-A^2B^2$ the mixed term has order $2n+2m>k$.
Both pure powers begin with coefficient $1$ because nonzero squares
in $\mathbb F_3$ equal $1$. At equality they add to $2=-1$ and the
order stays finite. The polynomial identity itself still applies at infinity.

### 04c.2 · Unconditional zero witnesses

[ZeroContinuations](WittCarryAtlas/Examples/ZeroContinuations.lean) proves
both rows using the milestone 03 zero rule and the auxiliary identity below.
The columns $C$ and $P=AB(A+B)$ refer to the parent. Primes refer to the child.

| Parent | $(d,e)$ | $(A_d,B_e)$ | $(o(C),C_{o(C)})$ | $o(P)$ | Child | $(d',e')$ | $(A'_{d'},B'_{e'})$ |
|---|---|---|---|---:|---|---|---|
| `1011` | $(12,12)$ | $(+1,-1)$ | $(36,+1)$ | 37 | `10110` | $(13,36)$ | $(-1,+1)$ |
| `1022` | $(13,12)$ | $(-1,+1)$ | $(39,-1)$ | 37 | `10220` | $(12,37)$ | $(+1,+1)$ |

- For `1011`, $A+B$ cancels at 12. Its checked coefficient at 13 is
  $-1$. Thus $P$ starts at $12+12+13=37$, so $C$ supplies the term at 36.
- For `1022`, $B_{12}=1$ survives in $A+B$. Now $P$ starts at
  $13+12+12=37$ with coefficient $-1$. The negative product supplies
  the term at 37 because $C$ starts two degrees later.

[Two certificates](WittCarryAtlas/Examples/ZeroCertificates.lean) check
coordinates through index 7 and degrees 36 and 39, respectively. The
[auxiliary checker](WittCarryAtlas/Certificates/Difference.lean) uses
the three readouts $u,v,z$ of one sum to compute $C=z-v+u(v-u)v$ by
truncated convolution. The bounds on $C$ for these words are proved
from the checked tables without assuming the proposed transition.

### 04c.3 · The difference row and the remaining conjecture

**Unconditional identity.** For the terminal suffix
$y=\operatorname{shift}_{|w|+1}(\operatorname{input}(w)+[X])$ define the
[Witt difference row](WittCarryAtlas/Ternary/Difference.lean)
$r=y-V(y)$, where $V$ denotes Verschiebung. Put $C=r_2$ (`auxC` in Lean).
The first two coordinates are $r_0=A$ and $r_1=B$. Adding $V(y)$ back
gives $y_1=A+B$ and the exact identity
$$
 B(w0)=y_2-y_1=C-AB(A+B).
$$
This construction uses Witt subtraction. In particular $C$ includes the
carry that would be lost by simply subtracting adjacent coordinates.

**Connection to residuals.** Write $g_j$ for the ghost components.
Lean proves $g_{j+1}(r)=g_{j+1}(y)-3g_j(y)$ and
$$
 g_2(y)-3g_1(y)=r_0^9+3r_1^3+9r_2.
$$
Over integral lifts this gives the difference of the normalized ghosts
after division by nine in characteristic zero. Thus the second normalized
difference includes two divided powers in addition to the coordinate $C$.
No division takes place in the characteristic-three ring.

**Conditional transition and unconditional equivalence.** Take finite
$n=d>m=e$ and $q=n+2m$. Then $d'=m$ and $A'_m=B_m$ unconditionally.
Also $o(P)=q$ and $P_q=A_n B_m^2=A_n$. The
[zero transition theorems](WittCarryAtlas/Ternary/ZeroPrediction.lean)
prove
$$
 (d'=m\ \land\ e'=q\ \land\ B'_q=-A_n)
 \quad\Longleftrightarrow\quad o(C)>q.
$$
The forward implication uses cancellation in $C=B'+P$. The reverse
implication allows $C=0$. At $d=\infty$ one has $d'=e$ and $B'=C$,
so $e'=\infty$ would require $C=0$. No first coefficient of $A$ exists
in this case. The two finite-order predictions do not presume a global
nonvanishing theorem.

**What remains open.** No general proof of $o(C)>q$ for reachable words
with finite $d>e$ is known here. Lean proves that *any* triple $(a,b,c)$
can be the first three coordinates of $y-V(y)$ for an unrestricted Witt
vector. For instance take $a=X^2$, $b=X$, $c=ab(a+b)$. Then $d=2>1=e$
and $y_2-y_1=0$ instead of order 4. This refutes the unrestricted vector
version only. There is no claim that this suffix is reachable by the word
experiment. A proof for words must use a restriction on reachable suffixes.

One concrete next target for the residual approach is to show, for an
integral lift of the word sum, that the coefficients through $q$ of
$g_2(y)-3g_1(y)-r_0^9-3r_1^3$ are divisible by 27. This is the integral
form of the missing bound since the expression equals $9r_2$.
The comparison to the research notes and this proposed proof strategy
are mathematical explanations. The general divisibility assertion remains open.

### Independent computational observations

[The search](tools/zero_search.py) uses `pairs243.txt` to select candidates,
then recomputes the three responses with the independent integer ghost
recursion. It increases precision if the parent order overflows. The run
found no failure of the order or sign predictions.

| Candidate set | Child in range | Child overflow only | Parent $d$ overflow | Total |
|---|---:|---:|---:|---:|
| Shortest representative per selected state | 20 | 41 | 3 | 64 |
| Selected paths through length 9 | 208 | 104 | 0 | 312 |

The first two columns recover the 61 representatives whose two parent
orders are in range. The other three have a capped first order of 244.
All overflow predictions were checked at sufficient precision on the
selected representatives, including the sign. The sets overlap, giving
349 distinct words and a largest predicted degree of 730. The graph
selection and these tests supply finite evidence only. They do not certify
all words sharing a graph state. The independent generator reproduced
both Lean tables exactly.

### Proof dependencies

The source label **Zero continuations** includes the 04c extensions to the
witness path and conjecture. In the table, $r=y-V(y)$, $P=AB(A+B)$,
$n=d$ and $m=e$ are finite wherever natural number indices are used.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Zero continuations | `WittCarryAtlas.HasOrder.coeff_mul` | Over any field, orders $n,m$ give $(fg)_{n+m}=f_n g_m$ | `coeff_mul_natTrailingDegree_add_natTrailingDegree` | Proved for polynomials |
| Zero continuations | `WittCarryAtlas.Certificates.mul_prefix` | Two correct integer prefixes modulo 3 through $N$ give product coefficients through $N$ | `coeff_mul`, `total_eq`, `Int.cast_sum` | Proved for polynomials |
| Paired branches | `WittCarryAtlas.Ternary.repeated_separation` | $n>0$, $m$ finite, $o(D)=\min(8n,2m)$ with coefficient $-1$ iff $m=4n$, otherwise $1$ | `repeated_difference_order`, `repeated_difference`, `HasOrder.coeff_sq` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.add_one_coord` | Any commutative ring, $(x+y)_1=x_1+y_1-x_0y_0(x_0+y_0)$ for 3-typical vectors | `coeff_add_of_zero_below`, `response_congr`, `teichmuller_carry` | Proved for Witt vectors |
| Zero continuations | `WittCarryAtlas.Ternary.difference_ghost` | Any commutative ring, $g_{j+1}(r)=g_{j+1}(y)-3g_j(y)$ for every $j$ | `ghostComponent_verschiebung` | Proved for Witt vectors |
| Zero continuations | `WittCarryAtlas.Ternary.difference_ghost_two` | Any commutative ring, $g_2(y)-3g_1(y)=r_0^9+3r_1^3+9r_2$ | `difference_ghost`, `aeval_wittPolynomial` | Proved for Witt vectors |
| Zero continuations | `WittCarryAtlas.Ternary.difference_coords` | Any commutative ring, $r_0=y_0$, $r_1=y_1-y_0$, $y_2-y_1=r_2-y_0(y_1-y_0)y_1$ | `add_one_coord`, `coeff_add_verschiebung_iterate` | Proved for Witt vectors |
| Zero continuations | `WittCarryAtlas.Ternary.prescribe_difference` | For any $a,b,c$ in a commutative ring there exists $y$ with $(r_0,r_1,r_2)=(a,b,c)$ | `difference_coords`, `WittVector.mk` | Proved for unrestricted Witt vectors |
| Zero continuations | `WittCarryAtlas.Ternary.differenceRow` | Every ternary word, $r=y-V(y)$ for its terminal suffix | `input`, `shift`, `verschiebung` | Definition |
| Zero continuations | `WittCarryAtlas.Ternary.auxC` | Every ternary word, $C=r_2$ | `differenceRow` | Definition |
| Zero continuations | `WittCarryAtlas.Ternary.differenceRow_head` | Every ternary word, $(r_0,r_1)=(A,B)$ | `difference_coords`, `U_eq_coeff`, `B_eq_sub_coeff` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.B_append_zero` | Every ternary word, $B(w0)=C-P$ | `difference_coords`, `B_eq_sub_coeff`, `U_append_zero` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.zero_of_d_top` | $d=\infty$ implies $d'=e$ and $B'=C$ | `B_append_zero`, `trailingDegree_eq_top` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.zero_first_of_gt` | $m<n$ implies $d'=m$, $A'_m=B_m$ | `d_append_zero_of_ne`, `U_append_zero` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.zero_product` | $m<n$ implies $o(P)=n+2m$, $P_{n+2m}=A_n$ | `zero_first_of_gt`, `HasOrder.coeff_mul`, `ZMod.pow_card_sub_one_eq_one` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.zero_of_aux_gt` | $m<n$, $o(C)>n+2m$ imply $(d',e',B'_{e'})=(m,n+2m,-A_n)$ | `zero_product`, `B_append_zero`, `order_sub_of_ne` | Conditional on auxiliary bound, proved |
| Zero continuations | `WittCarryAtlas.Ternary.zero_iff_aux_gt` | $m<n$ gives equivalence of the two predictions together with $o(C)>n+2m$ | `zero_of_aux_gt`, `zero_product`, `HasOrder.lt_sub_iff` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Ternary.zero_second_of_rise` | $d=e=n$, $d'>n$, $o(C)=3n$ imply $e'=3n$ with coefficient $C_{3n}$ | `B_append_zero`, `trailingDegree_mul`, `order_sub_of_ne` | Proved for Witt words under stated hypotheses |
| Zero continuations | `WittCarryAtlas.Certificates.auxC_coeff` | Passing certificate for $w0$ through $N$ computes $C(w)_k$ for $k≤N$ | `check_sound`, `A_coeff`, `B_coeff`, `mul_prefix`, `B_append_zero` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Examples.next_10110` | $A(10110)_{13}=-1$ | `table10110_ok`, `A_coeff` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Examples.aux_1011` | $C(1011)$ has order 36 with coefficient $1$ | `table10110_ok`, `auxC_coeff`, `first_of_prefix` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Examples.aux_1022` | $C(1022)$ has order 39 with coefficient $-1$ | `table10220_ok`, `auxC_coeff`, `first_of_prefix` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Examples.witness_10110` | `10110` has $(d,e,A_d,B_e)=(13,36,-1,1)$ | `witness_1011`, `d_append_zero_gt_iff`, `next_10110`, `aux_1011`, `zero_second_of_rise` | Proved for Witt words |
| Zero continuations | `WittCarryAtlas.Examples.witness_10220` | `10220` has $(d,e,A_d,B_e)=(12,37,1,1)$ | `witness_1022`, `zero_first_of_gt`, `aux_1022`, `zero_of_aux_gt` | Proved for Witt words |

## Milestone 04d results

### Unconditional witnesses

The [04d handover](../exploration/HANDOVER.md) arrived at `f93cc98` on top
of the 04c Lean checkpoint `5f66fa6`. [NextPairs](WittCarryAtlas/Examples/NextPairs.lean)
proves all four predictions without hypotheses on the words, including the
optional comparison. This completes the path in milestone 04 item 2.

| Parent | $(d,e)$ of parent | Child | $(d,e)$ of child | $(A_d,B_e)$ of child | Source of second response |
|---|---|---|---|---|---|
| `10110` | $(13,36)$ | `101101` | $(26,36)$ | $(-1,-1)$ | Checked through 36 |
| `10110` | $(13,36)$ | `101102` | $(26,36)$ | $(+1,-1)$ | Transferred from `101101` |
| `10220` | $(12,37)$ | `102201` | $(24,36)$ | $(-1,+1)$ | Checked through 36 |
| `10220` | $(12,37)$ | `102202` | $(24,36)$ | $(+1,+1)$ | Transferred from `102201` |

For either parent $2d<e$. In $A(wb)=B(w)-bA(w)^2$, the square starts
at $2d$ with coefficient one, so the child's first coefficient is $-b$.
[`first_of_square_lt`](WittCarryAtlas/Ternary/Children.lean) allows
$e=\infty$ as well.

[NextCertificates](WittCarryAtlas/Examples/NextCertificates.lean) uses
`decide +kernel` on one integer table per parent, each through coordinate 8
and degree 36. The 04c tables stop at coordinate 7. The transfer compares
children of a common parent, so the optional pair uses its own digit-1
table. Both digit-2 cases use `B_sibling_first` with $36<52,98$ for `10110`
and $36<48,98$ for `10220`. Neither requires a digit-2 certificate.
The generator reproduced both private tables and checks exactly.

### Exact range of agreement

For any ternary word with finite $d=n>0$ and finite $e=m$, put
$F=B(w1)-B(w2)$ and $s=\min(4n,2n+2m)$.
[`B_sibling_separation`](WittCarryAtlas/Ternary/Siblings.lean) proves

$$
 o(F)=s,\qquad F_s=
 \begin{cases}
 +1& n=m,\\
 -1& n\ne m.
 \end{cases}
$$

Indeed $F=A^8-A^4-A^2B^2$ by 04b. The eighth power starts strictly
after $s$. The other two terms start at $4n$ and $2n+2m$, each with
coefficient $-1$. At $n=m$ they add to $-2=1$ in the ternary field.
Thus the first failure of coefficient equality is exactly at the
previous strict bound. For `10110` this gives agreement through 51
and difference $-1$ at 52. For `10220` it gives agreement through 47
and difference $-1$ at 48. Neither proof requires coefficients from a
table beyond degree 36.

### Dependencies and scope

Here $n,m,k$ are natural numbers. All new results use the existing pinned
mathlib and the original word orientation. No new package is required.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Next pairs | `WittCarryAtlas.Ternary.first_of_square_lt` | $d=n$, $2n<e$, $b=\pm1$ give $d(wb)=2n$, $A(wb)_{2n}=-b$ | `d_append_sign_of_ne`, `U_append_sign`, `lt_order_iff`, `HasOrder.coeff_sq` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Ternary.B_sibling_first` | $d=n$, $e=m$, $k<4n$, $k<2n+2m$, $(e(w1),B(w1)_k)=(k,c)$ imply $(e(w2),B(w2)_k)=(k,c)$ | `B_sibling_coeff`, `hasOrder_iff` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Ternary.B_sibling_separation` | $d=n>0$, $e=m$ finite give $o(F)=s$, $F_s=1$ at equality of $n,m$ and $-1$ otherwise | `B_sibling_difference`, `B_sibling_coeff`, `HasOrder.coeff_mul`, `HasOrder.coeff_sq` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.second_101101` | `101101` has $(e,B_{36})=(36,-1)$ | `table101101_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.second_102201` | `102201` has $(e,B_{36})=(36,1)$ | `table102201_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.witness_101101` | `101101` has $(d,e,A_d,B_e)=(26,36,-1,-1)$ | `witness_10110`, `first_of_square_lt`, `second_101101` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.witness_101102` | `101102` has $(d,e,A_d,B_e)=(26,36,1,-1)$ | `witness_10110`, `first_of_square_lt`, `second_101101`, `B_sibling_first` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.witness_102201` | `102201` has $(d,e,A_d,B_e)=(24,36,-1,1)$ | `witness_10220`, `first_of_square_lt`, `second_102201` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.witness_102202` | `102202` has $(d,e,A_d,B_e)=(24,36,1,1)$ | `witness_10220`, `first_of_square_lt`, `second_102201`, `B_sibling_first` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.B_split_10110` | $B(101101)-B(101102)$ has order 52 and coefficient $-1$ there | `witness_10110`, `B_sibling_separation` | Proved for Witt words |
| Next pairs | `WittCarryAtlas.Examples.B_split_10220` | $B(102201)-B(102202)$ has order 48 and coefficient $-1$ there | `witness_10220`, `B_sibling_separation` | Proved for Witt words |

### Exploration reviewed separately

- **Conditional derivation.** The [descending note](../exploration/descending.md)
  studies $R=C-A^3$ at $w=zbb$. Under its five input weights and two
  additional cube comparisons at $z$, the proposed two-digit calculation
  gives $e=6m$ and $o(R)=21m=7e/2$, where $m=d(z)>0$. For finite
  $d>e$, $3d>d+2e$, so this would make the 04c order-and-sign criterion
  equivalent to $d<3e/2$. The weighted calculation and reachability
  hypotheses are outside the Lean proof.
- **Finite observations.** The [reproduction commands](../CHECKS.md#research-checkpoint-04c)
  for `next_pair.py`, `block_identity.py` and `descending.py` passed. Both
  signs passed the symbolic check through weight 21. All 960 selected
  rows reproduced the published CSV byte for byte. No counterexample
  appeared. The 120 blank $C$ orders indicate vanishing through the
  cutoff. The selection excludes 2,624 double-overflow paths at length ten.
- **Open.** The proposed suffix classification, the two input comparisons
  for reachable words and the strict upper bound on $d$ remain research
  questions. The [04e proof](#milestone-04e-results) now establishes the
  one-digit formula and recovers `B_sibling_difference`. No discrepancy conjecture enters 04d.

## Milestone 04e results

### 04e.1 · Exact unit update

Let $z$ be any ternary word, $b\in\{1,-1\}$, $x=A(z)$, $j=B(z)$ and
$u=C(z)$, where $C$ is the third Witt difference coordinate (`auxC`).
[UnitResponse](WittCarryAtlas/Ternary/UnitResponse.lean) proves

$$
 B(zb)=u+bx^4+x^5-x^7-bx^8+bx^2j^2-x^4j.
$$

There are no order hypotheses. The proof starts from a more general
identity. For a 3-typical vector $y$ over any commutative ring and any
element $t$, put $a=y_0$, $c=y_1$, $P=at(a+t)$. Then

$$
 (y+[t])_2=y_2+P\big(c(c-P)-(a^2+at+t^2)^3\big).
$$

The ghost equation at index two gives nine times this identity after
substitution of the carry at index one. Lean cancels 9 in a characteristic-zero
domain, applies the result over an integer polynomial ring and maps to the
target ring. No division in characteristic three is involved.

For the word formula, shift the genuine Witt sum to the readout coordinate.
The difference of indices 2 and 1 after adding $[b]$ gives $B(zb)$.
Subtracting the two unit formulas recovers $x^8-x^4-x^2j^2$ independently.
This module does not import `Ternary.Siblings`.

### 04e.2 · Repeated digits

Define $K(z)=j-x^3$ and $W=A(zbb)$. Substituting the unit update into
$W=B(zb)-b(j-bx^2)^2$ gives the exact identity

$$
 W=u-x^2K-bj^2-x^7-bx^8+bx^2j^2-x^4j.
$$

Use the following hypotheses for [RepeatPredictor](WittCarryAtlas/Ternary/RepeatPredictor.lean).

- **H** means $o(x)=m>0$ finite, $o(j)\ge3m$, $o(u)\ge6m$.
- **L** means $o(x)=m>0$ finite, $o(u)\ge6m$, $o(K)\ge4m$.
  These imply $o(j)=3m$ because $j$ agrees with $x^3$ at its first term.
  Write $k=K_{4m}$ and $c=u_{6m}$.

Under H, through degree $6m$ only $u-x^2K-bj^2$ contributes. The following
cases therefore exhaust both signs.

| Condition under H | Order of $W$ | Reason |
|---|---|---|
| $o(K)<4m$ | $2m+o(K)$ | Only $-x^2K$ contributes at that degree |
| $o(K)\ge4m$, $b\ne c-k$ | $6m$ | $W_{6m}=c-k-b\ne0$ |
| $o(K)\ge4m$, $b=c-k$ | $>6m$ | The coefficient vanishes, possibly with infinite order |

In particular $c=k$ means neither sign raises the order. Otherwise exactly
one sign does. This criterion uses no symmetry. If one additionally knows
$c=-k$, then $c-k=-2k=k$. All lower bounds include the zero polynomial.
[OrderBounds](WittCarryAtlas/Algebra/OrderBounds.lean) computes the coefficient
of a product at the sum of two lower bounds even if either coefficient vanishes.

**A reachable case with neither sign.** A single checked table for `11100`
through degree 36 proves $d(111)=6$, $e(111)=15$ and at `1110`
$(d,e)=(6,18)$, $o(K)>24$, $o(C)>36$. [NeitherSign](WittCarryAtlas/Examples/NeitherSign.lean)
therefore gives $d(111011)=d(111022)=36$, with first coefficients $-1,+1$.
This refutes the stronger requirement that every qualifying prefix must be
a zero extension of a tie. It satisfies the proposed symmetry with $c=k=0$.

### 04e.3 · A sufficient predecessor theorem

For any ternary word $s$ put $r=\mathrm{differenceRow}(s)$,
$(a,h,g,D)=(r_0,r_1,r_2,r_3)$ and $P=ah(a+h)$.
[ZeroSymmetry](WittCarryAtlas/Ternary/ZeroSymmetry.lean) proves two
unconditional identities

$$
\begin{aligned}
 \mathrm{differenceRow}(s0)&=\mathrm{shift}_1(r)+[a],\\
 C(s0)&=D+P\big(gB(s0)-(h^2+ha+a^2)^3\big).
\end{aligned}
$$

For $o(a)=m>0$, $o(h)\ge2m$ and $o(g)\ge3m$ the correction to $D$ has
order at least $10m$. This leads to a proof under the following **P₀**
hypotheses at the predecessor $s$.

$$
 o(a)=m>0,\qquad o(h)\ge2m,\qquad
 o(g-a^3)>4m,\qquad o(D-h^3)>6m.
$$

For $z=s0$, Lean proves L and the individual coefficient identities
$$
 K(z)_{4m}=-h_{2m},\qquad C(z)_{6m}=h_{2m}.
$$
Indeed $K(s0)=(g-a^3)-P-h^3$ and $P_{4m}=h_{2m}$. The second coefficient
comes from $D$ because $D$ agrees with $h^3$ through degree $6m$.
Consequently $d(s0bb)>6m$ iff $b=-h_{2m}$. At a tie this is the
opposite of the cancelling digit at $s$. For $o(h)>2m$ both signs stop
at $6m$. The predecessor theorem assumes neither a tie nor a final unit.

**Remaining reachability question.** The full implication L $\Rightarrow c=-k$
for all genuine words remains open. A sufficient route is to show every
qualifying $z$ has the form $s0$ satisfying P₀, or separately handle any
exceptions. These conditions have not been proved necessary. Arbitrary
Witt suffixes alone cannot give this result. By `prescribe_difference`
choose $(x,j,u)=(X,X^3,X^6)$. Then $K=0$, $k=0$ and $c=1$.
This is a counterexample for unrestricted suffixes only.

**Dependency for later work.** A route via the [residual estimates](../ternary/divisibility/witt-divisibility.md#2-induction-before-an-exceptional-step)
can use the lift comparison proved in 05.1 and the scalar bounds of 05.2.
It still needs a reachability and row agreement argument. At such a predecessor,
the precise targets for the normalized ghost rows $\alpha_i$ are agreement of
$\alpha_2$ with $\alpha_0(X^3)$ through $4m$ and of $\alpha_3$ with
$\alpha_1(X^3)$ through $6m$. With lifts preserving low zeros, $h^3/3$
and $a^9/9$ start above $4m$. Once $o(g)\ge3m$, all divided-power
terms in $\alpha_3$ start above $6m$, as does the divided-power term in
$\alpha_1(X^3)$. This explains the two comparisons in P₀. This route
is a proposed argument, outside the Lean audit. The draft's restriction
to prefixes before an exceptional step must be retained. No milestone 05
claim or general $7e/2$ discrepancy law is used here.

### Finite search

[The independent search](../exploration/symmetry.py) recomputes $x,j,u$
from three integer ghost readouts and the proved 04c zero identity. It
tests $K$ by Frobenius and computes the predecessor's first four difference
coordinates separately. It uses no graph labels to select the exhaustive
prefixes. An unresolved cutoff is an error, never a successful order test.

| Selection | Qualifying prefixes | $k=0$ | Symmetry failures |
|---|---:|---:|---:|
| 960 selected words with their last two digits removed | 960 | 0 | 0 |
| All 1,093 prefixes of lengths 0–6 | 146 | 28 | 0 |
| All 29,524 prefixes of lengths 0–9 | 3,504 | 648 | 0 |

All 960 selected digits matched $k$. The exhaustive set adds 2,550
qualifying prefixes outside that sample, for 3,510 distinct qualifying
prefixes in the union. All 3,510 had the form $s0$ with a nonzero last
digit of $s$ and met P₀ in the separate predecessor check. The 648
cases with $k=0$ had $e(s)>2m$. The other 2,862 had $e(s)=2m$.
These are finite observations. No counterexample to the proposed
symmetry was found.

### Proof dependencies

**Units** refers to the [one-digit derivation](../exploration/descending.md#derivation-and-precision)
and its [symbolic check](../exploration/block_identity.py). **Repeat** and
**Symmetry** refer to the 04e.2 and 04e.3 questions above. In these rows
$b$ is a sign, except in the arbitrary Teichmüller update. H, L and P₀
are the explicit hypotheses above. Full signatures follow the audit.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Repeat | `WittCarryAtlas.le_order_iff` | Over any field, $m\le o(f)$ iff coefficients below $m$ vanish | `coeff_eq_zero_of_lt_trailingDegree`, `Finset.le_min` | Proved for polynomials |
| Repeat | `WittCarryAtlas.order_add_ge` | Orders at least $m$ imply sum order at least $m$ | `le_order_iff`, `coeff_add` | Proved for polynomials |
| Repeat | `WittCarryAtlas.order_sub_ge` | Orders at least $m$ imply difference order at least $m$ | `order_add_ge`, `trailingDegree_neg` | Proved for polynomials |
| Repeat | `WittCarryAtlas.order_mul_ge` | Lower bounds $m,n$ give product order at least $m+n$ | `trailingDegree_mul` | Proved for polynomials |
| Repeat | `WittCarryAtlas.order_pow_ge` | Lower bound $m$ gives order at least $km$ for power $k$ | `order_mul_ge` | Proved for polynomials |
| Repeat | `WittCarryAtlas.coeff_mul_of_order_ge` | Under bounds $m,n$, $(fg)_{m+n}=f_mg_n$ | `coeff_mul`, `le_order_iff` | Proved for polynomials |
| Units | `WittCarryAtlas.Ternary.add_teichmuller_two` | Any commutative ring, any $y,t$, factored coordinate 2 formula above | `integral_two`, `add_one_coord`, `WittVector.map_surjective` | Proved for Witt vectors |
| Units | `WittCarryAtlas.Ternary.B_append_sign` | Every $z,b$, unit formula above without order bounds | `add_teichmuller_two`, `difference_coords`, `coeff_add_verschiebung_iterate` | Proved for Witt words |
| Units | `WittCarryAtlas.Ternary.B_sibling_from_units` | Every $z$, $B(z1)-B(z2)=x^8-x^4-x^2j^2$ | `B_append_sign`, characteristic 3 | Proved independently for Witt words |
| Repeat | `WittCarryAtlas.Ternary.K` | $K(z)=B(z)-A(z)^3$ | `Witt.A`, `Witt.B` | Definition |
| Repeat | `WittCarryAtlas.Ternary.A_repeat_sign` | Every $z,b$, exact $W$ above | `U_append_sign`, `B_append_sign` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.repeat_prefix` | $o(x)=m>0$, $o(j)\ge3m$, $i\le6m$ give $W_i=u_i-(x^2K)_i-b(j^2)_i$ | `A_repeat_sign`, `order_pow_ge`, `order_mul_ge` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.repeat_order_of_K_lt` | H and $o(K)<4m$ give $o(W)=2m+o(K)$ | `repeat_below`, `HasOrder.mul` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.B_of_K_ge` | $o(x)=m>0$, $o(K)\ge4m$ imply $e=3m$ and $(j^2)_{6m}=1$ | `HasOrder.coeff_sq`, `le_order_iff` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.repeat_at_six` | L gives $o(W)\ge6m$, $W_{6m}=c-k-b$ | `repeat_prefix`, `B_of_K_ge`, `coeff_mul_of_order_ge` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.repeat_gt_iff` | H gives $o(W)>6m$ iff $o(K)\ge4m$ and $b=c-k$ | `repeat_order_of_K_lt`, `repeat_at_six` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Ternary.repeat_sign_cases` | L gives both orders $6m$ if $c=k$, otherwise unique strict rise | `repeat_gt_iff`, `repeat_at_six` | Proved for Witt words |
| Symmetry | `WittCarryAtlas.Ternary.repeat_gt_iff_of_symmetry` | L and $c=-k$ give $o(W)>6m$ iff $b=k$ | `repeat_gt_iff`, `B_of_K_ge` | Conditional on symmetry, proved |
| Symmetry | `WittCarryAtlas.Ternary.differenceRow_append_zero` | Every $s$, $r(s0)=\mathrm{shift}_1(r(s))+[A(s)]$ | `shift_difference`, `input_append_zero` | Proved for Witt words |
| Symmetry | `WittCarryAtlas.Ternary.auxC_append_zero` | Every $s$, exact correction to $D$ above | `differenceRow_append_zero`, `add_teichmuller_two`, `B_append_zero` | Proved for Witt words |
| Symmetry | `WittCarryAtlas.Ternary.auxC_zero_precision` | $d(s)=m>0$, $e(s)\ge2m$, $o(g)\ge3m$ imply $o(C(s0)-D)\ge10m$ | `auxC_append_zero`, `order_mul_ge`, `order_sub_ge` | Proved for Witt words |
| Symmetry | `WittCarryAtlas.Ternary.symmetry_from_predecessor` | P₀ gives L at $s0$, $k=-h_{2m}$ and $c=h_{2m}$ | `auxC_zero_precision`, `B_append_zero`, `add_pow_char`, `zero_product_bounds` | Conditional on predecessor estimates, proved |
| Symmetry | `WittCarryAtlas.Ternary.repeat_after_zero_iff` | P₀ gives $d(s0bb)>6m$ iff $b=-h_{2m}$ | `symmetry_from_predecessor`, `repeat_gt_iff_of_symmetry` | Conditional on predecessor estimates, proved |
| Repeat | `WittCarryAtlas.Examples.predecessor_111` | $(d,e)(111)=(6,15)$ | `table11100_ok`, `check_sound`, `first_of_prefix` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Examples.bounds_1110` | $(d,e)(1110)=(6,18)$, $o(K)>24$, $o(C)>36$ | `table11100_ok`, `auxC_coeff`, `above_of_prefix`, `mul_prefix` | Proved for Witt words |
| Repeat | `WittCarryAtlas.Examples.neither_1110` | Either sign gives $d(1110bb)=36$ and $A(1110bb)_{36}=-b$ | `bounds_1110`, `repeat_sign_cases`, `repeat_at_six` | Proved for Witt words |

## Milestone 04f results

**Proved for every prime.** The [nonvanishing argument](../exploration/nonvanishing.md)
applies to all sequences of constant digits $a$ with $a_0=1$, at every
index $n>0$. Write $U_n$ for the coordinate change after adding $[X]$.
For $N=p^n$, its highest term is $-X^{N-1}$ and its constant term is zero.
This includes $p=2$, where $-1=1$ in the field. The constant-term theorem
even allows arbitrary polynomial coordinates over any commutative ring
and $n=0$. The highest-term theorem needs the normalization and $n>0$.
At $n=0$ the response is $X$.

[Nonvanishing](WittCarryAtlas/Witt/Nonvanishing.lean) first compares all
coefficients at $k\ge N-1$ in the integral ghost equation. By strong
induction, every intermediate coordinate power has degree at most
$N-p^{n-i}<N-1$ for $0<i<n$. The degree-$N$ terms cancel and
$\binom N{N-1}=N$. Cancelling the nonzero multiplier $N$ in $\mathbb Z$
gives coefficient $-1$ at $N-1$ and zero at every higher degree.
Reduction commutes with the genuine Witt sum and preserves this coefficient.
The proof uses no certificate, recurrence conjecture or graph input.

For every word $w$, put $n=\operatorname{length}(w)+1$, $N=p^n$ and
$M=p^{n+1}$. The padded input for $w0$ is unchanged. Its later readout
has strictly larger degree, so the top term survives subtraction in $B$.
Thus both orders lie in explicit finite intervals. This gives a stopping
bound for coefficient searches. An all-zero prefix below the bound still
gives only a lower bound. The 05.1 extension below handles the higher
coordinates and two-step discrepancies. General polynomials retain extended orders.

In the table, **Top** refers to [the integral argument](../exploration/nonvanishing.md#integral-proof)
and **Word** to [its consequences](../exploration/nonvanishing.md#consequences-for-a-word).
For **Siblings** let $s=d(w)$ and $t=e(w)$ as natural numbers.
[FiniteSiblings](WittCarryAtlas/Ternary/FiniteSiblings.lean) specializes
the 04c and 04d results without additional hypotheses on the ternary word.

| Source | Lean declaration | Hypotheses and scope | Dependencies | Status |
|---|---|---|---|---|
| Top | `WittCarryAtlas.Witt.response_coeff_zero` | Any prime, commutative $R$, input over $R[X]$, any index, $U_n(0)=0$ | `map_response`, `constantCoeff` | Proved for Witt vectors |
| Top | `WittCarryAtlas.Witt.integral_response_top` | Any prime, integer digits, $a_0=1$, $n>0$, degree $p^n-1$ and highest coefficient $-1$ | `integral_high`, `ghost_high`, `binomial_high` | Proved over $\mathbb Z[X]$ |
| Top | `WittCarryAtlas.Witt.response_top` | Any prime, field digits, $a_0=1$, $n>0$, same degree and highest coefficient | `integral_response_top`, `map_response`, `coeff_map` | Proved over $\mathbb F_p[X]$ |
| Word | `WittCarryAtlas.Witt.A_top` | Every prime and word, degree $N-1$, highest coefficient $-1$ | `response_top`, `input` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.B_top` | Every prime and word, degree $M-1$, highest coefficient $-1$ | `A_top`, `leadingCoeff_sub_of_degree_lt` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.A_ne_zero` | Every prime and word, $A\ne0$ | `A_top` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.B_ne_zero` | Every prime and word, $B\ne0$ | `B_top` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.d_bounds` | Every prime and word, $1\le d\le N-1$ | `A_top`, `A_ne_zero`, `response_coeff_zero`, `order_bounds` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.e_bounds` | Every prime and word, $1\le e\le M-1$ | `B_top`, `B_ne_zero`, `response_coeff_zero`, `order_bounds` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.d_eq_natTrailingDegree` | Every prime and word, $d$ is the coercion of the natural order of $A$ | `A_ne_zero` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.e_eq_natTrailingDegree` | Every prime and word, $e$ is the coercion of the natural order of $B$ | `B_ne_zero` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.d_ne_top` | Every prime and word, $d\ne\infty$ | `d_eq_natTrailingDegree` | Proved for Witt words |
| Word | `WittCarryAtlas.Witt.e_ne_top` | Every prime and word, $e\ne\infty$ | `e_eq_natTrailingDegree` | Proved for Witt words |
| Siblings | `WittCarryAtlas.Ternary.B_sibling_separation_word` | Any ternary $w$, $B(w1)-B(w2)$ has order $\min(4s,2s+2t)$, initial coefficient $1$ for $s=t$ and $-1$ otherwise | `B_sibling_separation`, both natural orders, `d_bounds` | Proved for Witt words |
| Siblings | `WittCarryAtlas.Ternary.repeated_separation_word` | Any ternary $w$, $A(w11)-A(w22)$ has order $\min(8s,2t)$, initial coefficient $-1$ for $t=4s$ and $1$ otherwise | `repeated_separation`, both natural orders, `d_bounds` | Proved for Witt words |

### Separate research dependencies

[The second-zero equivalence](../exploration/fourth-coordinate.md) is a
conditional paper deduction from the 04e identities for $d>e$ and $o(C)>e$.
Its left side specifies both order and coefficient. The weighted calculation
of the $9e/2$ discrepancy requires further prefix bounds and a comparison
at the boundary to get the predicted coefficient. The later
[odd-multiple rule](../exploration/silver-ratio.md) needs strict bounds
on higher coordinates at gap two. These deductions and the universal
reachability questions are outside the Lean audit. No general-prime
obligation remains for 04f.

## Milestone 05.1 results

**Verified at every prime.** The [assignment](../exploration/05-1.md)
and [derivation](../exploration/residuals.md) use the same increasing
coordinate order as 02. Write $S$ for dropping the first coordinate, $V$
for Verschiebung, $[b]$ for Teichmüller and $g_j$ for ghost component $j$.
All integer words below have an exact initial 1 followed by the listed
integers and infinite zero padding. Digit lifts need not be canonical.

### 05.1a · Appending any digit

For any commutative coefficient ring let $y$ be any suffix, $A=y_0$,
$r=y-Vy$, $y'=S(y+[b])$, $r'=y'-Vy'$ and $\Delta_j=(A+b)^{p^j}-b^{p^j}$.
[Residual](WittCarryAtlas/Witt/Residual.lean) proves
$$
r'=Sr+S([A]+[b])+[A+b]-[b],\qquad
p g_j(r')=g_{j+1}(r)-\Delta_{j+1}+p\Delta_j.
$$
Here $Sr$ means $S(r)$ and the shift drops exactly one coordinate.
The decomposition $y=[A]+V(Sy)$ and injectivity of $V$ justify the shift
calculation. No additivity of $S$ or ghost injectivity is required.
[IntegralWord](WittCarryAtlas/Witt/IntegralWord.lean) transports the padded
input, suffix and row to the existing field experiment by reduction.

### 05.1b · Exact normalized residuals

[Normalized](WittCarryAtlas/Witt/Normalized.lean) uses $\mathbb Q[X]$.
Set $P_j(t)=t^{p^j}/p^j$, $F_j(b,t)=P_j(b+t)-P_j(b)$,
$f_{b,j}=F_{j+1}-F_j$ and $\sigma_j(y)=g_j(y)/p^j$.
For an integral Witt input $x$, let $Y=x+[X]$, $U_i=Y_i-x_i$. Then
$$
R_j=P_{n+j}(X)-\sum_{i<n}F_{n+j-i}(x_i,U_i)
=\sigma_j(S^nY)-\sigma_j(S^nx).
$$
In particular $R_0=U_n$ with no padding assumption. With $n$ the word
length plus one, $S^nx=0$ and $y=S^nY$. The [manuscript rows](WittCarryAtlas/Witt/CarryRows.lean)
satisfy $a_0=R_0$, $a_{j+1}=R_{j+1}-R_j$, $a_j=\sigma_j(r)$ and
$$
a'_j=a_{j+1}-f_{b,j}(A),\qquad a_0=A,\qquad
a_1=y_1-y_0+A^p/p.
$$
Initially $a_j=f_{0,j}(X)-f_{1,j}(X)$ for every $j\ge0$.
At $p=3$ the [index-zero formula](WittCarryAtlas/Ternary/Residual.lean)
is $B-bA^2+(1-b^2)A$, with $B=r_1$. It gives $A+B$ at zero and
$B-bA^2$ at either sign, over the integral lifts and after reduction.

### 05.1c · Representatives and precision

[LiftAgreement](WittCarryAtlas/Witt/LiftAgreement.lean) defines agreement
through **inclusive** degree $N$ by requiring each coefficient difference
$q$ to satisfy $dq=pa$ for some $a\in\mathbb Z$, $d\in\mathbb N$ with
$p\nmid d$. This is membership in the additive subgroup $p\mathbb Z_{(p)}$.
The compared rational coefficients themselves can have any denominator.
A negligible difference $p$ becomes $1$ upon multiplication by $1/p$.
There is no unrestricted multiplication rule for classes.

[LiftStability](WittCarryAtlas/Witt/LiftStability.lean) proves that
$u\equiv v\bmod p$ in integral polynomials implies
$p^{j+1}\mid u^{p^j}-v^{p^j}$. Compatible replacements thus change
divided powers, $F_j$, $R_j$, $a_j$ and normalized ghosts by elements of
$p\mathbb Z[X]$ (`LiftEq`), which give agreement at every cutoff.
For the first residual this proves integrality and identifies the reduction.
Higher normalized ghosts need not be integral.

With the same arrays of representatives $x,u$ at cuts $n,n+1$, the
exact error in the update is $R_0-u_n$ at $j=0$ and zero at $j>0$.
For example, replacing just the genuine $u_n$ by $u_n+p$ gives error
$-p$ at zero. This explains the need for a congruence when lifts vary.
`carryRow_congr` handles changing the arrays independently.

### Additional theorem · Highest terms of the entire row

[RowDegree](WittCarryAtlas/Witt/RowDegree.lean) works over the integers.
If every suffix coordinate has natural degree at most $p^{n+i}-1$, the
difference $r_j-y_j$ has natural degree at most $p^{n+j}-p$. Above this
bound only the diagonal ghost term survives. The proof cancels $p^j$
over the integers. Applying 04f to the padded suffix and reducing gives
[RowNonvanishing](WittCarryAtlas/Witt/RowNonvanishing.lean).

For every normalized word set $n=\operatorname{length}(w)+1$, $N_j=p^{n+j}-1$ and $D_j=r_{j+2}-r_j^p$.
Then $r_j$ and $D_j$ have highest terms $-X^{N_j}$ and $-X^{N_{j+2}}$,
respectively. Their constant terms vanish. Both are nonzero with orders
between 1 and their respective degrees. The result includes empty words
and $p=2$. At $p=3$, `wordRow` is definitionally `Ternary.differenceRow`.
It supplies finite ceilings for the higher discrepancies. The observed
first terms, including [the fifth and sixth coordinates](../exploration/fifth-coordinate.md),
remain separate from these results. The scalar estimates of
05.2, reachability questions and the run law remain outside this proof.

### Declaration map

The source keys refer to [the arbitrary digit update](../exploration/residuals.md#an-integral-update-for-any-digit)
(Update), [the original residuals](../exploration/residuals.md#connection-to-the-original-residuals)
(Lift and Rows), [coefficient comparison](../ternary/cancellation/cancellation.md#carry-rows-for-the-general-proof)
(Agreement) and [the all-coordinate proof](../exploration/residuals.md#all-coordinates-of-the-difference-row-have-a-fixed-highest-term)
(Top). All results below are complete under their stated hypotheses.
No additional proof obligations remain in 05.1.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Update | `WittCarryAtlas.Witt.row` | Difference $y-Vy$ | `verschiebung` | Defined and audited |
| Update | `WittCarryAtlas.Witt.wordRow` | General prime, normalized difference row | `row`, `input`, `shift` | Defined and audited |
| Update | `WittCarryAtlas.Witt.advance` | Append at current head, then shift | `teichmuller`, `shift` | Defined and audited |
| Update | `WittCarryAtlas.Witt.shift_add_digit` | Any readout $n$, a digit shifted to $n$ updates its suffix | `coeff_add_verschiebung_iterate` | Proved for Witt vectors |
| Update | `WittCarryAtlas.Witt.suffix_append` | Every field word and digit, $y'=S(y+[b])$ | `input_append_digit`, `shift_add_digit` | Proved for Witt vectors |
| Update | `WittCarryAtlas.Witt.row_zero` | Any suffix, $r_0=y_0$ | `add_coeff_zero` | Proved for Witt vectors |
| Update | `WittCarryAtlas.Witt.row_advance` | Any commutative ring, exact arbitrary digit vector formula above | `v_shift`, `verschiebung_injective`, `row_zero` | Proved for Witt vectors |
| Update | `WittCarryAtlas.Witt.ghost_shift` | Any ring, $p g_j(Sy)=g_{j+1}(y)-y_0^{p^{j+1}}$ | `v_shift`, `ghostComponent_verschiebung` | Proved for Witt vectors |
| Update | `WittCarryAtlas.Witt.ghost_row_advance` | Any commutative ring, denominator-free recurrence for all $j$ | `row_advance`, `ghost_shift` | Proved for Witt vectors |
| Lift | `WittCarryAtlas.Witt.integralInput` | Exact 1, integer digits, zero padding | `WittVector.mk` | Defined and audited |
| Lift | `WittCarryAtlas.Witt.integral_padding` | All coordinates at or past the readout vanish | `integralInput` | Proved for integral words |
| Lift | `WittCarryAtlas.Witt.integralSuffix` | Shift the genuine integral sum to the readout | `integralInput`, `shift` | Defined and audited |
| Lift | `WittCarryAtlas.Witt.integralSuffix_append` | Any integer digit, suffix update over the integers | `shift_add_digit`, `coeff_add_of_disjoint` | Proved for integral words |
| Lift | `WittCarryAtlas.Witt.reduce_integralInput` | Reduction gives the field input for the reduced list | `integralInput`, `input` | Proved for integral words |
| Lift | `WittCarryAtlas.Witt.reduce_integralSuffix` | Reduction commutes with the suffix construction | `reduce_integralInput`, `map_teichmuller` | Proved for integral words |
| Lift | `WittCarryAtlas.Witt.reduce_wordRow` | Reduction of the difference gives the actual field row | `reduce_integralSuffix`, `map_verschiebung` | Proved for integral words |
| Rows | `WittCarryAtlas.Witt.rational` | Inclusion of integer polynomials into rational polynomials | `mapRingHom` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.scaled` | Divide an integer polynomial by $p^j$ in rational coefficients | `rational` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.carryF` | Divided difference $F_j$ on integer polynomials | `scaled` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.residual` | Expression $R_j$ for arbitrary digit and response arrays | `carryF`, `scaled` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.normalized` | Normalized ghost $\sigma_j$ | `scaled`, `ghostComponent` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.scaled_mul` | An extra factor $p$ cancels one normalization step | `scaled` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.scaled_sub` | Normalization preserves subtraction | `scaled` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_shift` | $\sigma_j(Sy)=\sigma_{j+1}(y)-P_{j+1}(y_0)$ | `ghost_shift`, `scaled_mul`, `scaled_sub` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_advance` | Every integral suffix and digit, $a'_j=a_{j+1}-f_{b,j}(A)$ | `ghost_row_advance`, `scaled_mul` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_zero` | $\sigma_0(y)=y_0$ in rational polynomials | `ghostComponent_apply` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_row_succ` | $\sigma_{j+1}(r)=\sigma_{j+1}(y)-\sigma_j(y)$ | `ghostComponent_verschiebung`, `scaled_mul` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_row_one` | $\sigma_1(r)=y_1-y_0+P_1(y_0)$ | `normalized_shift`, `normalized_row_succ` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.residual_eq_sub` | Actual lifts, arbitrary cut, $R_j$ is a difference of suffix ghosts | `split_ghost`, `scaled_sub` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.residual_head` | Actual lifts, $R_0=U_n$ for any input | `residual_eq_sub`, `normalized_zero` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.residual_eq_suffix` | Integer word at readout $n$, $R_j=\sigma_j(y)$ | `residual_eq_sub`, `integral_padding` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_empty` | All initial rows $f_{0,j}(X)-f_{1,j}(X)$ | `normalized_advance`, `normalized_row_succ` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.normalized_append` | All integer word extensions, exact normalized update | `integralSuffix_append`, `normalized_advance` | Proved over integral lifts |
| Agreement | `WittCarryAtlas.Witt.negligible` | Prime $p$, additive subgroup $p\mathbb Z_{(p)}$ | `AddSubgroup`, `Nat.Prime.dvd_mul` | Defined and audited |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough` | Inclusive cutoff $N$ for two rational polynomials | `negligible` | Defined and audited |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.refl` | Every polynomial agrees with itself | `zero_mem` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.symm` | Reverse comparison | `neg_mem` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.trans` | Compose comparisons at one cutoff | `add_mem` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.mono` | Restrict to $M\le N$ | `AgreeThrough` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.add` | Add two comparisons | `add_mem`, `coeff_add` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.sub` | Subtract two comparisons | `sub_mem`, `coeff_sub` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.neg` | Negate both operands | `AgreeThrough.sub` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.AgreeThrough.sum` | Sum comparisons over any finite index set | `sum_mem`, `finsetSum_coeff` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.negligible_int` | An integer is negligible iff its reduction vanishes | `ZMod.intCast_zmod_eq_zero_iff_dvd` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq` | Global difference belongs to $p\mathbb Z[X]$ | `rational` | Defined and audited |
| Agreement | `WittCarryAtlas.Witt.LiftEq.refl` | Zero difference | `LiftEq` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.symm` | Negate the witness | `LiftEq` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.trans` | Compose via addition of witnesses | `LiftEq` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.add` | Add two exact lift comparisons | `LiftEq` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.sub` | Subtract exact lift comparisons | `LiftEq` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.sum` | Finite sum of exact lift comparisons | `Finset.induction_on` | Proved for polynomials |
| Agreement | `WittCarryAtlas.Witt.LiftEq.agree` | Every global comparison implies agreement through any $N$ | `negligible_int`, `coeff_map` | Proved for polynomials |
| Lift | `WittCarryAtlas.Witt.reducePoly` | Coefficient reduction to the prime field | `mapRingHom` | Defined and audited |
| Lift | `WittCarryAtlas.Witt.reduce_eq_iff` | Equal reductions iff $p$ divides the polynomial difference | `C_dvd_iff_dvd_coeff` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.pow_lift_dvd` | Any commutative ring, $p$ divides the difference implies $p^{j+1}$ divides the difference of $p^j$ powers | `Nat.Prime.dvd_add_pow_sub_pow_of_dvd` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.scaled_pow_congr` | Congruent lifts give globally equivalent divided powers | `pow_lift_dvd`, `reduce_eq_iff` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.carryF_congr` | Both arguments may vary by multiples of $p$ | `scaled_pow_congr`, `LiftEq.sub` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.residual_congr` | Compatible representatives below $n$, any $j$ | `carryF_congr`, `LiftEq.sum` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.residual_integral` | Correct lifts below $n$ give integral $R_0$ reducing to the actual response | `residual_congr`, `residual_head`, `map_response` | Proved for integral lifts |
| Lift | `WittCarryAtlas.Witt.normalized_congr` | Compatible coordinates through $j$ give equivalent normalized ghosts at $j$ | `normalized_shift`, `scaled_pow_congr` | Proved for integral lifts |
| Rows | `WittCarryAtlas.Witt.carryRow` | First residual and consecutive residual differences | `residual` | Defined and audited |
| Rows | `WittCarryAtlas.Witt.response_at_zero` | Any commutative ring, $U_0=t$ | `add_coeff_zero` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.carryRow_eq` | Every integer word, $a_j=\sigma_j(r)$ | `residual_eq_suffix`, `normalized_row_succ`, `row_zero` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.carryRow_congr` | Independent compatible input and response lifts below $n$ | `residual_congr`, `LiftEq.sub` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.carryRow_error` | Arbitrary consistent arrays, exact correction only at $j=0$ | `extend_prefix`, `carryRow` | Proved over integral lifts |
| Rows | `WittCarryAtlas.Witt.carryRow_advance` | Input lifts below $n$, response lifts through $n$, update modulo $p\mathbb Z[X]$ | `carryRow_error`, `residual_integral`, `reduce_eq_iff` | Proved over integral lifts |
| Update | `WittCarryAtlas.Ternary.differenceRow_append` | Word and any digit, vector formula for the existing row | `suffix_append`, `row_advance`, `U_eq_coeff` | Proved for ternary Witt vectors |
| Update | `WittCarryAtlas.Ternary.normalized_advance_zero` | Any integral suffix and polynomial digit, normalized index zero | `advance_head`, `normalized_zero` | Proved for ternary Witt vectors |
| Update | `WittCarryAtlas.Ternary.reduce_row` | Integral row reduces to the original ternary differenceRow | `reduce_wordRow` | Proved for ternary Witt vectors |
| Update | `WittCarryAtlas.Ternary.U_from_row` | Any ternary word and digit, $B-bA^2+(1-b^2)A$ | `advance_head`, `suffix_append`, `differenceRow_head` | Proved for ternary Witt vectors |
| Top | `WittCarryAtlas.Witt.row_gap` | Any integral suffix with the displayed degree bounds, $\deg(r_j-y_j)\le p^{n+j}-p$ | `diagonal`, `v_bound` | Proved over integral lifts |
| Top | `WittCarryAtlas.Witt.integralSuffix_top` | Integer word, $y_j$ ends in $-X^{N_j}$ | `integral_response_top`, `integral_padding` | Proved over integral lifts |
| Top | `WittCarryAtlas.Witt.integralRow_top` | Integer word, $r_j$ ends in $-X^{N_j}$ | `row_gap`, `integralSuffix_top` | Proved over integral lifts |
| Top | `WittCarryAtlas.Witt.discrepancy` | All primes, $D_j=r_{j+2}-r_j^p$ | `wordRow` | Defined and audited |
| Top | `WittCarryAtlas.Witt.wordRow_gap` | Field word, $\deg(r_j-y_j)\le p^{n+j}-p$ | `row_gap`, `reduce_wordRow`, `reduce_integralSuffix` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.wordRow_top` | Field word, highest term $-X^{N_j}$ | `integralRow_top`, `reduce_wordRow` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.wordRow_coeff_zero` | Every difference coordinate vanishes at zero | `response_coeff_zero`, `input_padding`, `map_verschiebung` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.discrepancy_top` | Highest term of $D_j$ is $-X^{N_{j+2}}$ | `wordRow_top`, `natDegree_pow` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.discrepancy_coeff_zero` | $D_j(0)=0$ | `wordRow_coeff_zero` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.wordRow_bounds` | $r_j\ne0$, $1\le o(r_j)\le N_j$ | `wordRow_top`, `wordRow_coeff_zero` | Proved for Witt words |
| Top | `WittCarryAtlas.Witt.discrepancy_bounds` | $D_j\ne0$, $1\le o(D_j)\le N_{j+2}$ | `discrepancy_top`, `discrepancy_coeff_zero` | Proved for Witt words |

## Milestone 05.2 results

**Verified for ternary scalar polynomials.** Write $Z$ for the formal
`Polynomial.X`, $b\in\{1,-1\}\subset\mathbb Z$, $N=3^r$ and
$D_r=F_{r+1}(b,Z)-F_r(b,Z)$ with `Witt.carryF` from 05.1.
All congruences are coefficientwise in $\mathbb Q[Z]$, with differences
in $3\mathbb Z_{(3)}$. The [carry update](#milestone-051-results)
**subtracts** $D_r$. The signs here are those of $D_r$ itself.

### 05.2a · Exact formulas

[Scalar](WittCarryAtlas/Ternary/Scalar.lean) proves for all $k\ge1$
$$
[Z^k]D_r=\frac{b^{k-1}}k
\left(\binom{3N-1}{k-1}-\binom{N-1}{k-1}\right)
=\frac{(-b)^{k-1}}k\left(P_{3N}(k)-P_N(k)\right),
\quad P_M(k)=\prod_{1\le j<k}(1-M/j).
$$
For $k=1$ the products are empty. For $k>M>0$ the corresponding
product vanishes. No negative powers or bounds on $k$ are required.
For either sign, $D_0=bZ^2+Z^3/3$ exactly. For the zero digit,
$D_r=Z^{3N}/(3N)-Z^N/N$ exactly. The linear term vanishes for unit
digits. At $b=0,r=0$ it is $-Z$.

### 05.2b · Precision before division

[LocalRationals](WittCarryAtlas/Witt/LocalRationals.lean) gives the subring
of rationals integral at any prime $p$. Only locally integral multipliers
are used to preserve negligible differences. For $p^s\nmid k$ the
ratio $p^s/k$ is itself negligible. Product precision is expressed by
explicit witnesses $1+d z$ with $z$ locally integral.

[ScalarPrecision](WittCarryAtlas/Ternary/ScalarPrecision.lean) takes
$q=3^s$ and $N=qL$ with $L=q$ or $3q$. Up to $k=3L$ the product
difference is a multiple of $q$ in $\mathbb Z_{(3)}$, enough when $q\nmid k$.
Through $2L$, isolating $j=L$ gives precision $3q$. The remaining
boundary $k=3q$ consumes an extra power of three. Reflection pairs
$j$ with $3q-j$ and leaves only $q,2q$ relevant modulo $9q$.
[ScalarCoefficients](WittCarryAtlas/Ternary/ScalarCoefficients.lean)
therefore gives a single boundary formula when $N=tq^2$,
$$
[Z^{3q}]D_r\equiv -t+4t^2q/3.
$$
At $t=3$ this is negligible even for $s=0$. At $t=1$ it gives $-1$
for $s\ge2$ and $3$ for $s=1$. The exceptional coefficient at $r=2$
is exactly $173586$, divisible by three. The next is $312455b$.

### 05.2c · Required windows and sharp endpoints

[ScalarBounds](WittCarryAtlas/Ternary/ScalarBounds.lean) proves
`Witt.AgreeThrough` with inclusive cutoffs. The single-term window
extends to $3q-1$ on even rows and $5q-1$ on odd rows. Restricting
these via `AgreeThrough.mono` gives the two required estimates.

| Index | Required through | First term | Second term | Sharp comparison through |
|---|---:|---|---|---:|
| $r=2s+1$, $s\ge0$ | $\lfloor9q/2\rfloor$ | $-bZ^{4q}$ | $-Z^{5q}$ | $5q$ |
| $r=2s$, $s\ge2$ | $\lfloor5q/2\rfloor$ | $bZ^{2q}$ | $-Z^{3q}$ | $3q$ |
| $r=2$ | $7$ | $bZ^6$ | $-bZ^{10}$ | $10$ |

Each sharp comparison is with the sum of the displayed terms.
Three additional equivalences characterize exactly the coefficients
outside `negligible 3` through the second exponent. This is a scalar
statement. Applying it to a word requires controlling substitution,
terms beyond the cutoff and cancellation with other row contributions.
No assertion about attainable first orders or higher discrepancies is
used or proved. The run induction and gap estimates remain separate.

### Declaration map

**Formula** refers to [the coefficient calculation](../exploration/scalar-bounds.md#avoid-negative-exponents).
**Local** and **Products** refer to [ordinary indices](../exploration/scalar-bounds.md#ordinary-indices)
and 05.1c. **Boundary** and **Sharp** refer to [the two endpoints](../exploration/scalar-bounds.md#even-rows)
and [odd rows](../exploration/scalar-bounds.md#odd-rows).
**Run** refers to [the manuscript estimate](../ternary/orders/run-law.md#the-coefficient-estimate).
All unit statements below assume $b=\pm1$. There are no outstanding 05.2 obligations.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Local | `WittCarryAtlas.Witt.integralAt` | Prime $p$, subring of rationals with denominators prime to $p$ | `Subring`, `Nat.Prime.dvd_mul` | Defined and audited |
| Local | `WittCarryAtlas.Witt.integralAt_inv` | $p\nmid d$ implies $1/d$ is locally integral | `integralAt` | Proved for rationals |
| Local | `WittCarryAtlas.Witt.negligible_iff_multiple` | Negligible iff $p$ times a locally integral rational | `negligible`, `integralAt` | Proved for rationals |
| Local | `WittCarryAtlas.Witt.negligible_mul_integralAt` | Multiplying by a locally integral rational preserves negligibility | `negligible_iff_multiple` | Proved for rationals |
| Local | `WittCarryAtlas.Witt.pow_div_negligible` | $p^s\nmid k$ implies $p^s/k$ negligible | `integralAt_inv`, `negligible_iff_multiple` | Proved for rationals |
| Local | `WittCarryAtlas.Witt.prod_precision` | Locally integral $d$, factors in $1+d\mathbb Z_{(p)}$ give a product there | `Finset.induction_on`, `integralAt` | Proved for rationals |
| Formula | `WittCarryAtlas.Ternary.scalarD` | Ternary scalar correction for any integer digit | `carryF` | Defined and audited |
| Formula | `WittCarryAtlas.Ternary.scalarProduct` | Rational product $P_N(k)$ | `Finset.Ico` | Defined and audited |
| Formula | `WittCarryAtlas.Ternary.scalarD_zero_digit` | Exact two divided powers for zero at every index | `carryF_const` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_constant` | Constant coefficient zero for every integer digit | `carryF_const` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_initial` | Exact $bZ^2+Z^3/3$ for either sign | `carryF_const` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarProduct_eq` | Positive $N,k$, product equals signed shifted binomial | `choose_step`, `prod_Ico_succ_top` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarProduct_one` | $P_N(1)=1$ for every $N$ | `scalarProduct` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarProduct_zero` | $k>N>0$ implies $P_N(k)=0$ | `scalarProduct_eq` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.carryF_coeff_sign` | Unit, $k\ge1$, normalized coefficient of $F_r$ | `normalize_choose`, `coeff_X_add_C_pow` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_coeff_choose` | Unit, $k\ge1$, shifted binomial difference above | `carryF_coeff_sign` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_coeff_product` | Unit, $k\ge1$, product difference above | `scalarD_coeff_choose`, `scalarProduct_eq` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_above` | Unit, $k>3N$ implies coefficient zero | `scalarD_coeff_product`, `scalarProduct_zero` | Proved for scalar polynomials |
| Formula | `WittCarryAtlas.Ternary.scalarD_linear` | Unit, linear coefficient zero at every index | `scalarD_coeff_choose` | Proved for scalar polynomials |
| Products | `WittCarryAtlas.Ternary.scalarProduct_basic` | $L$ power of three, $k\le3L$, $P_{aqL}(k)\equiv1$ modulo $q$ | `ratio_mem`, `prod_precision` | Proved for rationals |
| Products | `WittCarryAtlas.Ternary.scalarProduct_single` | $L$ power of three, $k\le2L$, only $j=L$ matters modulo $3q$ | `prod_except`, `pow_div_negligible` | Proved for rationals |
| Products | `WittCarryAtlas.Ternary.scalarProduct_pair` | $q=3^s$, $P_{aq^2}(3q)$ agrees with the pair $q,2q$ modulo $9q$ | `reflected`, `prod_except` | Proved for rationals |
| Products | `WittCarryAtlas.Ternary.scalarD_ordinary` | Unit, $N=qL$, both powers of three, $0<k\le3L$, $q\nmid k$ implies negligible | `scalarProduct_basic`, `pow_div_negligible` | Proved for scalar polynomials |
| Products | `WittCarryAtlas.Ternary.scalarD_multiple` | Unit, $N=qL$, $L$ power of three, $3\nmid c$, $cq\le2L$, contribution only if $L<cq$ | `scalarProduct_single`, `integralAt_inv` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_boundary` | Unit, $N=tq^2$, $q=3^s$, coefficient at $3q$ as above | `scalarProduct_pair`, `scalarD_coeff_product` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_odd_three` | Unit, odd index, degree $3q$ negligible including $s=0$ | `scalarD_boundary` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_even_three` | Unit, even index, $s\ge2$, degree $3q$ gives $-1$ | `scalarD_boundary` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_two_nine` | Unit, index two, degree nine negligible | `scalarD_boundary` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_two_exact` | Unit, index two, exact coefficients at nine and ten | `scalarD_coeff_choose`, `Nat.choose_eq_factorial_div_factorial` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_two_ten` | Unit, index two, degree ten gives $-b$ | `scalarD_two_exact` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_early` | Under the multiple hypotheses, $cq\le L$ implies negligible | `scalarD_multiple` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_even_two` | Unit, even index, degree $2q$ gives $b$ | `scalarD_multiple` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_odd_four` | Unit, odd index, degree $4q$ gives $-b$ | `scalarD_multiple` | Proved for scalar polynomials |
| Boundary | `WittCarryAtlas.Ternary.scalarD_odd_five` | Unit, odd index, degree $5q$ gives $-1$ | `scalarD_multiple` | Proved for scalar polynomials |
| Run | `WittCarryAtlas.Ternary.scalarD_even_window` | Unit, $s\ge0$, single term through $3q-1$ | `scalarD_ordinary`, `scalarD_early`, `scalarD_even_two` | Proved for scalar polynomials |
| Run | `WittCarryAtlas.Ternary.scalarD_odd_window` | Unit, $s\ge0$, single term through $5q-1$ | `scalarD_ordinary`, `scalarD_early`, `scalarD_odd_three`, `scalarD_odd_four` | Proved for scalar polynomials |
| Run | `WittCarryAtlas.Ternary.scalarD_even` | Unit, $s\ge1$, $bZ^{2q}$ through $\lfloor5q/2\rfloor$ | `scalarD_even_window`, `AgreeThrough.mono` | Proved for scalar polynomials |
| Run | `WittCarryAtlas.Ternary.scalarD_odd` | Unit, $s\ge0$, $-bZ^{4q}$ through $\lfloor9q/2\rfloor$ | `scalarD_odd_window`, `AgreeThrough.mono` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_even_sharp` | Unit, $s\ge2$, both even terms through $3q$ | `scalarD_even_window`, `scalarD_even_three` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_odd_sharp` | Unit, $s\ge0$, both odd terms through $5q$ | `scalarD_odd_window`, `scalarD_odd_five` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_two_sharp` | Unit, both index-two terms through 10 | `scalarD_even_window`, `scalarD_two_nine`, `scalarD_two_ten` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_even_survivors` | Unit, $s\ge2$, $k\le3q$, survives iff $k=2q$ or $3q$ | `scalarD_even_sharp`, `sharp_iff` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_odd_survivors` | Unit, $s\ge0$, $k\le5q$, survives iff $k=4q$ or $5q$ | `scalarD_odd_sharp`, `sharp_iff` | Proved for scalar polynomials |
| Sharp | `WittCarryAtlas.Ternary.scalarD_two_survivors` | Unit, $k\le10$, survives at index two iff $k=6$ or $10$ | `scalarD_two_sharp`, `sharp_iff` | Proved for scalar polynomials |

## Milestone 05.3 results

### 05.3a · Precision and genuine word rows

[Substitution](../exploration/05-3.md#053a--precision-after-substitution)
uses inclusive bounds. For $M<(N+1)m$ the uncontrolled tail vanishes
exactly, even for the zero input. Equality would fail for $Z^{N+1}$ versus
zero at $X^m$. The coefficient lift preserves every zero. Only the
divided differences use invariance under lift changes. The word update
works at every index and cutoff, with no assumption on response orders.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Substitution | `WittCarryAtlas.Witt.zeroLift` | Canonical integer representative over any prime field | `Polynomial.monomial` | Proved for polynomials |
| Substitution | `WittCarryAtlas.Witt.coeff_zeroLift` | All coefficients equal the natural representatives | `zeroLift` | Proved for polynomials |
| Substitution | `WittCarryAtlas.Witt.reduce_zeroLift` | Right inverse of reduction | `coeff_zeroLift` | Proved for polynomials |
| Substitution | `WittCarryAtlas.Witt.AgreeThrough.comp` | Integral input zero below m, M < (N+1)m | `order_pow_ge`, `negligible_mul_integralAt` | Proved for polynomials |
| Substitution | `WittCarryAtlas.Witt.AgreeThrough.comp_zeroLift` | Same cutoff from reduced order ≥ m | `AgreeThrough.comp`, `coeff_zeroLift` | Proved for polynomials |
| Substitution | `WittCarryAtlas.Witt.carryF_comp` | Exact rational substitution at any integral polynomial | `carryF` | Proved for polynomials |
| Word update | `WittCarryAtlas.Ternary.digitLift` | Balanced integer representative | `ZMod` | Proved for ternary digits |
| Word update | `WittCarryAtlas.Ternary.cast_digitLift` | Reduction recovers digit | `digitLift` | Proved for ternary digits |
| Word update | `WittCarryAtlas.Ternary.digitLift_sign` | Nonzero digits lift to ±1 | `digitLift` | Proved for ternary digits |
| Word update | `WittCarryAtlas.Ternary.scalarD_comp` | Exact difference after substitution | `carryF_comp` | Proved for ternary digits |
| Word update | `WittCarryAtlas.Ternary.wordGhost` | Normalized difference row on lifted word | `integralSuffix`, `normalized` | Proved for Witt words |
| Word update | `WittCarryAtlas.Ternary.wordGhost_zero` | Agreement at all cutoffs with lifted A | `reduce_integralSuffix`, `LiftEq.agree` | Proved for Witt words |
| Word update | `WittCarryAtlas.Ternary.wordGhost_empty` | Zero-digit minus unit scalar | `normalized_empty` | Proved for Witt words |
| Word update | `WittCarryAtlas.Ternary.wordGhost_append` | Subtract substituted scalar at any row and cutoff | `normalized_append`, `carryF_congr`, `scalarD_comp` | Proved for Witt words |

### 05.3b · Maximal runs

[Weight and sign](../exploration/05-3.md#053b--weight-and-sign) use
a left-to-right scan. The closed runs are stored in reading order, and
the active suffix is extended until a zero closes it. At the end only
a nonempty suffix is added. Splitting a positive run at an interior
position preserves weight exactly for two odd pieces. Crossing a zero
always costs strictly more, even at the ends. No quantitative gap is used.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Weight | `WittCarryAtlas.Ternary.H` | Run factor with H(0)=1 | `Nat` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_odd` | Length 2s+1 gives twice 3^s | `H` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_even` | Length 2s+2 gives four times 3^s | `H` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_pos` | Every length | `H` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_split` | Submultiplicative with equality for empty parts or two odd parts | `H_even`, `H_odd` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_step` | Strict increase at every step | `H_even`, `H_odd` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_gap` | Strict across one zero, both lengths arbitrary | `H_step`, `H_even`, `H_odd` | Proved for naturals |
| Weight | `WittCarryAtlas.Ternary.H_lt_pow` | H(j) below 3^j for j positive | `H_split` | Proved for naturals |
| Runs | `WittCarryAtlas.Ternary.closedRuns` | Runs already closed by zeros | `List.foldl` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.activeRun` | Pending nonzero suffix | `List.foldl` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runs` | All maximal runs | `closedRuns`, `activeRun` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.scan_zero` | Close at a zero | `runs` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.scan_unit` | Extend on a nonzero digit | `activeRun`, `closedRuns` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.activeRun_units` | Active suffix contains no zero | `scan_unit`, `scan_zero` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.scan_run` | Append any zero-free list | `scan_unit` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runs_units` | Every recorded run is nonempty and zero-free | `activeRun_units`, `scan_zero`, `scan_unit` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.closedWeight` | Product over closed runs | `closedRuns`, `H` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W` | Include the active suffix | `closedWeight`, `H` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_prod` | Full product formula | `runs`, `W` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.closedWeight_pos` | Positive even with no closed runs | `H_pos` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_pos` | Positive on all words | `closedWeight_pos`, `H_pos` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_zero` | Trailing zero preserves weight | `scan_zero`, `W_prod` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_run` | Multiply by H at a run boundary | `scan_run` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_suffix` | Arbitrary suffix bound, strict if suffix contains zero | `H_gap`, `H_split`, `scan_zero`, `scan_unit` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_le_H` | Global length bound and strictness with zeros | `W_suffix` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.evenSum` | Sum at one-based even indices | `List.reverseRec` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.evenSum_append` | Update by position parity | `evenSum` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.mu` | Odd negative first digit, even first minus even positions | `evenSum` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runs_zero` | Trailing zero preserves run list | `scan_zero` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.activeRun_eq_nil_iff` | Boundary iff empty or ending in zero | `scan_zero`, `scan_unit` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runs_run` | Append nonempty zero-free list at a boundary | `scan_run` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runs_all_zero` | No runs, including length zero | `runs_zero` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.W_all_zero` | Weight one, including length zero | `runs_all_zero`, `W_prod` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runSign` | Start at −1, square and multiply per run | `mu` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runSign_append` | Signed fold update | `runSign` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runSign_sq` | Product of squared multipliers | `runSign_append` | Proved for ternary lists |

### 05.3c · The signed coefficient

[The word target](../exploration/05-3.md#053c--carry-only-the-coefficient-at-the-weight)
follows from a stronger simultaneous induction. Let $P$ be the product
of the closed weights, $c$ the signed fold on the closed runs and $R$
the pending run. In the normalized difference ghost at every index $j$,
all degrees below $P H(\operatorname{length}(R)+j)$ are negligible.
At this degree the residue is as follows.

* If $R$ is empty it is $c$ for $j=0$ and zero otherwise.
* Otherwise it is $c^2$ times the run multiplier with parity determined
  by $\operatorname{length}(R)+j$. Only positions already in $R$
  contribute to the sum.

This statement uses additive agreement with integer representatives.
It imposes no integrality on later rational coefficients. At $j=0$,
reduction gives the actual polynomial $A$. Thus $d\ge W$ and the
coefficient at $W$ is exactly the signed fold, even when zero.
Equality is equivalent to every even run surviving. Strict rise is
equivalent to at least one cancelling even run. [Ten checked examples](WittCarryAtlas/Examples/RunLaw.lean)
test $W$ and this coefficient. Later orders after cancellation require
separate proofs or computations.

### Tracked scalar powers

[The optional displacement corollary](../exploration/05-3.md#optional-corollary--where-the-internal-power-can-enter)
uses $q=3^s$ and $s\ge2$ for the positive second terms. The degree
inequalities themselves hold at all $s$, for an arbitrary suffix of the
specified length. The interior polynomial has exact order $M=3q\,d(v)$,
with $2M\ge3W(w)$. Initially $M=3q$ and $4M\ge9W(w)$.
Displacement follows under $2d(w)<3W(w)$, hence for every word
attaining its weight. The statement concerns individual terms.
Unrestricted displacement, the proposed growth bounds, and the
missing-power conjecture remain open. No graph data enter the proofs.
The quantitative run gap is proved in 05.4 below. No 05.3 targets remain.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Precision | `WittCarryAtlas.Ternary.AtWeight` | Negligible below m, specified residue at m including zero | `negligible` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.AtWeight.congr` | Transfer across inclusive agreement | `AgreeThrough` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.AtWeight.sub` | Subtract residues at a common bound | `AtWeight` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.AtWeight.lower` | Zero residue at any smaller index | `AtWeight` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.atWeight_rational` | Exact equivalence for integral lifts | `negligible_int`, `le_order_iff` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.AtWeight.comp` | Positive input bound m, scalar bound n, coefficient at mn | `AgreeThrough.comp_zeroLift`, `coeff_mul_of_order_ge` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.scalar_unit_at` | Nonzero digit, any j including zero | `scalarD_even_window`, `scalarD_odd_window` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.scalar_zero_at` | Zero digit at H(j), including j=0 | `scalarD_zero_digit`, `H_lt_pow` | Proved for polynomials |
| Runs | `WittCarryAtlas.Ternary.runPhase` | Pending run coefficient at arbitrary ghost index | `evenSum` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runPhase_zero` | Index zero recovers the signed fold | `runSign_append` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.pow_H` | Every positive run exponent acts as squaring | `H` | Proved for ternary lists |
| Runs | `WittCarryAtlas.Ternary.runPhase_append` | Coefficient update for zero-free pending run | `H_split`, `evenSum_append` | Proved for ternary lists |
| Signed law | `WittCarryAtlas.Ternary.wordGhost_at` | Every normalized row, bound and residue | `wordGhost_append`, `AtWeight.comp`, `runPhase_append`, `H_gap` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.run_law` | Order ≥ W and exact coefficient for every word | `wordGhost_at`, `wordGhost_zero`, `atWeight_rational` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.A_below_W` | All lower coefficients vanish | `run_law`, `le_order_iff` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.coeff_W_zero` | Appending zero preserves the coefficient | `run_law`, `runs_zero` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.coeff_W_run` | Append nonempty run at empty or zero boundary | `run_law`, `runs_run`, `runSign_append` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.coeff_W_sq` | Product over all squared multipliers | `run_law`, `runSign_sq` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.coeff_W_all_zero` | Coefficient −1 at degree one, all lengths | `run_law`, `runs_all_zero`, `W_all_zero` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.d_gt_W_iff` | Strict rise iff some even run cancels | `run_law`, `runs_units`, `lt_order_iff` | Proved for Witt words |
| Signed law | `WittCarryAtlas.Ternary.d_eq_W_iff` | Equality iff every even run survives | `d_gt_W_iff`, `run_law` | Proved for Witt words |
| Internal powers | `WittCarryAtlas.Ternary.wordGhost_internal` | Unit, s ≥ 2, two-term update through actual source order | `wordGhost_append`, `scalarD_even_sharp`, `AgreeThrough.comp_zeroLift`, `d_bounds` | Proved for Witt words |
| Internal powers | `WittCarryAtlas.Ternary.wordGhost_initial` | Initial digit, s ≥ 2, two-term window | `wordGhost_empty`, `scalarD_even_sharp` | Proved for Witt words |
| Internal powers | `WittCarryAtlas.Ternary.internal_power_bound` | Any suffix of length 2s+1, exact power order and bound | `W_suffix`, `run_law`, `d_eq_natTrailingDegree` | Proved for Witt words |
| Internal powers | `WittCarryAtlas.Ternary.initial_power_bound` | Length 2s, initial bound | `W_le_H`, `H_even` | Proved for Witt words |
| Internal powers | `WittCarryAtlas.Ternary.displacement_of_no_cancel` | No cancelling run implies small rise condition | `d_eq_W_iff`, `W_pos` | Proved for Witt words |
| Displacement | `WittCarryAtlas.Ternary.internal_power_displaced` | Suffix length 2s+1 and 2d < 3W | `internal_power_bound` | Proved under displayed bound |
| Displacement | `WittCarryAtlas.Ternary.initial_power_displaced` | Length 2s and 2d < 3W | `initial_power_bound` | Proved under displayed bound |

## Milestone 05.4 results

### 05.4a · Quantitative comparisons and the start of a run

[Run boundary, steps 1–2](../exploration/run-boundary.md#derivation-from-the-normalized-ghosts).
Cutoffs N are inclusive, with strict integer tests on N. The earlier
H_split gives the equality cases, including zero lengths. At a zero,
the shifted higher ghost can be kept explicitly even for the exceptional
pair. Row zero uses the linear term of the zero scalar directly.
All comparisons of rationals remain additive.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Costs | `WittCarryAtlas.Ternary.posEven` | Positive even length | `Nat` | Proved for naturals |
| Costs | `WittCarryAtlas.Ternary.H_split_cost` | Positive split other than odd/odd costs 4/3 | `H_odd`, `H_even` | Proved for naturals |
| Costs | `WittCarryAtlas.Ternary.H_step_cost` | One extra position costs at least 3/2 | `H_odd`, `H_even` | Proved for naturals |
| Costs | `WittCarryAtlas.Ternary.H_gap_pair` | Positive even/even costs 9/8 | `H_even`, `H_odd` | Proved for naturals |
| Costs | `WittCarryAtlas.Ternary.H_gap_other` | All other gaps cost at least 3/2, including empty lengths | `H_step_cost`, `H_even`, `H_odd` | Proved for naturals |
| Costs | `WittCarryAtlas.Ternary.H_pow_cost` | Positive j, ratio of 3^j to H(j) at least 3/2 | `H_split`, `H_lt_pow` | Proved for naturals |
| Precision | `WittCarryAtlas.Ternary.Through` | Represent rational coefficients through N by a field polynomial | `negligible` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.Through.transfer` | Transfer across additive agreement | `AgreeThrough` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.Through.sub` | Subtract at shared precision | `Through` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.Through.change` | Replace the field polynomial through N | `Through` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.through_int` | Integer lift compared to reduction | `reducePoly` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.Through.head` | Read actual A through N | `wordGhost_zero`, `negligible_int` | Proved for polynomials |
| Precision | `WittCarryAtlas.Ternary.AtWeight.below` | Zero through any strictly smaller cutoff | `AtWeight` | Proved for polynomials |
| Start | `WittCarryAtlas.Ternary.ghost_after_zero` | Positive j below 3W·H(j)/2, retain shifted row | `H_pow_cost`, `wordGhost_append`, `AgreeThrough.comp_zeroLift` | Proved for Witt words |
| Start | `WittCarryAtlas.Ternary.ghost_shift_gap` | Shifted row vanishes in that range outside pairs | `wordGhost_at`, `H_gap_other` | Proved for Witt words |
| Start | `WittCarryAtlas.Ternary.ghost_empty_gap` | Empty prefix, positive j below 3H(j)/2 | `wordGhost_empty`, `H_step_cost` | Proved for Witt words |
| Start | `WittCarryAtlas.Ternary.ghost_start_odd` | Empty or zero-ending, j odd, below 3W·H(j)/2 | `ghost_after_zero`, `ghost_shift_gap`, `ghost_empty_gap` | Proved for Witt words |
| Start | `WittCarryAtlas.Ternary.A_trailing_zero` | Any prefix, unchanged below 3W/2 | `ghost_shift_gap`, `scalarD_zero_digit`, `Through.head` | Proved for Witt words |

### 05.4b · Polynomial windows and order gap

[Steps 3–5](../exploration/run-boundary.md#derivation-from-the-normalized-ghosts)
hold with the proposed strict windows. For a nonempty pending run of
length $L$, index $j$, prefix $v$ at a run boundary and $T=W(v)H(L+j)$,
the odd total formula holds below $4T/3$. The even formula holds
below $7T/6$ including for unfinished runs. It retains the incoming
ghost explicitly. The power comparison uses the difference of squares
and Frobenius on actual field polynomials.

`blocks` stores the newest block first, with digits in reading order.
Empty blocks record leading, repeated and trailing zeros. Thus adjacent
positive even blocks mean exactly one separating zero. `baseWord` adds
a closing zero, which the proved window allows us to remove.
For a nonempty last run the extra summand is zero except at a pair,
where it is $-b(S)A(u)^{H(|S|+|R|+1)}$ with $S$ the preceding run
and $u$ the prefix before it. When $d>W$ this gives $8d\ge9W$.
Without a pair we obtain $6d\ge7W$, hence $8d>9W$. No growth or
reachability assumptions enter.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Windows | `WittCarryAtlas.Ternary.ghost_odd_window` | Nonempty pending run at a boundary, odd total and 3N < 4T | `ghost_start_odd`, `H_split_cost`, `scalarD_even_window` | Proved for Witt words |
| Windows | `WittCarryAtlas.Ternary.square_frobenius_window` | Field polynomials of order ≥ m matching below 4m/3, exponent twice 3^s | `order_mul_ge`, `sub_pow_char_pow` | Proved for Witt words |
| Windows | `WittCarryAtlas.Ternary.ghost_even_window` | Even total, 6N < 7T, incoming ghost represented by E | `ghost_odd_window`, `square_frobenius_window`, `scalarD_odd_window` | Proved for Witt words |
| Windows | `WittCarryAtlas.Ternary.A_run_window` | Final nonempty run, incoming E zero for odd length | `ghost_even_window`, `ghost_odd_window`, `Through.head` | Proved for Witt words |
| Blocks | `WittCarryAtlas.Ternary.blocks` | Split at every zero, newest first | `List.foldl` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.validBlocks` | Every block zero-free | `List` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.baseWord` | Reassemble with closing zero | `List` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.blocks_spec` | Valid split recovers original plus zero | `blocks`, `baseWord` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.base_boundary` | Closing zero empties active run | `scan_zero` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.base_weight` | Multiply by H, including empty block | `W_zero`, `W_run` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.paired` | Positive even block following positive even block | `posEven` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.hasPair` | Existence of such adjacency | `paired` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.crossing` | Extra polynomial from previous run | `paired`, `baseWord` | Proved for ternary lists |
| Blocks | `WittCarryAtlas.Ternary.pair_weight` | Valid preceding blocks, eligible pair gives exact scaled weight | `H_gap_pair`, `base_weight` | Proved for ternary lists |
| Gap | `WittCarryAtlas.Ternary.ghost_crossing` | Incoming ghost below 7/6 for nonempty new block | `ghost_after_zero`, `ghost_shift_gap`, `ghost_odd_window`, `pair_weight` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.block_window` | Actual polynomial window through closing zero | `ghost_crossing`, `A_run_window`, `A_trailing_zero` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.base_coeff` | Signed update for any nonempty zero-free block | `coeff_W_run`, `coeff_W_zero` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.crossing_below` | Crossing vanishes strictly below 9/8 | `run_law`, `pair_weight` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.A_gap` | Strict rise, coefficient vanishing for either cutoff | `block_window`, `base_coeff`, `crossing_below` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.d_gap` | Strict rise implies 8d ≥ 9W | `A_gap`, `A_ne_zero` | Proved for Witt words |
| Gap | `WittCarryAtlas.Ternary.d_gap_no_pair` | Strict rise without pair implies 6d ≥ 7W and 8d > 9W | `A_gap`, `W_pos` | Proved for Witt words |

### 05.4c · Nonzero digits

[Digit arithmetic](../exploration/05-4.md#precision-and-arithmetic-details).
Write $m=a+2u$ and $W=2^a3^u$ for the nonzero count and weight.
A positive power $d=3^k>1$ forces cancellation and $4\mid W$.
Equality in the gap would require a pair, hence $16\mid W$, contradicting
oddness of $3^k$. This gives $9\cdot2^a<8\cdot3^{k-u}$.
Writing $r=k-u$, we have $a\ge2$ and $r\ge2$. For all $r\ge2$,
$8\cdot3^r\le9\cdot2^{2r-1}$ by induction, including equality at two.
Thus $a\le2r-2$. This gives the requested count and excludes $k=1$
without any condition on the number of zeros.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Counting | `WittCarryAtlas.Ternary.nonzeroCount` | Length after removing zeros | `List.filter` | Proved for ternary lists |
| Counting | `WittCarryAtlas.Ternary.four_dvd_H` | Positive even factor divisible by four | `H_even` | Proved for ternary lists |
| Counting | `WittCarryAtlas.Ternary.pair_dvd_weight` | Valid blocks containing a pair force 16 dividing weight | `base_weight`, `four_dvd_H` | Proved for ternary lists |
| Counting | `WittCarryAtlas.Ternary.weight_count` | Simultaneous digit count and weight factorization | `blocks_spec`, `base_weight`, `H_even`, `H_odd` | Proved for ternary lists |
| Powers | `WittCarryAtlas.Ternary.boundary_pair` | 8d = 9W forces an eligible pair and 16 dividing W | `d_gap_no_pair`, `pair_dvd_weight` | Proved for Witt words |
| Powers | `WittCarryAtlas.Ternary.rise_four_dvd` | Strict rise forces 4 dividing W | `d_gt_W_iff`, `W_prod`, `four_dvd_H` | Proved for Witt words |
| Powers | `WittCarryAtlas.Ternary.power_digit_bound` | d = 3^k with k ≥ 1 forces k ≥ 2 and at most 2k−2 nonzero digits | `weight_count`, `rise_four_dvd`, `boundary_pair`, `d_gap` | Proved for Witt words |
| Powers | `WittCarryAtlas.Ternary.d_ne_three` | No normalized ternary word has order three | `power_digit_bound` | Proved for Witt words |
| Powers | `WittCarryAtlas.Ternary.d_all_zero` | All-zero words have order one at every length | `d_eq_W_iff`, `runs_all_zero` | Proved for Witt words |

### 05.4d · Signed equality and the narrow interval

[The signed rule](../exploration/run-boundary.md#from-the-polynomial-to-the-test)
is proved. `Boundary x m a` controls coefficients up to $m/8$ and
requires $a=0$ when $8\nmid m$. This last condition matters when powers
turn a fractional target into an integer. For a word with cancelled
weight coefficient, `signed_boundary` applies with $m=9W$.
`boundary_iff` and `boundary_digits_iff` need no cancellation hypothesis.

`boundaryDigits` picks the first cancelled run $S$ in reading order.
Earlier blocks must survive. With no subsequent block, the left pair
must be eligible. Otherwise the next block $R$ can also cancel only if
it pairs with $S$. Without that right pair we need the left pair and
survival of $R$. With the right pair, the only additional test in the
presence of a left pair is $\mu(R)\ne b(S)$. All blocks after $R$
must survive. Empty blocks always survive and cannot pair.
Equality implies $16\mid W$ and $18\mid d$ in `ℕ∞`.

`narrow_interval` proves the stronger **necessary** condition when
$9W/8<d<7W/6$. There is exactly one cancellation with both neighbors
eligible and $\mu(R)=b(S)$. No converse is asserted.
[Kernel regressions](WittCarryAtlas/Examples/Boundary.lean) check `11011`,
`11012`, `12011012` and `12011021`. Only the last has zero endpoint
coefficient, giving $d>72$. The [05.5 proof](#milestone-055-results) gives order 76 and sign +1.

All requested and optional 05.4 results are complete. The unrestricted
exclusion of powers of three, the growth conjectures and the later
spacing arguments remain separate.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Endpoint | `WittCarryAtlas.Ternary.boundary_divisibility` | 8d = 9W implies 16 divides W and 18 divides d | `boundary_pair`, `d_eq_natTrailingDegree` | Proved for Witt words |
| Residue | `WittCarryAtlas.Ternary.Boundary` | Coefficient at m/8 with lower vanishing and nonintegral convention | `Polynomial.coeff` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.change` | Transfer at all degrees through m/8 | `Boundary` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.zero` | Zero polynomial at any cutoff | `Boundary` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.add` | Sum of two residues at the same bound | `Boundary` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.scale` | Scale by a field constant | `Boundary` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.at_order` | Read a coefficient at an integral lower bound | `le_order_iff` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.pow` | Positive powers multiply the bound and power the residue | `order_pow_ge`, `coeff_mul_of_order_ge` | Proved for field polynomials |
| Residue | `WittCarryAtlas.Ternary.Boundary.exact_iff` | For A, 8d = m iff residue nonzero | `hasOrder_iff`, `A_ne_zero` | Proved for field polynomials |
| Fold | `WittCarryAtlas.Ternary.blockSign` | Weight coefficient fold retaining empty blocks | `mu` | Proved for ternary lists |
| Fold | `WittCarryAtlas.Ternary.crossSign` | Extra residue from eligible neighbor | `paired`, `blockSign` | Proved for ternary lists |
| Fold | `WittCarryAtlas.Ternary.boundarySign` | Signed endpoint fold, zero by convention outside cancellation | `blockSign`, `crossSign` | Proved for ternary lists |
| Fold | `WittCarryAtlas.Ternary.blockSign_eq` | Weight coefficient after valid blocks | `base_coeff`, `coeff_W_zero` | Proved for Witt words |
| Fold | `WittCarryAtlas.Ternary.crossing_signed` | Endpoint of the crossing summand | `pair_weight`, `blockSign_eq`, `pow_H` | Proved for Witt words |
| Fold | `WittCarryAtlas.Ternary.signed_boundary` | Cancelled weight implies exact residue through 9W/8 | `block_window`, `crossing_signed`, `Boundary.pow` | Proved for Witt words |
| Fold | `WittCarryAtlas.Ternary.blockSign_word` | Weight fold on any actual word | `blocks_spec`, `blockSign_eq` | Proved for Witt words |
| Fold | `WittCarryAtlas.Ternary.boundarySign_zero` | Nonzero weight fold resets boundary fold | `boundarySign` | Proved for Witt words |
| Fold | `WittCarryAtlas.Ternary.boundary_iff` | Equality iff nonzero boundary fold | `signed_boundary`, `Boundary.exact_iff`, `blockSign_word` | Proved for Witt words |
| Digits | `WittCarryAtlas.Ternary.survives` | Empty block or nonzero multiplier | `mu` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.neighborTest` | Pair and sign conditions at first cancellation | `survives`, `paired` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.boundaryDigits` | First cancellation with successful neighbor test | `neighborTest` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.blockSign_ne_iff` | Weight sign nonzero iff all blocks survive | `blockSign`, `survives` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.first_cancel_test` | Valid decomposition at first cancellation, sign survives iff test passes | `boundarySign`, `blockSign_ne_iff` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.opposed` | Isolated cancellation with both neighbors eligible and matching right multiplier | `survives`, `paired` | Proved for ternary lists |
| Digits | `WittCarryAtlas.Ternary.boundary_digits_iff` | Equality iff closed digit test passes | `boundary_iff`, `first_cancel_test` | Proved for Witt words |
| Digits | `WittCarryAtlas.Ternary.narrow_interval` | Strictly between thresholds implies opposed configuration | `block_window`, `boundary_iff`, `d_gap`, `blockSign_eq` | Proved for Witt words |

## Milestone 05.5 results

### 05.5a · Formal labels

[Linear transfer](../exploration/opposed-indices.md#a-linear-description-that-also-proves-nonvanishing).
The first digits are $a,b$. The list of subsequent pairs is newest first.
`middle` restores reading order and $k=1+\text{length}(l)$.
`transferState` returns $(E,V)$ for labels $(u,t)$. Use $(1,0)$ and
$(0,1)$ to read the two polynomials. The transformed label determinant
is $a\det M$. Undoing the last shear bounds the second entries if both
first polynomials vanish. This contradicts the exact determinant degree
even **without** assuming final balance zero. Nothing here presumes the
word interpretation.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Transfer | `WittCarryAtlas.Ternary.endDigit` | Most recent even digit | `List` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.balance` | First digit minus accumulated even digits | `List` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.middle` | Reading-order center from pairs | `List` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.validSteps` | Both entries nonzero in every pair | `List` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.increment` | Coefficient of z in the V update | `Polynomial.C` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transferState` | Two-polynomial state for arbitrary scalar labels | `increment`, `balance`, `endDigit` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.stepMatrix` | One linear update | `Matrix` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer` | Ordered product of step matrices | `stepMatrix` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.middle_spec` | Length, head, units and even-position sum | `middle`, `evenSum_append` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.middle_mu` | Multiplier agrees with balance | `middle_spec` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer_linear` | Nonzero first digit, arbitrary labels and pairs | `transfer`, `transferState` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer_det` | Determinant product recursion | `Matrix.det_mul`, `stepMatrix` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer_det_degree` | Unit digits, exact degree and nonzero determinant | `transfer_det` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer_bounds` | Degree at most pair count and both constants zero | `transferState` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.label_det` | Transformed determinant for both label initializations | `transfer_linear` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.label_nonzero` | Nonempty pair list and all units suffice | `label_det`, `transfer_bounds`, `transfer_det_degree` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.selected` | First nonzero coefficient, U before T | `Polynomial.coeff` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.selected_unique` | Unique index, family and coefficient | `selected` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.selected_exists` | Unit digits and at least one step, index between one and pair count | `label_nonzero`, `transfer_bounds` | Proved for formal labels |
| Transfer | `WittCarryAtlas.Ternary.transfer_four` | Four-digit regressions 1212 and 1222 | `transferState` | Proved for formal labels |

### 05.5b · From labels to Witt coefficients

Use reading order `baseWord l ++ S ++ [0] ++ middle a b digs ++ [0]`. Blocks are stored newest first. Let `P = 2p` be the weight through S, `q = 3^digs.length`, `Y = A(baseWord (S::l))` and `Z = incoming l S`. For a nonempty even unit S with surviving left context and S, and a cancelled unit center, `center_first` computes the first term after subtracting `Z^q`. For a single pair the order is `11p` with sign `-head S`. Otherwise the selected label (r,j,x) gives degree `(10q - (2/r)·3^(digs.length-j))p` and sign x for r=1 or `-x·head S` for r=2.

The ghost comparison keeps the full split responses below relative 3/2 (odd) or 5/4 (even). Reduction precedes Frobenius. The comparison tracks `Y²J` on the same scale as the even error D. Evaluation strips the constant labels before descending to the next scale, so the two strictly ordered possible degrees at each index cannot be affected by later indices. The short case separately retains the term at 7P/2 in the second response. `Van` allows infinite order and `First` asserts an actual nonzero coefficient.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Precision | `WittCarryAtlas.Ternary.Van` | Lower bound including infinite order | `trailingDegree` | Proved |
| Precision | `WittCarryAtlas.Ternary.First` | Lower bound and nonzero coefficient | `Van` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.cut` | Weaken precision | `Van` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.zero` | Zero at every precision | `Van` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.add` | Sum | `order_add_ge` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.sub` | Difference | `order_sub_ge` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.mul` | Product | `order_mul_ge` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.pow` | Power | `order_pow_ge` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.left` | Left multiple | `Van.mul` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.right` | Right multiple | `Van.mul` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.eq` | Agreement below cutoff | `Van` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.of_eq` | Recover precision from agreement | `Van` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.trans` | Compose agreements | `Van.add` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.cube` | Triple precision | `Van.pow` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.frob` | Iterated cubing | `Van.pow` | Proved |
| Precision | `WittCarryAtlas.Ternary.Van.squares` | Square with common lower bound | `Van.mul` | Proved |
| Precision | `WittCarryAtlas.Ternary.First.order` | Exact finite order | `First` | Proved |
| Precision | `WittCarryAtlas.Ternary.First.mul` | Multiply first terms | `First` | Proved |
| Precision | `WittCarryAtlas.Ternary.First.pow` | Power of first term | `First.mul` | Proved |
| Precision | `WittCarryAtlas.Ternary.First.scale` | Nonzero field multiplier | `First` | Proved |
| Precision | `WittCarryAtlas.Ternary.First.congr` | Transport through higher error | `Van.eq` | Proved |
| Precision | `WittCarryAtlas.Ternary.van_A` | Arbitrary word | `run_law` | Proved |
| Precision | `WittCarryAtlas.Ternary.van_zero_append` | Zero append below relative 3/2 | `run_law` | Proved |
| Precision | `WittCarryAtlas.Ternary.cube_const` | Constant polynomial | `ZMod` | Proved |
| Precision | `WittCarryAtlas.Ternary.pow_const` | Iterated cube | `cube_const` | Proved |
| Precision | `WittCarryAtlas.Ternary.unit_sq` | Ternary unit | `ZMod` | Proved |
| Precision | `WittCarryAtlas.Ternary.Through.weaken` | Inclusive weakening | `Through` | Proved |
| Precision | `WittCarryAtlas.Ternary.Through.start` | Zeroth ghost | `Through` | Proved |
| Precision | `WittCarryAtlas.Ternary.Through.unique` | Two reductions of one row | `Through` | Proved |
| Windows | `WittCarryAtlas.Ternary.width` | Quarter units by parity | `Nat` | Proved |
| Windows | `WittCarryAtlas.Ternary.scalarHead` | Signed first scalar term | `H` | Proved |
| Windows | `WittCarryAtlas.Ternary.delta` | Scalar row correction | `scalarD` | Proved |
| Windows | `WittCarryAtlas.Ternary.scalar_head_window` | Unit digit, parity-dependent cutoff | `scalarHead` | Proved |
| Windows | `WittCarryAtlas.Ternary.width_split` | Width at internal split | `width` | Proved |
| Windows | `WittCarryAtlas.Ternary.H_shift` | Positive length advances by two | `H` | Proved |
| Windows | `WittCarryAtlas.Ternary.CubeLink` | Coupled ghost reductions | `Through` | Proved |
| Windows | `WittCarryAtlas.Ternary.link_append` | Extend coupled reductions by a digit | `scalar_head_window` | Proved |
| Windows | `WittCarryAtlas.Ternary.link_start` | Initial coupled reductions at separator | `CubeLink` | Proved |
| Windows | `WittCarryAtlas.Ternary.link_run` | Coupled reductions across a unit run | `link_start`, `link_append`, `width_split` | Proved |
| Windows | `WittCarryAtlas.Ternary.ghost_two` | Second ghost at widened cutoff | `link_run` | Proved |
| Windows | `WittCarryAtlas.Ternary.append_two_window` | Full two-digit response in the window | `ghost_two`, `scalar_head_window` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize` | Polynomial substitution by index | `divX` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_zero` | Empty labels | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_const` | Scalar pair | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_add` | Additivity | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_scale` | Field linearity | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_sub` | Subtraction | `realize_add` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_shift` | Variable shift | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_cube` | Cube with bounded degrees | `realize` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_bound` | Lower bound on realized terms | `Van` | Proved |
| Labels | `WittCarryAtlas.Ternary.realize_first` | Interleaving with unit first coefficients | `selected`, `First.congr` | Proved |
| Step | `WittCarryAtlas.Ternary.ternary_square` | Characteristic three | `Polynomial` | Proved |
| Step | `WittCarryAtlas.Ternary.errE` | Even remainder after incoming and principal terms | `Polynomial` | Proved |
| Step | `WittCarryAtlas.Ternary.errJ` | Odd remainder | `Polynomial` | Proved |
| Step | `WittCarryAtlas.Ternary.mix` | Linear part of the new even error | `Polynomial` | Proved |
| Step | `WittCarryAtlas.Ternary.labelsE` | Even label realization | `transferState`, `realize` | Proved |
| Step | `WittCarryAtlas.Ternary.labelsV` | Scaled odd label realization | `transferState`, `realize` | Proved |
| Step | `WittCarryAtlas.Ternary.labels_step` | Realized two-digit update | `realize_cube`, `realize_shift` | Proved |
| Step | `WittCarryAtlas.Ternary.tracks` | Simultaneous bounds for both errors and discrepancies | `Van`, `errE`, `errJ` | Proved |
| Step | `WittCarryAtlas.Ternary.tracks_step` | Propagation from the two response windows | `tracks`, `mix`, `ternary_square` | Proved |
| Start | `WittCarryAtlas.Ternary.ghost_one_B` | First ghost to actual second coordinate | `Through` | Proved |
| Start | `WittCarryAtlas.Ternary.ghost_two_C` | Second ghost to actual third coordinate | `ghost_two_C_of_van`, `van_A` | Proved |
| Start | `WittCarryAtlas.Ternary.incoming` | Left crossing contribution | `H` | Proved |
| Start | `WittCarryAtlas.Ternary.left_sizes` | Positive even length | `H` | Proved |
| Start | `WittCarryAtlas.Ternary.head_unit_of_pos` | Head of nonempty unit list | `List` | Proved |
| Start | `WittCarryAtlas.Ternary.field_frob` | Ternary field | `ZMod` | Proved |
| Start | `WittCarryAtlas.Ternary.even_power_first` | Even power of a first term | `unit_sq`, `First.pow` | Proved |
| Start | `WittCarryAtlas.Ternary.left_terms` | Leading B and incoming under survival | `incoming`, `ghost_one_B` | Proved |
| Start | `WittCarryAtlas.Ternary.first_pair_window` | Retain second scalar correction | `Through` | Proved |
| Start | `WittCarryAtlas.Ternary.first_pair_error` | Initial errors and short correction | `left_terms`, `first_pair_window`, `ghost_two_C` | Proved |
| Orders | `WittCarryAtlas.Ternary.middle_drop` | Odd prefix of center | `middle` | Proved |
| Orders | `WittCarryAtlas.Ternary.middle_weight` | Even center appended at boundary | `H_even`, `W_run` | Proved |
| Orders | `WittCarryAtlas.Ternary.middle_tracks` | Genuine word induction | `first_pair_error`, `tracks_step`, `labels_step`, `append_two_window` | Proved |
| Orders | `WittCarryAtlas.Ternary.survivor` | Short convention or selected pair | `selected` | Proved |
| Orders | `WittCarryAtlas.Ternary.correctionSize` | Correction degree in half weights | `Nat` | Proved |
| Orders | `WittCarryAtlas.Ternary.survivor_exists` | Units suffice | `selected_exists` | Proved |
| Orders | `WittCarryAtlas.Ternary.survivor_size` | Strict lower and upper bounds | `survivor` | Proved |
| Orders | `WittCarryAtlas.Ternary.center_first` | Cancelled center with surviving left side | `middle_tracks`, `realize_first`, `first_pair_error`, `van_zero_append` | Proved |

### 05.5c · The opposed triple in arbitrary surviving contexts

The original 05.4 window statements remain available. The common even-split proof now also takes an input order bound m with `3m ≤ 4W`. Its two cutoffs are `4N < 5WH` and `6N < (4W+3m)H`. After cancellation and for input weight at least four, rounding m up from `9W/8` gives the strict `59/48` window. The late crossing cutoff is `81/64`. The incoming powers agree **through** the degree `19W/16` of the short result.

`opposed_ratio` uses a valid block decomposition closed by a final zero. The left side through S survives, S and R are positive even, the intervening center is balanced, `mu R = a` equals the center’s first digit, and all subsequent blocks survive. For the survivor (r,j,x) of 05.5b and `q=3^digs.length`, there is a positive even k with `W=32qk` and `d=(27q+correctionSize)k`. The low coefficient through R is a for a short center, `-a·head(S)·x` for r=1, or `a·x` for r=2. Each later nonempty run replaces this by its multiplier. Empty runs preserve it. The closing zero can be removed.

`opposed_cases` classifies each witness separately, avoiding any uniqueness assumption. Short centers give `16d=19W`. Longer centers give `32·3^j d=(37·3^j−2/r)W` with `r∈{1,2}` and `1≤j≤digs.length`, strictly inside the interval. `narrow_iff` and `narrow_no_power` apply to **all** ternary words, including empty and all-zero words. Natural-number equations use the finite trailing degree identified with d in 04f.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| RunWindows | `WittCarryAtlas.Ternary.ghost_even_window_gain` | Even totals with an additional input order bound | `ghost_odd_window`, `square_gain` | Proved |
| RunBlocks | `WittCarryAtlas.Ternary.ghost_crossing_wide` | Incoming row below relative 3/2 | `ghost_after_zero`, `ghost_odd_window`, `ghost_shift_gap` | Proved |
| Right | `WittCarryAtlas.Ternary.cancelled_bound` | Cancelled valid blocks, rounded lower bound | `blockSign_eq`, `d_gap` | Proved |
| Right | `WittCarryAtlas.Ternary.raised_window` | Cancelled valid prefix of weight ≥4, nonempty unit block | `ghost_even_window_gain`, `ghost_crossing_wide` | Proved |
| Right | `WittCarryAtlas.Ternary.raised_crossing` | Tail already cancelled | `cancelled_bound`, `pair_weight` | Proved |
| Right | `WittCarryAtlas.Ternary.incoming_match` | Left unit block positive even with nonzero multiplier | `block_window`, `crossing_below`, `Van.squares`, `Van.frob` | Proved |
| Triple | `WittCarryAtlas.Ternary.fourth_first` | Later correction to a unit first term | `First.congr` | Proved |
| Triple | `WittCarryAtlas.Ternary.middle_even` | Every encoded center | `middle_spec` | Proved |
| Triple | `WittCarryAtlas.Ternary.middle_cancel` | Zero balance kills block sign | `middle_mu` | Proved |
| Triple | `WittCarryAtlas.Ternary.triple_first` | Opposed center with surviving left and matching right | `raised_window`, `incoming_match`, `fourth_first`, `center_first` | Proved |
| Context | `WittCarryAtlas.Ternary.latest` | Last nonempty multiplier or inherited sign | `mu` | Proved |
| Context | `WittCarryAtlas.Ternary.signedRatio` | Common positive even scale and signed order | `First` | Proved |
| Context | `WittCarryAtlas.Ternary.First.unclose` | Remove closing zero below relative 3/2 | `A_trailing_zero` | Proved |
| Context | `WittCarryAtlas.Ternary.signedRatio.unclose` | Remove zero through relative 19/16 | `First.unclose` | Proved |
| Context | `WittCarryAtlas.Ternary.signedRatio.extend` | Surviving context after two cancelled prefixes | `raised_window`, `raised_crossing`, `even_power_first` | Proved |
| Context | `WittCarryAtlas.Ternary.opposed_ratio` | Actual word with closed decomposition and survivor | `triple_first`, `signedRatio.extend`, `signedRatio.unclose`, `four_dvd_H` | Proved |
| Ratio | `WittCarryAtlas.Ternary.narrow` | Strict open interval | `W`, `d` | Proved |
| Ratio | `WittCarryAtlas.Ternary.familyRatio` | Denominator-free equation | `natTrailingDegree` | Proved |
| Ratio | `WittCarryAtlas.Ternary.longOpposed` | Witness with center length ≥4 | `paired`, `survives` | Proved |
| Ratio | `WittCarryAtlas.Ternary.narrow_nat` | Finite order conversion | `d_eq_natTrailingDegree` | Proved |
| Ratio | `WittCarryAtlas.Ternary.First.index` | Natural order of a signed first term | `d_eq_natTrailingDegree` | Proved |
| Ratio | `WittCarryAtlas.Ternary.signedRatio.even` | Parity of the order | `First.index` | Proved |
| Ratio | `WittCarryAtlas.Ternary.short_ratio` | Single pair, outside interval | `signedRatio` | Proved |
| Ratio | `WittCarryAtlas.Ternary.long_ratio` | Nonempty pair tail, selected index, strict interval | `survivor_size`, `signedRatio` | Proved |
| Ratio | `WittCarryAtlas.Ternary.middle_of_even` | Encode any positive even center | `middle` | Proved |
| Ratio | `WittCarryAtlas.Ternary.opposed_cases` | Every opposed decomposition | `middle_of_even`, `survivor_exists`, `opposed_ratio`, `short_ratio`, `long_ratio` | Proved |
| Ratio | `WittCarryAtlas.Ternary.narrow_classification` | Necessary long witness, parity and ratio | `narrow_interval`, `opposed_cases` | Proved |
| Ratio | `WittCarryAtlas.Ternary.narrow_iff` | All ternary words | `narrow_classification`, `opposed_cases` | Proved |
| Ratio | `WittCarryAtlas.Ternary.narrow_no_power` | All natural exponents including zero | `narrow_classification` | Proved |
| Ratio | `WittCarryAtlas.Ternary.flanked` | Unit balanced center between 12 and 21 | `opposed_ratio` | Proved |
| Ratio | `WittCarryAtlas.Ternary.order_12011021` | First term at 76 with coefficient +1 | `flanked` | Proved |

### 05.5d · Construction of every index

`near j P Q` retains a polynomial matrix witness to `P−Q = X^j R`. This implements congruence entrywise without choosing representatives in a quotient ring. Starting at (balance, last digit) = (0,1), returning blocks are closed under multiplication in the stored pair order. At precision n the forward power `P^(3^n−1)` supplies the required inverse whenever P agrees with the identity modulo X. This uniform choice favors a short proof over short words. The computational checker uses fewer repetitions.

The seeds in reading order are `111111`, `111121` and `1111111211`. Lean checks each full transfer with an explicit polynomial remainder. Balanced splits of j and the three matrix brackets give `returning_all`. The readout from H or K, with initial digits `11`, selects the desired family with label coefficient +1. `all_ratios` then uses `flanked` and `long_ratio` on genuine words with outer runs `12` and `21`. Its witnesses have low coefficient −1 for r=1 and +1 for r=2. Together with `narrow_classification` this proves both inclusions for the set of ratios. Minimal lengths and the general exclusion of powers outside this interval remain separate.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Loops | `WittCarryAtlas.Ternary.returning` | Transfer of a unit list returning to (0,1) | `balance`, `endDigit`, `transfer` | Proved |
| Loops | `WittCarryAtlas.Ternary.returning.mul` | Concatenation in stored order | `returning` | Proved |
| Loops | `WittCarryAtlas.Ternary.returning.pow` | Forward repetition including zero copies | `returning.mul` | Proved |
| Loops | `WittCarryAtlas.Ternary.near` | Polynomial matrix congruence with remainder | `Matrix` | Proved |
| Loops | `WittCarryAtlas.Ternary.returning.inverse` | Identity modulo X, arbitrary requested precision | `returning.pow`, `add_pow_char_pow_of_commute` | Proved |
| Loops | `WittCarryAtlas.Ternary.realizes` | A prescribed first matrix term | `returning`, `near` | Proved |
| Loops | `WittCarryAtlas.Ternary.returning_bracket` | Two positive indices add under the commutator | `returning.inverse`, `returning.mul` | Proved |
| Bases | `WittCarryAtlas.Ternary.loopH` | Diagonal seed coefficient | `Matrix` | Proved |
| Bases | `WittCarryAtlas.Ternary.loopK` | Skew seed coefficient | `Matrix` | Proved |
| Bases | `WittCarryAtlas.Ternary.loopJ` | Symmetric seed coefficient | `Matrix` | Proved |
| Bases | `WittCarryAtlas.Ternary.returning_all` | Three returning matrices for each positive index | `stepMatrix`, `returning_bracket` | Proved |
| Indices | `WittCarryAtlas.Ternary.returning_readout` | Balanced center starting with 11, through the specified index | `transfer_linear`, `coeff_X_pow_mul'` | Proved |
| Indices | `WittCarryAtlas.Ternary.all_survivors` | Both families, every positive index, label +1 | `returning_all`, `returning_readout`, `selected_unique`, `selected_exists` | Proved |
| Indices | `WittCarryAtlas.Ternary.all_ratios` | Every index and family on actual words, including sign | `all_survivors`, `flanked`, `long_ratio` | Proved |

### Strict power gap

A first order equal to a positive power of three forces `7W < 6d`. Parity rules out the weight and lower boundary. The open interval is excluded by 05.5. Equality at the upper boundary would force seven to divide a power of three. No global power exclusion follows.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| 06.1 handoff | `WittCarryAtlas.Ternary.power_strict_gap` | Every ternary word with d = 3^k and k ≥ 1 | `weight_count`, `run_law`, `d_gap`, `boundary_divisibility`, `narrow_no_power` | Proved for Witt words |

## Milestone 06.1 results

### 06.1a · The exact scalar discrepancy

For both unit signs the polynomial `triplingDelta j b` is $D_{j+2}(b,X)-D_j(b,X^3)$. Its first coefficient outside $3\mathbb Z_{(3)}$ occurs at $(9,21,27)\cdot9^m$ for $j=3m,3m+1,3m+2$ respectively. The representatives are $-1/3,-1,-1$. All are scalar comparisons, before the subtraction in the word update. `tripling_zero_digit` treats the distinct zero-digit monomials.

A shorter proof of the [proposed table](../exploration/tripling.md) isolates the factors at B and 2B for $3^j=DB$, B a power of three and $3\mid D$. For $k\le3B$ the remaining product has a common first-order expansion with error divisible locally by $9D^2$. At $k=2B$, reflection $i\mapsto2B-i$ makes the ordinary linear sum negligible. This covers the skipped $18q$ in the middle class with $B=3q$. At $j=0,1$ the multiples of three are checked directly using `Nat.choose_eq_fast_choose` and kernel evaluation. No finite check substitutes for induction. The strict parity bounds and inclusive spacing bound follow from the exact endpoints.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TriplingProduct | `WittCarryAtlas.Ternary.productDelta` | Second divided difference before division by k | `scalarProduct` | Proved for scalar products |
| TriplingProduct | `WittCarryAtlas.Ternary.productDelta_bound` | Power B, k ≤ 3B, D divisible by three | `split_product`, `reflect_sum`, `product_jet` | Proved for scalar products |
| TriplingStrip | `WittCarryAtlas.Ternary.triplingDelta` | Upper difference minus expanded lower difference | `scalarD`, `Polynomial.expand` | Proved for scalars |
| TriplingStrip | `WittCarryAtlas.Ternary.tripling_multiple` | Positive k ≤ 3^j, either sign | `scalarD_coeff_product`, `prod_precision` | Proved for scalars |
| TriplingStrip | `WittCarryAtlas.Ternary.tripling_off` | Off multiples of three through 9·3^j | `scalarD_ordinary` | Proved for scalars |
| TriplingEndpoints | `WittCarryAtlas.Ternary.productDelta_power` | D² = cB through k = 3B | `productDelta_bound`, `pow_div_negligible` | Proved for scalar products |
| TriplingEndpoints | `WittCarryAtlas.Ternary.productDelta_middle` | B = 3D² through k = 7D² | `productDelta_bound`, `pow_div_negligible` | Proved for scalar products |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_zero` | j = 3m, representative −1/3 | `tripling_multiple`, `tripling_off`, `productDelta_power`, `scalarD_coeff_choose` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_one` | j = 3m+1, representative −1 | `tripling_multiple`, `tripling_off`, `productDelta_middle`, `scalarD_coeff_choose` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_two` | j = 3m+2, representative −1 | `tripling_multiple`, `tripling_off`, `productDelta_power` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.triplingLimit` | First failure by three-step recursion | `Nat` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_limits` | Three closed forms | `triplingLimit` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_sharp` | Agreement to the signed monomial and non-negligible endpoint | `tripling_zero`, `tripling_one`, `tripling_two`, `negligible_int` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_spacing_bound` | j ≥ 3, strict bound on first failure | `triplingLimit` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_parity_bound` | Both parity ranges, including k = 0 | `triplingLimit` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.scalar_tripling` | Every smaller cutoff, both signs | `tripling_sharp` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.scalar_spacing` | Inclusive spacing cutoff | `scalar_tripling`, `tripling_spacing_bound` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.scalar_initial_two` | Through degree 12 | `scalar_tripling` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.scalar_parity` | Strict even and odd divisibility windows | `scalar_tripling`, `tripling_parity_bound` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_zero_digit` | Zero digit through first failure, exact rational coefficient | `scalarD_zero_digit` | Proved for scalars |
| ScalarTripling | `WittCarryAtlas.Ternary.tripling_zero_digit_sharp` | Non-negligible zero-digit endpoint | `tripling_zero_digit`, `negligible_int` | Proved for scalars |

### 06.1b · Normalized carry rows

`depth w` is the natural first order, finite and positive by 04f. `row_zero_iff` identifies row zero with A for signed tests at any degree. `row_one_iff` identifies row one with B strictly below $3d$. `lift_tripling` transports the full scalar agreement for any input of order at least m through every $N<L_jm$, using a zero-preserving integral lift. The change from cubing to tripling the variable takes place inside a divided difference by lift stability. All comparisons remain additive over rationals.

For parity index k, `marks f s h a` tests the coefficient at $h3^k$ with lower vanishing for every $k\ge s$. `aligned` requires one common nonzero residue. `above f s t` means strict order above $t/3$ after normalization by $3^k$. It also covers infinite order. `windows w s r u` compares adjacent even rows from index s and odd rows from index one, through actual degrees $r4^{k-1}$ and $u4^{k-1}$ respectively. `wideOdd` includes index zero. The update API handles subtraction at ties as well as strict dominance. The initial strict bounds are $4/3$ for positive evens and $8/3$ for all odds.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| OpposedStart | `WittCarryAtlas.Ternary.ghost_one_B_of_van` | Any input order bound m, below 3m | `normalized_shift`, `scaled_pow_congr` | Proved for Witt words |
| RowAgreement | `WittCarryAtlas.Ternary.depth` | Finite first order | `natTrailingDegree` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.depth_pos` | All words | `d_bounds` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.depth_first` | Signed first term | `A_ne_zero`, `d_eq_natTrailingDegree` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.ghost_B_below` | Actual order cutoff | `ghost_one_B_of_van` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.AtWeight.via` | Transfer signed test through field representative | `atWeight_rational`, `negligible_int` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.row_zero_iff` | Unrestricted signed coefficient test | `AtWeight.via`, `Through.start` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.row_one_iff` | Signed test below 3d | `AtWeight.via`, `ghost_B_below` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.cutoff` | First scalar discrepancy by digit | `triplingLimit` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.cutoff_pos` | All indices and digits | `cutoff` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.scalar_cut` | Below cutoff including zero digit | `scalar_tripling`, `tripling_zero_digit` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.expand_cube` | Tripling exponents in the ternary field | `map_frobenius_expand` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.lift_tripling` | Any field input with lower order bound and zero-preserving lift | `AgreeThrough.comp_zeroLift`, `carryF_congr`, `expand_cube` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.rowAgree` | Same parity comparison through actual degree | `wordGhost`, `AgreeThrough` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.rowAgree.mono` | Weaken cutoff | `AgreeThrough.mono` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.expand_agree` | Tripling the variable preserves agreement | `coeff_expand` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.rowAgree.shift` | Transfer to appended digit at permitted cutoff | `lift_tripling`, `wordGhost_append`, `expand_agree` | Proved |
| RowAgreement | `WittCarryAtlas.Ternary.rowAgree.initial` | Initial comparison in both scalar windows | `scalar_cut`, `wordGhost_empty` | Proved |
| RowWindows | `WittCarryAtlas.Ternary.evenRows` | Parity zero | `wordGhost` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.oddRows` | Parity one | `wordGhost` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.windows` | Two inclusive comparisons with separate starts | `rowAgree` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.windows.shift` | Bounded changes of both cutoff parameters | `rowAgree.shift`, `tripling_spacing_bound` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.windows.initial` | Empty word, starts at one | `rowAgree.initial` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.wideOdd` | All odd comparisons including index zero | `rowAgree` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.windows.to_wideOdd` | Shift at zero when 4h < 3d | `rowAgree.shift` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.AtWeight.expand_three` | Signed test with tripled degree | `coeff_expand` | Proved for Witt rows |
| RowWindows | `WittCarryAtlas.Ternary.wideOdd.unit` | Propagate a row-zero test through 4h after a unit | `AtWeight.expand_three`, `rowAgree.shift`, `tripling_parity_bound` | Proved for Witt rows |
| RowFamilies | `WittCarryAtlas.Ternary.marks` | Signed family at normalized integer h | `AtWeight` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned` | Unit signed family | `marks` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above` | Strict normalized bound in thirds | `AtWeight` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.nextRow` | Index shift by one | `Nat` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.marks.low` | Strictly smaller cuts | `AtWeight.lower` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned.low` | Weaken alignment | `marks.low` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.marks.cancel` | Zero residue gives strict rise | `AtWeight.lower` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.marks.dichotomy` | Alignment or strict rise | `marks.cancel` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.atMark` | Vanishing test | `above` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.cut` | Weaken normalized threshold | `above` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.tail` | Restrict to positive indices | `above` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned.tail` | Restrict alignment | `aligned` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned.next` | Triple normalized leading degree | `aligned` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.next` | Triple strict bound | `above` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned.depth_eq` | Read exact first order | `row_zero_iff` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.depth_lt` | Read strict first-order bound | `depth_first`, `row_zero_iff` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.aligned.B_first` | Transfer below 3d | `row_one_iff` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.above.B_zero` | Vanishing below 3d in range | `row_one_iff` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update` | Additive subtraction of two families | `AgreeThrough` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.test` | Signed subtraction | `AtWeight.sub` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.left` | Left dominates | `update.test` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.right` | Right dominates | `update.test` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.tie` | Equal leading degrees | `marks.dichotomy` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.high` | Common strict lower bound | `AtWeight.sub` | Proved |
| RowFamilies | `WittCarryAtlas.Ternary.update.lower` | Two aligned terms above cutoff | `update.high` | Proved |
| RowUpdates | `WittCarryAtlas.Ternary.evenCost` | Even scalar term before subtraction | `delta` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.oddCost` | Odd scalar term before subtraction | `delta` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.even_update` | Every digit | `wordGhost_append` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.odd_update` | Every digit with shifted even index | `wordGhost_append` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.unit_even_cost` | Unit, signed term at 2d | `scalar_unit_at`, `AtWeight.comp` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.unit_odd_cost` | Unit, signed term at 4d | `scalar_unit_at`, `AtWeight.comp` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.zero_cost_low` | Below the exact monomial threshold | `scalarD_zero_digit`, `AgreeThrough.comp_zeroLift` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.zero_even_cost` | Positive even indices below 3d | `zero_cost_low` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.zero_odd_cost` | All odd indices below 3d | `zero_cost_low` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.zero_depth_eq` | Row one vanishes through d | `row_zero_iff`, `scalar_zero_at` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.zero_depth_gt` | Both terms above threshold | `row_zero_iff`, `zero_cost_low` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.initial_even` | Strictly above 4/3 for positive indices | `wordGhost_empty`, `scalar_unit_at` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.initial_odd` | Strictly above 8/3 | `wordGhost_empty`, `scalar_unit_at` | Proved for Witt rows |
| RowUpdates | `WittCarryAtlas.Ternary.initial_depth` | Empty word | `d_all_zero` | Proved for Witt rows |

### 06.1c · Unconditional spacing invariants

The [spacing manuscript](../ternary/cancellation/cancellation.md#four-cases-that-cover-all-words) is implemented with separate transitions for every state. Write x for `depth w` and y for `secondDepth w`. The tests of the first odd row at $3x/2$ and $2x$ use B via `row_one_iff`. No equality of its order with e is needed above that range. In the table, X and Y are normalized even and odd families. A value denotes alignment with one common unit residue. A strict inequality holds at every indicated index, including for zero rows. The window tuple is `(s,r,u)` with the convention of 06.1b.

| State | X | Y | Windows |
|---|---|---|---|
| R | x if $3x\le 2y$, otherwise $>2y/3$ | y if $y\le2x$, otherwise $>2x$ | $(2,3\min(3x,2y),12\min(y,2x))$ |
| C | $>4x/3$ for positive indices | $>8x/3$ | $(1,12x,24x)$ |
| E | h for positive indices | $>2h$ | $(1,12h,24h)$ |
| O | $>2h$ for positive indices, $x>h$ | $3h$ | $(2,18h,48h)$ |

E and O have positive integer h. In O at $2x=3h$ the additional odd comparison is inclusive through normalized degree $4h$ **from index zero**. After either unit, odd alignment is at $6h$. Even alignment holds at the new first order if it is at most $4h$. Above that threshold the conclusion is only strict vanishing through $4h$ across the family. The proof uses the actual row-zero order without any upper bound.

The additional `stateE.zero_windows` comparison on entry to O starts at even index one with parameters $(1,24h,48h)$. This yields the inclusive normalized even cutoff $8h/3$ there, without requiring the special equality. It follows from `windows.shift` at digit zero.

`carry_cases` covers every word and `carry_prefix` every prefix. `after_unit` gives R. `after_zero` gives C, E or O. The alternatives need not be disjoint. No hypothesis concerning exceptional zeros, end-digit histories, growth estimates or finite graphs enters this induction. The run transition table and spacing consequences belong to 06.2, zero-gap laws to 06.3 and the stronger pre-exception invariants to 07.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| CarryStates | `WittCarryAtlas.Ternary.stateR` | Three ranges including both equalities | `aligned`, `above`, `windows` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateC` | Strict initial bounds | `above`, `windows` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateE` | Positive even alignment with unrestricted first order | `aligned`, `above`, `windows` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateO` | High positive evens and special odd comparison | `aligned`, `above`, `windows`, `wideOdd` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.carryState` | Union of the four cases | `stateR`, `stateC`, `stateE`, `stateO` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateC.initial` | Empty word | `initial_depth`, `initial_even`, `initial_odd`, `windows.initial` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateR.low` | First odd order below 3x/2 | `stateR` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateR.mid` | Closed range from 3x/2 to 2x | `stateR`, `aligned.depth_eq` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateR.high` | Above 2x | `stateR`, `aligned.depth_eq` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.even_aligned` | Even correction, both unit digits | `unit_even_cost` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.odd_aligned` | Odd correction, both unit digits | `unit_odd_cost` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.cost_dominates` | Both corrections earlier than shifted families | `even_update`, `odd_update`, `stateR.mid` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateC.unit` | Unit from C | `cost_dominates`, `windows.shift` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateR.unit` | Unit from R, including cancellation | `update.tie`, `update.left`, `update.right`, `windows.shift` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateE.unit` | Unit from E with no restriction on x versus h | `update.tie`, `update.high`, `windows.shift` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateO.special` | Unit at 2x = 3h with possible high first order | `wideOdd.unit`, `row_zero_iff`, `update.tie` | Proved for Witt rows |
| CarryStates | `WittCarryAtlas.Ternary.stateO.unit` | Unit from O in all three comparisons | `stateO.special`, `cost_dominates`, `windows.shift` | Proved for Witt rows |
| CarryZeros | `WittCarryAtlas.Ternary.secondDepth` | Finite second order | `natTrailingDegree` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.aligned.second_eq` | First odd alignment below 3d reads e | `aligned.B_first`, `e_eq_natTrailingDegree` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.above.second_gt` | High odd family gives strict e > 2d | `above.B_zero`, `B_ne_zero` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateC.zero` | Zero preserves depth and C | `zero_depth_eq`, `windows.shift` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateR.zero` | Below 3d/2 gives E at e, otherwise C at unchanged depth | `aligned.second_eq`, `above.second_gt`, `zero_even_cost`, `zero_odd_cost` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateE.zero` | C if x ≤ h, otherwise O including the special comparison | `zero_depth_gt`, `zero_depth_eq`, `windows.to_wideOdd` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateO.zero` | C if x ≤ 2h, otherwise E at 3h | `zero_even_cost`, `zero_odd_cost`, `windows.shift` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.carryState.unit` | Both unit signs from the disjunction | `stateR.unit`, `stateC.unit`, `stateE.unit`, `stateO.unit` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.carryState.zero` | Zero from the disjunction | `stateR.zero`, `stateC.zero`, `stateE.zero`, `stateO.zero` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.carry_cases` | Every ternary word | `stateC.initial`, `carryState.unit`, `carryState.zero` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.after_unit` | Every prefix and either unit | `carry_cases`, `carryState.unit` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.after_zero` | Every prefix, no exceptional-zero restriction | `carry_cases`, `carryState.zero` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.carry_prefix` | Every natural prefix length | `carry_cases` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateR.invariants` | Full R comparisons with genuine d,e and normalized windows | `aligned.second_eq`, `above.second_gt`, `above.depth_lt` | Proved for Witt words |
| CarryZeros | `WittCarryAtlas.Ternary.stateE.zero_windows` | Entry to O from E when h < d | `windows.shift` | Proved for Witt words |

## Milestone 06.2 results

### 06.2a · Signed unit transitions

Here d and e denote the finite positive natural orders `depth` and `secondDepth`. A unit is a nonzero ternary digit. For every word, cancellation means a unit with d′ > 2d. This happens exactly at e = 2d for the digit B[2d]. In R the five rows split at 2e = 3d and e = 2d. Below the lower threshold the child has d′ = e and e′ > 2d′. Throughout 3d ≤ 2e the stronger signed reset gives e′ = 3d and B′[3d] = A[d]. It follows from row one before subtraction and the strict cost 4d of the correction. After any unit, `after_unit` supplies R.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| RunTransitions | `WittCarryAtlas.Ternary.tied` | e = 2d | `depth`, `secondDepth` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.trigger` | B[2d], used as a digit at ties | `B`, `depth` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.lowSign` | A[d] | `A`, `depth` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.cancelsAt` | Unit and d′ > 2d | `depth` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.tied.trigger_ne` | At a tie B[2d] is nonzero | `B_ne_zero` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.depth_off_tie` | Unit off tie gives min(e,2d) | `d_append_sign_of_ne` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.cancelsAt_iff` | Tie and digit equals trigger, both directions | `depth_off_tie`, `d_append_sign_gt_iff` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.depth_decline` | Other unit gives 2d with sign minus trigger | `d_append_other_sign`, `HasOrder.coeff_sq` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.depth_high` | Above double gives 2d with sign minus digit | `first_of_square_lt` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.unit_depth_ge` | All units give at least min(e,2d) | `depth_off_tie`, `depth_decline`, `cancelsAt_iff` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.depth_below` | e < 2d gives d′ = e | `depth_off_tie` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.reset` | 3d ≤ 2e gives signed second order 3d | `stateR.invariants`, `unit_depth_ge`, `unit_odd_cost`, `row_one_iff` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.below_three_halves` | Low goes above double | `stateR.invariants`, `depth_below`, `odd_update` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.three_halves` | Boundary goes to tie with old A sign | `stateR.reset`, `depth_below` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.middle` | Open middle interval stays inside | `stateR.reset`, `depth_below` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.at_tie` | Cancel goes low, decline to lower boundary | `stateR.reset`, `cancelsAt_iff`, `depth_decline` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.above_double` | High goes to lower boundary with sign minus digit | `stateR.reset`, `depth_high` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.unitTable` | Six implications including common reset | `tied`, `trigger`, `lowSign` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.stateR.table` | Complete signed table in R | `stateR.reset`, `stateR.below_three_halves`, `stateR.three_halves`, `stateR.middle`, `stateR.at_tie`, `stateR.above_double` | Proved |
| RunTransitions | `WittCarryAtlas.Ternary.run_table` | Table after any unit | `after_unit`, `stateR.table` | Proved |

### 06.2b · Arbitrary ties

No final-digit restriction is needed for separation. At any tie both unit children have a common second order k ≤ 4d. C excludes a tie, E forces h < d and k = 3h, O forces 2d = 3h and k = 4d, and R gives k = 3d. These are implications within the state predicates, without a claim of reachability for the exceptional cases. On cancellation 4d < 2d′, excluding another cancellation immediately. The exact reset to 3d over the next two units is proved under R and 2d ≤ e, hence in particular for ties ending in a unit.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| NoConsecutive | `WittCarryAtlas.Ternary.stateC.not_tied` | C excludes a tie | `above.second_gt` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.stateE.tied_second` | Tie in E gives h < d and e′ = 3h | `above.second_gt`, `odd_update`, `aligned.second_eq` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.stateO.tied_second` | Tie in O gives 2d = 3h and e′ = 4d | `aligned.second_eq`, `stateO.special` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.tied.unit_second` | Both units at every tie share e′ ≤ 4d | `carry_cases`, `stateR.at_tie`, `stateC.not_tied`, `stateE.tied_second`, `stateO.tied_second` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.cancellation_bound` | Cancellation gives e′ ≤ 4d < 2d′ | `tied.unit_second`, `cancelsAt_iff` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.no_consecutive` | Any cancellation excludes one at the next digit | `cancellation_bound`, `cancelsAt_iff` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.stateR.two_depth` | In R with 2d ≤ e any two units give e′ = d″ = 3d and e′ < 2d′ | `stateR.reset`, `unit_depth_ge`, `depth_below` | Proved |
| NoConsecutive | `WittCarryAtlas.Ternary.run_tie_reset` | Tie ending in a unit gives e′ = d″ = 3d | `after_unit`, `stateR.two_depth` | Proved |

### 06.2c · First returns and repeated cancellations

From a tied R word with trigger t, declining returns after exactly two units at 3d with trigger −t. Cancelling returns after exactly four at 9d with trigger minus the third digit. All positive proper prefix lengths are excluded. The explicit block [t,1,−t,1] can therefore be repeated n times, with exactly n jumps in 4n digits and the original trigger restored. This construction needs no assumption about third terms.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TieReturns | `WittCarryAtlas.Ternary.firstReturn` | Nonempty, tied at end and no earlier positive tie | `tied`, `List.take` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.stateR.decline_return` | Tie in R, decline then any unit, return at 2 | `stateR.at_tie`, `stateR.two_depth`, `stateR.three_halves` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.stateR.high_return` | High in R, return at 2 with minus first digit | `stateR.above_double`, `stateR.two_depth`, `stateR.three_halves` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.stateR.cancel_pair` | Cancellation in R followed by any unit goes high at 3d | `stateR.at_tie`, `stateR.two_depth`, `stateR.below_three_halves` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.stateR.cancel_return` | Cancellation in R, three more units, return at 4 | `stateR.cancel_pair`, `stateR.high_return`, `after_unit` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.cancelCount` | Total order jumps on a continuation | `cancelsAt` | Proved |
| TieReturns | `WittCarryAtlas.Ternary.stateR.repeat_cancel` | From a tied R word, n blocks give n jumps and order 9^n d | `stateR.cancel_return`, `cancelCount`, `cancelsAt_iff` | Proved |

### 06.2d · Unit pairs and exact populations

`unitWords n` is exactly the set of lists of length n over {1,−1}. Disjoint last digits and injective append give $2^n$ distinct lists even when endpoints have identical orders. From R with $e\ge 2d$, every pair multiplies depth by three and returns to this region. Its endpoint is tied iff the first unit did **not** cancel. Thus all $4^s$ endpoints at length $2s$ have depth $3^s d$. Any prime divisor other than three persists.

Let $T_s$ count ties at length $2s$ and $L_n$ count length-n continuations cancelling on the last digit. Then $L_{2s+2}=0$ and $L_{2s+1}=T_s$. The latter identity needs no state hypothesis. Each tied endpoint contributes two tied pairs, each strictly higher endpoint four, giving
$$
 T_{s+1}+2T_s=4^{s+1},\qquad 3T_s=2\cdot4^s+(-2)^s(3T_0-2).
$$
The correction factor is 1 for a tied start and −2 for a strictly higher start. For a tied R start, Lean proves both
$$
 \frac{L_{2s+1}}{2\cdot4^s}=\frac13+\frac16\left(-\frac12\right)^s
$$
and convergence for every positive rational tolerance. The sample counts for $s=0,\ldots,5$ are 1, 2, 12, 40, 176 and 672. This is a last-digit frequency on odd-length **unit** extensions only. No zero-gap, pre-exception or third-discrepancy claim enters the proof.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| RunPairs | `WittCarryAtlas.Ternary.unitWords` | Binary strings of length n represented by signed lists | `Finset.image` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.mem_unitWords_succ` | Unique last position built by appending a unit | `unitWords`, `unit_sq` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.mem_unitWords` | Exact length with no zero iff membership | `mem_unitWords_succ` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.sum_unitWords` | Sum over the two disjoint last digits | `Finset.sum_union`, `Finset.sum_image`, `List.append_cancel_right` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.card_unitWords` | 2^n strings | `sum_unitWords` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.stateR.pair` | R with 2d ≤ e, depth triples and tie iff first unit did not cancel | `stateR.two_depth`, `stateR.cancel_pair`, `stateR.decline_return`, `stateR.high_return` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.stateR.even_units` | Every 2s units from this region preserve R and 2d ≤ e, depth scales by 3^s | `stateR.pair`, `after_unit`, `mem_unitWords` | Proved |
| RunPairs | `WittCarryAtlas.Ternary.stateR.not_power_after_pairs` | Prime factor other than three rules out a power after any even unit extension in this region | `stateR.even_units`, `Nat.Prime.dvd_of_dvd_pow` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.tieBit` | Endpoint tie indicator | `tied` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.jumpBit` | Actual unit order jump indicator | `cancelsAt` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.tieCount` | Tied strings at length 2s | `tieBit`, `unitWords` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.lastCount` | Strings cancelling at last digit of length n | `jumpBit`, `unitWords` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.jump_sum` | Sum of both jump indicators equals tie indicator at any word | `cancelsAt_iff`, `tied.trigger_ne` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.lastCount_succ` | One cancelling choice per tied predecessor | `sum_unitWords`, `jump_sum` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.lastCount_odd` | Odd last count equals even tie count for all starts | `lastCount_succ` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.lastCount_even` | R with 2d ≤ e, no last cancellation at positive even length | `stateR.even_units`, `stateR.two_depth`, `sum_unitWords` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.four_choices` | Two tied pairs at a tie, four above it in R | `stateR.pair`, `jump_sum` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.tieCount_zero` | Initial tie indicator | `unitWords`, `tieCount` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.tie_recurrence` | R with 2d ≤ e, T(s+1) + 2T(s) = 4^(s+1) | `stateR.four_choices`, `stateR.even_units`, `sum_unitWords`, `card_unitWords` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.population` | Integer closed form with arbitrary initial indicator in the same region | `stateR.tie_recurrence`, `tieCount_zero` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.tie_closed` | Tied R start gives correction (−2)^s | `stateR.population` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.high_closed` | Strictly higher R start gives correction (−2)^(s+1) | `stateR.population` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.odd_fraction` | Exact rational fraction for odd lengths from a tied R start | `stateR.tie_closed`, `lastCount_odd`, `card_unitWords` | Proved |
| TieCounts | `WittCarryAtlas.Ternary.stateR.odd_limit` | Convergence to one third for every positive rational tolerance | `stateR.odd_fraction`, `pow_unbounded_of_one_lt` | Proved |

## Milestone 06.3 results

### 06.3a · Traps and signed openings

A trap includes the nonzero ending. Each unit swaps the two leading signs and takes (d,e) to (e,3d). Two units restore the signs and triple both orders. A gap of length n uses the actual zero append n times. The recursive cases `stateC.zero`, `stateE.zero` and `stateO.zero` together with `after_zero_strong` retain the extra windows on entry to O. Each step uses A+B, even at equal orders. No upper bound on a rise is required.

C reopens with trigger b. In E at 3h = 4x the signed coefficient is a+b, where a is the even mark. At the first gap this is the old B sign plus b. Matching signs give trigger −b and opposite signs raise the second order. In O at 2x = 3h the child B sign is b even when the opening cancels.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TrapRuns | `WittCarryAtlas.Ternary.unitEnd` | A last unit exists | `List.append` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.inBand` | 3d < 2e and e < 2d | `depth`, `secondDepth` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.trapped` | Unit ending in the open interval | `unitEnd`, `inBand` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.secondSign` | First B coefficient | `secondDepth` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.unitEnd.regular` | Unit ending gives R | `after_unit` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.second_first` | First term of B | `B_ne_zero` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.First.depth_sign` | Read off A order and sign | `First.order` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.First.second_sign` | Read off B order and sign | `First.order` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.zero_unequal` | Unequal orders give their minimum | `d_append_zero_of_ne` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.zero_rise` | Rise requires d = e | `zero_unequal` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.stateR.band_step` | Signed map for R in the interval | `stateR.middle`, `stateR.reset`, `U_append_sign` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.trapped.even_run` | Any 2n units scale by 3^n and preserve signs | `stateR.band_step`, `mem_unitWords_succ` | Proved |
| TrapRuns | `WittCarryAtlas.Ternary.trapped.odd_run` | Any 2n+1 units scale the swapped pair | `trapped.even_run`, `stateR.band_step` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.gap` | Recursive zero continuation | `List.append` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.gap_eq` | Agrees with n literal zeros | `gap` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.gapState` | C or E or O with extra windows | `stateC`, `stateE`, `stateO`, `windows` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.after_zero_strong` | Carry the entry window from E | `carry_cases`, `stateE.zero_windows` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.gap_state` | All positive gaps | `after_zero_strong` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateC.persist` | Further zeros preserve C and depth | `stateC.zero` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.marks.B_sign` | Transfer signed mark below 3d | `row_one_iff` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.above.second_strict` | Transfer strict bound below 3d | `above.B_zero` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.opens` | Opening doubles depth and gives trigger b | `trigger`, `tied` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.opens.repeat` | Repeated opening cancels | `cancelsAt_iff` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateC.high` | C is above a tie | `above.second_gt` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateC.opening` | C gives repeated trigger | `unit_odd_cost`, `depth_high` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateO.second` | O has second order 3h | `aligned.second_eq` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateO.opening` | 2x < 3h gives repeated trigger | `stateO.second`, `unit_odd_cost` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateO.boundary` | 2x = 3h gives e′ = 4x with sign b and a tie on decline | `unit_odd_cost`, `depth_decline` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateO.strict` | 2x > 3h gives d′ = 3h and e′ > 6h | `stateO.second`, `odd_update` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateE.small` | x ≤ h gives e > 2x | `above.second_gt` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateE.large` | x > h gives e > 2h | `above.second_strict` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateE.opening` | 4x < 3h gives repeated trigger | `stateE.small`, `unit_odd_cost` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateE.left` | 3h < 4x gives e′ = 3h including rises | `stateE.small`, `stateE.large`, `odd_update` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateE.boundary` | Signed 4x = 3h test | `update.test`, `marks.B_sign` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.low_zero` | E inherits the B mark | `stateR.zero`, `stateR.invariants`, `zero_even_cost` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.four_thirds` | Trigger −b on match, high on mismatch | `stateE.boundary`, `stateR.low_zero` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.enter` | 1 < e/d < 4/3 enters a trap after zero and unit | `stateE.left`, `zero_unequal` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.first_zero` | Split by actual rise | `stateR.zero`, `zero_rise` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.short_open` | Above 4/3 reopens with b | `stateE.opening`, `stateC.opening` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.short_equal` | e ≤ d without rise gives (2e,3e) | `stateE.left`, `U_append_zero` | Proved |
| GapOpen | `WittCarryAtlas.Ternary.stateR.rise_open` | A rise gives a low child | `stateR.first_zero`, `stateE.left` | Proved |

### 06.3b · Detecting the exceptional step

Write t = d(w0), x = d(w00), y = e(w00), m = min(d(w0011), d(w0022)). For R, the comparisons of 2t with 3d, of 2x with y and of 4t with m agree, including equality. When 2t < 3d both repeats exceed 4t. At equality the trigger of w00 gives 4t on repetition and the other repeat exceeds 4t. When 2t > 3d both give 6d. In the rise case x = t is used only up to 2d. Beyond it x > 2d suffices.

`exceptionalStep` includes the nonzero end digit and d = e as in the [07 manuscript](../ternary/divisibility/witt-divisibility.md). On such a stem, failure of at least one repeat to cancel detects the threshold. `no_exception_iff` proves an equivalence only. Neither side is assumed.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TwoZeros | `WittCarryAtlas.Ternary.twoZeros` | Append two zeros | `List.append` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.repeatDepth` | First order of a repeat after two zeros | `twoZeros`, `depth` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.repeatMin` | Minimum for 11 and 22 | `repeatDepth` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.exceptionalStep` | Unit ending, d = e and 3d ≤ 2t | `unitEnd`, `depth`, `secondDepth` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.two_zero_split` | C without a rise or O with x controlled on either side of 2d | `stateR.first_zero`, `stateE.zero`, `stateE.large`, `zero_depth_gt` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.two_ordinary` | Below threshold, both repeats cancel | `stateR.two_zero_split`, `stateO.opening`, `stateC.opening` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.two_boundary` | Equality, the trigger fails on repetition and the other digit succeeds | `stateO.boundary`, `no_consecutive`, `depth_below` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.two_strict` | Above threshold, both repeats give 6d | `stateO.strict`, `depth_high` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.boundary_min` | Minimum at equality is 4t | `stateR.two_boundary` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.stateR.two_tests` | Both tests in all three cases | `stateR.two_ordinary`, `stateR.boundary_min`, `stateR.two_strict` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.exceptional_iff` | Four equivalent detectors on a unit-ending stem | `zero_rise`, `stateR.two_tests`, `stateR.two_boundary` | Proved |
| TwoZeros | `WittCarryAtlas.Ternary.no_exception_iff` | Universal exclusion iff every such repeat cancels | `exceptional_iff` | Proved |

### 06.3c · Precision and return maps

The row induction proves inclusive cutoffs $3e-2d,9d-2e,9e-6d$ at lower indices 0, 1, 2. It splits by the actual preceding digit. Entry through O uses the inherited comparison at index 2 through $24h$. The first cutoff can lie below $3d$ when $3e<5d$, so `trapped.one_zero_B` reads the first term from alignment independently.

The generalized `ghost_two_C_of_van` removes the first two scaled powers only below $9d$ and $3e$, using integral lifts before reduction. Hence the row comparison gives agreement of auxC with $A^3$. The exact zero identity transfers it to B after one zero. This avoids using `ghost_B_below` at its excluded endpoint. For any C state, one further zero gives $e'>4d$ and auxiliary order $>8d$.

From a trap, one zero gives $(d,3d)$ and longer gaps preserve d. Every positive gap opens to $(2d,4d)$ and repeating gives second order $6d$. In the repeat window below $6d$, only auxC and $-A^2K$ remain. With one zero the first survives at $3e$ with the old B sign. With more zeros the second survives at $5d$ with the old A sign. At $3e=5d$ matching signs give agreement through $5d$, opposite signs exact separation there. A different second digit gives $(4d,6d)$. Another zero and unit after a repeat return to a trap with pair $(6e,18d)$ or $(10d,18d)$ respectively. Two short returns scale both orders by 108.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| OpposedStart | `WittCarryAtlas.Ternary.ghost_two_C_of_van` | Actual lower bounds n,m give the auxiliary comparison strictly below 9n and 3m | `normalized_shift`, `scaled_pow_congr` | Proved |
| TrapRows | `WittCarryAtlas.Ternary.trapRows` | Three inclusive comparisons | `rowAgree` | Proved |
| TrapRows | `WittCarryAtlas.Ternary.gapState.trap_rows` | Entry via C, E or strengthened O | `rowAgree.shift`, `stateE.boundary`, `stateO.boundary`, `windows` | Proved |
| TrapRows | `WittCarryAtlas.Ternary.trapped.rows` | All unit-ending traps | `gapState.trap_rows`, `after_zero_strong`, `stateR.middle` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.rowAgree.aux_cube` | Row zero comparison below 9d and 3e gives auxiliary cube precision | `ghost_two_C_of_van`, `expand_cube`, `Through.unique` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.first_gap` | One zero preserves A order and sign and gives C | `stateR.zero`, `U_append_zero` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.gap_K` | After one zero K vanishes through 3e−2d | `trapped.rows`, `rowAgree.aux_cube`, `B_append_zero` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.one_zero_B` | First term of B after zero at 3d with old A sign | `stateR.invariants`, `ghost_two_C_of_van`, `B_append_zero` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.aux_first` | Auxiliary first term after zero at 3e with old B sign | `wordGhost_append`, `zero_cost_low`, `ghost_two_C_of_van` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.stateC.next_bounds` | Any C then zero, strict bounds at 4d and 8d | `ghost_two_C_of_van`, `B_append_zero`, `stateC.zero` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.positive_gap` | Sign and depth preserved for every positive gap | `trapped.first_gap`, `stateC.zero` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.long_bounds` | At least two zeros, B above 4d and auxiliary above 8d | `stateC.next_bounds`, `trapped.positive_gap` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.repeat_window` | e ≥ 3d, two terms below 6d | `repeat_prefix` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.short_repeat` | First term at 3e | `trapped.gap_K`, `trapped.aux_first`, `repeat_window` | Proved |
| GapCoefficients | `WittCarryAtlas.Ternary.trapped.long_repeat` | First term at 5d | `trapped.long_bounds`, `repeat_window`, `First.pow` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.open_gap` | After positive gap and b, (2d,4d) with trigger b | `trapped.positive_gap`, `stateC.opening` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.gap_pair` | Second order 6d, distinct units give depth 4d and sign −b | `trapped.open_gap`, `stateR.at_tie`, `depth_decline` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.crossing` | Agreement iff signs match at the crossing, exact separation otherwise | `trapped.short_repeat`, `trapped.long_repeat` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.returnWord` | Gap, repeat, zero and unit | `gap` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.short_return` | Short return to (6e,18d) | `stateR.enter`, `trapped.short_repeat`, `trapped.gap_pair` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.long_return` | Long return to (10d,18d) | `stateR.enter`, `trapped.long_repeat`, `trapped.gap_pair` | Proved |
| GapReturns | `WittCarryAtlas.Ternary.trapped.double_return` | Two short returns scale by 108 | `trapped.short_return` | Proved |

### 06.3d · Suffix populations and the first-step defect

For any ternary prefix let $J_n$ count unit-only length-n continuations cancelling on their final digit. `suffixSum` counts actual strings, retaining each choice even at coincident orders. For **any** $a>0$ the counts of tied and strictly high endpoints $t_a,h_a$ give
$$
J_{2s+1+a}=t_aT_s+h_aH_s,\quad 3T_s=2\cdot4^s+(-2)^s,\quad 3H_s=2\cdot4^s-2(-2)^s.
$$
Thus $J_{a+1}=t_a$, $J_{a+3}=2t_a+4h_a$, $J_{a+5}=12t_a+8h_a$, and $J_{n+4}=2J_{n+2}+8J_n$ for $n\ge2$.

For **every** prefix v the integer defect $J_5-2J_3-8J_1$ equals eight times the number of its unit children strictly below 3/2 minus eight times the tie indicator of v. At v = w0 from R it is zero without a rise and $16-8J_1$ on a rise. In the latter case $J_{2s+3}=4H_s$. The sign detects any rise, including smaller ones than the 07 threshold. At 10110 Lean certifies $(J_1,J_3,J_5)=(0,0,16)$ using the 04c witness.

At w00 from R the ordinary, boundary and strict cases give $2T_s,T_s,2H_s$ at length $2s+2$. The probes $(J_2,J_4)$ are $(2,4),(1,2),(0,8)$, and the limiting fractions are $1/3,1/6,1/3$ respectively. Exact rational errors and convergence are verified. `probe_totals` recovers strict and equality counts for any finite set of unit-ending stems by additive identities without truncated subtraction. This branch uses no enhanced trap-row estimates.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| SuffixCounts | `WittCarryAtlas.Ternary.suffixSum` | Endpoint sum on all length-n unit strings | `unitWords` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.suffixSum_head` | Split by first digit | `sum_unitWords` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.last_head` | Positive remainder, split J by first digit | `suffixSum_head`, `lastCount_succ` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.last_one` | Length one equals tie indicator | `lastCount_odd`, `tieCount_zero` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.stateR.odd_below` | Below two in R, no odd final jumps | `stateR.middle`, `stateR.lastCount_even`, `last_head` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.tieSeq` | Tied reference population at 1 | `tieCount` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.highSeq` | High reference population at 111 | `tieCount` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.tieSeq_eq` | Exact T formula over integers | `stateR.tie_closed`, `stateC.opening` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.highSeq_eq` | Exact H formula over integers | `stateR.high_closed`, `stateR.cancel_pair` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.highBit` | Indicator of e > 2d | `depth`, `secondDepth` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.stateR.odd_split` | All odd counts from R | `stateR.odd_below`, `tieSeq_eq`, `highSeq_eq` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.last_mix` | Any prefix and positive split length a | `suffixSum_head`, `last_head`, `stateR.odd_split` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.seq_initial` | Exact initial T and H triples | `tieSeq_eq`, `highSeq_eq` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.last_initial` | Three endpoint identities for a > 0 | `last_mix`, `seq_initial` | Proved |
| SuffixCounts | `WittCarryAtlas.Ternary.last_recurrence` | Every prefix, n ≥ 2 | `last_initial` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.odd_tie` | T sequence in R at a tie | `stateR.odd_split` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.odd_high` | H sequence in R above a tie | `stateR.odd_split` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.even_split` | Even final counts in all R categories | `last_head`, `stateR.lastCount_even`, `stateR.odd_below` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.firstDefect` | Signed defect at n = 1 | `lastCount` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.no_rise_counts` | No rise, J1 = 0 and J5 = 2J3 at w0 | `stateR.first_zero`, `stateE.boundary`, `stateR.even_split` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.rise_counts` | Rise, J(2s+3) = 4H(s) at w0 | `stateR.rise_open`, `stateR.even_split` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.first_defect` | Exact signed defect at w0 | `stateR.no_rise_counts`, `stateR.rise_counts` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.stateR.defect_positive` | Positive iff the zero raises d | `stateR.first_defect`, `last_one` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.lowBit` | Indicator below 3/2 | `depth`, `secondDepth` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.first_defect_all` | All prefixes, local defect identity | `stateR.even_split`, `last_head`, `seq_initial` | Proved |
| FirstDefect | `WittCarryAtlas.Ternary.defect_10110` | Certified n = 1 failure | `Examples.witness_1011`, `Examples.witness_10110`, `stateR.rise_counts` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.stateR.two_population` | Even counts after two zeros in all cases | `stateR.two_ordinary`, `stateR.two_boundary`, `stateR.two_strict`, `stateR.odd_split` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.stateR.two_probes` | Paired counts at lengths 2 and 4 | `stateR.two_population`, `seq_initial` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.exceptional_count` | On unit-ending stems J2 at w00 below two detects exception | `exceptional_iff`, `stateR.two_probes` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.probe_totals` | Sum identities on finite sets of unit-ending stems | `stateR.two_probes`, `Finset.sum_filter` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.gapRate` | 1/6 on equality and 1/3 otherwise | `depth` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.gapError` | Alternating multiplier 1/6, 1/12 or −1/3 | `depth` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.stateR.two_fraction` | Exact fraction at length 2s+2 | `stateR.two_population`, `card_unitWords`, `tieSeq_eq`, `highSeq_eq` | Proved |
| GapCounts | `WittCarryAtlas.Ternary.stateR.two_limit` | Limit for every positive rational tolerance | `stateR.two_fraction`, `pow_unbounded_of_one_lt` | Proved |

## Milestone 07 results

### 07a · Safe prefixes and scale transitions

`Safe w` excludes a prefix p0 with `exceptionalStep p`. A first exceptional stem itself is safe. The end digit determines the scales. For the empty word they are (4,2). At a unit ending they are $(\min(3d,2e),\min(2d,e))$. At v0 they are $(\min(4d(v0),3e(v)),2\min(d(v),e(v)))$.

A safe word either ends in a unit or has refined C, E or O data. In E and O we have $2d<3h$. The E alternative records a unit-ending predecessor of second order h. Every unit takes $(P,Q)$ to $(3Q,P)$, while a zero gives at most these values componentwise, even on the first exceptional edge. Both scales are even on safe words. At a risen E state the induction only needs $e>2h$ and the next unit depth above $2h$.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe` | No completed exceptional edge | `exceptionalStep` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.safe_nil` | Empty word safe | `Safe` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.prefix` | Safety passes to any prefix | `Safe` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.safe_snoc` | Safety on appending a single digit | `Safe`, `List.append_singleton_inj` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.unit` | Any unit preserves safety | `safe_snoc` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.safe_zero` | A zero additionally requires a nonexceptional stem | `safe_snoc` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.no_unit_zero` | A zero ending excludes a unit ending | `unitEnd` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.P` | First scale, by final digit | `depth`, `secondDepth` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Q` | Second scale, by final digit | `depth`, `secondDepth` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.unit_scales` | Both formulas on appending a unit | `P`, `Q` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.unitEnd.scales` | Both formulas on a unit-ending input | `unit_scales` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.zero_scales` | Both formulas on appending zero | `P`, `Q` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.zeroClass` | Refined C, E with provenance, or O | `stateC`, `stateE`, `stateO`, `P`, `Q` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.zeroClass.start` | Initial C and scales | `stateC.initial`, `initial_depth` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.zeroClass.advance` | From refined data e > d, zero preserves depth and resets scales | `stateC.zero`, `stateE.zero`, `stateE.large`, `stateO.zero` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.unitEnd.zero_class` | Entry from a nonexceptional unit ending | `stateR.zero`, `exceptional_iff`, `zero_unequal` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.cases` | Unit ending or refined data for every safe word | `unitEnd.zero_class`, `zeroClass.advance` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.zero_class` | Safe word without a unit ending | `Safe.cases` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.scale_bounds` | P ≤ 4d and Q ≤ 2d | `Safe.cases`, `unitEnd.scales` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.scale_unit` | Exact unit update on safe inputs | `Safe.cases`, `stateR.reset`, `stateE.left`, `stateE.boundary`, `stateO.opening` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.scale_zero` | Zero upper bounds from safe inputs | `Safe.cases`, `zeroClass.advance`, `zero_rise` | Proved |
| DivisibilityScales | `WittCarryAtlas.Ternary.Safe.scale_even` | Both scales divisible by two | `Safe.scale_unit`, `Safe.scale_zero`, `zero_scales` | Proved |

### 07b · Five comparisons suffice

`fiveRows` compares rows j+2 and j after expansion by three. At j = 0,…,4 require $2N<B_j$ with $B=(3P,9Q,9P,27Q,27P)$, requesting j = 0 only at a unit ending. The existing windows at odd index k = 2 give `rowAgree w 5 (48*Q w)`, stronger than the required strict bound $2N<81Q$. The shift uses the actual scalar limits. No closed endpoint is inferred from a strict bound. The induction also supplies the comparisons on the next edge without safety of the child.

For **every safe unit-ending** w, writing $m=\min(d,e)$, its first positive row after zero vanishes below $3m$, and $e(w0)\ge3m$. Indeed $P\ge2m$, the expanded row zero starts at $3d$, and $d(w0)\ge m$ permits transfer to B. In particular $d=e=h$ gives $e(w0)\ge3h$ even on a first exceptional edge. Every safe word without a unit ending has $e>2d$.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.row_five` | Inclusive cutoff 48Q for rows 5 and 7 | `Safe.cases`, `stateR.invariants`, `windows` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.fiveRows` | Strict comparisons at indices 0 to 4 | `rowAgree`, `P`, `Q` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.five_rows` | Five comparisons along safe prefixes | `Safe.row_five`, `Safe.scale_unit`, `Safe.scale_zero`, `rowAgree.initial`, `rowAgree.shift` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.edge_rows` | Same comparisons one edge beyond a safe stem | `Safe.five_rows`, `rowAgree.shift` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.zero_min` | d after zero at least min(d,e) | `U_append_zero`, `Van.add` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.first_row_zero` | Safe unit-ending stem, after zero row one vanishes below 3 min(d,e) | `Safe.five_rows`, `AtWeight.expand_three`, `zero_cost_low` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.second_zero_min` | After that zero e′ ≥ 3 min(d,e) | `Safe.first_row_zero`, `zero_min`, `row_one_iff` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.equal_zero` | Equal d = e gives e′ ≥ 3d | `Safe.second_zero_min` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.high` | Safe word without unit ending has e > 2d | `Safe.zero_class`, `Safe.equal_zero`, `stateE.small`, `stateO.second` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.high_zero` | Safe zero ending has e > 2d | `Safe.high`, `no_unit_zero` | Proved |
| DivisibilityWindows | `WittCarryAtlas.Ternary.Safe.low_end` | A safe input at or below a tie ends in a unit | `Safe.high` | Proved |

### 07c · The two-digit identity and divisibility

Every safe w with $e<2d$ ends in a unit and has length at least two. Writing $w=uab$, Lean proves $e(w)=Q(w)=3Q(u)$ without excluding $a=0$. In that case u itself ends in a unit with $e(u)<2d(u)$ and the new second order is exactly $3e(u)$. Consequently $6\mid e(w)$. Also $3d\le2e$ at a safe unit ending implies even d by parity of P.

`six_of_no_exception` requires that no exceptional step exists. Equivalent global hypotheses ask for cancellation on both repeats after two zeros, or $J_2(v00)=2$ at every unit-ending v. No proof of these hypotheses is used.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| SixDivides | `WittCarryAtlas.Ternary.Safe.even_depth` | Safe unit ending with 3d ≤ 2e has even d | `Safe.scale_even`, `unitEnd.scales` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.Safe.low_Q` | Below twice depth Q = e | `Safe.low_end`, `unitEnd.scales` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.Safe.low_zero_unit` | Low output after zero and unit triples an earlier low e | `Safe.high_zero`, `Safe.scale_unit`, `zero_scales` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.Safe.two_source` | Low safe uab gives e = 3Q(u) | `Safe.low_zero_unit`, `Safe.scale_unit` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.Safe.low_source` | Every safe low word has two final digits and a safe source | `Safe.two_source`, `stateC.opening` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.Safe.six` | e < 2d implies 6 divides e for safe words | `Safe.low_source`, `Safe.scale_even` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.safe_of_no_exception` | All words safe under global exclusion | `Safe` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.six_of_no_exception` | Global divisibility assuming no exceptional steps | `safe_of_no_exception`, `Safe.six` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.no_exception_count_iff` | Global exclusion iff all unit-ending stems give count two | `exceptional_count`, `stateR.two_probes` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.six_of_repeats` | Conditional on universal repeat cancellations | `six_of_no_exception`, `no_exception_iff` | Proved |
| SixDivides | `WittCarryAtlas.Ternary.six_of_counts` | Conditional on universal count test | `six_of_no_exception`, `no_exception_count_iff` | Proved |

### 07d · A first exceptional edge

`firstExceptional w` means a safe stem w with `exceptionalStep w`. Even the weaker condition $e(w)\le d(w)$ at a safe unit ending forces a cancellation from a safe unit-ending tie of even depth p, and $e(w)=3p$. At a first exceptional stem $d(w)=e(w)=h=3p$.

For $z=w0l$ and arbitrary l, $2d(z)\ge3h$ and every positive row vanishes below the **absolute** degree $3h$. Hence $e(z)\ge3h$. At entry the bound is sharp on row 2, with the old B sign. A counterexample to divisibility below twice the depth must therefore admit such a prefix with $3h<e(z)$ strictly, since $6\mid h$. Consequently a lower bound H on every first exceptional depth suffices for divisibility through $e=3H$ inclusive, even without parity of H. No numerical lower bound from the graph is assumed.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| FirstException | `WittCarryAtlas.Ternary.firstExceptional` | Safe stem with exceptional step | `Safe`, `exceptionalStep` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.fails` | The zero child is outside safety | `safe_zero` | Proved |
| FirstException | `WittCarryAtlas.Ternary.safe_or_first` | Every word is safe or contains a first exceptional edge | `Safe.unit`, `safe_zero` | Proved |
| FirstException | `WittCarryAtlas.Ternary.Safe.strict_scale` | P strictly exceeds min(2d,e) | `Safe.cases`, `e_bounds` | Proved |
| FirstException | `WittCarryAtlas.Ternary.Safe.descent` | Safe unit extension with e′ ≤ d′ forces cancellation and e′ = 3d | `Safe.strict_scale`, `Safe.scale_unit`, `depth_off_tie`, `Safe.even_depth` | Proved |
| FirstException | `WittCarryAtlas.Ternary.Safe.equal_parent` | Equal orders require a safe tied parent and cancelling unit | `Safe.descent`, `Safe.low_end` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.shape` | Entrance from even p through h = 3p | `Safe.equal_parent`, `exceptionalStep` | Proved |
| FirstException | `WittCarryAtlas.Ternary.rowFloor` | Absolute floor m on doubled depth and all positive rows | `AtWeight`, `wordGhost` | Proved |
| FirstException | `WittCarryAtlas.Ternary.rowFloor.second` | e is at least the floor | `row_one_iff` | Proved |
| FirstException | `WittCarryAtlas.Ternary.rowFloor.step` | All digits preserve the absolute floor | `rowFloor.second`, `unit_odd_cost`, `unit_even_cost`, `zero_cost_low`, `wordGhost_append` | Proved |
| FirstException | `WittCarryAtlas.Ternary.rowFloor.suffix` | Any finite suffix preserves the floor | `rowFloor.step` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.entry` | At the exceptional child, floor 3h | `Safe.first_row_zero`, `stateR.low_zero` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.persistent` | After every suffix, 2d and e ≥ 3h and positive rows retain that floor | `firstExceptional.entry`, `rowFloor.suffix` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.six` | First exceptional stem depth divisible by six | `firstExceptional.shape` | Proved |
| FirstException | `WittCarryAtlas.Ternary.firstExceptional.entry_mark` | Row 2 attains 3h at entry with the old B sign | `stateR.low_zero`, `second_first` | Proved |
| FirstException | `WittCarryAtlas.Ternary.exception_of_failure` | Any failure gives a first exceptional prefix with 3h strictly smaller than e | `safe_or_first`, `Safe.six`, `firstExceptional.persistent`, `firstExceptional.six` | Proved |
| FirstException | `WittCarryAtlas.Ternary.six_through` | e < 2d and e ≤ 3H under a lower bound H on all first exceptions | `exception_of_failure` | Proved |
| FirstException | `WittCarryAtlas.Ternary.six_below` | Strict-cutoff corollary | `six_through` | Proved |

### 07e · Safe tie witnesses

`safeTie` includes safety, a nonzero final digit and $e=2d$. `tieWitness z` constructs a word by the following finite recursion, using only genuine orders and signs. The empty input gives 1. At a unit ending with $e\ge2d$, or a final zero without a rise, append 01. At a low unit ending drop two digits, recurse and triple. At a risen final zero double the preceding tied grandparent and triple that result. Doubling appends 01, tripling appends the negative trigger followed by 1.

For safe z the result is a safe tie of depth $Q(z)$ and length at most $|z|+2$. The allowance is sharp at z = 1, where $Q=4$ requires three digits. For a safe word w with $e<2d$, apply the construction to the source two digits earlier. This gives a safe tie of depth $p=e/3$ and length at most $|w|$. Declining that tie realizes $(2p,3p)$ with length at most $|w|+1$. In particular the equality
$$
\{e(w):w\text{ safe},\ e(w)<2d(w)\}
=\{3d(z):z\text{ a safe unit-ending tie}\}
$$
is a Lean theorem about sets of natural numbers. Removing safety in the final corollary requires the explicit hypothesis of no exceptional steps.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TieSpectrum | `WittCarryAtlas.Ternary.safeTie` | Safe unit-ending tie | `Safe`, `unitEnd`, `tied` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.doubleWord` | Append 01 | `List.append` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.declineWord` | Append the negative trigger | `trigger` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.tripleWord` | Decline then append 1 | `declineWord` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.Safe.double` | Append 01 to any safe word at or above a tie | `Safe.zero_class`, `stateR.short_open`, `stateO.opening`, `stateC.opening` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.safeTie.double` | Double a safe tie depth | `Safe.double` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.safeTie.decline` | Decline to (2p,3p) with one extra digit | `depth_decline`, `stateR.two_depth`, `Safe.unit` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.safeTie.triple` | Triple a safe tie depth in two units | `stateR.decline_return`, `safeTie.decline` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.tieWitness` | Explicit word by recursion with length budget | `doubleWord`, `tripleWord`, `Q` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.Safe.witness` | Safe tie of depth Q with at most two extra digits | `Safe.double`, `Safe.equal_parent`, `Safe.two_source`, `safeTie.triple` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.Safe.low_witness` | Tie of depth e/3 no longer than the safe low word | `Safe.low_source`, `Safe.witness` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.tie_spectrum` | Exact equality of the two safe spectra | `Safe.low_witness`, `safeTie.decline` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.Safe.declining_pair` | Realize the specific pair with at most one extra digit | `Safe.low_witness`, `safeTie.decline` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.tie_spectrum_of_no_exception` | Unrestricted sets conditional on no exceptions | `tie_spectrum`, `safe_of_no_exception` | Proved |
| TieSpectrum | `WittCarryAtlas.Ternary.witness_length_sharp` | Q of 1 is 4 and the shortest safe tie witness has length three | `Safe.witness`, `Safe.even_depth`, `stateR.at_tie` | Proved |

## Milestone 08.1 results

### 08.1a · Relational coverage and exclusion

`Covers` relates arbitrary words to vertices numbered from zero. A representation predicate may associate many concrete states to each vertex. Root, labels, in-range indices and all three edges imply coverage for every finite word, with no acyclicity or uniqueness premise. This does not assert every vertex is attained. The two labels are orders clipped at K+1, which denotes strictly above K.

For an even bound P with $P-2\le K$, test every vertex whose first label is positive even $p<P$. For both unit children with label $\min(3p,K+1)$ require their zero successor to have first label $t\le K$ with $2t<9p$. The test implies every first exceptional depth is at least $3P$, hence $6\mid e$ for $e<2d$ and $e\le9P$. The theorem also accepts the vacuous bound P = 0.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| FiniteCutoff | `WittCarryAtlas.Ternary.cappedPair` | Inclusive first and second labels | `depth`, `secondDepth` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.overflow_iff` | K+1 exactly when above K | `min` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.exact_of_capped` | In-range label is exact | `min` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.Covers` | Word-to-vertex simulation with bounded numbered vertices | `cappedPair` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.simulation_covers` | Root, concrete simulation, labels and three commuting edges imply coverage | `Covers` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.Covers.word` | Every word has a correctly labelled vertex | `Covers` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.edgePass` | Conservative test for one unit and its zero child | `min` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.Screens` | All vertices and both units checked | `edgePass` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.Covers.lower` | Even bound and sufficient K exclude all smaller exceptional parents | `firstExceptional.shape`, `Screens` | Proved |
| FiniteCutoff | `WittCarryAtlas.Ternary.Covers.six` | Conditional on graph coverage and finite test, e ≤ 9P | `Covers.lower`, `six_through` | Proved |

### 08.1b · Scaled rows

For `0 < L` and `K < H L`, store rows `0 ≤ j < L` and degrees `0 ≤ i ≤ K`. The scale `S = 3^L` clears every denominator through the last correction `F_L`. This is larger than the pilot scale. A digit `r` represents the rational coefficient modulo the additive subgroup `3 ℤ_(3)` by `r/S`. Congruence of integer representatives after scaling is modulo `3S`. Only row zero is decoded by division by `S`. Lift stability permits ordinary ternary digits, including 2 for −1.

Two different radix encodings serve different purposes. A state is the whole row-major array in base `3S`. To compute a power of exponent `n`, evaluate the truncated nonnegative lift plus the digit in base `(2(K+2))^n + 1`. The sum of all coefficients of its power is strictly smaller than that base. Digit extraction gives exact coefficients, and induction on multiplication shows that discarded input degrees cannot affect them. The indeterminate remains formal. The `1022 → 10220` regression uses kernel reduction with overflow sentinel 13.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| PackedRows | `WittCarryAtlas.Ternary.Rows.digit` | Base-R digit at position i. | `Nat.div` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.pack` | Low positions first, length n. | `Nat.pow` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.digit_pack` | Exact decoding at i < n for digits below R. | `pack` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.powerDigit` | Extract an exact power coefficient by evaluation. | `pack`, `digit` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.Window` | Integral lift has zero constant and agrees with digits below 3 through K. | `Polynomial.coeff` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.powerDigit_eq` | For a window and b < 3, all powers agree through K. | `digit_pack`, `coeff_mul` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.scale` | Common denominator 3^L. | `Nat.pow` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.scaledF` | Zero constant, scaled positive coefficients. | `powerDigit` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.scaledF_eq` | For a window, j ≤ L and b < 3, division by S recovers the genuine carry coefficient through K. | `powerDigit_eq`, `carryF` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.modulus` | 3S. | `scale` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.slot` | Decode one retained array cell. | `modulus`, `digit` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.encode` | Reduce signed entries then store all rows. | `pack`, `modulus` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.Sim` | Cell-by-cell additive agreement with normalized difference ghosts. | `wordGhost`, `slot`, `negligible` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.head` | Divide the row-zero digit by S. | `slot` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.Sim.head_eq` | For positive L the output is the canonical A coefficient through K. | `wordGhost_zero`, `coeff_zeroLift` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.discard` | All rows j ≥ L agree with zero through K when K < H L. | `wordGhost_at`, `H_step`, `AtWeight.below` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.delta` | Difference of successive scaled F terms. | `scaledF` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.initial` | Difference of corrections at 0 and 1 with argument X. | `delta`, `encode` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.step` | Shift, zero-fill and subtract the scaled correction. | `slot`, `head`, `delta`, `encode` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.initial_sim` | Empty-word simulation for all K and L. | `wordGhost_empty`, `scalarD_comp`, `scaledF_eq` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.Sim.step` | Closed under each genuine digit when 0 < L and K < H L. | `wordGhost_append`, `carryF_congr`, `discard`, `Sim.head_eq`, `scaledF_eq` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.firstIndex` | First true position or window length. | `Nat.succ` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.labels` | Detect nonzero head and disagreement with zero child. | `head`, `firstIndex` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.Sim.labels` | Simulations of a word and its zero child give the capped pair for positive L. | `Sim.head_eq`, `U_append_zero`, `depth_first`, `second_first` | Proved |
| FiniteRows | `WittCarryAtlas.Ternary.Rows.return_from_overflow` | Degree 12, L = 5. Capped labels (13,12) then (12,13). | `initial`, `step`, `labels` | Proved |

### 08.1c · Full arrays through degree five

The [generator](tools/coverage_table.py) compares the degree-five graph with [the handoff](../exploration/coverage05.json), recovers the array at every vertex and multiplies each pilot cell by the scale ratio. Only the literals are inputs to the proof. Lean checks the initial array, target ranges, equality of all three computed arrays per vertex and both labels. The separate first-order screen uses the same graph. All 16 vertices and 48 edges pass. Mutating a label, using index 16 for an edge to the all-zero state, breaking the loop at vertex 1 or redirecting the root's 1-edge to its equal-label 2-child fails. Thus the bound through 36 needs no hypothesis on exceptional steps, insertion or graph completeness.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| RowChecker | `WittCarryAtlas.Ternary.Rows.Vertex` | Two labels, three indices, packed array. | `Prod` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.Table` | Natural index to vertex, with a separately supplied size. | `Vertex` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.label` | Read both capped orders. | `Table` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.target` | Read target for a digit below 3. | `Table` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.state` | Read the whole array. | `Table` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.checkVertex` | Range checks, full recomputation and two labels. | `step`, `labels` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.screenVertex` | Check both nonzero extensions. | `edgePass` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.block` | Conjunction over a consecutive index interval. | `List.all` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.check` | Check nonempty table, root witness and every vertex. | `initial`, `block`, `checkVertex` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.block_iff` | Exact interval semantics of a block. | `List.all_eq_true` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.block_join` | Join adjacent verified blocks. | `block_iff` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.check_sound` | A successful check implies coverage for 0 < L and K < H L. | `simulation_covers`, `initial_sim`, `Sim.step`, `Sim.labels` | Proved |
| RowChecker | `WittCarryAtlas.Ternary.Rows.screen_sound` | Successful full screen implies the abstract edge test. | `block_iff`, `Screens` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.table5` | Degree-five witnesses, 16 entries. | `Vertex` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.verified5` | Kernel checks all arrays, edges and labels, L = 3. | `check`, `table5` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.coverage5` | All genuine words covered at K = 5. | `check_sound`, `verified5` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.screens5` | Both unit edges pass for P = 4. | `screen_sound` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.exceptional12` | First exceptional depth at least 12. | `Covers.lower`, `coverage5`, `screens5` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.six36` | For e < 2d and e ≤ 36, six divides e. | `Covers.six`, `coverage5`, `screens5` | Proved |
| SmallCoverage | `WittCarryAtlas.Ternary.Rows.rejected5` | All four corrupted tables fail. | `check`, `table5` | Proved |

### 08.1d · Two larger certificates

| K | L | S | Vertices | Edges | P | First exceptional depth ≥ | Inclusive e cutoff if e < 2d |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 3 | 27 | 16 | 48 | 4 | 12 | 36 |
| 13 | 5 | 243 | 319 | 957 | 6 | 18 | 54 |
| 15 | 5 | 243 | 490 | 1,470 | 8 | 24 | 72 |

These lower bounds do not assert existence of an exceptional step. Each certificate stands on its own. `Rows.six72` applies to every ternary word satisfying the two inequalities, even if an exceptional edge occurs. There is no word length bound, safety premise, conjectural insertion step or assumption about the projected or paired graphs. These certificates give coverage only. They do not certify minimality, occurrence of all vertices or the target 756.

For the evaluation radix R of 08.1b the optimized checker now reduces modulo `R^(K+1)` after each cube. `lowPower_eq` proves preservation through K. The two larger certificates use blocks of at most 16 vertices with no restriction on cross-block edges. A local Lean profiler sample on vertices 0–11 at K = 15 took 11.4 seconds in type checking with full powers and 3.25 seconds with modular cubes (tactic execution 2.16 ms for the latter). These are sample timings, independent of the mathematical argument.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| PackedRows | `WittCarryAtlas.Ternary.Rows.cubeMod` | Repeated cubing with modular reduction. | `Nat.pow` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.cubeMod_eq` | Exact power of exponent 3^j modulo m. | `Nat.pow_mod` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.lowPower` | Low digits computed with repeated modular cubes. | `cubeMod`, `digit` | Proved |
| PackedRows | `WittCarryAtlas.Ternary.Rows.lowPower_eq` | Identical to exact power extraction through K. | `cubeMod_eq`, `Nat.mod_mod_of_dvd` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.table13` | Degree 13, 319 full entries. | `Vertex` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.verified13` | All arrays, edges and labels checked with L = 5. | `block_join`, `check`, `table13` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.coverage13` | All genuine words covered at K = 13. | `check_sound`, `verified13` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.screens13` | Unit edges pass for P = 6. | `screen_sound` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.exceptional18` | First exceptional depth at least 18. | `Covers.lower`, `coverage13`, `screens13` | Proved |
| Coverage13 | `WittCarryAtlas.Ternary.Rows.six54` | For e < 2d and e ≤ 54, six divides e. | `Covers.six`, `coverage13`, `screens13` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.table15` | Degree 15, 490 full entries. | `Vertex` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.verified15` | All arrays, edges and labels checked with L = 5. | `block_join`, `check`, `table15` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.coverage15` | All genuine words covered at K = 15. | `check_sound`, `verified15` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.screens15` | Unit edges pass for P = 8. | `screen_sound` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.exceptional24` | First exceptional depth at least 24. | `Covers.lower`, `coverage15`, `screens15` | Proved |
| Coverage15 | `WittCarryAtlas.Ternary.Rows.six72` | For e < 2d and e ≤ 72, six divides e. | `Covers.six`, `coverage15`, `screens15` | Proved |

## Milestone 08.2 results

### 08.2a · Auxiliary shift and double zero

Write $D=d(v)$, $m=d(v0)$, $Z=v00$. When $v0$ is safe, $2m<3D$ and $d(Z)=m$. For each unit c, $e(Zcc)=6m$ with sign $-c$. If $3D<4m$, the first order is $2m+3D$ with the A sign of v. At and above the threshold it is at least $6m$. The proof gives a polynomial comparison with $A(Z)^2 A(v)^3$ strictly below $\min(6m,2m+3D+1)$. It retains the square of B until its actual lower bound suffices. All precision statements use formal polynomials and permit the compared difference to be zero.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| GapScale | `WittCarryAtlas.Ternary.Through.expand_low` | Transport integral representatives through n/3 to the expanded row through n. | `coeff_expand`, `expand_cube` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.shift_aux` | C(w0) agrees with B(w)³ through n under the four strict bounds. | `Safe.five_rows`, `Through.expand_low`, `ghost_B_below`, `ghost_two_C_of_van`, `zero_cost_low`, `wordGhost_append` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.zero_Q` | Safe non-unit ending gives 4d < 3Q. | `Safe.zero_class` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.Q_lower` | Safe words have min(d,e) ≤ Q. | `Safe.zero_Q`, `unitEnd.scales` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.zero_again` | A second zero preserves safety. | `safe_zero`, `no_unit_zero` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.zero_limit` | Safe v0 gives 2m < 3D. | `exceptional_iff`, `zeroClass.advance` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.double_depth` | A second zero preserves m after safe v0. | `zeroClass.advance` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.double_aux` | C(Z) vanishes below 6m. | `Safe.shift_aux`, `Safe.zero_Q`, `Safe.high_zero` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.double_K` | K(Z) agrees with −A(v)³ below 4m through 3D. | `Safe.shift_aux`, `Safe.Q_lower`, `B_append_zero` | Proved |
| GapScale | `WittCarryAtlas.Ternary.repeat_with_square` | For e > 2d, keep the B² term below 6d. | `A_repeat_sign` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.double_window` | Repeated response agrees with A(Z)² A(v)³ over the stated window. | `Safe.double_K`, `Safe.double_aux`, `repeat_with_square` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Van.depth_le` | A vanishing bound gives the same lower bound on depth. | `d_eq_natTrailingDegree` | Proved |
| GapScale | `WittCarryAtlas.Ternary.repeat_second` | Above double, a repeat exceeding 4d gives second order 6d and sign −b. | `depth_high`, `cancelsAt_iff`, `stateR.reset` | Proved |
| GapScale | `WittCarryAtlas.Ternary.Safe.double_repeat` | Both signed conclusions for safe v0 and either unit. | `Safe.double_window`, `repeat_second`, `First.congr` | Proved |

### 08.2b · Strict safety cutoff and signed pairs

The [degree-15 certificate](WittCarryAtlas/Ternary/Coverage15.lean) and persistence give safety for $e<72$. This implication does not include equality. Only the earlier words 10220 and 10110 need the cutoff in the witness proof. Their second orders are 37 and 36. The final words may reach or exceed 72.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ScalePairs | `WittCarryAtlas.Examples.safe_below72` | A second order strictly below 72 implies safety. | `safe_or_first`, `Rows.exceptional24`, `firstExceptional.persistent` | Proved |
| ScalePairs | `WittCarryAtlas.Examples.witness_10220011` | Orders (63,72), leading signs (−1,−1). | `witness_1022`, `witness_10220`, `safe_below72`, `Safe.double_repeat` | Proved |
| ScalePairs | `WittCarryAtlas.Examples.witness_10220022` | Orders (63,72), leading signs (−1,+1). | `witness_1022`, `witness_10220`, `safe_below72`, `Safe.double_repeat` | Proved |
| ScalePairs | `WittCarryAtlas.Examples.witness_10110011` | Orders (62,78), leading signs (+1,−1). | `witness_1011`, `witness_10110`, `safe_below72`, `Safe.double_repeat` | Proved |
| ScalePairs | `WittCarryAtlas.Examples.witness_10110022` | Orders (62,78), leading signs (+1,+1). | `witness_1011`, `witness_10110`, `safe_below72`, `Safe.double_repeat` | Proved |

### 08.2c · One zero, the multiplier and the minimum

For safe unit-ending r let $Z=r0$, $m=d(Z)$ and $h=e(r)$ with $4m<3h$. Then $d(r)=m$, so the unequal orders already give safety at Z. The first response at $Zcc$ agrees with $B(r)^3+A(Z)^3 A(r)B(r)$ below $6m$. This yields the signed response for $h<2m$ and a lower bound otherwise.

A shorter parent argument uses the exact scale updates. At a final unit in the strict band with $e=6m$, the parent has $P=6m$. For a unit-ending parent of depth above $2m$, its second depth would be $3m$, forcing the child down to $3m$. Thus the parent has depth $2m$ and the final digit cancels. At the source two positions earlier $P=4m$ and $Q=2m$. A unit ending there would force $e=2m<2d$, impossible by `Safe.six` if $3\nmid m$. The other possibility of a zero penultimate digit is excluded by `Safe.low_zero_unit`. These arguments only require $4m<d$ at the final word. The upper bound $d<6m$ selects the exact first-order branches.

For safe words in $2e<3d<3e$, if $3\mid d$ then $18\mid d$ or $18\mid e$. For $(d,e)=k(x,y)$ with $3\nmid x,y$ this forces $9\mid k$, even without assuming x and y relatively prime. Both implications extend to arbitrary words through $e=72$ by strict safety below 72 and arithmetic at equality. For $(7k,8k)$ every smaller positive k is excluded, and 9 is attained. This proves a global minimum without asserting global divisibility of k.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ScaleSingle | `WittCarryAtlas.Ternary.single_depth` | If d(r0)=m and 4m < 3e(r), then d(r)=m, without safety. | `zero_min`, `zero_unequal` | Proved |
| ScaleSingle | `WittCarryAtlas.Ternary.Safe.zero_of_ne` | Unequal orders make the next zero safe from a safe stem. | `safe_zero` | Proved |
| ScaleSingle | `WittCarryAtlas.Ternary.Safe.single_K` | K(r0) agrees with −A(r)B(r)A(r0) below 4m under the one-zero hypotheses. | `Safe.five_rows`, `rowAgree.aux_cube`, `B_append_zero` | Proved |
| ScaleSingle | `WittCarryAtlas.Ternary.Safe.single_window` | The stated two-term window through degrees below 6m. | `Safe.single_K`, `Safe.shift_aux`, `repeat_window` | Proved |
| ScaleSingle | `WittCarryAtlas.Ternary.Safe.single_repeat` | Second order 6m with sign −b. First order 3h with B sign if h < 2m, at least 6m otherwise. | `Safe.single_window`, `repeat_second` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.Safe.band_cancel` | With unit parent and final unit, e=6m and d>4m force cancellation at parent depth 2m. | `Safe.low_Q`, `Safe.scale_unit`, `depth_off_tie` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.Safe.band_parent` | For safe words with e=6m, d>4m and 3 not dividing m, recover a non-unit-ending source of depth m and P=4m. | `Safe.low_source`, `Safe.low_zero_unit`, `Safe.band_cancel`, `Safe.six` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.scaleSource` | Three alternatives on safe sources for m and candidate first order n. | `Safe`, `depth`, `secondDepth` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.Safe.scale_source` | Every eligible safe pair in the open interval has one of the three sources. | `Safe.band_parent`, `Safe.single_repeat`, `Safe.double_repeat`, `cancelsAt_iff` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.Safe.rise_six` | A strict rise into a safe zero implies six divides the preceding depth. | `zero_unequal`, `Safe.six` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.scaleSource.residues` | 18 divides n, or n=5m, or n<5m with n congruent to 2m modulo 18. | `Safe.rise_six`, `Safe.six` | Proved |
| ScaleSource | `WittCarryAtlas.Ternary.Safe.band_residue` | When e=6m, 4m<d<6m, and 3 does not divide m, either 18 divides d or d is congruent to 2m modulo 3. | `Safe.scale_source`, `scaleSource.residues` | Proved |
| ScaleNine | `WittCarryAtlas.Ternary.Safe.band_eighteen` | Safe strict band and 3 dividing d imply 18 divides d or e. | `Safe.six`, `Safe.band_residue` | Proved |
| ScaleNine | `WittCarryAtlas.Ternary.nine_of_factor` | Cancel a factor prime to three from divisibility by nine. | `Nat.Coprime.pow_left` | Proved |
| ScaleNine | `WittCarryAtlas.Ternary.Safe.band_nine` | Strict band, safety and both factors prime to three force nine in the multiplier. | `Safe.band_eighteen`, `nine_of_factor` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.band_eighteen72` | Eighteen alternative through e=72 without safety. | `Safe.band_eighteen`, `safe_below72` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.band_nine72` | Multiplier rule through e=72 without safety. | `Safe.band_nine`, `safe_below72`, `nine_of_factor` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.scale_seven_eight` | Every (7k,8k) has k ≥ 9. | `band_nine72`, `depth_pos` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.ratio_eight_seven` | 7e=8d implies a representation (7k,8k) with k ≥ 9. | `scale_seven_eight` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.minimum_seven_eight` | Least attainable multiplier is 9. | `scale_seven_eight`, `witness_10220011` | Proved |
| MinimumScale | `WittCarryAtlas.Examples.minimum_ratio_depth` | Least first order at 7e=8d is 63. | `minimum_seven_eight`, `ratio_eight_seven` | Proved |

### 08.2d · Exact safe spectrum and finite uniqueness

For $3\nmid m$, the safe pairs $(n,6m)$ with $4m<n<6m$ are characterized by the following three mutually exclusive sources. Existence is equivalent to membership in their union. Each construction permits either sign of the second response, and the forward constructions themselves require no restriction modulo three.

| Source | Output n | Recognition within the spectrum |
|---|---:|---|
| Safe r of depth m with $4m<3e(r)<6m$ | $3e(r)$ | $18\mid n$ |
| Safe v of depth m with $m<e(v)$ | $5m$ | $n=5m$ |
| Safe $v0$ of depth m with $D=d(v)<m$ | $2m+3D$ | $18\nmid n$ and $n<5m$ |

In the last line $6\mid D$, so $n\equiv 2m\pmod{18}$. The spectrum statement also holds for arbitrary words at $6m\le72$ with $3\nmid m$, since equality would imply $m=12$. Independently, in the entire strict band through 72 the only order pair with both reduced entries prime to three is $(63,72)$. Several words can realize that unique pair. The independent script uses a larger experimental graph. Neither that graph nor insertion is a proof input.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ScaleSpectrum | `WittCarryAtlas.Ternary.scaleSource.realize` | Any source yields a safe word in the strict band with second sign −b for each unit b. | `Safe.single_repeat`, `Safe.double_repeat`, `Safe.zero_again`, `Safe.zero_of_ne` | Proved |
| ScaleSpectrum | `WittCarryAtlas.Ternary.safe_scale_spectrum` | Exact safe spectrum iff one of three sources exists, for 3 not dividing m. | `Safe.scale_source`, `scaleSource.realize` | Proved |
| ScaleSpectrum | `WittCarryAtlas.Ternary.scaleSource.classify` | Each of the three sources is recognized by the stated output tests. | `Safe.six`, `Safe.rise_six` | Proved |
| ScaleClassification | `WittCarryAtlas.Examples.unique_factors72` | Strict band through 72 and both factors prime to three imply (k,x,y)=(9,7,8) and (d,e)=(63,72). | `band_nine72`, `Rows.six72` | Proved |
| ScaleClassification | `WittCarryAtlas.Examples.unique_reduced72` | Dividing both orders by their gcd gives two factors prime to three iff (d,e)=(63,72) in the stated range. | `unique_factors72`, `Nat.gcd_dvd_left`, `Nat.gcd_dvd_right` | Proved |
| ScaleClassification | `WittCarryAtlas.Examples.scale_spectrum72` | The spectrum characterization holds without word safety when 6m ≤ 72 and 3 does not divide m. | `safe_scale_spectrum`, `safe_below72` | Proved |

## Milestone 08.3 results

### 08.3a · Small exclusions

The kernel checks all 490 second labels of the existing degree-15 table. Coverage gives the necessary condition on every genuine word. The label 16 means strictly above 15, and no first label or reachability of unused vertices is needed.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| SecondExclusions | `WittCarryAtlas.Ternary.second_allowed` | Every second order is even and at least four, or at least fifteen. | `Rows.coverage15`, `Covers.word`, `Rows.block_iff` | Proved |

### 08.3b · Error rows and strict tails

Write $P_j(x)=x^{3^j}/3^j$ and $E_j=a_j-P_j(\widetilde A)$ with the coefficientwise integral lift. The normalized shift and lift stability identify $E_1$ with B to every finite precision, even past $3d$. On zero, $E'_j$ agrees with $E_{j+1}-[P_j(\widetilde A+\widetilde B)-P_j(\widetilde A)]$. The bracket has first coefficient $\beta$ at $e+(3^j-1)d$ for $d<e$. The proof computes the linear term over rational polynomials by induction on the ordinary exponent, then cancels its factor $3^j$ before reducing the integral representative. No negative-valuation coefficient is reduced directly.

If $d<e$ and for all $j\ge2$ the row $E_j$ is negligible **through** $e+2(j-1)d$, every additional zero preserves d and its sign, adds $2d$ to e, reverses the second sign and preserves these strict tail bounds. All rational comparisons use the additive subgroup $3\mathbb Z_{(3)}$. No finiteness of a row order is required.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ZeroTail | `WittCarryAtlas.Ternary.headPower` | Normalized divided power of the integral A lift. | `scaled`, `zeroLift` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.errorRow` | Subtract headPower from the normalized ghost. | `wordGhost`, `headPower` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zeroChange` | Increment of the divided power on adding the B lift. | `carryF` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_one` | First error row represents B through arbitrary n. | `normalized_shift`, `scaled_pow_congr`, `differenceRow_head` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_zero` | All-index zero update through arbitrary n. | `wordGhost_append`, `scaled_pow_congr`, `U_append_zero` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.headPower_late` | Zero through i if i is below 3^j d. | `order_pow_ge` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.power_change` | Exact coefficient of the first possible linear term for exponent k+1, over rationals with m<n. | `coeff_mul_of_order_ge`, `order_mul_ge` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zeroChange_first` | For d<e, the correction at e+(3^j−1)d has B sign and lower vanishing. | `power_change`, `unit_sq` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_read` | A mark of E₁ reads as a B coefficient with lower vanishing. | `error_one`, `AtWeight.via` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_first` | Nonzero E₁ mark gives exact second depth and sign. | `error_read`, `First.second_sign` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zero_keeps` | A zero preserves first depth and sign whenever d<e. | `U_append_zero`, `First.congr` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.triple_gap` | 2j+5 ≤ 3^j for j ≥ 2. | `Nat.le_induction` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.lateRows` | Strict tail bounds relative to a proposed second order s. | `errorRow`, `AtWeight` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.lateRows.cut` | Decrease the proposed second order. | `AtWeight.lower` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zeroTail` | d<e and strict bounds relative to e. | `lateRows` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zeroTail.step` | Signed step and closure under zero. | `error_zero`, `zeroChange_first`, `error_first`, `triple_gap` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.zeroTail.iterate` | Signed formula after g zeros and continued closure. | `zeroTail.step`, `zero_keeps` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_from_ghost` | Transfer a ghost mark below 3^j d. | `headPower_late` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.error_shift_low` | Transfer a higher error mark below the next correction. | `error_zero`, `zeroChange_first` | Proved |
| ZeroTail | `WittCarryAtlas.Ternary.gap_add` | Split any zero run into consecutive runs. | `gap` | Proved |

### 08.3c · All-zero words

Three signed base cases use kernel reduction of the scaled row trajectory at K = 15, L = 5. Reading A from row zero and B from the change on the next zero gives $(e,\beta)=(4,-1),(10,-1),(15,1)$ on the empty word, 0 and 00. In each case $(d,\alpha)=(1,-1)$. The unbounded tail estimate at 00 uses the scalar bound $H(j+3)>15+2(j-1)$ for $j\ge2$ and both zero corrections. At $2+g$ zeros the second order is $15+2g$ with sign $(-1)^g$. In particular all $3^j$ with $j\ge3$ occur as second orders.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| OddSeconds | `WittCarryAtlas.Ternary.zero_starts` | Signed data for the empty, one-zero and two-zero words. | `Rows.initial_sim`, `Rows.Sim.step`, `Rows.Sim.labels`, `Rows.Sim.head_eq` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.empty_error_low` | Empty error negligible at i below both 3^j and H(j+1). | `error_from_ghost`, `scalarD_zero_digit`, `scalar_unit_at` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.empty_error_bound` | For j ≥ 2 the H(j+1) bound suffices. | `empty_error_low`, `H_step` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.two_zero_tail` | The word 00 satisfies the strict tail condition at every higher index. | `zero_starts`, `empty_error_bound`, `H_step_cost`, `error_shift_low` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.odd_seconds` | Signed pair (1,15+2g) at 2+g zeros. | `two_zero_tail`, `zeroTail.iterate` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.odd_second_word` | For every odd n ≥ 15, explicit signed witness with (n−11)/2 zeros. | `odd_seconds` | Proved |
| OddSeconds | `WittCarryAtlas.Ternary.second_power_three` | All powers of three from 27 occur as second orders. | `odd_second_word` | Proved |

### 08.3d · Sharp two-zero tail and complete spectrum

In state R with $3d\le2e$ the first zero gives $(3d,\alpha)$ for B. At two zeros the higher error rows vanish below $(2j+5)d$ for every $j\ge2$. At $j=2$ the coefficient at $9d$ is exactly $\alpha$. Thus the strict tail test relative to s holds **iff** $s<7d$, sharpening the proposed sufficient bound $s\le5d$. A unit-ending tie has second order $(2g+1)d$ and sign $(-1)^{g-1}\alpha$ after $g\ge1$ zeros.

Starting with unit b and appending `0b` a times gives a unit-ending tie of depth $2^{a+1}$ with signs $(-b,b)$. Every even order at least four is attained with either prescribed second sign and first depth a power of two. The all-zero and doubling families together give exactly the spectrum
$$
(\exists w,\ e(w)=n)\ \longleftrightarrow\
(4\le n\ \land\ 2\mid n)\ \lor\ 15\le n.
$$
Both the natural-depth and extended-order formulations hold for arbitrary finite ternary words. Universal nonvanishing already excludes infinite second order. No safety or insertion hypothesis occurs.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.even_mark` | The aligned even rows carry the A sign under 3d ≤ 2e. | `stateR.invariants`, `row_zero_iff` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.zero_signed` | Under 3d ≤ 2e, one zero gives second order 3d and A sign. | `stateR.even_mark`, `error_shift_low`, `error_first` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.third_mark` | At e ≤ 2d, E₃ has first degree 3e with B sign. | `stateR.invariants`, `marks.B_sign` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.third_late` | At 5d < 3e, E₃ is negligible through 5d. | `stateR.third_mark`, `stateR.invariants` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.higher_low` | Under 3d ≤ 2e, E at j+2 vanishes below (2j+5)d for j ≥ 2. | `stateR.invariants`, `stateR.even_mark`, `triple_gap` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_keeps` | Both zeros preserve d and its sign under 3d ≤ 2e. | `zero_keeps`, `stateR.zero_signed` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_transfer` | Transfer a mark through degree (2j+5)d at j ≥ 2 across two zeros. | `error_shift_low`, `stateR.zero_signed` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_late` | Strict tail test holds at every s < 7d. | `stateR.higher_low`, `stateR.two_transfer` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_sharp` | After two zeros E₂ has the A sign at 9d. | `stateR.even_mark`, `stateR.two_transfer` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_late_iff` | For R and 3d ≤ 2e, strict tail test iff s < 7d. | `stateR.two_late`, `stateR.two_sharp` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_mark` | Combine the E₃ mark through 5d with the signed linear correction. | `zeroChange_first`, `error_zero`, `stateR.zero_signed` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.stateR.two_above` | At 5d < 3e, the two-zero second order is 5d with sign −α. | `stateR.two_mark`, `stateR.third_late` | Proved |
| ZeroBounds | `WittCarryAtlas.Ternary.tied.zero_family` | Exact signed second progression from a unit-ending tie for every positive gap. | `stateR.two_above`, `stateR.two_late`, `zeroTail.iterate` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.doublingTie` | Start with b and append 0b repeatedly. | `List.append` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.doubling_pair` | Unit-ending tie of depth 2^(a+1), signs −b and b. | `stateC.initial`, `stateR.zero`, `stateC.opening` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.even_progression` | Explicit repeated-zero realization of odd multiples from three of each doubling depth. | `doubling_pair`, `tied.zero_family` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.even_second_word` | Every even n ≥ 4 with either second sign and a power-of-two first depth. | `Nat.exists_eq_two_pow_mul_odd`, `doubling_pair`, `even_progression` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.second_spectrum` | Exact criterion for occurrence of natural second depth n. | `second_allowed`, `odd_second_word`, `even_second_word` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.second_spectrum_e` | Equivalent criterion using e and a finite target n. | `second_spectrum`, `e_eq_natTrailingDegree` | Proved |
| SecondSpectrum | `WittCarryAtlas.Examples.missing_seconds` | Missing positive second orders exactly 1,2,3,5,7,9,11,13. | `second_spectrum` | Proved |

### 08.3e · Signed crossing and continuation

Let $w$ end in a unit with $3d\le 2e$. Write $\alpha,\beta$ for the original first and second signs and $e_g,\beta_g$ for the second order and sign after g zeros. The first zero yields $(3d,\alpha)$. The following table holds without safety.

| Condition | $e_2$ | $\beta_2$ |
|---|---:|---|
| $3e>5d$ | $5d$ | $-\alpha$ |
| $3e<5d$ | $3e$ | $\beta$ |
| $3e=5d$, opposite signs | $5d$ | $\beta-\alpha=\alpha$ |
| $3e=5d$, equal signs | strictly greater than $5d$ | undetermined |

The proof works more generally in state R. The next step has both $e_3=e_2+2d$ and $\beta_3=-\beta_2$ **iff** $e_2<7d$. Under that strict bound, for all $g\ge0$,
$$
(e_{2+g},\beta_{2+g})=(e_2+2gd,(-1)^g\beta_2).
$$
At $e_2=7d$ the coefficient at $9d$ is $\alpha-\beta_2$, which cannot equal $-\beta_2$. Above $7d$ the old error term at $9d$ comes first. No upper bound on the equal-sign rise follows from the crossing table alone.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.two_below` | Under 3d ≤ 2e and 3e < 5d the second zero gives (3e,β). | `stateR.third_mark`, `stateR.two_mark`, `error_first` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.cross_coeff` | At 3e=5d, lower vanishing and coefficient β−α at 5d. | `stateR.third_mark`, `stateR.two_mark`, `error_read` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.two_equal` | Opposite signs give (5d,α) and equal signs give a strict rise. | `stateR.cross_coeff` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.two_rise_iff` | Under 3d ≤ 2e the strict rise occurs exactly at equality with matching signs. | `stateR.two_below`, `stateR.two_equal`, `stateR.two_above` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.two_high` | The second order after two zeros exceeds the first under 3d ≤ 2e. | `stateR.two_keeps`, `stateR.cross_coeff` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.unitEnd.signed_crossing` | Both zeros with all four signed cases for eligible unit endings. | `unitEnd.regular`, `stateR.zero_signed`, `stateR.two_below`, `stateR.two_equal`, `stateR.two_above` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.after_two` | Under 3d ≤ 2e and e₂ < 7d both signed progressions persist for every further gap. | `stateR.two_late`, `stateR.two_high`, `zeroTail.iterate` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.unitEnd.crossing_gap` | Requested signed progression for a unit ending under 3d ≤ 2e and e₂ ≤ 5d. | `stateR.after_two` | Proved |
| ZeroCrossing | `WittCarryAtlas.Ternary.stateR.next_signed_iff` | Under 3d ≤ 2e the next signed step occurs iff e₂ < 7d. | `stateR.two_sharp`, `zeroChange_first`, `error_zero`, `zeroTail.step` | Proved |

## Milestone 08.4 results

### 08.4a · Sign balance

The switch negates the first unit in the last nonempty terminal run and fixes words ending in zero. On safe trapped words the sign product reverses, excluding fixed points. At fixed length and orders the two sign classes have identical cardinality even after any test on the zero positions. Take the constantly true test for the unrestricted mask or equality to a prescribed list for one mask. In particular exactly half rise strictly at the crossing. Empty fibers are included. No matching of higher orders is asserted.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TrapRows | `WittCarryAtlas.Ternary.below_from_R` | Backward band implication for a regular parent. | `stateR.below_three_halves`, `stateR.three_halves`, `stateR.at_tie`, `stateR.above_double` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.zeroMask` | Ordered indicator of zero digits. | `List.map` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.switchRun` | Switch the first digit of the terminal run. | `List.reverseRec` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.switchRun_involutive` | The switch squares to the identity on all lists. | `switchRun` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.switchRun_mask` | Zero positions are preserved. | `switchRun`, `zeroMask` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.signProduct` | Product of both leading signs. | `lowSign`, `secondSign` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.Safe.switch_trap` | Preserve safety, the band and both orders while reversing the sign product. | `below_from_R`, `Safe.high`, `depth_high`, `B_sibling_coeff`, `stateR.band_step` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.trapFiber` | Safe trapped words of fixed length and orders passing any zero mask test. | `zeroMask`, `Safe`, `trapped` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.mem_trapFiber` | Membership by length and predicates. | `List.ofFn_get` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.switchRun_fiber` | The switch exchanges equality and inequality of signs within each fiber. | `Safe.switch_trap`, `switchRun_mask` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.trap_balance` | Twice the equal-sign count is the total. | `switchRun_fiber`, `switchRun_involutive`, `Finset.card_bij'` | Proved |
| SignBalance | `WittCarryAtlas.Ternary.rise_balance` | At 3e = 5d twice the strict-rise count is the total. | `trap_balance`, `stateR.two_rise_iff` | Proved |

### 08.4b · Two sharp windows

For a safe unit-ending word with $3e=5k$, put $a=A(w), h=B(w)$. Through degrees $2j<13k$ the answer is
$B(w00)=h^3-a^5-a^4h+2a^3h^2$.
The extra coefficient comes from multiplying $(a+h)^2$ by $a^3-ah(a+h)$, then subtracting. Both truncated comparisons have a nonzero first omitted coefficient. The second one is $2\alpha=-\alpha$ in characteristic three. This needs neither equal signs nor an assumption about a maximum rise.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| CrossingWindow | `WittCarryAtlas.Ternary.Crossing` | Safe unit ending at 3e = 5d. | `Safe`, `unitEnd` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.risePoly` | Second response after two zeros. | `twoZeros`, `B` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.riseOrder` | Its finite order. | `secondDepth` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.riseSign` | Its nonzero leading coefficient. | `secondSign` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.Crossing.trap` | The crossing lies in the open band. | `depth_pos` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.Safe.aux_window` | Strict auxiliary cube window from scale P and second order. | `Safe.five_rows`, `rowAgree.aux_cube` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.Crossing.expansion` | Four-term expansion below 13k/2. | `Safe.aux_window`, `Safe.shift_aux`, `B_append_zero`, `stateR.zero_signed` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.First.negate` | Negating reverses the sign and preserves order. | `First.scale` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.Crossing.second_error` | Exact residual at 19k/3 with coefficient minus the first sign. | `Crossing.expansion`, `First.congr`, `unit_sq` | Proved |
| CrossingWindow | `WittCarryAtlas.Ternary.Crossing.first_error` | Exact residual at 17k/3 with coefficient minus the second sign. | `Crossing.second_error`, `First.negate` | Proved |

### 08.4c · The four continuations

Write $G(w)=e(w00)$ and $R(w)=B(w00)$. For either sign class and units $i,c$, modulo $X^{16k}$,
$$R(wic)=R(w)^3-ca^{12}h^2-ic a^{14}h-a^9h^4.$$
Splitting the fifth power into a cube and a square leaves the square of the first correction at $47k/3$. Its contribution $-a^9h^4$ is nonzero there. The signed difference for fixed $c$ has first term $c\beta X^{47k/3}$ in the order positive minus negative.

Below $46/9$ the ratio $G/d$ and sign persist. Above it every unit pair resets to equality with sign $-c$. At equality the child exceeds the cut exactly for $c=\gamma$, the other sign giving coefficient $\gamma-c$. Above $47/9$ both digits are forced if such a child exists. All remaining children have the full signed zero progression by 08.3. The reset appends units before the zeros. No assertion bounds the exceptional fourth value.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| FourBranches | `WittCarryAtlas.Ternary.unitPair` | Append two specified digits in order. | `List.append` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.pair` | Unit pairs preserve the crossing and signs and triple the orders. | `stateR.band_step`, `Safe.unit` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Safe.unit_cube` | Second response modulo the common scale and unit window. | `B_append_sign`, `Safe.aux_window` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.pair_windows` | First and second response windows at 4k and 6k. | `Safe.unit_cube`, `U_append_sign`, `Van.cube` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.fifth_window` | Fifth power approximation retaining the quadratic term. | `Van.cube`, `Van.squares` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.four` | Four-branch identity at strict cutoff 16k. | `Crossing.pair_windows`, `Crossing.first_error`, `fifth_window` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.correction` | First change from the cube at 46k/3 with sign minus c. | `Crossing.four`, `First.congr` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.sharedRise` | Terms independent of the first appended digit, including the quadratic term. | `risePoly` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.endpoint` | Signed residual against the common part at 47k/3. | `Crossing.four`, `First.congr` | Proved |
| FourBranches | `WittCarryAtlas.Ternary.Crossing.separate` | Exact positive-minus-negative separation at fixed last sign. | `Crossing.endpoint` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.below` | Order triples with unchanged sign below 46/9. | `Crossing.correction`, `First.congr` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.reset` | Reset from any ratio above 46/9 to equality with sign minus c. | `Crossing.correction`, `Crossing.pair` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.boundary` | Exact signed choice at equality, including strict cancellation. | `Crossing.correction`, `First.second_sign` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.longRise` | Strict ratio above 47/9. | `riseOrder` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.long_source` | A long child requires boundary and matching last sign. | `Crossing.below`, `Crossing.reset`, `Crossing.boundary` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.long_unique` | Two long choices must agree in both digits. | `Crossing.long_source`, `Crossing.endpoint` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.signedTail` | All four signed progression laws for two or more zeros. | `gap`, `riseOrder`, `riseSign` | Proved |
| CrossingCut | `WittCarryAtlas.Ternary.Crossing.tail` | Every crossing at or below 47/9 has the signed tail. | `stateR.after_two` | Proved |

### 08.4d · Unit-pair populations

For a fixed crossing let $E_n,H_n,D_n$ count length-$2n$ unit suffixes giving equality to $46/9$, strict excess above $46/9$ and strict excess above $47/9$ respectively. Count distinct suffixes even if their responses coincide. Always $H_{n+1}=2E_n$ and $D_{n+1}\le E_n$. Below the cut the ratio and sign persist. Starting at or above it,
$$E_n+H_n=4^n,\qquad E_{n+1}=2E_n+4H_n,\qquad
3H_n=4^n+(3H_0-1)(-2)^n.$$
The exact fraction is $1/3+(H_0-1/3)(-1/2)^n$. At every crossing the long fraction is eventually below $1/6+\varepsilon$ and the fraction satisfying the actual signed progression is eventually above $5/6-\varepsilon$ for each positive rational tolerance. At least three quarters satisfy the progression in every positive generation. A long branch can still satisfy the progression.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| RiseCounts | `WittCarryAtlas.Ternary.atCut` | Ratio exactly 46/9. | `riseOrder` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.overCut` | Ratio strictly above 46/9. | `riseOrder` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.eventBit` | Natural indicator for a word predicate. | `Classical.propDecidable` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.pairCount` | Indicator sum on unit suffixes of length 2n. | `suffixSum`, `eventBit` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.fourSum` | Sum over the four one-pair choices. | `eventBit`, `unitPair` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.pairCount_step` | Split off the final pair. | `sum_unitWords` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_iff` | High child exactly at equality with matching last sign. | `Crossing.below`, `Crossing.boundary`, `Crossing.reset` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_sum` | Exactly two high choices at equality and none otherwise. | `Crossing.high_iff` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.long_sum` | At most one long choice at equality and none otherwise. | `Crossing.long_source`, `Crossing.long_unique` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.descend` | All even unit suffixes preserve crossing, the lower regime with exact scaling and sign, and the region at or above the cut. | `mem_unitWords_succ`, `Crossing.pair`, `Crossing.below`, `Crossing.boundary`, `Crossing.reset` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_count` | Twice the boundary count gives the next high count. | `pairCount_step`, `Crossing.descend`, `Crossing.high_sum` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.long_count` | The next long count is at most the boundary count. | `pairCount_step`, `Crossing.descend`, `Crossing.long_sum` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.tail_count` | Long and signed-tail events cover all choices. | `Crossing.descend`, `Crossing.tail`, `card_unitWords` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.total` | At or above the cut the two classes total four to the n. | `Crossing.descend`, `card_unitWords` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.recurrence` | Boundary recurrence in both forms for starts at or above the cut. | `Crossing.total`, `Crossing.high_count` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_closed` | Integer closed form at or above the cut. | `Crossing.total`, `Crossing.high_count` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.pairCount_zero` | Initial population is the indicator at the stem. | `unitWords` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_fraction` | Exact alternating high fraction at or above the cut. | `Crossing.high_closed` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.high_limit` | Convergence to one third there with rational tolerances. | `Crossing.high_fraction`, `pow_unbounded_of_one_lt` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.long_fraction` | At or above the cut the next long fraction is at most one quarter of the current boundary fraction. | `Crossing.long_count`, `Crossing.total` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.long_below` | Below the cut no descendant is long. | `Crossing.descend` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.tail_limits` | Eventual one-sixth upper and five-sixths lower estimates at every crossing. | `Crossing.long_below`, `Crossing.long_fraction`, `Crossing.high_limit`, `Crossing.tail_count` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.pairCount_le` | Total count bounds any event. | `card_unitWords` | Proved |
| RiseCounts | `WittCarryAtlas.Ternary.Crossing.three_tails` | At least three quarters have signed tails at every positive generation. | `Crossing.long_count`, `Crossing.tail_count`, `pairCount_le` | Proved |

## Milestone 08.5 results

### 08.5a · Exact entry sources

For safe unit-ending opposite-sign crossings, a final run of one or two units must follow exactly one zero and a unit-ending source. For source orders $(m,n)$ and second sign $\beta$, the one-unit case requires $9n=10m$ and gives $(2m,3n)$ with signs $(-\beta,\beta)$. The two-unit case requires $5n=6m$ and gives $(3n,6m)$ with signs $(\beta,-\beta)$. Both directions hold with the first digit $\beta$ and the second arbitrary nonzero. Both step theorems also give the signs for the reversed first choice. Longer runs can be stripped by pairs.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| EntrySource | `WittCarryAtlas.Ternary.OppCross` | Safe unit-ending crossing with opposite signs. | `Crossing` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.EntryBase` | Safe unit ending with first order smaller than second. | `Safe`, `unitEnd` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.entryOne` | Append a zero and one digit. | `List.append` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.entryTwo` | Append a zero and two digits. | `entryOne` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.EntryBase.zero` | Safe zero, preserved signed depth and lower second bound. | `Safe.zero_of_ne`, `Safe.second_zero_min`, `First.congr` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.EntryBase.shift` | Strict comparison with the cube of B. | `Safe.shift_aux`, `unitEnd.scales` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.unit_terms` | Unit expansion through the fourth and fifth powers. | `B_append_sign` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.EntryBase.open_window` | Combine shift and unit corrections. | `unit_terms`, `EntryBase.shift` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.EntryBase.open_step` | Signed band entry when 3n is below 4m. | `depth_high`, `EntryBase.open_window` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.entry_source` | Reverse a trapped opening to a unit-ending source. | `Safe.low_zero_unit`, `zero_unequal` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.OneSource` | Safe unit-ending predecessor at 10/9. | `Safe`, `unitEnd` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.TwoSource` | Safe unit-ending predecessor at 6/5. | `Safe`, `unitEnd` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.OneSource.base` | The zero is eligible at 10/9. | `depth_pos` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.TwoSource.base` | The zero is eligible at 6/5. | `depth_pos` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.OneSource.step` | Crossing orders and signs for either first choice. | `EntryBase.open_step` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.TwoSource.step` | Crossing orders and signs for all four choices. | `EntryBase.open_step`, `stateR.band_step` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.entryOne_iff` | Exact one-unit opposite-sign test after a zero. | `OneSource.step`, `entry_source` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.entryTwo_iff` | Exact two-unit opposite-sign test after a zero. | `TwoSource.step`, `below_from_R`, `entry_source` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.final_one_iff` | Classify maximal one-unit runs including exclusion of longer gaps. | `entryOne_iff`, `stateC.initial` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.final_two_iff` | Classify maximal two-unit runs including exclusion of longer gaps. | `entryTwo_iff`, `below_from_R` | Proved |
| EntrySource | `WittCarryAtlas.Ternary.strip_pair` | Reversible crossing test when a unit-ending prefix remains. | `Crossing.pair`, `below_from_R`, `stateR.band_step` | Proved |

### 08.5b · Strict polynomial tests and signed tie

Use $x=A(w), y=B(w), z=x+y$ and $m=d(w), n=e(w)$. The one-digit windows after zero have cutoffs $3m,5m$ and the two-digit windows $5m,9m$. On the repeated branch at $5n=6m$ the stronger A comparison holds below $27m/5$. Write $F=y^5-bz^6$ and $D=B^3+A^5$ at the entry. For any repeated digit b,
$$D=F^3-y^{12}z^3xy\quad\text{below }99m/5.$$
No series or lower bound on the delay is required. If $F$ starts at $6m+j$ with sign a, the competing excesses are $3j$ and $8m/5$. At equality the coefficient is $a-\beta$ and cancellation occurs exactly for $a=\beta$. Thus at an opposite entry the test is $a=b$. Both signs at equality are realized in [08.6c](#milestone-086-results). For one unit the comparison transfers the first survivor for every excess below m.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| EntryWindows | `WittCarryAtlas.Ternary.zeroA` | First response after one zero. | `A` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.Van.perturb` | Transfer a lower order bound. | `Van.add` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.Van.raise` | Power precision with the common lower bound. | `Van.mul`, `Van.perturb` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.const_sq` | Square of an embedded unit. | `unit_sq` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.EntryBase.first_A` | Signed square below 3m. | `U_append_sign`, `EntryBase.zero` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.EntryBase.first_B` | Cube plus fourth power below 5m when 9n ≥ 10m. | `EntryBase.open_window` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.EntryBase.second_A` | Cube and signed fourth power below 5m. | `EntryBase.first_A`, `EntryBase.first_B`, `Van.squares` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.EntryBase.second_B` | Signed sixth and eighth powers below 9m. | `Safe.aux_window`, `unit_terms`, `Van.raise` | Proved |
| EntryWindows | `WittCarryAtlas.Ternary.TwoSource.repeated` | Repeated choice improves the first comparison through the strict 27m/5 window. | `repeat_window`, `EntryBase.shift`, `Safe.aux_window` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.D` | Opposite-sign discrepancy. | `A`, `B` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.sourceDiff` | Source fifth power minus signed sixth power. | `zeroA`, `B` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.EntryBase.z_van` | Lower bound on the zero response. | `EntryBase.zero` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.OneSource.disc` | One-unit discrepancy below 11m. | `EntryBase.first_A`, `EntryBase.first_B`, `Van.raise` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.EntryBase.cube_B` | Cubed second response below 24m. | `EntryBase.second_B`, `Van.cube` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.TwoSource.disc` | Common discrepancy window below 92m/5. | `EntryBase.second_A`, `EntryBase.cube_B` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.Van.linear_fifth` | Signed linear term with explicit quadratic error bound. | `Van.cube`, `Van.pow` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.TwoSource.repeat_disc` | Repeated discrepancy through the strict 99m/5 window. | `TwoSource.repeated`, `Van.linear_fifth` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.D_ne_zero` | Finite discrepancy for every word. | `A_top`, `B_top` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.sourceDiff_ne_zero` | Finite source comparison for each unit. | `A_top`, `B_top` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.First.competition` | Both strict cases and exact signed equality criterion. | `First.congr`, `lt_order_iff` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.TwoSource.next_term` | Residual at 98m/5 with sign minus the source second sign. | `TwoSource.repeat_disc`, `First.congr` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.TwoSource.survivor` | First term in both strict regimes and cancellation iff the signs match at the tie. | `TwoSource.next_term`, `First.competition` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.First.delay` | Equal initial terms and nonzero difference imply strictly later finite order. | `lt_order_iff` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.TwoSource.delay` | Positive finite delay for the prescribed unit. | `sourceDiff_ne_zero`, `First.delay` | Proved |
| EntryDiscrepancy | `WittCarryAtlas.Ternary.OneSource.survivor` | Transfer the signed candidate for j below m. | `OneSource.disc`, `First.congr` | Proved |

### 08.5c · Eight returns and exact thresholds

Let $k=d(w)$, $a=A(w)$, $h=B(w)$, $L=a^{90}-h^{54}$ and $J=o(D)-5k$. Both returns even map a safe equal-sign crossing to a safe opposite-sign one of depth $18k$. The first family $i0cc0(-c)$ gives $D'=c(L+a^{84}h^4)$ below $91k$. The second $0bb0(-b)c$ gives $D'=-bL$ below $96k$ when $c=-b$ and $92k$ otherwise.

For opposite signs, $L$ starts at $90k+9J$ with sign $-\alpha\lambda$ where $\lambda$ leads D. The first family halves normalized weight for $27J<2k$, resets to $1/3$ above this boundary and has coefficient $c(1-\alpha\lambda)$ at equality. The other thresholds are $9J<6k$ or $9J<2k$ respectively. On the common strict domain the product of first sign and discrepancy sign reverses at each step.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| ReturnWindows | `WittCarryAtlas.Ternary.repeatAt` | Zero and a repeated digit. | `entryTwo` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.turn` | Repeated opening and one-unit entry. | `entryOne`, `repeatAt` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.returnOne` | First six-digit shape. | `turn` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.returnTwo` | Second six-digit shape. | `entryTwo`, `repeatAt` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Pivot` | Safe unit ending at ratio 9/5. | `EntryBase` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.base` | Eligible predecessor at a crossing. | `Crossing` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.pivot` | One unit sends the crossing to 9/5. | `stateR.band_step` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.EntryBase.repeat_step` | Signed orders and safety for 5/3 ≤ n/m < 2. | `Safe.single_repeat` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.EntryBase.repeat_z` | Comparison after repeated opening and another zero below 6m. | `Safe.single_window`, `EntryBase.repeat_step` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.EntryBase.repeat_B` | Signed sixth power below 8m for n/m ≥ 5/3. | `EntryBase.second_B`, `Van.squares` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Pivot.source` | The repeated opening at 9/5 yields a 10/9 source. | `EntryBase.repeat_step` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Pivot.result` | Signed opposite crossing after the turn. | `Pivot.source`, `entryOne_iff` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Pivot.window` | General five-digit discrepancy in terms of pivot responses. | `OneSource.disc`, `EntryBase.repeat_z`, `EntryBase.repeat_B` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Van.rewrite_poly` | Transport precision across polynomial equality. | `Van` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.returnCore` | Common polynomial for both returns. | `A`, `B` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.return_one` | First family returns safely with sign c. | `Pivot.result`, `Crossing.pivot` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.window_one` | First return identity below 91k. | `Pivot.window`, `Safe.unit_cube`, `Van.raise` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.two_source` | Repeated opening yields a 6/5 source. | `EntryBase.repeat_step` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.return_two` | Second family returns safely with sign minus the repeated digit. | `entryTwo_iff`, `Crossing.two_source` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.source_window` | Second source comparison below 32k. | `EntryBase.repeat_z`, `EntryBase.repeat_B`, `Van.raise` | Proved |
| ReturnWindows | `WittCarryAtlas.Ternary.Crossing.window_two` | Second return identity below 96k or 92k. | `Crossing.source_window`, `TwoSource.disc`, `TwoSource.next_term` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.J` | Natural excess of the finite discrepancy order over 5k. | `D` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.discSign` | Its first nonzero coefficient. | `D` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.initial` | Two powers start at the same degree with opposite signs. | `depth_first`, `second_first` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.delay` | Strict cancellation with a finite survivor. | `First.delay`, `D_ne_zero` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.first` | Read the signed discrepancy at 5k+J. | `OppCross.delay` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.First.disc_read` | Read J and sign from a signed order proof. | `First.order` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.core` | Exact signed order of L by factoring the ninth power. | `OppCross.first`, `OppCross.initial` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.Crossing.extra` | First-family correction starts at 272k/3 with sign c. | `Crossing.window_one` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.one_cut` | Full signed comparison including equality and reset. | `First.competition`, `OppCross.core`, `Crossing.extra` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.two_cut` | Different strict thresholds according to the final digit. | `Crossing.window_two`, `OppCross.core` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.blocksOne` | Four blocks ending in one unit. | `Finset` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.blocksTwo` | Four blocks ending in two units. | `Finset` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.eightBlocks` | Union of the two lists. | `blocksOne`, `blocksTwo` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.block_one` | Read first-family parameters. | `blocksOne` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.block_two` | Read second-family parameters. | `blocksTwo` | Proved |
| ReturnLaw | `WittCarryAtlas.Ternary.OppCross.halve` | Every allowed block preserves the strict domain, multiplies depth by 18 and excess by 9 and transports the sign. | `OppCross.one_cut`, `OppCross.two_cut`, `Crossing.return_one`, `Crossing.return_two` | Proved |

### 08.5d · A small seed certificate and arbitrary iteration

The existing `11` certificate through degree six suffices. At the pivot `1101` write $F=A,H=B,y=B(11)$. The signed orders give $H=y^3+O(X^{20})$ and $y^{10}=F^6+O(X^{61})$. Hence $H^{30}-F^{54}$ vanishes below 546. The term $H^{28}F^4$ starts at 544 with coefficient one. The five-digit turn applies with error cutoff 546. This proves the seed without a new table. All four choices from any two-unit source at depth five work, with the final sign specified in `TwoSource.seed`.

For any ordered list of n allowed blocks, the result is safe with opposite signs, length $9+6n$, $k=108\cdot18^n$, $J=4\cdot9^n$ and $\alpha\lambda=(-1)^n$. The rational weight $9J/k=1/(3\cdot2^n)$ tends uniformly to zero.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| HalvingSeed | `WittCarryAtlas.Ternary.First.match_low` | Equal initial terms give an extra degree of agreement. | `Van.of_eq` | Proved |
| HalvingSeed | `WittCarryAtlas.Ternary.Pivot.small` | Signed discrepancy at 544 from a depth-ten pivot with the stated cube comparison. | `Pivot.window`, `First.match_low`, `Van.raise` | Proved |
| HalvingSeed | `WittCarryAtlas.Ternary.TwoSource.seed` | At depth five both choices are free. The second parameter is the common leading sign of A and D. | `Pivot.small`, `Pivot.result`, `EntryBase.first_B` | Proved |
| HalvingSeed | `WittCarryAtlas.Ternary.halvingSeed` | The word 110101102 in reading order. | `List` | Proved |
| HalvingSeed | `WittCarryAtlas.Ternary.halving_seed` | Genuine signed orders 108 and 180 with D starting at 544 and J equal to four. | `Examples.witness_11`, `TwoSource.seed` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.validReturns` | Every listed word is an allowed block. | `eightBlocks` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.fromSeed` | Append the blocks in order. | `halvingSeed`, `List.flatten` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.discWeight` | Rational weight 9J divided by depth. | `J` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.fromSeed_snoc` | Appending a block concatenates its digits. | `List.flatten` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.validReturns_snoc` | Validity by last block. | `validReturns` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.block_length` | All eight blocks have length six. | `block_one`, `block_two` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.validReturns.family` | Arbitrary iteration with length, domain, depth, excess and signed parity. | `halving_seed`, `OppCross.halve`, `block_length` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.validReturns.weight` | Exact rational weight at every level. | `validReturns.family` | Proved |
| HalvingFamily | `WittCarryAtlas.Ternary.weight_tends_zero` | Uniform positive weights below any positive rational tolerance eventually. | `validReturns.weight`, `pow_unbounded_of_one_lt` | Proved |

### 08.5e · Distinct words and signed terminal runs

Reachable words are stored as a set of actual digit lists. Splitting off the last six digits is unique. Exactly $8^n$ distinct words have been constructed at level n. At positive level $n+1$, each terminal run length (one or two) accounts for $4\cdot8^n$ words, and each run length together with either first sign accounts for $2\cdot8^n$. The discrepancy sign then follows from parity. These counts apply to the specified construction from `110101102`.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| HalvingCounts | `WittCarryAtlas.Ternary.WordSet` | Finite set of ternary words. | `Finset` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.extendBy` | Concatenate each prefix and suffix. | `Finset.image` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halvingWords` | Words constructed by n returns from the chosen seed. | `extendBy`, `eightBlocks` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.mem_extendBy` | Decompose a concatenation. | `Finset.mem_image` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.mem_halvingWords` | Equivalence with arbitrary lists of valid returns. | `validReturns_snoc`, `fromSeed_snoc` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.extendBy_card` | Any subset of the blocks multiplies cardinality exactly. | `List.append_inj'`, `block_length` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halving_count` | Exactly eight to the n distinct words at level n. | `extendBy_card` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.terminalUnits` | Length of the maximal terminal nonzero run. | `List.takeWhile` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.returnSign` | Read the returned first sign from the block. | `List.headD` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.block_class` | Terminal length and sign depend only on the block. | `Crossing.return_one`, `Crossing.return_two` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halving_word` | All set members have the specified length, safety, orders, parity and weight. | `mem_halvingWords`, `validReturns.family`, `validReturns.weight` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halving_filter` | Any predicate on terminal length and first sign reduces to eight choices. | `block_class`, `extendBy_card` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halving_runs` | Each run class has half of every positive level. | `halving_filter` | Proved |
| HalvingCounts | `WittCarryAtlas.Ternary.halving_signed` | Each run class and first sign has one quarter. | `halving_filter` | Proved |

## Milestone 08.6 results

### 08.6a · Signed collision from 17/9

For a safe unit-ending input $u$ with $9e=17\ell$, $\ell=d(u)$, append $00(-b)bbb$ for v, then $0bb$ for w. Both units work. The order pairs are $(15\ell,18\ell)$ and $(54\ell,90\ell)$ and the signs are $(-\alpha,b)$ and $(b,-b)$. For $z=A(u00),j=B(u00)$, $Q=B(v)^5-bA(v0)^6$ agrees with $bz^{81}(j+z^5)^3$ below $99\ell$. It starts at $98\ell$ with sign $b\alpha\eta$. The 08.5 boundary cancels exactly for $\alpha=\eta$.

The auxiliary proof shifts row 2 at $u0$ to row 4 and uses that the zero cost at index 3 starts at $27\ell$. The remaining scalar comparison checks the normalized rational coefficients through 11 before substitution in a zero-preserving lift. This avoids separate reductions of divided ninth powers. All signs are handled directly.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| CollisionAux | `WittCarryAtlas.Ternary.At17` | Safe unit-ending input with second to first ratio 17/9. | `EntryBase` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.zz` | Double zero. | `twoZeros` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.start17` | First unit after the gap. | `zz` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.mid17` | Middle input for a repeated pair. | `start17` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.source17` | The 6/5 source. | `mid17` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.end17` | The opposite crossing. | `source17`, `repeatAt` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.delta_two_window` | Three scalar terms through the strict 12d cutoff at either unit. | `scalarD_coeff_choose`, `AgreeThrough.comp_zeroLift`, `through_int` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.At17.zeros` | Safe double zero, signed depth and second order. | `stateR.two_keeps`, `stateR.two_above` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.At17.aux_zero` | Auxiliary order at least 9ℓ. | `Safe.shift_aux` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.At17.first_unit` | Safe tie of depth 2ℓ. | `unit_terms`, `At17.aux_zero` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.At17.ghost_low` | Normalized third ghost vanishes below 12ℓ after the gap. | `Safe.five_rows`, `Through.expand_low`, `ghost_two_C_of_van`, `zero_cost_low` | Proved |
| CollisionAux | `WittCarryAtlas.Ternary.At17.aux_start` | Signed auxiliary polynomial below 12ℓ. | `At17.ghost_low`, `delta_two_window` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.At17.z_first` | Signed first term after the gap. | `At17.zeros` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.At17.j_van` | Lower second bound after the gap. | `At17.zeros` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.start_A` | Exact first response to the opening digit. | `U_append_sign` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.At17.mid_A` | Four terms below 8ℓ. | `start_A`, `B_append_sign`, `At17.aux_zero` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.At17.mid_B` | Four terms below 12ℓ. | `unit_terms`, `At17.aux_start` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.At17.middle` | Safe middle pair at 4ℓ and 6ℓ. | `At17.mid_A`, `stateR.reset` | Proved |
| CollisionMid | `WittCarryAtlas.Ternary.half_pair` | Repeated units from any safe unit-ending 3/2 input with cutoffs 3e and 6d. | `A_repeat_sign`, `Safe.aux_window`, `Safe.unit_cube` | Proved |
| CollisionSource | `WittCarryAtlas.Ternary.At17.source_windows` | Source A below 18ℓ and B below 27ℓ. | `At17.mid_A`, `At17.mid_B`, `half_pair`, `Safe.aux_window` | Proved |
| CollisionSource | `WittCarryAtlas.Ternary.At17.source_orders` | Both signed source orders and safety. | `At17.source_windows` | Proved |
| CollisionSource | `WittCarryAtlas.Ternary.At17.end_orders` | Both signed final orders and safety. | `At17.source_orders`, `entryTwo_iff`, `TwoSource.step` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.shift17` | Second response plus fifth power after two zeros. | `zz` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.move` | First response shift across the second zero. | `EntryBase.zero` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.shift_window` | Compare j plus z to the fifth with the cube and the mixed correction below 6ℓ. | `Safe.single_K`, `EntryBase.shift` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.shift_first` | Exact signed head of this comparison. | `At17.shift_window` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.Q_window` | Strict window for the source discrepancy below 99ℓ. | `At17.source_windows`, `Van.linear_fifth` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.Q_first` | Exact order 98ℓ with sign bαη. | `At17.Q_window`, `At17.shift_first` | Proved |
| SignedCollision | `WittCarryAtlas.Ternary.At17.cancel_iff` | Cancellation above degree 294ℓ iff the two input signs agree. | `At17.Q_first`, `TwoSource.survivor` | Proved |

### 08.6b · Exact reduction and its strict endpoint

Let $R=B(u)^9-A(u)^{17}$ and $r=o(R)-17\ell$. The highest degrees prove $R\ne0$ for every word. At 17/9 this gives a finite nonnegative r, positive exactly for equal signs. With $z=A(u00)$, below $297\ell$,
$$D(w)=b(z^{243}R^3+z^{279}R).$$
For $r<\ell$ the first degree is $294\ell+3r$, the coefficient is $b\alpha$ times the first coefficient of R, and $J=24\ell+3r$. For $r\ge\ell$ only the lower bound $297\ell$ follows.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Reduction17 | `WittCarryAtlas.Ternary.R` | The 17/9 comparison polynomial. | `A`, `B` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.excess17` | Natural excess above 17 times the depth. | `R` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.sign17` | First sign of R. | `R` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.base_power` | Replace the seventeenth power below 18ℓ. | `At17.move`, `Van.raise` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.Q_cube` | Cubed source discrepancy below 297ℓ. | `At17.Q_window`, `At17.shift_window` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.mixed` | Mixed term reduced to a multiple of source A below 297ℓ. | `At17.source_windows`, `At17.source_orders` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.reduction` | Full two-term discrepancy window. | `At17.base_power`, `At17.Q_cube`, `At17.mixed`, `TwoSource.repeat_disc` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.R_ne_zero` | Finite discrepancy by distinct highest degrees. | `A_top`, `B_top` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.R_edge` | Initial bound and coefficient at 17ℓ. | `depth_first`, `second_first` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.R_first` | Actual signed order in terms of excess. | `R_ne_zero`, `At17.R_edge` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.First.read_R` | Extract excess and sign from a signed order. | `First.order` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.positive_iff` | Positive excess iff input signs agree. | `At17.R_first`, `At17.R_edge` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.survives` | Exact order, sign and J under strict bound. | `At17.reduction`, `At17.R_first` | Proved |
| Reduction17 | `WittCarryAtlas.Ternary.At17.endpoint` | Only the lower bound when the strict bound fails. | `At17.reduction`, `At17.R_first` | Proved |

### 08.6c · Degree-45 certificate and signed control

The kernel checks a scaled difference row at cutoff 45 and 22 shifted coefficients of each response to `102021`. The two-unit comparison gives $A=X^{68}+X^{69}$ below 70 and $B=X^{72}-X^{81}$ below 82 at the pivot. The difference $A^{18}-B^{17}$ starts at 1233 with coefficient 1. At ratio 18/17 the stronger fifth-depth window is unavailable. The fourth-depth comparison holds for every EntryBase and suffices. Both signs of the final block give the stated orders, with first coefficient b.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Small17 | `WittCarryAtlas.Ternary.short17` | Input 102021. | `A`, `B` | Proved |
| Small17 | `WittCarryAtlas.Ternary.seedP` | Shifted first response digits. | `short17` | Proved |
| Small17 | `WittCarryAtlas.Ternary.seedH` | Shifted second response digits. | `short17` | Proved |
| Small17 | `WittCarryAtlas.Ternary.shortX` | Shifted integer convolution for the next pair. | `seedP`, `seedH`, `conv` | Proved |
| Small17 | `WittCarryAtlas.Ternary.checkX` | First two survivors at offsets 20 and 21. | `shortX` | Proved |
| Small17 | `WittCarryAtlas.Ternary.short_data` | Orders 16 and 24 and both coefficient tables. | `Rows.Sim.step`, `Rows.Sim.labels`, `Rows.Sim.head_eq` | Proved |
| SeedWindows | `WittCarryAtlas.Ternary.pivot17` | Append two ones. | `short17` | Proved |
| SeedWindows | `WittCarryAtlas.Ternary.seed_windows` | Certified two-term windows and safety. | `short_data`, `half_pair`, `checkX`, `mul_prefix` | Proved |
| SeedWindows | `WittCarryAtlas.Ternary.pivot_data` | Signed 68,72 pivot and signed degree 1233. | `seed_windows`, `Van.raise` | Proved |
| Pivot17 | `WittCarryAtlas.Ternary.EntryBase.weak_A` | Cube comparison below four times depth. | `EntryBase.open_window`, `EntryBase.first_A` | Proved |
| Pivot17 | `WittCarryAtlas.Ternary.EntryBase.weak_B` | Sixth power below eight times depth. | `EntryBase.second_B` | Proved |
| Pivot17 | `WittCarryAtlas.Ternary.EntryBase.enter17` | Transition from 18/17 for either pair of units. | `EntryBase.open_step`, `stateR.band_step` | Proved |
| Pivot17 | `WittCarryAtlas.Ternary.EntryBase.pivot_R` | Residual through the strict pivot precision. | `EntryBase.weak_A`, `EntryBase.weak_B`, `Van.raise` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.seed17` | Equal-sign input. | `pivot17`, `entryTwo` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.control17` | Unequal-sign input. | `pivot17`, `entryTwo` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.seed17_data` | Signed degree 3699 and excess 27. | `pivot_data`, `EntryBase.enter17`, `EntryBase.pivot_R` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.control17_data` | Excess zero at the control. | `pivot_data`, `EntryBase.enter17`, `At17.R_edge` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.signed_witness` | Degree 63585 and J of 5265. | `seed17_data`, `At17.survives` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.control_witness` | Degree 63504 and J of 5184. | `control17_data`, `At17.survives` | Proved |
| Witness17 | `WittCarryAtlas.Ternary.witness_digits` | Explicit digit strings for b equal to minus one. | `end17`, `seed17`, `control17` | Proved |

### 08.6d · Infinite signed cancellation

For a pair of units the residual cubes below $48d+2e$. Thus $r'=3r$ for $27r<7d$. For $0tt0ti$ the residual agrees with $-tR^9(B^9+A^{17})^9$ below $288d+12e$. The latter window needs no sign hypothesis. Equal signs and $27r<14d$ give $r'=9r$. All mixed sequences from the certified seed stay in both ranges. With n long blocks the completed crossing has weight $4+1/(16\cdot2^n)$ and discrepancy sign $b(-1)^n$.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Return17 | `WittCarryAtlas.Ternary.six17` | The six-digit operation. | `repeatAt`, `entryTwo` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.pair_step` | Both orders triple and signs persist. | `stateR.band_step` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.pair_R` | Strict residual comparison under a pair. | `Safe.unit_cube`, `Van.raise` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.pair_exact` | Triple the excess and preserve its sign. | `At17.pair_step`, `At17.pair_R`, `First.read_R` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.six_step` | Orders 18d,34d and both signs equal minus the repeated digit. | `EntryBase.repeat_step`, `EntryBase.enter17` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.six_R` | Factored residual without a sign assumption. | `EntryBase.repeat_z`, `EntryBase.pivot_R`, `EntryBase.weak_B` | Proved |
| Return17 | `WittCarryAtlas.Ternary.At17.six_exact` | Ninefold excess and signed coefficient under the strict bound. | `At17.six_R`, `At17.six_step`, `At17.R_first` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Move17` | Choice of operation and two signs. | `Bool` | Proved |
| Family17 | `WittCarryAtlas.Ternary.digit17` | Boolean encoding of units. | `ZMod` | Proved |
| Family17 | `WittCarryAtlas.Ternary.block17` | Encode an operation. | `Move17`, `digit17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.input17` | Concatenation after the equal-sign seed. | `seed17`, `block17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.halves17` | Number of long moves. | `Move17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Run17` | Inductive depth, excess and sign invariant. | `At17`, `sign17`, `excess17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Run17.small` | Uniform threshold bound. | `Run17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Run17.pair` | Pair preserves invariant at n. | `At17.pair_exact`, `At17.pair_step` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Run17.six` | Long move increments n. | `At17.six_exact`, `At17.six_step` | Proved |
| Family17 | `WittCarryAtlas.Ternary.digit17_ne` | Encoded signs are units. | `digit17` | Proved |
| Family17 | `WittCarryAtlas.Ternary.family17` | Arbitrary mixtures from the certified seed. | `seed17_data`, `Run17.pair`, `Run17.six` | Proved |
| Family17 | `WittCarryAtlas.Ternary.Run17.finish` | Completed crossing, signed discrepancy and rational weight. | `At17.end_orders`, `At17.survives`, `First.disc_read` | Proved |
| Family17 | `WittCarryAtlas.Ternary.weight_to_four` | Uniform convergence from above in the long move count. | `family17`, `Run17.finish` | Proved |
| Family17 | `WittCarryAtlas.Ternary.every_weight17` | Every n and both final signs are attained. | `family17`, `Run17.finish` | Proved |

### 08.6e · Counting by length, weight and sign

A pair begins with a unit and a six-digit block begins with zero. This uniquely decodes arbitrary mixtures. Among constructions with m moves of which n are long, there are $\binom{m}{n}4^m$ distinct completed words per final sign at length $20+2m+4n$. Both signs occur equally often. The sign of D is the first sign times $(-1)^n$. This counts the constructed words only.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Counts17 | `WittCarryAtlas.Ternary.parse17` | Unique decoding, even with variable block lengths. | `block17`, `digit17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.Plan17` | Long positions and two independent signs per move. | `Finset` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.moves17` | Encode any choice of positions and signs. | `Plan17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.moves17_inj` | Different plans give different moves. | `moves17`, `List.ofFn_inj` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.moves17_count` | Number of long moves equals the subset size. | `halves17`, `moves17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.moves17_all` | Every list of moves has a plan. | `moves17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.input_length17` | Length before the final nine digits. | `input17`, `block17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.entry17` | Completed word at a given sign. | `moves17`, `input17`, `end17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.entry17_inj` | Injective at each fixed sign. | `parse17`, `moves17_inj` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.entries17` | Completed words at fixed move counts and sign. | `entry17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.entries17_card` | Binomial count per sign. | `entry17_inj`, `Finset.card_powersetCard` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.mem_entries17` | Exact list characterization. | `moves17_count`, `moves17_all` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.entries17_spec` | Length, crossing, signs and weight. | `family17`, `Run17.finish`, `input_length17` | Proved |
| Counts17 | `WittCarryAtlas.Ternary.signed_count17` | Disjoint signed sets and combined count. | `entries17_card`, `entries17_spec` | Proved |

## Milestone 08.7 results

### 08.7a · Sharp windows

At $9e=17d$ a pair of units agrees with the polynomial model below degrees $\lceil9d/2\rceil$ and $4e$. These are weights $81/2$ and 68 in units of $d/9$. There is no residual or sign hypothesis.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Sharp17 | `WittCarryAtlas.Ternary.modA17` | First model coordinate including the fourth power. | `Polynomial.C` | Proved |
| Sharp17 | `WittCarryAtlas.Ternary.modB17` | Second model coordinate including the sixth power. | `Polynomial.C` | Proved |
| Sharp17 | `WittCarryAtlas.Ternary.At17.scale` | Positive integral scale for weights 9 and 17. | `depth_pos`, `At17` | Proved |
| Sharp17 | `WittCarryAtlas.Ternary.At17.sharp` | Both strict windows for all unit pairs. | `Safe.aux_window`, `unit_terms`, `Safe.unit_cube`, `stateR.band_step` | Proved |

### 08.7b · Derivative obstruction

For any initial polynomials with orders 9 and 17, one pair gives first derivative order 33. Subsequent pairs keep the gap from $13\cdot3^n$ equal to six. The residual derivative has order $157\cdot3^n-6$, so the residual has a nonzero coefficient one degree later. This gives an upper bound on its order, not an equality. Steps are stored newest first.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Model17 | `WittCarryAtlas.Ternary.model17` | Iterate the exact pair polynomials. | `modA17`, `modB17` | Proved |
| Model17 | `WittCarryAtlas.Ternary.res17` | Residual of polynomial coordinates. | `Polynomial` | Proved |
| Model17 | `WittCarryAtlas.Ternary.First.plus_high` | Preserve a first coefficient past a strict error. | `First.congr` | Proved |
| Model17 | `WittCarryAtlas.Ternary.model17_step` | Signed orders triple. | `First.pow`, `First.congr` | Proved |
| Model17 | `WittCarryAtlas.Ternary.derivative_modB17` | The derivative of the second coordinate vanishes. | `derivative_pow` | Proved |
| Model17 | `WittCarryAtlas.Ternary.derivative_modA17` | Full first-coordinate chain rule. | `derivative_mul`, `derivative_pow` | Proved |
| Model17 | `WittCarryAtlas.Ternary.derivative_model_cube` | Simplification when the derivative of the second coordinate vanishes. | `derivative_modA17` | Proved |
| Model17 | `WittCarryAtlas.Ternary.derivative_res17` | Residual derivative in characteristic three. | `derivative_pow` | Proved |
| Model17 | `WittCarryAtlas.Ternary.derivative_obstruct` | The next coefficient is nonzero. | `coeff_derivative` | Proved |
| Model17 | `WittCarryAtlas.Ternary.Primitive17` | Exact derivative gap at integral scale k. | `First` | Proved |
| Model17 | `WittCarryAtlas.Ternary.Primitive17.step` | One pair preserves the gap. | `derivative_model_cube`, `model17_step` | Proved |
| Model17 | `WittCarryAtlas.Ternary.Primitive17.iterate` | All unit pairs preserve it. | `Primitive17.step` | Proved |
| Model17 | `WittCarryAtlas.Ternary.Primitive17.orders` | Both derivative orders and residual obstruction. | `derivative_res17`, `derivative_obstruct` | Proved |
| Model17 | `WittCarryAtlas.Ternary.first_X17` | Signed monomial order. | `coeff_X_pow` | Proved |
| Model17 | `WittCarryAtlas.Ternary.primitive_start` | First pair starts gap six for any orders 9,17. | `derivative_modA17`, `model17_step` | Proved |
| Model17 | `WittCarryAtlas.Ternary.model17_positive` | Exact invariant at every positive pair length. | `primitive_start`, `Primitive17.step` | Proved |
| Model17 | `WittCarryAtlas.Ternary.model17_exact` | Two exact derivative orders and explicit surviving coefficient. | `model17_positive`, `Primitive17.orders` | Proved |

### 08.7c · Universal isolation on safe runs

The Bézout representative of $h^8/a^{15}$ gives an order-k polynomial t for $d=9k$, with $A=t^9$ below $13k$ and $B=t^{17}$ below $22k$ whenever $9o(R)\ge157d$. These precisions triple at each pair. After n positive pairs, $9o(R')+5d\le157d'$ and $d'=3^n d$. Every later position of ratio 17/9 in the same uninterrupted run is an even distance away. The theorem allows the initial violation. Natural orders use the universal nonvanishing of R.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Parameter17 | `WittCarryAtlas.Ternary.First.factor17` | Split off the leading monomial. | `X_pow_dvd_iff` | Proved |
| Parameter17 | `WittCarryAtlas.Ternary.First.subst17` | Exact order and sign under positive-order substitution. | `First.factor17`, `eval_comp` | Proved |
| Parameter17 | `WittCarryAtlas.Ternary.First.cancel17` | Cancel a known finite order from a product bound. | `trailingDegree_mul` | Proved |
| Parameter17 | `WittCarryAtlas.Ternary.First.divide17` | Finite polynomial division to arbitrary precision. | `First.factor17`, `irreducible_X` | Proved |
| Parameter17 | `WittCarryAtlas.Ternary.parameter17` | Construct both approximations from the high residual. | `First.divide17`, `First.cancel17`, `Van.cube` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.pairs17` | Genuine word continuation in reverse pair order. | `unitPair` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.pairs17_all` | Every nonempty even unit suffix is covered. | `middle_of_even`, `middle_spec` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17` | Polynomial model comparison at scale k. | `At17`, `Van` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17.bounds` | Extract coordinate bounds. | `Tracks17` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17.step` | Both precisions triple. | `At17.sharp`, `At17.pair_step` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17.residual` | Residual comparison below 157k. | `Van.raise`, `Tracks17.bounds` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17.iterate` | Transport all polynomial substitutions over unit pairs. | `Tracks17.step`, `model17` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.Tracks17.detect` | A surviving coefficient bounds the genuine order. | `First.subst17`, `Tracks17.residual` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.At17.isolated_pairs` | Quantitative gap for any positive number of pairs. | `parameter17`, `model17_exact`, `Tracks17.detect` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.At17.isolation` | Strict inequality for every positive even unit suffix. | `pairs17_all`, `At17.isolated_pairs` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.At17.no_second_failure` | No repeated violation at threshold 18. | `At17.isolation` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.At17.run_parity` | Same ratio forces even length along units. | `At17.pair_step`, `stateR.band_step` | Proved |
| Compare17 | `WittCarryAtlas.Ternary.At17.run_isolation` | All later positions at this ratio are strictly below threshold. | `At17.run_parity`, `At17.isolation` | Proved |

### 08.7d · Three pivot coefficients

Set $k=d/9$. The cleared numerator is $N=A^3R^3-pB^{29}-qB^{28}A^2-sB^{27}A^4$. There is exactly one triple for which its coefficients at $493k,494k,495k$ vanish. With the affine update $(p-c,q-ip,s+i+p+iq)$, $N'$ agrees with $N^3$ below $1489k$ for **any** input triple. For canonical pivots, $3o(N)<1489k$ gives $\lambda<31/81$ on all further pairs, including none. All four maps are permutations and the directed diameter is four.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| State17 | `WittCarryAtlas.Ternary.State17` | Three field coefficients. | `ZMod` | Proved |
| State17 | `WittCarryAtlas.Ternary.update17` | Affine update on coefficients. | `State17` | Proved |
| State17 | `WittCarryAtlas.Ternary.bracket17` | Factor of the cleared numerator. | `State17` | Proved |
| State17 | `WittCarryAtlas.Ternary.num17` | Cleared numerator including all three pivots. | `State17` | Proved |
| State17 | `WittCarryAtlas.Ternary.num17_factor` | Degree-54 factorization. | `num17`, `bracket17` | Proved |
| State17 | `WittCarryAtlas.Ternary.bracket17_transport` | Inner comparison below weight 112. | `Van.raise` | Proved |
| State17 | `WittCarryAtlas.Ternary.At17.num_transport` | Numerator comparison below weight 1489 for arbitrary triples. | `At17.sharp`, `bracket17_transport`, `num17_factor` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.Pivots17` | Three specified coefficients vanish. | `num17` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.At17.pivots` | Existence and uniqueness by triangular elimination. | `First.mul`, `First.pow` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.At17.pivot_update` | Equivalence for canonical states. | `At17.num_transport`, `coeff_expand` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.At17.num_first` | Exact tripling of a surviving numerator term. | `At17.num_transport` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.At17.pivot_bound` | Bound the original residual from a canonical numerator. | `Pivots17`, `R_ne_zero` | Proved |
| Pivots17 | `WittCarryAtlas.Ternary.At17.short_run` | Uniform strict bound for the short test. | `At17.pivot_bound`, `At17.num_first`, `At17.pivot_update` | Proved |
| Graph17 | `WittCarryAtlas.Ternary.update17_bijective` | Explicit inverse for all field parameters. | `update17` | Proved |
| Graph17 | `WittCarryAtlas.Ternary.near17` | Directed reachability within a bounded number of moves. | `update17` | Proved |
| Graph17 | `WittCarryAtlas.Ternary.near17_step` | One-step interpretation by unit pairs. | `near17` | Proved |
| Graph17 | `WittCarryAtlas.Ternary.diameter17` | All 27 states reachable within four moves and three can fail. | `near17` | Proved |

### 08.7e · Finite inputs, unlimited continuations

Let $k=d/9$, $a=A(w)$, $h=B(w)$ and $F=a^3R^3-p h^{29}-s h^{18}a^{21}$. In these declarations the argument named q denotes the **last** coefficient s. The middle model coefficient is zero. Assume $o(R^3)\ge466k$. For $0<j<12k$, if $o(F)=486k+j$ and $k\nmid 3^n j$ for every n, then all pair extensions satisfy $\lambda_n\le j/(27k)<4/9$. If $o(F)\ge498k$, the strict bound holds for every positive number of pairs and also at the start when $(p,s)\ne(0,0)$. Van includes the zero polynomial. Below the initial threshold $\lambda<7/27$, the earlier exact law iterates independently.

The proof uses cubed coordinates with model $X^{27}+pX^{34}+sX^{36}, X^{51}$. The substitution parameter is a truncated polynomial representative of $h^8/a^{15}$. All exponents are integral. The eight exhausted cases and 4,152 other entries are computations, not hypotheses discharged by Lean.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| FineParameter17 | `WittCarryAtlas.Ternary.fine17` | Long numerator with the corrected last monomial. | `Polynomial.C` | Proved |
| FineParameter17 | `WittCarryAtlas.Ternary.startFine17` | Cubed first model coordinate. | `Polynomial.X` | Proved |
| FineParameter17 | `WittCarryAtlas.Ternary.fine_parameter` | Construct the weak initial comparison. | `First.divide17`, `First.cancel17` | Proved |
| FineParameter17 | `WittCarryAtlas.Ternary.fine_window` | Identify the numerator error below weight 498. | `Van.raise`, `Van.frob` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.Error17` | Exact error below cutoff or inclusive lower bound. | `Van` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.Error17.transfer` | Transport through a sufficiently precise comparison. | `Van.perturb` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.Error17.cube` | Triple the precision and error index. | `First.pow` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.FineTrack` | Two cubed comparison windows with a possible first error. | `At17`, `Error17` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.FineTrack.step` | Exact propagation through one pair. | `At17.sharp`, `Error17.transfer` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.FineTrack.iterate` | Propagation for all finite pair lists. | `FineTrack.step`, `model17` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.FineTrack.residual` | First error of the cubed discrepancy. | `Error17.transfer`, `Van.raise` | Proved |
| FineTransport17 | `WittCarryAtlas.Ternary.At17.fine_track` | Initialize tracking from the long numerator alone. | `fine_parameter`, `fine_window` | Proved |
| FineModel17 | `WittCarryAtlas.Ternary.primitive_fine` | Nonzero first parameter gives derivative gap six. | `Primitive17`, `derivative_X_pow` | Proved |
| FineModel17 | `WittCarryAtlas.Ternary.model17_cube` | Model commutes with cubing. | `model17`, `cube_const` | Proved |
| FineModel17 | `WittCarryAtlas.Ternary.res17_cube` | Cubing commutes with model discrepancy. | `model17_cube` | Proved |
| FineModel17 | `WittCarryAtlas.Ternary.fine_survives` | A coefficient survives below weight 471 at the current scale. | `primitive_fine`, `Primitive17.iterate`, `model17_positive`, `res17_cube` | Proved |
| FineTest17 | `WittCarryAtlas.Ternary.Error17.nonmultiple` | Exclude equality of orders by divisibility. | `First.subst17`, `R_ne_zero` | Proved |
| FineTest17 | `WittCarryAtlas.Ternary.Error17.detect` | Survival at the exhausted cutoff. | `First.subst17`, `R_ne_zero` | Proved |
| FineTest17 | `WittCarryAtlas.Ternary.At17.fine_error` | Nontriadic test with quantitative bound for all continuations. | `At17.fine_track`, `FineTrack.iterate`, `FineTrack.residual`, `Error17.nonmultiple` | Proved |
| FineTest17 | `WittCarryAtlas.Ternary.At17.fine_complete` | Long cutoff with no early error. | `At17.fine_track`, `FineTrack.residual`, `fine_survives`, `Error17.detect` | Proved |
| FineTest17 | `WittCarryAtlas.Ternary.At17.low_run` | Exact preservation below the low threshold. | `At17.pair_exact`, `At17.pair_step` | Proved |

## Milestone 09 results

### 09.1 · Scalar precision for primes at least five

For positive r the valuation budget $\lfloor\log_p(k-1)\rfloor+v_p(k)<r$ holds up to and including $2^{r+1}$, with Lean's convention $\log_p(0)=0$. Thus $p^r\nmid jk$ for $1\le j<k$. Each normalized product differs from one by an element of $pk\mathbb Z_{(p)}$. This permits division by k even at multiples of p. The product identity imported from 05.2 has arbitrary natural N and no ternary hypothesis.

For any integer representative b, successive divided powers agree in this range. For an integral response lift whose reduction has order at least m, substitution gives agreement through every $N<(2^{r+1}+1)m$. The newest term $F_0-F_1$ has a separate integral quadratic representative through every $N<3m$. Its reduction is u for a zero digit and $u^2/(2b)$ otherwise.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| DoublingBounds | `WittCarryAtlas.Witt.doubling_gap` | Strict gap between the power cutoffs. | `pow_lt_pow_left₀` | Proved |
| DoublingBounds | `WittCarryAtlas.Witt.valuation_odd` | Logarithm and valuation bound at odd row index. | `padicValNat_le_nat_log` | Proved |
| DoublingBounds | `WittCarryAtlas.Witt.valuation_even` | Even row bound excluding simultaneous equality. | `Nat.pow_dvd_iff_le_padicValNat` | Proved |
| DoublingBounds | `WittCarryAtlas.Witt.valuation_budget` | Combined strict bound including k equal to one. | `valuation_even`, `valuation_odd` | Proved |
| DoublingBounds | `WittCarryAtlas.Witt.product_not_dvd` | Joint denominator jk has valuation below r. | `valuation_budget`, `padicValNat.mul` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.carryF_scalar` | Rational polynomial formula at a constant lift. | `carryF` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_constant` | No constant term. | `carryF_scalar` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_choose` | Normalized binomial coefficient at every positive exponent. | `Nat.add_one_mul_choose_eq` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.unit_power_gap` | Congruence modulo p to the power r plus one after removing k powers. | `pow_lift_dvd`, `ZMod.pow_card` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.product_precision` | Error divisible by pk in the local ring. | `product_not_dvd`, `prod_precision` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_approx` | Rational comparison after dividing by k. | `product_precision`, `scalar_choose`, `Ternary.scalarProduct_eq` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_unit` | Successive coefficients for a unit lift. | `unit_power_gap`, `scalar_approx` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_zero` | Exact vanishing for the literal zero digit. | `doubling_gap` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_window` | All digit lifts and the inclusive upper endpoint. | `scalar_unit`, `scalar_zero`, `carryF_congr` | Proved |
| PrimeScalar | `WittCarryAtlas.Witt.scalar_substitute` | Transfer through arbitrary integral response representatives. | `scalar_window`, `AgreeThrough.comp_zeroLift`, `carryF_congr` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.quadraticLift` | Integral representative of the newest correction. | `Polynomial.C` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.quadratic_scalar` | Degree-two comparison before substitution. | `scalar_choose` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.quadratic_substitute` | Comparison through any N strictly below 3m. | `quadratic_scalar`, `AgreeThrough.comp_zeroLift` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.two_unit` | Two is nonzero in the field. | `ZMod.natCast_eq_zero_iff` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.quadratic_reduce` | Explicit reduced linear or quadratic response. | `ZMod.pow_card_sub_one_eq_one`, `two_unit` | Proved |
| QuadraticCarry | `WittCarryAtlas.Witt.AgreeThrough.reduced` | Transfer agreement of integral polynomials to field coefficients. | `negligible_int` | Proved |

### 09.2 · Doubling and uniform first coefficients

For every prime $p\ge5$, put $n=m-2$ for a vector of length $m\ge2$. Write $k$ for the number of nonzero interior digits. With nonzero initial digit, the response at index $n+1$ has order $2^k$. Its coefficient at that degree starts at $-1$, stays fixed at a zero and changes from $a$ to $a^2/(2b)$ at a unit $b$. These are coefficients at the **lowest** surviving exponent. The proof of response_doubling allows arbitrary polynomial coordinates from the readout index onward. A zero initial coordinate gives zero response at every positive index for any prime and commutative coefficient ring.

The simultaneous induction keeps row $r>0$ negligible through $2^r d$ inclusive. The next response agrees through $2d$ with the linear or quadratic expression. This avoids imposing any order condition on the unreduced integer lifts.

| Population of genuine inputs | Count |
|---|---:|
| One coordinate, response $X$ | $p$ |
| Silent at length $n+2$ | $p^{n+1}$ |
| Order $2^k$ | $p(p-1)\binom nk(p-1)^k$ |
| Order one and coefficient $z$ | $p(p-1)$ for $z=-1$, otherwise zero |
| Order $2^k$, $k>0$, fixed $z\ne0$ | $p\binom nk(p-1)^k$ |
| Normalized interiors, same positive k and fixed z | $\binom nk(p-1)^{k-1}$ |

The positive-support signatures use $k+1$ to avoid truncated subtraction. Fixing the prefix before the last unit and the trailing zeros gives a bijection from that unit to the first coefficient. The field inverse formula works even though squaring by itself need not be injective.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| DoublingRows | `WittCarryAtlas.Witt.digitRow` | Carry row of an integral Witt input. | `carryRow`, `response` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.reducedResponse` | Response reduced to the prime field. | `reducePoly`, `response` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.HighRows` | All positive rows vanish modulo p through the scaled depth. | `digitRow`, `AgreeThrough` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.digitRow_zero` | The head equals the rational image of the response. | `residual_head` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.digitRow_next` | Exact update without a lift error. | `carryRow_error`, `residual_head` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.HighRows.initial` | Scaled bounds after any constant initial digit. | `digitRow_next`, `doubling_gap`, `scalar_window` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.HighRows.next` | Preservation at every new scale up to twice the old one. | `digitRow_next`, `scalar_substitute` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.HighRows.quadratic` | Genuine response comparison through twice the depth. | `digitRow_zero`, `digitRow_next`, `quadratic_substitute`, `quadratic_reduce`, `AgreeThrough.reduced` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.initial_response` | Nonzero first digit gives depth one and coefficient minus one. | `residual_head`, `scalar_choose`, `ZMod.pow_card_sub_one_eq_one` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.digitFactor` | Order multiplier of a digit. | `ite` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.nextLow` | First coefficient update. | `ite` | Proved |
| DoublingRows | `WittCarryAtlas.Witt.HighRows.propagate` | Joint induction step for order, coefficient and rows. | `HighRows.quadratic`, `HighRows.next`, `coeff_mul_of_order_ge` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.nonzeroDigits` | Number of nonzero interior digits. | `List.filter` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.firstValue` | First coefficient starting at minus one. | `nextLow`, `List.foldl` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.digits_snoc` | Support size after one digit. | `nonzeroDigits` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.firstValue_snoc` | Coefficient after one digit. | `firstValue` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.response_doubling` | Genuine first term with arbitrary nonzero initial digit and unrestricted terminal and tail. | `HighRows.initial`, `initial_response`, `HighRows.propagate`, `map_response`, `response_congr` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.response_silent` | Zero initial coordinate gives no positive-index response over any commutative ring. | `coeff_add_of_disjoint` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.doubling` | Exact normalized order and trailing coefficient. | `response_doubling` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.firstValue_ne` | The iterated coefficient never vanishes. | `doubling`, `A_ne_zero` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.doubling_zero` | Zero preserves both leading data. | `doubling`, `digits_snoc`, `firstValue_snoc` | Proved |
| DoublingLaw | `WittCarryAtlas.Witt.doubling_nonzero` | Nonzero digit doubles depth and divides the square by twice the digit. | `doubling`, `digits_snoc`, `firstValue_snoc` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.interiors` | Finite enumeration by length. | `Finset.image` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.mem_interiors` | Exact membership characterization. | `interiors` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.sum_interiors` | Disjoint decomposition by the final digit. | `List.append_inj'`, `Finset.sum_product` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.interiors_card` | All interiors counted once. | `sum_interiors`, `ZMod.card` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.sum_zero_units` | Split a field sum at zero. | `Finset.add_sum_erase` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.support_count` | Binomial count for each support size. | `sum_interiors`, `sum_zero_units`, `digits_snoc` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.nextLow_iff` | Invert the last unit for a nonzero target. | `nextLow`, `two_unit` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.firstValue_step_count` | One unit contributes for each shorter prefix of the right size. | `nextLow_iff`, `firstValue_ne` | Proved |
| DigitCounts | `WittCarryAtlas.Witt.firstValue_count` | Uniform interior counts at positive support. | `firstValue_step_count`, `support_count` | Proved |
| Population | `WittCarryAtlas.Witt.DigitWord` | Initial digit, interior and terminal digit. | `Prod` | Proved |
| Population | `WittCarryAtlas.Witt.digitWords` | Full enumeration including endpoints. | `interiors` | Proved |
| Population | `WittCarryAtlas.Witt.mem_digitWords` | Membership requires only the prescribed interior length. | `mem_interiors` | Proved |
| Population | `WittCarryAtlas.Witt.readWord` | Genuine response of the zero-padded full input. | `response` | Proved |
| Population | `WittCarryAtlas.Witt.readWord_silent` | Zero initial digit is silent. | `response_silent` | Proved |
| Population | `WittCarryAtlas.Witt.readWord_active` | Exact first term for any active vector. | `response_doubling` | Proved |
| Population | `WittCarryAtlas.Witt.readWord_zero_iff` | Exact characterization of silence. | `readWord_active`, `readWord_silent` | Proved |
| Population | `WittCarryAtlas.Witt.readWord_order_iff` | Finite power-of-two order test. | `readWord_active`, `readWord_silent` | Proved |
| Population | `WittCarryAtlas.Witt.readWord_signed_iff` | Joint test for order and coefficient. | `readWord_order_iff`, `readWord_active` | Proved |
| Population | `WittCarryAtlas.Witt.active_population` | Factor out the initial and terminal multiplicities. | `sum_zero_units`, `Finset.sum_product` | Proved |
| Population | `WittCarryAtlas.Witt.order_population` | Exact full-vector count at every power of two. | `active_population`, `readWord_order_iff`, `support_count` | Proved |
| Population | `WittCarryAtlas.Witt.signed_population` | Count at positive support for any fixed nonzero coefficient. | `active_population`, `readWord_signed_iff`, `firstValue_count` | Proved |
| Population | `WittCarryAtlas.Witt.firstValue_no_units` | Empty support gives coefficient minus one. | `digits_snoc`, `firstValue_snoc` | Proved |
| Population | `WittCarryAtlas.Witt.unit_order_population` | Exact coefficient counts at order one. | `firstValue_no_units`, `readWord_order_iff`, `order_population` | Proved |
| Population | `WittCarryAtlas.Witt.silent_population` | Exact full-vector count at infinite order. | `readWord_zero_iff`, `interiors_card` | Proved |
| Population | `WittCarryAtlas.Witt.single_population` | Every one-digit input has response X. | `response_at_zero`, `ZMod.card` | Proved |
| Population | `WittCarryAtlas.Witt.normalized_signed_population` | Joint order and coefficient counts for normalized words. | `doubling`, `firstValue_count` | Proved |
| Population | `WittCarryAtlas.Witt.last_unit_iff` | Unique last unit even with arbitrary trailing zeros. | `doubling_zero`, `doubling`, `nextLow_iff` | Proved |

### 09.3a · Binary branches and the cubic obstruction

[Binary notes](../foundations/binary-witt-notes.md). All inputs here have prime two. For a normalized parent $w$ and child responses $v_0,v_1$, the exact identities are $v_1=B(w)$ and $v_0+v_1=A(w)$. Both drop to $e$ when $e<d$. At equality the zero child rises and the one child stays. For $e>d$ the one child rises and the zero child stays. The finite positive bounds of 04f apply to every one of these orders.

For all lengths the first four coefficients (degrees zero through three) agree with a seven-state table. The invariant is on the normalized rational ghosts of the integral difference row. Rows from index two onward are negligible through degree three. Row one is stored doubled and tested modulo four. The differences of divided powers at indices zero and one are checked after clearing denominators two and four, respectively. The finite checks use kernel reduction, with no graph or CSV inputs. The induction proves the table on every word.

The normalized order is one exactly on all-zero interiors. It is three exactly on the interior $[1]$. In full inputs of length at least two this requires initial digit one, interior $[1]$ and either terminal digit. A zero initial digit is silent and has infinite order. At length one the response is $X$ by 09.2.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Branches | `WittCarryAtlas.Binary.first_carry` | First binary Teichmüller carry over any commutative ring. | `ghostComponent_teichmuller`, `map_response` | Proved |
| Branches | `WittCarryAtlas.Binary.bit` | Exhaustion of binary digits. | `CharTwo.natCast_cases` | Proved |
| Branches | `WittCarryAtlas.Binary.active_top` | The highest coefficient is one at degree two to the readout index minus one. | `A_top` | Proved |
| Branches | `WittCarryAtlas.Binary.child_one` | The one child reads the second response. | `U_append_digit`, `first_carry` | Proved |
| Branches | `WittCarryAtlas.Binary.siblings` | Sum of both children equals the parent. | `child_one`, `B` | Proved |
| Branches | `WittCarryAtlas.Binary.sibling_coeff` | Coefficient equality exactly at a vanishing parent coefficient. | `siblings` | Proved |
| Branches | `WittCarryAtlas.Binary.branch_orders` | Complete order trichotomy for active siblings. | `child_one`, `d_append_zero_of_ne`, `d_append_zero_gt_iff`, `d_eq_natTrailingDegree`, `bit` | Proved |
| Branches | `WittCarryAtlas.Binary.full_active` | Terminal digit independence on every full active input. | `response_congr` | Proved |
| Branches | `WittCarryAtlas.Binary.full_silent_iff` | Exact characterization of silent inputs of length at least two. | `full_active`, `readWord_silent`, `A_ne_zero` | Proved |
| Precision | `WittCarryAtlas.Binary.high_scalar` | Binary scalar agreement through degree three for row index at least two and canonical bit lifts. | `scalar_choose`, `Nat.add_one_mul_choose_eq` | Proved |
| Precision | `WittCarryAtlas.Binary.high_carry` | Transfer through integral substitutions with zero constant coefficient. | `high_scalar`, `AgreeThrough.comp`, `carryF_comp` | Proved |
| CubicTable | `WittCarryAtlas.Binary.jet` | Integer representatives for the four response coefficients. | `Fin` | Proved |
| CubicTable | `WittCarryAtlas.Binary.twiceAux` | Doubled auxiliary row representatives. | `Fin` | Proved |
| CubicTable | `WittCarryAtlas.Binary.step` | Seven-state transition on a bit. | `Fin` | Proved |
| CubicTable | `WittCarryAtlas.Binary.squares` | Repeated squaring of coefficient lists. | `Certificates.conv` | Proved |
| CubicTable | `WittCarryAtlas.Binary.squares_coeff` | Coefficient correctness at arbitrary finite precision. | `Certificates.conv_coeff` | Proved |
| CubicTable | `WittCarryAtlas.Binary.numerator` | Cleared scalar carry numerator. | `squares` | Proved |
| CubicTable | `WittCarryAtlas.Binary.correction` | Cleared difference of successive carries. | `numerator` | Proved |
| CubicTable | `WittCarryAtlas.Binary.correction_coeff` | Exact rational value of a correction coefficient. | `squares_coeff`, `scaled` | Proved |
| CubicTable | `WittCarryAtlas.Binary.table_step` | Integer congruences for every state, digit and degree up to three. | `correction`, `step`, `twiceAux`, `jet` | Proved |
| CubicTable | `WittCarryAtlas.Binary.table_initial` | Integer congruences for the empty word. | `correction`, `jet`, `twiceAux` | Proved |
| CubicTable | `WittCarryAtlas.Binary.jet_bit` | The response representatives are bits. | `jet` | Proved |
| CubicRows | `WittCarryAtlas.Binary.forecast` | Rational predicted coefficients including the half-integral row. | `jet`, `twiceAux` | Proved |
| CubicRows | `WittCarryAtlas.Binary.tracks` | Agreement with all normalized rows up to degree three. | `forecast`, `normalized` | Proved |
| CubicRows | `WittCarryAtlas.Binary.tracks_empty` | Initial agreement for genuine lifts. | `normalized_empty`, `table_initial`, `high_scalar`, `correction_coeff` | Proved |
| CubicRows | `WittCarryAtlas.Binary.tracks_coeff` | Recover the reduced response from the head. | `normalized_zero`, `row_zero`, `negligible_int` | Proved |
| CubicRows | `WittCarryAtlas.Binary.tracks_step` | Preservation of every row by a canonical digit lift. | `normalized_append`, `tracks_coeff`, `carryF_congr`, `high_carry`, `correction_coeff`, `table_step` | Proved |
| CubicRows | `WittCarryAtlas.Binary.state` | Run the table in interior digit order. | `step`, `List.foldl` | Proved |
| CubicRows | `WittCarryAtlas.Binary.state_append` | Transition at the right endpoint. | `state` | Proved |
| CubicRows | `WittCarryAtlas.Binary.cubic_coeff` | Exact genuine response coefficients at degrees zero through three. | `tracks_empty`, `tracks_step`, `tracks_coeff`, `reduce_integralSuffix` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_test` | Finite order test through three. | `cubic_coeff`, `hasOrder_iff` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_one_state` | States zero and one give exactly order one. | `order_test` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_two_state` | States four and five give exactly order two. | `order_test` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_three_state` | Only state two gives order three. | `order_test` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.empty_state` | State zero occurs only for the empty interior. | `state_append` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_one` | The normalized order is one exactly at empty support. | `order_one_state`, `state_append`, `digits_snoc` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.order_three` | Exact unique normalized interior at order three. | `order_three_state`, `state_append`, `empty_state` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.full_order_three` | Exact order three criterion for arbitrary endpoint digits. | `full_active`, `readWord_silent`, `order_three` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.no_three` | Exclusion for all interiors of length at least two. | `order_three` | Proved |
| SmallOrders | `WittCarryAtlas.Binary.three_drops` | Both children of the order-three parent have order two. | `order_three`, `order_two_state` | Proved |

### 09.3b · Binary populations and persistence

Write $n$ for the number of interior digits, so the vector length is $n+2$. Order two occurs precisely on an interior $0^a 1 b 0^c$, with $b$ arbitrary. There are $2\max(n-1,0)$ normalized words and $4\max(n-1,0)$ full vectors. At order one the full count is two. At order three it is two for $n=1$ and zero otherwise. The silent count is $2^{n+1}$. For any finite selection of normalized parents the numbers of rising and unchanged branches coincide. Each such branch admits two terminal digits.

There are two states with no terms through degree three. From state 3, the word ends at its first unit and both children have order two. State 6 stays above three on every continuation. These statements hold without a depth cutoff. The distribution of larger orders in the [CSV](../foundations/binary-witt-families.csv) remains a finite computation.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Counts | `WittCarryAtlas.Binary.split_sum` | Decompose the interior sum into two branches. | `sum_interiors`, `bit` | Proved |
| Counts | `WittCarryAtlas.Binary.first_count` | One normalized word of order one per length. | `order_one`, `support_count` | Proved |
| Counts | `WittCarryAtlas.Binary.first_unit_count` | One word ending at its first unit per positive interior length. | `first_count`, `split_sum`, `state_append` | Proved |
| Counts | `WittCarryAtlas.Binary.second_count` | Two normalized words per possible first-unit position with a successor. | `order_two_state`, `first_unit_count`, `split_sum` | Proved |
| Counts | `WittCarryAtlas.Binary.third_count` | One normalized word at order three only for length-one interiors. | `order_three`, `mem_interiors` | Proved |
| Counts | `WittCarryAtlas.Binary.full_count` | Factor out the terminal digit at every finite order. | `active_population`, `full_active`, `readWord_silent` | Proved |
| Counts | `WittCarryAtlas.Binary.small_populations` | Full counts for orders one through three. | `full_count`, `first_count`, `second_count`, `third_count` | Proved |
| Counts | `WittCarryAtlas.Binary.silent_count` | All silent vectors counted at every length from two onward. | `full_silent_iff`, `interiors_card` | Proved |
| Counts | `WittCarryAtlas.Binary.balanced` | Rising and unchanged branch counts coincide on every finite parent selection. | `branch_orders`, `bit` | Proved |
| Counts | `WittCarryAtlas.Binary.first_unit_iff` | States two and three characterize an interior ending at its first unit. | `state_append`, `order_one` | Proved |
| Counts | `WittCarryAtlas.Binary.order_two_append` | Exact update of membership in order two. | `order_two_state`, `state_append` | Proved |
| Counts | `WittCarryAtlas.Binary.order_two` | Characterization by a single free digit immediately after the first unit and zeros elsewhere. | `order_two_append`, `first_unit_iff` | Proved |
| Counts | `WittCarryAtlas.Binary.high_state` | States three and six characterize orders above three. | `cubic_coeff`, `lt_order_iff` | Proved |
| Counts | `WittCarryAtlas.Binary.high_dichotomy` | Both children drop to two or all descendants remain above three. | `high_state`, `first_unit_iff`, `order_two_append`, `state_append` | Proved |

## Milestone 10.1 results

### 10.1a · Input conditions and endpoint

For the [rational blocks](../ratios/rational/rational-witt.md), the existing regular state theorem gives the signed odd rows, even bounds and higher windows for every unit-ending word in the interior $4d<3e,\ e<2d$. For $5d\le3e$ the trapped comparison supplies the two extra windows. Thus no independent row hypotheses are needed in the interior. At $e=2d$ require the two explicit inclusive comparisons and second sign $-1$. For 121 the witness for 12 gives $(6,12)$ and that sign, and shifting the comparisons gives cutoffs 24 and 60. No unrestricted safety assumption enters.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Admissible | `WittCarryAtlas.Ratios.Interior` | Unit-ending word in the open central range. | `unitEnd`, `depth`, `secondDepth` | Proved |
| Admissible | `WittCarryAtlas.Ratios.Admissible` | Central domain including a separately qualified endpoint. | `rowAgree`, `secondSign` | Proved |
| Admissible | `WittCarryAtlas.Ratios.Interior.admitBlock` | Every interior word qualifies. | `Admissible` | Proved |
| Admissible | `WittCarryAtlas.Ratios.Admissible.rows` | Signed odd rows, even lower bounds and upper-row comparisons. | `stateR.invariants` | Proved |
| Admissible | `WittCarryAtlas.Ratios.Admissible.precision` | High-range comparisons with the expanded lower rows. | `trapped.rows` | Proved |
| Admissible | `WittCarryAtlas.Ratios.end_unit` | Every appended unit gives a unit ending. | `unitEnd` | Proved |
| Admissible | `WittCarryAtlas.Ratios.seed` | The interior 121. | `List` | Proved |
| Admissible | `WittCarryAtlas.Ratios.base12` | Starting witness with low sign. | `Examples.witness_12` | Proved |
| Admissible | `WittCarryAtlas.Ratios.seed_orders` | Exact seed orders and second sign. | `base12`, `stateR.three_halves` | Proved |
| Admissible | `WittCarryAtlas.Ratios.seed_admissible` | Both special endpoint comparisons. | `seed_orders`, `rowAgree.initial`, `rowAgree.shift`, `stateR.invariants` | Proved |

### 10.1b · Repetition

For every admissible input and positive k, appending (01)^k gives a stable tie of depth M. Appending 0110 to that tie gives depth τ strictly between 6M and 8M. The zero before 110 completes the requested prefix. The induction transports H = A(w0110) by V⁴(1−V) with V = A(w01), through the strict window r+4m in `Drift.transport`. The initial endpoint uses the signed repeated-digit test and gives H of order 6m even though A(w011) is delayed past 6m.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Opening | `WittCarryAtlas.Ratios.Z` | Append zero. | `List` | Proved |
| Opening | `WittCarryAtlas.Ratios.I` | Append 01. | `Z` | Proved |
| Opening | `WittCarryAtlas.Ratios.S` | Append 011. | `I` | Proved |
| Opening | `WittCarryAtlas.Ratios.Y` | Append 0110. | `S` | Proved |
| Opening | `WittCarryAtlas.Ratios.Range` | Central interval including the unqualified upper endpoint. | `unitEnd` | Proved |
| Opening | `WittCarryAtlas.Ratios.Admissible.range` | Forget endpoint data. | `Range` | Proved |
| Opening | `WittCarryAtlas.Ratios.zero_bounds` | First order and lower bound after zero above ratio one. | `error_shift_low` | Proved |
| Opening | `WittCarryAtlas.Ratios.zero_aux` | Signed third response after zero up to ratio two. | `zero_cost_low` | Proved |
| Opening | `WittCarryAtlas.Ratios.short_A` | Signed first response after 011 throughout the open interval (1,2). | `zero_aux`, `repeat_with_square` | Proved |
| Opening | `WittCarryAtlas.Ratios.Range.start` | 01 produces a signed tie. | `stateR.short_open` | Proved |
| Opening | `WittCarryAtlas.Ratios.Range.next` | 01 stays in range. | `Range.start` | Proved |
| Opening | `WittCarryAtlas.Ratios.Range.second` | Orders and second sign after 011 including the upper endpoint. | `repeat_second` | Proved |
| Drift | `WittCarryAtlas.Ratios.zero_delta` | Zero correction window. | `zero_cost_low` | Proved |
| Drift | `WittCarryAtlas.Ratios.fourth_cube` | Compare the fourth ghost to the cube after zero. | `rowAgree` | Proved |
| Drift | `WittCarryAtlas.Ratios.Admissible.fourth` | Initial precision through 4m+3n. | `fourth_cube` | Proved |
| Drift | `WittCarryAtlas.Ratios.Range.fourth_next` | Improved fourth precision on repetition. | `fourth_cube` | Proved |
| Drift | `WittCarryAtlas.Ratios.Drift` | Third-coordinate window after 01. | `Van` | Proved |
| Drift | `WittCarryAtlas.Ratios.open_A` | Exact first coordinate after 01. | `U_append_sign` | Proved |
| Drift | `WittCarryAtlas.Ratios.Range.drift` | Fourth comparison implies drift precision. | `open_A` | Proved |
| Drift | `WittCarryAtlas.Ratios.Range.shift_one` | Shifted row comparison after 01. | `rowAgree` | Proved |
| Endpoint | `WittCarryAtlas.Ratios.Admissible.endpoint_K` | Exact signed defect at the endpoint. | `rowAgree` | Proved |
| Endpoint | `WittCarryAtlas.Ratios.Admissible.endpoint_pair` | Strict endpoint cancellation. | `Admissible.endpoint_K`, `repeat_gt_iff` | Proved |
| Endpoint | `WittCarryAtlas.Ratios.Admissible.initial_Y` | Initial 0110 depth is 3n. | `short_A`, `Admissible.endpoint_pair` | Proved |
| Factor | `WittCarryAtlas.Ratios.three_zero` | Characteristic three in the polynomial ring. | `CharP` | Proved |
| Factor | `WittCarryAtlas.Ratios.core` | Low-degree polynomial for 0110. | `Polynomial` | Proved |
| Factor | `WittCarryAtlas.Ratios.factor_core` | Factored transport of the low terms. | `core` | Proved |
| Factor | `WittCarryAtlas.Ratios.square_remainder` | Square comparison at precision 6m. | `Van` | Proved |
| Factor | `WittCarryAtlas.Ratios.factor_replace` | Replace the core by the preceding response. | `Van` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.zero_A` | Exact first coordinate after zero. | `U_append_zero` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.pair_A` | Exact first coordinate after 011. | `U_append_sign` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Range.next_drift` | Full drift window after one iteration. | `Range.fourth_next` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Range.next_aux` | Auxiliary coordinate at the next zero. | `Range.shift_one` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Drift.next_K` | Next defect through the drift precision. | `B_append_zero` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Drift.K_bound` | Uniform next defect bound. | `Drift.next_K` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Drift.last_B` | Low terms of the second response after 011. | `Drift` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Drift.last_A` | Comparison before and after the final zero. | `Drift.last_B` | Proved |
| PrefixWindow | `WittCarryAtlas.Ratios.Drift.core_window` | Core approximates 0110 below 8m. | `Drift.last_A` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Stable` | Tie with renewed comparison windows. | `Drift` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Drift.stable` | One iteration restores those windows. | `Drift.K_bound` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Drift.transport` | Factored polynomial comparison for successive 0110 responses. | `factor_core`, `factor_replace`, `Drift.core_window` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Drift.transport_depth` | Exact order increment 8m. | `Drift.transport` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Admissible.first_step` | Base of the induction including 121. | `Admissible.initial_Y`, `Drift.transport_depth` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Stable.advance` | Inductive step between stable states. | `Drift.transport_depth` | Proved |
| Repetition | `WittCarryAtlas.Ratios.stem` | Iterate 01. | `I` | Proved |
| Repetition | `WittCarryAtlas.Ratios.prefix_word` | Identify the literal repeated prefix. | `stem` | Proved |
| Repetition | `WittCarryAtlas.Ratios.M` | Doubled depth scale. | `depth` | Proved |
| Repetition | `WittCarryAtlas.Ratios.tau` | First transported order. | `M` | Proved |
| Repetition | `WittCarryAtlas.Ratios.lam` | Second transported order. | `tau` | Proved |
| Repetition | `WittCarryAtlas.Ratios.Admissible.prefix` | Stable state and exact order with strict bounds for every positive k. | `Admissible.first_step`, `Stable.advance` | Proved |

### 10.1c · Four transformations

The literal suffixes after 0(10)^k are 1101011, 110101, 1222011 and 122201. For positive k the pairs are F = (54M,12τ), G = (4τ,54M), E = (54M,6λ), D = (2λ,54M). G requires 27M < 4τ, equivalently the F ratio exceeds 3/2. All four conclusions give `Interior`, hence renewed `Admissible`. The paired ratios multiply to three. For x = A at the end of the prefix, the 1222 response agrees with (x¹⁰+x¹¹) times the 110 response strictly below 18M. This window is sufficient since λ < 18M.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Fork | `WittCarryAtlas.Ratios.finish_pair` | 011 gives (3n,6m) for every unit ending with m < n < 2m. | `short_A`, `stateR.reset` | Proved |
| Fork | `WittCarryAtlas.Ratios.Range.unit_cube` | Third coordinate after 01 and a unit agrees with the first cubed under explicit cutoffs. | `Range.shift_one`, `delta_two_window` | Proved |
| Fork | `WittCarryAtlas.Ratios.Wing` | Stable state and transported depth strictly between 6m and 8m. | `Stable` | Proved |
| Fork | `WittCarryAtlas.Ratios.Wing.pair` | Equal orders at 011. | `zero_unequal` | Proved |
| Fork | `WittCarryAtlas.Ratios.leftArm` | Suffix 01101. | `Y` | Proved |
| Fork | `WittCarryAtlas.Ratios.Wing.left` | Exact left intermediate pair (2τ,18M). | `Range.unit_cube`, `stateE.left` | Proved |
| Fork | `WittCarryAtlas.Ratios.branch` | Suffix 012. | `I` | Proved |
| Fork | `WittCarryAtlas.Ratios.turn` | Suffix 0122. | `branch` | Proved |
| Fork | `WittCarryAtlas.Ratios.rightArm` | Suffix 01222. | `turn` | Proved |
| Fork | `WittCarryAtlas.Ratios.Range.right` | Orders along the second branch through its final second response. | `stateR.at_tie`, `stateR.three_halves` | Proved |
| Bridge | `WittCarryAtlas.Ratios.fifth_window` | Fifth-power comparison below 12m. | `Van.mul` | Proved |
| Bridge | `WittCarryAtlas.Ratios.turn_window` | Cancellation in the 0122 response below 12m. | `three_zero` | Proved |
| Bridge | `WittCarryAtlas.Ratios.turn_square` | Squared comparison below 18m. | `Van.squares` | Proved |
| Bridge | `WittCarryAtlas.Ratios.bridge_window` | Factored comparison of the two branches. | `Van.raise`, `Van.cube` | Proved |
| Right | `WittCarryAtlas.Ratios.two_A` | Exact first response at digit two. | `U_append_sign` | Proved |
| Right | `WittCarryAtlas.Ratios.two_B` | Second response at digit two with explicit precision. | `unit_terms` | Proved |
| Right | `WittCarryAtlas.Ratios.branch_A` | Difference of first responses for opposite units. | `pair_A`, `two_A` | Proved |
| Right | `WittCarryAtlas.Ratios.Wing.last` | Second response after 0122 below 18m. | `Range.unit_cube`, `two_B` | Proved |
| Right | `WittCarryAtlas.Ratios.Wing.bridge` | Polynomial bridge from 0110 to 01222. | `bridge_window`, `Wing.last`, `turn_square` | Proved |
| Right | `WittCarryAtlas.Ratios.Wing.right` | Exact right intermediate pair (λ,18M). | `Wing.bridge`, `Range.right` | Proved |
| Blocks | `WittCarryAtlas.Ratios.headBlock` | Repeated prefix. | `List` | Proved |
| Blocks | `WittCarryAtlas.Ratios.F` | Left long block. | `leftArm`, `S` | Proved |
| Blocks | `WittCarryAtlas.Ratios.F_word` | Literal F suffix. | `prefix_word` | Proved |
| Blocks | `WittCarryAtlas.Ratios.G` | Left short block. | `leftArm`, `I` | Proved |
| Blocks | `WittCarryAtlas.Ratios.G_word` | Literal G suffix. | `prefix_word` | Proved |
| Blocks | `WittCarryAtlas.Ratios.E` | Right long block. | `rightArm`, `S` | Proved |
| Blocks | `WittCarryAtlas.Ratios.E_word` | Literal E suffix. | `prefix_word` | Proved |
| Blocks | `WittCarryAtlas.Ratios.D` | Right short block. | `rightArm`, `I` | Proved |
| Blocks | `WittCarryAtlas.Ratios.D_word` | Literal D suffix. | `prefix_word` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.wing` | Transported state for both branches. | `Admissible.prefix` | Proved |
| Blocks | `WittCarryAtlas.Ratios.finish_single` | 01 below ratio 4/3 and above one. | `stateR.enter` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.blockF` | F orders and interior output. | `Wing.left`, `finish_pair` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.blockG` | G orders and interior output under the strict threshold. | `Wing.left`, `finish_single` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.blockE` | E orders and interior output. | `Wing.right`, `finish_pair` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.blockD` | D orders and interior output. | `Wing.right`, `finish_single` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.FG` | Exact G threshold and reciprocal relation. | `Admissible.blockF`, `Admissible.blockG` | Proved |
| Blocks | `WittCarryAtlas.Ratios.Admissible.ED` | Reciprocal relation for the right pair. | `Admissible.blockE`, `Admissible.blockD` | Proved |

### 10.1d · Infinite applications

From 121, a single F or E block gives depth 324·2^k and second order 576·2^k−144 or 648·2^k−72 respectively for k ≥ 1. After n repetitions of F₁ the exact pair is (6·108^n, 8·108^n + 4·36^n), including n = 0. The rational ratio 4/3 + 2/3^(n+1) tends to 4/3. These are order statements independent of the proposed common-series identities.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Families | `WittCarryAtlas.Ratios.seed_blocks` | Exact unreduced single F and E pairs. | `seed_admissible`, `Admissible.blockF`, `Admissible.blockE` | Proved |
| Families | `WittCarryAtlas.Ratios.family` | Iterate F₁ from the seed. | `F` | Proved |
| Families | `WittCarryAtlas.Ratios.family_orders` | Exact powers and continued admissibility. | `Admissible.blockF`, `Interior.admitBlock` | Proved |
| Families | `WittCarryAtlas.Ratios.ratio` | Rational second order divided by first order. | `depth`, `secondDepth` | Proved |
| Families | `WittCarryAtlas.Ratios.family_ratio` | Exact rational expression. | `family_orders` | Proved |
| Families | `WittCarryAtlas.Ratios.family_limit` | Convergence in the order topology on the rationals. | `family_ratio`, `tendsto_pow_atTop_nhds_zero_of_lt_one` | Proved |

### 10.1e · Signed endings, zero tails and the endpoint obstruction

The [short endings](../ratios/dyadic/dyadic-witt.md#5-two-short-endings) give (3n,6m) after 011 for any unit ending with m < n < 2m by `finish_pair`. In the central interior, 011 followed by either unit gives (6m,9n) and keeps the original second sign. For a unit ending with n > m and s = 2 + g zeros, the pair is (m, min(3n,5m) + 2gm) for every g exactly when equality 3n = 5m implies unequal signs. The first sign persists and the second alternates from s = 2. This includes ratios above two. Below 3/2 the inherited rows admit separate bounds in m and n. No exclusion of exceptional zero steps elsewhere is needed.

The qualification on ratio two is essential. On input 1 the observed order after 010110 is 29, whereas τ = 28. Both discrepancies propagate to the long blocks, as proved by `endpoint_blocks`.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Ending | `WittCarryAtlas.Ratios.Interior.finish` | Either terminal unit after 011 gives the triple-ending pair and signed second response. | `finish_pair`, `Range.unit_cube`, `unit_terms` | Proved |
| Ending | `WittCarryAtlas.Ratios.finish_triple` | Literal 0111 ending. | `Interior.finish` | Proved |
| LowRows | `WittCarryAtlas.Ratios.low_rows` | Inherited error bounds below ratio 3/2. | `stateR.invariants`, `error_from_ghost` | Proved |
| LowRows | `WittCarryAtlas.Ratios.low_tail` | Signed two-zero state with late rows below ratio 3/2. | `low_rows`, `error_shift_low` | Proved |
| Tails | `WittCarryAtlas.Ratios.zero_law` | Signed tail at every length from two beyond an eligible unit ending. | `low_tail`, `stateR.after_two`, `stateR.two_equal` | Proved |
| Tails | `WittCarryAtlas.Ratios.zero_law_iff` | The complete tail law fails exactly at equal-sign ratio 5/3. | `zero_law`, `stateR.two_equal` | Proved |
| Tails | `WittCarryAtlas.Ratios.odd_family` | All odd integer ratios from three with depth two. | `tied.zero_family`, `Examples.witness_1` | Proved |
| Tails | `WittCarryAtlas.Ratios.even_family` | All even integer ratios from four with depth eighteen. | `finish_pair`, `zero_law`, `base12` | Proved |
| Tails | `WittCarryAtlas.Ratios.endpoint_obstruction` | The unit word 1 violates the initial law despite its tie. | `Examples.witness_10110`, `Admissible.initial_Y` | Proved |
| Tails | `WittCarryAtlas.Ratios.endpoint_blocks` | Actual F₁ and E₁ outputs on the unqualified tie 1. | `Drift.transport_depth`, `Wing.left`, `Wing.right`, `finish_pair` | Proved |

## Milestone 10.2 results

### 10.2a · Central arithmetic and programs

The arithmetic modules import no Witt results. F has index h+1 and E has index h > 0. A block records the branch, exponent h and reciprocal bit. Programs are stored last block first. The exceptional backward path is 16/3 → 81/16 → 19/4 → 9/2 → 11/2 → 5 → 6. Only the first arrow is reciprocal.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Affine | `WittCarryAtlas.Ratios.Descent.Central` | The interval (4,6]. | `Rat` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Switch` | The open reciprocal interval (9/2,6). | `Rat` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.allowed` | The E branch requires a positive exponent. | `Bool` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.offset` | Branch constants 16 and 18. | `Bool` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.forward` | Forward affine block. | `offset` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.back` | Inverse affine block. | `offset` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Closed` | Seed, affine and reciprocal closure. | `Central`, `Switch`, `allowed` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Bad` | Failure of the predicate in the interval. | `Central` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.switch_pair` | The reciprocal stays in the strict interval and is involutive. | `Switch` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.inverse` | Undo an inverse step. | `forward`, `back` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.back_forward` | Undo a forward step. | `forward`, `back` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.forward_bounds` | Strict central and branch bounds. | `allowed` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Closed.special` | Exceptional value by five affine steps and one switch. | `Closed` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.doubling` | Least exponent taking a positive gap below four into [2,4). | `pow_unbounded_of_one_lt`, `Nat.find_min` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Bad.strict` | The right endpoint cannot fail. | `Closed` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Bad.swap` | A legal reciprocal preserves failure. | `switch_pair` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Bad.move` | An inverse with a central result preserves failure. | `inverse` | Proved |
| Affine | `WittCarryAtlas.Ratios.Descent.Bad.next` | Every failure has a successor, positive exponent implies x > 14/3. | `doubling`, `Closed.special`, `Bad.move` | Proved |
| Programs | `WittCarryAtlas.Ratios.Descent.Block` | Branch, exponent and reciprocal bit. | `Bool`, `Nat` | Proved |
| Programs | `WittCarryAtlas.Ratios.Descent.Legal` | Finite legal paths, last block first. | `forward`, `Switch` | Proved |
| Programs | `WittCarryAtlas.Ratios.Descent.Reachable` | Existence of a legal path. | `Legal` | Proved |
| Programs | `WittCarryAtlas.Ratios.Descent.Legal.toggle` | Switching replaces the final block and preserves length. | `switch_pair` | Proved |
| Programs | `WittCarryAtlas.Ratios.Descent.reachable_closed` | Finite programs supply all three closure rules. | `Legal.toggle` | Proved |

### 10.2b · Four maxima

The [cycle-free proposal](../ratios/rational/descent.md) works with positive integer denominators and arbitrary integer numerators. A largest failure in each nonempty divisibility class has a positive-exponent successor. Class 8 is impossible by a switch and the smaller-base hypothesis. Classes 1 and 2 force class 4. In class 4 only the two jumps F and E remain and the maximum admits E, giving the upper bound 28/5. The induction principle isolates the obligation to exclude class 4 at odd bases. No periodicity, reduction or factor-of-three normalization is used.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Maxima | `WittCarryAtlas.Ratios.Descent.frac` | Value with a supplied signed integer denominator. | `Rat` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.S` | Bad numerators divisible by the supplied modulus. | `Bad` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.num` | Unreduced inverse-step numerator. | `offset` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.Base` | All dyadic multiples of the given denominator. | `Bad`, `frac` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.Smaller` | Induction hypothesis for all smaller positive bases. | `Base` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.frac_bounds` | Strict lower and weak upper numerator bounds. | `Central` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.num_step` | Affine step at fixed denominator. | `back` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.maximum` | Largest failure in a nonempty divisibility class. | `Int.exists_greatest_of_bdd` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.positive_step` | Maximal failure has a legal switch and a positive exponent. | `Bad.next`, `num_step` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.eight_empty` | A multiple of eight would descend immediately at its maximum. | `positive_step`, `Bad.swap` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.four_exists` | The class 1 and class 2 maxima force a class 4 failure. | `positive_step` | Proved |
| Maxima | `WittCarryAtlas.Ratios.Descent.dyadic_step` | One extra factor of two in the denominator. | `positive_step` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.jump` | Integer F and E successor numerators. | `Int` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.pull` | Corresponding inverse maps. | `Rat` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.pull_jump` | Pulling a jump back recovers the starting value. | `jump`, `pull` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.four_residue` | Every class 4 failure is 4 modulo 8. | `eight_empty` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.four_step` | Class 4 stays closed under a choice of the two jumps. | `eight_empty`, `Bad.next` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.four_top` | A maximum starts with E and all class 4 values are bounded by 28/5. | `four_step`, `maximum` | Proved |
| Four | `WittCarryAtlas.Ratios.Descent.base_induction` | Strong base induction and inner dyadic induction conditional on excluding class 4. | `four_exists`, `dyadic_step` | Proved |

### 10.2c · Certificate soundness

The [exit data](../ratios/rational/exits.csv) supplies candidates only. The kernel checks all 52 rows, the route lengths, the claimed A and B values, both integer endpoint tests at each step, both switches, the strict exit bounds and the two divisibilities. The checker uses centrality after each inverse, which implies the original branch and gap guards. Between switches A/x+B is decreasing in x and the normalized final numerator A+Bx is affine. The divisibility test is equivalent to the full unrestricted residue test. Thus an occurrence with starting numerator a in class 4 and end in [4,28/5] contradicts the smaller-base hypothesis.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Intervals | `WittCarryAtlas.Ratios.Descent.Point` | Unreduced endpoint pair. | `Int` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.val` | Rational value of an endpoint. | `frac` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.liftPoint` | Integer pullback of an endpoint. | `Point` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.endpoint` | Pull back through a whole pattern. | `liftPoint` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.lo` | Lower endpoint from 4. | `endpoint` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.hi` | Upper endpoint from 28/5. | `endpoint` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.lift_val` | A pullback preserves positivity and represents the rational pull. | `pull` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.endpoint_val` | Pattern pullback at positive denominators. | `lift_val` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.pull_mono` | Monotonicity through an arbitrary pattern. | `pull` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.cylinder` | Enclosure of the start from the final value. | `pull_mono`, `endpoint_val` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.value` | Expression A/x+B between switches. | `Rat` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.top` | Signed numerator Ab+Ba. | `Point` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.inside` | Centrality test by integer inequalities. | `top` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.exitTest` | Final switch guard and small numerator test. | `top` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.value_frac` | Exact supplied denominator identity. | `value` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.inside_sound` | Centrality at a positive endpoint. | `value_frac` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.exit_sound` | Switch and strict descent bounds at a positive endpoint. | `value_frac` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.value_anti` | Antitonicity on the positive interval. | `div_le_div_of_nonneg_left` | Proved |
| Intervals | `WittCarryAtlas.Ratios.Descent.linear_window` | Affine bounds propagate from endpoints for either slope sign. | `mul_le_mul_of_nonneg_left` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.Route` | Sequence of affine inverses. | `Bool`, `Nat` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.Row` | Pattern, route, two integer coefficients and divisor. | `Route` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.nextA` | Reciprocal coefficient update. | `Int` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.nextB` | Constant coefficient update. | `offset` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.testRoute` | Recursive endpoint checks and coefficient verification. | `inside`, `exitTest` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.startTest` | Initial reciprocal test. | `Point` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.valid` | Complete executable certificate row check. | `startTest`, `testRoute` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.start_sound` | Sound initial switch interval. | `startTest` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.next_value` | Updating coefficients implements the affine inverse. | `back` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.route_sound` | Endpoint propagation and final switch preserve hypothetical failure. | `value_anti`, `linear_window`, `Bad.move` | Proved |
| Routes | `WittCarryAtlas.Ratios.Descent.valid_window` | Both switches and the strict interval for the final numerator. | `route_sound`, `Bad.swap` | Proved |
| ExitSound | `WittCarryAtlas.Ratios.Descent.residue_test` | The two divisibilities are necessary and sufficient for the full residue test. | `dvd_sub`, `dvd_add` | Proved |
| ExitSound | `WittCarryAtlas.Ratios.Descent.smaller_exit` | The second reciprocal has a smaller base at exponent 5 or 6. | `Smaller` | Proved |
| ExitSound | `WittCarryAtlas.Ratios.Descent.row_excludes` | A certified occurrence rules out failure at its actual start. | `valid_window`, `residue_test`, `smaller_exit`, `four_residue` | Proved |
| ExitSound | `WittCarryAtlas.Ratios.Descent.route_guards` | Centrality after inversion implies every original strict branch and doubling guard. | `forward_bounds`, `inverse` | Proved |
| ExitRows | `WittCarryAtlas.Ratios.Descent.table` | 52 literal exit proposals from the CSV. | `Row` | Proved |
| ExitRows | `WittCarryAtlas.Ratios.Descent.table_valid` | Every row passes the verified checker. | `valid` | Proved |
| ExitRows | `WittCarryAtlas.Ratios.Descent.table_size` | 52 rows with divisor counts 48 and 4. | `table` | Proved |

### 10.2d · Prefix coverage

The kernel evaluates the early-terminating tree on the 52 checked rows. A successful result reports 108 leaves and 215 nodes. Its soundness theorem produces both a row from the table and an explicit decomposition at the occurrence in each completion. All 32,768 E-start itineraries of length 16 are covered. The 15-letter string EFFFFEFEEFFEFFF proves sharpness for this table on unrestricted strings. No rational realizability claim is made for that string.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| PrefixTree | `WittCarryAtlas.Ratios.Descent.hit` | Test whether a certified candidate ends at the current position. | `List.isPrefixOf` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.combine` | Combine two successful subtrees or propagate failure. | `Option` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.tree` | Stop at a suffix match and otherwise verify both continuations. | `hit`, `combine` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.Occurs` | Existence of an occurrence with a prefix and suffix. | `Row` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.hit_sound` | A suffix hit supplies an occurrence in every completion. | `List.isPrefixOf_iff_prefix` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.tree_sound` | Successful tree checks cover all completions at the specified depth. | `hit_sound` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.tree_checked` | Kernel evaluation gives 108 leaves and 215 nodes. | `tree`, `table` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.coverage` | Every 16-letter itinerary starting with E contains an individually verified row. | `tree_sound`, `table_valid` | Proved |
| PrefixTree | `WittCarryAtlas.Ratios.Descent.coverage_sharp` | An E-start itinerary of length 15 avoids all patterns. | `List.mem_tails` | Proved |

### 10.2e · Complete central reachability

For every predicate P satisfying the three closure rules and every rational x with 4 < x ≤ 6, P(x) holds. The stronger denominator statement accepts every integer numerator and every supplied denominator b·2^i with positive b. From the class 4 maximum we follow an E jump and 15 further jumps. Splitting at the covered occurrence recovers its own starting numerator and its ending value, which supplies the required enclosure. Instantiating P with finite legal programs retains the final branch, exponent and reciprocal bit for 10.3. No claims about Witt realization of all ratios are used here.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Itinerary | `WittCarryAtlas.Ratios.Descent.Walk` | All vertices on a fixed-denominator path satisfy Q. | `jump` | Proved |
| Itinerary | `WittCarryAtlas.Ratios.Descent.walk_exists` | A closed choice of transitions gives any requested finite length. | `Walk` | Proved |
| Itinerary | `WittCarryAtlas.Ratios.Descent.Walk.drop` | Find the start of a suffix. | `Walk` | Proved |
| Itinerary | `WittCarryAtlas.Ratios.Descent.Walk.start` | The initial vertex satisfies Q. | `Walk` | Proved |
| Itinerary | `WittCarryAtlas.Ratios.Descent.Walk.segment` | Invert an arbitrary beginning of a walk. | `pull_jump` | Proved |
| Itinerary | `WittCarryAtlas.Ratios.Descent.Walk.locate` | Recover the starting numerator and its enclosure at any occurrence. | `Walk.drop`, `Walk.segment`, `cylinder` | Proved |
| Reachability | `WittCarryAtlas.Ratios.Descent.four_empty` | A covered itinerary from the maximum contradicts failure in class 4. | `four_top`, `four_step`, `coverage`, `Walk.locate`, `row_excludes` | Proved |
| Reachability | `WittCarryAtlas.Ratios.Descent.Closed.all_bases` | All unreduced dyadic multiples at every positive base. | `base_induction`, `four_empty` | Proved |
| Reachability | `WittCarryAtlas.Ratios.Descent.Closed.central` | Universal arithmetic reachability on the central rational interval. | `Closed.all_bases`, `Rat.num_div_den` | Proved |
| Reachability | `WittCarryAtlas.Ratios.Descent.program_exists` | A legal finite block program for every central rational. | `Closed.central`, `reachable_closed` | Proved |

### 10.2e extension · Bounded local descent

A successful path counts one move per switch or affine inverse. Starting at a positive odd base b with i = 0, the bound is **10b+34** moves to an endpoint or a smaller base. Each increasing phase costs at most 2b. Charges cover the class 8 phase and switch, the high phase and possible step out, the initial F phase, up to 16 itinerary moves, up to 16 exit moves and two phases to gain divisibility by four. At positive i a path of at most 1+2b·2^i moves reaches an endpoint or lowers i by one. An even base can instead be halved immediately. The recursive statement uses the well-founded lexicographic order on (b,i). Replay yields any closed predicate, independently of the maximal-counterexample theorem. This is a bound on successful paths. It excludes the cost of exploring alternatives and makes no running-time claim for the Python implementation.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Budget | `WittCarryAtlas.Ratios.Descent.Move` | One legal switch or affine inverse. | `Switch`, `forward` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.Within` | At most n moves until reaching a target predicate. | `Move` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.End` | The two explicit terminal values. | `Rat` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.Exit` | Endpoint or smaller positive base at some dyadic exponent. | `End`, `frac` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.done_in` | A terminal value needs no moves. | `Within` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.Within.step` | Prepend a move. | `Move` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.Within.mono` | A larger budget is valid. | `Within` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.Within.closure` | Replay a successful path under the closure rules. | `Closed` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.next_move` | A nonterminal point has a legal affine move. | `doubling` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.num_move` | Apply the move at the given denominator. | `num_step`, `inverse` | Proved |
| Budget | `WittCarryAtlas.Ratios.Descent.increasing_phase` | A strictly increasing phase costs at most twice the denominator. | `frac_bounds` | Proved |
| RouteCost | `WittCarryAtlas.Ratios.Descent.route_cost` | Route length plus the final switch bounds the cost after the first switch. | `next_value`, `inside_sound`, `exit_sound` | Proved |
| RouteCost | `WittCarryAtlas.Ratios.Descent.certificate_cost` | At most 16 moves from any eligible pattern start to a smaller base. | `route_cost`, `residue_test` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.eight_cost` | The eight phase costs at most 2b+1. | `increasing_phase`, `next_move` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.four_cases` | Move into class 8 or choose one of two letters. | `eight_cost`, `num_move` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.high_cost` | Above 28/5 both remaining jumps increase the numerator. | `four_cases`, `increasing_phase` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.Band` | Central class 4 points up to 28/5. | `Central` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.Hard` | Band points without an exit in 16+4b moves. | `Band`, `Within` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.Hard.step` | Another band vertex is available. | `four_cases`, `high_cost` | Proved |
| Phases | `WittCarryAtlas.Ratios.Descent.hard_walk` | Lack of a short exit supplies a walk retaining that obstruction. | `Hard.step` | Proved |
| LocalBound | `WittCarryAtlas.Ratios.Descent.no_hard_E` | An E-start walk of 16 hard letters is impossible. | `coverage`, `Walk.locate`, `certificate_cost` | Proved |
| LocalBound | `WittCarryAtlas.Ratios.Descent.four_cost` | Length bound 6b+32 at multiples of four. | `no_hard_E`, `hard_walk`, `increasing_phase` | Proved |
| LocalBound | `WittCarryAtlas.Ratios.Descent.gain_cost` | Each of two divisibility improvements costs at most 2b+1. | `increasing_phase`, `next_move` | Proved |
| LocalBound | `WittCarryAtlas.Ratios.Descent.odd_cost` | Odd-base cost at most 10b+34. | `gain_cost`, `four_cost` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.dyadic_cost` | One dyadic decrease at denominator 2b costs at most 4b+1 moves. | `increasing_phase`, `num_move` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.Within.map` | Change terminal target while preserving centrality. | `switch_pair` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.budget` | Local allowance per base and exponent. | `Int`, `Nat` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.Bounded` | Recursive bounded paths by lexicographic descent. | `Within`, `budget` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.bounded_descent` | Every supplied fraction in the interval satisfies the recursive budget. | `dyadic_cost`, `odd_cost`, `Within.map` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.Bounded.sound` | Bounded paths suffice for the closure theorem. | `Within.closure`, `Closed.special` | Proved |
| Termination | `WittCarryAtlas.Ratios.Descent.local_budget` | The proposed 12b+64 bound follows. | `budget` | Proved |

## Milestone 10.3 results

### 10.3a · Interpret the arithmetic program

The empty program gives 121. Read a nonempty program by interpreting its tail first and appending the block at the head. False uses F or G with index h+1. True uses E or D with index h > 0. The switch bound 9/2 < x for the F output implies 3d < 2e, so the exact 10.1 guard justifies G. Every legal program has finite positive orders, is admissible and realizes its coordinate x = 3e/d. Every nonempty legal program gives an interior word.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| BlockRatios | `WittCarryAtlas.Ratios.positive_orders` | Both genuine polynomial orders are positive and finite. | `d_bounds`, `e_bounds`, `d_ne_top`, `e_ne_top` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.secondDepth_pos` | The second natural order is positive. | `e_bounds` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.ratio_pos` | Every ternary word has positive ratio. | `depth_pos`, `secondDepth_pos` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.ratio_eq_iff` | Clear a positive first order in a ratio equality. | `div_eq_iff` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.ratio_gt_iff` | Strict lower bound by cross multiplication. | `lt_div_iff₀` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.ratio_lt_iff` | Strict upper bound by cross multiplication. | `div_lt_iff₀` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.seed_ratio` | The seed realizes ratio two. | `seed_orders` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.Admissible.scaled_F` | Exact scaled F coordinate at index h+1. | `Admissible.blockF` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.Admissible.scaled_E` | Exact scaled E coordinate at positive index h. | `Admissible.blockE` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.scaled_flip` | Paired orders imply the scaled reciprocal rule. | `secondDepth_pos`, `depth_pos` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.Admissible.scaled_G` | The switch guard licenses G and gives its coordinate. | `Admissible.scaled_F`, `Admissible.FG`, `scaled_flip` | Proved |
| BlockRatios | `WittCarryAtlas.Ratios.Admissible.scaled_D` | The D coordinate at every positive index. | `Admissible.scaled_E`, `Admissible.ED`, `scaled_flip` | Proved |
| Interpret | `WittCarryAtlas.Ratios.appendBlock` | Interpret branch, exponent and reciprocal bit. | `F`, `G`, `E`, `D` | Proved |
| Interpret | `WittCarryAtlas.Ratios.interpret` | Tail-first interpretation on the qualified seed. | `appendBlock`, `seed` | Proved |
| Interpret | `WittCarryAtlas.Ratios.interpret_legal` | Preserve admissibility and scaled ratio, with interior output for nonempty programs. | `Descent.Legal`, `seed_admissible`, `Admissible.scaled_F`, `Admissible.scaled_G`, `Admissible.scaled_E`, `Admissible.scaled_D` | Proved |
| Interpret | `WittCarryAtlas.Ratios.interpret_orders` | Genuine finite positive orders and the scaled coordinate. | `positive_orders`, `interpret_legal` | Proved |

### 10.3b · Central realization

Given 4/3 < r ≤ 2, apply the arithmetic existence theorem at x = 3r, then interpret that program. If r < 2 the program cannot be empty, so its output is interior.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Central | `WittCarryAtlas.Ratios.central_realization` | An admissible witness throughout (4/3,2], interior below two. | `Descent.program_exists`, `interpret_legal` | Proved |
| Central | `WittCarryAtlas.Ratios.interior_realization` | An interior witness throughout (4/3,2). | `central_realization` | Proved |

### 10.3c · Unit-ending witnesses below three

The endpoints 1 and 4/3 use 1011 and 12011 respectively. The open interval between them uses an interior witness of ratio 2/r followed by 011. The upper open interval (2,3) uses ratio 2r/3 followed by 0111. This proves unit-ending existence for the whole half-open interval [1,3).

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| UnitRange | `WittCarryAtlas.Ratios.pair_ratio` | Appending 011 realizes 2/r on unit endings with 1 < r < 2. | `finish_pair` | Proved |
| UnitRange | `WittCarryAtlas.Ratios.Interior.triple_ratio` | Appending 0111 realizes 3r/2 on the open central interval. | `finish_triple` | Proved |
| UnitRange | `WittCarryAtlas.Ratios.ratio_1011` | Ratio one on 1011. | `Examples.witness_1011` | Proved |
| UnitRange | `WittCarryAtlas.Ratios.ratio_12011` | Ratio 4/3 on 12011. | `base12`, `pair_ratio` | Proved |
| UnitRange | `WittCarryAtlas.Ratios.lower_realization` | An explicit 011 finish for every target in (1,4/3). | `interior_realization`, `pair_ratio` | Proved |
| UnitRange | `WittCarryAtlas.Ratios.unit_realization` | Unit-ending witnesses for 1 ≤ r < 3. | `ratio_1011`, `ratio_12011`, `lower_realization`, `central_realization`, `Interior.triple_ratio` | Proved |

### 10.3d · All targets at least three

Set g = ⌊(r−3)/2⌋ and s = r−2g. The cases s = 3 and s = 4 use 1 with g+1 zeros and 12011 with g+2 zeros. For the other s, the unit-ending theorem at s/3 uses a central input of ratio 6/s followed by 011 below four, and the central witness directly above four. The extra 2+g zeros give r. Strictly staying below 5/3 before the zeros avoids any assumption about the two leading signs at equality.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| UpperRange | `WittCarryAtlas.Ratios.split_upper` | Reduce the upper half-line to the half-open strip [3,5). | `Nat.floor_le`, `Nat.lt_floor_add_one` | Proved |
| UpperRange | `WittCarryAtlas.Ratios.gap_ratio` | For any unit ending with 1 < r < 5/3, 2+g zeros give 3r+2g. | `zero_law` | Proved |
| UpperRange | `WittCarryAtlas.Ratios.upper_strip` | A unit-ending prefix and positive zero tail throughout the strip plus 2g. | `odd_family`, `even_family`, `unit_realization`, `gap_ratio` | Proved |
| UpperRange | `WittCarryAtlas.Ratios.upper_realization` | Every target at least three has a witness ending in zeros. | `split_upper`, `upper_strip` | Proved |

### 10.3e · Universal rational realization

For every rational r ≥ 1 there exists a finite ternary word w of ratio r. For positive natural b ≤ a the equation b·e(w) = a·d(w) holds with both orders positive and finite. This is a statement about the oriented ratio only. The order pair may have a different scale from the supplied denominator and numerator.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Realization | `WittCarryAtlas.Ratios.realize` | Every rational at least one occurs as the ratio of genuine responses. | `unit_realization`, `upper_realization` | Proved |
| Realization | `WittCarryAtlas.Ratios.ratio_fraction_iff` | Clear denominators against a supplied fraction with positive denominator. | `depth_pos`, `div_eq_div_iff` | Proved |
| Realization | `WittCarryAtlas.Ratios.realize_nat` | Positive natural depths with the requested cross-product identity. | `realize`, `ratio_fraction_iff` | Proved |
| Realization | `WittCarryAtlas.Ratios.realize_orders` | The same identity for genuine polynomial orders with explicit strict bounds. | `realize_nat`, `positive_orders`, `d_eq_natTrailingDegree`, `e_eq_natTrailingDegree` | Proved |

### 10.3f · Arithmetic closure and a fixed suffix

Words of ratio at least one have genuine representatives for the sum and product of their ratios. For quotients, only the quotient has to be at least one. These existential statements give no correctness or efficiency guarantee for the experimental parser, matrix search, or response-polynomial algorithm. Separately, the twelve digits 010110101100 implement addition by 8/3 on every admissible input, with a further contribution of two per additional zero.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Arithmetic | `WittCarryAtlas.Ratios.realize_sum` | Genuine representative for a sum of ratios at least one. | `realize` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.realize_product` | Genuine representative for their product. | `realize` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.realize_quotient` | Genuine representative whenever the quotient is at least one. | `realize` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.Admissible.ratio_F_one` | Unscaled F₁ ratio. | `Admissible.scaled_F` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.Admissible.bounds` | The central interval in rational coordinates. | `ratio_gt_iff` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.Admissible.fixed_addition` | F₁ followed by 2+g zeros adds 8/3+2g. | `Admissible.ratio_F_one`, `gap_ratio` | Proved |
| Arithmetic | `WittCarryAtlas.Ratios.Admissible.add_suffix` | Literal twelve-digit suffix for addition by 8/3. | `Admissible.fixed_addition`, `F_word` | Proved |

### 10.3g · Fixed ratios of all four blocks

Write s = 2^k. On the admissible domain, F fixes exactly the ratio 16(s−1)/(9s−6) when k ≥ 2. At k = 1 its algebraic fixed point is the excluded endpoint 4/3. E fixes (18s−8)/(9s−3) for every positive k. Iteration at each interior fixed point multiplies both orders by (54s)^n and gives distinct words. At E₁ this is the ratio 28/15, central coordinate 28/5 and scale factor 108. Neither G under its strict guard nor D at any positive index can fix a rational ratio. The reciprocal proof reflects a rational square into a natural square and excludes it between consecutive squares.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.ratio_E_one` | E₁ sends r to 14/9+r/6. | `Admissible.scaled_E` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.F_linear` | F ratio with the affine denominator cleared. | `Admissible.scaled_F` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.E_linear` | E ratio with the affine denominator cleared. | `Admissible.scaled_E` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.fixedF` | Algebraic F fixed ratio. | `Rat` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.fixedE` | Algebraic E fixed ratio. | `Rat` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.F_fixed_iff` | Exact F fixed-point criterion. | `Admissible.F_linear` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.E_fixed_iff` | Exact E fixed-point criterion. | `Admissible.E_linear` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.fixedF_interior` | The F root lies in the open central interval for k ≥ 2. | `fixedF` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.fixedE_interior` | The E root lies in the open central interval for k ≥ 1. | `fixedE` | Proved |
| FixedRatios | `WittCarryAtlas.Ratios.Admissible.F_one_ne` | F₁ has no admissible fixed ratio. | `Admissible.F_fixed_iff`, `Admissible.bounds` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.Scales` | A transformation preserves an interior ratio and multiplies the depth. | `Interior`, `ratio` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.Scales.iterate` | Both orders scale by the nth power at that ratio. | `ratio_eq_iff` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.Scales.injective` | Growth of the first order separates all iterates. | `Scales.iterate`, `Nat.pow_right_injective` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.Scales.infinite` | An interior fixed ratio with growing depth has infinitely many witnesses. | `Scales.injective`, `interior_realization` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.F_scales` | F at its fixed ratio multiplies depth by 54·2^k. | `Admissible.F_fixed_iff`, `Admissible.blockF` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.E_scales` | E at its fixed ratio multiplies depth by 54·2^k. | `Admissible.E_fixed_iff`, `Admissible.blockE` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.infinite_F` | Infinitely many interior witnesses of the F fixed ratio for k ≥ 2. | `F_scales`, `fixedF_interior`, `Scales.infinite` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.infinite_E` | Infinitely many interior witnesses of the E fixed ratio for k ≥ 1. | `E_scales`, `fixedE_interior`, `Scales.infinite` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.E_one_scales` | E₁ preserves 28/15 and multiplies depth by 108. | `E_scales` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.fixed_family` | A 28/15 witness and an injective orbit with exact unreduced orders. | `E_one_scales`, `Scales.iterate`, `interior_realization` | Proved |
| FixedFamily | `WittCarryAtlas.Ratios.infinite_28_15` | Infinitely many distinct interior words at 28/15. | `E_one_scales`, `Scales.infinite` | Proved |
| ReciprocalFixed | `WittCarryAtlas.Ratios.paired_ratio` | At a common input the paired ratios multiply to three. | `scaled_flip`, `ratio_pos` | Proved |
| ReciprocalFixed | `WittCarryAtlas.Ratios.Admissible.G_ne` | The G block never preserves the input ratio under its guard. | `Admissible.F_linear`, `Admissible.FG`, `Rat.isSquare_natCast_iff` | Proved |
| ReciprocalFixed | `WittCarryAtlas.Ratios.Admissible.D_ne` | The D block never preserves the input ratio. | `Admissible.E_linear`, `Admissible.ED`, `Rat.isSquare_natCast_iff` | Proved |

### Scope after 10.3

The realization proof uses genuine normalized Witt responses, the qualified endpoint 121, verified block transformations and arithmetic closure. The final coordinate is 3 times the ratio. Unit-ending existence below three and the tail construction above it make no assertion of necessity or minimal word length. The statement does not prescribe the unreduced order pair. The [8/7 scale theorem](#milestone-082-results) illustrates the difference.

The code for constructing words and comparing polynomial pairs is separate from the proof. The unrestricted safety and missing-power conjectures, unrestricted divisibility, 08.8 and limiting-series research are independent.

## Milestone 12.1 results

### 12.1a · Orders and signed ties

[Binomial §1](../research/arithmetic/astra/binomial/README.md) over the ternary polynomial ring. The exponents may be zero. The sign must be nonzero. The tie test includes an identically zero residual. Base `4e81fa06a83ca93407fb3e4b5e244aad2643095a` on `codex/lean-12-1`.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Order | `WittCarryAtlas.Binomial.residual` | Second power minus the signed first power, with sign embedded by C. | `Polynomial.C` | Proved for polynomials |
| Order | `WittCarryAtlas.Binomial.order_off` | Two First witnesses and unequal weighted orders give their minimum. | `First.pow`, `First.scale`, `HasOrder.sub_of_ne` | Proved for polynomials |
| Order | `WittCarryAtlas.Binomial.rise_iff` | Equal weights give strict rise iff the scaled low coefficients agree. | `First.pow`, `First.scale`, `HasOrder.lt_sub_iff` | Proved for polynomials |
| Order | `WittCarryAtlas.Binomial.order_mismatch` | Equal weights and unmatched signs give exactly the common order. | `HasOrder.sub_of_coeff_ne` | Proved for polynomials |

### 12.1b · Canonical normalization and strict windows

The two applications of `normalize` are independent. The matched order equality lives in ℕ∞, including exact identities. No nonvanishing test on the difference is needed. The matching equation forces a nonzero sign.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Normalize | `WittCarryAtlas.Binomial.unitPart` | Divide by X to the given order and multiply by the inverse sign. | `Polynomial.divByMonic` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.normalize` | First gives a factorization and unit constant one. | `First.factor17`, `mul_divByMonic_cancel_left` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.strip_iff` | Cancelling a common nonzero signed monomial shifts the strict cutoff exactly. | `trailingDegree_mul` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.excess` | Order of the normalized difference, possibly infinite. | `Polynomial.trailingDegree` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.order_normalized` | First witnesses, tied weights and matching sign give absolute order as common order plus excess. | `normalize`, `trailingDegree_mul` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.window_iff` | Same hypotheses. Vanishing below ad+h iff unit powers agree below h. | `order_normalized`, `Van.eq`, `Van.of_eq` | Proved for polynomials |
| Normalize | `WittCarryAtlas.Binomial.exact_iff` | Same hypotheses. Exact order ad+j iff agreement below j and disagreement at j. | `order_normalized`, `hasOrder_iff` | Proved for polynomials |

### 12.1c · Common factors and the Frobenius cutoff

The geometric sum on two units has constant term the exponent reduced modulo three. Removing the maximal power of three gives the exact multiplier even for infinite excess. The strict threshold is sharp for polynomials. For exponents one, replacing 1 and (1+X)¹⁸ by 1 and 1 at cutoff nine makes the excess infinite. No claim about reachability of those inputs is needed.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Precision | `WittCarryAtlas.Binomial.power_gain` | Unit constants and positive g give factor 3^v₃(g) on the order of the difference. | `geom_sum₂_mul`, `padicValNat_dvd_iff_le`, `sub_pow_char_pow` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.scale_excess` | Both exponents multiplied by positive g on units. | `power_gain` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.scale_residual` | Matched signed inputs with tied weights, exponents multiplied by g and sign raised to g. | `order_normalized`, `scale_excess` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.eighteen` | Eighteenth powers of units give nine times the excess. | `scale_excess` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.transfer` | Agreement with the powered units below L gives the minimum bound and equality strictly below L. New inputs need no constant condition. | `eighteen`, `order_sub_of_ne` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.common_gap` | Both inputs agree with one below h. Powered perturbations preserve agreement below min(9h,L), even for zero cutoffs. | `Van.frob`, `Van.trans` | Proved for polynomials |
| Precision | `WittCarryAtlas.Binomial.boundary` | Unit example at equality with infinite new excess. | `Van.frob` | Proved for polynomials |

### 12.1d · Genuine word excesses and the empty identity

The [ghost checker](WittCarryAtlas/Certificates/Ghost.lean) verifies the three integer tables with kernel reduction. Reproduce the inputs in lean/ with `python3 tools/ghost_table.py '' --cutoff 8`, `python3 tools/ghost_table.py 121 --cutoff 14` and `python3 tools/ghost_table.py 122 --cutoff 15`. These cutoffs are inclusive. For the empty word both sides have degree eight. For the other two examples the first nonzero terms are inside the certificates. The generator and independent [research replay](../CHECKS.md#signed-binomial-cancellation) supply no proof assumptions.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Examples | `WittCarryAtlas.Binomial.empty_identity` | Empty input, B equals minus the fourth power of A in the full polynomial ring. | `A_coeff`, `B_coeff`, `square_prefix`, `A_top`, `B_top` | Proved for Witt words |
| Examples | `WittCarryAtlas.Binomial.witness_121` | First A at 6 and B at 12, both negative. B plus A squared starts at 14 with coefficient one. | `first_of_prefix`, `square_prefix`, `check_sound` | Proved for Witt words |
| Examples | `WittCarryAtlas.Binomial.witness_122` | Same signed orders. B plus A squared starts at 15 with coefficient one. | `first_of_prefix`, `square_prefix`, `check_sound` | Proved for Witt words |
| Examples | `WittCarryAtlas.Binomial.wordExcess` | Normalized excess for any genuine ternary word. | `unitPart`, `excess`, `depth`, `secondDepth` | Proved for Witt words |
| Examples | `WittCarryAtlas.Binomial.word_order` | Tied weights and matching sign, no safety assumption. Exact order including infinity. | `depth_first`, `second_first`, `order_normalized` | Proved for Witt words |
| Examples | `WittCarryAtlas.Binomial.different_excess` | The normalized excesses at exponents two and one are 2 and 3 respectively. | `word_order`, `witness_121`, `witness_122` | Proved for Witt words |

## Milestone 12.2 results

[Binomial §§2–3](../research/arithmetic/astra/binomial/README.md), base `c13147f4e4ec4609b08bf1b1ecaf9bdfed68974b` on `codex/lean-12-2`. The proof commits are `34cd83d`, `d4ade73`, `8019e68`, `75feab7` and `41c31da`. All cutoffs in Van are strict. A half-integer cutoff rounds up. Throughout this section a sign digit is any nonzero element of ZMod 3.

### 12.2a · One signed block

The first zero is safe because d < e. Its depth is d and its second order is 3d. The shift uses the row-one bound through indices below min(9e/2,9d). The correction K vanishes below 2d+e in the strict band. After multiplying by the square of the first response, this gives the cutoff 4d+e. The other bound on A comes from the shift. The estimate on B uses the first unit's depth 2d, its second order at least 3d and a second unit update through indices below 8d.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Block | `WittCarryAtlas.Binomial.Band` | Safe unit ending with d < e < 2d. | `Safe`, `unitEnd` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.block` | Append 0ii to any word. | `List.append` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.zero_windows` | Safe unit ending with d < e. Orders after zero, safety, K plus the product correction below min(9d/2,3e) and auxiliary coordinate minus B³ below min(9e/2,9d). | `Safe.aux_window`, `Safe.shift_aux`, `B_append_zero` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.unit_window` | At e ≥ 3d, one sign retains the auxiliary coordinate and the signed fourth power below 5d. | `B_append_sign` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.repeat_A` | At e ≥ 3d, two equal signs retain the auxiliary coordinate, K correction and signed square below 7d. | `A_repeat_sign` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.repeat_B` | Safe input, e ≥ 3d and auxiliary coordinate vanishing below 3d. Two equal signs give −i A⁶ below 8d. | `unit_window`, `Safe.unit_cube` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.sixth_window` | Polynomials vanishing below n and agreeing below h have sixth powers agreeing below 3h+3n. | `Van.cube`, `Van.squares` | Proved for polynomials |
| Block | `WittCarryAtlas.Binomial.Band.block_windows` | In the band, A agrees with B³ for relative length min(3e/2,4d−2e), B with −i A⁶ for min(3(e−d),2d). | `zero_windows`, `repeat_A`, `repeat_B`, `sixth_window` | Proved for Witt words |
| Block | `WittCarryAtlas.Binomial.Band.block_data` | One sign block preserves the band with orders (3e,6d) and signs (β,−i). | `Band.block_windows`, `First.congr` | Proved for Witt words |

### 12.2b · Return and normalization

Write L = min(9(e−d),6(2d−e)). The second block cubes the first block's B approximation and takes a sixth power of its A approximation. For the latter, the extra factor from squaring has the required base order. Both input signs disappear at exponent 18.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Return | `WittCarryAtlas.Binomial.turn` | Apply the i block then the c block. | `block` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.margin` | Relative cutoff L on the current word. | `depth`, `secondDepth` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.unitA` | First normalized unit on a word. | `unitPart` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.unitB` | Second normalized unit on a word. | `unitPart` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.Band.margin_pos` | The cutoff is positive throughout the open band. | `Band` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.Band.turn_data` | Independent sign digits preserve the band, multiply d, e and L by 18 and give signs (−i,−c). | `Band.block_data` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.Band.turn_windows` | In the band the two signed eighteenth powers agree below 18d+L and 18e+L respectively. | `Band.block_windows`, `sixth_window` | Proved for Witt words |
| Return | `WittCarryAtlas.Binomial.Band.turn_units` | Both new units agree with the corresponding eighteenth powers below L. | `Band.turn_windows`, `normalize`, `strip_iff` | Proved for Witt words |

### 12.2c · Finite lists of independent choices

The excess J is defined for all natural exponents and may be infinite. Reading it as extra order requires the tie and matching sign of `word_order` at the word being read. The list with no choices leaves every quantity unchanged. The lower bounds for positive lengths use a head followed by k more choices.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Iterate | `WittCarryAtlas.Binomial.Choice` | An ordered pair of nonzero digits. | `Subtype` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.turns` | Apply the choices in chronological order starting at w. | `turn` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Gap` | Each normalized unit agrees with 1 below h. | `Van`, `unitA`, `unitB` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.gap_one` | Every word has gap at least 1. | `normalize` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Gap.cut` | A shorter common gap follows from a longer one. | `Van.cut` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.turn_gap` | One return sends common gap h to at least min(9h,L). | `common_gap`, `Band.turn_units` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.turn_excess` | One return gives J′ ≥ min(9J,L). Equality to 9J holds under 9J < L. | `transfer`, `Band.turn_units` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.turns_data` | In the band any n choices preserve the band and scale both orders and L by 18ⁿ. | `Band.turn_data` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.strict_turns` | If 9J < L initially then Jₙ = 9ⁿJ and strictness persists for every list. | `Band.turn_excess`, `Band.turn_data` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.turns_excess` | After k+1 choices the excess is at least 9ᵏ min(9J,L), including equality of the cutoffs and infinite J. | `Band.turn_excess`, `Band.turn_data` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.turns_gap` | After k+1 choices each unit agrees with 1 below 9ᵏ min(9h,L) for input gap h. | `Band.turn_gap`, `Band.turn_data` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.turns_last` | Appending a final pair applies its return last. | `turns` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.last_signs` | The last pair alone determines both output signs in the band. | `turns_last`, `Band.turn_data` | Proved for Witt words |
| Iterate | `WittCarryAtlas.Binomial.Band.deep` | For any band input and prescribed nonzero signs, realize the same ratio in the band at any minimum depth and minimum common gap. | `gap_one`, `Band.turns_gap`, `Band.last_signs` | Proved for Witt words |

### 12.2d · The two signed families

No new ghost table is used. The earlier witnesses supply orders and leading coefficients at `102`, `1022`, `10220` and `10220011`. The prefix `10220` is safe by its second order 37 < 72. Safety extends through another zero and two units. The unit estimate at `102` gives zero for coefficient 13 of B at `1022`. The shift there through degree 40 gives one more term of the double-zero comparison. At the seed we obtain A through degree 64 and B through 73, inclusive. The linear coefficient of V⁷−U⁸ is 7·0−8·1 ≠ 0. The initial margin is 81.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Seed | `WittCarryAtlas.Binomial.seed_data` | The seed 10220011 is in the band with data (63,72,−1,−1). | `witness_10220011`, `safe_below72`, `Safe.zero_again` | Proved for Witt words |
| Seed | `WittCarryAtlas.Binomial.seed_linear` | The normalized linear coefficients at the seed are 1 and 0 respectively. | `Safe.unit_cube`, `Safe.shift_aux`, `repeat_B`, `normalize` | Proved for Witt words |
| Seed | `WittCarryAtlas.Binomial.seed_excess` | The seed has J at (8,7) equal to 1. | `seed_linear` | Proved for Witt words |
| Families | `WittCarryAtlas.Binomial.family` | The seed followed by n copies of 011011. | `List.replicate`, `List.flatten` | Proved for Witt words |
| Families | `WittCarryAtlas.Binomial.seed_turns` | All n choices from the seed give the band, orders 18ⁿ(63,72) and J = 9ⁿ for exponents (8,7). | `seed_data`, `seed_excess`, `Band.strict_turns` | Proved for Witt words |
| Families | `WittCarryAtlas.Binomial.family_plus` | All n ≥ 0. Both signs are negative and B⁷+A⁸ has order 504·18ⁿ+9ⁿ. | `seed_turns`, `word_order` | Proved for Witt words |
| Families | `WittCarryAtlas.Binomial.family_minus` | All m = n+1 ≥ 1. Replace the final 011 by 022. Signs are (−1,1) and B⁷−A⁸ has order 504·18ᵐ+9ᵐ. | `seed_turns`, `Band.last_signs`, `word_order` | Proved for Witt words |

**Interface for 12.3.** Supply a safe unit-ending seed in the strict band, two desired leading signs and two natural lower bounds to `Band.deep`. Its output includes the cross-product equality and separate unit windows via `Gap`. The safe seeds, finishing rules and finite-order assertion are proved in [12.3](#milestone-123-results). No global safety assumption enters these results.

## Milestone 12.3 results

[Binomial §§2, 4 and 5](../research/arithmetic/astra/binomial/README.md), base `112eabd944c3e0ea41637e9ec197e55cb86e51ab` on `codex/lean-12-3`. D7 prescribes a nonzero sign and a positive **lower bound** for the excess at every reduced slope a/b ≥ 1. The witness has finite positive orders and a nonzero residual. Both depth and individual gaps can be made arbitrarily large. Exact attainment of every excess, minimum scales and uniform control of the excess divided by depth remain separate questions.

### 12.3a · Safe programs

Only constructed prefixes need safety. The prefix repetitions preserve the strict lower inequality. On the left arm, the zero at (6M,6M) has new depth τ < 8M, strictly below 9M. At the final zero the two arms have first depths 2τ or 10M+τ, both below the second depth 18M. For 1 < r ≤ 4/3 use a central seed at 2/r and one more 011. This includes the endpoint 4/3.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| SafeProgram | `WittCarryAtlas.Binomial.safe_interpret` | Every legal arithmetic program starting at 121 gives a safe word. | `interpret_legal`, `Range.next`, `Wing.pair`, `Wing.left`, `Wing.right` | Proved for Witt words |
| SafeProgram | `WittCarryAtlas.Binomial.safe_band` | Each rational r strictly between 1 and 2 occurs in the band. | `Descent.program_exists`, `safe_interpret`, `pair_ratio` | Proved for Witt words |
| SafeProgram | `WittCarryAtlas.Binomial.interior_gap` | Any band slope, any two nonzero signs, independent depth and gap minima. | `safe_band`, `Band.deep` | Proved for Witt words |

### 12.3b · Precision and endpoints

A relative window of length h at degree n compares coefficients at all indices below n+h. A zero scalar means vanishing throughout that window. The jet operations are polynomial results. The conversion back to signed word data uses a strictly positive gap and nonzero signs.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Jets | `WittCarryAtlas.Binomial.Jet` | Agreement with αXⁿ below n+h. | `Van` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.jet_iff` | Given First at n with sign α, equivalent to the unit agreeing with 1 below h. | `normalize`, `strip_iff` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.first` | Nonzero scalar and positive gap determine the leading term. | `First.congr` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.van` | Every jet at n vanishes below n. | `Van.perturb` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.cut` | Shorten the gap. | `Van.cut` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.transfer` | Preserve a jet under perturbation vanishing below n+h. | `Van.trans` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.add` | Common order and gap, add coefficients. | `Van.add` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.sub` | Common order and gap, subtract coefficients. | `Van.sub` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.scale` | Scale the leading term by any field element. | `Van.left` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.mul` | Add orders and multiply signs at a common gap. | `Van.mul` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.sq` | Square a nonzero sign and double the order. | `Jet.mul`, `unit_sq` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.cube` | Triple the order and gap, preserve the coefficient. | `Van.cube` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.third` | Cube retaining the original gap. | `Jet.cube` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Jet.zero` | An order bound covering the full window gives coefficient zero. | `Van.cut` | Proved for polynomials |
| Jets | `WittCarryAtlas.Binomial.Gap.jets` | Read both signed monomial windows from the common gap. | `jet_iff` | Proved for Witt words |
| Jets | `WittCarryAtlas.Binomial.jet_pair` | Read both orders, signs and common gap from two jets with positive gap and nonzero signs. | `Jet.first`, `jet_iff` | Proved for Witt words |
| Jets | `WittCarryAtlas.Binomial.low_ne` | The first sign is nonzero. | `depth_first` | Proved for Witt words |
| Jets | `WittCarryAtlas.Binomial.high_ne` | The second sign is nonzero. | `second_first` | Proved for Witt words |
| Jets | `WittCarryAtlas.Binomial.Rich` | A slope and two signs realized for all depth minima and positive gap minima. | `ratio`, `Gap` | Proved for Witt words |

At the tie append −β and then 1. The first response after those two units agrees with A³ below 4d, the second with the cube of the intermediate first response below 8d. Starting from 1 gives the lower bound 2·3ⁿ after n+1 steps. The stronger 3ⁿ⁺¹ already fails at 121. Indeed the verified excess 2 at 121 precludes common gap 3 by the residual window below.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TieGap | `WittCarryAtlas.Binomial.Tie` | Safe unit ending with e = 2d. | `Safe`, `unitEnd` | Proved for Witt words |
| TieGap | `WittCarryAtlas.Binomial.flipTie` | Append the opposite of the second sign and then 1. | `secondSign` | Proved for Witt words |
| TieGap | `WittCarryAtlas.Binomial.Tie.step` | At positive gap h the tie persists, d triples, α stays and β reverses, with gap min(3h,d). | `Safe.unit_cube`, `Jet.cube` | Proved for Witt words |
| TieGap | `WittCarryAtlas.Binomial.tie_start` | The word 1 is a safe tie at d = 2 with β = 1. | `Examples.witness_1` | Proved for Witt words |
| TieGap | `WittCarryAtlas.Binomial.tie_growth` | After n+1 steps depth is 6·3ⁿ and gap is at least 2·3ⁿ. | `Tie.step`, `tie_start` | Proved for Witt words |
| TieGap | `WittCarryAtlas.Binomial.tie_gap` | Either second sign at the tie with independent depth and gap targets. | `tie_growth`, `Tie.step` | Proved for Witt words |
| Middle | `WittCarryAtlas.Binomial.Band.inflate` | Scale both orders by a common integer at least h and retain the signs with gap at least h. | `Band.turns_gap`, `Band.last_signs` | Proved for Witt words |
| Middle | `WittCarryAtlas.Binomial.wide_interior` | At any band slope and signs, demand margin h in d, e−d, 2d−e and also 5d−3e when positive. | `interior_gap`, `Band.inflate` | Proved for Witt words |
| Middle | `WittCarryAtlas.Binomial.middle_step` | Given those two band-edge margins and positive gap h, 0ii1 yields (6d,9e,−i,β) at gap h. | `Band.block_windows`, `Safe.unit_cube` | Proved for Witt words |
| Middle | `WittCarryAtlas.Binomial.middle_gap` | Every rational strictly between 2 and 3 with independent signs, depth and positive gap targets, safe and unit-ending. | `wide_interior`, `middle_step` | Proved for Witt words |
| Endpoints | `WittCarryAtlas.Binomial.zero_jets` | Safe unit ending with 0 < h ≤ d, h ≤ e−d and gap h gives signed jets (d,3d,α,α) after zero. | `Safe.aux_window`, `B_append_zero` | Proved for Witt words |
| Endpoints | `WittCarryAtlas.Binomial.endpoint_pair` | Safe unit ending, e ≥ 2d, B jet at 2d of coefficient c, positive gap h with 2h ≤ d. Block jets at 6d have coefficients c+c−i and −i. | `zero_jets`, `zero_windows`, `repeat_A`, `repeat_B` | Proved for Witt words |
| Endpoints | `WittCarryAtlas.Binomial.tie_block` | At the positive-trigger tie with 2h ≤ d, 011 gives (6d,6d,1,−1), safe and unit-ending with gap h. | `endpoint_pair` | Proved for Witt words |
| Endpoints | `WittCarryAtlas.Binomial.one_opposite` | At ratio 1 realize signs (1,−1) with arbitrary depth and gap minima. | `tie_gap`, `tie_block` | Proved for Witt words |
| Endpoints | `WittCarryAtlas.Binomial.one_same` | At ratio 1 realize signs (1,1) from ratio 9/4. | `middle_gap`, `endpoint_pair` | Proved for Witt words |

For the negative sign at three, take I = w01 and S = w011 from the positive-trigger tie. The degree-two ghost loses its head powers via normalized shifts and integral lift stability. The chosen lift of A(I)³ is exactly the expanded lift of A(I). Since B(S) agrees with A(I)³ below 8d and both start at 6d, the cubed lifts agree below 8d+2·6d already over the rationals. Subtracting the divided cube leaves the auxiliary coordinate through all indices strictly below 20d. The comparison includes degree 18d. Only additive agreement is used for rational ghosts.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| DividedCube | `WittCarryAtlas.Binomial.divided` | The rational cube of the integral coefficient lift divided by three. | `scaled`, `zeroLift` | Proved for polynomials |
| DividedCube | `WittCarryAtlas.Binomial.error_aux` | Remove the two divided head powers from the second normalized ghost at any inclusive cutoff. | `normalized_shift`, `scaled_pow_congr` | Proved for Witt words |
| DividedCube | `WittCarryAtlas.Binomial.divided_agree` | Vanishing below n and agreement below m > n imply agreement of divided cubes through any k < m+2n. | `power_change`, `coeff_zeroLift` | Proved for polynomials |
| DividedCube | `WittCarryAtlas.Binomial.Tie.aux_twenty` | For a safe unit-ending tie with d(S) = 6d the auxiliary coordinate agrees with A(S)³ below 20d. | `Range.shift_one`, `delta_two_window`, `error_aux`, `divided_agree` | Proved for Witt words |
| DividedCube | `WittCarryAtlas.Binomial.three_gap` | At ratio 3 realize either relative sign with simultaneous depth and gap bounds. | `zero_jets`, `tie_block`, `Tie.aux_twenty` | Proved for Witt words |

### 12.3c · Higher slopes and assembly

For the second zero take m = min(3e,5d), retaining both contributions at equality. The signed difference must survive. At 5/3 choose β = −α, giving coefficient α. At two the output coefficient is −α. For later zeros the higher row invariant uses the second depth **plus h**. This fixed extra window substitutes for any assumption of global safety along the tail.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| TailGap | `WittCarryAtlas.Binomial.WideTail` | A gap h ≤ d at e ≥ 3d with late higher rows at e+h. | `Gap`, `lateRows` | Proved for Witt words |
| TailGap | `WittCarryAtlas.Binomial.WideTail.step` | For positive h a zero preserves the invariant, adds 2d to e and reverses β. | `error_aux`, `error_shift_low`, `B_append_zero` | Proved for Witt words |
| TailGap | `WittCarryAtlas.Binomial.WideTail.iterate` | After g zeros the second order is e+2gd, second sign (−1)ᵍβ, first data unchanged and gap retained. | `WideTail.step` | Proved for Witt words |
| TailGap | `WittCarryAtlas.Binomial.double_gap` | Safe unit ending with positive gap h ≤ min(d,e−d). At m retain B³ and the fifth-order term when present, omit terms only from m+h onward and require a nonzero signed difference. Obtain the tail invariant. | `zero_jets`, `zero_windows`, `low_rows`, `stateR.higher_low` | Proved for Witt words |
| HighGap | `WittCarryAtlas.Binomial.WideTail.ratio` | A tail of g zeros adds 2g to the ratio. | `WideTail.iterate` | Proved for Witt words |
| HighGap | `WittCarryAtlas.Binomial.five_gap` | Either relative sign at 5 with tail invariant and arbitrary depth and positive gap targets. | `wide_interior`, `tie_gap`, `double_gap` | Proved for Witt words |
| HighGap | `WittCarryAtlas.Binomial.odd_gap` | Either relative sign at 3+2g for all g, with independent depth and positive gap targets. | `three_gap`, `five_gap`, `WideTail.iterate` | Proved for Witt words |
| HighGap | `WittCarryAtlas.Binomial.upper_gap` | Independent nonzero signs at r+2g for 3 < r < 5. | `wide_interior`, `double_gap`, `WideTail.ratio` | Proved for Witt words |
| SignedGap | `WittCarryAtlas.Binomial.choose_signs` | Coprime exponents and nonzero s give nonzero i,c with siᵃ = cᵇ, since one exponent is odd. | `Nat.eq_one_of_dvd_coprimes`, `unit_sq` | Proved for field signs |
| SignedGap | `WittCarryAtlas.Binomial.signed_gap` | For 0 < b ≤ a coprime and prescribed nonzero s realize the tie and matching signs with any depth minimum and any positive common gap. | `choose_signs`, `interior_gap`, `middle_gap`, `tie_gap`, `one_same`, `one_opposite`, `odd_gap`, `upper_gap` | Proved for Witt words |

### 12.3d · Finite signed cancellation

Use the unhalved top degree M of A. The top degree of B is 3M+2. An identity forces M to divide 2b. Choosing depth at least 2b+1 therefore guarantees a nonzero residual independently of the classification in 12.4. The empty word has first degree at most two and is excluded by the same choice.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| Prescribed | `WittCarryAtlas.Binomial.degree_dvd` | For a nonzero scalar, any residual identity forces the degree of A to divide 2b. | `A_top`, `B_top`, `natDegree_pow` | Proved for Witt words |
| Prescribed | `WittCarryAtlas.Binomial.finite_of_deep` | For positive b, nonzero scalar and d > 2b the residual has finite order, with no tie or coprimality condition. | `degree_dvd`, `natTrailingDegree_le_natDegree` | Proved for Witt words |
| Prescribed | `WittCarryAtlas.Binomial.Gap.residual_window` | The matching sign at a tie with gap h gives order at least ad+h. | `window_iff`, `geom_sum₂_mul` | Proved for Witt words |
| Prescribed | `WittCarryAtlas.Binomial.prescribed_sign` | D7 with arbitrary depth lower bound, positive excess target, signed match, both unit gaps and finite order on a nonempty word. | `signed_gap`, `Gap.residual_window`, `finite_of_deep` | Proved for Witt words |
| Prescribed | `WittCarryAtlas.Binomial.prescribed_orders` | For all coprime 0 < b ≤ a, nonzero prescribed sign and h > 0, a nonempty word has finite positive d,e with be = ad and ad+h ≤ o(Bᵇ−sAᵃ) < ∞. | `prescribed_sign`, `positive_orders` | Proved for Witt words |

**Verification.** Proof commits `1a5cd26`, `89284c3`, `1eda8b0`, `f73d07f`, `bfd7e01`, `c688504`, `6e843a5`, `4595425` and `6b0c046`. On this branch the [standard checks](README.md#build-and-audit) passed with 2,415 Lake jobs and 2,035 audited public declarations. Only propext, Classical.choice and Quot.sound occur. The declaration map and regenerated signatures cover all entries. All preceding signatures are unchanged. The shortcut scan was clean. With Python 3.13.9 the quick suite, tripling, extended coverage, literal table comparison, scale nine and all 1,456 nonzero extensions passed. The [independent replay](../CHECKS.md#signed-binomial-cancellation) matched byte for byte. The 1,092 nonempty tests used inclusive cutoff 256, 1,264 returns on 316 stems included 132 strict cases through at most 1,080, and 108 endpoint and finishing tests reached at most 10,701. The three 8/7 examples used inclusive caps 73, 1,305 and 23,409. No new finite certificate was needed.

## Milestone 12.4 results

[Binomial §1, D9](../research/arithmetic/astra/binomial/README.md#exact-identity-is-exceptional), base `112eabd944c3e0ea41637e9ec197e55cb86e51ab` on `codex/lean-12-4`. Proof commits `3093be8` and `faeeb96`. No dependence on 12.3, coprimality, safety or reflection.

| Source | Lean declaration | Hypotheses and scope | Key dependencies | Status |
|---|---|---|---|---|
| IdentityValues | `WittCarryAtlas.Binomial.A_eval_neg_one` | Every ternary word has A(−1) = 0. | Witt map, Teichmüller negation at −1 and disjoint addition | Proved for Witt words |
| IdentityValues | `WittCarryAtlas.Binomial.A_eval_one` | A(1) is 1 exactly for words of ones, including the empty word, and 0 otherwise. | `verschiebung_zmod`, disjoint addition and induction on the digits | Proved for Witt words |
| Identity | `WittCarryAtlas.Binomial.no_identity` | For w nonempty, a ≥ 0, b > 0 and s ≠ 0, Bᵇ ≠ sAᵃ. | `A_top`, `B_top`, values at ±1, root multiplicities, `d_eq_W_iff`, `H_odd`, `first_of_square_lt` | Proved for Witt words |
| Identity | `WittCarryAtlas.Binomial.identity_iff` | For a ≥ 0, b > 0 and s ≠ 0, Bᵇ = sAᵃ iff w is empty, a = 4b and s = (−1)ᵇ. | `no_identity`, top degrees, `empty_identity`, `A_ne_zero` | Proved for Witt words |

**Argument and scope.** The [reflection argument](../geometry/three-points.md#why-there-are-two-different-measurements) separates a symmetric sum of three Teichmüller terms from the zeroth digit. Adding that digit back to a vector with zeroth coordinate zero has disjoint support. The formal proof needs only the values at the two nonzero points. At each root of A, the identity forces N·r = (3N+2)·m for N = deg A and multiplicities m in A and r in B. Thus N divides 2m and r > 2m. The roots at 0 and −1 leave no room for 1. The carry test at 1 excludes every zero digit, which suffices to apply the odd run law to the word or its extension by 1. Both cases contradict 2d ≥ N at positive length. The empty case uses the degree-8 certificate from 12.1. The assumption b > 0 excludes a = b = 0 and s = 1, which gives an identity on every word. Reflection itself, its stopping bound and the normalized excess question remain outside this result.

## Verification

[Build instructions and pins](README.md#build-and-audit) use Lean and mathlib v4.30.0.

| Command | Observed result |
|---|---|
| `lake build` in `lean/` | Build completed successfully (2417 jobs). Lake reported 61 s for the degree-45 certificate in Small17. In 08.1, rebuilding the row engine and certificates with dependencies cached took 160.91 s wall time. Lake reported 3.1 s for degree 5, 80 s for degree 13 and 141 s for degree 15, with overlapping jobs. |
| `lake env lean Audit.lean` in `lean/` | All 1613 public theorems and 426 definitions or abbreviations audited. Only `propext`, `Classical.choice` and `Quot.sound` occur. |
| `python3 check.py` at the repository root | Quick checks passed with Python 3.13.9. Both graph audits, ten examples and the certificate check (52 patterns, 32,768 itineraries) ran. These are independent computations. |
| [12.2 regression commands](README.md#build-and-audit) | Python 3.13.9 with assertions. Quick checks, tripling, extended coverage, literal comparison, scale nine and 1,456 nonzero extensions passed. |
| [12.2 binomial replay](../CHECKS.md#signed-binomial-cancellation) | C++17/GMP and Python reproduced [checks.txt](../research/arithmetic/astra/binomial/checks.txt) byte for byte. Inclusive degree 256 for lengths 0–6 with 1,092 nonempty tests (relative caps 32 and 96), 1,264 double repeats on 316 stems including 132 strict cases through at most 1,080, 108 finishing and endpoint cases through at most 10,701. The 8/7 examples used caps 73, 1,305 and 23,409 and relative caps 1, 9 and 81. Finite evidence only. |
| `python3 tools/zero_search.py` in `lean/` | Both predictions passed on 349 distinct selected words, with recomputation beyond graph overflow. |
| `python3 exploration/symmetry.py --jobs 6 --length 9` at root | 960 sample prefixes and the exhaustive short-prefix search reported no symmetry failure. |
| `python3 exploration/block_identity.py` with SymPy | Both signs passed through weights 21, 27 and 54. |
| `python3 exploration/row_checks.py` | Full-degree checks at primes 2, 3 and 5 passed for 216 coordinates, 32 discrepancies and 203 digit updates. |
| [Fifth-coordinate tests](../exploration/fifth-coordinate.md#reproduce-the-checks) | Python reference on 20 words, GMP comparisons, 960 selected and 80 extra descents, and 214 sixth-coordinate probes passed. Finite evidence only. |
| [Research checks](../CHECKS.md#fourth-coordinate-and-consecutive-zeros) | All 960 fourth-coordinate and four-zero tests passed. Regenerating `descending.csv` reproduced every byte. |
| `python3 exploration/scalar_bounds.py` | Both signs, indices 1–15, 52,476 coefficients through the second survivors passed. |
| [Higher discrepancy checks](../exploration/six-seven.md#reproduction) | `scalar_windows.py` and `six_seven.py --limit 4` passed. The full eight-worker GMP rerun reproduced `six_seven.csv` byte for byte for all 1,040 words. Finite evidence only. |
| `python3 exploration/run_leading.py` | Through length six, 1,093 words with 278 zero, 404 positive and 411 negative coefficients. The depth-ten GMP run checked 88,573 words with counts 31,730, 28,416 and 28,427 respectively. |
| `python3 exploration/internal_powers.py` and `power_boundary.py` with GMP for the latter | 1,448 augmented graph states, both local checks, the boundary family through j=9 and both continuation sets passed. Finite evidence only. |
| `python3 exploration/run_boundary.py` | All 1,093 default windows passed. With `--stream` from `power_tree 12 7` and `--window-depth 8`, 797,161 orders, 9,841 short windows and 1,404 opposed windows passed. The window samples overlap. |
| `python3 exploration/growth_checks.py` with the same stream | Scalar tests through index 10 and 797,148 three-step checks passed. Graph tests reported overflow separately. These finite checks supply no proof assumptions. |
| `python3 exploration/opposed_indices.py --limit 20` | All three matrix constructions through index 20, full recurrence through index 5 and four short representatives passed. |
| [Opposed checks](../exploration/opposed.md#verification-and-scope) with GMP, `--depth 12 --centers 4 --extra --large --formal 9` | All 1,404 opposed words matched in degree and sign. The 224 interval rows reproduced the tracked CSV byte for byte. The extra and large cases passed. The recurrence sweep reached center length 18. |
| `python3 exploration/tripling.py` | Both signs, indices 0–14, all 841,434 scalar checks passed. The first weight excluded by the open interval in the arithmetic scan occurs at (14,22). |
| `python3 verify.py` from `ternary/cancellation/` | 1,456 nonzero extensions passed. The computed transition table remains independent evidence. |
| [Count check](../exploration/06-2.md#counting-ties) with the GMP suffix executable | All 1,897 pairs across five prefixes passed the depth and tie checks. Independent finite evidence. |
| [Gap checks](../exploration/06-3.md#reproduce-from-the-repository-root) | Both Python scripts passed. The C++ scan reproduced the tracked results byte for byte, including 29,040 repeated-digit checks. Apple Clang used a local standard-header shim for GNU `bits/stdc++.h`. |
| `python3 exploration/gap_counts.py` with GMP tree and suffix executable | All 1,636 recurrence checks from n = 2, 7,376 suffix checks and 6,560 independent two-zero comparisons passed. The 14 failures at n = 1 matched the defect law. No exceptional witness was found in this finite sample. |
| [Five comparisons](../exploration/five_windows.cpp) | 29,524 words tested through length nine. All 19,682 index-zero windows fit. Higher windows were clipped at 729 where needed. Endpoint discrepancies occurred at indices 0–2. |
| [Witness checks](../exploration/tie_spectrum.py) | 76,496 low cases through length 11, 29,524 tie constructions and 10,742 distinct direct decline checks passed. The 3,802 two-step graph comparisons are independent evidence only. |
| [Growth checks](../exploration/growth_checks.py) | 797,148 three-step checks and scalar comparisons through index 10 passed. Both scripts reused the depth-12 GMP tree from 06.3. The graph calculations treat overflow separately. |
| `python3 exploration/coverage08.py --extended` | All six pilot tables passed product and independent ghost checks through K = 27, including both K = 12 returns. Only K = 5, 13 and 15 have full Lean graph certificates. |
| `python3 lean/tools/coverage_table.py --check` | All three regenerated arrays match the Lean literals. The generator is outside the proof dependencies. |
| `python3 exploration/scale_nine.py` | The four signed integer-ghost checks, 730 one-zero and 2,224 two-zero comparisons passed. The experimental spectrum through 243 split into 11, 17 and 5 distinct pairs. |
| [Independent signed checks](../exploration/08-3.md#checks) with `--length 7 --jobs 7` | The 490 labels, 112 explicit constructions, 2,186 unit endings and 7,400 zero checks passed. The additional `--threshold` run checked all 32 equal-sign rises and the next signed step. This is finite evidence. |
| [08.4 checks](../exploration/08-4.md#reproduction-and-suggested-order) using the depth-12 GMP tree and suffix program | `crossing_pairs.py --length 11 --jobs 7` checked 10,592 trapped words and 3,360 crossings. The 1,680 equal-sign windows and 912 child comparisons passed. The separate cancellation-size matching failed at lengths 9–11 as reported. |
| [Equal](../exploration/equal_stems.py) and [opposite](../exploration/opposite_stems.py) stem checks | Both scripts passed with seven workers, including 576 signed predictions on each side and the recurrence comparisons through 243 pairs. `opposite_stems.csv` matched byte for byte. The [independent Python check](../exploration/opposite_check.py) confirmed 16 seed identities and 64 final responses. These calculations supply no premises to Lean. |
| [08.5 entry experiment](../exploration/entry-sources.md#5-checks-and-remaining-questions) with `--jobs 8 --full` | All 17,544 entry windows, 6,741 repeated survivors and 64 return windows passed. Direct checks reached depth 34,992. Python integer ghosts independently confirmed the seed and first return. A separate scan checked equality of the excess to $8m/15$ for both signs at all 6,364 two-unit sources with $15\mid m$ through source length 11. None matched. |
| [Corrected series experiments](../exploration/stem-rays.md) | `stem_rays.py` reproduced 776 series transitions and 136 persistent obstructions per sign class. Both updated stem drivers passed through 243 repeated pairs. These experiments and the paper insertion bound are independent of the formal dependency map. |
| [08.6 signed collision](../exploration/signed-cancellation.md#reproduction) with six workers and the large check | The CSV matched byte for byte. All 18 comparisons, 32 extensions and the 48-input search reproduced the reported results. The two direct insertion computations both gave degree 460,161 and sign −1. These insertion results are experimental. |
| [08.7 search and coefficients](../exploration/ratio-seventeen.md#reproduction) | The 2,092 sorted sources matched the published SHA-256. All 3,716 safety checks and 152 sampled pair edges passed. The original seven data columns matched byte for byte before and after restoring the missing eighth column. |
| [Cubed-coordinate check](../exploration/ratio_models.py) | All eight exhausted cases agreed by direct polynomial division, including both requested siblings. The other cases split into 3,744 low and 408 high with nontriadic first errors. These computations are outside the Lean proofs. |
| `python3 foundations/doubling_check.py` at root | 9,072 scalar congruences for four primes, six row indices and nine representatives. Integer ghost calculations for 10,547 prefixes reproduced all first terms and population counts across 15 prime and length pairs, with terminal choices factored out. Silent responses were tested through the degree cutoff. |
| `python3 -B foundations/binary_regression.py` at root | Archive comparisons for the low-order counts and branch balance passed through length 20. Independent packed ghosts through degree 96 reproduced the active histograms, sibling identity and order comparisons for 2,047 interiors through length 12. The degree-75 example leaves 11 active cases unresolved. |
| [Rational checks](../ratios/rational/run.sh) and `python identities.py` in a disposable copy | The weighted identities, block comparisons, sample construction, certificate verifier and both GMP output comparisons passed. The finite exit certificate remains outside the formal dependency chain. |
| [Additional block and tail checks](tools/ratio_cases.py) with the compiled [ghost solver](../ratios/rational/direct.cpp) | All 48 order pairs matched, including both endpoint behaviors and the exceptional tail 1101100. |
| `python3 lean/tools/exit_rows.py --check` at root | The 52 literal rows agree with the CSV, including conversion of F indices to exponents. Rebuilding the independent Python certificate in a disposable copy also gave a byte-identical CSV. |
| `python3 verify_certificate.py` and `python3 descent.py` in ratios/rational | The original exhaustive check and compact checker passed. The latter found 108 leaves and 215 nodes. Its 65,792 single-segment cases gave 33,024 even-base reductions, 1,032 endpoints, 31,431 class 8 exits and 305 pattern exits. These numerical tests supply no proof assumptions. |
| [10.3 numerical checks](../ratios/rational/word-ops.md#5-reproduction) in a disposable copy | The rational construction grid checked 12,177 targets. The word tests passed 3,528 constructor operations, 2,832 eligible short-input operations, 73 direct GMP words through order 26,784, 1,152 integer-tail rewrites, 17 fixed additions and 119 related-pair sums. The experiments also rejected an illegal G₁ and insufficient precision. |
| Fixed-point cross-check using exact fractions | Forward order arithmetic for 10 repetitions at each E index 1–4 and F index 2–4 matched the factor 54·2^k. Both reciprocal square tests were negative at each index 1–100. These checks are independent of the all-index Lean proofs. |
| Coverage and signatures | Every public declaration occurs once in the audit and map. The signature block matches the generated `#check` output. The source scan found no prohibited shortcuts. |
| Combined 12.3 and 12.4 | All 2,039 declarations match the source, audit, status map and generated signatures. All 1,982 signatures from integrated 12.4 and all 2,035 from the independent 12.3 branch are preserved. The six standard Python checks passed. |
| 12.4 build, audit and signatures | `lake build` passed (2,407 jobs). `lake env lean Audit.lean` reported only `propext`, `Classical.choice` and `Quot.sound`. All 1,982 public declarations occur once in the audit and map. Generated `#check` signatures retained all 1,978 prior entries. The shortcut scan was clean. |
| [12.4 regressions](README.md#build-and-audit) and [binomial replay](../CHECKS.md#signed-binomial-cancellation) | Python 3.13.9 passed quick checks, tripling, extended coverage, table comparison, scale nine and 1,456 nonzero extensions. The C++17/GMP replay matched [checks.txt](../research/arithmetic/astra/binomial/checks.txt) byte for byte. Lengths 0–6 used inclusive cap 256 for the empty identity and 1,092 nonempty tests (relative caps 32 and 96). There were 1,264 returns on 316 stems (132 strict, cap ≤ 1,080), 108 endpoint and finishing tests (cap ≤ 10,701) and three 8/7 examples (caps 73, 1,305 and 23,409 with relative caps 1, 9 and 81). These finite checks supply no proof assumptions. |

## Exact signatures

Lean's `#check` output for the public declarations follows. The examples
use `Polynomial.X : Polynomial (ZMod 3)` and the orders marked with
`↑` are coerced from natural numbers to `ℕ∞`.

```text
WittCarryAtlas.HasOrder.{u_1} {K : Type u_1} [Field K] (f : Polynomial K) (n : ℕ) : Prop

WittCarryAtlas.not_hasOrder_zero.{u_1} {K : Type u_1} [Field K] (n : ℕ) : ¬WittCarryAtlas.HasOrder 0 n

WittCarryAtlas.HasOrder.coeff_ne_zero.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : f.coeff m ≠ 0

WittCarryAtlas.hasOrder_iff.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ} :
  WittCarryAtlas.HasOrder f m ↔ (∀ i < m, f.coeff i = 0) ∧ f.coeff m ≠ 0

WittCarryAtlas.lt_order_iff.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ} :
  ↑m < f.trailingDegree ↔ ∀ i ≤ m, f.coeff i = 0

WittCarryAtlas.HasOrder.mul.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m n : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g n) : WittCarryAtlas.HasOrder (f * g) (m + n)

WittCarryAtlas.HasOrder.sq.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : WittCarryAtlas.HasOrder (f ^ 2) (2 * m)

WittCarryAtlas.HasOrder.coeff_sq.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : (f ^ 2).coeff (2 * m) = f.coeff m ^ 2

WittCarryAtlas.HasOrder.sub_of_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m n : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g n) (hne : m ≠ n) :
  WittCarryAtlas.HasOrder (f - g) (min m n)

WittCarryAtlas.HasOrder.sub_of_coeff_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g m) (hne : f.coeff m ≠ g.coeff m) :
  WittCarryAtlas.HasOrder (f - g) m

WittCarryAtlas.HasOrder.lt_sub_iff.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g m) :
  ↑m < (f - g).trailingDegree ↔ f.coeff m = g.coeff m

WittCarryAtlas.Ternary.IsSign (b : ZMod 3) : Prop

WittCarryAtlas.Ternary.order_of_ne {A B : Polynomial (ZMod 3)} {d e : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B e) (hne : e ≠ 2 * d) (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.HasOrder (B - Polynomial.C b * A ^ 2) (min e (2 * d))

WittCarryAtlas.Ternary.cancels_iff {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d) :
  (B - Polynomial.C b * A ^ 2).coeff (2 * d) = 0 ↔ b = B.coeff (2 * d)

WittCarryAtlas.Ternary.unique_cancelling_sign {A B : Polynomial (ZMod 3)} {d : ℕ} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B (2 * d)) :
  ∃! b, WittCarryAtlas.Ternary.IsSign b ∧ (B - Polynomial.C b * A ^ 2).coeff (2 * d) = 0

WittCarryAtlas.Ternary.order_gt_iff {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B (2 * d)) (hb : WittCarryAtlas.Ternary.IsSign b) :
  ↑(2 * d) < (B - Polynomial.C b * A ^ 2).trailingDegree ↔ b = B.coeff (2 * d)

WittCarryAtlas.Ternary.order_of_other_sign {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3}
  (hA : WittCarryAtlas.HasOrder A d) (hB : WittCarryAtlas.HasOrder B (2 * d)) (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : b ≠ B.coeff (2 * d)) : WittCarryAtlas.HasOrder (B - Polynomial.C b * A ^ 2) (2 * d)

WittCarryAtlas.Ternary.tie_iff_orders_ne {A B : Polynomial (ZMod 3)} {d e : ℕ} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B e) :
  e = 2 * d ↔ (B - Polynomial.C 1 * A ^ 2).trailingDegree ≠ (B - Polynomial.C (-1) * A ^ 2).trailingDegree

WittCarryAtlas.Examples.one_step_rise :
  WittCarryAtlas.HasOrder (Polynomial.X ^ 4 + Polynomial.X ^ 5 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2) 5 ∧
    WittCarryAtlas.HasOrder (Polynomial.X ^ 4 + Polynomial.X ^ 5 - Polynomial.C (-1) * (Polynomial.X ^ 2) ^ 2) 4

WittCarryAtlas.Examples.complete_cancellation :
  Polynomial.X ^ 4 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2 = 0 ∧
    (Polynomial.X ^ 4 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2).trailingDegree = ⊤ ∧
      WittCarryAtlas.HasOrder (Polynomial.X ^ 4 - Polynomial.C (-1) * (Polynomial.X ^ 2) ^ 2) 4

WittCarryAtlas.Witt.response.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (x : WittVector p R) (t : R)
  (n : ℕ) : R

WittCarryAtlas.Witt.map_response.{u_1, u_2} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] {S : Type u_2}
  [CommRing S] (f : R →+* S) (x : WittVector p R) (t : R) (n : ℕ) :
  f (WittCarryAtlas.Witt.response x t n) = WittCarryAtlas.Witt.response ((WittVector.map f) x) (f t) n

WittCarryAtlas.Witt.coeff_add_of_zero_below.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (x y : WittVector p R) {n : ℕ} (hy : ∀ i < n, y.coeff i = 0) : (x + y).coeff n = x.coeff n + y.coeff n

WittCarryAtlas.Witt.response_congr.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] {x y : WittVector p R}
  (t : R) {n : ℕ} (h : ∀ i < n, x.coeff i = y.coeff i) :
  WittCarryAtlas.Witt.response x t n = WittCarryAtlas.Witt.response y t n

WittCarryAtlas.Witt.add_teichmuller_coeff_congr.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  {x y : WittVector p R} (t : R) {n : ℕ} (h : ∀ i ≤ n, x.coeff i = y.coeff i) :
  (x + (WittVector.teichmuller p) t).coeff n = (y + (WittVector.teichmuller p) t).coeff n

WittCarryAtlas.Witt.input {p : ℕ} (w : List (ZMod p)) : WittVector p (Polynomial (ZMod p))

WittCarryAtlas.Witt.input_zero {p : ℕ} (w : List (ZMod p)) : (WittCarryAtlas.Witt.input w).coeff 0 = 1

WittCarryAtlas.Witt.input_interior {p : ℕ} (w : List (ZMod p)) {i : ℕ} (hi : i < w.length) :
  (WittCarryAtlas.Witt.input w).coeff (i + 1) = Polynomial.C w[i]

WittCarryAtlas.Witt.input_padding {p : ℕ} (w : List (ZMod p)) {i : ℕ} (hi : w.length ≤ i) :
  (WittCarryAtlas.Witt.input w).coeff (i + 1) = 0

WittCarryAtlas.Witt.input_append_zero {p : ℕ} (w : List (ZMod p)) :
  WittCarryAtlas.Witt.input (w ++ [0]) = WittCarryAtlas.Witt.input w

WittCarryAtlas.Witt.input_nil {p : ℕ} [Fact (Nat.Prime p)] : WittCarryAtlas.Witt.input [] = 1

WittCarryAtlas.Witt.U {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.A {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.B {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.d {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : ℕ∞

WittCarryAtlas.Witt.e {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : ℕ∞

WittCarryAtlas.Witt.d_eq_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (n : ℕ) :
  WittCarryAtlas.Witt.d w = ↑n ↔ WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A w) n

WittCarryAtlas.Witt.e_eq_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (n : ℕ) :
  WittCarryAtlas.Witt.e w = ↑n ↔ WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B w) n

WittCarryAtlas.Witt.U_eq_coeff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.U w = (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 1)

WittCarryAtlas.Witt.B_eq_sub_coeff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.B w =
    (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 2) -
      (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 1)

WittCarryAtlas.Witt.response_append {p : ℕ} [Fact (Nat.Prime p)] (w v : List (ZMod p)) :
  WittCarryAtlas.Witt.response (WittCarryAtlas.Witt.input (w ++ v)) Polynomial.X (w.length + 1) =
    WittCarryAtlas.Witt.U w

WittCarryAtlas.Ternary.response_one.{u_1} {R : Type u_1} [CommRing R] (t : R) :
  WittCarryAtlas.Witt.response 1 t 1 = -t - t ^ 2

WittCarryAtlas.Ternary.U_nil : WittCarryAtlas.Witt.U [] = -Polynomial.X - Polynomial.X ^ 2

WittCarryAtlas.Ternary.d_nil : WittCarryAtlas.Witt.d [] = 1

WittCarryAtlas.Witt.coeff_add_verschiebung_iterate.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (x y : WittVector p R) (n k : ℕ) : (x + (⇑WittVector.verschiebung)^[n] y).coeff (n + k) = (x.shift n + y).coeff k

WittCarryAtlas.Witt.input_append_digit {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.input (w ++ [b]) =
    WittCarryAtlas.Witt.input w +
      (⇑WittVector.verschiebung)^[w.length + 1] ((WittVector.teichmuller p) (Polynomial.C b))

WittCarryAtlas.Witt.U_append_zero {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.U (w ++ [0]) = WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w

WittCarryAtlas.Witt.U_append_digit {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.U (w ++ [b]) =
    WittCarryAtlas.Witt.U (w ++ [0]) +
      WittCarryAtlas.Witt.response ((WittVector.teichmuller p) (WittCarryAtlas.Witt.A w)) (Polynomial.C b) 1

WittCarryAtlas.Ternary.teichmuller_carry.{u_1} {R : Type u_1} [CommRing R] (a b : R) :
  WittCarryAtlas.Witt.response ((WittVector.teichmuller 3) a) b 1 = -(a ^ 2 * b) - a * b ^ 2

WittCarryAtlas.Ternary.U_append_sign (w : List (ZMod 3)) {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.U (w ++ [b]) = WittCarryAtlas.Witt.B w - Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.order_sub_of_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K}
  (hne : f.trailingDegree ≠ g.trailingDegree) : (f - g).trailingDegree = min f.trailingDegree g.trailingDegree

WittCarryAtlas.Ternary.d_append_sign_of_ne {w : List (ZMod 3)} {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : WittCarryAtlas.Witt.e w ≠ 2 * WittCarryAtlas.Witt.d w) :
  WittCarryAtlas.Witt.d (w ++ [b]) = min (WittCarryAtlas.Witt.e w) (2 * WittCarryAtlas.Witt.d w)

WittCarryAtlas.Ternary.d_append_sign_eq_top_iff {b : ZMod 3} (w : List (ZMod 3))
  (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.d (w ++ [b]) = ⊤ ↔ WittCarryAtlas.Witt.B w = Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.Ternary.d_append_sign_gt_iff {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) (hb : WittCarryAtlas.Ternary.IsSign b) :
  ↑(2 * n) < WittCarryAtlas.Witt.d (w ++ [b]) ↔ b = (WittCarryAtlas.Witt.B w).coeff (2 * n)

WittCarryAtlas.Ternary.d_append_other_sign {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : b ≠ (WittCarryAtlas.Witt.B w).coeff (2 * n)) : WittCarryAtlas.Witt.d (w ++ [b]) = ↑(2 * n)

WittCarryAtlas.Ternary.unique_cancelling_digit {w : List (ZMod 3)} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) :
  ∃! b, WittCarryAtlas.Ternary.IsSign b ∧ ↑(2 * n) < WittCarryAtlas.Witt.d (w ++ [b])

WittCarryAtlas.Ternary.children_ne_iff_finite_tie (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.d (w ++ [1]) ≠ WittCarryAtlas.Witt.d (w ++ [-1]) ↔
    ∃ n, WittCarryAtlas.Witt.d w = ↑n ∧ WittCarryAtlas.Witt.e w = ↑(2 * n)

WittCarryAtlas.Witt.d_append_zero_eq_top_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.d (w ++ [0]) = ⊤ ↔ WittCarryAtlas.Witt.A w = -WittCarryAtlas.Witt.B w

WittCarryAtlas.Witt.d_append_zero_of_ne {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)}
  (hne : WittCarryAtlas.Witt.d w ≠ WittCarryAtlas.Witt.e w) :
  WittCarryAtlas.Witt.d (w ++ [0]) = min (WittCarryAtlas.Witt.d w) (WittCarryAtlas.Witt.e w)

WittCarryAtlas.Witt.d_append_zero_gt_iff {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)} {n : ℕ}
  (hd : WittCarryAtlas.Witt.d w = ↑n) (he : WittCarryAtlas.Witt.e w = ↑n) :
  ↑n < WittCarryAtlas.Witt.d (w ++ [0]) ↔ (WittCarryAtlas.Witt.A w).coeff n = -(WittCarryAtlas.Witt.B w).coeff n

WittCarryAtlas.Witt.d_append_zero_of_coeff_ne {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)} {n : ℕ}
  (hd : WittCarryAtlas.Witt.d w = ↑n) (he : WittCarryAtlas.Witt.e w = ↑n)
  (hne : (WittCarryAtlas.Witt.A w).coeff n ≠ -(WittCarryAtlas.Witt.B w).coeff n) : WittCarryAtlas.Witt.d (w ++ [0]) = ↑n

WittCarryAtlas.HasOrder.coeff_sq_succ.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : (f ^ 2).coeff (2 * m + 1) = 2 * f.coeff m * f.coeff (m + 1)

WittCarryAtlas.Certificates.Table : Type

WittCarryAtlas.Certificates.entry (t : WittCarryAtlas.Certificates.Table) (i r k : ℕ) : ℤ

WittCarryAtlas.Certificates.conv (a b : ℕ → ℤ) (k : ℕ) : ℤ

WittCarryAtlas.Certificates.conv_coeff {a b : ℕ → ℤ} {f g : Polynomial ℤ} {N : ℕ} (ha : ∀ i ≤ N, a i = f.coeff i)
  (hb : ∀ i ≤ N, b i = g.coeff i) (k : ℕ) : k ≤ N → WittCarryAtlas.Certificates.conv a b k = (f * g).coeff k

WittCarryAtlas.Certificates.digit (w : List ℤ) (i : ℕ) : ℤ

WittCarryAtlas.Certificates.check (w : List ℤ) (t : WittCarryAtlas.Certificates.Table) (m N : ℕ) : Bool

WittCarryAtlas.Certificates.word (w : List ℤ) : List (ZMod 3)

WittCarryAtlas.Certificates.check_sound {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {m N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t m N = true) {i k : ℕ} (hi : i ≤ m) (hk : k ≤ N) :
  ((WittCarryAtlas.Witt.input (WittCarryAtlas.Certificates.word w) + (WittVector.teichmuller 3) Polynomial.X).coeff
          i).coeff
      k =
    ↑(WittCarryAtlas.Certificates.entry t i 0 k)

WittCarryAtlas.Certificates.A_coeff {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t (w.length + 2) N = true) (k : ℕ) :
  k ≤ N →
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Certificates.word w)).coeff k =
      ↑(WittCarryAtlas.Certificates.entry t (w.length + 1) 0 k)

WittCarryAtlas.Certificates.B_coeff {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t (w.length + 2) N = true) (k : ℕ) :
  k ≤ N →
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Certificates.word w)).coeff k =
      ↑(WittCarryAtlas.Certificates.entry t (w.length + 2) 0 k - WittCarryAtlas.Certificates.entry t (w.length + 1) 0 k)

WittCarryAtlas.Certificates.first_of_prefix {N : ℕ} {f : Polynomial (ZMod 3)} {a : ℕ → ℤ}
  (h : ∀ k ≤ N, f.coeff k = ↑(a k)) (n : ℕ) (c : ZMod 3) (hn : n ≤ N) (hc : c ≠ 0) (hz : ∀ (k : Fin n), ↑(a ↑k) = 0)
  (he : ↑(a n) = c) : WittCarryAtlas.HasOrder f n ∧ f.coeff n = c

WittCarryAtlas.Certificates.above_of_prefix {N : ℕ} {f : Polynomial (ZMod 3)} {a : ℕ → ℤ}
  (h : ∀ k ≤ N, f.coeff k = ↑(a k)) (hz : ∀ (k : Fin (N + 1)), ↑(a ↑k) = 0) : ↑N < f.trailingDegree

WittCarryAtlas.Examples.witness_1 :
  WittCarryAtlas.Witt.d [1] = 2 ∧
    WittCarryAtlas.Witt.e [1] = 4 ∧ (WittCarryAtlas.Witt.A [1]).coeff 2 = -1 ∧ (WittCarryAtlas.Witt.B [1]).coeff 4 = 1

WittCarryAtlas.Examples.branch_coeffs {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  (WittCarryAtlas.Witt.A ([1] ++ [b])).coeff 4 = 1 - b ∧ (WittCarryAtlas.Witt.A ([1] ++ [b])).coeff 5 = -b

WittCarryAtlas.Examples.witness_11 :
  WittCarryAtlas.Witt.d [1, 1] = 5 ∧
    WittCarryAtlas.Witt.e [1, 1] = 6 ∧
      (WittCarryAtlas.Witt.A [1, 1]).coeff 5 = -1 ∧ (WittCarryAtlas.Witt.B [1, 1]).coeff 6 = -1

WittCarryAtlas.Examples.witness_12 :
  WittCarryAtlas.Witt.d [1, 2] = 4 ∧
    WittCarryAtlas.Witt.e [1, 2] = 6 ∧
      (WittCarryAtlas.Witt.A [1, 2]).coeff 4 = -1 ∧ (WittCarryAtlas.Witt.B [1, 2]).coeff 6 = -1

WittCarryAtlas.Certificates.square_prefix {a : ℕ → ℤ} {f : Polynomial (ZMod 3)} {N : ℕ}
  (ha : ∀ i ≤ N, f.coeff i = ↑(a i)) (k : ℕ) : k ≤ N → (f ^ 2).coeff k = ↑(WittCarryAtlas.Certificates.conv a a k)

WittCarryAtlas.Ternary.second_difference.{u_1} {R : Type u_1} [CommRing R] [CharP R 3] (x : WittVector 3 R) :
  (x + (WittVector.teichmuller 3) 1).coeff 2 - (x + (WittVector.teichmuller 3) (-1)).coeff 2 =
    x.coeff 0 ^ 8 - x.coeff 0 ^ 4 + x.coeff 0 ^ 2 - x.coeff 0 ^ 2 * (x.coeff 1 - x.coeff 0) ^ 2

WittCarryAtlas.Ternary.A_sibling_sum (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (w ++ [1]) + WittCarryAtlas.Witt.A (w ++ [2]) = -WittCarryAtlas.Witt.B w

WittCarryAtlas.Ternary.A_sibling_difference (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (w ++ [1]) - WittCarryAtlas.Witt.A (w ++ [2]) = WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.Ternary.B_sibling_difference (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.B (w ++ [1]) - WittCarryAtlas.Witt.B (w ++ [2]) =
    WittCarryAtlas.Witt.A w ^ 8 - WittCarryAtlas.Witt.A w ^ 4 -
      WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Witt.B w ^ 2

WittCarryAtlas.Ternary.repeated_difference (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2]) =
    WittCarryAtlas.Witt.A w ^ 8 + (1 - WittCarryAtlas.Witt.A w ^ 2) * WittCarryAtlas.Witt.B w ^ 2

WittCarryAtlas.Ternary.B_sibling_coeff {w : List (ZMod 3)} {n m k : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (ha : k < 4 * n) (hab : k < 2 * n + 2 * m) :
  (WittCarryAtlas.Witt.B (w ++ [1])).coeff k = (WittCarryAtlas.Witt.B (w ++ [2])).coeff k

WittCarryAtlas.Ternary.repeated_difference_coeff {w : List (ZMod 3)} {n m k : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (ha : k < 8 * n) (hab : k < 2 * n + 2 * m) :
  (WittCarryAtlas.Witt.A (w ++ [1, 1])).coeff k - (WittCarryAtlas.Witt.A (w ++ [2, 2])).coeff k =
    (WittCarryAtlas.Witt.B w ^ 2).coeff k

WittCarryAtlas.Ternary.repeated_difference_order {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hm : m < 4 * n) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2])) (2 * m) ∧
    (WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2])).coeff (2 * m) = 1

WittCarryAtlas.Examples.prefix_10 :
  WittCarryAtlas.Witt.d [1, 0] = 2 ∧
    WittCarryAtlas.Witt.e [1, 0] = 6 ∧
      (WittCarryAtlas.Witt.B [1, 0]).coeff 6 = -1 ∧ (WittCarryAtlas.Witt.B [1, 0]).coeff 7 = 0

WittCarryAtlas.Examples.witness_101 :
  WittCarryAtlas.Witt.d [1, 0, 1] = 4 ∧
    WittCarryAtlas.Witt.e [1, 0, 1] = 8 ∧
      (WittCarryAtlas.Witt.A [1, 0, 1]).coeff 4 = -1 ∧ (WittCarryAtlas.Witt.B [1, 0, 1]).coeff 8 = 1

WittCarryAtlas.Examples.witness_102 :
  WittCarryAtlas.Witt.d [1, 0, 2] = 4 ∧
    WittCarryAtlas.Witt.e [1, 0, 2] = 8 ∧
      (WittCarryAtlas.Witt.A [1, 0, 2]).coeff 4 = 1 ∧ (WittCarryAtlas.Witt.B [1, 0, 2]).coeff 8 = -1

WittCarryAtlas.Examples.terms_101 (i : Fin 6) :
  ((WittCarryAtlas.Witt.B [1, 0, 1]).coeff (8 + ↑i), (WittCarryAtlas.Witt.A [1, 0, 1] ^ 2).coeff (8 + ↑i)) =
    ![(1, 1), (-1, -1), (0, 0), (-1, -1), (-1, 1), (0, 1)] i

WittCarryAtlas.Examples.terms_102 (i : Fin 6) :
  ((WittCarryAtlas.Witt.B [1, 0, 2]).coeff (8 + ↑i), (WittCarryAtlas.Witt.A [1, 0, 2] ^ 2).coeff (8 + ↑i)) =
    ![(-1, 1), (1, -1), (1, -1), (-1, 1), (0, 0), (-1, 0)] i

WittCarryAtlas.Examples.second_1011 :
  WittCarryAtlas.Witt.e ([1, 0, 1] ++ [1]) = 12 ∧ (WittCarryAtlas.Witt.B ([1, 0, 1] ++ [1])).coeff 12 = -1

WittCarryAtlas.Examples.second_1022 :
  WittCarryAtlas.Witt.e ([1, 0, 2] ++ [2]) = 12 ∧ (WittCarryAtlas.Witt.B ([1, 0, 2] ++ [2])).coeff 12 = 1

WittCarryAtlas.Examples.cancels_101 {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  8 < WittCarryAtlas.Witt.d ([1, 0, 1] ++ [b]) ↔ b = 1

WittCarryAtlas.Examples.cancels_102 {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  8 < WittCarryAtlas.Witt.d ([1, 0, 2] ++ [b]) ↔ b = 2

WittCarryAtlas.Examples.parent_sign_break :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A [1, 0, 1] + WittCarryAtlas.Witt.A [1, 0, 2]) 6

WittCarryAtlas.Examples.comparison_break :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B [1, 0, 1] + WittCarryAtlas.Witt.B [1, 0, 2]) 10 ∧
    WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A [1, 0, 1] ^ 2 - WittCarryAtlas.Witt.A [1, 0, 2] ^ 2) 10

WittCarryAtlas.Examples.first_split :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A [1, 0, 1, 1] - WittCarryAtlas.Witt.A [1, 0, 2, 2]) 12 ∧
    (WittCarryAtlas.Witt.A [1, 0, 1, 1] - WittCarryAtlas.Witt.A [1, 0, 2, 2]).coeff 12 = 1 ∧
      (WittCarryAtlas.Witt.A [1, 0, 1, 1] - WittCarryAtlas.Witt.A [1, 0, 2, 2]).coeff 13 = 0

WittCarryAtlas.Examples.witness_1011 :
  WittCarryAtlas.Witt.d [1, 0, 1, 1] = 12 ∧
    WittCarryAtlas.Witt.e [1, 0, 1, 1] = 12 ∧
      (WittCarryAtlas.Witt.A [1, 0, 1, 1]).coeff 12 = 1 ∧ (WittCarryAtlas.Witt.B [1, 0, 1, 1]).coeff 12 = -1

WittCarryAtlas.Examples.witness_1022 :
  WittCarryAtlas.Witt.d [1, 0, 2, 2] = 13 ∧
    WittCarryAtlas.Witt.e [1, 0, 2, 2] = 12 ∧
      (WittCarryAtlas.Witt.A [1, 0, 2, 2]).coeff 13 = -1 ∧ (WittCarryAtlas.Witt.B [1, 0, 2, 2]).coeff 12 = 1

WittCarryAtlas.Examples.witness_1012 :
  WittCarryAtlas.Witt.d [1, 0, 1, 2] = 8 ∧
    WittCarryAtlas.Witt.e [1, 0, 1, 2] = 12 ∧
      (WittCarryAtlas.Witt.A [1, 0, 1, 2]).coeff 8 = -1 ∧ (WittCarryAtlas.Witt.B [1, 0, 1, 2]).coeff 12 = -1

WittCarryAtlas.Examples.witness_1021 :
  WittCarryAtlas.Witt.d [1, 0, 2, 1] = 8 ∧
    WittCarryAtlas.Witt.e [1, 0, 2, 1] = 12 ∧
      (WittCarryAtlas.Witt.A [1, 0, 2, 1]).coeff 8 = 1 ∧ (WittCarryAtlas.Witt.B [1, 0, 2, 1]).coeff 12 = 1

WittCarryAtlas.HasOrder.coeff_mul.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m n : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g n) : (f * g).coeff (m + n) = f.coeff m * g.coeff n

WittCarryAtlas.Certificates.mul_prefix {a b : ℕ → ℤ} {f g : Polynomial (ZMod 3)} {N : ℕ}
  (ha : ∀ i ≤ N, f.coeff i = ↑(a i)) (hb : ∀ i ≤ N, g.coeff i = ↑(b i)) (k : ℕ) :
  k ≤ N → (f * g).coeff k = ↑(WittCarryAtlas.Certificates.conv a b k)

WittCarryAtlas.Ternary.repeated_separation {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hn : 0 < n) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2]))
      (min (8 * n) (2 * m)) ∧
    (WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2])).coeff (min (8 * n) (2 * m)) =
      if m = 4 * n then -1 else 1

WittCarryAtlas.Ternary.add_one_coord.{u_1} {R : Type u_1} [CommRing R] (x y : WittVector 3 R) :
  (x + y).coeff 1 = x.coeff 1 + y.coeff 1 - x.coeff 0 * y.coeff 0 * (x.coeff 0 + y.coeff 0)

WittCarryAtlas.Ternary.difference_ghost.{u_1} {R : Type u_1} [CommRing R] (y : WittVector 3 R) (j : ℕ) :
  (WittVector.ghostComponent (j + 1)) (y - WittVector.verschiebung y) =
    (WittVector.ghostComponent (j + 1)) y - 3 * (WittVector.ghostComponent j) y

WittCarryAtlas.Ternary.difference_ghost_two.{u_1} {R : Type u_1} [CommRing R] (y : WittVector 3 R) :
  have z := y - WittVector.verschiebung y;
  (WittVector.ghostComponent 2) y - 3 * (WittVector.ghostComponent 1) y =
    z.coeff 0 ^ 9 + 3 * z.coeff 1 ^ 3 + 9 * z.coeff 2

WittCarryAtlas.Ternary.difference_coords.{u_1} {R : Type u_1} [CommRing R] (y : WittVector 3 R) :
  (y - WittVector.verschiebung y).coeff 0 = y.coeff 0 ∧
    (y - WittVector.verschiebung y).coeff 1 = y.coeff 1 - y.coeff 0 ∧
      y.coeff 2 - y.coeff 1 = (y - WittVector.verschiebung y).coeff 2 - y.coeff 0 * (y.coeff 1 - y.coeff 0) * y.coeff 1

WittCarryAtlas.Ternary.prescribe_difference.{u_1} {R : Type u_1} [CommRing R] (a b c : R) :
  ∃ y,
    (y - WittVector.verschiebung y).coeff 0 = a ∧
      (y - WittVector.verschiebung y).coeff 1 = b ∧ (y - WittVector.verschiebung y).coeff 2 = c

WittCarryAtlas.Ternary.differenceRow (w : List (ZMod 3)) : WittVector 3 (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.auxC (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.differenceRow_head (w : List (ZMod 3)) :
  (WittCarryAtlas.Ternary.differenceRow w).coeff 0 = WittCarryAtlas.Witt.A w ∧
    (WittCarryAtlas.Ternary.differenceRow w).coeff 1 = WittCarryAtlas.Witt.B w

WittCarryAtlas.Ternary.B_append_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.B (w ++ [0]) =
    WittCarryAtlas.Ternary.auxC w -
      WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w * (WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w)

WittCarryAtlas.Ternary.zero_of_d_top {w : List (ZMod 3)} (hd : WittCarryAtlas.Witt.d w = ⊤) :
  WittCarryAtlas.Witt.d (w ++ [0]) = WittCarryAtlas.Witt.e w ∧
    WittCarryAtlas.Witt.B (w ++ [0]) = WittCarryAtlas.Ternary.auxC w

WittCarryAtlas.Ternary.zero_first_of_gt {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hlt : m < n) :
  WittCarryAtlas.Witt.d (w ++ [0]) = ↑m ∧ (WittCarryAtlas.Witt.A (w ++ [0])).coeff m = (WittCarryAtlas.Witt.B w).coeff m

WittCarryAtlas.Ternary.zero_product {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hlt : m < n) :
  WittCarryAtlas.HasOrder
      (WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w * (WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w))
      (n + 2 * m) ∧
    (WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w * (WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w)).coeff
        (n + 2 * m) =
      (WittCarryAtlas.Witt.A w).coeff n

WittCarryAtlas.Ternary.zero_of_aux_gt {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hlt : m < n)
  (hC : ↑(n + 2 * m) < (WittCarryAtlas.Ternary.auxC w).trailingDegree) :
  WittCarryAtlas.Witt.d (w ++ [0]) = ↑m ∧
    WittCarryAtlas.Witt.e (w ++ [0]) = ↑(n + 2 * m) ∧
      (WittCarryAtlas.Witt.B (w ++ [0])).coeff (n + 2 * m) = -(WittCarryAtlas.Witt.A w).coeff n

WittCarryAtlas.Ternary.zero_iff_aux_gt {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hlt : m < n) :
  WittCarryAtlas.Witt.d (w ++ [0]) = ↑m ∧
      WittCarryAtlas.Witt.e (w ++ [0]) = ↑(n + 2 * m) ∧
        (WittCarryAtlas.Witt.B (w ++ [0])).coeff (n + 2 * m) = -(WittCarryAtlas.Witt.A w).coeff n ↔
    ↑(n + 2 * m) < (WittCarryAtlas.Ternary.auxC w).trailingDegree

WittCarryAtlas.Ternary.zero_second_of_rise {w : List (ZMod 3)} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑n) (hr : ↑n < WittCarryAtlas.Witt.d (w ++ [0]))
  (hc : WittCarryAtlas.HasOrder (WittCarryAtlas.Ternary.auxC w) (3 * n)) :
  WittCarryAtlas.Witt.e (w ++ [0]) = ↑(3 * n) ∧
    (WittCarryAtlas.Witt.B (w ++ [0])).coeff (3 * n) = (WittCarryAtlas.Ternary.auxC w).coeff (3 * n)

WittCarryAtlas.Certificates.auxC_coeff {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {N : ℕ}
  (h : WittCarryAtlas.Certificates.check (w ++ [0]) t ((w ++ [0]).length + 2) N = true) :
  have u := WittCarryAtlas.Certificates.entry t (w.length + 1) 0;
  have v := WittCarryAtlas.Certificates.entry t (w.length + 2) 0;
  have z := WittCarryAtlas.Certificates.entry t (w.length + 3) 0;
  ∀ k ≤ N,
    (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Certificates.word w)).coeff k =
      ↑(z k - v k + WittCarryAtlas.Certificates.conv (WittCarryAtlas.Certificates.conv u fun i => v i - u i) v k)

WittCarryAtlas.Examples.next_10110 : (WittCarryAtlas.Witt.A [1, 0, 1, 1, 0]).coeff 13 = -1

WittCarryAtlas.Examples.aux_1011 :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Ternary.auxC [1, 0, 1, 1]) 36 ∧
    (WittCarryAtlas.Ternary.auxC [1, 0, 1, 1]).coeff 36 = 1

WittCarryAtlas.Examples.aux_1022 :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Ternary.auxC [1, 0, 2, 2]) 39 ∧
    (WittCarryAtlas.Ternary.auxC [1, 0, 2, 2]).coeff 39 = -1

WittCarryAtlas.Examples.witness_10110 :
  WittCarryAtlas.Witt.d [1, 0, 1, 1, 0] = 13 ∧
    WittCarryAtlas.Witt.e [1, 0, 1, 1, 0] = 36 ∧
      (WittCarryAtlas.Witt.A [1, 0, 1, 1, 0]).coeff 13 = -1 ∧ (WittCarryAtlas.Witt.B [1, 0, 1, 1, 0]).coeff 36 = 1

WittCarryAtlas.Examples.witness_10220 :
  WittCarryAtlas.Witt.d [1, 0, 2, 2, 0] = 12 ∧
    WittCarryAtlas.Witt.e [1, 0, 2, 2, 0] = 37 ∧
      (WittCarryAtlas.Witt.A [1, 0, 2, 2, 0]).coeff 12 = 1 ∧ (WittCarryAtlas.Witt.B [1, 0, 2, 2, 0]).coeff 37 = 1

WittCarryAtlas.Ternary.first_of_square_lt {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (hlt : ↑(2 * n) < WittCarryAtlas.Witt.e w) (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.d (w ++ [b]) = ↑(2 * n) ∧ (WittCarryAtlas.Witt.A (w ++ [b])).coeff (2 * n) = -b

WittCarryAtlas.Ternary.B_sibling_first {w : List (ZMod 3)} {n m k : ℕ} {c : ZMod 3} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (ha : k < 4 * n) (hab : k < 2 * n + 2 * m)
  (h : WittCarryAtlas.Witt.e (w ++ [1]) = ↑k ∧ (WittCarryAtlas.Witt.B (w ++ [1])).coeff k = c) :
  WittCarryAtlas.Witt.e (w ++ [2]) = ↑k ∧ (WittCarryAtlas.Witt.B (w ++ [2])).coeff k = c

WittCarryAtlas.Ternary.B_sibling_separation {w : List (ZMod 3)} {n m : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑m) (hn : 0 < n) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B (w ++ [1]) - WittCarryAtlas.Witt.B (w ++ [2]))
      (min (4 * n) (2 * n + 2 * m)) ∧
    (WittCarryAtlas.Witt.B (w ++ [1]) - WittCarryAtlas.Witt.B (w ++ [2])).coeff (min (4 * n) (2 * n + 2 * m)) =
      if n = m then 1 else -1

WittCarryAtlas.Examples.second_101101 :
  WittCarryAtlas.Witt.e [1, 0, 1, 1, 0, 1] = 36 ∧ (WittCarryAtlas.Witt.B [1, 0, 1, 1, 0, 1]).coeff 36 = -1

WittCarryAtlas.Examples.second_102201 :
  WittCarryAtlas.Witt.e [1, 0, 2, 2, 0, 1] = 36 ∧ (WittCarryAtlas.Witt.B [1, 0, 2, 2, 0, 1]).coeff 36 = 1

WittCarryAtlas.Examples.witness_101101 :
  WittCarryAtlas.Witt.d ([1, 0, 1, 1, 0] ++ [1]) = 26 ∧
    WittCarryAtlas.Witt.e ([1, 0, 1, 1, 0] ++ [1]) = 36 ∧
      (WittCarryAtlas.Witt.A ([1, 0, 1, 1, 0] ++ [1])).coeff 26 = -1 ∧
        (WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [1])).coeff 36 = -1

WittCarryAtlas.Examples.witness_101102 :
  WittCarryAtlas.Witt.d ([1, 0, 1, 1, 0] ++ [2]) = 26 ∧
    WittCarryAtlas.Witt.e ([1, 0, 1, 1, 0] ++ [2]) = 36 ∧
      (WittCarryAtlas.Witt.A ([1, 0, 1, 1, 0] ++ [2])).coeff 26 = 1 ∧
        (WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [2])).coeff 36 = -1

WittCarryAtlas.Examples.witness_102201 :
  WittCarryAtlas.Witt.d ([1, 0, 2, 2, 0] ++ [1]) = 24 ∧
    WittCarryAtlas.Witt.e ([1, 0, 2, 2, 0] ++ [1]) = 36 ∧
      (WittCarryAtlas.Witt.A ([1, 0, 2, 2, 0] ++ [1])).coeff 24 = -1 ∧
        (WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [1])).coeff 36 = 1

WittCarryAtlas.Examples.witness_102202 :
  WittCarryAtlas.Witt.d ([1, 0, 2, 2, 0] ++ [2]) = 24 ∧
    WittCarryAtlas.Witt.e ([1, 0, 2, 2, 0] ++ [2]) = 36 ∧
      (WittCarryAtlas.Witt.A ([1, 0, 2, 2, 0] ++ [2])).coeff 24 = 1 ∧
        (WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [2])).coeff 36 = 1

WittCarryAtlas.Examples.B_split_10110 :
  WittCarryAtlas.HasOrder
      (WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [1]) - WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [2])) 52 ∧
    (WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [1]) - WittCarryAtlas.Witt.B ([1, 0, 1, 1, 0] ++ [2])).coeff 52 = -1

WittCarryAtlas.Examples.B_split_10220 :
  WittCarryAtlas.HasOrder
      (WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [1]) - WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [2])) 48 ∧
    (WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [1]) - WittCarryAtlas.Witt.B ([1, 0, 2, 2, 0] ++ [2])).coeff 48 = -1

WittCarryAtlas.le_order_iff.{u_1} {F : Type u_1} [Field F] {f : Polynomial F} {m : ℕ} :
  ↑m ≤ f.trailingDegree ↔ ∀ i < m, f.coeff i = 0

WittCarryAtlas.order_add_ge.{u_1} {F : Type u_1} [Field F] {f g : Polynomial F} {m : ℕ} (hf : ↑m ≤ f.trailingDegree)
  (hg : ↑m ≤ g.trailingDegree) : ↑m ≤ (f + g).trailingDegree

WittCarryAtlas.order_sub_ge.{u_1} {F : Type u_1} [Field F] {f g : Polynomial F} {m : ℕ} (hf : ↑m ≤ f.trailingDegree)
  (hg : ↑m ≤ g.trailingDegree) : ↑m ≤ (f - g).trailingDegree

WittCarryAtlas.order_mul_ge.{u_1} {F : Type u_1} [Field F] {f g : Polynomial F} {m n : ℕ} (hf : ↑m ≤ f.trailingDegree)
  (hg : ↑n ≤ g.trailingDegree) : ↑(m + n) ≤ (f * g).trailingDegree

WittCarryAtlas.order_pow_ge.{u_1} {F : Type u_1} [Field F] {f : Polynomial F} {m : ℕ} (hf : ↑m ≤ f.trailingDegree)
  (k : ℕ) : ↑(k * m) ≤ (f ^ k).trailingDegree

WittCarryAtlas.coeff_mul_of_order_ge.{u_1} {F : Type u_1} [Field F] {f g : Polynomial F} {m n : ℕ}
  (hf : ↑m ≤ f.trailingDegree) (hg : ↑n ≤ g.trailingDegree) : (f * g).coeff (m + n) = f.coeff m * g.coeff n

WittCarryAtlas.Ternary.add_teichmuller_two.{u_1} {R : Type u_1} [CommRing R] (y : WittVector 3 R) (b : R) :
  have x := y.coeff 0;
  have c := y.coeff 1;
  have p := x * b * (x + b);
  (y + (WittVector.teichmuller 3) b).coeff 2 = y.coeff 2 + p * (c * (c - p) - (x ^ 2 + x * b + b ^ 2) ^ 3)

WittCarryAtlas.Ternary.B_append_sign (z : List (ZMod 3)) {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.B (z ++ [b]) =
    WittCarryAtlas.Ternary.auxC z + Polynomial.C b * WittCarryAtlas.Witt.A z ^ 4 + WittCarryAtlas.Witt.A z ^ 5 -
            WittCarryAtlas.Witt.A z ^ 7 -
          Polynomial.C b * WittCarryAtlas.Witt.A z ^ 8 +
        Polynomial.C b * WittCarryAtlas.Witt.A z ^ 2 * WittCarryAtlas.Witt.B z ^ 2 -
      WittCarryAtlas.Witt.A z ^ 4 * WittCarryAtlas.Witt.B z

WittCarryAtlas.Ternary.B_sibling_from_units (z : List (ZMod 3)) :
  WittCarryAtlas.Witt.B (z ++ [1]) - WittCarryAtlas.Witt.B (z ++ [2]) =
    WittCarryAtlas.Witt.A z ^ 8 - WittCarryAtlas.Witt.A z ^ 4 -
      WittCarryAtlas.Witt.A z ^ 2 * WittCarryAtlas.Witt.B z ^ 2

WittCarryAtlas.Ternary.K (z : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.A_repeat_sign (z : List (ZMod 3)) {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.A (z ++ [b, b]) =
    WittCarryAtlas.Ternary.auxC z - WittCarryAtlas.Witt.A z ^ 2 * WittCarryAtlas.Ternary.K z -
              Polynomial.C b * WittCarryAtlas.Witt.B z ^ 2 -
            WittCarryAtlas.Witt.A z ^ 7 -
          Polynomial.C b * WittCarryAtlas.Witt.A z ^ 8 +
        Polynomial.C b * WittCarryAtlas.Witt.A z ^ 2 * WittCarryAtlas.Witt.B z ^ 2 -
      WittCarryAtlas.Witt.A z ^ 4 * WittCarryAtlas.Witt.B z

WittCarryAtlas.Ternary.repeat_prefix {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ} (hb : WittCarryAtlas.Ternary.IsSign b)
  (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m) (hj : ↑(3 * m) ≤ WittCarryAtlas.Witt.e z) {i : ℕ} (hi : i ≤ 6 * m) :
  (WittCarryAtlas.Witt.A (z ++ [b, b])).coeff i =
    (WittCarryAtlas.Ternary.auxC z).coeff i - (WittCarryAtlas.Witt.A z ^ 2 * WittCarryAtlas.Ternary.K z).coeff i -
      b * (WittCarryAtlas.Witt.B z ^ 2).coeff i

WittCarryAtlas.Ternary.repeat_order_of_K_lt {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ}
  (hb : WittCarryAtlas.Ternary.IsSign b) (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m)
  (hj : ↑(3 * m) ≤ WittCarryAtlas.Witt.e z) (hu : ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC z).trailingDegree)
  (hk : (WittCarryAtlas.Ternary.K z).trailingDegree < ↑(4 * m)) :
  WittCarryAtlas.Witt.d (z ++ [b, b]) = ↑(2 * m) + (WittCarryAtlas.Ternary.K z).trailingDegree

WittCarryAtlas.Ternary.B_of_K_ge {z : List (ZMod 3)} {m : ℕ} (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m)
  (hk : ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K z).trailingDegree) :
  WittCarryAtlas.Witt.e z = ↑(3 * m) ∧ (WittCarryAtlas.Witt.B z ^ 2).coeff (6 * m) = 1

WittCarryAtlas.Ternary.repeat_at_six {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ} (hb : WittCarryAtlas.Ternary.IsSign b)
  (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m) (hu : ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC z).trailingDegree)
  (hk : ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K z).trailingDegree) :
  ↑(6 * m) ≤ WittCarryAtlas.Witt.d (z ++ [b, b]) ∧
    (WittCarryAtlas.Witt.A (z ++ [b, b])).coeff (6 * m) =
      (WittCarryAtlas.Ternary.auxC z).coeff (6 * m) - (WittCarryAtlas.Ternary.K z).coeff (4 * m) - b

WittCarryAtlas.Ternary.repeat_gt_iff {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ} (hb : WittCarryAtlas.Ternary.IsSign b)
  (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m) (hj : ↑(3 * m) ≤ WittCarryAtlas.Witt.e z)
  (hu : ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC z).trailingDegree) :
  ↑(6 * m) < WittCarryAtlas.Witt.d (z ++ [b, b]) ↔
    ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K z).trailingDegree ∧
      b = (WittCarryAtlas.Ternary.auxC z).coeff (6 * m) - (WittCarryAtlas.Ternary.K z).coeff (4 * m)

WittCarryAtlas.Ternary.repeat_sign_cases {z : List (ZMod 3)} {m : ℕ} (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m)
  (hu : ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC z).trailingDegree)
  (hk : ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K z).trailingDegree) :
  if (WittCarryAtlas.Ternary.auxC z).coeff (6 * m) = (WittCarryAtlas.Ternary.K z).coeff (4 * m) then
    ∀ (b : ZMod 3), WittCarryAtlas.Ternary.IsSign b → WittCarryAtlas.Witt.d (z ++ [b, b]) = ↑(6 * m)
  else ∃! b, WittCarryAtlas.Ternary.IsSign b ∧ ↑(6 * m) < WittCarryAtlas.Witt.d (z ++ [b, b])

WittCarryAtlas.Ternary.repeat_gt_iff_of_symmetry {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ}
  (hb : WittCarryAtlas.Ternary.IsSign b) (hm : 0 < m) (hx : WittCarryAtlas.Witt.d z = ↑m)
  (hu : ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC z).trailingDegree)
  (hk : ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K z).trailingDegree)
  (hs : (WittCarryAtlas.Ternary.auxC z).coeff (6 * m) = -(WittCarryAtlas.Ternary.K z).coeff (4 * m)) :
  ↑(6 * m) < WittCarryAtlas.Witt.d (z ++ [b, b]) ↔ b = (WittCarryAtlas.Ternary.K z).coeff (4 * m)

WittCarryAtlas.Ternary.differenceRow_append_zero (s : List (ZMod 3)) :
  WittCarryAtlas.Ternary.differenceRow (s ++ [0]) =
    (WittCarryAtlas.Ternary.differenceRow s).shift 1 + (WittVector.teichmuller 3) (WittCarryAtlas.Witt.A s)

WittCarryAtlas.Ternary.auxC_append_zero (s : List (ZMod 3)) :
  WittCarryAtlas.Ternary.auxC (s ++ [0]) =
    (WittCarryAtlas.Ternary.differenceRow s).coeff 3 +
      WittCarryAtlas.Witt.A s * WittCarryAtlas.Witt.B s * (WittCarryAtlas.Witt.A s + WittCarryAtlas.Witt.B s) *
        (WittCarryAtlas.Ternary.auxC s * WittCarryAtlas.Witt.B (s ++ [0]) -
          (WittCarryAtlas.Witt.B s ^ 2 + WittCarryAtlas.Witt.B s * WittCarryAtlas.Witt.A s +
              WittCarryAtlas.Witt.A s ^ 2) ^
            3)

WittCarryAtlas.Ternary.auxC_zero_precision {s : List (ZMod 3)} {m : ℕ} (hm : 0 < m) (ha : WittCarryAtlas.Witt.d s = ↑m)
  (hb : ↑(2 * m) ≤ WittCarryAtlas.Witt.e s) (hc : ↑(3 * m) ≤ (WittCarryAtlas.Ternary.auxC s).trailingDegree) :
  ↑(10 * m) ≤ (WittCarryAtlas.Ternary.auxC (s ++ [0]) - (WittCarryAtlas.Ternary.differenceRow s).coeff 3).trailingDegree

WittCarryAtlas.Ternary.symmetry_from_predecessor {s : List (ZMod 3)} {m : ℕ} (hm : 0 < m)
  (ha : WittCarryAtlas.Witt.d s = ↑m) (hb : ↑(2 * m) ≤ WittCarryAtlas.Witt.e s)
  (hc : ↑(4 * m) < (WittCarryAtlas.Ternary.auxC s - WittCarryAtlas.Witt.A s ^ 3).trailingDegree)
  (hd : ↑(6 * m) < ((WittCarryAtlas.Ternary.differenceRow s).coeff 3 - WittCarryAtlas.Witt.B s ^ 3).trailingDegree) :
  WittCarryAtlas.Witt.d (s ++ [0]) = ↑m ∧
    ↑(3 * m) ≤ WittCarryAtlas.Witt.e (s ++ [0]) ∧
      ↑(6 * m) ≤ (WittCarryAtlas.Ternary.auxC (s ++ [0])).trailingDegree ∧
        ↑(4 * m) ≤ (WittCarryAtlas.Ternary.K (s ++ [0])).trailingDegree ∧
          (WittCarryAtlas.Ternary.K (s ++ [0])).coeff (4 * m) = -(WittCarryAtlas.Witt.B s).coeff (2 * m) ∧
            (WittCarryAtlas.Ternary.auxC (s ++ [0])).coeff (6 * m) = (WittCarryAtlas.Witt.B s).coeff (2 * m)

WittCarryAtlas.Ternary.repeat_after_zero_iff {s : List (ZMod 3)} {m : ℕ} {b : ZMod 3}
  (hs : WittCarryAtlas.Ternary.IsSign b) (hm : 0 < m) (ha : WittCarryAtlas.Witt.d s = ↑m)
  (hb : ↑(2 * m) ≤ WittCarryAtlas.Witt.e s)
  (hc : ↑(4 * m) < (WittCarryAtlas.Ternary.auxC s - WittCarryAtlas.Witt.A s ^ 3).trailingDegree)
  (hd : ↑(6 * m) < ((WittCarryAtlas.Ternary.differenceRow s).coeff 3 - WittCarryAtlas.Witt.B s ^ 3).trailingDegree) :
  ↑(6 * m) < WittCarryAtlas.Witt.d (s ++ [0, b, b]) ↔ b = -(WittCarryAtlas.Witt.B s).coeff (2 * m)

WittCarryAtlas.Examples.predecessor_111 : WittCarryAtlas.Witt.d [1, 1, 1] = 6 ∧ WittCarryAtlas.Witt.e [1, 1, 1] = 15

WittCarryAtlas.Examples.bounds_1110 :
  WittCarryAtlas.Witt.d [1, 1, 1, 0] = 6 ∧
    WittCarryAtlas.Witt.e [1, 1, 1, 0] = 18 ∧
      24 < (WittCarryAtlas.Ternary.K [1, 1, 1, 0]).trailingDegree ∧
        36 < (WittCarryAtlas.Ternary.auxC [1, 1, 1, 0]).trailingDegree

WittCarryAtlas.Examples.neither_1110 {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.d ([1, 1, 1, 0] ++ [b, b]) = 36 ∧ (WittCarryAtlas.Witt.A ([1, 1, 1, 0] ++ [b, b])).coeff 36 = -b

WittCarryAtlas.Witt.response_coeff_zero.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (x : WittVector p (Polynomial R)) (n : ℕ) : (WittCarryAtlas.Witt.response x Polynomial.X n).coeff 0 = 0

WittCarryAtlas.Witt.integral_response_top {p : ℕ} [hp : Fact (Nat.Prime p)] (a : ℕ → ℤ) (ha : a 0 = 1) {n : ℕ}
  (hn : 0 < n) :
  have f := WittCarryAtlas.Witt.response (WittVector.mk p fun i => Polynomial.C (a i)) Polynomial.X n;
  f.natDegree = p ^ n - 1 ∧ f.leadingCoeff = -1

WittCarryAtlas.Witt.response_top {p : ℕ} [hp : Fact (Nat.Prime p)] (a : ℕ → ZMod p) (ha : a 0 = 1) {n : ℕ}
  (hn : 0 < n) :
  have f := WittCarryAtlas.Witt.response (WittVector.mk p fun i => Polynomial.C (a i)) Polynomial.X n;
  f.natDegree = p ^ n - 1 ∧ f.leadingCoeff = -1

WittCarryAtlas.Witt.A_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  (WittCarryAtlas.Witt.A w).natDegree = p ^ (w.length + 1) - 1 ∧ (WittCarryAtlas.Witt.A w).leadingCoeff = -1

WittCarryAtlas.Witt.B_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  (WittCarryAtlas.Witt.B w).natDegree = p ^ (w.length + 2) - 1 ∧ (WittCarryAtlas.Witt.B w).leadingCoeff = -1

WittCarryAtlas.Witt.A_ne_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : WittCarryAtlas.Witt.A w ≠ 0

WittCarryAtlas.Witt.B_ne_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : WittCarryAtlas.Witt.B w ≠ 0

WittCarryAtlas.Witt.d_bounds {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  1 ≤ WittCarryAtlas.Witt.d w ∧ WittCarryAtlas.Witt.d w ≤ ↑(p ^ (w.length + 1) - 1)

WittCarryAtlas.Witt.e_bounds {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  1 ≤ WittCarryAtlas.Witt.e w ∧ WittCarryAtlas.Witt.e w ≤ ↑(p ^ (w.length + 2) - 1)

WittCarryAtlas.Witt.d_eq_natTrailingDegree {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.d w = ↑(WittCarryAtlas.Witt.A w).natTrailingDegree

WittCarryAtlas.Witt.e_eq_natTrailingDegree {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.e w = ↑(WittCarryAtlas.Witt.B w).natTrailingDegree

WittCarryAtlas.Witt.d_ne_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : WittCarryAtlas.Witt.d w ≠ ⊤

WittCarryAtlas.Witt.e_ne_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : WittCarryAtlas.Witt.e w ≠ ⊤

WittCarryAtlas.Ternary.B_sibling_separation_word (w : List (ZMod 3)) :
  have n := (WittCarryAtlas.Witt.A w).natTrailingDegree;
  have m := (WittCarryAtlas.Witt.B w).natTrailingDegree;
  have k := min (4 * n) (2 * n + 2 * m);
  have f := WittCarryAtlas.Witt.B (w ++ [1]) - WittCarryAtlas.Witt.B (w ++ [2]);
  WittCarryAtlas.HasOrder f k ∧ f.coeff k = if n = m then 1 else -1

WittCarryAtlas.Ternary.repeated_separation_word (w : List (ZMod 3)) :
  have n := (WittCarryAtlas.Witt.A w).natTrailingDegree;
  have m := (WittCarryAtlas.Witt.B w).natTrailingDegree;
  have k := min (8 * n) (2 * m);
  have f := WittCarryAtlas.Witt.A (w ++ [1, 1]) - WittCarryAtlas.Witt.A (w ++ [2, 2]);
  WittCarryAtlas.HasOrder f k ∧ f.coeff k = if m = 4 * n then -1 else 1

WittCarryAtlas.Witt.row.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R) :
  WittVector p R

WittCarryAtlas.Witt.wordRow {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : WittVector p (Polynomial (ZMod p))

WittCarryAtlas.Witt.advance.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R)
  (b : R) : WittVector p R

WittCarryAtlas.Witt.shift_add_digit.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R)
  (n : ℕ) (b : R) :
  (y + (⇑WittVector.verschiebung)^[n] ((WittVector.teichmuller p) b)).shift (n + 1) =
    WittCarryAtlas.Witt.advance (y.shift n) b

WittCarryAtlas.Witt.suffix_append {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  (WittCarryAtlas.Witt.input (w ++ [b]) + (WittVector.teichmuller p) Polynomial.X).shift ((w ++ [b]).length + 1) =
    WittCarryAtlas.Witt.advance
      ((WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).shift (w.length + 1)) (Polynomial.C b)

WittCarryAtlas.Witt.row_zero.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R) :
  (WittCarryAtlas.Witt.row y).coeff 0 = y.coeff 0

WittCarryAtlas.Witt.row_advance.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R)
  (b : R) :
  WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.advance y b) =
    (WittCarryAtlas.Witt.row y).shift 1 +
          ((WittVector.teichmuller p) (y.coeff 0) + (WittVector.teichmuller p) b).shift 1 +
        (WittVector.teichmuller p) (y.coeff 0 + b) -
      (WittVector.teichmuller p) b

WittCarryAtlas.Witt.ghost_shift.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (y : WittVector p R)
  (j : ℕ) :
  ↑p * (WittVector.ghostComponent j) (y.shift 1) = (WittVector.ghostComponent (j + 1)) y - y.coeff 0 ^ p ^ (j + 1)

WittCarryAtlas.Witt.ghost_row_advance.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (y : WittVector p R) (b : R) (j : ℕ) :
  ↑p * (WittVector.ghostComponent j) (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.advance y b)) =
    (WittVector.ghostComponent (j + 1)) (WittCarryAtlas.Witt.row y) -
        ((y.coeff 0 + b) ^ p ^ (j + 1) - b ^ p ^ (j + 1)) +
      ↑p * ((y.coeff 0 + b) ^ p ^ j - b ^ p ^ j)

WittCarryAtlas.Witt.integralInput (p : ℕ) (w : List ℤ) : WittVector p (Polynomial ℤ)

WittCarryAtlas.Witt.integral_padding (p : ℕ) (w : List ℤ) {i : ℕ} (hi : w.length + 1 ≤ i) :
  (WittCarryAtlas.Witt.integralInput p w).coeff i = 0

WittCarryAtlas.Witt.integralSuffix (p : ℕ) [Fact (Nat.Prime p)] (w : List ℤ) : WittVector p (Polynomial ℤ)

WittCarryAtlas.Witt.integralSuffix_append {p : ℕ} [Fact (Nat.Prime p)] (w : List ℤ) (b : ℤ) :
  WittCarryAtlas.Witt.integralSuffix p (w ++ [b]) =
    WittCarryAtlas.Witt.advance (WittCarryAtlas.Witt.integralSuffix p w) (Polynomial.C b)

WittCarryAtlas.Witt.reduce_integralInput {p : ℕ} [Fact (Nat.Prime p)] (w : List ℤ) :
  (WittVector.map (Polynomial.mapRingHom (Int.castRingHom (ZMod p)))) (WittCarryAtlas.Witt.integralInput p w) =
    WittCarryAtlas.Witt.input (List.map (⇑(Int.castRingHom (ZMod p))) w)

WittCarryAtlas.Witt.reduce_integralSuffix {p : ℕ} [Fact (Nat.Prime p)] (w : List ℤ) :
  (WittVector.map (Polynomial.mapRingHom (Int.castRingHom (ZMod p)))) (WittCarryAtlas.Witt.integralSuffix p w) =
    (WittCarryAtlas.Witt.input (List.map (⇑(Int.castRingHom (ZMod p))) w) +
          (WittVector.teichmuller p) Polynomial.X).shift
      (w.length + 1)

WittCarryAtlas.Witt.reduce_wordRow {p : ℕ} [Fact (Nat.Prime p)] (v : List ℤ) :
  (WittVector.map (Polynomial.mapRingHom (Int.castRingHom (ZMod p))))
      (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p v)) =
    WittCarryAtlas.Witt.wordRow (List.map (⇑(Int.castRingHom (ZMod p))) v)

WittCarryAtlas.Witt.rational : Polynomial ℤ →+* Polynomial ℚ

WittCarryAtlas.Witt.scaled (p j : ℕ) (f : Polynomial ℤ) : Polynomial ℚ

WittCarryAtlas.Witt.carryF (p j : ℕ) (b z : Polynomial ℤ) : Polynomial ℚ

WittCarryAtlas.Witt.residual (p n j : ℕ) (x u : ℕ → Polynomial ℤ) : Polynomial ℚ

WittCarryAtlas.Witt.normalized {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) (j : ℕ) :
  Polynomial ℚ

WittCarryAtlas.Witt.scaled_mul {p : ℕ} [hp : Fact (Nat.Prime p)] (j : ℕ) (f : Polynomial ℤ) :
  WittCarryAtlas.Witt.scaled p (j + 1) (↑p * f) = WittCarryAtlas.Witt.scaled p j f

WittCarryAtlas.Witt.scaled_sub {p : ℕ} (j : ℕ) (f g : Polynomial ℤ) :
  WittCarryAtlas.Witt.scaled p j (f - g) = WittCarryAtlas.Witt.scaled p j f - WittCarryAtlas.Witt.scaled p j g

WittCarryAtlas.Witt.normalized_shift {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) (j : ℕ) :
  WittCarryAtlas.Witt.normalized (y.shift 1) j =
    WittCarryAtlas.Witt.normalized y (j + 1) - WittCarryAtlas.Witt.scaled p (j + 1) (y.coeff 0 ^ p ^ (j + 1))

WittCarryAtlas.Witt.normalized_advance {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ))
  (b : Polynomial ℤ) (j : ℕ) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.advance y b)) j =
    WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row y) (j + 1) -
        WittCarryAtlas.Witt.carryF p (j + 1) b (y.coeff 0) +
      WittCarryAtlas.Witt.carryF p j b (y.coeff 0)

WittCarryAtlas.Witt.normalized_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) :
  WittCarryAtlas.Witt.normalized y 0 = WittCarryAtlas.Witt.rational (y.coeff 0)

WittCarryAtlas.Witt.normalized_row_succ {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) (j : ℕ) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row y) (j + 1) =
    WittCarryAtlas.Witt.normalized y (j + 1) - WittCarryAtlas.Witt.normalized y j

WittCarryAtlas.Witt.normalized_row_one {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row y) 1 =
    WittCarryAtlas.Witt.rational (y.coeff 1 - y.coeff 0) + WittCarryAtlas.Witt.scaled p 1 (y.coeff 0 ^ p)

WittCarryAtlas.Witt.residual_eq_sub {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n j : ℕ) :
  WittCarryAtlas.Witt.residual p n j x.coeff (WittCarryAtlas.Witt.response x Polynomial.X) =
    WittCarryAtlas.Witt.normalized ((x + (WittVector.teichmuller p) Polynomial.X).shift n) j -
      WittCarryAtlas.Witt.normalized (x.shift n) j

WittCarryAtlas.Witt.residual_head {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n : ℕ) :
  WittCarryAtlas.Witt.residual p n 0 x.coeff (WittCarryAtlas.Witt.response x Polynomial.X) =
    WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.response x Polynomial.X n)

WittCarryAtlas.Witt.residual_eq_suffix {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List ℤ) (j : ℕ) :
  WittCarryAtlas.Witt.residual p (w.length + 1) j (WittCarryAtlas.Witt.integralInput p w).coeff
      (WittCarryAtlas.Witt.response (WittCarryAtlas.Witt.integralInput p w) Polynomial.X) =
    WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.integralSuffix p w) j

WittCarryAtlas.Witt.normalized_empty {p : ℕ} [hp : Fact (Nat.Prime p)] (j : ℕ) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p [])) j =
    WittCarryAtlas.Witt.carryF p (j + 1) 0 Polynomial.X - WittCarryAtlas.Witt.carryF p j 0 Polynomial.X -
      (WittCarryAtlas.Witt.carryF p (j + 1) 1 Polynomial.X - WittCarryAtlas.Witt.carryF p j 1 Polynomial.X)

WittCarryAtlas.Witt.normalized_append {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List ℤ) (b : ℤ) (j : ℕ) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p (w ++ [b]))) j =
    WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p w)) (j + 1) -
        WittCarryAtlas.Witt.carryF p (j + 1) (Polynomial.C b) ((WittCarryAtlas.Witt.integralSuffix p w).coeff 0) +
      WittCarryAtlas.Witt.carryF p j (Polynomial.C b) ((WittCarryAtlas.Witt.integralSuffix p w).coeff 0)

WittCarryAtlas.Witt.negligible (p : ℕ) [h : Fact (Nat.Prime p)] : AddSubgroup ℚ

WittCarryAtlas.Witt.AgreeThrough (p N : ℕ) [Fact (Nat.Prime p)] (f g : Polynomial ℚ) : Prop

WittCarryAtlas.Witt.AgreeThrough.refl (p N : ℕ) [Fact (Nat.Prime p)] (f : Polynomial ℚ) :
  WittCarryAtlas.Witt.AgreeThrough p N f f

WittCarryAtlas.Witt.AgreeThrough.symm {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {f g : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) : WittCarryAtlas.Witt.AgreeThrough p N g f

WittCarryAtlas.Witt.AgreeThrough.trans {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {f g h : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (b : WittCarryAtlas.Witt.AgreeThrough p N g h) :
  WittCarryAtlas.Witt.AgreeThrough p N f h

WittCarryAtlas.Witt.AgreeThrough.mono {p : ℕ} [hp : Fact (Nat.Prime p)] {N M : ℕ} {f g : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (hm : M ≤ N) : WittCarryAtlas.Witt.AgreeThrough p M f g

WittCarryAtlas.Witt.AgreeThrough.add {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {f g h k : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (b : WittCarryAtlas.Witt.AgreeThrough p N h k) :
  WittCarryAtlas.Witt.AgreeThrough p N (f + h) (g + k)

WittCarryAtlas.Witt.AgreeThrough.sub {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {f g h k : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (b : WittCarryAtlas.Witt.AgreeThrough p N h k) :
  WittCarryAtlas.Witt.AgreeThrough p N (f - h) (g - k)

WittCarryAtlas.Witt.AgreeThrough.neg {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {f g : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) : WittCarryAtlas.Witt.AgreeThrough p N (-f) (-g)

WittCarryAtlas.Witt.AgreeThrough.sum.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {N : ℕ} {ι : Type u_1} (s : Finset ι)
  {u v : ι → Polynomial ℚ} (a : ∀ i ∈ s, WittCarryAtlas.Witt.AgreeThrough p N (u i) (v i)) :
  WittCarryAtlas.Witt.AgreeThrough p N (∑ i ∈ s, u i) (∑ i ∈ s, v i)

WittCarryAtlas.Witt.negligible_int {p : ℕ} [hp : Fact (Nat.Prime p)] (a : ℤ) :
  ↑a ∈ WittCarryAtlas.Witt.negligible p ↔ ↑a = 0

WittCarryAtlas.Witt.LiftEq (p : ℕ) (f g : Polynomial ℚ) : Prop

WittCarryAtlas.Witt.LiftEq.refl (p : ℕ) (f : Polynomial ℚ) : WittCarryAtlas.Witt.LiftEq p f f

WittCarryAtlas.Witt.LiftEq.symm {p : ℕ} {f g : Polynomial ℚ} (a : WittCarryAtlas.Witt.LiftEq p f g) :
  WittCarryAtlas.Witt.LiftEq p g f

WittCarryAtlas.Witt.LiftEq.trans {p : ℕ} {f g h : Polynomial ℚ} (a : WittCarryAtlas.Witt.LiftEq p f g)
  (b : WittCarryAtlas.Witt.LiftEq p g h) : WittCarryAtlas.Witt.LiftEq p f h

WittCarryAtlas.Witt.LiftEq.add {p : ℕ} {f g h k : Polynomial ℚ} (a : WittCarryAtlas.Witt.LiftEq p f g)
  (b : WittCarryAtlas.Witt.LiftEq p h k) : WittCarryAtlas.Witt.LiftEq p (f + h) (g + k)

WittCarryAtlas.Witt.LiftEq.sub {p : ℕ} {f g h k : Polynomial ℚ} (a : WittCarryAtlas.Witt.LiftEq p f g)
  (b : WittCarryAtlas.Witt.LiftEq p h k) : WittCarryAtlas.Witt.LiftEq p (f - h) (g - k)

WittCarryAtlas.Witt.LiftEq.sum.{u_1} {p : ℕ} {ι : Type u_1} (s : Finset ι) {u v : ι → Polynomial ℚ}
  (a : ∀ i ∈ s, WittCarryAtlas.Witt.LiftEq p (u i) (v i)) : WittCarryAtlas.Witt.LiftEq p (∑ i ∈ s, u i) (∑ i ∈ s, v i)

WittCarryAtlas.Witt.LiftEq.agree {p : ℕ} [hp : Fact (Nat.Prime p)] {f g : Polynomial ℚ}
  (a : WittCarryAtlas.Witt.LiftEq p f g) (N : ℕ) : WittCarryAtlas.Witt.AgreeThrough p N f g

WittCarryAtlas.Witt.reducePoly (p : ℕ) : Polynomial ℤ →+* Polynomial (ZMod p)

WittCarryAtlas.Witt.reduce_eq_iff {p : ℕ} {u v : Polynomial ℤ} :
  (WittCarryAtlas.Witt.reducePoly p) u = (WittCarryAtlas.Witt.reducePoly p) v ↔ ↑p ∣ u - v

WittCarryAtlas.Witt.pow_lift_dvd.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] {u v : R}
  (h : ↑p ∣ u - v) (j : ℕ) : ↑p ^ (j + 1) ∣ u ^ p ^ j - v ^ p ^ j

WittCarryAtlas.Witt.scaled_pow_congr {p : ℕ} [hp : Fact (Nat.Prime p)] {u v : Polynomial ℤ}
  (h : (WittCarryAtlas.Witt.reducePoly p) u = (WittCarryAtlas.Witt.reducePoly p) v) (j : ℕ) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.scaled p j (u ^ p ^ j)) (WittCarryAtlas.Witt.scaled p j (v ^ p ^ j))

WittCarryAtlas.Witt.carryF_congr {p : ℕ} [hp : Fact (Nat.Prime p)] {b c u v : Polynomial ℤ}
  (hb : (WittCarryAtlas.Witt.reducePoly p) b = (WittCarryAtlas.Witt.reducePoly p) c)
  (hu : (WittCarryAtlas.Witt.reducePoly p) u = (WittCarryAtlas.Witt.reducePoly p) v) (j : ℕ) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.carryF p j b u) (WittCarryAtlas.Witt.carryF p j c v)

WittCarryAtlas.Witt.residual_congr {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} {x u y v : ℕ → Polynomial ℤ}
  (hx : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (x i) = (WittCarryAtlas.Witt.reducePoly p) (y i))
  (hu : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (u i) = (WittCarryAtlas.Witt.reducePoly p) (v i)) (j : ℕ) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.residual p n j x u) (WittCarryAtlas.Witt.residual p n j y v)

WittCarryAtlas.Witt.residual_integral {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) {n : ℕ}
  {y v : ℕ → Polynomial ℤ}
  (hx : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (y i) = (WittCarryAtlas.Witt.reducePoly p) (x.coeff i))
  (hu :
    ∀ i < n,
      (WittCarryAtlas.Witt.reducePoly p) (v i) =
        (WittCarryAtlas.Witt.reducePoly p) (WittCarryAtlas.Witt.response x Polynomial.X i)) :
  ∃ f,
    WittCarryAtlas.Witt.residual p n 0 y v = WittCarryAtlas.Witt.rational f ∧
      (WittCarryAtlas.Witt.reducePoly p) f =
        WittCarryAtlas.Witt.response ((WittVector.map (WittCarryAtlas.Witt.reducePoly p)) x) Polynomial.X n

WittCarryAtlas.Witt.normalized_congr {p : ℕ} [hp : Fact (Nat.Prime p)] (x y : WittVector p (Polynomial ℤ)) (j : ℕ)
  (h : ∀ i ≤ j, (WittCarryAtlas.Witt.reducePoly p) (x.coeff i) = (WittCarryAtlas.Witt.reducePoly p) (y.coeff i)) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.normalized x j) (WittCarryAtlas.Witt.normalized y j)

WittCarryAtlas.Witt.carryRow (p n : ℕ) (x u : ℕ → Polynomial ℤ) : ℕ → Polynomial ℚ

WittCarryAtlas.Witt.response_at_zero.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (x : WittVector p R)
  (t : R) : WittCarryAtlas.Witt.response x t 0 = t

WittCarryAtlas.Witt.carryRow_eq {p : ℕ} [Fact (Nat.Prime p)] (w : List ℤ) (j : ℕ) :
  WittCarryAtlas.Witt.carryRow p (w.length + 1) (WittCarryAtlas.Witt.integralInput p w).coeff
      (WittCarryAtlas.Witt.response (WittCarryAtlas.Witt.integralInput p w) Polynomial.X) j =
    WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p w)) j

WittCarryAtlas.Witt.carryRow_congr {p : ℕ} [Fact (Nat.Prime p)] {n : ℕ} {x u y v : ℕ → Polynomial ℤ}
  (hx : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (x i) = (WittCarryAtlas.Witt.reducePoly p) (y i))
  (hu : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (u i) = (WittCarryAtlas.Witt.reducePoly p) (v i)) (j : ℕ) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.carryRow p n x u j) (WittCarryAtlas.Witt.carryRow p n y v j)

WittCarryAtlas.Witt.carryRow_error {p : ℕ} (n j : ℕ) (x u : ℕ → Polynomial ℤ) :
  WittCarryAtlas.Witt.carryRow p (n + 1) x u j =
    WittCarryAtlas.Witt.carryRow p n x u (j + 1) - WittCarryAtlas.Witt.carryF p (j + 1) (x n) (u n) +
        WittCarryAtlas.Witt.carryF p j (x n) (u n) +
      if j = 0 then WittCarryAtlas.Witt.residual p n 0 x u - WittCarryAtlas.Witt.rational (u n) else 0

WittCarryAtlas.Witt.carryRow_advance {p : ℕ} [Fact (Nat.Prime p)] (a : WittVector p (Polynomial ℤ)) {n : ℕ}
  (x u : ℕ → Polynomial ℤ)
  (hx : ∀ i < n, (WittCarryAtlas.Witt.reducePoly p) (x i) = (WittCarryAtlas.Witt.reducePoly p) (a.coeff i))
  (hu :
    ∀ i ≤ n,
      (WittCarryAtlas.Witt.reducePoly p) (u i) =
        (WittCarryAtlas.Witt.reducePoly p) (WittCarryAtlas.Witt.response a Polynomial.X i))
  (j : ℕ) :
  WittCarryAtlas.Witt.LiftEq p (WittCarryAtlas.Witt.carryRow p (n + 1) x u j)
    (WittCarryAtlas.Witt.carryRow p n x u (j + 1) - WittCarryAtlas.Witt.carryF p (j + 1) (x n) (u n) +
      WittCarryAtlas.Witt.carryF p j (x n) (u n))

WittCarryAtlas.Ternary.differenceRow_append (w : List (ZMod 3)) (b : ZMod 3) :
  WittCarryAtlas.Ternary.differenceRow (w ++ [b]) =
    (WittCarryAtlas.Ternary.differenceRow w).shift 1 +
          ((WittVector.teichmuller 3) (WittCarryAtlas.Witt.A w) + (WittVector.teichmuller 3) (Polynomial.C b)).shift 1 +
        (WittVector.teichmuller 3) (WittCarryAtlas.Witt.A w + Polynomial.C b) -
      (WittVector.teichmuller 3) (Polynomial.C b)

WittCarryAtlas.Ternary.normalized_advance_zero (y : WittVector 3 (Polynomial ℤ)) (b : Polynomial ℤ) :
  WittCarryAtlas.Witt.normalized (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.advance y b)) 0 =
    WittCarryAtlas.Witt.rational ((WittCarryAtlas.Witt.row y).coeff 1 - b * y.coeff 0 ^ 2 + (1 - b ^ 2) * y.coeff 0)

WittCarryAtlas.Ternary.reduce_row (w : List ℤ) :
  (WittVector.map (WittCarryAtlas.Witt.reducePoly 3))
      (WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix 3 w)) =
    WittCarryAtlas.Ternary.differenceRow (List.map (⇑(Int.castRingHom (ZMod 3))) w)

WittCarryAtlas.Ternary.U_from_row (w : List (ZMod 3)) (b : ZMod 3) :
  WittCarryAtlas.Witt.U (w ++ [b]) =
    WittCarryAtlas.Witt.B w - Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2 +
      (1 - Polynomial.C b ^ 2) * WittCarryAtlas.Witt.A w

WittCarryAtlas.Witt.row_gap {p : ℕ} [hp : Fact (Nat.Prime p)] (y : WittVector p (Polynomial ℤ)) (n : ℕ)
  (hd : ∀ (i : ℕ), (y.coeff i).natDegree ≤ p ^ (n + i) - 1) (j : ℕ) :
  ((WittCarryAtlas.Witt.row y).coeff j - y.coeff j).natDegree ≤ p ^ (n + j) - p

WittCarryAtlas.Witt.integralSuffix_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List ℤ) (j : ℕ) :
  ((WittCarryAtlas.Witt.integralSuffix p w).coeff j).natDegree = p ^ (w.length + 1 + j) - 1 ∧
    ((WittCarryAtlas.Witt.integralSuffix p w).coeff j).leadingCoeff = -1

WittCarryAtlas.Witt.integralRow_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List ℤ) (j : ℕ) :
  ((WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p w)).coeff j).natDegree = p ^ (w.length + 1 + j) - 1 ∧
    ((WittCarryAtlas.Witt.row (WittCarryAtlas.Witt.integralSuffix p w)).coeff j).leadingCoeff = -1

WittCarryAtlas.Witt.discrepancy {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) : Polynomial (ZMod p)

WittCarryAtlas.Witt.wordRow_gap {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  ((WittCarryAtlas.Witt.wordRow w).coeff j -
        (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 1 + j)).natDegree ≤
    p ^ (w.length + 1 + j) - p

WittCarryAtlas.Witt.wordRow_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  ((WittCarryAtlas.Witt.wordRow w).coeff j).natDegree = p ^ (w.length + 1 + j) - 1 ∧
    ((WittCarryAtlas.Witt.wordRow w).coeff j).leadingCoeff = -1

WittCarryAtlas.Witt.wordRow_coeff_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  ((WittCarryAtlas.Witt.wordRow w).coeff j).coeff 0 = 0

WittCarryAtlas.Witt.discrepancy_top {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  (WittCarryAtlas.Witt.discrepancy w j).natDegree = p ^ (w.length + 1 + (j + 2)) - 1 ∧
    (WittCarryAtlas.Witt.discrepancy w j).leadingCoeff = -1

WittCarryAtlas.Witt.discrepancy_coeff_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  (WittCarryAtlas.Witt.discrepancy w j).coeff 0 = 0

WittCarryAtlas.Witt.wordRow_bounds {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  (WittCarryAtlas.Witt.wordRow w).coeff j ≠ 0 ∧
    1 ≤ ((WittCarryAtlas.Witt.wordRow w).coeff j).trailingDegree ∧
      ((WittCarryAtlas.Witt.wordRow w).coeff j).trailingDegree ≤ ↑(p ^ (w.length + 1 + j) - 1)

WittCarryAtlas.Witt.discrepancy_bounds {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (j : ℕ) :
  WittCarryAtlas.Witt.discrepancy w j ≠ 0 ∧
    1 ≤ (WittCarryAtlas.Witt.discrepancy w j).trailingDegree ∧
      (WittCarryAtlas.Witt.discrepancy w j).trailingDegree ≤ ↑(p ^ (w.length + 1 + (j + 2)) - 1)

WittCarryAtlas.Witt.integralAt (p : ℕ) [h : Fact (Nat.Prime p)] : Subring ℚ

WittCarryAtlas.Witt.integralAt_inv {p : ℕ} [h : Fact (Nat.Prime p)] {d : ℕ} (hd : ¬p ∣ d) :
  (↑d)⁻¹ ∈ WittCarryAtlas.Witt.integralAt p

WittCarryAtlas.Witt.negligible_iff_multiple {p : ℕ} [h : Fact (Nat.Prime p)] {x : ℚ} :
  x ∈ WittCarryAtlas.Witt.negligible p ↔ ∃ y ∈ WittCarryAtlas.Witt.integralAt p, x = ↑p * y

WittCarryAtlas.Witt.negligible_mul_integralAt {p : ℕ} [h : Fact (Nat.Prime p)] {x y : ℚ}
  (hx : x ∈ WittCarryAtlas.Witt.negligible p) (hy : y ∈ WittCarryAtlas.Witt.integralAt p) :
  x * y ∈ WittCarryAtlas.Witt.negligible p

WittCarryAtlas.Witt.pow_div_negligible {p : ℕ} [h : Fact (Nat.Prime p)] {s k : ℕ} (hk : ¬p ^ s ∣ k) :
  ↑(p ^ s) / ↑k ∈ WittCarryAtlas.Witt.negligible p

WittCarryAtlas.Witt.prod_precision.{u_1} {p : ℕ} [h : Fact (Nat.Prime p)] {ι : Type u_1} (s : Finset ι) {d : ℚ}
  (hd : d ∈ WittCarryAtlas.Witt.integralAt p) (f : ι → ℚ)
  (hf : ∀ i ∈ s, ∃ z ∈ WittCarryAtlas.Witt.integralAt p, f i = 1 + d * z) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt p, ∏ i ∈ s, f i = 1 + d * z

WittCarryAtlas.Ternary.scalarD (r : ℕ) (b : ℤ) : Polynomial ℚ

WittCarryAtlas.Ternary.scalarProduct (N k : ℕ) : ℚ

WittCarryAtlas.Ternary.scalarD_zero_digit (r : ℕ) :
  WittCarryAtlas.Ternary.scalarD r 0 =
    Polynomial.C (3 ^ (r + 1))⁻¹ * Polynomial.X ^ 3 ^ (r + 1) - Polynomial.C (3 ^ r)⁻¹ * Polynomial.X ^ 3 ^ r

WittCarryAtlas.Ternary.scalarD_constant (r : ℕ) (b : ℤ) : (WittCarryAtlas.Ternary.scalarD r b).coeff 0 = 0

WittCarryAtlas.Ternary.scalarD_initial {b : ℤ} (hb : b = 1 ∨ b = -1) :
  WittCarryAtlas.Ternary.scalarD 0 b = Polynomial.C ↑b * Polynomial.X ^ 2 + Polynomial.C (1 / 3) * Polynomial.X ^ 3

WittCarryAtlas.Ternary.scalarProduct_eq {N k : ℕ} (hN : 0 < N) (hk : 0 < k) :
  WittCarryAtlas.Ternary.scalarProduct N k = (-1) ^ (k - 1) * ↑((N - 1).choose (k - 1))

WittCarryAtlas.Ternary.scalarProduct_one (N : ℕ) : WittCarryAtlas.Ternary.scalarProduct N 1 = 1

WittCarryAtlas.Ternary.scalarProduct_zero {N k : ℕ} (hN : 0 < N) (hk : N < k) :
  WittCarryAtlas.Ternary.scalarProduct N k = 0

WittCarryAtlas.Ternary.carryF_coeff_sign {b : ℤ} (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
  (WittCarryAtlas.Witt.carryF 3 r (Polynomial.C b) Polynomial.X).coeff k =
    ↑b ^ (k - 1) / ↑k * ↑((3 ^ r - 1).choose (k - 1))

WittCarryAtlas.Ternary.scalarD_coeff_choose {b : ℤ} (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff k =
    ↑b ^ (k - 1) / ↑k * (↑((3 ^ (r + 1) - 1).choose (k - 1)) - ↑((3 ^ r - 1).choose (k - 1)))

WittCarryAtlas.Ternary.scalarD_coeff_product {b : ℤ} (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff k =
    (-↑b) ^ (k - 1) / ↑k *
      (WittCarryAtlas.Ternary.scalarProduct (3 ^ (r + 1)) k - WittCarryAtlas.Ternary.scalarProduct (3 ^ r) k)

WittCarryAtlas.Ternary.scalarD_above {b : ℤ} (hb : b = 1 ∨ b = -1) {r k : ℕ} (h : 3 ^ (r + 1) < k) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff k = 0

WittCarryAtlas.Ternary.scalarD_linear {b : ℤ} (hb : b = 1 ∨ b = -1) (r : ℕ) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff 1 = 0

WittCarryAtlas.Ternary.scalarProduct_basic {L k : ℕ} (hL : ∃ t, L = 3 ^ t) (hk : k ≤ 3 * L) (a q : ℕ) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt 3, WittCarryAtlas.Ternary.scalarProduct (a * q * L) k = 1 + ↑q * z

WittCarryAtlas.Ternary.scalarProduct_single {L k : ℕ} (hL : ∃ t, L = 3 ^ t) (hk : k ≤ 2 * L) (a q : ℕ) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt 3,
    WittCarryAtlas.Ternary.scalarProduct (a * q * L) k = (if L < k then 1 - ↑a * ↑q else 1) + 3 * ↑q * z

WittCarryAtlas.Ternary.scalarProduct_pair {q : ℕ} (hq : ∃ s, q = 3 ^ s) (a : ℕ) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt 3,
    WittCarryAtlas.Ternary.scalarProduct (a * q * q) (3 * q) = (1 - ↑a * ↑q) * (1 - ↑a * ↑q / 2) + 9 * ↑q * z

WittCarryAtlas.Ternary.scalarD_ordinary {b : ℤ} {r q L k : ℕ} (hb : b = 1 ∨ b = -1) (hq : ∃ s, q = 3 ^ s)
  (hL : ∃ t, L = 3 ^ t) (hn : 3 ^ r = q * L) (hk : 0 < k) (hlt : k ≤ 3 * L) (hnd : ¬q ∣ k) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff k ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_multiple {b : ℤ} {r q L : ℕ} (hb : b = 1 ∨ b = -1) (hq : 0 < q) (hL : ∃ t, L = 3 ^ t)
  (hn : 3 ^ r = q * L) {c : ℕ} (hc : ¬3 ∣ c) (hlt : c * q ≤ 2 * L) :
  ((WittCarryAtlas.Ternary.scalarD r b).coeff (c * q) - if L < c * q then (-↑b) ^ (c * q - 1) * -2 / ↑c else 0) ∈
    WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_boundary {b : ℤ} {r q : ℕ} (hb : b = 1 ∨ b = -1) (hq : ∃ s, q = 3 ^ s) {t : ℕ}
  (hn : 3 ^ r = t * q * q) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff (3 * q) - (-↑t + 4 * ↑t ^ 2 * ↑q / 3) ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_odd_three {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b).coeff (3 * 3 ^ s) ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_even_three {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s) :
  (WittCarryAtlas.Ternary.scalarD (2 * s) b).coeff (3 * 3 ^ s) - -1 ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_two_nine {b : ℤ} (hb : b = 1 ∨ b = -1) :
  (WittCarryAtlas.Ternary.scalarD 2 b).coeff 9 ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_two_exact {b : ℤ} (hb : b = 1 ∨ b = -1) :
  (WittCarryAtlas.Ternary.scalarD 2 b).coeff 9 = 173586 ∧ (WittCarryAtlas.Ternary.scalarD 2 b).coeff 10 = 312455 * ↑b

WittCarryAtlas.Ternary.scalarD_two_ten {b : ℤ} (hb : b = 1 ∨ b = -1) :
  (WittCarryAtlas.Ternary.scalarD 2 b).coeff 10 - -↑b ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_early {b : ℤ} {r q L : ℕ} (hb : b = 1 ∨ b = -1) (hq : 0 < q) (hL : ∃ t, L = 3 ^ t)
  (hn : 3 ^ r = q * L) {c : ℕ} (hc : ¬3 ∣ c) (hlt : c * q ≤ L) :
  (WittCarryAtlas.Ternary.scalarD r b).coeff (c * q) ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_even_two {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  (WittCarryAtlas.Ternary.scalarD (2 * s) b).coeff (2 * 3 ^ s) - ↑b ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_odd_four {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b).coeff (4 * 3 ^ s) - -↑b ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_odd_five {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b).coeff (5 * 3 ^ s) - -1 ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.scalarD_even_window {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (3 * 3 ^ s - 1) (WittCarryAtlas.Ternary.scalarD (2 * s) b)
    (Polynomial.C ↑b * Polynomial.X ^ (2 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_odd_window {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (5 * 3 ^ s - 1) (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b)
    (Polynomial.C (-↑b) * Polynomial.X ^ (4 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_even {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 1 ≤ s) :
  WittCarryAtlas.Witt.AgreeThrough 3 (5 * 3 ^ s / 2) (WittCarryAtlas.Ternary.scalarD (2 * s) b)
    (Polynomial.C ↑b * Polynomial.X ^ (2 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_odd {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (9 * 3 ^ s / 2) (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b)
    (Polynomial.C (-↑b) * Polynomial.X ^ (4 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_even_sharp {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s) :
  WittCarryAtlas.Witt.AgreeThrough 3 (3 * 3 ^ s) (WittCarryAtlas.Ternary.scalarD (2 * s) b)
    (Polynomial.C ↑b * Polynomial.X ^ (2 * 3 ^ s) + Polynomial.C (-1) * Polynomial.X ^ (3 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_odd_sharp {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (5 * 3 ^ s) (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b)
    (Polynomial.C (-↑b) * Polynomial.X ^ (4 * 3 ^ s) + Polynomial.C (-1) * Polynomial.X ^ (5 * 3 ^ s))

WittCarryAtlas.Ternary.scalarD_two_sharp {b : ℤ} (hb : b = 1 ∨ b = -1) :
  WittCarryAtlas.Witt.AgreeThrough 3 10 (WittCarryAtlas.Ternary.scalarD 2 b)
    (Polynomial.C ↑b * Polynomial.X ^ 6 + Polynomial.C (-↑b) * Polynomial.X ^ 10)

WittCarryAtlas.Ternary.scalarD_even_survivors {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s) {k : ℕ}
  (hk : k ≤ 3 * 3 ^ s) :
  (WittCarryAtlas.Ternary.scalarD (2 * s) b).coeff k ∉ WittCarryAtlas.Witt.negligible 3 ↔ k = 2 * 3 ^ s ∨ k = 3 * 3 ^ s

WittCarryAtlas.Ternary.scalarD_odd_survivors {b : ℤ} (hb : b = 1 ∨ b = -1) (s : ℕ) {k : ℕ} (hk : k ≤ 5 * 3 ^ s) :
  (WittCarryAtlas.Ternary.scalarD (2 * s + 1) b).coeff k ∉ WittCarryAtlas.Witt.negligible 3 ↔
    k = 4 * 3 ^ s ∨ k = 5 * 3 ^ s

WittCarryAtlas.Ternary.scalarD_two_survivors {b : ℤ} (hb : b = 1 ∨ b = -1) {k : ℕ} (hk : k ≤ 10) :
  (WittCarryAtlas.Ternary.scalarD 2 b).coeff k ∉ WittCarryAtlas.Witt.negligible 3 ↔ k = 6 ∨ k = 10

WittCarryAtlas.Witt.zeroLift {p : ℕ} [Fact (Nat.Prime p)] (f : Polynomial (ZMod p)) : Polynomial ℤ

WittCarryAtlas.Witt.coeff_zeroLift {p : ℕ} [Fact (Nat.Prime p)] (f : Polynomial (ZMod p)) (i : ℕ) :
  (WittCarryAtlas.Witt.zeroLift f).coeff i = ↑(f.coeff i).val

WittCarryAtlas.Witt.reduce_zeroLift {p : ℕ} [Fact (Nat.Prime p)] (f : Polynomial (ZMod p)) :
  (WittCarryAtlas.Witt.reducePoly p) (WittCarryAtlas.Witt.zeroLift f) = f

WittCarryAtlas.Witt.AgreeThrough.comp {p : ℕ} [Fact (Nat.Prime p)] {N M m : ℕ} {f g : Polynomial ℚ} {u : Polynomial ℤ}
  (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (hu : ∀ i < m, u.coeff i = 0) (hM : M < (N + 1) * m) :
  WittCarryAtlas.Witt.AgreeThrough p M (f.comp (WittCarryAtlas.Witt.rational u))
    (g.comp (WittCarryAtlas.Witt.rational u))

WittCarryAtlas.Witt.AgreeThrough.comp_zeroLift {p : ℕ} [Fact (Nat.Prime p)] {N M m : ℕ} {f g : Polynomial ℚ}
  {u : Polynomial (ZMod p)} (a : WittCarryAtlas.Witt.AgreeThrough p N f g) (hu : ↑m ≤ u.trailingDegree)
  (hM : M < (N + 1) * m) :
  WittCarryAtlas.Witt.AgreeThrough p M (f.comp (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift u)))
    (g.comp (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift u)))

WittCarryAtlas.Witt.carryF_comp (p j : ℕ) (b : ℤ) (u : Polynomial ℤ) :
  (WittCarryAtlas.Witt.carryF p j (Polynomial.C b) Polynomial.X).comp (WittCarryAtlas.Witt.rational u) =
    WittCarryAtlas.Witt.carryF p j (Polynomial.C b) u

WittCarryAtlas.Ternary.digitLift (b : ZMod 3) : ℤ

WittCarryAtlas.Ternary.cast_digitLift (b : ZMod 3) : ↑(WittCarryAtlas.Ternary.digitLift b) = b

WittCarryAtlas.Ternary.digitLift_sign {b : ZMod 3} (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.digitLift b = 1 ∨ WittCarryAtlas.Ternary.digitLift b = -1

WittCarryAtlas.Ternary.wordGhost (w : List (ZMod 3)) (j : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.scalarD_comp (j : ℕ) (b : ℤ) (u : Polynomial ℤ) :
  (WittCarryAtlas.Ternary.scalarD j b).comp (WittCarryAtlas.Witt.rational u) =
    WittCarryAtlas.Witt.carryF 3 (j + 1) (Polynomial.C b) u - WittCarryAtlas.Witt.carryF 3 j (Polynomial.C b) u

WittCarryAtlas.Ternary.wordGhost_zero (w : List (ZMod 3)) (N : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 N (WittCarryAtlas.Ternary.wordGhost w 0)
    (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift (WittCarryAtlas.Witt.A w)))

WittCarryAtlas.Ternary.wordGhost_empty (j : ℕ) :
  WittCarryAtlas.Ternary.wordGhost [] j = WittCarryAtlas.Ternary.scalarD j 0 - WittCarryAtlas.Ternary.scalarD j 1

WittCarryAtlas.Ternary.wordGhost_append (w : List (ZMod 3)) (b : ZMod 3) (j N : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 N (WittCarryAtlas.Ternary.wordGhost (w ++ [b]) j)
    (WittCarryAtlas.Ternary.wordGhost w (j + 1) -
      (WittCarryAtlas.Ternary.scalarD j (WittCarryAtlas.Ternary.digitLift b)).comp
        (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift (WittCarryAtlas.Witt.A w))))

WittCarryAtlas.Ternary.H : ℕ → ℕ

WittCarryAtlas.Ternary.H_odd (s : ℕ) : WittCarryAtlas.Ternary.H (2 * s + 1) = 2 * 3 ^ s

WittCarryAtlas.Ternary.H_even (s : ℕ) : WittCarryAtlas.Ternary.H (2 * s + 2) = 4 * 3 ^ s

WittCarryAtlas.Ternary.H_pos (n : ℕ) : 0 < WittCarryAtlas.Ternary.H n

WittCarryAtlas.Ternary.H_split (a b : ℕ) :
  WittCarryAtlas.Ternary.H (a + b) ≤ WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b ∧
    (WittCarryAtlas.Ternary.H (a + b) = WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b ↔
      a = 0 ∨ b = 0 ∨ a % 2 = 1 ∧ b % 2 = 1)

WittCarryAtlas.Ternary.H_step (a : ℕ) : WittCarryAtlas.Ternary.H a < WittCarryAtlas.Ternary.H (a + 1)

WittCarryAtlas.Ternary.H_gap (a b : ℕ) :
  WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b < WittCarryAtlas.Ternary.H (a + b + 1)

WittCarryAtlas.Ternary.H_lt_pow (j : ℕ) (hj : 0 < j) : WittCarryAtlas.Ternary.H j < 3 ^ j

WittCarryAtlas.Ternary.closedRuns (w : List (ZMod 3)) : List (List (ZMod 3))

WittCarryAtlas.Ternary.activeRun (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.runs (w : List (ZMod 3)) : List (List (ZMod 3))

WittCarryAtlas.Ternary.scan_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.closedRuns (w ++ [0]) = WittCarryAtlas.Ternary.runs w ∧
    WittCarryAtlas.Ternary.activeRun (w ++ [0]) = []

WittCarryAtlas.Ternary.scan_unit (w : List (ZMod 3)) {b : ZMod 3} (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.closedRuns (w ++ [b]) = WittCarryAtlas.Ternary.closedRuns w ∧
    WittCarryAtlas.Ternary.activeRun (w ++ [b]) = WittCarryAtlas.Ternary.activeRun w ++ [b]

WittCarryAtlas.Ternary.activeRun_units (w : List (ZMod 3)) : 0 ∉ WittCarryAtlas.Ternary.activeRun w

WittCarryAtlas.Ternary.scan_run (v R : List (ZMod 3)) (hR : 0 ∉ R) :
  WittCarryAtlas.Ternary.closedRuns (v ++ R) = WittCarryAtlas.Ternary.closedRuns v ∧
    WittCarryAtlas.Ternary.activeRun (v ++ R) = WittCarryAtlas.Ternary.activeRun v ++ R

WittCarryAtlas.Ternary.runs_units (w R : List (ZMod 3)) : R ∈ WittCarryAtlas.Ternary.runs w → R ≠ [] ∧ 0 ∉ R

WittCarryAtlas.Ternary.closedWeight (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.W (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.W_prod (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.W w =
    (List.map (fun R => WittCarryAtlas.Ternary.H R.length) (WittCarryAtlas.Ternary.runs w)).prod

WittCarryAtlas.Ternary.closedWeight_pos (w : List (ZMod 3)) : 0 < WittCarryAtlas.Ternary.closedWeight w

WittCarryAtlas.Ternary.W_pos (w : List (ZMod 3)) : 0 < WittCarryAtlas.Ternary.W w

WittCarryAtlas.Ternary.W_zero (w : List (ZMod 3)) : WittCarryAtlas.Ternary.W (w ++ [0]) = WittCarryAtlas.Ternary.W w

WittCarryAtlas.Ternary.W_run (v R : List (ZMod 3)) (hv : WittCarryAtlas.Ternary.activeRun v = []) (hR : 0 ∉ R) :
  WittCarryAtlas.Ternary.W (v ++ R) = WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H R.length

WittCarryAtlas.Ternary.W_suffix (v u : List (ZMod 3)) :
  WittCarryAtlas.Ternary.W (v ++ u) ≤ WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H u.length ∧
    (0 ∈ u → WittCarryAtlas.Ternary.W (v ++ u) < WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H u.length)

WittCarryAtlas.Ternary.W_le_H (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.W w ≤ WittCarryAtlas.Ternary.H w.length ∧
    (0 ∈ w → WittCarryAtlas.Ternary.W w < WittCarryAtlas.Ternary.H w.length)

WittCarryAtlas.Ternary.evenSum (R : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.evenSum_append (R : List (ZMod 3)) (b : ZMod 3) :
  WittCarryAtlas.Ternary.evenSum (R ++ [b]) = WittCarryAtlas.Ternary.evenSum R + if R.length % 2 = 1 then b else 0

WittCarryAtlas.Ternary.mu (R : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.runs_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.runs (w ++ [0]) = WittCarryAtlas.Ternary.runs w

WittCarryAtlas.Ternary.activeRun_eq_nil_iff (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.activeRun w = [] ↔ w = [] ∨ ∃ v, w = v ++ [0]

WittCarryAtlas.Ternary.runs_run (v R : List (ZMod 3)) (hv : WittCarryAtlas.Ternary.activeRun v = []) (hne : R ≠ [])
  (hR : 0 ∉ R) : WittCarryAtlas.Ternary.runs (v ++ R) = WittCarryAtlas.Ternary.runs v ++ [R]

WittCarryAtlas.Ternary.runs_all_zero (n : ℕ) : WittCarryAtlas.Ternary.runs (List.replicate n 0) = []

WittCarryAtlas.Ternary.W_all_zero (n : ℕ) : WittCarryAtlas.Ternary.W (List.replicate n 0) = 1

WittCarryAtlas.Ternary.runSign (rs : List (List (ZMod 3))) : ZMod 3

WittCarryAtlas.Ternary.runSign_append (rs : List (List (ZMod 3))) (R : List (ZMod 3)) :
  WittCarryAtlas.Ternary.runSign (rs ++ [R]) = WittCarryAtlas.Ternary.mu R * WittCarryAtlas.Ternary.runSign rs ^ 2

WittCarryAtlas.Ternary.runSign_sq (rs : List (List (ZMod 3))) :
  WittCarryAtlas.Ternary.runSign rs ^ 2 = (List.map (fun R => WittCarryAtlas.Ternary.mu R ^ 2) rs).prod

WittCarryAtlas.Ternary.AtWeight (f : Polynomial ℚ) (m : ℕ) (a : ZMod 3) : Prop

WittCarryAtlas.Ternary.AtWeight.congr {f g : Polynomial ℚ} {m : ℕ} {a : ZMod 3}
  (hf : WittCarryAtlas.Ternary.AtWeight f m a) (h : WittCarryAtlas.Witt.AgreeThrough 3 m g f) :
  WittCarryAtlas.Ternary.AtWeight g m a

WittCarryAtlas.Ternary.AtWeight.sub {f g : Polynomial ℚ} {m : ℕ} {a b : ZMod 3}
  (hf : WittCarryAtlas.Ternary.AtWeight f m a) (hg : WittCarryAtlas.Ternary.AtWeight g m b) :
  WittCarryAtlas.Ternary.AtWeight (f - g) m (a - b)

WittCarryAtlas.Ternary.AtWeight.lower {f : Polynomial ℚ} {m n : ℕ} {a : ZMod 3}
  (hf : WittCarryAtlas.Ternary.AtWeight f m a) (h : n < m) : WittCarryAtlas.Ternary.AtWeight f n 0

WittCarryAtlas.Ternary.atWeight_rational {m : ℕ} {a : ZMod 3} (u : Polynomial ℤ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Witt.rational u) m a ↔
    ↑m ≤ ((WittCarryAtlas.Witt.reducePoly 3) u).trailingDegree ∧ ((WittCarryAtlas.Witt.reducePoly 3) u).coeff m = a

WittCarryAtlas.Ternary.AtWeight.comp {f : Polynomial ℚ} {m n : ℕ} {a : ZMod 3}
  (hf : WittCarryAtlas.Ternary.AtWeight f n a) {u : Polynomial (ZMod 3)} (hu : ↑m ≤ u.trailingDegree) (hm : 0 < m) :
  WittCarryAtlas.Ternary.AtWeight (f.comp (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift u))) (m * n)
    (a * u.coeff m ^ n)

WittCarryAtlas.Ternary.scalar_unit_at {b : ZMod 3} (hb : b ≠ 0) (j : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.scalarD j (WittCarryAtlas.Ternary.digitLift b))
    (WittCarryAtlas.Ternary.H (j + 1)) (if j % 2 = 0 then b else -b)

WittCarryAtlas.Ternary.scalar_zero_at (j : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.scalarD j 0) (WittCarryAtlas.Ternary.H j)
    (if j = 0 then -1 else 0)

WittCarryAtlas.Ternary.runPhase (R : List (ZMod 3)) (c : ZMod 3) (j : ℕ) : ZMod 3

WittCarryAtlas.Ternary.runPhase_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.runPhase (WittCarryAtlas.Ternary.activeRun w)
      (WittCarryAtlas.Ternary.runSign (WittCarryAtlas.Ternary.closedRuns w)) 0 =
    WittCarryAtlas.Ternary.runSign (WittCarryAtlas.Ternary.runs w)

WittCarryAtlas.Ternary.pow_H (x : ZMod 3) (j : ℕ) : x ^ WittCarryAtlas.Ternary.H (j + 1) = x ^ 2

WittCarryAtlas.Ternary.runPhase_append (R : List (ZMod 3)) (hR : 0 ∉ R) (c b : ZMod 3) (j : ℕ) :
  WittCarryAtlas.Ternary.runPhase (R ++ [b]) c j =
    WittCarryAtlas.Ternary.runPhase R c (j + 1) -
      if
          WittCarryAtlas.Ternary.H (R.length + (j + 1)) =
            WittCarryAtlas.Ternary.H R.length * WittCarryAtlas.Ternary.H (j + 1) then
        (if j % 2 = 0 then b else -b) * WittCarryAtlas.Ternary.runPhase R c 0 ^ 2
      else 0

WittCarryAtlas.Ternary.wordGhost_at (w : List (ZMod 3)) (j : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost w j)
    (WittCarryAtlas.Ternary.closedWeight w * WittCarryAtlas.Ternary.H ((WittCarryAtlas.Ternary.activeRun w).length + j))
    (WittCarryAtlas.Ternary.runPhase (WittCarryAtlas.Ternary.activeRun w)
      (WittCarryAtlas.Ternary.runSign (WittCarryAtlas.Ternary.closedRuns w)) j)

WittCarryAtlas.Ternary.run_law (w : List (ZMod 3)) :
  ↑(WittCarryAtlas.Ternary.W w) ≤ WittCarryAtlas.Witt.d w ∧
    (WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Ternary.W w) =
      WittCarryAtlas.Ternary.runSign (WittCarryAtlas.Ternary.runs w)

WittCarryAtlas.Ternary.A_below_W (w : List (ZMod 3)) (i : ℕ) :
  i < WittCarryAtlas.Ternary.W w → (WittCarryAtlas.Witt.A w).coeff i = 0

WittCarryAtlas.Ternary.coeff_W_zero (w : List (ZMod 3)) :
  (WittCarryAtlas.Witt.A (w ++ [0])).coeff (WittCarryAtlas.Ternary.W (w ++ [0])) =
    (WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Ternary.W w)

WittCarryAtlas.Ternary.coeff_W_run (v R : List (ZMod 3)) (hv : WittCarryAtlas.Ternary.activeRun v = []) (hne : R ≠ [])
  (hR : 0 ∉ R) :
  (WittCarryAtlas.Witt.A (v ++ R)).coeff (WittCarryAtlas.Ternary.W (v ++ R)) =
    WittCarryAtlas.Ternary.mu R * (WittCarryAtlas.Witt.A v).coeff (WittCarryAtlas.Ternary.W v) ^ 2

WittCarryAtlas.Ternary.coeff_W_sq (w : List (ZMod 3)) :
  (WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Ternary.W w) ^ 2 =
    (List.map (fun R => WittCarryAtlas.Ternary.mu R ^ 2) (WittCarryAtlas.Ternary.runs w)).prod

WittCarryAtlas.Ternary.coeff_W_all_zero (n : ℕ) : (WittCarryAtlas.Witt.A (List.replicate n 0)).coeff 1 = -1

WittCarryAtlas.Ternary.d_gt_W_iff (w : List (ZMod 3)) :
  ↑(WittCarryAtlas.Ternary.W w) < WittCarryAtlas.Witt.d w ↔
    ∃ R ∈ WittCarryAtlas.Ternary.runs w, R.length % 2 = 0 ∧ R.headD 0 = WittCarryAtlas.Ternary.evenSum R

WittCarryAtlas.Ternary.d_eq_W_iff (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.d w = ↑(WittCarryAtlas.Ternary.W w) ↔
    ∀ R ∈ WittCarryAtlas.Ternary.runs w, R.length % 2 = 0 → R.headD 0 ≠ WittCarryAtlas.Ternary.evenSum R

WittCarryAtlas.Ternary.wordGhost_internal (v : List (ZMod 3)) {b : ZMod 3} (hb : b ≠ 0) (s : ℕ) (hs : 2 ≤ s) :
  have u := WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift (WittCarryAtlas.Witt.A v));
  WittCarryAtlas.Witt.AgreeThrough 3 (3 * 3 ^ s * (WittCarryAtlas.Witt.A v).natTrailingDegree)
    (WittCarryAtlas.Ternary.wordGhost (v ++ [b]) (2 * s))
    (WittCarryAtlas.Ternary.wordGhost v (2 * s + 1) -
        Polynomial.C ↑(WittCarryAtlas.Ternary.digitLift b) * u ^ (2 * 3 ^ s) +
      u ^ (3 * 3 ^ s))

WittCarryAtlas.Ternary.wordGhost_initial (s : ℕ) (hs : 2 ≤ s) :
  WittCarryAtlas.Witt.AgreeThrough 3 (3 * 3 ^ s) (WittCarryAtlas.Ternary.wordGhost [] (2 * s))
    (-Polynomial.X ^ (2 * 3 ^ s) + Polynomial.X ^ (3 * 3 ^ s))

WittCarryAtlas.Ternary.internal_power_bound (v u : List (ZMod 3)) (s : ℕ) (hu : u.length = 2 * s + 1) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A v ^ (3 * 3 ^ s))
      (3 * 3 ^ s * (WittCarryAtlas.Witt.A v).natTrailingDegree) ∧
    3 * WittCarryAtlas.Ternary.W (v ++ u) ≤ 2 * (3 * 3 ^ s * (WittCarryAtlas.Witt.A v).natTrailingDegree)

WittCarryAtlas.Ternary.initial_power_bound (w : List (ZMod 3)) (s : ℕ) (hw : w.length = 2 * s) :
  9 * WittCarryAtlas.Ternary.W w ≤ 4 * (3 * 3 ^ s)

WittCarryAtlas.Ternary.displacement_of_no_cancel (w : List (ZMod 3))
  (h : ∀ R ∈ WittCarryAtlas.Ternary.runs w, R.length % 2 = 0 → R.headD 0 ≠ WittCarryAtlas.Ternary.evenSum R) :
  2 * WittCarryAtlas.Witt.d w < ↑(3 * WittCarryAtlas.Ternary.W w)

WittCarryAtlas.Ternary.internal_power_displaced (v u : List (ZMod 3)) (s : ℕ) (hu : u.length = 2 * s + 1)
  (h : 2 * WittCarryAtlas.Witt.d (v ++ u) < ↑(3 * WittCarryAtlas.Ternary.W (v ++ u))) :
  WittCarryAtlas.Witt.d (v ++ u) < (WittCarryAtlas.Witt.A v ^ (3 * 3 ^ s)).trailingDegree

WittCarryAtlas.Ternary.initial_power_displaced (w : List (ZMod 3)) (s : ℕ) (hw : w.length = 2 * s)
  (h : 2 * WittCarryAtlas.Witt.d w < ↑(3 * WittCarryAtlas.Ternary.W w)) : WittCarryAtlas.Witt.d w < ↑(3 * 3 ^ s)

WittCarryAtlas.Ternary.posEven (n : ℕ) : Prop

WittCarryAtlas.Ternary.H_split_cost (a b : ℕ) (ha : 0 < a) (hb : 0 < b) (h : ¬(a % 2 = 1 ∧ b % 2 = 1)) :
  3 * (WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b) = 4 * WittCarryAtlas.Ternary.H (a + b)

WittCarryAtlas.Ternary.H_step_cost (a : ℕ) : 3 * WittCarryAtlas.Ternary.H a ≤ 2 * WittCarryAtlas.Ternary.H (a + 1)

WittCarryAtlas.Ternary.H_gap_pair {a b : ℕ} (ha : WittCarryAtlas.Ternary.posEven a)
  (hb : WittCarryAtlas.Ternary.posEven b) :
  8 * WittCarryAtlas.Ternary.H (a + b + 1) = 9 * (WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b)

WittCarryAtlas.Ternary.H_gap_other (a b : ℕ)
  (h : ¬(WittCarryAtlas.Ternary.posEven a ∧ WittCarryAtlas.Ternary.posEven b)) :
  3 * (WittCarryAtlas.Ternary.H a * WittCarryAtlas.Ternary.H b) ≤ 2 * WittCarryAtlas.Ternary.H (a + b + 1)

WittCarryAtlas.Ternary.H_pow_cost (j : ℕ) (hj : 0 < j) : 3 * WittCarryAtlas.Ternary.H j ≤ 2 * 3 ^ j

WittCarryAtlas.Ternary.Through (N : ℕ) (f : Polynomial ℚ) (g : Polynomial (ZMod 3)) : Prop

WittCarryAtlas.Ternary.Through.transfer {N : ℕ} {f g : Polynomial ℚ} {x : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Through N f x) (e : WittCarryAtlas.Witt.AgreeThrough 3 N g f) :
  WittCarryAtlas.Ternary.Through N g x

WittCarryAtlas.Ternary.Through.sub {N : ℕ} {f g : Polynomial ℚ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Through N f x) (k : WittCarryAtlas.Ternary.Through N g y) :
  WittCarryAtlas.Ternary.Through N (f - g) (x - y)

WittCarryAtlas.Ternary.Through.change {N : ℕ} {f : Polynomial ℚ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Through N f x) (e : ∀ i ≤ N, x.coeff i = y.coeff i) : WittCarryAtlas.Ternary.Through N f y

WittCarryAtlas.Ternary.through_int (u : Polynomial ℤ) (N : ℕ) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Witt.rational u) ((WittCarryAtlas.Witt.reducePoly 3) u)

WittCarryAtlas.Ternary.Through.head {N : ℕ} {x : Polynomial (ZMod 3)} {w : List (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 0) x) (i : ℕ) :
  i ≤ N → (WittCarryAtlas.Witt.A w).coeff i = x.coeff i

WittCarryAtlas.Ternary.AtWeight.below {N : ℕ} {f : Polynomial ℚ} {n : ℕ} {a : ZMod 3}
  (h : WittCarryAtlas.Ternary.AtWeight f n a) (hn : N < n) : WittCarryAtlas.Ternary.Through N f 0

WittCarryAtlas.Ternary.ghost_after_zero {N : ℕ} (w : List (ZMod 3)) {j : ℕ} (hj : 0 < j)
  (hN : 2 * N < 3 * (WittCarryAtlas.Ternary.W w * WittCarryAtlas.Ternary.H j)) :
  WittCarryAtlas.Witt.AgreeThrough 3 N (WittCarryAtlas.Ternary.wordGhost (w ++ [0]) j)
    (WittCarryAtlas.Ternary.wordGhost w (j + 1))

WittCarryAtlas.Ternary.ghost_shift_gap {N : ℕ} (w : List (ZMod 3)) (j : ℕ)
  (hp :
    ¬(WittCarryAtlas.Ternary.posEven (WittCarryAtlas.Ternary.activeRun w).length ∧ WittCarryAtlas.Ternary.posEven j))
  (hN : 2 * N < 3 * (WittCarryAtlas.Ternary.W w * WittCarryAtlas.Ternary.H j)) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w (j + 1)) 0

WittCarryAtlas.Ternary.ghost_empty_gap {N j : ℕ} (hj : 0 < j) (hN : 2 * N < 3 * WittCarryAtlas.Ternary.H j) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost [] j) 0

WittCarryAtlas.Ternary.ghost_start_odd {N : ℕ} (v : List (ZMod 3)) (hv : WittCarryAtlas.Ternary.activeRun v = [])
  {j : ℕ} (hj : j % 2 = 1) (hN : 2 * N < 3 * (WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H j)) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost v j) 0

WittCarryAtlas.Ternary.A_trailing_zero {N : ℕ} (w : List (ZMod 3)) (hN : 2 * N < 3 * WittCarryAtlas.Ternary.W w)
  (i : ℕ) : i ≤ N → (WittCarryAtlas.Witt.A (w ++ [0])).coeff i = (WittCarryAtlas.Witt.A w).coeff i

WittCarryAtlas.Ternary.ghost_odd_window {N j : ℕ} {v : List (ZMod 3)} (hv : WittCarryAtlas.Ternary.activeRun v = [])
  (R : List (ZMod 3)) (hr : R ≠ []) (hu : 0 ∉ R) (hj : (R.length + j) % 2 = 1)
  (hN : 3 * N < 4 * (WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H (R.length + j))) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (v ++ R) j)
    (Polynomial.C (-R.headD 0) * WittCarryAtlas.Witt.A v ^ WittCarryAtlas.Ternary.H (R.length + j))

WittCarryAtlas.Ternary.square_frobenius_window {N : ℕ} {x y : Polynomial (ZMod 3)} {m : ℕ} (hx : ↑m ≤ x.trailingDegree)
  (hy : ↑m ≤ y.trailingDegree) (he : ∀ (i : ℕ), 3 * i < 4 * m → x.coeff i = y.coeff i) (s : ℕ)
  (hN : 6 * N < 7 * (m * (2 * 3 ^ s))) (i : ℕ) : i ≤ N → (x ^ (2 * 3 ^ s)).coeff i = (y ^ (2 * 3 ^ s)).coeff i

WittCarryAtlas.Ternary.ghost_even_window {N j : ℕ} {v : List (ZMod 3)} (hv : WittCarryAtlas.Ternary.activeRun v = [])
  (R : List (ZMod 3)) (hr : R ≠ []) (hu : 0 ∉ R) (hj : (R.length + j) % 2 = 0)
  (hN : 6 * N < 7 * (WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H (R.length + j))) {E : Polynomial (ZMod 3)}
  (he : WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost v (R.length + j)) E) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (v ++ R) j)
    (E +
      Polynomial.C (R.headD 0 - WittCarryAtlas.Ternary.evenSum R) *
        WittCarryAtlas.Witt.A v ^ WittCarryAtlas.Ternary.H (R.length + j))

WittCarryAtlas.Ternary.A_run_window {N : ℕ} {v : List (ZMod 3)} (hv : WittCarryAtlas.Ternary.activeRun v = [])
  (R : List (ZMod 3)) (hr : R ≠ []) (hu : 0 ∉ R)
  (hN : 6 * N < 7 * (WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H R.length)) {E : Polynomial (ZMod 3)}
  (he : WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost v R.length) E)
  (ho : R.length % 2 = 1 → E = 0) (i : ℕ) :
  i ≤ N →
    (WittCarryAtlas.Witt.A (v ++ R)).coeff i =
      (E +
            Polynomial.C (WittCarryAtlas.Ternary.mu R) *
              WittCarryAtlas.Witt.A v ^ WittCarryAtlas.Ternary.H R.length).coeff
        i

WittCarryAtlas.Ternary.blocks (w : List (ZMod 3)) : List (List (ZMod 3))

WittCarryAtlas.Ternary.validBlocks (l : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.baseWord : List (List (ZMod 3)) → List (ZMod 3)

WittCarryAtlas.Ternary.blocks_spec (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.validBlocks (WittCarryAtlas.Ternary.blocks w) ∧
    WittCarryAtlas.Ternary.baseWord (WittCarryAtlas.Ternary.blocks w) = w ++ [0] ∧ WittCarryAtlas.Ternary.blocks w ≠ []

WittCarryAtlas.Ternary.base_boundary (l : List (List (ZMod 3))) :
  WittCarryAtlas.Ternary.activeRun (WittCarryAtlas.Ternary.baseWord l) = []

WittCarryAtlas.Ternary.base_weight {R : List (ZMod 3)} (l : List (List (ZMod 3))) (hu : 0 ∉ R) :
  WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord (R :: l)) =
    WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length

WittCarryAtlas.Ternary.paired (R : List (ZMod 3)) (l : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.hasPair : List (List (ZMod 3)) → Prop

WittCarryAtlas.Ternary.crossing (R : List (ZMod 3)) (l : List (List (ZMod 3))) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.pair_weight {R : List (ZMod 3)} {l : List (List (ZMod 3))}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hp : WittCarryAtlas.Ternary.paired R l) :
  8 *
      (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l.tail) *
        WittCarryAtlas.Ternary.H ((l.headD []).length + R.length + 1)) =
    9 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length)

WittCarryAtlas.Ternary.ghost_crossing {R : List (ZMod 3)} {l : List (List (ZMod 3))} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hr : R ≠ [])
  (hN :
    6 * N < 7 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length)) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l) R.length)
    (WittCarryAtlas.Ternary.crossing R l)

WittCarryAtlas.Ternary.block_window {R : List (ZMod 3)} {l : List (List (ZMod 3))} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hr : R ≠ []) (hu : 0 ∉ R)
  (hN : 6 * N < 7 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length))
  (i : ℕ) :
  i ≤ N →
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord (R :: l))).coeff i =
      (WittCarryAtlas.Ternary.crossing R l +
            Polynomial.C (WittCarryAtlas.Ternary.mu R) *
              WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l) ^ WittCarryAtlas.Ternary.H R.length).coeff
        i

WittCarryAtlas.Ternary.base_coeff {R : List (ZMod 3)} {l : List (List (ZMod 3))} (hr : R ≠ []) (hu : 0 ∉ R) :
  (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord (R :: l))).coeff
      (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord (R :: l))) =
    WittCarryAtlas.Ternary.mu R *
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l)).coeff
          (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l)) ^
        2

WittCarryAtlas.Ternary.crossing_below {R : List (ZMod 3)} {l : List (List (ZMod 3))} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l)
  (h : 8 * N < 9 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length)) :
  (WittCarryAtlas.Ternary.crossing R l).coeff N = 0

WittCarryAtlas.Ternary.A_gap (w : List (ZMod 3)) {a b : ℕ}
  (h : a = 8 ∧ b = 9 ∨ a = 6 ∧ b = 7 ∧ ¬WittCarryAtlas.Ternary.hasPair (WittCarryAtlas.Ternary.blocks w))
  (hc : ↑(WittCarryAtlas.Ternary.W w) < WittCarryAtlas.Witt.d w) (i : ℕ) :
  a * i < b * WittCarryAtlas.Ternary.W w → (WittCarryAtlas.Witt.A w).coeff i = 0

WittCarryAtlas.Ternary.d_gap (w : List (ZMod 3)) (hc : ↑(WittCarryAtlas.Ternary.W w) < WittCarryAtlas.Witt.d w) :
  ↑(9 * WittCarryAtlas.Ternary.W w) ≤ 8 * WittCarryAtlas.Witt.d w

WittCarryAtlas.Ternary.d_gap_no_pair (w : List (ZMod 3)) (hc : ↑(WittCarryAtlas.Ternary.W w) < WittCarryAtlas.Witt.d w)
  (hp : ¬WittCarryAtlas.Ternary.hasPair (WittCarryAtlas.Ternary.blocks w)) :
  ↑(7 * WittCarryAtlas.Ternary.W w) ≤ 6 * WittCarryAtlas.Witt.d w ∧
    ↑(9 * WittCarryAtlas.Ternary.W w) < 8 * WittCarryAtlas.Witt.d w

WittCarryAtlas.Ternary.nonzeroCount (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.four_dvd_H {n : ℕ} (h : WittCarryAtlas.Ternary.posEven n) : 4 ∣ WittCarryAtlas.Ternary.H n

WittCarryAtlas.Ternary.pair_dvd_weight {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l)
  (hp : WittCarryAtlas.Ternary.hasPair l) : 16 ∣ WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l)

WittCarryAtlas.Ternary.boundary_pair (w : List (ZMod 3))
  (h : 8 * WittCarryAtlas.Witt.d w = ↑(9 * WittCarryAtlas.Ternary.W w)) :
  WittCarryAtlas.Ternary.hasPair (WittCarryAtlas.Ternary.blocks w) ∧ 16 ∣ WittCarryAtlas.Ternary.W w

WittCarryAtlas.Ternary.rise_four_dvd (w : List (ZMod 3)) (h : ↑(WittCarryAtlas.Ternary.W w) < WittCarryAtlas.Witt.d w) :
  4 ∣ WittCarryAtlas.Ternary.W w

WittCarryAtlas.Ternary.weight_count (w : List (ZMod 3)) :
  ∃ a u,
    WittCarryAtlas.Ternary.nonzeroCount w = a + 2 * u ∧ WittCarryAtlas.Ternary.W w = 2 ^ a * 3 ^ u ∧ (a = 0 → u = 0)

WittCarryAtlas.Ternary.power_digit_bound (w : List (ZMod 3)) (k : ℕ) (hk : 1 ≤ k)
  (hd : WittCarryAtlas.Witt.d w = ↑(3 ^ k)) : 2 ≤ k ∧ WittCarryAtlas.Ternary.nonzeroCount w ≤ 2 * k - 2

WittCarryAtlas.Ternary.d_ne_three (w : List (ZMod 3)) : WittCarryAtlas.Witt.d w ≠ 3

WittCarryAtlas.Ternary.d_all_zero (n : ℕ) : WittCarryAtlas.Witt.d (List.replicate n 0) = 1

WittCarryAtlas.Ternary.boundary_divisibility (w : List (ZMod 3))
  (h : 8 * WittCarryAtlas.Witt.d w = ↑(9 * WittCarryAtlas.Ternary.W w)) :
  16 ∣ WittCarryAtlas.Ternary.W w ∧ 18 ∣ WittCarryAtlas.Witt.d w

WittCarryAtlas.Ternary.Boundary (x : Polynomial (ZMod 3)) (m : ℕ) (a : ZMod 3) : Prop

WittCarryAtlas.Ternary.Boundary.change {m : ℕ} {a : ZMod 3} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Boundary x m a) (he : ∀ (i : ℕ), 8 * i ≤ m → y.coeff i = x.coeff i) :
  WittCarryAtlas.Ternary.Boundary y m a

WittCarryAtlas.Ternary.Boundary.zero (m : ℕ) : WittCarryAtlas.Ternary.Boundary 0 m 0

WittCarryAtlas.Ternary.Boundary.add {m : ℕ} {a b : ZMod 3} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Boundary x m a) (k : WittCarryAtlas.Ternary.Boundary y m b) :
  WittCarryAtlas.Ternary.Boundary (x + y) m (a + b)

WittCarryAtlas.Ternary.Boundary.scale {m : ℕ} {a : ZMod 3} {x : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Boundary x m a) (b : ZMod 3) :
  WittCarryAtlas.Ternary.Boundary (Polynomial.C b * x) m (b * a)

WittCarryAtlas.Ternary.Boundary.at_order {n : ℕ} {a : ZMod 3} {x : Polynomial (ZMod 3)} (h : ↑n ≤ x.trailingDegree)
  (he : x.coeff n = a) : WittCarryAtlas.Ternary.Boundary x (8 * n) a

WittCarryAtlas.Ternary.Boundary.pow {m : ℕ} {a : ZMod 3} {x : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Boundary x m a) (k : ℕ) (hk : 0 < k) :
  WittCarryAtlas.Ternary.Boundary (x ^ k) (m * k) (a ^ k)

WittCarryAtlas.Ternary.Boundary.exact_iff {m : ℕ} {a : ZMod 3} {w : List (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Boundary (WittCarryAtlas.Witt.A w) m a) : 8 * WittCarryAtlas.Witt.d w = ↑m ↔ a ≠ 0

WittCarryAtlas.Ternary.blockSign : List (List (ZMod 3)) → ZMod 3

WittCarryAtlas.Ternary.crossSign (R : List (ZMod 3)) (l : List (List (ZMod 3))) : ZMod 3

WittCarryAtlas.Ternary.boundarySign : List (List (ZMod 3)) → ZMod 3

WittCarryAtlas.Ternary.blockSign_eq {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l) :
  (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l)).coeff
      (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l)) =
    WittCarryAtlas.Ternary.blockSign l

WittCarryAtlas.Ternary.crossing_signed {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l)
  (R : List (ZMod 3)) :
  WittCarryAtlas.Ternary.Boundary (WittCarryAtlas.Ternary.crossing R l)
    (9 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length))
    (WittCarryAtlas.Ternary.crossSign R l)

WittCarryAtlas.Ternary.signed_boundary (w : List (ZMod 3))
  (hc : WittCarryAtlas.Ternary.blockSign (WittCarryAtlas.Ternary.blocks w) = 0) :
  WittCarryAtlas.Ternary.Boundary (WittCarryAtlas.Witt.A w) (9 * WittCarryAtlas.Ternary.W w)
    (WittCarryAtlas.Ternary.boundarySign (WittCarryAtlas.Ternary.blocks w))

WittCarryAtlas.Ternary.blockSign_word (w : List (ZMod 3)) :
  (WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Ternary.W w) =
    WittCarryAtlas.Ternary.blockSign (WittCarryAtlas.Ternary.blocks w)

WittCarryAtlas.Ternary.boundarySign_zero {l : List (List (ZMod 3))} (h : WittCarryAtlas.Ternary.blockSign l ≠ 0) :
  WittCarryAtlas.Ternary.boundarySign l = 0

WittCarryAtlas.Ternary.boundary_iff (w : List (ZMod 3)) :
  8 * WittCarryAtlas.Witt.d w = ↑(9 * WittCarryAtlas.Ternary.W w) ↔
    WittCarryAtlas.Ternary.boundarySign (WittCarryAtlas.Ternary.blocks w) ≠ 0

WittCarryAtlas.Ternary.survives (R : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.neighborTest (S : List (ZMod 3)) (pre post : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.boundaryDigits (l : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.blockSign_ne_iff (l : List (List (ZMod 3))) :
  WittCarryAtlas.Ternary.blockSign l ≠ 0 ↔ ∀ T ∈ l, WittCarryAtlas.Ternary.survives T

WittCarryAtlas.Ternary.first_cancel_test {S : List (ZMod 3)} {pre post : List (List (ZMod 3))}
  (hv : WittCarryAtlas.Ternary.validBlocks (post ++ S :: pre)) (hp : ∀ T ∈ pre, WittCarryAtlas.Ternary.survives T)
  (hs : ¬WittCarryAtlas.Ternary.survives S) :
  WittCarryAtlas.Ternary.boundarySign (post ++ S :: pre) ≠ 0 ↔ WittCarryAtlas.Ternary.neighborTest S pre post

WittCarryAtlas.Ternary.boundary_digits_iff (w : List (ZMod 3)) :
  8 * WittCarryAtlas.Witt.d w = ↑(9 * WittCarryAtlas.Ternary.W w) ↔
    WittCarryAtlas.Ternary.boundaryDigits (WittCarryAtlas.Ternary.blocks w)

WittCarryAtlas.Ternary.opposed (l : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.narrow_interval (w : List (ZMod 3))
  (hl : ↑(9 * WittCarryAtlas.Ternary.W w) < 8 * WittCarryAtlas.Witt.d w)
  (hu : 6 * WittCarryAtlas.Witt.d w < ↑(7 * WittCarryAtlas.Ternary.W w)) :
  WittCarryAtlas.Ternary.opposed (WittCarryAtlas.Ternary.blocks w)

WittCarryAtlas.Ternary.endDigit (b : ZMod 3) : List (ZMod 3 × ZMod 3) → ZMod 3

WittCarryAtlas.Ternary.balance (a b : ZMod 3) : List (ZMod 3 × ZMod 3) → ZMod 3

WittCarryAtlas.Ternary.middle (a b : ZMod 3) : List (ZMod 3 × ZMod 3) → List (ZMod 3)

WittCarryAtlas.Ternary.validSteps (l : List (ZMod 3 × ZMod 3)) : Prop

WittCarryAtlas.Ternary.increment (a b h m u t : ZMod 3) (e v : Polynomial (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.transferState (a b u t : ZMod 3) :
  List (ZMod 3 × ZMod 3) → Polynomial (ZMod 3) × Polynomial (ZMod 3)

WittCarryAtlas.Ternary.stepMatrix (a b h c m : ZMod 3) : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.transfer (a b : ZMod 3) : List (ZMod 3 × ZMod 3) → Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.middle_spec (a b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  (WittCarryAtlas.Ternary.middle a b l).length = 2 * l.length + 2 ∧
    (WittCarryAtlas.Ternary.middle a b l).headD 0 = a ∧
      (0 ∉ WittCarryAtlas.Ternary.middle a b l ↔ a ≠ 0 ∧ b ≠ 0 ∧ WittCarryAtlas.Ternary.validSteps l) ∧
        a - WittCarryAtlas.Ternary.evenSum (WittCarryAtlas.Ternary.middle a b l) = WittCarryAtlas.Ternary.balance a b l

WittCarryAtlas.Ternary.middle_mu (a b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  WittCarryAtlas.Ternary.mu (WittCarryAtlas.Ternary.middle a b l) = WittCarryAtlas.Ternary.balance a b l

WittCarryAtlas.Ternary.transfer_linear {a : ZMod 3} (ha : a ≠ 0) (b u t : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  have p := WittCarryAtlas.Ternary.transferState a b u t l;
  have M := WittCarryAtlas.Ternary.transfer a b l;
  have x := Polynomial.C (t - (a - b) * u);
  have y := Polynomial.C (-(a * u));
  p.1 + Polynomial.C t - Polynomial.C (WittCarryAtlas.Ternary.balance a b l * u) = M 0 0 * x + M 0 1 * y ∧
    p.2 - Polynomial.C (a * u) = M 1 0 * x + M 1 1 * y

WittCarryAtlas.Ternary.transfer_det (a b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) (h c : ZMod 3) :
  (WittCarryAtlas.Ternary.transfer a b ((h, c) :: l)).det =
    (1 - Polynomial.C (a * WittCarryAtlas.Ternary.endDigit b l) * Polynomial.X) *
      (WittCarryAtlas.Ternary.transfer a b l).det

WittCarryAtlas.Ternary.transfer_det_degree {a b : ZMod 3} {l : List (ZMod 3 × ZMod 3)} (ha : a ≠ 0) (hb : b ≠ 0)
  (hv : WittCarryAtlas.Ternary.validSteps l) :
  (WittCarryAtlas.Ternary.transfer a b l).det ≠ 0 ∧ (WittCarryAtlas.Ternary.transfer a b l).det.natDegree = l.length

WittCarryAtlas.Ternary.transfer_bounds (a b u t : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  have p := WittCarryAtlas.Ternary.transferState a b u t l;
  p.1.natDegree ≤ l.length ∧ p.2.natDegree ≤ l.length ∧ p.1.coeff 0 = 0 ∧ p.2.coeff 0 = 0

WittCarryAtlas.Ternary.label_det {a : ZMod 3} (ha : a ≠ 0) (b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  have p := WittCarryAtlas.Ternary.transferState a b 1 0 l;
  have q := WittCarryAtlas.Ternary.transferState a b 0 1 l;
  (p.1 - Polynomial.C (WittCarryAtlas.Ternary.balance a b l)) * q.2 - (q.1 + 1) * (p.2 - Polynomial.C a) =
    Polynomial.C a * (WittCarryAtlas.Ternary.transfer a b l).det

WittCarryAtlas.Ternary.label_nonzero {a b : ZMod 3} {l : List (ZMod 3 × ZMod 3)} (ha : a ≠ 0) (hb : b ≠ 0)
  (hv : WittCarryAtlas.Ternary.validSteps l) (hn : l ≠ []) :
  (WittCarryAtlas.Ternary.transferState a b 1 0 l).1 ≠ 0 ∨ (WittCarryAtlas.Ternary.transferState a b 0 1 l).1 ≠ 0

WittCarryAtlas.Ternary.selected (g f : Polynomial (ZMod 3)) (j family : ℕ) (x : ZMod 3) : Prop

WittCarryAtlas.Ternary.selected_unique {g f : Polynomial (ZMod 3)} {j k r s : ℕ} {x y : ZMod 3}
  (h : WittCarryAtlas.Ternary.selected g f j r x) (h' : WittCarryAtlas.Ternary.selected g f k s y) :
  j = k ∧ r = s ∧ x = y

WittCarryAtlas.Ternary.selected_exists {a b : ZMod 3} {l : List (ZMod 3 × ZMod 3)} (ha : a ≠ 0) (hb : b ≠ 0)
  (hv : WittCarryAtlas.Ternary.validSteps l) (hn : l ≠ []) :
  ∃ j r x,
    1 ≤ j ∧
      j ≤ l.length ∧
        WittCarryAtlas.Ternary.selected (WittCarryAtlas.Ternary.transferState a b 1 0 l).1
          (WittCarryAtlas.Ternary.transferState a b 0 1 l).1 j r x

WittCarryAtlas.Ternary.transfer_four :
  (WittCarryAtlas.Ternary.transferState 1 (-1) 1 0 [(1, -1)]).1 = Polynomial.X ∧
    (WittCarryAtlas.Ternary.transferState 1 (-1) 0 1 [(1, -1)]).1 = -Polynomial.X ∧
      (WittCarryAtlas.Ternary.transferState 1 (-1) 1 0 [(-1, -1)]).1 = 0 ∧
        (WittCarryAtlas.Ternary.transferState 1 (-1) 0 1 [(-1, -1)]).1 = Polynomial.X

WittCarryAtlas.Ternary.Van (x : Polynomial (ZMod 3)) (n : ℕ) : Prop

WittCarryAtlas.Ternary.First (x : Polynomial (ZMod 3)) (n : ℕ) (a : ZMod 3) : Prop

WittCarryAtlas.Ternary.Van.cut {x : Polynomial (ZMod 3)} {n m : ℕ} (h : WittCarryAtlas.Ternary.Van x n) (he : m ≤ n) :
  WittCarryAtlas.Ternary.Van x m

WittCarryAtlas.Ternary.Van.zero (n : ℕ) : WittCarryAtlas.Ternary.Van 0 n

WittCarryAtlas.Ternary.Van.add {x y : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van x n)
  (g : WittCarryAtlas.Ternary.Van y n) : WittCarryAtlas.Ternary.Van (x + y) n

WittCarryAtlas.Ternary.Van.sub {x y : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van x n)
  (g : WittCarryAtlas.Ternary.Van y n) : WittCarryAtlas.Ternary.Van (x - y) n

WittCarryAtlas.Ternary.Van.mul {x y : Polynomial (ZMod 3)} {n m : ℕ} (h : WittCarryAtlas.Ternary.Van x n)
  (g : WittCarryAtlas.Ternary.Van y m) : WittCarryAtlas.Ternary.Van (x * y) (n + m)

WittCarryAtlas.Ternary.Van.pow {x : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van x n) (k : ℕ) :
  WittCarryAtlas.Ternary.Van (x ^ k) (k * n)

WittCarryAtlas.Ternary.Van.left {x : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van x n)
  (y : Polynomial (ZMod 3)) : WittCarryAtlas.Ternary.Van (y * x) n

WittCarryAtlas.Ternary.Van.right {x : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van x n)
  (y : Polynomial (ZMod 3)) : WittCarryAtlas.Ternary.Van (x * y) n

WittCarryAtlas.Ternary.Van.eq {x y : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van (x - y) n) (i : ℕ)
  (hi : i < n) : x.coeff i = y.coeff i

WittCarryAtlas.Ternary.Van.of_eq {x y : Polynomial (ZMod 3)} {n : ℕ} (h : ∀ i < n, x.coeff i = y.coeff i) :
  WittCarryAtlas.Ternary.Van (x - y) n

WittCarryAtlas.Ternary.Van.trans {x y z : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van (x - y) n)
  (g : WittCarryAtlas.Ternary.Van (y - z) n) : WittCarryAtlas.Ternary.Van (x - z) n

WittCarryAtlas.Ternary.Van.cube {x y : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van (x - y) n) :
  WittCarryAtlas.Ternary.Van (x ^ 3 - y ^ 3) (3 * n)

WittCarryAtlas.Ternary.Van.frob {x y : Polynomial (ZMod 3)} {n : ℕ} (h : WittCarryAtlas.Ternary.Van (x - y) n) (k : ℕ) :
  WittCarryAtlas.Ternary.Van (x ^ 3 ^ k - y ^ 3 ^ k) (3 ^ k * n)

WittCarryAtlas.Ternary.Van.squares {x y : Polynomial (ZMod 3)} {n m : ℕ} (h : WittCarryAtlas.Ternary.Van (x - y) n)
  (hx : WittCarryAtlas.Ternary.Van x m) (hy : WittCarryAtlas.Ternary.Van y m) :
  WittCarryAtlas.Ternary.Van (x ^ 2 - y ^ 2) (n + m)

WittCarryAtlas.Ternary.First.order {x : Polynomial (ZMod 3)} {n : ℕ} {a : ZMod 3}
  (h : WittCarryAtlas.Ternary.First x n a) : WittCarryAtlas.HasOrder x n

WittCarryAtlas.Ternary.First.mul {x y : Polynomial (ZMod 3)} {n m : ℕ} {a b : ZMod 3}
  (h : WittCarryAtlas.Ternary.First x n a) (g : WittCarryAtlas.Ternary.First y m b) :
  WittCarryAtlas.Ternary.First (x * y) (n + m) (a * b)

WittCarryAtlas.Ternary.First.pow {x : Polynomial (ZMod 3)} {n : ℕ} {a : ZMod 3} (h : WittCarryAtlas.Ternary.First x n a)
  (k : ℕ) : WittCarryAtlas.Ternary.First (x ^ k) (k * n) (a ^ k)

WittCarryAtlas.Ternary.First.scale {x : Polynomial (ZMod 3)} {n : ℕ} {a b : ZMod 3}
  (h : WittCarryAtlas.Ternary.First x n a) (hb : b ≠ 0) : WittCarryAtlas.Ternary.First (Polynomial.C b * x) n (b * a)

WittCarryAtlas.Ternary.First.congr {x y : Polynomial (ZMod 3)} {n m : ℕ} {a : ZMod 3}
  (h : WittCarryAtlas.Ternary.First x n a) (he : WittCarryAtlas.Ternary.Van (y - x) m) (hm : n < m) :
  WittCarryAtlas.Ternary.First y n a

WittCarryAtlas.Ternary.van_A (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Ternary.W w)

WittCarryAtlas.Ternary.van_zero_append {k : ℕ} (w : List (ZMod 3)) (hk : 2 * k ≤ 3 * WittCarryAtlas.Ternary.W w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A (w ++ [0]) - WittCarryAtlas.Witt.A w) k

WittCarryAtlas.Ternary.cube_const (a : ZMod 3) : Polynomial.C a ^ 3 = Polynomial.C a

WittCarryAtlas.Ternary.pow_const (a : ZMod 3) (n : ℕ) : Polynomial.C a ^ 3 ^ n = Polynomial.C a

WittCarryAtlas.Ternary.unit_sq {a : ZMod 3} (h : a ≠ 0) : a ^ 2 = 1

WittCarryAtlas.Ternary.Through.weaken {x : Polynomial (ZMod 3)} {n m : ℕ} {f : Polynomial ℚ}
  (h : WittCarryAtlas.Ternary.Through n f x) (hm : m ≤ n) : WittCarryAtlas.Ternary.Through m f x

WittCarryAtlas.Ternary.Through.start (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.Through n (WittCarryAtlas.Ternary.wordGhost w 0) (WittCarryAtlas.Witt.A w)

WittCarryAtlas.Ternary.Through.unique {x y : Polynomial (ZMod 3)} {n : ℕ} {f : Polynomial ℚ}
  (h : WittCarryAtlas.Ternary.Through n f x) (g : WittCarryAtlas.Ternary.Through n f y) :
  WittCarryAtlas.Ternary.Van (x - y) (n + 1)

WittCarryAtlas.Ternary.width (n : ℕ) : ℕ

WittCarryAtlas.Ternary.scalarHead (b : ZMod 3) (j : ℕ) (x : Polynomial (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.delta (w : List (ZMod 3)) (b : ZMod 3) (j : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.scalar_head_window {N j : ℕ} {b : ZMod 3} {w : List (ZMod 3)} (hb : b ≠ 0)
  (hN :
    4 * N < WittCarryAtlas.Ternary.width (j + 1) * (WittCarryAtlas.Ternary.W w * WittCarryAtlas.Ternary.H (j + 1))) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.delta w b j)
    (WittCarryAtlas.Ternary.scalarHead b j (WittCarryAtlas.Witt.A w))

WittCarryAtlas.Ternary.width_split (r s : ℕ) (hs : 0 < s) :
  WittCarryAtlas.Ternary.width (r + s) * WittCarryAtlas.Ternary.H (r + s) ≤
    WittCarryAtlas.Ternary.width s * (WittCarryAtlas.Ternary.H r * WittCarryAtlas.Ternary.H s)

WittCarryAtlas.Ternary.H_shift {n : ℕ} (hn : 0 < n) : WittCarryAtlas.Ternary.H (n + 2) = 3 * WittCarryAtlas.Ternary.H n

WittCarryAtlas.Ternary.CubeLink (N : ℕ) (f g : Polynomial ℚ) : Prop

WittCarryAtlas.Ternary.link_append {N j : ℕ} {b : ZMod 3} {w : List (ZMod 3)} (hb : b ≠ 0)
  (hN :
    4 * N <
      3 * (WittCarryAtlas.Ternary.width (j + 1) * (WittCarryAtlas.Ternary.W w * WittCarryAtlas.Ternary.H (j + 1))))
  (h :
    WittCarryAtlas.Ternary.CubeLink N (WittCarryAtlas.Ternary.wordGhost w (j + 1))
      (WittCarryAtlas.Ternary.wordGhost w (j + 1 + 2))) :
  WittCarryAtlas.Ternary.CubeLink N (WittCarryAtlas.Ternary.wordGhost (w ++ [b]) j)
    (WittCarryAtlas.Ternary.wordGhost (w ++ [b]) (j + 2))

WittCarryAtlas.Ternary.link_start {N j : ℕ} (l : List (List (ZMod 3))) (hv : WittCarryAtlas.Ternary.validBlocks l)
  (hj : 0 < j)
  (hN :
    4 * N <
      3 *
        (WittCarryAtlas.Ternary.width j *
          (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H j))) :
  WittCarryAtlas.Ternary.CubeLink N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l) j)
    (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l) (j + 2))

WittCarryAtlas.Ternary.link_run {N j : ℕ} {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l)
  (R : List (ZMod 3)) (hu : 0 ∉ R) (hp : 0 < R.length + j)
  (hN :
    4 * N <
      3 *
        (WittCarryAtlas.Ternary.width (R.length + j) *
          (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H (R.length + j)))) :
  WittCarryAtlas.Ternary.CubeLink N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l ++ R) j)
    (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l ++ R) (j + 2))

WittCarryAtlas.Ternary.ghost_two {N : ℕ} {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l)
  (R : List (ZMod 3)) (hu : 0 ∉ R) (hr : 0 < R.length)
  (hN :
    4 * N <
      3 * (WittCarryAtlas.Ternary.width R.length * WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ R))) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l ++ R) 2)
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l ++ R) ^ 3)

WittCarryAtlas.Ternary.append_two_window {N : ℕ} {b : ZMod 3} {l : List (List (ZMod 3))}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (R : List (ZMod 3)) (hu : 0 ∉ R) (hr : 0 < R.length) {c : ZMod 3}
  (hb : b ≠ 0) (hc : c ≠ 0)
  (hN :
    4 * N <
      3 * (WittCarryAtlas.Ternary.width R.length * WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ R))) :
  have w := WittCarryAtlas.Ternary.baseWord l ++ R;
  ∀ i ≤ N,
    (WittCarryAtlas.Witt.A (w ++ [b, c])).coeff i =
      (WittCarryAtlas.Witt.A w ^ 3 + Polynomial.C b * WittCarryAtlas.Witt.A w ^ 4 -
            Polynomial.C c * WittCarryAtlas.Witt.A (w ++ [b]) ^ 2).coeff
        i

WittCarryAtlas.Ternary.realize (Y Z : Polynomial (ZMod 3)) :
  ℕ → Polynomial (ZMod 3) → Polynomial (ZMod 3) → Polynomial (ZMod 3)

WittCarryAtlas.Ternary.realize_zero (Y Z : Polynomial (ZMod 3)) (n : ℕ) : WittCarryAtlas.Ternary.realize Y Z n 0 0 = 0

WittCarryAtlas.Ternary.realize_const (Y Z : Polynomial (ZMod 3)) (n : ℕ) (u t : ZMod 3) :
  WittCarryAtlas.Ternary.realize Y Z n (Polynomial.C u) (Polynomial.C t) =
    Polynomial.C u * Y ^ (4 * 3 ^ n) + Polynomial.C t * Z ^ 3 ^ n

WittCarryAtlas.Ternary.realize_add (Y Z : Polynomial (ZMod 3)) (n : ℕ) (g f p q : Polynomial (ZMod 3)) :
  WittCarryAtlas.Ternary.realize Y Z n (g + p) (f + q) =
    WittCarryAtlas.Ternary.realize Y Z n g f + WittCarryAtlas.Ternary.realize Y Z n p q

WittCarryAtlas.Ternary.realize_scale (Y Z : Polynomial (ZMod 3)) (n : ℕ) (b : ZMod 3) (g f : Polynomial (ZMod 3)) :
  WittCarryAtlas.Ternary.realize Y Z n (Polynomial.C b * g) (Polynomial.C b * f) =
    Polynomial.C b * WittCarryAtlas.Ternary.realize Y Z n g f

WittCarryAtlas.Ternary.realize_sub (Y Z : Polynomial (ZMod 3)) (n : ℕ) (g f p q : Polynomial (ZMod 3)) :
  WittCarryAtlas.Ternary.realize Y Z n (g - p) (f - q) =
    WittCarryAtlas.Ternary.realize Y Z n g f - WittCarryAtlas.Ternary.realize Y Z n p q

WittCarryAtlas.Ternary.realize_shift (Y Z : Polynomial (ZMod 3)) (n : ℕ) (g f : Polynomial (ZMod 3)) :
  WittCarryAtlas.Ternary.realize Y Z (n + 1) (Polynomial.X * g) (Polynomial.X * f) =
    Y ^ (10 * 3 ^ n) * WittCarryAtlas.Ternary.realize Y Z n g f

WittCarryAtlas.Ternary.realize_cube {g f : Polynomial (ZMod 3)} {n : ℕ} (Y Z : Polynomial (ZMod 3))
  (hg : g.natDegree ≤ n) (hf : f.natDegree ≤ n) :
  WittCarryAtlas.Ternary.realize Y Z (n + 1) g f = WittCarryAtlas.Ternary.realize Y Z n g f ^ 3

WittCarryAtlas.Ternary.realize_bound {Y Z : Polynomial (ZMod 3)} {m : ℕ} (hy : WittCarryAtlas.Ternary.Van Y (2 * m))
  (hz : WittCarryAtlas.Ternary.Van Z (9 * m)) (n : ℕ) (g f : Polynomial (ZMod 3)) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.realize Y Z n g f) (8 * 3 ^ n * m)

WittCarryAtlas.Ternary.realize_first {Y Z g f : Polynomial (ZMod 3)} {n j r m : ℕ} {a y z : ZMod 3}
  (hy : WittCarryAtlas.Ternary.First Y (2 * m) y) (hz : WittCarryAtlas.Ternary.First Z (9 * m) z) (hm : 0 < m)
  (hs : WittCarryAtlas.Ternary.selected g f j r a) (hj : j ≤ n) :
  ∃ d,
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.realize Y Z n g f) d (if r = 1 then a else a * z) ∧
      d + (if r = 1 then 2 else 1) * 3 ^ (n - j) * m = 10 * 3 ^ n * m

WittCarryAtlas.Ternary.ternary_square (x y : Polynomial (ZMod 3)) : (x + y) ^ 2 = x ^ 2 - x * y + y ^ 2

WittCarryAtlas.Ternary.errE (u y z : Polynomial (ZMod 3)) (m : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.errJ (o y : Polynomial (ZMod 3)) (a : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.mix (a b h m : ZMod 3) (y z D V : Polynomial (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.labelsE (Y Z : Polynomial (ZMod 3)) (a b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  Polynomial (ZMod 3)

WittCarryAtlas.Ternary.labelsV (Y Z : Polynomial (ZMod 3)) (a b : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  Polynomial (ZMod 3)

WittCarryAtlas.Ternary.labels_step (Y Z : Polynomial (ZMod 3)) (a b h c : ZMod 3) (l : List (ZMod 3 × ZMod 3)) :
  have y := Y ^ 3 ^ l.length;
  have z := Z ^ 3 ^ l.length;
  WittCarryAtlas.Ternary.labelsV Y Z a b ((h, c) :: l) =
      WittCarryAtlas.Ternary.labelsV Y Z a b l ^ 3 +
        y ^ 10 *
          WittCarryAtlas.Ternary.mix a (WittCarryAtlas.Ternary.endDigit b l) h (WittCarryAtlas.Ternary.balance a b l) y
            z (WittCarryAtlas.Ternary.labelsE Y Z a b l) (WittCarryAtlas.Ternary.labelsV Y Z a b l) ∧
    WittCarryAtlas.Ternary.labelsE Y Z a b ((h, c) :: l) =
      WittCarryAtlas.Ternary.labelsE Y Z a b l ^ 3 -
        Polynomial.C (a * c) * WittCarryAtlas.Ternary.labelsV Y Z a b ((h, c) :: l)

WittCarryAtlas.Ternary.tracks (a m : ZMod 3) (p : ℕ) (y z o u E V : Polynomial (ZMod 3)) : Prop

WittCarryAtlas.Ternary.tracks_step {a b c h m : ZMod 3} {u o u' o' y z : Polynomial (ZMod 3)} {p : ℕ} (ha : a ≠ 0)
  (hy : WittCarryAtlas.Ternary.Van y (2 * p)) (hz : WittCarryAtlas.Ternary.Van z (9 * p))
  (ho : WittCarryAtlas.Ternary.Van (o' - (o ^ 3 + Polynomial.C b * o ^ 4 - Polynomial.C h * u ^ 2)) (18 * p))
  (he : WittCarryAtlas.Ternary.Van (u' - (u ^ 3 - Polynomial.C c * o' ^ 2)) (30 * p)) {E V : Polynomial (ZMod 3)}
  (ht : WittCarryAtlas.Ternary.tracks a m p y z o u E V) :
  have V' := V ^ 3 + y ^ 10 * WittCarryAtlas.Ternary.mix a b h m y z E V;
  WittCarryAtlas.Ternary.tracks a (m - c) (3 * p) (y ^ 3) (z ^ 3) o' u' (E ^ 3 - Polynomial.C (a * c) * V') V'

WittCarryAtlas.Ternary.ghost_one_B (w : List (ZMod 3)) {N : ℕ} (hn : N < 3 * WittCarryAtlas.Ternary.W w) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 1) (WittCarryAtlas.Witt.B w)

WittCarryAtlas.Ternary.ghost_two_C (w : List (ZMod 3)) {N m : ℕ}
  (hb : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w) m) (hn : N < 9 * WittCarryAtlas.Ternary.W w)
  (hm : N < 3 * m) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 2) (WittCarryAtlas.Ternary.auxC w)

WittCarryAtlas.Ternary.incoming (l : List (List (ZMod 3))) (S : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.left_sizes {S : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.posEven S.length) :
  2 * WittCarryAtlas.Ternary.H (S.length + 1) = 3 * WittCarryAtlas.Ternary.H S.length ∧
    2 * WittCarryAtlas.Ternary.H (S.length + 3) = 9 * WittCarryAtlas.Ternary.H S.length

WittCarryAtlas.Ternary.head_unit_of_pos {S : List (ZMod 3)} (hu : 0 ∉ S) (hp : 0 < S.length) : S.headD 0 ≠ 0

WittCarryAtlas.Ternary.field_frob (a : ZMod 3) (n : ℕ) : a ^ 3 ^ n = a

WittCarryAtlas.Ternary.even_power_first {p : ℕ} {x : Polynomial (ZMod 3)} {y : ZMod 3}
  (hx : WittCarryAtlas.Ternary.First x p y) {n : ℕ} (hn : 0 < n) :
  WittCarryAtlas.Ternary.First (x ^ WittCarryAtlas.Ternary.H n) (WittCarryAtlas.Ternary.H n * p) 1

WittCarryAtlas.Ternary.left_terms {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S) (hs : WittCarryAtlas.Ternary.posEven S.length)
  (hx : WittCarryAtlas.Ternary.blockSign l ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) :
  have w := WittCarryAtlas.Ternary.baseWord l ++ S;
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w) (3 * p) (-S.headD 0) ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.incoming l S) (9 * p) (-S.headD 0) ∧
      WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 3) (7 * p + 1)

WittCarryAtlas.Ternary.first_pair_window {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p : ℕ} {a b : ZMod 3}
  (hu : 0 ∉ S) (hs : WittCarryAtlas.Ternary.posEven S.length)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (ha : a ≠ 0) (hb : b ≠ 0) :
  have v := WittCarryAtlas.Ternary.baseWord (S :: l);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (v ++ [a, b]) -
      (WittCarryAtlas.Ternary.incoming l S + Polynomial.C a * WittCarryAtlas.Witt.A v ^ 4 +
          WittCarryAtlas.Witt.A v ^ 5 -
        Polynomial.C b * WittCarryAtlas.Witt.A (v ++ [a]) ^ 2))
    (12 * p)

WittCarryAtlas.Ternary.first_pair_error {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p : ℕ} {a b : ZMod 3}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S) (hs : WittCarryAtlas.Ternary.posEven S.length)
  (hx : WittCarryAtlas.Ternary.blockSign l ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (ha : a ≠ 0) (hb : b ≠ 0) :
  have w := WittCarryAtlas.Ternary.baseWord l ++ S;
  have v := WittCarryAtlas.Ternary.baseWord (S :: l);
  have y := WittCarryAtlas.Witt.A v;
  have z := WittCarryAtlas.Ternary.incoming l S;
  have o := WittCarryAtlas.Witt.A (v ++ [a]);
  have u := WittCarryAtlas.Witt.A (v ++ [a, b]);
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.errJ o y a) (6 * p) ∧
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.errE u y z (a - b)) (10 * p) ∧
      (a = b →
        WittCarryAtlas.Ternary.Van (u - z - y ^ 3 * WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w) (11 * p + 1))

WittCarryAtlas.Ternary.middle_drop (a b : ZMod 3) (digs : List (ZMod 3 × ZMod 3)) :
  (WittCarryAtlas.Ternary.middle a b digs).dropLast ++ [WittCarryAtlas.Ternary.endDigit b digs] =
    WittCarryAtlas.Ternary.middle a b digs

WittCarryAtlas.Ternary.middle_weight {a b : ZMod 3} {digs : List (ZMod 3 × ZMod 3)} (v : List (ZMod 3))
  (hv : WittCarryAtlas.Ternary.activeRun v = []) (hu : 0 ∉ WittCarryAtlas.Ternary.middle a b digs) :
  WittCarryAtlas.Ternary.W (v ++ WittCarryAtlas.Ternary.middle a b digs) =
    WittCarryAtlas.Ternary.W v * (4 * 3 ^ digs.length)

WittCarryAtlas.Ternary.middle_tracks {a b : ZMod 3} {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p : ℕ}
  {digs : List (ZMod 3 × ZMod 3)} (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S)
  (hs : WittCarryAtlas.Ternary.posEven S.length) (hx : WittCarryAtlas.Ternary.blockSign l ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (ha : a ≠ 0) (hb : b ≠ 0)
  (hd : WittCarryAtlas.Ternary.validSteps digs) :
  have v := WittCarryAtlas.Ternary.baseWord (S :: l);
  have y := WittCarryAtlas.Witt.A v;
  have z := WittCarryAtlas.Ternary.incoming l S;
  have q := 3 ^ digs.length;
  WittCarryAtlas.Ternary.tracks a (WittCarryAtlas.Ternary.balance a b digs) (q * p) (y ^ q) (z ^ q)
    (WittCarryAtlas.Witt.A (v ++ (WittCarryAtlas.Ternary.middle a b digs).dropLast))
    (WittCarryAtlas.Witt.A (v ++ WittCarryAtlas.Ternary.middle a b digs)) (WittCarryAtlas.Ternary.labelsE y z a b digs)
    (WittCarryAtlas.Ternary.labelsV y z a b digs)

WittCarryAtlas.Ternary.survivor (a b : ZMod 3) (digs : List (ZMod 3 × ZMod 3)) (r j : ℕ) (x : ZMod 3) : Prop

WittCarryAtlas.Ternary.correctionSize (n r j : ℕ) : ℕ

WittCarryAtlas.Ternary.survivor_exists {a b : ZMod 3} {digs : List (ZMod 3 × ZMod 3)} (ha : a ≠ 0) (hb : b ≠ 0)
  (hd : WittCarryAtlas.Ternary.validSteps digs) : ∃ r j x, WittCarryAtlas.Ternary.survivor a b digs r j x

WittCarryAtlas.Ternary.survivor_size {a b x : ZMod 3} {j r : ℕ} {digs : List (ZMod 3 × ZMod 3)}
  (h : WittCarryAtlas.Ternary.survivor a b digs r j x) :
  9 * 3 ^ digs.length < WittCarryAtlas.Ternary.correctionSize digs.length r j ∧
    WittCarryAtlas.Ternary.correctionSize digs.length r j ≤ 11 * 3 ^ digs.length ∧
      (digs ≠ [] → WittCarryAtlas.Ternary.correctionSize digs.length r j < 10 * 3 ^ digs.length)

WittCarryAtlas.Ternary.center_first {a b x : ZMod 3} {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p j r : ℕ}
  {digs : List (ZMod 3 × ZMod 3)} (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S)
  (hs : WittCarryAtlas.Ternary.posEven S.length) (hx : WittCarryAtlas.Ternary.blockSign l ≠ 0)
  (ht : WittCarryAtlas.Ternary.blockSign (S :: l) ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (ha : a ≠ 0) (hb : b ≠ 0)
  (hd : WittCarryAtlas.Ternary.validSteps digs) (hc : WittCarryAtlas.Ternary.balance a b digs = 0)
  (h : WittCarryAtlas.Ternary.survivor a b digs r j x) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord (WittCarryAtlas.Ternary.middle a b digs :: S :: l)) -
      WittCarryAtlas.Ternary.incoming l S ^ 3 ^ digs.length)
    (WittCarryAtlas.Ternary.correctionSize digs.length r j * p) (if r = 1 then x else x * -S.headD 0)

WittCarryAtlas.Ternary.cancelled_bound {l : List (List (ZMod 3))} (hv : WittCarryAtlas.Ternary.validBlocks l)
  (hc : WittCarryAtlas.Ternary.blockSign l = 0) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l))
    ((9 * WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) + 7) / 8)

WittCarryAtlas.Ternary.raised_window {l : List (List (ZMod 3))} {R : List (ZMod 3)} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hc : WittCarryAtlas.Ternary.blockSign l = 0)
  (hw : 4 ≤ WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l)) (hr : R ≠ []) (hu : 0 ∉ R)
  (hn : 48 * N < 59 * WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord (R :: l))) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord (R :: l)) -
      (WittCarryAtlas.Ternary.crossing R l +
        Polynomial.C (WittCarryAtlas.Ternary.mu R) *
          WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord l) ^ WittCarryAtlas.Ternary.H R.length))
    (N + 1)

WittCarryAtlas.Ternary.raised_crossing {l : List (List (ZMod 3))} {R : List (ZMod 3)} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hc : WittCarryAtlas.Ternary.blockSign l.tail = 0) (hu : 0 ∉ R)
  (hn : 64 * N < 81 * WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord (R :: l))) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.crossing R l) (N + 1)

WittCarryAtlas.Ternary.incoming_match {l : List (List (ZMod 3))} {S : List (ZMod 3)} {p : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S) (hs : WittCarryAtlas.Ternary.posEven S.length)
  (hm : WittCarryAtlas.Ternary.mu S ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (n t : ℕ) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.baseWord (S :: l)) ^ (18 * 3 ^ n * 3 ^ t) -
      (WittCarryAtlas.Ternary.incoming l S ^ 3 ^ n) ^ (4 * 3 ^ t))
    (38 * 3 ^ n * p * 3 ^ t + 1)

WittCarryAtlas.Ternary.fourth_first {u z : Polynomial (ZMod 3)} {s x : ZMod 3} {p k : ℕ}
  (hz : WittCarryAtlas.Ternary.First z p s) (hu : WittCarryAtlas.Ternary.First (u - z) k x) (hk : p < k) (t : ℕ) :
  WittCarryAtlas.Ternary.First (u ^ (4 * 3 ^ t) - z ^ (4 * 3 ^ t)) (3 ^ t * (3 * p + k)) (s * x)

WittCarryAtlas.Ternary.middle_even (a b : ZMod 3) (digs : List (ZMod 3 × ZMod 3)) :
  WittCarryAtlas.Ternary.posEven (WittCarryAtlas.Ternary.middle a b digs).length

WittCarryAtlas.Ternary.middle_cancel {a b : ZMod 3} {digs : List (ZMod 3 × ZMod 3)}
  (hc : WittCarryAtlas.Ternary.balance a b digs = 0) (l : List (List (ZMod 3))) :
  WittCarryAtlas.Ternary.blockSign (WittCarryAtlas.Ternary.middle a b digs :: l) = 0

WittCarryAtlas.Ternary.triple_first {a b x : ZMod 3} {p t r j : ℕ} {l : List (List (ZMod 3))} {S R : List (ZMod 3)}
  {digs : List (ZMod 3 × ZMod 3)} (hv : WittCarryAtlas.Ternary.validBlocks l) (hu : 0 ∉ S)
  (hs : WittCarryAtlas.Ternary.posEven S.length) (hx : WittCarryAtlas.Ternary.blockSign l ≠ 0)
  (ht : WittCarryAtlas.Ternary.blockSign (S :: l) ≠ 0)
  (hw : WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l ++ S) = 2 * p) (ha : a ≠ 0) (hb : b ≠ 0)
  (hd : WittCarryAtlas.Ternary.validSteps digs) (hc : WittCarryAtlas.Ternary.balance a b digs = 0)
  (h : WittCarryAtlas.Ternary.survivor a b digs r j x) (hr : R.length = 2 * t + 2) (hvR : 0 ∉ R)
  (hm : WittCarryAtlas.Ternary.mu R = a) :
  have w := WittCarryAtlas.Ternary.baseWord (R :: WittCarryAtlas.Ternary.middle a b digs :: S :: l);
  WittCarryAtlas.Ternary.W w = 32 * 3 ^ digs.length * (p * 3 ^ t) ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w)
      ((27 * 3 ^ digs.length + WittCarryAtlas.Ternary.correctionSize digs.length r j) * (p * 3 ^ t))
      (a * (-S.headD 0 * if r = 1 then x else x * -S.headD 0))

WittCarryAtlas.Ternary.latest (x : ZMod 3) : List (List (ZMod 3)) → ZMod 3

WittCarryAtlas.Ternary.signedRatio (w : List (ZMod 3)) (D T : ℕ) (x : ZMod 3) : Prop

WittCarryAtlas.Ternary.First.unclose {w : List (ZMod 3)} {x : ZMod 3} {n : ℕ}
  (h : WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A (w ++ [0])) n x)
  (hn : 2 * n < 3 * WittCarryAtlas.Ternary.W w) : WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w) n x

WittCarryAtlas.Ternary.signedRatio.unclose {w : List (ZMod 3)} {x : ZMod 3} {D T : ℕ}
  (h : WittCarryAtlas.Ternary.signedRatio (w ++ [0]) D T x) (hD : 16 * D ≤ 19 * T) :
  WittCarryAtlas.Ternary.signedRatio w D T x

WittCarryAtlas.Ternary.signedRatio.extend {l more : List (List (ZMod 3))} {x : ZMod 3} {D T : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks (more ++ l)) (hc : WittCarryAtlas.Ternary.blockSign l = 0)
  (ht : WittCarryAtlas.Ternary.blockSign l.tail = 0) (hs : ∀ U ∈ more, WittCarryAtlas.Ternary.survives U)
  (h : WittCarryAtlas.Ternary.signedRatio (WittCarryAtlas.Ternary.baseWord l) D T x) (hD : 16 * D ≤ 19 * T)
  (hT : 4 ≤ T) :
  WittCarryAtlas.Ternary.signedRatio (WittCarryAtlas.Ternary.baseWord (more ++ l)) D T
    (WittCarryAtlas.Ternary.latest x more)

WittCarryAtlas.Ternary.opposed_ratio {l more : List (List (ZMod 3))} {w R S : List (ZMod 3)} {a b x : ZMod 3} {r j : ℕ}
  {digs : List (ZMod 3 × ZMod 3)}
  (hw : WittCarryAtlas.Ternary.baseWord (more ++ R :: WittCarryAtlas.Ternary.middle a b digs :: S :: l) = w ++ [0])
  (hv : WittCarryAtlas.Ternary.validBlocks (more ++ R :: WittCarryAtlas.Ternary.middle a b digs :: S :: l))
  (hp : ∀ U ∈ S :: l, WittCarryAtlas.Ternary.survives U) (hs : WittCarryAtlas.Ternary.posEven S.length)
  (hr : WittCarryAtlas.Ternary.posEven R.length) (hc : WittCarryAtlas.Ternary.balance a b digs = 0)
  (hm : WittCarryAtlas.Ternary.mu R = a) (hs' : ∀ U ∈ more, WittCarryAtlas.Ternary.survives U)
  (h : WittCarryAtlas.Ternary.survivor a b digs r j x) :
  WittCarryAtlas.Ternary.signedRatio w (27 * 3 ^ digs.length + WittCarryAtlas.Ternary.correctionSize digs.length r j)
    (32 * 3 ^ digs.length) (WittCarryAtlas.Ternary.latest (a * (-S.headD 0 * if r = 1 then x else x * -S.headD 0)) more)

WittCarryAtlas.Ternary.narrow (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.familyRatio (w : List (ZMod 3)) (r j : ℕ) : Prop

WittCarryAtlas.Ternary.longOpposed (l : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.narrow_nat (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.narrow w ↔
    9 * WittCarryAtlas.Ternary.W w < 8 * (WittCarryAtlas.Witt.A w).natTrailingDegree ∧
      6 * (WittCarryAtlas.Witt.A w).natTrailingDegree < 7 * WittCarryAtlas.Ternary.W w

WittCarryAtlas.Ternary.First.index {w : List (ZMod 3)} {x : ZMod 3} {n : ℕ}
  (h : WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w) n x) : (WittCarryAtlas.Witt.A w).natTrailingDegree = n

WittCarryAtlas.Ternary.signedRatio.even {w : List (ZMod 3)} {x : ZMod 3} {D T : ℕ}
  (h : WittCarryAtlas.Ternary.signedRatio w D T x) : 2 ∣ (WittCarryAtlas.Witt.A w).natTrailingDegree

WittCarryAtlas.Ternary.short_ratio {w : List (ZMod 3)} {x : ZMod 3} (h : WittCarryAtlas.Ternary.signedRatio w 38 32 x) :
  16 * (WittCarryAtlas.Witt.A w).natTrailingDegree = 19 * WittCarryAtlas.Ternary.W w ∧ ¬WittCarryAtlas.Ternary.narrow w

WittCarryAtlas.Ternary.long_ratio {w : List (ZMod 3)} {a b x : ZMod 3} {r j : ℕ} {digs : List (ZMod 3 × ZMod 3)}
  (hd : digs ≠ []) (h : WittCarryAtlas.Ternary.survivor a b digs r j x) {y : ZMod 3}
  (hs :
    WittCarryAtlas.Ternary.signedRatio w (27 * 3 ^ digs.length + WittCarryAtlas.Ternary.correctionSize digs.length r j)
      (32 * 3 ^ digs.length) y) :
  (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧ j ≤ digs.length ∧ WittCarryAtlas.Ternary.familyRatio w r j ∧ WittCarryAtlas.Ternary.narrow w

WittCarryAtlas.Ternary.middle_of_even {M : List (ZMod 3)} (h : WittCarryAtlas.Ternary.posEven M.length) :
  ∃ a b digs, M = WittCarryAtlas.Ternary.middle a b digs

WittCarryAtlas.Ternary.opposed_cases {w M R : List (ZMod 3)} {more pre : List (List (ZMod 3))}
  (he : WittCarryAtlas.Ternary.blocks w = more ++ R :: M :: pre) (hp : ∀ T ∈ pre, WittCarryAtlas.Ternary.survives T)
  (hc : ¬WittCarryAtlas.Ternary.survives M) (hs : ∀ T ∈ more, WittCarryAtlas.Ternary.survives T)
  (hl : WittCarryAtlas.Ternary.paired M pre) (hr : WittCarryAtlas.Ternary.paired R (M :: pre))
  (hm : WittCarryAtlas.Ternary.mu R = M.headD 0) :
  2 ∣ (WittCarryAtlas.Witt.A w).natTrailingDegree ∧
    (M.length = 2 ∧
        16 * (WittCarryAtlas.Witt.A w).natTrailingDegree = 19 * WittCarryAtlas.Ternary.W w ∧
          ¬WittCarryAtlas.Ternary.narrow w ∨
      4 ≤ M.length ∧
        WittCarryAtlas.Ternary.narrow w ∧
          ∃ r j, (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧ 2 * j + 2 ≤ M.length ∧ WittCarryAtlas.Ternary.familyRatio w r j)

WittCarryAtlas.Ternary.narrow_classification {w : List (ZMod 3)} (hn : WittCarryAtlas.Ternary.narrow w) :
  WittCarryAtlas.Ternary.longOpposed (WittCarryAtlas.Ternary.blocks w) ∧
    2 ∣ (WittCarryAtlas.Witt.A w).natTrailingDegree ∧
      ∃ r j, (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧ WittCarryAtlas.Ternary.familyRatio w r j

WittCarryAtlas.Ternary.narrow_iff (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.narrow w ↔ WittCarryAtlas.Ternary.longOpposed (WittCarryAtlas.Ternary.blocks w)

WittCarryAtlas.Ternary.narrow_no_power {w : List (ZMod 3)} (hn : WittCarryAtlas.Ternary.narrow w) (n : ℕ) :
  WittCarryAtlas.Witt.d w ≠ 3 ^ n

WittCarryAtlas.Ternary.flanked {x : ZMod 3} {r j : ℕ} (digs : List (ZMod 3 × ZMod 3))
  (hd : WittCarryAtlas.Ternary.validSteps digs) (hc : WittCarryAtlas.Ternary.balance 1 1 digs = 0)
  (h : WittCarryAtlas.Ternary.survivor 1 1 digs r j x) :
  WittCarryAtlas.Ternary.signedRatio ([1, 2, 0] ++ WittCarryAtlas.Ternary.middle 1 1 digs ++ [0, 2, 1])
    (27 * 3 ^ digs.length + WittCarryAtlas.Ternary.correctionSize digs.length r j) (32 * 3 ^ digs.length)
    (1 * (-1 * if r = 1 then x else x * -1))

WittCarryAtlas.Ternary.order_12011021 :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A [1, 2, 0, 1, 1, 0, 2, 1]) 76 1

WittCarryAtlas.Ternary.ghost_even_window_gain {N j : ℕ} {v : List (ZMod 3)}
  (hv : WittCarryAtlas.Ternary.activeRun v = []) (R : List (ZMod 3)) (hr : R ≠ []) (hu : 0 ∉ R)
  (hj : (R.length + j) % 2 = 0) {m : ℕ} (hm : ↑m ≤ (WittCarryAtlas.Witt.A v).trailingDegree)
  (hl : 3 * m ≤ 4 * WittCarryAtlas.Ternary.W v)
  (hN : 4 * N < 5 * (WittCarryAtlas.Ternary.W v * WittCarryAtlas.Ternary.H (R.length + j)))
  (hg : 6 * N < (4 * WittCarryAtlas.Ternary.W v + 3 * m) * WittCarryAtlas.Ternary.H (R.length + j))
  {E : Polynomial (ZMod 3)}
  (he : WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost v (R.length + j)) E) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (v ++ R) j)
    (E +
      Polynomial.C (R.headD 0 - WittCarryAtlas.Ternary.evenSum R) *
        WittCarryAtlas.Witt.A v ^ WittCarryAtlas.Ternary.H (R.length + j))

WittCarryAtlas.Ternary.ghost_crossing_wide {R : List (ZMod 3)} {l : List (List (ZMod 3))} {N : ℕ}
  (hv : WittCarryAtlas.Ternary.validBlocks l) (hr : R ≠ [])
  (hN :
    2 * N < 3 * (WittCarryAtlas.Ternary.W (WittCarryAtlas.Ternary.baseWord l) * WittCarryAtlas.Ternary.H R.length)) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.baseWord l) R.length)
    (WittCarryAtlas.Ternary.crossing R l)

WittCarryAtlas.Ternary.returning (P : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))) : Prop

WittCarryAtlas.Ternary.returning.mul {P Q : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))}
  (hp : WittCarryAtlas.Ternary.returning P) (hq : WittCarryAtlas.Ternary.returning Q) :
  WittCarryAtlas.Ternary.returning (P * Q)

WittCarryAtlas.Ternary.returning.pow {P : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))}
  (hp : WittCarryAtlas.Ternary.returning P) (n : ℕ) : WittCarryAtlas.Ternary.returning (P ^ n)

WittCarryAtlas.Ternary.near (j : ℕ) (P Q : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))) : Prop

WittCarryAtlas.Ternary.returning.inverse {P : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))}
  (hp : WittCarryAtlas.Ternary.returning P) (h : WittCarryAtlas.Ternary.near 1 P 1) (j : ℕ) :
  ∃ Q, WittCarryAtlas.Ternary.returning Q ∧ WittCarryAtlas.Ternary.near 1 Q 1 ∧ WittCarryAtlas.Ternary.near j (P * Q) 1

WittCarryAtlas.Ternary.realizes (j : ℕ) (L : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))) : Prop

WittCarryAtlas.Ternary.returning_bracket {A B : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))} {s t : ℕ} (hs : 0 < s)
  (ht : 0 < t) (ha : WittCarryAtlas.Ternary.realizes s A) (hb : WittCarryAtlas.Ternary.realizes t B) :
  WittCarryAtlas.Ternary.realizes (s + t) (A * B - B * A)

WittCarryAtlas.Ternary.loopH : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.loopK : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.loopJ : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))

WittCarryAtlas.Ternary.returning_all (j : ℕ) (hj : 0 < j) :
  WittCarryAtlas.Ternary.realizes j WittCarryAtlas.Ternary.loopH ∧
    WittCarryAtlas.Ternary.realizes j WittCarryAtlas.Ternary.loopK ∧
      WittCarryAtlas.Ternary.realizes j WittCarryAtlas.Ternary.loopJ

WittCarryAtlas.Ternary.returning_readout {j : ℕ} {l : List (ZMod 3 × ZMod 3)}
  {L : Matrix (Fin 2) (Fin 2) (Polynomial (ZMod 3))} (hc : WittCarryAtlas.Ternary.balance 1 1 l = 0)
  (h : WittCarryAtlas.Ternary.near (j + 1) (WittCarryAtlas.Ternary.transfer 1 1 l) (1 + Polynomial.X ^ j • L)) (i : ℕ)
  (hi : i ≤ j) :
  ((WittCarryAtlas.Ternary.transferState 1 1 1 0 l).1.coeff i = if i = j then -(L 0 1).coeff 0 else 0) ∧
    (WittCarryAtlas.Ternary.transferState 1 1 0 1 l).1.coeff i = if i = j then (L 0 0).coeff 0 else 0

WittCarryAtlas.Ternary.all_survivors {j r : ℕ} (hj : 0 < j) (hr : r = 1 ∨ r = 2) :
  ∃ l,
    WittCarryAtlas.Ternary.validSteps l ∧
      WittCarryAtlas.Ternary.balance 1 1 l = 0 ∧
        WittCarryAtlas.Ternary.endDigit 1 l = 1 ∧ l ≠ [] ∧ WittCarryAtlas.Ternary.survivor 1 1 l r j 1

WittCarryAtlas.Ternary.all_ratios {j r : ℕ} (hj : 0 < j) (hr : r = 1 ∨ r = 2) :
  ∃ w,
    WittCarryAtlas.Ternary.narrow w ∧
      WittCarryAtlas.Ternary.familyRatio w r j ∧
        (WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Witt.A w).natTrailingDegree = if r = 1 then -1 else 1

WittCarryAtlas.Ternary.power_strict_gap (w : List (ZMod 3)) (k : ℕ) (hk : 1 ≤ k)
  (hd : WittCarryAtlas.Witt.d w = ↑(3 ^ k)) : ↑(7 * WittCarryAtlas.Ternary.W w) < 6 * WittCarryAtlas.Witt.d w

WittCarryAtlas.Ternary.productDelta (N k : ℕ) : ℚ

WittCarryAtlas.Ternary.productDelta_bound {B D k : ℕ} (hB : ∃ a, B = 3 ^ a) (hk : k ≤ 3 * B) (hD : 3 ∣ D) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt 3,
    WittCarryAtlas.Ternary.productDelta (D * B) k =
      ↑D ^ 2 * ((if 2 * B < k then 8 else 0) + (if B < k ∧ k < 2 * B then 3 else 9) * z)

WittCarryAtlas.Ternary.triplingDelta (j : ℕ) (b : ℤ) : Polynomial ℚ

WittCarryAtlas.Ternary.tripling_multiple {k j : ℕ} {b : ℤ} (hb : b = 1 ∨ b = -1) (hk : 0 < k) (hle : k ≤ 3 ^ j) :
  (WittCarryAtlas.Ternary.triplingDelta j b).coeff (3 * k) -
      (-↑b) ^ (k - 1) * (WittCarryAtlas.Ternary.productDelta (3 ^ j) k / ↑k) ∈
    WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.tripling_off {k j : ℕ} {b : ℤ} (hb : b = 1 ∨ b = -1) (hn : ¬3 ∣ k) (hk : k ≤ 9 * 3 ^ j) :
  (WittCarryAtlas.Ternary.triplingDelta j b).coeff k ∈ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.productDelta_power {B D k c : ℕ} (hB : ∃ a, B = 3 ^ a) (hk : 0 < k) (ht : k ≤ 3 * B) (hD : 3 ∣ D)
  (he : D ^ 2 = c * B) :
  (WittCarryAtlas.Ternary.productDelta (D * B) k / ↑k - if k = 3 * B then 8 * ↑c / 3 else 0) ∈
    WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.productDelta_middle {D k : ℕ} (hD : 3 ∣ D) (hd : ∃ t, D = 3 ^ t) (hk : 0 < k)
  (ht : k ≤ 7 * D ^ 2) :
  (WittCarryAtlas.Ternary.productDelta (D * (3 * D ^ 2)) k / ↑k - if k = 7 * D ^ 2 then 8 / 7 else 0) ∈
    WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.tripling_zero {b : ℤ} (hb : b = 1 ∨ b = -1) (m : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (9 * 9 ^ m) (WittCarryAtlas.Ternary.triplingDelta (3 * m) b)
    (Polynomial.C (-1 / 3) * Polynomial.X ^ (9 * 9 ^ m))

WittCarryAtlas.Ternary.tripling_one {b : ℤ} (hb : b = 1 ∨ b = -1) (m : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (21 * 9 ^ m) (WittCarryAtlas.Ternary.triplingDelta (3 * m + 1) b)
    (Polynomial.C (-1) * Polynomial.X ^ (21 * 9 ^ m))

WittCarryAtlas.Ternary.tripling_two {b : ℤ} (hb : b = 1 ∨ b = -1) (m : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (27 * 9 ^ m) (WittCarryAtlas.Ternary.triplingDelta (3 * m + 2) b)
    (Polynomial.C (-1) * Polynomial.X ^ (27 * 9 ^ m))

WittCarryAtlas.Ternary.triplingLimit : ℕ → ℕ

WittCarryAtlas.Ternary.tripling_limits (m : ℕ) :
  WittCarryAtlas.Ternary.triplingLimit (3 * m) = 9 * 9 ^ m ∧
    WittCarryAtlas.Ternary.triplingLimit (3 * m + 1) = 21 * 9 ^ m ∧
      WittCarryAtlas.Ternary.triplingLimit (3 * m + 2) = 27 * 9 ^ m

WittCarryAtlas.Ternary.tripling_sharp {b : ℤ} (hb : b = 1 ∨ b = -1) (j : ℕ) :
  have c := if j % 3 = 0 then -1 / 3 else -1;
  WittCarryAtlas.Witt.AgreeThrough 3 (WittCarryAtlas.Ternary.triplingLimit j) (WittCarryAtlas.Ternary.triplingDelta j b)
      (Polynomial.C c * Polynomial.X ^ WittCarryAtlas.Ternary.triplingLimit j) ∧
    (WittCarryAtlas.Ternary.triplingDelta j b).coeff (WittCarryAtlas.Ternary.triplingLimit j) ∉
      WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.tripling_spacing_bound {j : ℕ} (hj : 3 ≤ j) :
  3 * 2 ^ (j + 1) < WittCarryAtlas.Ternary.triplingLimit j

WittCarryAtlas.Ternary.tripling_parity_bound (k : ℕ) :
  9 * 3 ^ k ≤ WittCarryAtlas.Ternary.triplingLimit (2 * k) ∧
    18 * 3 ^ k ≤ WittCarryAtlas.Ternary.triplingLimit (2 * k + 1)

WittCarryAtlas.Ternary.scalar_tripling {j : ℕ} {b : ℤ} (hb : b = 1 ∨ b = -1) {N : ℕ}
  (h : N < WittCarryAtlas.Ternary.triplingLimit j) :
  WittCarryAtlas.Witt.AgreeThrough 3 N (WittCarryAtlas.Ternary.scalarD (j + 2) b)
    ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD j b))

WittCarryAtlas.Ternary.scalar_spacing {j : ℕ} {b : ℤ} (hb : b = 1 ∨ b = -1) (hj : 3 ≤ j) :
  WittCarryAtlas.Witt.AgreeThrough 3 (3 * 2 ^ (j + 1)) (WittCarryAtlas.Ternary.scalarD (j + 2) b)
    ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD j b))

WittCarryAtlas.Ternary.scalar_initial_two {b : ℤ} (hb : b = 1 ∨ b = -1) :
  WittCarryAtlas.Witt.AgreeThrough 3 12 (WittCarryAtlas.Ternary.scalarD 4 b)
    ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD 2 b))

WittCarryAtlas.Ternary.scalar_parity {b : ℤ} (hb : b = 1 ∨ b = -1) (k : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 (9 * 3 ^ k - 1) (WittCarryAtlas.Ternary.scalarD (2 * k + 2) b)
      ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD (2 * k) b)) ∧
    WittCarryAtlas.Witt.AgreeThrough 3 (18 * 3 ^ k - 1) (WittCarryAtlas.Ternary.scalarD (2 * k + 1 + 2) b)
      ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD (2 * k + 1) b))

WittCarryAtlas.Ternary.tripling_zero_digit (j : ℕ) {i : ℕ} (hi : i ≤ 3 ^ (j + 1)) :
  (WittCarryAtlas.Ternary.triplingDelta j 0).coeff i = if i = 3 ^ (j + 1) then (3 ^ j)⁻¹ else 0

WittCarryAtlas.Ternary.tripling_zero_digit_sharp (j : ℕ) :
  (WittCarryAtlas.Ternary.triplingDelta j 0).coeff (3 ^ (j + 1)) ∉ WittCarryAtlas.Witt.negligible 3

WittCarryAtlas.Ternary.ghost_one_B_of_van (w : List (ZMod 3)) {N m : ℕ}
  (hv : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) m) (hn : N < 3 * m) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 1) (WittCarryAtlas.Witt.B w)

WittCarryAtlas.Ternary.depth (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.depth_pos (w : List (ZMod 3)) : 0 < WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.depth_first (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Ternary.depth w)
    ((WittCarryAtlas.Witt.A w).coeff (WittCarryAtlas.Ternary.depth w))

WittCarryAtlas.Ternary.ghost_B_below {w : List (ZMod 3)} {N : ℕ} (h : N < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 1) (WittCarryAtlas.Witt.B w)

WittCarryAtlas.Ternary.AtWeight.via {a : ZMod 3} {n : ℕ} {f : Polynomial ℚ} {x : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Through n f x) :
  WittCarryAtlas.Ternary.AtWeight f n a ↔ WittCarryAtlas.Ternary.Van x n ∧ x.coeff n = a

WittCarryAtlas.Ternary.row_zero_iff {w : List (ZMod 3)} {a : ZMod 3} {n : ℕ} :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost w 0) n a ↔
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) n ∧ (WittCarryAtlas.Witt.A w).coeff n = a

WittCarryAtlas.Ternary.row_one_iff {w : List (ZMod 3)} {a : ZMod 3} {n : ℕ}
  (hn : n < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost w 1) n a ↔
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w) n ∧ (WittCarryAtlas.Witt.B w).coeff n = a

WittCarryAtlas.Ternary.cutoff (b : ZMod 3) (j : ℕ) : ℕ

WittCarryAtlas.Ternary.cutoff_pos (b : ZMod 3) (j : ℕ) : 0 < WittCarryAtlas.Ternary.cutoff b j

WittCarryAtlas.Ternary.scalar_cut {b : ZMod 3} {N j : ℕ} (hn : N < WittCarryAtlas.Ternary.cutoff b j) :
  WittCarryAtlas.Witt.AgreeThrough 3 N (WittCarryAtlas.Ternary.scalarD (j + 2) (WittCarryAtlas.Ternary.digitLift b))
    ((Polynomial.expand ℚ 3) (WittCarryAtlas.Ternary.scalarD j (WittCarryAtlas.Ternary.digitLift b)))

WittCarryAtlas.Ternary.expand_cube (x : Polynomial (ZMod 3)) : (Polynomial.expand (ZMod 3) 3) x = x ^ 3

WittCarryAtlas.Ternary.lift_tripling {b : ZMod 3} {N j m : ℕ} {u : Polynomial (ZMod 3)}
  (hv : WittCarryAtlas.Ternary.Van u m) (hn : N < WittCarryAtlas.Ternary.cutoff b j * m) :
  have r := WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.zeroLift u);
  WittCarryAtlas.Witt.AgreeThrough 3 N
    ((WittCarryAtlas.Ternary.scalarD (j + 2) (WittCarryAtlas.Ternary.digitLift b)).comp r)
    ((Polynomial.expand ℚ 3) ((WittCarryAtlas.Ternary.scalarD j (WittCarryAtlas.Ternary.digitLift b)).comp r))

WittCarryAtlas.Ternary.rowAgree (w : List (ZMod 3)) (j N : ℕ) : Prop

WittCarryAtlas.Ternary.rowAgree.mono {w : List (ZMod 3)} {j n m : ℕ} (h : WittCarryAtlas.Ternary.rowAgree w j n)
  (hm : m ≤ n) : WittCarryAtlas.Ternary.rowAgree w j m

WittCarryAtlas.Ternary.expand_agree {N : ℕ} {f g : Polynomial ℚ} (h : WittCarryAtlas.Witt.AgreeThrough 3 N f g) :
  WittCarryAtlas.Witt.AgreeThrough 3 N ((Polynomial.expand ℚ 3) f) ((Polynomial.expand ℚ 3) g)

WittCarryAtlas.Ternary.rowAgree.shift {w : List (ZMod 3)} {b : ZMod 3} {N j : ℕ}
  (h : WittCarryAtlas.Ternary.rowAgree w (j + 1) N)
  (hn : N < WittCarryAtlas.Ternary.cutoff b j * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.rowAgree (w ++ [b]) j N

WittCarryAtlas.Ternary.rowAgree.initial {N j : ℕ} (hu : N < WittCarryAtlas.Ternary.triplingLimit j)
  (hz : N < 3 ^ (j + 1)) : WittCarryAtlas.Ternary.rowAgree [] j N

WittCarryAtlas.Ternary.evenRows (w : List (ZMod 3)) (k : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.oddRows (w : List (ZMod 3)) (k : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.windows (w : List (ZMod 3)) (s r u : ℕ) : Prop

WittCarryAtlas.Ternary.windows.shift {w : List (ZMod 3)} {b : ZMod 3} {s t n m r u : ℕ}
  (ha : WittCarryAtlas.Ternary.windows w s r u) (hs : s ≤ 2) (ht : 1 ≤ t) (hm : m ≤ u) (hn : n ≤ 4 * r)
  (hx : m ≤ 24 * WittCarryAtlas.Ternary.depth w) (hy : n ≤ 48 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.windows (w ++ [b]) t m n

WittCarryAtlas.Ternary.windows.initial : WittCarryAtlas.Ternary.windows [] 1 12 24

WittCarryAtlas.Ternary.wideOdd (w : List (ZMod 3)) (h : ℕ) : Prop

WittCarryAtlas.Ternary.windows.to_wideOdd {w : List (ZMod 3)} {h : ℕ}
  (ha : WittCarryAtlas.Ternary.windows w 1 (12 * h) (24 * h)) (hx : 4 * h < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.wideOdd (w ++ [0]) h

WittCarryAtlas.Ternary.AtWeight.expand_three {a : ZMod 3} {n : ℕ} {f : Polynomial ℚ}
  (ha : WittCarryAtlas.Ternary.AtWeight f n a) : WittCarryAtlas.Ternary.AtWeight ((Polynomial.expand ℚ 3) f) (n * 3) a

WittCarryAtlas.Ternary.wideOdd.unit {w : List (ZMod 3)} {b a : ZMod 3} {h n : ℕ}
  (ha : WittCarryAtlas.Ternary.wideOdd w h) (hb : b ≠ 0) (hx : 4 * h < 3 * WittCarryAtlas.Ternary.depth w)
  (hn : n ≤ 4 * h) (hf : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost (w ++ [b]) 0) n a) (k : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.evenRows (w ++ [b]) k) (n * 3 ^ k) a

WittCarryAtlas.Ternary.marks (f : ℕ → Polynomial ℚ) (s h : ℕ) (a : ZMod 3) : Prop

WittCarryAtlas.Ternary.aligned (f : ℕ → Polynomial ℚ) (s h : ℕ) : Prop

WittCarryAtlas.Ternary.above (f : ℕ → Polynomial ℚ) (s t : ℕ) : Prop

WittCarryAtlas.Ternary.nextRow (f : ℕ → Polynomial ℚ) (k : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.marks.low {a : ZMod 3} {s t h : ℕ} {f : ℕ → Polynomial ℚ}
  (hf : WittCarryAtlas.Ternary.marks f s h a) (ht : t < 3 * h) : WittCarryAtlas.Ternary.above f s t

WittCarryAtlas.Ternary.aligned.low {s t h : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.aligned f s h)
  (ht : t < 3 * h) : WittCarryAtlas.Ternary.above f s t

WittCarryAtlas.Ternary.marks.cancel {s h : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.marks f s h 0) :
  WittCarryAtlas.Ternary.above f s (3 * h)

WittCarryAtlas.Ternary.marks.dichotomy {a : ZMod 3} {s h : ℕ} {f : ℕ → Polynomial ℚ}
  (hf : WittCarryAtlas.Ternary.marks f s h a) :
  WittCarryAtlas.Ternary.aligned f s h ∨ WittCarryAtlas.Ternary.above f s (3 * h)

WittCarryAtlas.Ternary.above.atMark {s t h : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.above f s t)
  (hh : 3 * h ≤ t) : WittCarryAtlas.Ternary.marks f s h 0

WittCarryAtlas.Ternary.above.cut {s t n : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.above f s t)
  (hn : n ≤ t) : WittCarryAtlas.Ternary.above f s n

WittCarryAtlas.Ternary.above.tail {t : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.above f 0 t) :
  WittCarryAtlas.Ternary.above f 1 t

WittCarryAtlas.Ternary.aligned.tail {h : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.aligned f 0 h) :
  WittCarryAtlas.Ternary.aligned f 1 h

WittCarryAtlas.Ternary.aligned.next {h : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.aligned f 1 h) :
  WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.nextRow f) 0 (3 * h)

WittCarryAtlas.Ternary.above.next {t : ℕ} {f : ℕ → Polynomial ℚ} (hf : WittCarryAtlas.Ternary.above f 1 t) :
  WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.nextRow f) 0 (3 * t)

WittCarryAtlas.Ternary.aligned.depth_eq {w : List (ZMod 3)} {h : ℕ}
  (hf : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenRows w) 0 h) : WittCarryAtlas.Ternary.depth w = h

WittCarryAtlas.Ternary.above.depth_lt {w : List (ZMod 3)} {t : ℕ}
  (hf : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows w) 0 t) : t < 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.aligned.B_first {w : List (ZMod 3)} {h : ℕ}
  (hf : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 h)
  (ht : h < 3 * WittCarryAtlas.Ternary.depth w) : ∃ a, WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w) h a

WittCarryAtlas.Ternary.above.B_zero {w : List (ZMod 3)} {i t : ℕ}
  (hf : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 t) (hi : 3 * i ≤ t)
  (ht : i < 3 * WittCarryAtlas.Ternary.depth w) : (WittCarryAtlas.Witt.B w).coeff i = 0

WittCarryAtlas.Ternary.update (u f g : ℕ → Polynomial ℚ) : Prop

WittCarryAtlas.Ternary.update.test {b a : ZMod 3} {s h : ℕ} {f g u : ℕ → Polynomial ℚ}
  (he : WittCarryAtlas.Ternary.update u f g) (hf : WittCarryAtlas.Ternary.marks f s h a)
  (hg : WittCarryAtlas.Ternary.marks g s h b) : WittCarryAtlas.Ternary.marks u s h (a - b)

WittCarryAtlas.Ternary.update.left {s h : ℕ} {f g u : ℕ → Polynomial ℚ} (he : WittCarryAtlas.Ternary.update u f g)
  (hf : WittCarryAtlas.Ternary.aligned f s h) (hg : WittCarryAtlas.Ternary.above g s (3 * h)) :
  WittCarryAtlas.Ternary.aligned u s h

WittCarryAtlas.Ternary.update.right {s h : ℕ} {f g u : ℕ → Polynomial ℚ} (he : WittCarryAtlas.Ternary.update u f g)
  (hf : WittCarryAtlas.Ternary.above f s (3 * h)) (hg : WittCarryAtlas.Ternary.aligned g s h) :
  WittCarryAtlas.Ternary.aligned u s h

WittCarryAtlas.Ternary.update.tie {s h : ℕ} {f g u : ℕ → Polynomial ℚ} (he : WittCarryAtlas.Ternary.update u f g)
  (hf : WittCarryAtlas.Ternary.aligned f s h) (hg : WittCarryAtlas.Ternary.aligned g s h) :
  WittCarryAtlas.Ternary.aligned u s h ∨ WittCarryAtlas.Ternary.above u s (3 * h)

WittCarryAtlas.Ternary.update.high {s t : ℕ} {f g u : ℕ → Polynomial ℚ} (he : WittCarryAtlas.Ternary.update u f g)
  (hf : WittCarryAtlas.Ternary.above f s t) (hg : WittCarryAtlas.Ternary.above g s t) :
  WittCarryAtlas.Ternary.above u s t

WittCarryAtlas.Ternary.update.lower {s t h n : ℕ} {f g u : ℕ → Polynomial ℚ} (he : WittCarryAtlas.Ternary.update u f g)
  (hf : WittCarryAtlas.Ternary.aligned f s h) (hg : WittCarryAtlas.Ternary.aligned g s n) (ht : t < 3 * h)
  (ht' : t < 3 * n) : WittCarryAtlas.Ternary.above u s t

WittCarryAtlas.Ternary.evenCost (w : List (ZMod 3)) (b : ZMod 3) (k : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.oddCost (w : List (ZMod 3)) (b : ZMod 3) (k : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.even_update (w : List (ZMod 3)) (b : ZMod 3) :
  WittCarryAtlas.Ternary.update (WittCarryAtlas.Ternary.evenRows (w ++ [b])) (WittCarryAtlas.Ternary.oddRows w)
    (WittCarryAtlas.Ternary.evenCost w b)

WittCarryAtlas.Ternary.odd_update (w : List (ZMod 3)) (b : ZMod 3) :
  WittCarryAtlas.Ternary.update (WittCarryAtlas.Ternary.oddRows (w ++ [b]))
    (WittCarryAtlas.Ternary.nextRow (WittCarryAtlas.Ternary.evenRows w)) (WittCarryAtlas.Ternary.oddCost w b)

WittCarryAtlas.Ternary.unit_even_cost {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.marks (WittCarryAtlas.Ternary.evenCost w b) 0 (2 * WittCarryAtlas.Ternary.depth w) b

WittCarryAtlas.Ternary.unit_odd_cost {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.marks (WittCarryAtlas.Ternary.oddCost w b) 0 (4 * WittCarryAtlas.Ternary.depth w) (-b)

WittCarryAtlas.Ternary.zero_cost_low {w : List (ZMod 3)} {i j : ℕ} (hi : i < WittCarryAtlas.Ternary.depth w * 3 ^ j) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.delta w 0 j) i 0

WittCarryAtlas.Ternary.zero_even_cost {w : List (ZMod 3)} {t : ℕ} (ht : t < 9 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenCost w 0) 1 t

WittCarryAtlas.Ternary.zero_odd_cost {w : List (ZMod 3)} {t : ℕ} (ht : t < 9 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddCost w 0) 0 t

WittCarryAtlas.Ternary.zero_depth_eq {w : List (ZMod 3)}
  (ho : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.oddRows w 0) (WittCarryAtlas.Ternary.depth w) 0) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.zero_depth_gt {w : List (ZMod 3)} {h : ℕ}
  (ho : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.oddRows w 0) h 0)
  (hh : h < WittCarryAtlas.Ternary.depth w) : h < WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.initial_even : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows []) 1 4

WittCarryAtlas.Ternary.initial_odd : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows []) 0 8

WittCarryAtlas.Ternary.initial_depth : WittCarryAtlas.Ternary.depth [] = 1

WittCarryAtlas.Ternary.stateR (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.stateC (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.stateE (w : List (ZMod 3)) (h : ℕ) : Prop

WittCarryAtlas.Ternary.stateO (w : List (ZMod 3)) (h : ℕ) : Prop

WittCarryAtlas.Ternary.carryState (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.stateC.initial : WittCarryAtlas.Ternary.stateC []

WittCarryAtlas.Ternary.stateR.low {w : List (ZMod 3)} {n : ℕ} (hn : 0 < n)
  (he : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows w) 0 (2 * n))
  (ho : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 n)
  (hw : WittCarryAtlas.Ternary.windows w 2 (6 * n) (12 * n)) : WittCarryAtlas.Ternary.stateR w

WittCarryAtlas.Ternary.stateR.mid {w : List (ZMod 3)} {n m : ℕ}
  (he : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenRows w) 0 m)
  (ho : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 n) (hl : 3 * m ≤ 2 * n) (hu : n ≤ 2 * m)
  (hw : WittCarryAtlas.Ternary.windows w 2 (9 * m) (12 * n)) : WittCarryAtlas.Ternary.stateR w

WittCarryAtlas.Ternary.stateR.high {w : List (ZMod 3)} {m : ℕ}
  (he : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenRows w) 0 m)
  (ho : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 (6 * m))
  (hw : WittCarryAtlas.Ternary.windows w 2 (9 * m) (24 * m)) : WittCarryAtlas.Ternary.stateR w

WittCarryAtlas.Ternary.even_aligned {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenCost w b) 0 (2 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.odd_aligned {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddCost w b) 0 (4 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.cost_dominates {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (he : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows w) 1 (4 * WittCarryAtlas.Ternary.depth w))
  (ho : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 (6 * WittCarryAtlas.Ternary.depth w))
  (hw :
    WittCarryAtlas.Ternary.windows (w ++ [b]) 2 (9 * (2 * WittCarryAtlas.Ternary.depth w))
      (12 * (4 * WittCarryAtlas.Ternary.depth w))) :
  WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.stateC.unit {w : List (ZMod 3)} {b : ZMod 3} (hc : WittCarryAtlas.Ternary.stateC w)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.stateR.unit {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.stateE.unit {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (he : WittCarryAtlas.Ternary.stateE w h)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.stateO.special {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h)
  (hb : b ≠ 0) (hx : 2 * WittCarryAtlas.Ternary.depth w = 3 * h) :
  WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows (w ++ [b])) 0 (6 * h) ∧
    3 * h ≤ WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
      if WittCarryAtlas.Ternary.depth (w ++ [b]) ≤ 4 * h then
        WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenRows (w ++ [b])) 0
          (WittCarryAtlas.Ternary.depth (w ++ [b]))
      else WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows (w ++ [b])) 0 (12 * h)

WittCarryAtlas.Ternary.stateO.unit {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.secondDepth (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.aligned.second_eq {w : List (ZMod 3)} {h : ℕ}
  (ho : WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 h)
  (hh : h < 3 * WittCarryAtlas.Ternary.depth w) : WittCarryAtlas.Ternary.secondDepth w = h

WittCarryAtlas.Ternary.above.second_gt {w : List (ZMod 3)}
  (ho : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 (6 * WittCarryAtlas.Ternary.depth w)) :
  2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateC.zero {w : List (ZMod 3)} (hc : WittCarryAtlas.Ternary.stateC w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.stateC (w ++ [0])

WittCarryAtlas.Ternary.stateR.zero {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  if 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w then
    WittCarryAtlas.Ternary.stateE (w ++ [0]) (WittCarryAtlas.Ternary.secondDepth w)
  else
    WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.stateC (w ++ [0])

WittCarryAtlas.Ternary.stateE.zero {w : List (ZMod 3)} {h : ℕ} (hs : WittCarryAtlas.Ternary.stateE w h) :
  if WittCarryAtlas.Ternary.depth w ≤ h then
    WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.stateC (w ++ [0])
  else WittCarryAtlas.Ternary.stateO (w ++ [0]) h

WittCarryAtlas.Ternary.stateO.zero {w : List (ZMod 3)} {h : ℕ} (hs : WittCarryAtlas.Ternary.stateO w h) :
  if WittCarryAtlas.Ternary.depth w ≤ 2 * h then
    WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.stateC (w ++ [0])
  else WittCarryAtlas.Ternary.stateE (w ++ [0]) (3 * h)

WittCarryAtlas.Ternary.carryState.unit {w : List (ZMod 3)} {b : ZMod 3} (hs : WittCarryAtlas.Ternary.carryState w)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.carryState.zero {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.carryState w) :
  WittCarryAtlas.Ternary.stateC (w ++ [0]) ∨
    (∃ h, WittCarryAtlas.Ternary.stateE (w ++ [0]) h) ∨ ∃ h, WittCarryAtlas.Ternary.stateO (w ++ [0]) h

WittCarryAtlas.Ternary.carry_cases (w : List (ZMod 3)) : WittCarryAtlas.Ternary.carryState w

WittCarryAtlas.Ternary.after_unit {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.stateR (w ++ [b])

WittCarryAtlas.Ternary.after_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.stateC (w ++ [0]) ∨
    (∃ h, WittCarryAtlas.Ternary.stateE (w ++ [0]) h) ∨ ∃ h, WittCarryAtlas.Ternary.stateO (w ++ [0]) h

WittCarryAtlas.Ternary.carry_prefix (w : List (ZMod 3)) (n : ℕ) : WittCarryAtlas.Ternary.carryState (List.take n w)

WittCarryAtlas.Ternary.stateR.invariants {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  have x := WittCarryAtlas.Ternary.depth w;
  have y := WittCarryAtlas.Ternary.secondDepth w;
  (if 3 * x ≤ 2 * y then WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.evenRows w) 0 x
    else WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows w) 0 (2 * y)) ∧
    (if y ≤ 2 * x then WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 y
      else WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 (6 * x)) ∧
      WittCarryAtlas.Ternary.windows w 2 (3 * min (3 * x) (2 * y)) (12 * min y (2 * x))

WittCarryAtlas.Ternary.stateE.zero_windows {w : List (ZMod 3)} {h : ℕ} (hs : WittCarryAtlas.Ternary.stateE w h)
  (hx : h < WittCarryAtlas.Ternary.depth w) : WittCarryAtlas.Ternary.windows (w ++ [0]) 1 (24 * h) (48 * h)

WittCarryAtlas.Ternary.tied (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.trigger (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.lowSign (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.cancelsAt (w : List (ZMod 3)) (b : ZMod 3) : Prop

WittCarryAtlas.Ternary.tied.trigger_ne {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.tied w) :
  WittCarryAtlas.Ternary.trigger w ≠ 0

WittCarryAtlas.Ternary.depth_off_tie {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (ht : ¬WittCarryAtlas.Ternary.tied w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) =
    min (WittCarryAtlas.Ternary.secondDepth w) (2 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.cancelsAt_iff {w : List (ZMod 3)} {b : ZMod 3} :
  WittCarryAtlas.Ternary.cancelsAt w b ↔ WittCarryAtlas.Ternary.tied w ∧ b = WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.depth_decline {w : List (ZMod 3)} {b : ZMod 3} (ht : WittCarryAtlas.Ternary.tied w) (hb : b ≠ 0)
  (hn : b ≠ WittCarryAtlas.Ternary.trigger w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (w ++ [b]) = -WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.depth_high {w : List (ZMod 3)} {b : ZMod 3}
  (hu : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (w ++ [b]) = -b

WittCarryAtlas.Ternary.unit_depth_ge {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0) :
  min (WittCarryAtlas.Ternary.secondDepth w) (2 * WittCarryAtlas.Ternary.depth w) ≤
    WittCarryAtlas.Ternary.depth (w ++ [b])

WittCarryAtlas.Ternary.depth_below {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateR.reset {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w) (hb : b ≠ 0)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    (WittCarryAtlas.Witt.B (w ++ [b])).coeff (3 * WittCarryAtlas.Ternary.depth w) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.below_three_halves {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) (hy : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = WittCarryAtlas.Ternary.secondDepth w ∧
    2 * WittCarryAtlas.Ternary.depth (w ++ [b]) < WittCarryAtlas.Ternary.secondDepth (w ++ [b])

WittCarryAtlas.Ternary.stateR.three_halves {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) (hy : 2 * WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.tied (w ++ [b]) ∧
      WittCarryAtlas.Ternary.trigger (w ++ [b]) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.middle {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) (hl : 3 * WittCarryAtlas.Ternary.depth w < 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w ∧
      3 * WittCarryAtlas.Ternary.depth (w ++ [b]) < 2 * WittCarryAtlas.Ternary.secondDepth (w ++ [b]) ∧
        WittCarryAtlas.Ternary.secondDepth (w ++ [b]) < 2 * WittCarryAtlas.Ternary.depth (w ++ [b])

WittCarryAtlas.Ternary.stateR.at_tie {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) (ht : WittCarryAtlas.Ternary.tied w) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    if b = WittCarryAtlas.Ternary.trigger w then
      2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
        2 * WittCarryAtlas.Ternary.secondDepth (w ++ [b]) < 3 * WittCarryAtlas.Ternary.depth (w ++ [b])
    else
      WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
        2 * WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
          WittCarryAtlas.Ternary.lowSign (w ++ [b]) = -WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.stateR.above_double {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) (hu : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    2 * WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
      WittCarryAtlas.Ternary.lowSign (w ++ [b]) = -b

WittCarryAtlas.Ternary.unitTable (w : List (ZMod 3)) (b : ZMod 3) : Prop

WittCarryAtlas.Ternary.stateR.table {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.unitTable w b

WittCarryAtlas.Ternary.run_table {a b : ZMod 3} (w : List (ZMod 3)) (ha : a ≠ 0) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.unitTable (w ++ [a]) b

WittCarryAtlas.Ternary.stateC.not_tied {w : List (ZMod 3)} (hc : WittCarryAtlas.Ternary.stateC w) :
  ¬WittCarryAtlas.Ternary.tied w

WittCarryAtlas.Ternary.stateE.tied_second {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ}
  (he : WittCarryAtlas.Ternary.stateE w h) (ht : WittCarryAtlas.Ternary.tied w) (hb : b ≠ 0) :
  h < WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * h

WittCarryAtlas.Ternary.stateO.tied_second {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ}
  (ho : WittCarryAtlas.Ternary.stateO w h) (ht : WittCarryAtlas.Ternary.tied w) (hb : b ≠ 0) :
  2 * WittCarryAtlas.Ternary.depth w = 3 * h ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 4 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.tied.unit_second {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.tied w) :
  ∃ k ≤ 4 * WittCarryAtlas.Ternary.depth w, ∀ (b : ZMod 3), b ≠ 0 → WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = k

WittCarryAtlas.Ternary.cancellation_bound {w : List (ZMod 3)} {b : ZMod 3} (hc : WittCarryAtlas.Ternary.cancelsAt w b) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b]) ≤ 4 * WittCarryAtlas.Ternary.depth w ∧
    4 * WittCarryAtlas.Ternary.depth w < 2 * WittCarryAtlas.Ternary.depth (w ++ [b])

WittCarryAtlas.Ternary.no_consecutive {w : List (ZMod 3)} {b : ZMod 3} (hc : WittCarryAtlas.Ternary.cancelsAt w b)
  (c : ZMod 3) : ¬WittCarryAtlas.Ternary.cancelsAt (w ++ [b]) c

WittCarryAtlas.Ternary.stateR.two_depth {w : List (ZMod 3)} {b c : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [b]) < 2 * WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
      WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.run_tie_reset {w : List (ZMod 3)} {a b c : ZMod 3} (ha : a ≠ 0)
  (ht : WittCarryAtlas.Ternary.tied (w ++ [a])) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [a] ++ [b]) = 3 * WittCarryAtlas.Ternary.depth (w ++ [a]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [a] ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth (w ++ [a])

WittCarryAtlas.Ternary.firstReturn (w l : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.stateR.decline_return {w : List (ZMod 3)} {b c : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) (hb : b ≠ 0) (hc : c ≠ 0) (hn : b ≠ WittCarryAtlas.Ternary.trigger w) :
  WittCarryAtlas.Ternary.firstReturn w [b, c] ∧
    WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.trigger (w ++ [b] ++ [c]) = -WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.stateR.high_return {w : List (ZMod 3)} {b c : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.firstReturn w [b, c] ∧
    WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.trigger (w ++ [b] ++ [c]) = -b

WittCarryAtlas.Ternary.stateR.cancel_pair {w : List (ZMod 3)} {b c : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : WittCarryAtlas.Ternary.cancelsAt w b) (hc : c ≠ 0) :
  ¬WittCarryAtlas.Ternary.tied (w ++ [b]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth w ∧
      2 * WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) < WittCarryAtlas.Ternary.secondDepth (w ++ [b] ++ [c])

WittCarryAtlas.Ternary.stateR.cancel_return {w : List (ZMod 3)} {b c u v : ZMod 3}
  (hr : WittCarryAtlas.Ternary.stateR w) (hx : WittCarryAtlas.Ternary.cancelsAt w b) (hc : c ≠ 0) (hu : u ≠ 0)
  (hv : v ≠ 0) :
  WittCarryAtlas.Ternary.firstReturn w [b, c, u, v] ∧
    WittCarryAtlas.Ternary.depth (w ++ [b, c, u, v]) = 9 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.trigger (w ++ [b, c, u, v]) = -u

WittCarryAtlas.Ternary.cancelCount (w : List (ZMod 3)) : List (ZMod 3) → ℕ

WittCarryAtlas.Ternary.stateR.repeat_cancel {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) (n : ℕ) :
  have l := (List.replicate n [WittCarryAtlas.Ternary.trigger w, 1, -WittCarryAtlas.Ternary.trigger w, 1]).flatten;
  l.length = 4 * n ∧
    0 ∉ l ∧
      WittCarryAtlas.Ternary.cancelCount w l = n ∧
        WittCarryAtlas.Ternary.tied (w ++ l) ∧
          WittCarryAtlas.Ternary.depth (w ++ l) = 9 ^ n * WittCarryAtlas.Ternary.depth w ∧
            WittCarryAtlas.Ternary.trigger (w ++ l) = WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.unitWords : ℕ → Finset (List (ZMod 3))

WittCarryAtlas.Ternary.mem_unitWords_succ {n : ℕ} {l : List (ZMod 3)} :
  l ∈ WittCarryAtlas.Ternary.unitWords (n + 1) ↔ ∃ p ∈ WittCarryAtlas.Ternary.unitWords n, ∃ b, b ≠ 0 ∧ l = p ++ [b]

WittCarryAtlas.Ternary.mem_unitWords {n : ℕ} {l : List (ZMod 3)} :
  l ∈ WittCarryAtlas.Ternary.unitWords n ↔ l.length = n ∧ 0 ∉ l

WittCarryAtlas.Ternary.sum_unitWords (n : ℕ) (f : List (ZMod 3) → ℕ) :
  ∑ l ∈ WittCarryAtlas.Ternary.unitWords (n + 1), f l =
    ∑ l ∈ WittCarryAtlas.Ternary.unitWords n, (f (l ++ [1]) + f (l ++ [-1]))

WittCarryAtlas.Ternary.card_unitWords (n : ℕ) : (WittCarryAtlas.Ternary.unitWords n).card = 2 ^ n

WittCarryAtlas.Ternary.stateR.pair {w : List (ZMod 3)} {b c : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    2 * WittCarryAtlas.Ternary.depth (w ++ [b] ++ [c]) ≤ WittCarryAtlas.Ternary.secondDepth (w ++ [b] ++ [c]) ∧
      (WittCarryAtlas.Ternary.tied (w ++ [b] ++ [c]) ↔ ¬WittCarryAtlas.Ternary.cancelsAt w b)

WittCarryAtlas.Ternary.stateR.even_units {w : List (ZMod 3)} {s : ℕ} {l : List (ZMod 3)}
  (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hl : l.length = 2 * s)
  (hz : 0 ∉ l) :
  WittCarryAtlas.Ternary.stateR (w ++ l) ∧
    WittCarryAtlas.Ternary.depth (w ++ l) = 3 ^ s * WittCarryAtlas.Ternary.depth w ∧
      2 * WittCarryAtlas.Ternary.depth (w ++ l) ≤ WittCarryAtlas.Ternary.secondDepth (w ++ l)

WittCarryAtlas.Ternary.stateR.not_power_after_pairs {w : List (ZMod 3)} {s : ℕ} {l : List (ZMod 3)}
  (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hl : l.length = 2 * s) (hz : 0 ∉ l)
  {p : ℕ} (hp : Nat.Prime p) (hn : p ≠ 3) (hd : p ∣ WittCarryAtlas.Ternary.depth w) (k : ℕ) :
  WittCarryAtlas.Ternary.depth (w ++ l) ≠ 3 ^ k

WittCarryAtlas.Ternary.tieBit (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.jumpBit (w : List (ZMod 3)) (b : ZMod 3) : ℕ

WittCarryAtlas.Ternary.tieCount (w : List (ZMod 3)) (s : ℕ) : ℕ

WittCarryAtlas.Ternary.lastCount (w : List (ZMod 3)) (n : ℕ) : ℕ

WittCarryAtlas.Ternary.jump_sum (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.jumpBit w 1 + WittCarryAtlas.Ternary.jumpBit w (-1) = WittCarryAtlas.Ternary.tieBit w

WittCarryAtlas.Ternary.lastCount_succ (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (n + 1) =
    ∑ l ∈ WittCarryAtlas.Ternary.unitWords n, WittCarryAtlas.Ternary.tieBit (w ++ l)

WittCarryAtlas.Ternary.lastCount_odd (w : List (ZMod 3)) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1) = WittCarryAtlas.Ternary.tieCount w s

WittCarryAtlas.Ternary.stateR.lastCount_even {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 2) = 0

WittCarryAtlas.Ternary.stateR.four_choices {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.tieBit (w ++ [1, 1]) + WittCarryAtlas.Ternary.tieBit (w ++ [1, -1]) +
        (WittCarryAtlas.Ternary.tieBit (w ++ [-1, 1]) + WittCarryAtlas.Ternary.tieBit (w ++ [-1, -1])) +
      2 * WittCarryAtlas.Ternary.tieBit w =
    4

WittCarryAtlas.Ternary.tieCount_zero (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.tieCount w 0 = WittCarryAtlas.Ternary.tieBit w

WittCarryAtlas.Ternary.stateR.tie_recurrence {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (s : ℕ) :
  WittCarryAtlas.Ternary.tieCount w (s + 1) + 2 * WittCarryAtlas.Ternary.tieCount w s = 4 ^ (s + 1)

WittCarryAtlas.Ternary.stateR.population {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (s : ℕ) :
  3 * ↑(WittCarryAtlas.Ternary.tieCount w s) = 2 * 4 ^ s + (-2) ^ s * (3 * ↑(WittCarryAtlas.Ternary.tieBit w) - 2)

WittCarryAtlas.Ternary.stateR.tie_closed {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) (s : ℕ) : 3 * ↑(WittCarryAtlas.Ternary.tieCount w s) = 2 * 4 ^ s + (-2) ^ s

WittCarryAtlas.Ternary.stateR.high_closed {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) (s : ℕ) :
  3 * ↑(WittCarryAtlas.Ternary.tieCount w s) = 2 * 4 ^ s - 2 * (-2) ^ s

WittCarryAtlas.Ternary.stateR.odd_fraction {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) (s : ℕ) :
  ↑(WittCarryAtlas.Ternary.lastCount w (2 * s + 1)) / ↑(WittCarryAtlas.Ternary.unitWords (2 * s + 1)).card =
    1 / 3 + 1 / 6 * (-1 / 2) ^ s

WittCarryAtlas.Ternary.stateR.odd_limit {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) {ε : ℚ} (hε : 0 < ε) :
  ∃ N,
    ∀ s ≥ N,
      |↑(WittCarryAtlas.Ternary.lastCount w (2 * s + 1)) / ↑(WittCarryAtlas.Ternary.unitWords (2 * s + 1)).card -
            1 / 3| <
        ε

WittCarryAtlas.Ternary.unitEnd (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.inBand (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.trapped (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.secondSign (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.unitEnd.regular {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w) :
  WittCarryAtlas.Ternary.stateR w

WittCarryAtlas.Ternary.second_first (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w) (WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.First.depth_sign {w : List (ZMod 3)} {n : ℕ} {z : ZMod 3}
  (hf : WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w) n z) :
  WittCarryAtlas.Ternary.depth w = n ∧ WittCarryAtlas.Ternary.lowSign w = z

WittCarryAtlas.Ternary.First.second_sign {w : List (ZMod 3)} {n : ℕ} {z : ZMod 3}
  (hf : WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w) n z) :
  WittCarryAtlas.Ternary.secondDepth w = n ∧ WittCarryAtlas.Ternary.secondSign w = z

WittCarryAtlas.Ternary.zero_unequal {w : List (ZMod 3)}
  (hne : WittCarryAtlas.Ternary.depth w ≠ WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) = min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.zero_rise {w : List (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0])) :
  WittCarryAtlas.Ternary.depth w = WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateR.band_step {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.inBand w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.trapped (w ++ [b]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [b]) = WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (w ++ [b]) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.secondSign (w ++ [b]) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.trapped.even_run {w : List (ZMod 3)} {n : ℕ} (ht : WittCarryAtlas.Ternary.trapped w)
  {l : List (ZMod 3)} (hl : l.length = 2 * n) (hz : 0 ∉ l) :
  WittCarryAtlas.Ternary.trapped (w ++ l) ∧
    WittCarryAtlas.Ternary.depth (w ++ l) = 3 ^ n * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ l) = 3 ^ n * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.lowSign (w ++ l) = WittCarryAtlas.Ternary.lowSign w ∧
          WittCarryAtlas.Ternary.secondSign (w ++ l) = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.trapped.odd_run {w : List (ZMod 3)} {n : ℕ} (ht : WittCarryAtlas.Ternary.trapped w)
  {l : List (ZMod 3)} (hl : l.length = 2 * n + 1) (hz : 0 ∉ l) :
  WittCarryAtlas.Ternary.trapped (w ++ l) ∧
    WittCarryAtlas.Ternary.depth (w ++ l) = 3 ^ n * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ l) = 3 ^ n * (3 * WittCarryAtlas.Ternary.depth w) ∧
        WittCarryAtlas.Ternary.lowSign (w ++ l) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.secondSign (w ++ l) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.gap (w : List (ZMod 3)) : ℕ → List (ZMod 3)

WittCarryAtlas.Ternary.gap_eq (w : List (ZMod 3)) (n : ℕ) : WittCarryAtlas.Ternary.gap w n = w ++ List.replicate n 0

WittCarryAtlas.Ternary.gapState (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.after_zero_strong (w : List (ZMod 3)) : WittCarryAtlas.Ternary.gapState (w ++ [0])

WittCarryAtlas.Ternary.gap_state (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.gapState (WittCarryAtlas.Ternary.gap w (n + 1))

WittCarryAtlas.Ternary.stateC.persist {w : List (ZMod 3)} (hc : WittCarryAtlas.Ternary.stateC w) (n : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w n) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.stateC (WittCarryAtlas.Ternary.gap w n)

WittCarryAtlas.Ternary.marks.B_sign {w : List (ZMod 3)} {a : ZMod 3} {h : ℕ}
  (hm : WittCarryAtlas.Ternary.marks (WittCarryAtlas.Ternary.oddRows w) 0 h a) (ha : a ≠ 0)
  (hl : h < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.secondDepth w = h ∧ WittCarryAtlas.Ternary.secondSign w = a

WittCarryAtlas.Ternary.above.second_strict {w : List (ZMod 3)} {h : ℕ}
  (ho : WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.oddRows w) 0 (3 * h))
  (hl : h < 3 * WittCarryAtlas.Ternary.depth w) : h < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.opens (w : List (ZMod 3)) (b : ZMod 3) : Prop

WittCarryAtlas.Ternary.opens.repeat {w : List (ZMod 3)} {b : ZMod 3} (ho : WittCarryAtlas.Ternary.opens w b) :
  WittCarryAtlas.Ternary.cancelsAt (w ++ [b]) b

WittCarryAtlas.Ternary.stateC.high {w : List (ZMod 3)} (hc : WittCarryAtlas.Ternary.stateC w) :
  2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateC.opening {w : List (ZMod 3)} {b : ZMod 3} (hc : WittCarryAtlas.Ternary.stateC w)
  (hb : b ≠ 0) : WittCarryAtlas.Ternary.opens w b

WittCarryAtlas.Ternary.stateO.second {w : List (ZMod 3)} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h) :
  WittCarryAtlas.Ternary.secondDepth w = 3 * h

WittCarryAtlas.Ternary.stateO.opening {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h)
  (hb : b ≠ 0) (hl : 2 * WittCarryAtlas.Ternary.depth w < 3 * h) : WittCarryAtlas.Ternary.opens w b

WittCarryAtlas.Ternary.stateO.boundary {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h)
  (hb : b ≠ 0) (he : 2 * WittCarryAtlas.Ternary.depth w = 3 * h) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 4 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (w ++ [b]) = b ∧
      (b ≠ WittCarryAtlas.Ternary.trigger w → WittCarryAtlas.Ternary.opens w b)

WittCarryAtlas.Ternary.stateO.strict {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (ho : WittCarryAtlas.Ternary.stateO w h)
  (hb : b ≠ 0) (hh : 3 * h < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = 3 * h ∧ 6 * h < WittCarryAtlas.Ternary.secondDepth (w ++ [b])

WittCarryAtlas.Ternary.stateE.small {w : List (ZMod 3)} {h : ℕ} (he : WittCarryAtlas.Ternary.stateE w h)
  (hx : WittCarryAtlas.Ternary.depth w ≤ h) : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateE.large {w : List (ZMod 3)} {h : ℕ} (he : WittCarryAtlas.Ternary.stateE w h)
  (hx : h < WittCarryAtlas.Ternary.depth w) : 2 * h < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateE.opening {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (he : WittCarryAtlas.Ternary.stateE w h)
  (hb : b ≠ 0) (hl : 4 * WittCarryAtlas.Ternary.depth w < 3 * h) : WittCarryAtlas.Ternary.opens w b

WittCarryAtlas.Ternary.stateE.left {w : List (ZMod 3)} {b : ZMod 3} {h : ℕ} (he : WittCarryAtlas.Ternary.stateE w h)
  (hb : b ≠ 0) (hl : 3 * h < 4 * WittCarryAtlas.Ternary.depth w) :
  2 * h < 3 * WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
    h < WittCarryAtlas.Ternary.depth (w ++ [b]) ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * h ∧
        (WittCarryAtlas.Ternary.depth w ≤ h →
            WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w) ∧
          (h < WittCarryAtlas.Ternary.depth w → 2 * h < WittCarryAtlas.Ternary.depth (w ++ [b]))

WittCarryAtlas.Ternary.stateE.boundary {w : List (ZMod 3)} {a b : ZMod 3} {h : ℕ}
  (he : WittCarryAtlas.Ternary.stateE w h) (hb : b ≠ 0) (hx : 3 * h = 4 * WittCarryAtlas.Ternary.depth w)
  (hm : WittCarryAtlas.Ternary.marks (WittCarryAtlas.Ternary.evenRows w) 1 h a) (ha : a ≠ 0) :
  WittCarryAtlas.Ternary.depth (w ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    (WittCarryAtlas.Witt.B (w ++ [b])).coeff (4 * WittCarryAtlas.Ternary.depth w) = a + b ∧
      if b = a then WittCarryAtlas.Ternary.tied (w ++ [b]) ∧ WittCarryAtlas.Ternary.trigger (w ++ [b]) = -b
      else 2 * WittCarryAtlas.Ternary.depth (w ++ [b]) < WittCarryAtlas.Ternary.secondDepth (w ++ [b])

WittCarryAtlas.Ternary.stateR.low_zero {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.stateE (w ++ [0]) (WittCarryAtlas.Ternary.secondDepth w) ∧
    WittCarryAtlas.Ternary.marks (WittCarryAtlas.Ternary.evenRows (w ++ [0])) 1 (WittCarryAtlas.Ternary.secondDepth w)
      (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.stateR.four_thirds {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : 3 * WittCarryAtlas.Ternary.secondDepth w = 4 * WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    if b = WittCarryAtlas.Ternary.secondSign w then
      WittCarryAtlas.Ternary.tied (w ++ [0] ++ [b]) ∧ WittCarryAtlas.Ternary.trigger (w ++ [0] ++ [b]) = -b
    else 2 * WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b]) < WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b])

WittCarryAtlas.Ternary.stateR.enter {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : 3 * WittCarryAtlas.Ternary.secondDepth w < 4 * WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.trapped (w ++ [0] ++ [b]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b]) = 3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateR.first_zero {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.depth w ∧
      (WittCarryAtlas.Ternary.stateC (w ++ [0]) ∨
        WittCarryAtlas.Ternary.stateE (w ++ [0]) (WittCarryAtlas.Ternary.secondDepth w) ∧
          WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.secondDepth w) ∨
    WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
      WittCarryAtlas.Ternary.depth w = WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.stateE (w ++ [0]) (WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.stateR.short_open {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 4 * WittCarryAtlas.Ternary.depth w < 3 * WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.opens (w ++ [0]) b

WittCarryAtlas.Ternary.stateR.short_equal {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : WittCarryAtlas.Ternary.secondDepth w ≤ WittCarryAtlas.Ternary.depth w)
  (hx : WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b]) = 2 * WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b]) = 3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.stateR.rise_open {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0])) (hb : b ≠ 0) :
  2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b]) ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.twoZeros (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.repeatDepth (w : List (ZMod 3)) (b : ZMod 3) : ℕ

WittCarryAtlas.Ternary.repeatMin (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.exceptionalStep (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.stateR.two_zero_split {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
        WittCarryAtlas.Ternary.stateC (WittCarryAtlas.Ternary.twoZeros w) ∨
    WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
      WittCarryAtlas.Ternary.stateO (WittCarryAtlas.Ternary.twoZeros w) (WittCarryAtlas.Ternary.depth w) ∧
        (WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ 2 * WittCarryAtlas.Ternary.depth w →
            WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) =
              WittCarryAtlas.Ternary.depth (w ++ [0])) ∧
          (2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0]) →
            2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w))

WittCarryAtlas.Ternary.stateR.two_ordinary {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hl : 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
    2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) <
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) ∧
      ∀ (b : ZMod 3),
        b ≠ 0 →
          WittCarryAtlas.Ternary.opens (WittCarryAtlas.Ternary.twoZeros w) b ∧
            4 * WittCarryAtlas.Ternary.depth (w ++ [0]) < WittCarryAtlas.Ternary.repeatDepth w b

WittCarryAtlas.Ternary.stateR.two_boundary {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
    WittCarryAtlas.Ternary.tied (WittCarryAtlas.Ternary.twoZeros w) ∧
      ∀ (b : ZMod 3),
        b ≠ 0 →
          if b = WittCarryAtlas.Ternary.trigger (WittCarryAtlas.Ternary.twoZeros w) then
            WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w ++ [b]) <
                2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w ++ [b]) ∧
              WittCarryAtlas.Ternary.repeatDepth w b = 4 * WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
                ¬WittCarryAtlas.Ternary.cancelsAt (WittCarryAtlas.Ternary.twoZeros w ++ [b]) b
          else
            WittCarryAtlas.Ternary.opens (WittCarryAtlas.Ternary.twoZeros w) b ∧
              4 * WittCarryAtlas.Ternary.depth (w ++ [0]) < WittCarryAtlas.Ternary.repeatDepth w b

WittCarryAtlas.Ternary.stateR.two_strict {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 3 * WittCarryAtlas.Ternary.depth w < 2 * WittCarryAtlas.Ternary.depth (w ++ [0])) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) <
      2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) ∧
    ∀ (b : ZMod 3),
      b ≠ 0 →
        2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w ++ [b]) <
            WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w ++ [b]) ∧
          WittCarryAtlas.Ternary.repeatDepth w b = 6 * WittCarryAtlas.Ternary.depth w ∧
            WittCarryAtlas.Ternary.repeatDepth w b < 4 * WittCarryAtlas.Ternary.depth (w ++ [0]) ∧
              ¬WittCarryAtlas.Ternary.cancelsAt (WittCarryAtlas.Ternary.twoZeros w ++ [b]) b

WittCarryAtlas.Ternary.stateR.boundary_min {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.repeatMin w = 4 * WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.stateR.two_tests {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  have t := WittCarryAtlas.Ternary.depth (w ++ [0]);
  have x := WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w);
  have y := WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w);
  (2 * t < 3 * WittCarryAtlas.Ternary.depth w ↔ 2 * x < y) ∧
    (2 * t = 3 * WittCarryAtlas.Ternary.depth w ↔ y = 2 * x) ∧
      (3 * WittCarryAtlas.Ternary.depth w < 2 * t ↔ y < 2 * x) ∧
        (2 * t < 3 * WittCarryAtlas.Ternary.depth w ↔ 4 * t < WittCarryAtlas.Ternary.repeatMin w) ∧
          (2 * t = 3 * WittCarryAtlas.Ternary.depth w ↔ WittCarryAtlas.Ternary.repeatMin w = 4 * t) ∧
            (3 * WittCarryAtlas.Ternary.depth w < 2 * t ↔ WittCarryAtlas.Ternary.repeatMin w < 4 * t)

WittCarryAtlas.Ternary.exceptional_iff {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w) :
  (WittCarryAtlas.Ternary.exceptionalStep w ↔
      3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.depth (w ++ [0])) ∧
    (WittCarryAtlas.Ternary.exceptionalStep w ↔
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) ≤
          2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w)) ∧
      (WittCarryAtlas.Ternary.exceptionalStep w ↔
          WittCarryAtlas.Ternary.repeatMin w ≤ 4 * WittCarryAtlas.Ternary.depth (w ++ [0])) ∧
        (WittCarryAtlas.Ternary.exceptionalStep w ↔
          ∃ b, b ≠ 0 ∧ ¬WittCarryAtlas.Ternary.cancelsAt (WittCarryAtlas.Ternary.twoZeros w ++ [b]) b)

WittCarryAtlas.Ternary.no_exception_iff :
  (∀ (w : List (ZMod 3)), ¬WittCarryAtlas.Ternary.exceptionalStep w) ↔
    ∀ (w : List (ZMod 3)),
      WittCarryAtlas.Ternary.unitEnd w →
        ∀ (b : ZMod 3), b ≠ 0 → WittCarryAtlas.Ternary.cancelsAt (WittCarryAtlas.Ternary.twoZeros w ++ [b]) b

WittCarryAtlas.Ternary.ghost_two_C_of_van (w : List (ZMod 3)) {N m n : ℕ}
  (ha : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) n)
  (hb : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w) m) (hn : N < 9 * n) (hm : N < 3 * m) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 2) (WittCarryAtlas.Ternary.auxC w)

WittCarryAtlas.Ternary.trapRows (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.gapState.trap_rows {w : List (ZMod 3)} {b : ZMod 3} (hg : WittCarryAtlas.Ternary.gapState w)
  (hb : b ≠ 0) (ht : WittCarryAtlas.Ternary.inBand (w ++ [b])) : WittCarryAtlas.Ternary.trapRows (w ++ [b])

WittCarryAtlas.Ternary.trapped.rows {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.trapRows w

WittCarryAtlas.Ternary.rowAgree.aux_cube {w : List (ZMod 3)} {n : ℕ} (hr : WittCarryAtlas.Ternary.rowAgree w 0 n)
  (ha : n < 9 * WittCarryAtlas.Ternary.depth w) (hb : n < 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 3) (n + 1)

WittCarryAtlas.Ternary.trapped.first_gap {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.stateC (w ++ [0])

WittCarryAtlas.Ternary.trapped.gap_K {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.K (w ++ [0]))
    (3 * WittCarryAtlas.Ternary.secondDepth w - 2 * WittCarryAtlas.Ternary.depth w + 1)

WittCarryAtlas.Ternary.trapped.one_zero_B {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.trapped.aux_first {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.auxC (w ++ [0])) (3 * WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.stateC.next_bounds {w : List (ZMod 3)} (hc : WittCarryAtlas.Ternary.stateC w) :
  4 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth (w ++ [0]) ∧
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (w ++ [0])) (8 * WittCarryAtlas.Ternary.depth w + 1)

WittCarryAtlas.Ternary.trapped.positive_gap {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) (n : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (n + 1)) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w (n + 1)) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.stateC (WittCarryAtlas.Ternary.gap w (n + 1))

WittCarryAtlas.Ternary.trapped.long_bounds {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.trapped w) (n : ℕ) :
  4 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (n + 2)) ∧
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ternary.gap w (n + 2)))
      (8 * WittCarryAtlas.Ternary.depth w + 1)

WittCarryAtlas.Ternary.repeat_window {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (hh : 3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (w ++ [b, b]) -
      (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Ternary.K w))
    (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.trapped.short_repeat {w : List (ZMod 3)} {b : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A (w ++ [0] ++ [b, b])) (3 * WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.trapped.long_repeat {w : List (ZMod 3)} {b : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (n : ℕ) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.gap w (n + 2) ++ [b, b]))
    (5 * WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.trapped.open_gap {w : List (ZMod 3)} {b : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w) (n : ℕ)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b]) = 2 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b]) =
        4 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.trigger (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b]) = b

WittCarryAtlas.Ternary.trapped.gap_pair {w : List (ZMod 3)} {b c : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (n : ℕ) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b, c]) =
      6 * WittCarryAtlas.Ternary.depth w ∧
    (c ≠ b →
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b, c]) =
          4 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w (n + 1) ++ [b, c]) = -b)

WittCarryAtlas.Ternary.trapped.crossing {w : List (ZMod 3)} {b c : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (he : 3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w) (n : ℕ) (hb : b ≠ 0)
  (hc : c ≠ 0) :
  have f :=
    WittCarryAtlas.Witt.A (w ++ [0] ++ [b, b]) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.gap w (n + 2) ++ [c, c]);
  WittCarryAtlas.Ternary.Van f (5 * WittCarryAtlas.Ternary.depth w) ∧
    f.coeff (5 * WittCarryAtlas.Ternary.depth w) =
        WittCarryAtlas.Ternary.secondSign w - WittCarryAtlas.Ternary.lowSign w ∧
      (WittCarryAtlas.Ternary.Van f (5 * WittCarryAtlas.Ternary.depth w + 1) ↔
          WittCarryAtlas.Ternary.secondSign w = WittCarryAtlas.Ternary.lowSign w) ∧
        (WittCarryAtlas.HasOrder f (5 * WittCarryAtlas.Ternary.depth w) ↔
          WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.returnWord (w : List (ZMod 3)) (g : ℕ) (b c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.trapped.short_return {w : List (ZMod 3)} {b c : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.trapped (WittCarryAtlas.Ternary.returnWord w 1 b c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.returnWord w 1 b c) =
        6 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.returnWord w 1 b c) =
        18 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.trapped.long_return {w : List (ZMod 3)} {b c : ZMod 3} (ht : WittCarryAtlas.Ternary.trapped w)
  (n : ℕ) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.trapped (WittCarryAtlas.Ternary.returnWord w (n + 2) b c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.returnWord w (n + 2) b c) =
        10 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.returnWord w (n + 2) b c) =
        18 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.trapped.double_return {w : List (ZMod 3)} {b c u v : ZMod 3}
  (ht : WittCarryAtlas.Ternary.trapped w) (hb : b ≠ 0) (hc : c ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0) :
  have z := WittCarryAtlas.Ternary.returnWord (WittCarryAtlas.Ternary.returnWord w 1 b c) 1 u v;
  WittCarryAtlas.Ternary.trapped z ∧
    WittCarryAtlas.Ternary.depth z = 108 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth z = 108 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.suffixSum (w : List (ZMod 3)) (n : ℕ) (f : List (ZMod 3) → ℕ) : ℕ

WittCarryAtlas.Ternary.suffixSum_head (w : List (ZMod 3)) (n : ℕ) (f : List (ZMod 3) → ℕ) :
  WittCarryAtlas.Ternary.suffixSum w (n + 1) f =
    WittCarryAtlas.Ternary.suffixSum (w ++ [1]) n f + WittCarryAtlas.Ternary.suffixSum (w ++ [-1]) n f

WittCarryAtlas.Ternary.last_head (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (n + 2) =
    WittCarryAtlas.Ternary.lastCount (w ++ [1]) (n + 1) + WittCarryAtlas.Ternary.lastCount (w ++ [-1]) (n + 1)

WittCarryAtlas.Ternary.last_one (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.lastCount w 1 = WittCarryAtlas.Ternary.tieBit w

WittCarryAtlas.Ternary.stateR.odd_below {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1) = 0

WittCarryAtlas.Ternary.tieSeq (s : ℕ) : ℕ

WittCarryAtlas.Ternary.highSeq (s : ℕ) : ℕ

WittCarryAtlas.Ternary.tieSeq_eq (s : ℕ) : 3 * ↑(WittCarryAtlas.Ternary.tieSeq s) = 2 * 4 ^ s + (-2) ^ s

WittCarryAtlas.Ternary.highSeq_eq (s : ℕ) : 3 * ↑(WittCarryAtlas.Ternary.highSeq s) = 2 * 4 ^ s - 2 * (-2) ^ s

WittCarryAtlas.Ternary.highBit (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.stateR.odd_split {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1) =
    WittCarryAtlas.Ternary.tieBit w * WittCarryAtlas.Ternary.tieSeq s +
      WittCarryAtlas.Ternary.highBit w * WittCarryAtlas.Ternary.highSeq s

WittCarryAtlas.Ternary.last_mix (w : List (ZMod 3)) (s a : ℕ) (ha : 0 < a) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1 + a) =
    WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.tieBit * WittCarryAtlas.Ternary.tieSeq s +
      WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.highBit * WittCarryAtlas.Ternary.highSeq s

WittCarryAtlas.Ternary.seq_initial :
  WittCarryAtlas.Ternary.tieSeq 0 = 1 ∧
    WittCarryAtlas.Ternary.tieSeq 1 = 2 ∧
      WittCarryAtlas.Ternary.tieSeq 2 = 12 ∧
        WittCarryAtlas.Ternary.highSeq 0 = 0 ∧
          WittCarryAtlas.Ternary.highSeq 1 = 4 ∧ WittCarryAtlas.Ternary.highSeq 2 = 8

WittCarryAtlas.Ternary.last_initial (w : List (ZMod 3)) (a : ℕ) (ha : 0 < a) :
  WittCarryAtlas.Ternary.lastCount w (a + 1) = WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.tieBit ∧
    WittCarryAtlas.Ternary.lastCount w (a + 3) =
        2 * WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.tieBit +
          4 * WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.highBit ∧
      WittCarryAtlas.Ternary.lastCount w (a + 5) =
        12 * WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.tieBit +
          8 * WittCarryAtlas.Ternary.suffixSum w a WittCarryAtlas.Ternary.highBit

WittCarryAtlas.Ternary.last_recurrence (w : List (ZMod 3)) (n : ℕ) (hn : 2 ≤ n) :
  WittCarryAtlas.Ternary.lastCount w (n + 4) =
    2 * WittCarryAtlas.Ternary.lastCount w (n + 2) + 8 * WittCarryAtlas.Ternary.lastCount w n

WittCarryAtlas.Ternary.stateR.odd_tie {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (ht : WittCarryAtlas.Ternary.tied w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1) = WittCarryAtlas.Ternary.tieSeq s

WittCarryAtlas.Ternary.stateR.odd_high {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 1) = WittCarryAtlas.Ternary.highSeq s

WittCarryAtlas.Ternary.stateR.even_split {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount w (2 * s + 2) =
    if 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w then
      2 * WittCarryAtlas.Ternary.highSeq s
    else
      if 2 * WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth w then
        2 * WittCarryAtlas.Ternary.tieSeq s
      else 0

WittCarryAtlas.Ternary.firstDefect (w : List (ZMod 3)) : ℤ

WittCarryAtlas.Ternary.stateR.no_rise_counts {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.lastCount (w ++ [0]) 1 = 0 ∧
    WittCarryAtlas.Ternary.lastCount (w ++ [0]) 5 = 2 * WittCarryAtlas.Ternary.lastCount (w ++ [0]) 3

WittCarryAtlas.Ternary.stateR.rise_counts {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0])) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount (w ++ [0]) (2 * s + 3) = 4 * WittCarryAtlas.Ternary.highSeq s

WittCarryAtlas.Ternary.stateR.first_defect {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  WittCarryAtlas.Ternary.firstDefect (w ++ [0]) =
    if WittCarryAtlas.Ternary.depth (w ++ [0]) ≤ WittCarryAtlas.Ternary.depth w then 0
    else 16 - 8 * ↑(WittCarryAtlas.Ternary.lastCount (w ++ [0]) 1)

WittCarryAtlas.Ternary.stateR.defect_positive {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  0 < WittCarryAtlas.Ternary.firstDefect (w ++ [0]) ↔
    WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.lowBit (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.first_defect_all (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.firstDefect w =
    8 * (↑(WittCarryAtlas.Ternary.suffixSum w 1 WittCarryAtlas.Ternary.lowBit) - ↑(WittCarryAtlas.Ternary.tieBit w))

WittCarryAtlas.Ternary.defect_10110 :
  have z := [1, 0, 1, 1, 0];
  WittCarryAtlas.Ternary.lastCount z 1 = 0 ∧
    WittCarryAtlas.Ternary.lastCount z 3 = 0 ∧
      WittCarryAtlas.Ternary.lastCount z 5 = 16 ∧ WittCarryAtlas.Ternary.firstDefect z = 16

WittCarryAtlas.Ternary.stateR.two_population {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) (s : ℕ) :
  WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) (2 * s + 2) =
    if 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) < 3 * WittCarryAtlas.Ternary.depth w then
      2 * WittCarryAtlas.Ternary.tieSeq s
    else
      if 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w then
        WittCarryAtlas.Ternary.tieSeq s
      else 2 * WittCarryAtlas.Ternary.highSeq s

WittCarryAtlas.Ternary.stateR.two_probes {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) :
  (WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) 2,
      WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) 4) =
    if 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) < 3 * WittCarryAtlas.Ternary.depth w then (2, 4)
    else if 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w then (1, 2) else (0, 8)

WittCarryAtlas.Ternary.exceptional_count {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w) :
  WittCarryAtlas.Ternary.exceptionalStep w ↔ WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) 2 < 2

WittCarryAtlas.Ternary.probe_totals (S : Finset (List (ZMod 3))) (hs : ∀ w ∈ S, WittCarryAtlas.Ternary.unitEnd w) :
  have A := ∑ w ∈ S, WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) 2;
  have B := ∑ w ∈ S, WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) 4;
  have P := {w ∈ S | 3 * WittCarryAtlas.Ternary.depth w < 2 * WittCarryAtlas.Ternary.depth (w ++ [0])}.card;
  have Q := {w ∈ S | 2 * WittCarryAtlas.Ternary.depth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w}.card;
  B = 2 * A + 8 * P ∧ 2 * S.card = A + 2 * P + Q

WittCarryAtlas.Ternary.gapRate (w : List (ZMod 3)) : ℚ

WittCarryAtlas.Ternary.gapError (w : List (ZMod 3)) : ℚ

WittCarryAtlas.Ternary.stateR.two_fraction {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) (s : ℕ) :
  ↑(WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) (2 * s + 2)) /
      ↑(WittCarryAtlas.Ternary.unitWords (2 * s + 2)).card =
    WittCarryAtlas.Ternary.gapRate w + WittCarryAtlas.Ternary.gapError w * (-1 / 2) ^ s

WittCarryAtlas.Ternary.stateR.two_limit {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w) {ε : ℚ}
  (hε : 0 < ε) :
  ∃ N,
    ∀ s ≥ N,
      |↑(WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros w) (2 * s + 2)) /
              ↑(WittCarryAtlas.Ternary.unitWords (2 * s + 2)).card -
            WittCarryAtlas.Ternary.gapRate w| <
        ε

WittCarryAtlas.Ternary.Safe (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.safe_nil : WittCarryAtlas.Ternary.Safe []

WittCarryAtlas.Ternary.Safe.prefix {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Safe (w ++ l)) :
  WittCarryAtlas.Ternary.Safe w

WittCarryAtlas.Ternary.safe_snoc {w : List (ZMod 3)} {b : ZMod 3} :
  WittCarryAtlas.Ternary.Safe (w ++ [b]) ↔
    WittCarryAtlas.Ternary.Safe w ∧ (b = 0 → ¬WittCarryAtlas.Ternary.exceptionalStep w)

WittCarryAtlas.Ternary.Safe.unit {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Safe w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Safe (w ++ [b])

WittCarryAtlas.Ternary.safe_zero {w : List (ZMod 3)} :
  WittCarryAtlas.Ternary.Safe (w ++ [0]) ↔ WittCarryAtlas.Ternary.Safe w ∧ ¬WittCarryAtlas.Ternary.exceptionalStep w

WittCarryAtlas.Ternary.no_unit_zero (w : List (ZMod 3)) : ¬WittCarryAtlas.Ternary.unitEnd (w ++ [0])

WittCarryAtlas.Ternary.P (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.Q (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.unit_scales {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.P (w ++ [b]) =
      min (3 * WittCarryAtlas.Ternary.depth (w ++ [b])) (2 * WittCarryAtlas.Ternary.secondDepth (w ++ [b])) ∧
    WittCarryAtlas.Ternary.Q (w ++ [b]) =
      min (2 * WittCarryAtlas.Ternary.depth (w ++ [b])) (WittCarryAtlas.Ternary.secondDepth (w ++ [b]))

WittCarryAtlas.Ternary.unitEnd.scales {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w) :
  WittCarryAtlas.Ternary.P w = min (3 * WittCarryAtlas.Ternary.depth w) (2 * WittCarryAtlas.Ternary.secondDepth w) ∧
    WittCarryAtlas.Ternary.Q w = min (2 * WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.zero_scales (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.P (w ++ [0]) =
      min (4 * WittCarryAtlas.Ternary.depth (w ++ [0])) (3 * WittCarryAtlas.Ternary.secondDepth w) ∧
    WittCarryAtlas.Ternary.Q (w ++ [0]) =
      2 * min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.zeroClass (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.zeroClass.start : WittCarryAtlas.Ternary.zeroClass []

WittCarryAtlas.Ternary.zeroClass.advance {w : List (ZMod 3)} (hz : WittCarryAtlas.Ternary.zeroClass w) :
  WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.P (w ++ [0]) = 4 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.Q (w ++ [0]) = 2 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.zeroClass (w ++ [0])

WittCarryAtlas.Ternary.unitEnd.zero_class {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hn : ¬WittCarryAtlas.Ternary.exceptionalStep w) : WittCarryAtlas.Ternary.zeroClass (w ++ [0])

WittCarryAtlas.Ternary.Safe.cases {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.unitEnd w ∨ WittCarryAtlas.Ternary.zeroClass w

WittCarryAtlas.Ternary.Safe.zero_class {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hn : ¬WittCarryAtlas.Ternary.unitEnd w) : WittCarryAtlas.Ternary.zeroClass w

WittCarryAtlas.Ternary.Safe.scale_bounds {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.P w ≤ 4 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.Q w ≤ 2 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Safe.scale_unit {w : List (ZMod 3)} {b : ZMod 3} (hs : WittCarryAtlas.Ternary.Safe w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.P (w ++ [b]) = 3 * WittCarryAtlas.Ternary.Q w ∧
    WittCarryAtlas.Ternary.Q (w ++ [b]) = WittCarryAtlas.Ternary.P w

WittCarryAtlas.Ternary.Safe.scale_zero {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.P (w ++ [0]) ≤ 3 * WittCarryAtlas.Ternary.Q w ∧
    WittCarryAtlas.Ternary.Q (w ++ [0]) ≤ WittCarryAtlas.Ternary.P w ∧
      WittCarryAtlas.Ternary.P (w ++ [0]) ≤ 4 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.Q (w ++ [0]) ≤ 2 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Safe.scale_even {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  2 ∣ WittCarryAtlas.Ternary.P w ∧ 2 ∣ WittCarryAtlas.Ternary.Q w

WittCarryAtlas.Ternary.Safe.row_five {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.rowAgree w 5 (48 * WittCarryAtlas.Ternary.Q w)

WittCarryAtlas.Ternary.fiveRows (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.Safe.five_rows {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.fiveRows w

WittCarryAtlas.Ternary.Safe.edge_rows {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) (b : ZMod 3) :
  WittCarryAtlas.Ternary.fiveRows (w ++ [b])

WittCarryAtlas.Ternary.zero_min (w : List (ZMod 3)) :
  min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w) ≤ WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.Safe.first_row_zero {w : List (ZMod 3)} {n : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hn : n < 3 * min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w)) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost (w ++ [0]) 1) n 0

WittCarryAtlas.Ternary.Safe.second_zero_min {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) :
  3 * min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w) ≤
    WittCarryAtlas.Ternary.secondDepth (w ++ [0])

WittCarryAtlas.Ternary.Safe.equal_zero {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) (he : WittCarryAtlas.Ternary.depth w = WittCarryAtlas.Ternary.secondDepth w) :
  3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth (w ++ [0])

WittCarryAtlas.Ternary.Safe.high {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hn : ¬WittCarryAtlas.Ternary.unitEnd w) : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Safe.high_zero {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) :
  2 * WittCarryAtlas.Ternary.depth (w ++ [0]) < WittCarryAtlas.Ternary.secondDepth (w ++ [0])

WittCarryAtlas.Ternary.Safe.low_end {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w ≤ 2 * WittCarryAtlas.Ternary.depth w) : WittCarryAtlas.Ternary.unitEnd w

WittCarryAtlas.Ternary.Safe.even_depth {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hh : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  2 ∣ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Safe.low_Q {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Q w = WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Safe.low_zero_unit {w : List (ZMod 3)} {b : ZMod 3}
  (hs : WittCarryAtlas.Ternary.Safe (w ++ [0] ++ [b])) (hb : b ≠ 0)
  (hl : WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b]) < 2 * WittCarryAtlas.Ternary.depth (w ++ [0] ++ [b])) :
  WittCarryAtlas.Ternary.unitEnd w ∧
    WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ [0] ++ [b]) = 3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Safe.two_source {w : List (ZMod 3)} {a b : ZMod 3}
  (hs : WittCarryAtlas.Ternary.Safe (w ++ [a] ++ [b]))
  (hl : WittCarryAtlas.Ternary.secondDepth (w ++ [a] ++ [b]) < 2 * WittCarryAtlas.Ternary.depth (w ++ [a] ++ [b])) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [a] ++ [b]) = 3 * WittCarryAtlas.Ternary.Q w

WittCarryAtlas.Ternary.Safe.low_source {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  ∃ p a b,
    w = p ++ [a] ++ [b] ∧
      WittCarryAtlas.Ternary.Safe p ∧ b ≠ 0 ∧ WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.Q p

WittCarryAtlas.Ternary.Safe.six {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.safe_of_no_exception (hn : ∀ (v : List (ZMod 3)), ¬WittCarryAtlas.Ternary.exceptionalStep v)
  (w : List (ZMod 3)) : WittCarryAtlas.Ternary.Safe w

WittCarryAtlas.Ternary.six_of_no_exception {w : List (ZMod 3)}
  (hn : ∀ (v : List (ZMod 3)), ¬WittCarryAtlas.Ternary.exceptionalStep v)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.no_exception_count_iff :
  (∀ (v : List (ZMod 3)), ¬WittCarryAtlas.Ternary.exceptionalStep v) ↔
    ∀ (v : List (ZMod 3)),
      WittCarryAtlas.Ternary.unitEnd v → WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros v) 2 = 2

WittCarryAtlas.Ternary.six_of_repeats {w : List (ZMod 3)}
  (hr :
    ∀ (v : List (ZMod 3)),
      WittCarryAtlas.Ternary.unitEnd v →
        ∀ (b : ZMod 3), b ≠ 0 → WittCarryAtlas.Ternary.cancelsAt (WittCarryAtlas.Ternary.twoZeros v ++ [b]) b)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.six_of_counts {w : List (ZMod 3)}
  (hc :
    ∀ (v : List (ZMod 3)),
      WittCarryAtlas.Ternary.unitEnd v → WittCarryAtlas.Ternary.lastCount (WittCarryAtlas.Ternary.twoZeros v) 2 = 2)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.firstExceptional (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.firstExceptional.fails {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  ¬WittCarryAtlas.Ternary.Safe (w ++ [0])

WittCarryAtlas.Ternary.safe_or_first (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.Safe w ∨ ∃ p l, WittCarryAtlas.Ternary.firstExceptional p ∧ w = p ++ [0] ++ l

WittCarryAtlas.Ternary.Safe.strict_scale {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  min (2 * WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w) < WittCarryAtlas.Ternary.P w

WittCarryAtlas.Ternary.Safe.descent {w : List (ZMod 3)} {b : ZMod 3} (hs : WittCarryAtlas.Ternary.Safe (w ++ [b]))
  (hb : b ≠ 0) (hl : WittCarryAtlas.Ternary.secondDepth (w ++ [b]) ≤ WittCarryAtlas.Ternary.depth (w ++ [b])) :
  WittCarryAtlas.Ternary.unitEnd w ∧
    WittCarryAtlas.Ternary.tied w ∧
      WittCarryAtlas.Ternary.cancelsAt w b ∧
        2 ∣ WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Safe.equal_parent {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (he : WittCarryAtlas.Ternary.depth w = WittCarryAtlas.Ternary.secondDepth w) :
  ∃ p b,
    w = p ++ [b] ∧
      WittCarryAtlas.Ternary.Safe p ∧
        WittCarryAtlas.Ternary.unitEnd p ∧
          WittCarryAtlas.Ternary.tied p ∧
            WittCarryAtlas.Ternary.cancelsAt p b ∧
              2 ∣ WittCarryAtlas.Ternary.depth p ∧ WittCarryAtlas.Ternary.depth w = 3 * WittCarryAtlas.Ternary.depth p

WittCarryAtlas.Ternary.firstExceptional.shape {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  ∃ p b,
    w = p ++ [b] ∧
      WittCarryAtlas.Ternary.Safe p ∧
        WittCarryAtlas.Ternary.unitEnd p ∧
          WittCarryAtlas.Ternary.tied p ∧
            WittCarryAtlas.Ternary.cancelsAt p b ∧
              2 ∣ WittCarryAtlas.Ternary.depth p ∧
                WittCarryAtlas.Ternary.depth w = 3 * WittCarryAtlas.Ternary.depth p ∧
                  WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth p ∧
                    9 * WittCarryAtlas.Ternary.depth p ≤ 2 * WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.rowFloor (w : List (ZMod 3)) (m : ℕ) : Prop

WittCarryAtlas.Ternary.rowFloor.second {w : List (ZMod 3)} {m : ℕ} (hf : WittCarryAtlas.Ternary.rowFloor w m) :
  m ≤ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.rowFloor.step {w : List (ZMod 3)} {m : ℕ} (hf : WittCarryAtlas.Ternary.rowFloor w m)
  (b : ZMod 3) : WittCarryAtlas.Ternary.rowFloor (w ++ [b]) m

WittCarryAtlas.Ternary.rowFloor.suffix {w : List (ZMod 3)} {m : ℕ} (hf : WittCarryAtlas.Ternary.rowFloor w m)
  (l : List (ZMod 3)) : WittCarryAtlas.Ternary.rowFloor (w ++ l) m

WittCarryAtlas.Ternary.firstExceptional.entry {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  WittCarryAtlas.Ternary.rowFloor (w ++ [0]) (3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.firstExceptional.persistent {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w)
  (l : List (ZMod 3)) :
  have z := w ++ [0] ++ l;
  3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.depth z ∧
    3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth z ∧
      WittCarryAtlas.Ternary.rowFloor z (3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.firstExceptional.six {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  6 ∣ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.firstExceptional.entry_mark {w : List (ZMod 3)}
  (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost (w ++ [0]) 2) (3 * WittCarryAtlas.Ternary.depth w)
      (WittCarryAtlas.Ternary.secondSign w) ∧
    WittCarryAtlas.Ternary.secondSign w ≠ 0

WittCarryAtlas.Ternary.exception_of_failure {w : List (ZMod 3)}
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (hn : ¬6 ∣ WittCarryAtlas.Ternary.secondDepth w) :
  ∃ p l,
    WittCarryAtlas.Ternary.firstExceptional p ∧
      w = p ++ [0] ++ l ∧ 3 * WittCarryAtlas.Ternary.depth p < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.six_through {w : List (ZMod 3)} {h : ℕ}
  (hh : ∀ (v : List (ZMod 3)), WittCarryAtlas.Ternary.firstExceptional v → h ≤ WittCarryAtlas.Ternary.depth v)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 3 * h) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.six_below {w : List (ZMod 3)} {h : ℕ}
  (hh : ∀ (v : List (ZMod 3)), WittCarryAtlas.Ternary.firstExceptional v → h ≤ WittCarryAtlas.Ternary.depth v)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w < 3 * h) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.safeTie (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.doubleWord (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.declineWord (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.tripleWord (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.Safe.double {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hh : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.safeTie (WittCarryAtlas.Ternary.doubleWord w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.doubleWord w) = 2 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.safeTie.double {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.safeTie w) :
  WittCarryAtlas.Ternary.safeTie (WittCarryAtlas.Ternary.doubleWord w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.doubleWord w) = 2 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.safeTie.decline {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.safeTie w) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.declineWord w) ∧
    WittCarryAtlas.Ternary.unitEnd (WittCarryAtlas.Ternary.declineWord w) ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.declineWord w) = 2 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.declineWord w) = 3 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.declineWord w) <
              2 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.declineWord w) ∧
            (WittCarryAtlas.Ternary.declineWord w).length = w.length + 1

WittCarryAtlas.Ternary.safeTie.triple {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.safeTie w) :
  WittCarryAtlas.Ternary.safeTie (WittCarryAtlas.Ternary.tripleWord w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.tripleWord w) = 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.tieWitness (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.Safe.witness {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  WittCarryAtlas.Ternary.safeTie (WittCarryAtlas.Ternary.tieWitness w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.tieWitness w) = WittCarryAtlas.Ternary.Q w ∧
      (WittCarryAtlas.Ternary.tieWitness w).length ≤ w.length + 2

WittCarryAtlas.Ternary.Safe.low_witness {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  ∃ z,
    WittCarryAtlas.Ternary.safeTie z ∧
      WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth z ∧ z.length ≤ w.length

WittCarryAtlas.Ternary.tie_spectrum :
  {m |
      ∃ w,
        WittCarryAtlas.Ternary.Safe w ∧
          WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w ∧
            WittCarryAtlas.Ternary.secondDepth w = m} =
    {m | ∃ w, WittCarryAtlas.Ternary.safeTie w ∧ 3 * WittCarryAtlas.Ternary.depth w = m}

WittCarryAtlas.Ternary.Safe.declining_pair {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  ∃ z,
    WittCarryAtlas.Ternary.safeTie z ∧
      z.length ≤ w.length ∧
        WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.declineWord z) ∧
          WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.declineWord z) = 2 * WittCarryAtlas.Ternary.depth z ∧
            WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.declineWord z) =
                3 * WittCarryAtlas.Ternary.depth z ∧
              WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.declineWord z) =
                  WittCarryAtlas.Ternary.secondDepth w ∧
                (WittCarryAtlas.Ternary.declineWord z).length ≤ w.length + 1

WittCarryAtlas.Ternary.tie_spectrum_of_no_exception :
  (∀ (v : List (ZMod 3)), ¬WittCarryAtlas.Ternary.exceptionalStep v) →
    {m |
        ∃ w,
          WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w ∧
            WittCarryAtlas.Ternary.secondDepth w = m} =
      {m |
        ∃ w, WittCarryAtlas.Ternary.unitEnd w ∧ WittCarryAtlas.Ternary.tied w ∧ 3 * WittCarryAtlas.Ternary.depth w = m}

WittCarryAtlas.Ternary.witness_length_sharp :
  WittCarryAtlas.Ternary.Safe [1] ∧
    WittCarryAtlas.Ternary.Q [1] = 4 ∧
      (WittCarryAtlas.Ternary.tieWitness [1]).length = 3 ∧
        ∀ (z : List (ZMod 3)),
          WittCarryAtlas.Ternary.safeTie z →
            WittCarryAtlas.Ternary.depth z = WittCarryAtlas.Ternary.Q [1] → 3 ≤ z.length

WittCarryAtlas.Ternary.cappedPair (K : ℕ) (w : List (ZMod 3)) : ℕ × ℕ

WittCarryAtlas.Ternary.overflow_iff (K r : ℕ) : min r (K + 1) = K + 1 ↔ K < r

WittCarryAtlas.Ternary.exact_of_capped {K r : ℕ} (h : min r (K + 1) ≤ K) : min r (K + 1) = r

WittCarryAtlas.Ternary.Covers (K size : ℕ) (label : ℕ → ℕ × ℕ) (next : ℕ → ℕ → ℕ) : Prop

WittCarryAtlas.Ternary.simulation_covers {K size : ℕ} {label : ℕ → ℕ × ℕ} {next : ℕ → ℕ → ℕ} {α : Type}
  (sim : List (ZMod 3) → α → Prop) (rep : α → ℕ → Prop) (step : α → ℕ → α) (read : α → ℕ × ℕ)
  (root : ∃ s, sim [] s ∧ rep s 0)
  (update : ∀ (w : List (ZMod 3)) (s : α), sim w s → ∀ (b : ZMod 3), sim (w ++ [b]) (step s b.val))
  (output : ∀ (w : List (ZMod 3)) (s : α), sim w s → read s = WittCarryAtlas.Ternary.cappedPair K w)
  (vertices : ∀ (s : α) (i : ℕ), rep s i → i < size ∧ label i = read s)
  (edges : ∀ (s : α) (i : ℕ), rep s i → ∀ b < 3, rep (step s b) (next i b)) :
  WittCarryAtlas.Ternary.Covers K size label next

WittCarryAtlas.Ternary.Covers.word {K size : ℕ} {label : ℕ → ℕ × ℕ} {next : ℕ → ℕ → ℕ}
  (hc : WittCarryAtlas.Ternary.Covers K size label next) (w : List (ZMod 3)) :
  ∃ i < size, label i = WittCarryAtlas.Ternary.cappedPair K w

WittCarryAtlas.Ternary.edgePass (K bound p d t : ℕ) : Bool

WittCarryAtlas.Ternary.Screens (K size bound : ℕ) (label : ℕ → ℕ × ℕ) (next : ℕ → ℕ → ℕ) : Prop

WittCarryAtlas.Ternary.Covers.lower {w : List (ZMod 3)} {K size : ℕ} {label : ℕ → ℕ × ℕ} {next : ℕ → ℕ → ℕ} {bound : ℕ}
  (hc : WittCarryAtlas.Ternary.Covers K size label next) (ht : WittCarryAtlas.Ternary.Screens K size bound label next)
  (hb : 2 ∣ bound) (hk : bound - 2 ≤ K) (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  3 * bound ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Covers.six {w : List (ZMod 3)} {K size : ℕ} {label : ℕ → ℕ × ℕ} {next : ℕ → ℕ → ℕ} {bound : ℕ}
  (hc : WittCarryAtlas.Ternary.Covers K size label next) (ht : WittCarryAtlas.Ternary.Screens K size bound label next)
  (hb : 2 ∣ bound) (hk : bound - 2 ≤ K) (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 9 * bound) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Rows.digit (R a i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.pack (R : ℕ) (f : ℕ → ℕ) : ℕ → ℕ

WittCarryAtlas.Ternary.Rows.digit_pack {i n R : ℕ} {f : ℕ → ℕ} (hi : i < n) (hf : ∀ k < n, f k < R) :
  WittCarryAtlas.Ternary.Rows.digit R (WittCarryAtlas.Ternary.Rows.pack R f n) i = f i

WittCarryAtlas.Ternary.Rows.powerDigit (K n b : ℕ) (u : ℕ → ℕ) (i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.Window (K : ℕ) (u : ℕ → ℕ) (p : Polynomial ℤ) : Prop

WittCarryAtlas.Ternary.Rows.powerDigit_eq {K i b : ℕ} {u : ℕ → ℕ} {p : Polynomial ℤ}
  (hu : WittCarryAtlas.Ternary.Rows.Window K u p) (hb : b < 3) (hi : i ≤ K) (n : ℕ) :
  ↑(WittCarryAtlas.Ternary.Rows.powerDigit K n b u i) = ((Polynomial.C ↑b + p) ^ n).coeff i

WittCarryAtlas.Ternary.Rows.scale (L : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.scaledF (K L j b : ℕ) (u : ℕ → ℕ) (i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.scaledF_eq {K L i j b : ℕ} {u : ℕ → ℕ} {p : Polynomial ℤ}
  (hu : WittCarryAtlas.Ternary.Rows.Window K u p) (hb : b < 3) (hj : j ≤ L) (hi : i ≤ K) :
  ↑(WittCarryAtlas.Ternary.Rows.scaledF K L j b u i) / ↑(WittCarryAtlas.Ternary.Rows.scale L) =
    (WittCarryAtlas.Witt.carryF 3 j (Polynomial.C ↑b) p).coeff i

WittCarryAtlas.Ternary.Rows.modulus (L : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.slot (K L s j i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.encode (K L : ℕ) (f : ℕ → ℕ → ℤ) : ℕ

WittCarryAtlas.Ternary.Rows.Sim (K L : ℕ) (w : List (ZMod 3)) (s : ℕ) : Prop

WittCarryAtlas.Ternary.Rows.head (K L s i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.Sim.head_eq {K L i : ℕ} {w : List (ZMod 3)} {s : ℕ}
  (h : WittCarryAtlas.Ternary.Rows.Sim K L w s) (hl : 0 < L) (hi : i ≤ K) :
  WittCarryAtlas.Ternary.Rows.head K L s i = ((WittCarryAtlas.Witt.A w).coeff i).val

WittCarryAtlas.Ternary.Rows.discard {K L j : ℕ} (hk : K < WittCarryAtlas.Ternary.H L) (hj : L ≤ j) (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.AgreeThrough 3 K (WittCarryAtlas.Ternary.wordGhost w j) 0

WittCarryAtlas.Ternary.Rows.delta (K L j b : ℕ) (u : ℕ → ℕ) (i : ℕ) : ℤ

WittCarryAtlas.Ternary.Rows.initial (K L : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.step (K L s b : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.initial_sim (K L : ℕ) :
  WittCarryAtlas.Ternary.Rows.Sim K L [] (WittCarryAtlas.Ternary.Rows.initial K L)

WittCarryAtlas.Ternary.Rows.Sim.step {K L : ℕ} {w : List (ZMod 3)} {s : ℕ}
  (hs : WittCarryAtlas.Ternary.Rows.Sim K L w s) (hl : 0 < L) (hk : K < WittCarryAtlas.Ternary.H L) (b : ZMod 3) :
  WittCarryAtlas.Ternary.Rows.Sim K L (w ++ [b]) (WittCarryAtlas.Ternary.Rows.step K L s b.val)

WittCarryAtlas.Ternary.Rows.firstIndex (f : ℕ → Bool) : ℕ → ℕ

WittCarryAtlas.Ternary.Rows.labels (K L s z : ℕ) : ℕ × ℕ

WittCarryAtlas.Ternary.Rows.Sim.labels {K L : ℕ} {w : List (ZMod 3)} {s z : ℕ}
  (hs : WittCarryAtlas.Ternary.Rows.Sim K L w s) (hz : WittCarryAtlas.Ternary.Rows.Sim K L (w ++ [0]) z) (hl : 0 < L) :
  WittCarryAtlas.Ternary.Rows.labels K L s z = WittCarryAtlas.Ternary.cappedPair K w

WittCarryAtlas.Ternary.Rows.return_from_overflow :
  have go := WittCarryAtlas.Ternary.Rows.step 12 5;
  have s := go (go (go (go (WittCarryAtlas.Ternary.Rows.initial 12 5) 1) 0) 2) 2;
  have z := go s 0;
  WittCarryAtlas.Ternary.Rows.labels 12 5 s z = (13, 12) ∧ WittCarryAtlas.Ternary.Rows.labels 12 5 z (go z 0) = (12, 13)

WittCarryAtlas.Ternary.Rows.Vertex : Type

WittCarryAtlas.Ternary.Rows.Table : Type

WittCarryAtlas.Ternary.Rows.label (g : WittCarryAtlas.Ternary.Rows.Table) (i : ℕ) : ℕ × ℕ

WittCarryAtlas.Ternary.Rows.target (g : WittCarryAtlas.Ternary.Rows.Table) (i b : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.state (g : WittCarryAtlas.Ternary.Rows.Table) (i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.checkVertex (K L N : ℕ) (g : WittCarryAtlas.Ternary.Rows.Table) (i : ℕ) : Bool

WittCarryAtlas.Ternary.Rows.screenVertex (K P : ℕ) (g : WittCarryAtlas.Ternary.Rows.Table) (i : ℕ) : Bool

WittCarryAtlas.Ternary.Rows.block (f : ℕ → Bool) (start len : ℕ) : Bool

WittCarryAtlas.Ternary.Rows.check (K L N : ℕ) (g : WittCarryAtlas.Ternary.Rows.Table) : Bool

WittCarryAtlas.Ternary.Rows.block_iff {f : ℕ → Bool} {start len : ℕ} :
  WittCarryAtlas.Ternary.Rows.block f start len = true ↔ ∀ (i : ℕ), start ≤ i → i < start + len → f i = true

WittCarryAtlas.Ternary.Rows.block_join {f : ℕ → Bool} {start m n : ℕ}
  (ha : WittCarryAtlas.Ternary.Rows.block f start m = true)
  (hb : WittCarryAtlas.Ternary.Rows.block f (start + m) n = true) :
  WittCarryAtlas.Ternary.Rows.block f start (m + n) = true

WittCarryAtlas.Ternary.Rows.check_sound {g : WittCarryAtlas.Ternary.Rows.Table} {K L N : ℕ} (hl : 0 < L)
  (hk : K < WittCarryAtlas.Ternary.H L) (hc : WittCarryAtlas.Ternary.Rows.check K L N g = true) :
  WittCarryAtlas.Ternary.Covers K N (WittCarryAtlas.Ternary.Rows.label g) (WittCarryAtlas.Ternary.Rows.target g)

WittCarryAtlas.Ternary.Rows.screen_sound {g : WittCarryAtlas.Ternary.Rows.Table} {K N P : ℕ}
  (hs : WittCarryAtlas.Ternary.Rows.block (WittCarryAtlas.Ternary.Rows.screenVertex K P g) 0 N = true) :
  WittCarryAtlas.Ternary.Screens K N P (WittCarryAtlas.Ternary.Rows.label g) (WittCarryAtlas.Ternary.Rows.target g)

WittCarryAtlas.Ternary.Rows.table5 (i : ℕ) : WittCarryAtlas.Ternary.Rows.Vertex

WittCarryAtlas.Ternary.Rows.verified5 :
  WittCarryAtlas.Ternary.Rows.check 5 3 16 WittCarryAtlas.Ternary.Rows.table5 = true

WittCarryAtlas.Ternary.Rows.coverage5 :
  WittCarryAtlas.Ternary.Covers 5 16 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table5)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table5)

WittCarryAtlas.Ternary.Rows.screens5 :
  WittCarryAtlas.Ternary.Screens 5 16 4 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table5)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table5)

WittCarryAtlas.Ternary.Rows.exceptional12 {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  12 ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Rows.six36 {w : List (ZMod 3)}
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 36) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Rows.rejected5 :
  WittCarryAtlas.Ternary.Rows.check 5 3 16
        (WittCarryAtlas.Ternary.Rows.changeAt✝ 0
          (1, 5, 1, 2, 3, WittCarryAtlas.Ternary.Rows.state WittCarryAtlas.Ternary.Rows.table5 0)) =
      false ∧
    WittCarryAtlas.Ternary.Rows.check 5 3 16
          (WittCarryAtlas.Ternary.Rows.changeAt✝ 7
            (5, 6, 7, 16, 15, WittCarryAtlas.Ternary.Rows.state WittCarryAtlas.Ternary.Rows.table5 7)) =
        false ∧
      WittCarryAtlas.Ternary.Rows.check 5 3 16
            (WittCarryAtlas.Ternary.Rows.changeAt✝ 1
              (1, 6, 0, 4, 5, WittCarryAtlas.Ternary.Rows.state WittCarryAtlas.Ternary.Rows.table5 1)) =
          false ∧
        WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table5 2 =
            WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table5 3 ∧
          WittCarryAtlas.Ternary.Rows.check 5 3 16
              (WittCarryAtlas.Ternary.Rows.changeAt✝ 0
                (1, 4, 1, 3, 3, WittCarryAtlas.Ternary.Rows.state WittCarryAtlas.Ternary.Rows.table5 0)) =
            false

WittCarryAtlas.Ternary.Rows.cubeMod (m a : ℕ) : ℕ → ℕ

WittCarryAtlas.Ternary.Rows.cubeMod_eq (m a j : ℕ) : WittCarryAtlas.Ternary.Rows.cubeMod m a j = a ^ 3 ^ j % m

WittCarryAtlas.Ternary.Rows.lowPower (K j b : ℕ) (u : ℕ → ℕ) (i : ℕ) : ℕ

WittCarryAtlas.Ternary.Rows.lowPower_eq {K i : ℕ} (hi : i ≤ K) (j b : ℕ) (u : ℕ → ℕ) :
  WittCarryAtlas.Ternary.Rows.lowPower K j b u i = WittCarryAtlas.Ternary.Rows.powerDigit K (3 ^ j) b u i

WittCarryAtlas.Ternary.Rows.table13 (i : ℕ) : WittCarryAtlas.Ternary.Rows.Vertex

WittCarryAtlas.Ternary.Rows.verified13 :
  WittCarryAtlas.Ternary.Rows.check 13 5 319 WittCarryAtlas.Ternary.Rows.table13 = true

WittCarryAtlas.Ternary.Rows.coverage13 :
  WittCarryAtlas.Ternary.Covers 13 319 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table13)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table13)

WittCarryAtlas.Ternary.Rows.screens13 :
  WittCarryAtlas.Ternary.Screens 13 319 6 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table13)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table13)

WittCarryAtlas.Ternary.Rows.exceptional18 {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  18 ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Rows.six54 {w : List (ZMod 3)}
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 54) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Rows.table15 (i : ℕ) : WittCarryAtlas.Ternary.Rows.Vertex

WittCarryAtlas.Ternary.Rows.verified15 :
  WittCarryAtlas.Ternary.Rows.check 15 5 490 WittCarryAtlas.Ternary.Rows.table15 = true

WittCarryAtlas.Ternary.Rows.coverage15 :
  WittCarryAtlas.Ternary.Covers 15 490 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table15)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table15)

WittCarryAtlas.Ternary.Rows.screens15 :
  WittCarryAtlas.Ternary.Screens 15 490 8 (WittCarryAtlas.Ternary.Rows.label WittCarryAtlas.Ternary.Rows.table15)
    (WittCarryAtlas.Ternary.Rows.target WittCarryAtlas.Ternary.Rows.table15)

WittCarryAtlas.Ternary.Rows.exceptional24 {w : List (ZMod 3)} (hf : WittCarryAtlas.Ternary.firstExceptional w) :
  24 ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Rows.six72 {w : List (ZMod 3)}
  (hl : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 72) : 6 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.Through.expand_low {n : ℕ} {f : Polynomial ℚ} {x : Polynomial (ZMod 3)}
  (ht : WittCarryAtlas.Ternary.Through (n / 3) f x) :
  WittCarryAtlas.Ternary.Through n ((Polynomial.expand ℚ 3) f) (x ^ 3)

WittCarryAtlas.Ternary.Safe.shift_aux {w : List (ZMod 3)} {n : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hq : 2 * n < 9 * WittCarryAtlas.Ternary.Q w) (hd : n < 9 * WittCarryAtlas.Ternary.depth w)
  (ha : n < 9 * WittCarryAtlas.Ternary.depth (w ++ [0])) (hb : n < 3 * WittCarryAtlas.Ternary.secondDepth (w ++ [0])) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (w ++ [0]) - WittCarryAtlas.Witt.B w ^ 3) (n + 1)

WittCarryAtlas.Ternary.Safe.zero_Q {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hn : ¬WittCarryAtlas.Ternary.unitEnd w) : 4 * WittCarryAtlas.Ternary.depth w < 3 * WittCarryAtlas.Ternary.Q w

WittCarryAtlas.Ternary.Safe.Q_lower {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w) :
  min (WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.secondDepth w) ≤ WittCarryAtlas.Ternary.Q w

WittCarryAtlas.Ternary.Safe.zero_again {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ternary.Safe.zero_limit {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) :
  2 * WittCarryAtlas.Ternary.depth (w ++ [0]) < 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Safe.double_depth {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth (w ++ [0])

WittCarryAtlas.Ternary.Safe.double_aux {w : List (ZMod 3)} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0]))
  (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ternary.twoZeros w)) (6 * m)

WittCarryAtlas.Ternary.Safe.double_K {w : List (ZMod 3)} {m D : ℕ} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0]))
  (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m) (hd : WittCarryAtlas.Ternary.depth w = D) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ternary.twoZeros w) + WittCarryAtlas.Witt.A w ^ 3)
    (min (4 * m) (3 * D + 1))

WittCarryAtlas.Ternary.repeat_with_square {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (he : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (w ++ [b, b]) -
      (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Ternary.K w -
        Polynomial.C b * WittCarryAtlas.Witt.B w ^ 2))
    (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Safe.double_window {w : List (ZMod 3)} {b : ZMod 3} {m D : ℕ}
  (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hd : WittCarryAtlas.Ternary.depth w = D) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.twoZeros w ++ [b, b]) -
      WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.twoZeros w) ^ 2 * WittCarryAtlas.Witt.A w ^ 3)
    (min (6 * m) (2 * m + 3 * D + 1))

WittCarryAtlas.Ternary.Van.depth_le {w : List (ZMod 3)} {i : ℕ}
  (h : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) i) : i ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.repeat_second {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0)
  (he : 2 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hd : 4 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [b, b])) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [b, b]) = 6 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (w ++ [b, b]) = -b

WittCarryAtlas.Ternary.Safe.double_repeat {w : List (ZMod 3)} {b : ZMod 3} {m D : ℕ}
  (hs : WittCarryAtlas.Ternary.Safe (w ++ [0])) (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hd : WittCarryAtlas.Ternary.depth w = D) (hb : b ≠ 0) :
  have z := WittCarryAtlas.Ternary.twoZeros w ++ [b, b];
  WittCarryAtlas.Ternary.secondDepth z = 6 * m ∧
    WittCarryAtlas.Ternary.secondSign z = -b ∧
      (3 * D < 4 * m →
          WittCarryAtlas.Ternary.depth z = 2 * m + 3 * D ∧
            WittCarryAtlas.Ternary.lowSign z = WittCarryAtlas.Ternary.lowSign w) ∧
        (4 * m ≤ 3 * D → 6 * m ≤ WittCarryAtlas.Ternary.depth z)

WittCarryAtlas.Examples.safe_below72 {w : List (ZMod 3)} (he : WittCarryAtlas.Ternary.secondDepth w < 72) :
  WittCarryAtlas.Ternary.Safe w

WittCarryAtlas.Examples.witness_10220011 :
  have z := [1, 0, 2, 2, 0, 0, 1, 1];
  WittCarryAtlas.Ternary.depth z = 63 ∧
    WittCarryAtlas.Ternary.secondDepth z = 72 ∧
      WittCarryAtlas.Ternary.lowSign z = -1 ∧ WittCarryAtlas.Ternary.secondSign z = -1

WittCarryAtlas.Examples.witness_10220022 :
  have z := [1, 0, 2, 2, 0, 0, 2, 2];
  WittCarryAtlas.Ternary.depth z = 63 ∧
    WittCarryAtlas.Ternary.secondDepth z = 72 ∧
      WittCarryAtlas.Ternary.lowSign z = -1 ∧ WittCarryAtlas.Ternary.secondSign z = 1

WittCarryAtlas.Examples.witness_10110011 :
  have z := [1, 0, 1, 1, 0, 0, 1, 1];
  WittCarryAtlas.Ternary.depth z = 62 ∧
    WittCarryAtlas.Ternary.secondDepth z = 78 ∧
      WittCarryAtlas.Ternary.lowSign z = 1 ∧ WittCarryAtlas.Ternary.secondSign z = -1

WittCarryAtlas.Examples.witness_10110022 :
  have z := [1, 0, 1, 1, 0, 0, 2, 2];
  WittCarryAtlas.Ternary.depth z = 62 ∧
    WittCarryAtlas.Ternary.secondDepth z = 78 ∧
      WittCarryAtlas.Ternary.lowSign z = 1 ∧ WittCarryAtlas.Ternary.secondSign z = 1

WittCarryAtlas.Ternary.single_depth {w : List (ZMod 3)} {m : ℕ} (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hh : 4 * m < 3 * WittCarryAtlas.Ternary.secondDepth w) : WittCarryAtlas.Ternary.depth w = m

WittCarryAtlas.Ternary.Safe.zero_of_ne {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hne : WittCarryAtlas.Ternary.depth w ≠ WittCarryAtlas.Ternary.secondDepth w) : WittCarryAtlas.Ternary.Safe (w ++ [0])

WittCarryAtlas.Ternary.Safe.single_K {w : List (ZMod 3)} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hh : 4 * m < 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.K (w ++ [0]) +
      WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w * WittCarryAtlas.Witt.A (w ++ [0]))
    (4 * m)

WittCarryAtlas.Ternary.Safe.single_window {w : List (ZMod 3)} {b : ZMod 3} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hh : 4 * m < 3 * WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (w ++ [0] ++ [b, b]) -
      (WittCarryAtlas.Witt.B w ^ 3 +
        WittCarryAtlas.Witt.A (w ++ [0]) ^ 3 * WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w))
    (6 * m)

WittCarryAtlas.Ternary.Safe.single_repeat {w : List (ZMod 3)} {b : ZMod 3} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) (hm : WittCarryAtlas.Ternary.depth (w ++ [0]) = m)
  (hh : 4 * m < 3 * WittCarryAtlas.Ternary.secondDepth w) (hb : b ≠ 0) :
  have z := w ++ [0] ++ [b, b];
  WittCarryAtlas.Ternary.secondDepth z = 6 * m ∧
    WittCarryAtlas.Ternary.secondSign z = -b ∧
      (WittCarryAtlas.Ternary.secondDepth w < 2 * m →
          WittCarryAtlas.Ternary.depth z = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
            WittCarryAtlas.Ternary.lowSign z = WittCarryAtlas.Ternary.secondSign w) ∧
        (2 * m ≤ WittCarryAtlas.Ternary.secondDepth w → 6 * m ≤ WittCarryAtlas.Ternary.depth z)

WittCarryAtlas.Ternary.Safe.band_cancel {w : List (ZMod 3)} {b : ZMod 3} {m : ℕ}
  (hs : WittCarryAtlas.Ternary.Safe (w ++ [b])) (hw : WittCarryAtlas.Ternary.unitEnd w) (hb : b ≠ 0)
  (he : WittCarryAtlas.Ternary.secondDepth (w ++ [b]) = 6 * m) (hl : 4 * m < WittCarryAtlas.Ternary.depth (w ++ [b])) :
  WittCarryAtlas.Ternary.depth w = 2 * m ∧ WittCarryAtlas.Ternary.tied w ∧ b = WittCarryAtlas.Ternary.trigger w

WittCarryAtlas.Ternary.Safe.band_parent {w : List (ZMod 3)} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (he : WittCarryAtlas.Ternary.secondDepth w = 6 * m) (hl : 4 * m < WittCarryAtlas.Ternary.depth w) (hn : ¬3 ∣ m) :
  ∃ z a b,
    w = z ++ [a] ++ [b] ∧
      WittCarryAtlas.Ternary.Safe z ∧
        ¬WittCarryAtlas.Ternary.unitEnd z ∧
          WittCarryAtlas.Ternary.depth z = m ∧
            WittCarryAtlas.Ternary.P z = 4 * m ∧ a ≠ 0 ∧ b ≠ 0 ∧ b = WittCarryAtlas.Ternary.trigger (z ++ [a])

WittCarryAtlas.Ternary.scaleSource (m n : ℕ) : Prop

WittCarryAtlas.Ternary.Safe.scale_source {w : List (ZMod 3)} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (he : WittCarryAtlas.Ternary.secondDepth w = 6 * m) (hl : 4 * m < WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < 6 * m) (hn : ¬3 ∣ m) :
  WittCarryAtlas.Ternary.scaleSource m (WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Safe.rise_six {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe (w ++ [0]))
  (hr : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (w ++ [0])) : 6 ∣ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.scaleSource.residues {n m : ℕ} (hx : WittCarryAtlas.Ternary.scaleSource m n) :
  18 ∣ n ∨ n = 5 * m ∨ n < 5 * m ∧ n % 18 = 2 * m % 18

WittCarryAtlas.Ternary.Safe.band_residue {w : List (ZMod 3)} {m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (he : WittCarryAtlas.Ternary.secondDepth w = 6 * m) (hl : 4 * m < WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < 6 * m) (hn : ¬3 ∣ m) :
  18 ∣ WittCarryAtlas.Ternary.depth w ∨ WittCarryAtlas.Ternary.depth w % 3 = 2 * m % 3

WittCarryAtlas.Ternary.Safe.band_eighteen {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hd : 3 ∣ WittCarryAtlas.Ternary.depth w) :
  18 ∣ WittCarryAtlas.Ternary.depth w ∨ 18 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.nine_of_factor {k x : ℕ} (hx : ¬3 ∣ x) (h : 9 ∣ k * x) : 9 ∣ k

WittCarryAtlas.Ternary.Safe.band_nine {w : List (ZMod 3)} {k x y : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hd : WittCarryAtlas.Ternary.depth w = k * x) (he : WittCarryAtlas.Ternary.secondDepth w = k * y) (hx : ¬3 ∣ x)
  (hy : ¬3 ∣ y) : 9 ∣ k

WittCarryAtlas.Examples.band_eighteen72 {w : List (ZMod 3)}
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (he : WittCarryAtlas.Ternary.secondDepth w ≤ 72) (hd : 3 ∣ WittCarryAtlas.Ternary.depth w) :
  18 ∣ WittCarryAtlas.Ternary.depth w ∨ 18 ∣ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Examples.band_nine72 {w : List (ZMod 3)} {k x y : ℕ}
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hc : WittCarryAtlas.Ternary.secondDepth w ≤ 72) (hd : WittCarryAtlas.Ternary.depth w = k * x)
  (he : WittCarryAtlas.Ternary.secondDepth w = k * y) (hx : ¬3 ∣ x) (hy : ¬3 ∣ y) : 9 ∣ k

WittCarryAtlas.Examples.scale_seven_eight {w : List (ZMod 3)} {k : ℕ} (hd : WittCarryAtlas.Ternary.depth w = 7 * k)
  (he : WittCarryAtlas.Ternary.secondDepth w = 8 * k) : 9 ≤ k

WittCarryAtlas.Examples.ratio_eight_seven {w : List (ZMod 3)}
  (hr : 7 * WittCarryAtlas.Ternary.secondDepth w = 8 * WittCarryAtlas.Ternary.depth w) :
  ∃ k, 9 ≤ k ∧ WittCarryAtlas.Ternary.depth w = 7 * k ∧ WittCarryAtlas.Ternary.secondDepth w = 8 * k

WittCarryAtlas.Examples.minimum_seven_eight :
  IsLeast {k | ∃ w, WittCarryAtlas.Ternary.depth w = 7 * k ∧ WittCarryAtlas.Ternary.secondDepth w = 8 * k} 9

WittCarryAtlas.Examples.minimum_ratio_depth :
  IsLeast
    {d |
      ∃ w,
        7 * WittCarryAtlas.Ternary.secondDepth w = 8 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.depth w = d}
    63

WittCarryAtlas.Ternary.scaleSource.realize {b : ZMod 3} {n m : ℕ} (hx : WittCarryAtlas.Ternary.scaleSource m n)
  (hb : b ≠ 0) :
  4 * m < n ∧
    n < 6 * m ∧
      ∃ w,
        WittCarryAtlas.Ternary.Safe w ∧
          WittCarryAtlas.Ternary.depth w = n ∧
            WittCarryAtlas.Ternary.secondDepth w = 6 * m ∧ WittCarryAtlas.Ternary.secondSign w = -b

WittCarryAtlas.Ternary.safe_scale_spectrum {n m : ℕ} (hn : ¬3 ∣ m) :
  (4 * m < n ∧
      n < 6 * m ∧
        ∃ w,
          WittCarryAtlas.Ternary.Safe w ∧
            WittCarryAtlas.Ternary.depth w = n ∧ WittCarryAtlas.Ternary.secondDepth w = 6 * m) ↔
    WittCarryAtlas.Ternary.scaleSource m n

WittCarryAtlas.Ternary.scaleSource.classify {n m : ℕ} (hx : WittCarryAtlas.Ternary.scaleSource m n) (hn : ¬3 ∣ m) :
  ((∃ r,
        WittCarryAtlas.Ternary.Safe r ∧
          WittCarryAtlas.Ternary.depth r = m ∧
            4 * m < 3 * WittCarryAtlas.Ternary.secondDepth r ∧
              WittCarryAtlas.Ternary.secondDepth r < 2 * m ∧ n = 3 * WittCarryAtlas.Ternary.secondDepth r) ↔
      18 ∣ n) ∧
    ((∃ v,
          WittCarryAtlas.Ternary.Safe v ∧
            WittCarryAtlas.Ternary.depth v = m ∧ m < WittCarryAtlas.Ternary.secondDepth v ∧ n = 5 * m) ↔
        n = 5 * m) ∧
      ((∃ v,
          WittCarryAtlas.Ternary.Safe (v ++ [0]) ∧
            WittCarryAtlas.Ternary.depth (v ++ [0]) = m ∧
              WittCarryAtlas.Ternary.depth v < m ∧ n = 2 * m + 3 * WittCarryAtlas.Ternary.depth v) ↔
        ¬18 ∣ n ∧ n < 5 * m)

WittCarryAtlas.Examples.unique_factors72 {w : List (ZMod 3)} {k x y : ℕ}
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hc : WittCarryAtlas.Ternary.secondDepth w ≤ 72) (hd : WittCarryAtlas.Ternary.depth w = k * x)
  (he : WittCarryAtlas.Ternary.secondDepth w = k * y) (hx : ¬3 ∣ x) (hy : ¬3 ∣ y) :
  k = 9 ∧ x = 7 ∧ y = 8 ∧ WittCarryAtlas.Ternary.depth w = 63 ∧ WittCarryAtlas.Ternary.secondDepth w = 72

WittCarryAtlas.Examples.unique_reduced72 {w : List (ZMod 3)}
  (hl : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w)
  (hu : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hc : WittCarryAtlas.Ternary.secondDepth w ≤ 72) :
  have k := (WittCarryAtlas.Ternary.depth w).gcd (WittCarryAtlas.Ternary.secondDepth w);
  ¬3 ∣ WittCarryAtlas.Ternary.depth w / k ∧ ¬3 ∣ WittCarryAtlas.Ternary.secondDepth w / k ↔
    WittCarryAtlas.Ternary.depth w = 63 ∧ WittCarryAtlas.Ternary.secondDepth w = 72

WittCarryAtlas.Examples.scale_spectrum72 {m n : ℕ} (hn : ¬3 ∣ m) (hc : 6 * m ≤ 72) :
  (4 * m < n ∧ n < 6 * m ∧ ∃ w, WittCarryAtlas.Ternary.depth w = n ∧ WittCarryAtlas.Ternary.secondDepth w = 6 * m) ↔
    WittCarryAtlas.Ternary.scaleSource m n

WittCarryAtlas.Ternary.second_allowed (w : List (ZMod 3)) :
  4 ≤ WittCarryAtlas.Ternary.secondDepth w ∧ 2 ∣ WittCarryAtlas.Ternary.secondDepth w ∨
    15 ≤ WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ternary.headPower (w : List (ZMod 3)) (j : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.errorRow (w : List (ZMod 3)) (j : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.zeroChange (w : List (ZMod 3)) (j : ℕ) : Polynomial ℚ

WittCarryAtlas.Ternary.error_one (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.Through n (WittCarryAtlas.Ternary.errorRow w 1) (WittCarryAtlas.Witt.B w)

WittCarryAtlas.Ternary.error_zero (w : List (ZMod 3)) (j n : ℕ) :
  WittCarryAtlas.Witt.AgreeThrough 3 n (WittCarryAtlas.Ternary.errorRow (w ++ [0]) j)
    (WittCarryAtlas.Ternary.errorRow w (j + 1) - WittCarryAtlas.Ternary.zeroChange w j)

WittCarryAtlas.Ternary.headPower_late {w : List (ZMod 3)} {j i : ℕ} (hi : i < 3 ^ j * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.headPower w j) i 0

WittCarryAtlas.Ternary.power_change {n m : ℕ} {x y : Polynomial ℚ} (hx : ↑m ≤ x.trailingDegree)
  (hy : ↑n ≤ y.trailingDegree) (hm : m < n) (k : ℕ) :
  have f := (x + y) ^ (k + 1) - x ^ (k + 1);
  ↑(n + k * m) ≤ f.trailingDegree ∧ f.coeff (n + k * m) = (↑k + 1) * y.coeff n * x.coeff m ^ k

WittCarryAtlas.Ternary.zeroChange_first {w : List (ZMod 3)}
  (he : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) (j : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.zeroChange w j)
    (WittCarryAtlas.Ternary.secondDepth w + (3 ^ j - 1) * WittCarryAtlas.Ternary.depth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.error_read {w : List (ZMod 3)} {a : ZMod 3} {n : ℕ}
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w 1) n a) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w) n ∧ (WittCarryAtlas.Witt.B w).coeff n = a

WittCarryAtlas.Ternary.error_first {w : List (ZMod 3)} {a : ZMod 3} {n : ℕ}
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w 1) n a) (ha : a ≠ 0) :
  WittCarryAtlas.Ternary.secondDepth w = n ∧ WittCarryAtlas.Ternary.secondSign w = a

WittCarryAtlas.Ternary.zero_keeps {w : List (ZMod 3)}
  (he : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.triple_gap {j : ℕ} (hj : 2 ≤ j) : 2 * j + 5 ≤ 3 ^ j

WittCarryAtlas.Ternary.lateRows (w : List (ZMod 3)) (s : ℕ) : Prop

WittCarryAtlas.Ternary.lateRows.cut {w : List (ZMod 3)} {s n : ℕ} (ht : WittCarryAtlas.Ternary.lateRows w s)
  (hn : n ≤ s) : WittCarryAtlas.Ternary.lateRows w n

WittCarryAtlas.Ternary.zeroTail (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.zeroTail.step {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.zeroTail w) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [0]) =
      WittCarryAtlas.Ternary.secondDepth w + 2 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (w ++ [0]) = -WittCarryAtlas.Ternary.secondSign w ∧
      WittCarryAtlas.Ternary.zeroTail (w ++ [0])

WittCarryAtlas.Ternary.zeroTail.iterate {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.zeroTail w) (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w g) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w g) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w g) =
          WittCarryAtlas.Ternary.secondDepth w + 2 * g * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w g) =
            (-1) ^ g * WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.zeroTail (WittCarryAtlas.Ternary.gap w g)

WittCarryAtlas.Ternary.error_from_ghost {w : List (ZMod 3)} {a : ZMod 3} {j i : ℕ}
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.wordGhost w j) i a)
  (hi : i < 3 ^ j * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w j) i a

WittCarryAtlas.Ternary.error_shift_low {w : List (ZMod 3)} {a : ZMod 3} {j i : ℕ}
  (he : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hi : i < WittCarryAtlas.Ternary.secondDepth w + (3 ^ j - 1) * WittCarryAtlas.Ternary.depth w)
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w (j + 1)) i a) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow (w ++ [0]) j) i a

WittCarryAtlas.Ternary.gap_add (w : List (ZMod 3)) (n k : ℕ) :
  WittCarryAtlas.Ternary.gap w (n + k) = WittCarryAtlas.Ternary.gap (WittCarryAtlas.Ternary.gap w n) k

WittCarryAtlas.Ternary.zero_starts :
  (WittCarryAtlas.Ternary.depth [] = 1 ∧
      WittCarryAtlas.Ternary.lowSign [] = -1 ∧
        WittCarryAtlas.Ternary.secondDepth [] = 4 ∧ WittCarryAtlas.Ternary.secondSign [] = -1) ∧
    (WittCarryAtlas.Ternary.depth [0] = 1 ∧
        WittCarryAtlas.Ternary.lowSign [0] = -1 ∧
          WittCarryAtlas.Ternary.secondDepth [0] = 10 ∧ WittCarryAtlas.Ternary.secondSign [0] = -1) ∧
      WittCarryAtlas.Ternary.depth [0, 0] = 1 ∧
        WittCarryAtlas.Ternary.lowSign [0, 0] = -1 ∧
          WittCarryAtlas.Ternary.secondDepth [0, 0] = 15 ∧ WittCarryAtlas.Ternary.secondSign [0, 0] = 1

WittCarryAtlas.Ternary.empty_error_low {j i : ℕ} (hH : i < WittCarryAtlas.Ternary.H (j + 1)) (hp : i < 3 ^ j) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow [] j) i 0

WittCarryAtlas.Ternary.empty_error_bound {j i : ℕ} (hj : 2 ≤ j) (hi : i < WittCarryAtlas.Ternary.H (j + 1)) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow [] j) i 0

WittCarryAtlas.Ternary.two_zero_tail : WittCarryAtlas.Ternary.zeroTail [0, 0]

WittCarryAtlas.Ternary.odd_seconds (g : ℕ) :
  have w := List.replicate (2 + g) 0;
  WittCarryAtlas.Ternary.depth w = 1 ∧
    WittCarryAtlas.Ternary.lowSign w = -1 ∧
      WittCarryAtlas.Ternary.secondDepth w = 15 + 2 * g ∧ WittCarryAtlas.Ternary.secondSign w = (-1) ^ g

WittCarryAtlas.Ternary.odd_second_word {n : ℕ} (hn : 15 ≤ n) (ho : Odd n) :
  have w := List.replicate ((n - 11) / 2) 0;
  WittCarryAtlas.Ternary.depth w = 1 ∧
    WittCarryAtlas.Ternary.lowSign w = -1 ∧
      WittCarryAtlas.Ternary.secondDepth w = n ∧ WittCarryAtlas.Ternary.secondSign w = (-1) ^ ((n - 15) / 2)

WittCarryAtlas.Ternary.second_power_three {j : ℕ} (hj : 3 ≤ j) :
  WittCarryAtlas.Ternary.secondDepth (List.replicate ((3 ^ j - 11) / 2) 0) = 3 ^ j

WittCarryAtlas.Ternary.stateR.even_mark {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) (k : ℕ) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.evenRows w k) (WittCarryAtlas.Ternary.depth w * 3 ^ k)
    (WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.stateR.zero_signed {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.secondDepth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.third_mark {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : WittCarryAtlas.Ternary.secondDepth w ≤ 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w 3) (3 * WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.stateR.third_late {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : 5 * WittCarryAtlas.Ternary.depth w < 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w 3) (5 * WittCarryAtlas.Ternary.depth w) 0

WittCarryAtlas.Ternary.stateR.higher_low {w : List (ZMod 3)} {j i : ℕ} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) (hj : 2 ≤ j)
  (hi : i < (2 * j + 5) * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w (j + 2)) i 0

WittCarryAtlas.Ternary.stateR.two_keeps {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.two_transfer {w : List (ZMod 3)} {a : ZMod 3} {j i : ℕ}
  (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) (hj : 2 ≤ j)
  (hi : i ≤ (2 * j + 5) * WittCarryAtlas.Ternary.depth w)
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w (j + 2)) i a) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow (WittCarryAtlas.Ternary.twoZeros w) j) i a

WittCarryAtlas.Ternary.stateR.two_late {w : List (ZMod 3)} {s : ℕ} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hs : s < 7 * WittCarryAtlas.Ternary.depth w) : WittCarryAtlas.Ternary.lateRows (WittCarryAtlas.Ternary.twoZeros w) s

WittCarryAtlas.Ternary.stateR.two_sharp {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow (WittCarryAtlas.Ternary.twoZeros w) 2)
    (9 * WittCarryAtlas.Ternary.depth w) (WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.stateR.two_late_iff {w : List (ZMod 3)} {s : ℕ} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.lateRows (WittCarryAtlas.Ternary.twoZeros w) s ↔ s < 7 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.stateR.two_mark {w : List (ZMod 3)} {a : ZMod 3} {i : ℕ} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hi : i ≤ 5 * WittCarryAtlas.Ternary.depth w)
  (ht : WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w 3) i a) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow (WittCarryAtlas.Ternary.twoZeros w) 1) i
    (a - if i = 5 * WittCarryAtlas.Ternary.depth w then WittCarryAtlas.Ternary.lowSign w else 0)

WittCarryAtlas.Ternary.stateR.two_above {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hu : 5 * WittCarryAtlas.Ternary.depth w < 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) = 5 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w) = -WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.tied.zero_family {w : List (ZMod 3)} (ht : WittCarryAtlas.Ternary.tied w)
  (hw : WittCarryAtlas.Ternary.unitEnd w) (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (g + 1)) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (g + 1)) =
        (2 * (g + 1) + 1) * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w (g + 1)) =
        (-1) ^ g * WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Examples.doublingTie (b : ZMod 3) : ℕ → List (ZMod 3)

WittCarryAtlas.Examples.doubling_pair {b : ZMod 3} (hb : b ≠ 0) (a : ℕ) :
  have v := WittCarryAtlas.Examples.doublingTie b a;
  WittCarryAtlas.Ternary.unitEnd v ∧
    WittCarryAtlas.Ternary.tied v ∧
      WittCarryAtlas.Ternary.depth v = 2 ^ (a + 1) ∧
        WittCarryAtlas.Ternary.lowSign v = -b ∧ WittCarryAtlas.Ternary.secondSign v = b

WittCarryAtlas.Examples.even_progression {b : ZMod 3} (hb : b ≠ 0) (a g : ℕ) :
  have z := WittCarryAtlas.Ternary.gap (WittCarryAtlas.Examples.doublingTie b a) (g + 1);
  WittCarryAtlas.Ternary.depth z = 2 ^ (a + 1) ∧
    WittCarryAtlas.Ternary.secondDepth z = (2 * (g + 1) + 1) * 2 ^ (a + 1) ∧
      WittCarryAtlas.Ternary.secondSign z = (-1) ^ g * -b

WittCarryAtlas.Examples.even_second_word {b : ZMod 3} {n : ℕ} (hn : 4 ≤ n) (he : 2 ∣ n) (hb : b ≠ 0) :
  ∃ w,
    WittCarryAtlas.Ternary.secondDepth w = n ∧
      WittCarryAtlas.Ternary.secondSign w = b ∧ ∃ a, WittCarryAtlas.Ternary.depth w = 2 ^ (a + 1)

WittCarryAtlas.Examples.second_spectrum (n : ℕ) :
  (∃ w, WittCarryAtlas.Ternary.secondDepth w = n) ↔ 4 ≤ n ∧ 2 ∣ n ∨ 15 ≤ n

WittCarryAtlas.Examples.second_spectrum_e (n : ℕ) : (∃ w, WittCarryAtlas.Witt.e w = ↑n) ↔ 4 ≤ n ∧ 2 ∣ n ∨ 15 ≤ n

WittCarryAtlas.Examples.missing_seconds {n : ℕ} (hn : 0 < n) :
  (¬∃ w, WittCarryAtlas.Ternary.secondDepth w = n) ↔ n ∈ [1, 2, 3, 5, 7, 9, 11, 13]

WittCarryAtlas.Ternary.stateR.two_below {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hl : 3 * WittCarryAtlas.Ternary.secondDepth w < 5 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.stateR.cross_coeff {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : 3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.twoZeros w))
      (5 * WittCarryAtlas.Ternary.depth w) ∧
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.twoZeros w)).coeff (5 * WittCarryAtlas.Ternary.depth w) =
      WittCarryAtlas.Ternary.secondSign w - WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.two_equal {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hx : 3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w) :
  (WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w →
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) = 5 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.lowSign w) ∧
    (WittCarryAtlas.Ternary.secondSign w = WittCarryAtlas.Ternary.lowSign w →
      5 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w))

WittCarryAtlas.Ternary.stateR.two_rise_iff {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  5 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) ↔
    3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondSign w = WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.stateR.two_high {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) <
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ternary.unitEnd.signed_crossing {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  have z := WittCarryAtlas.Ternary.twoZeros w;
  (WittCarryAtlas.Ternary.secondDepth (w ++ [0]) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w) ∧
    (5 * WittCarryAtlas.Ternary.depth w < 3 * WittCarryAtlas.Ternary.secondDepth w →
        WittCarryAtlas.Ternary.secondDepth z = 5 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.secondSign z = -WittCarryAtlas.Ternary.lowSign w) ∧
      (3 * WittCarryAtlas.Ternary.secondDepth w < 5 * WittCarryAtlas.Ternary.depth w →
          WittCarryAtlas.Ternary.secondDepth z = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
            WittCarryAtlas.Ternary.secondSign z = WittCarryAtlas.Ternary.secondSign w) ∧
        (3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w →
          (WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w →
              WittCarryAtlas.Ternary.secondDepth z = 5 * WittCarryAtlas.Ternary.depth w ∧
                WittCarryAtlas.Ternary.secondSign z = WittCarryAtlas.Ternary.lowSign w) ∧
            (WittCarryAtlas.Ternary.secondSign w = WittCarryAtlas.Ternary.lowSign w →
              5 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth z))

WittCarryAtlas.Ternary.stateR.after_two {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hl : WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) < 7 * WittCarryAtlas.Ternary.depth w)
  (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (2 + g)) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w (2 + g)) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (2 + g)) =
          WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) +
            2 * g * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w (2 + g)) =
          (-1) ^ g * WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ternary.unitEnd.crossing_gap {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w)
  (hl : WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) ≤ 5 * WittCarryAtlas.Ternary.depth w)
  (g : ℕ) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (2 + g)) =
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) + 2 * g * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w (2 + g)) =
      (-1) ^ g * WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ternary.stateR.next_signed_iff {w : List (ZMod 3)} (hr : WittCarryAtlas.Ternary.stateR w)
  (hy : 3 * WittCarryAtlas.Ternary.depth w ≤ 2 * WittCarryAtlas.Ternary.secondDepth w) :
  have z := WittCarryAtlas.Ternary.twoZeros w;
  WittCarryAtlas.Ternary.secondDepth (z ++ [0]) =
        WittCarryAtlas.Ternary.secondDepth z + 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondSign (z ++ [0]) = -WittCarryAtlas.Ternary.secondSign z ↔
    WittCarryAtlas.Ternary.secondDepth z < 7 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.below_from_R {w : List (ZMod 3)} {b : ZMod 3} (hr : WittCarryAtlas.Ternary.stateR w) (hb : b ≠ 0)
  (ht : WittCarryAtlas.Ternary.inBand (w ++ [b])) : WittCarryAtlas.Ternary.inBand w

WittCarryAtlas.Ternary.zeroMask (w : List (ZMod 3)) : List Bool

WittCarryAtlas.Ternary.switchRun : List (ZMod 3) → List (ZMod 3)

WittCarryAtlas.Ternary.switchRun_involutive : Function.Involutive WittCarryAtlas.Ternary.switchRun

WittCarryAtlas.Ternary.switchRun_mask (w : List (ZMod 3)) :
  WittCarryAtlas.Ternary.zeroMask (WittCarryAtlas.Ternary.switchRun w) = WittCarryAtlas.Ternary.zeroMask w

WittCarryAtlas.Ternary.signProduct (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.Safe.switch_trap {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (ht : WittCarryAtlas.Ternary.trapped w) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.switchRun w) ∧
    WittCarryAtlas.Ternary.trapped (WittCarryAtlas.Ternary.switchRun w) ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.switchRun w) = WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.switchRun w) = WittCarryAtlas.Ternary.secondDepth w ∧
          WittCarryAtlas.Ternary.signProduct (WittCarryAtlas.Ternary.switchRun w) =
            -WittCarryAtlas.Ternary.signProduct w

WittCarryAtlas.Ternary.trapFiber (n d e : ℕ) (test : List Bool → Prop) : Finset (List (ZMod 3))

WittCarryAtlas.Ternary.mem_trapFiber {w : List (ZMod 3)} {n d e : ℕ} {test : List Bool → Prop} :
  w ∈ WittCarryAtlas.Ternary.trapFiber n d e test ↔
    w.length = n ∧
      WittCarryAtlas.Ternary.Safe w ∧
        WittCarryAtlas.Ternary.trapped w ∧
          WittCarryAtlas.Ternary.depth w = d ∧
            WittCarryAtlas.Ternary.secondDepth w = e ∧ test (WittCarryAtlas.Ternary.zeroMask w)

WittCarryAtlas.Ternary.switchRun_fiber {w : List (ZMod 3)} {n d e : ℕ} {test : List Bool → Prop}
  (hw : w ∈ WittCarryAtlas.Ternary.trapFiber n d e test) :
  WittCarryAtlas.Ternary.switchRun w ∈ WittCarryAtlas.Ternary.trapFiber n d e test ∧
    (WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.switchRun w) =
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.switchRun w) ↔
      WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.trap_balance (n d e : ℕ) (test : List Bool → Prop) :
  have F := WittCarryAtlas.Ternary.trapFiber n d e test;
  2 * {z ∈ F | WittCarryAtlas.Ternary.secondSign z = WittCarryAtlas.Ternary.lowSign z}.card = F.card

WittCarryAtlas.Ternary.rise_balance {d e : ℕ} (n : ℕ) (hc : 3 * e = 5 * d) (test : List Bool → Prop) :
  have F := WittCarryAtlas.Ternary.trapFiber n d e test;
  2 *
      {z ∈ F |
          5 * WittCarryAtlas.Ternary.depth z <
            WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros z)}.card =
    F.card

WittCarryAtlas.Ternary.Crossing (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.risePoly (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.riseOrder (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.riseSign (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.Crossing.trap {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.trapped w

WittCarryAtlas.Ternary.Safe.aux_window {w : List (ZMod 3)} {n : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hp : 2 * n ≤ 3 * WittCarryAtlas.Ternary.P w + 1)
  (he : n ≤ 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 3) n

WittCarryAtlas.Ternary.Crossing.expansion {w : List (ZMod 3)} {n : ℕ} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hn : 2 * n ≤ 13 * WittCarryAtlas.Ternary.depth w + 1) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.risePoly w -
      (WittCarryAtlas.Witt.B w ^ 3 - WittCarryAtlas.Witt.A w ^ 5 -
          WittCarryAtlas.Witt.A w ^ 4 * WittCarryAtlas.Witt.B w +
        2 * WittCarryAtlas.Witt.A w ^ 3 * WittCarryAtlas.Witt.B w ^ 2))
    n

WittCarryAtlas.Ternary.First.negate {a : ZMod 3} {n : ℕ} {x : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.First x n a) : WittCarryAtlas.Ternary.First (-x) n (-a)

WittCarryAtlas.Ternary.Crossing.second_error {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.risePoly w -
      (WittCarryAtlas.Witt.B w ^ 3 - WittCarryAtlas.Witt.A w ^ 5 -
        WittCarryAtlas.Witt.A w ^ 4 * WittCarryAtlas.Witt.B w))
    (3 * WittCarryAtlas.Ternary.depth w + 2 * WittCarryAtlas.Ternary.secondDepth w) (-WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.Crossing.first_error {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.risePoly w - (WittCarryAtlas.Witt.B w ^ 3 - WittCarryAtlas.Witt.A w ^ 5))
    (4 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w) (-WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.unitPair (w : List (ZMod 3)) (i c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.Crossing.pair {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Crossing (WittCarryAtlas.Ternary.unitPair w i c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.unitPair w i c) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.unitPair w i c) = 5 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.unitPair w i c) = WittCarryAtlas.Ternary.lowSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.unitPair w i c) =
            WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.Safe.unit_cube {w : List (ZMod 3)} {i : ZMod 3} {n : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hi : i ≠ 0) (hn : n ≤ 4 * WittCarryAtlas.Ternary.depth w)
  (hp : 2 * n ≤ 3 * WittCarryAtlas.Ternary.P w + 1) (he : n ≤ 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B (w ++ [i]) - WittCarryAtlas.Witt.A w ^ 3) n

WittCarryAtlas.Ternary.Crossing.pair_windows {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.unitPair w i c) -
        (WittCarryAtlas.Witt.A w ^ 3 - Polynomial.C c * WittCarryAtlas.Witt.B w ^ 2 -
          Polynomial.C i * Polynomial.C c * WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Witt.B w))
      (4 * WittCarryAtlas.Ternary.depth w) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.unitPair w i c) - WittCarryAtlas.Witt.B w ^ 3)
      (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.fifth_window {m k : ℕ} {x y p q : Polynomial (ZMod 3)} (he : 3 * m = 5 * k)
  (hy : WittCarryAtlas.Ternary.Van y (3 * k)) (hp : WittCarryAtlas.Ternary.Van p (2 * m))
  (hq : WittCarryAtlas.Ternary.Van q (2 * k + m)) (ha : WittCarryAtlas.Ternary.Van (x - (y + p + q)) (4 * k)) :
  WittCarryAtlas.Ternary.Van (x ^ 5 - (y ^ 5 - y ^ 4 * (p + q) + y ^ 3 * p ^ 2)) (16 * k)

WittCarryAtlas.Ternary.Crossing.four {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.risePoly (WittCarryAtlas.Ternary.unitPair w i c) -
      (WittCarryAtlas.Ternary.risePoly w ^ 3 -
            Polynomial.C c * WittCarryAtlas.Witt.A w ^ 12 * WittCarryAtlas.Witt.B w ^ 2 -
          Polynomial.C i * Polynomial.C c * WittCarryAtlas.Witt.A w ^ 14 * WittCarryAtlas.Witt.B w -
        WittCarryAtlas.Witt.A w ^ 9 * WittCarryAtlas.Witt.B w ^ 4))
    (16 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Crossing.correction {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.risePoly (WittCarryAtlas.Ternary.unitPair w i c) - WittCarryAtlas.Ternary.risePoly w ^ 3)
    (12 * WittCarryAtlas.Ternary.depth w + 2 * WittCarryAtlas.Ternary.secondDepth w) (-c)

WittCarryAtlas.Ternary.sharedRise (w : List (ZMod 3)) (c : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.Crossing.endpoint {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.risePoly (WittCarryAtlas.Ternary.unitPair w i c) - WittCarryAtlas.Ternary.sharedRise w c)
    (14 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w)
    (-(i * c * WittCarryAtlas.Ternary.secondSign w))

WittCarryAtlas.Ternary.Crossing.separate {w : List (ZMod 3)} {c : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.risePoly (WittCarryAtlas.Ternary.unitPair w 1 c) -
      WittCarryAtlas.Ternary.risePoly (WittCarryAtlas.Ternary.unitPair w (-1) c))
    (14 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w)
    (c * WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.Crossing.below {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) (hl : 9 * WittCarryAtlas.Ternary.riseOrder w < 46 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.riseOrder (WittCarryAtlas.Ternary.unitPair w i c) = 3 * WittCarryAtlas.Ternary.riseOrder w ∧
    WittCarryAtlas.Ternary.riseSign (WittCarryAtlas.Ternary.unitPair w i c) = WittCarryAtlas.Ternary.riseSign w

WittCarryAtlas.Ternary.Crossing.reset {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) (hh : 46 * WittCarryAtlas.Ternary.depth w < 9 * WittCarryAtlas.Ternary.riseOrder w) :
  9 * WittCarryAtlas.Ternary.riseOrder (WittCarryAtlas.Ternary.unitPair w i c) =
      46 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.unitPair w i c) ∧
    WittCarryAtlas.Ternary.riseSign (WittCarryAtlas.Ternary.unitPair w i c) = -c

WittCarryAtlas.Ternary.Crossing.boundary {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) (ht : 9 * WittCarryAtlas.Ternary.riseOrder w = 46 * WittCarryAtlas.Ternary.depth w) :
  (c ≠ WittCarryAtlas.Ternary.riseSign w →
      9 * WittCarryAtlas.Ternary.riseOrder (WittCarryAtlas.Ternary.unitPair w i c) =
          46 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.unitPair w i c) ∧
        WittCarryAtlas.Ternary.riseSign (WittCarryAtlas.Ternary.unitPair w i c) =
          WittCarryAtlas.Ternary.riseSign w - c) ∧
    (c = WittCarryAtlas.Ternary.riseSign w →
      46 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.unitPair w i c) <
        9 * WittCarryAtlas.Ternary.riseOrder (WittCarryAtlas.Ternary.unitPair w i c))

WittCarryAtlas.Ternary.longRise (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.Crossing.long_source {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) (hl : WittCarryAtlas.Ternary.longRise (WittCarryAtlas.Ternary.unitPair w i c)) :
  9 * WittCarryAtlas.Ternary.riseOrder w = 46 * WittCarryAtlas.Ternary.depth w ∧ c = WittCarryAtlas.Ternary.riseSign w

WittCarryAtlas.Ternary.Crossing.long_unique {w : List (ZMod 3)} {a b c i : ZMod 3}
  (hw : WittCarryAtlas.Ternary.Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
  (hl : WittCarryAtlas.Ternary.longRise (WittCarryAtlas.Ternary.unitPair w i c))
  (hr : WittCarryAtlas.Ternary.longRise (WittCarryAtlas.Ternary.unitPair w a b)) : i = a ∧ c = b

WittCarryAtlas.Ternary.signedTail (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.Crossing.tail {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hl : ¬WittCarryAtlas.Ternary.longRise w) : WittCarryAtlas.Ternary.signedTail w

WittCarryAtlas.Ternary.atCut (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.overCut (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.eventBit (p : List (ZMod 3) → Prop) (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.pairCount (w : List (ZMod 3)) (n : ℕ) (p : List (ZMod 3) → Prop) : ℕ

WittCarryAtlas.Ternary.fourSum (p : List (ZMod 3) → Prop) (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.pairCount_step (w : List (ZMod 3)) (n : ℕ) (p : List (ZMod 3) → Prop) :
  WittCarryAtlas.Ternary.pairCount w (n + 1) p =
    WittCarryAtlas.Ternary.suffixSum w (2 * n) (WittCarryAtlas.Ternary.fourSum p)

WittCarryAtlas.Ternary.Crossing.high_iff {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.overCut (WittCarryAtlas.Ternary.unitPair w i c) ↔
    WittCarryAtlas.Ternary.atCut w ∧ c = WittCarryAtlas.Ternary.riseSign w

WittCarryAtlas.Ternary.Crossing.high_sum {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.fourSum WittCarryAtlas.Ternary.overCut w =
    2 * WittCarryAtlas.Ternary.eventBit WittCarryAtlas.Ternary.atCut w

WittCarryAtlas.Ternary.Crossing.long_sum {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.fourSum WittCarryAtlas.Ternary.longRise w ≤
    WittCarryAtlas.Ternary.eventBit WittCarryAtlas.Ternary.atCut w

WittCarryAtlas.Ternary.Crossing.descend {w : List (ZMod 3)} {n : ℕ} (hw : WittCarryAtlas.Ternary.Crossing w)
  {l : List (ZMod 3)} (hl : l ∈ WittCarryAtlas.Ternary.unitWords (2 * n)) :
  WittCarryAtlas.Ternary.Crossing (w ++ l) ∧
    (9 * WittCarryAtlas.Ternary.riseOrder w < 46 * WittCarryAtlas.Ternary.depth w →
        WittCarryAtlas.Ternary.riseOrder (w ++ l) = 3 ^ n * WittCarryAtlas.Ternary.riseOrder w ∧
          WittCarryAtlas.Ternary.riseSign (w ++ l) = WittCarryAtlas.Ternary.riseSign w ∧
            9 * WittCarryAtlas.Ternary.riseOrder (w ++ l) < 46 * WittCarryAtlas.Ternary.depth (w ++ l)) ∧
      (46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w →
        46 * WittCarryAtlas.Ternary.depth (w ++ l) ≤ 9 * WittCarryAtlas.Ternary.riseOrder (w ++ l))

WittCarryAtlas.Ternary.Crossing.high_count {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) (n : ℕ) :
  WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.overCut =
    2 * WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.atCut

WittCarryAtlas.Ternary.Crossing.long_count {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) (n : ℕ) :
  WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.longRise ≤
    WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.atCut

WittCarryAtlas.Ternary.Crossing.tail_count {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) (n : ℕ) :
  4 ^ n ≤
    WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.signedTail +
      WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.longRise

WittCarryAtlas.Ternary.Crossing.total {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) (n : ℕ) :
  WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.atCut +
      WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut =
    4 ^ n

WittCarryAtlas.Ternary.Crossing.recurrence {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) (n : ℕ) :
  WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.atCut =
      2 * WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.atCut +
        4 * WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut ∧
    WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.atCut +
        2 * WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.atCut =
      4 ^ (n + 1)

WittCarryAtlas.Ternary.Crossing.high_closed {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) (n : ℕ) :
  3 * ↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut) =
    4 ^ n + (3 * ↑(WittCarryAtlas.Ternary.pairCount w 0 WittCarryAtlas.Ternary.overCut) - 1) * (-2) ^ n

WittCarryAtlas.Ternary.pairCount_zero (w : List (ZMod 3)) (p : List (ZMod 3) → Prop) :
  WittCarryAtlas.Ternary.pairCount w 0 p = WittCarryAtlas.Ternary.eventBit p w

WittCarryAtlas.Ternary.Crossing.high_fraction {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) (n : ℕ) :
  ↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut) / 4 ^ n =
    1 / 3 + (↑(WittCarryAtlas.Ternary.pairCount w 0 WittCarryAtlas.Ternary.overCut) - 1 / 3) * (-1 / 2) ^ n

WittCarryAtlas.Ternary.Crossing.high_limit {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) {ε : ℚ} (hε : 0 < ε) :
  ∃ N, ∀ n ≥ N, |↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut) / 4 ^ n - 1 / 3| < ε

WittCarryAtlas.Ternary.Crossing.long_fraction {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (ht : 46 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.riseOrder w) (n : ℕ) :
  ↑(WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.longRise) / 4 ^ (n + 1) ≤
    (1 - ↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.overCut) / 4 ^ n) / 4

WittCarryAtlas.Ternary.Crossing.long_below {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hl : 9 * WittCarryAtlas.Ternary.riseOrder w < 46 * WittCarryAtlas.Ternary.depth w) (n : ℕ) :
  WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.longRise = 0

WittCarryAtlas.Ternary.Crossing.tail_limits {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) {ε : ℚ}
  (hε : 0 < ε) :
  ∃ N,
    ∀ n ≥ N,
      ↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.longRise) / 4 ^ n < 1 / 6 + ε ∧
        5 / 6 - ε < ↑(WittCarryAtlas.Ternary.pairCount w n WittCarryAtlas.Ternary.signedTail) / 4 ^ n

WittCarryAtlas.Ternary.pairCount_le (w : List (ZMod 3)) (n : ℕ) (p : List (ZMod 3) → Prop) :
  WittCarryAtlas.Ternary.pairCount w n p ≤ 4 ^ n

WittCarryAtlas.Ternary.Crossing.three_tails {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) (n : ℕ) :
  3 * 4 ^ n ≤ WittCarryAtlas.Ternary.pairCount w (n + 1) WittCarryAtlas.Ternary.signedTail

WittCarryAtlas.Ternary.OppCross (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.EntryBase (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.entryOne (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.entryTwo (w : List (ZMod 3)) (b c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.EntryBase.zero {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.EntryBase w) :
  WittCarryAtlas.Ternary.Safe (w ++ [0]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [0]) = WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.lowSign (w ++ [0]) = WittCarryAtlas.Ternary.lowSign w ∧
        3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth (w ++ [0])

WittCarryAtlas.Ternary.EntryBase.shift {w : List (ZMod 3)} {n : ℕ} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hn : 2 * n ≤ 9 * WittCarryAtlas.Ternary.secondDepth w + 1) (hm : n ≤ 9 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (w ++ [0]) - WittCarryAtlas.Witt.B w ^ 3) n

WittCarryAtlas.Ternary.unit_terms {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hb : b ≠ 0)
  (hn : n ≤ 7 * WittCarryAtlas.Ternary.depth w)
  (he : n ≤ 4 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w)
  (hx : n ≤ 2 * WittCarryAtlas.Ternary.depth w + 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (w ++ [b]) -
      (WittCarryAtlas.Ternary.auxC w + Polynomial.C b * WittCarryAtlas.Witt.A w ^ 4 + WittCarryAtlas.Witt.A w ^ 5))
    n

WittCarryAtlas.Ternary.EntryBase.open_window {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ}
  (hw : WittCarryAtlas.Ternary.EntryBase w) (hb : b ≠ 0) (hn : 2 * n ≤ 9 * WittCarryAtlas.Ternary.secondDepth w + 1)
  (hm : n ≤ 7 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.entryOne w b) -
      (WittCarryAtlas.Witt.B w ^ 3 + Polynomial.C b * WittCarryAtlas.Witt.A (w ++ [0]) ^ 4 +
        WittCarryAtlas.Witt.A (w ++ [0]) ^ 5))
    n

WittCarryAtlas.Ternary.EntryBase.open_step {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hl : 3 * WittCarryAtlas.Ternary.secondDepth w < 4 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.entryOne w b) ∧
    WittCarryAtlas.Ternary.trapped (WittCarryAtlas.Ternary.entryOne w b) ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.entryOne w b) = 2 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.entryOne w b) =
            3 * WittCarryAtlas.Ternary.secondDepth w ∧
          WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.entryOne w b) = -b ∧
            WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.entryOne w b) =
              WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.entry_source {w : List (ZMod 3)} {b : ZMod 3}
  (hs : WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.entryOne w b)) (hb : b ≠ 0)
  (ht : WittCarryAtlas.Ternary.trapped (WittCarryAtlas.Ternary.entryOne w b)) :
  WittCarryAtlas.Ternary.EntryBase w ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.entryOne w b) = 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.entryOne w b) =
          3 * WittCarryAtlas.Ternary.secondDepth w ∧
        3 * WittCarryAtlas.Ternary.secondDepth w < 4 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.OneSource (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.TwoSource (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.OneSource.base {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OneSource w) :
  WittCarryAtlas.Ternary.EntryBase w

WittCarryAtlas.Ternary.TwoSource.base {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.TwoSource w) :
  WittCarryAtlas.Ternary.EntryBase w

WittCarryAtlas.Ternary.OneSource.step {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.OneSource w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Crossing (WittCarryAtlas.Ternary.entryOne w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.entryOne w b) = 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.entryOne w b) =
          3 * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.entryOne w b) = -b ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.entryOne w b) = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.TwoSource.step {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Crossing (WittCarryAtlas.Ternary.entryTwo w b c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.entryTwo w b c) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.entryTwo w b c) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.entryTwo w b c) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.entryTwo w b c) = -b

WittCarryAtlas.Ternary.entryOne_iff {w : List (ZMod 3)} {b : ZMod 3} (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.entryOne w b) ↔
    WittCarryAtlas.Ternary.OneSource w ∧ b = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.entryTwo_iff {w : List (ZMod 3)} {b c : ZMod 3} (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.entryTwo w b c) ↔
    WittCarryAtlas.Ternary.TwoSource w ∧ b = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.final_one_iff {w : List (ZMod 3)} {b : ZMod 3} (hn : ¬WittCarryAtlas.Ternary.unitEnd w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (w ++ [b]) ↔
    ∃ p, w = p ++ [0] ∧ WittCarryAtlas.Ternary.OneSource p ∧ b = WittCarryAtlas.Ternary.secondSign p

WittCarryAtlas.Ternary.final_two_iff {w : List (ZMod 3)} {b c : ZMod 3} (hn : ¬WittCarryAtlas.Ternary.unitEnd w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.unitPair w b c) ↔
    ∃ p, w = p ++ [0] ∧ WittCarryAtlas.Ternary.TwoSource p ∧ b = WittCarryAtlas.Ternary.secondSign p

WittCarryAtlas.Ternary.strip_pair {w : List (ZMod 3)} {c i : ZMod 3} (hu : WittCarryAtlas.Ternary.unitEnd w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.unitPair w i c) ↔ WittCarryAtlas.Ternary.OppCross w

WittCarryAtlas.Ternary.zeroA (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.Van.perturb {n m : ℕ} {x y : Polynomial (ZMod 3)} (h : WittCarryAtlas.Ternary.Van (x - y) n)
  (hy : WittCarryAtlas.Ternary.Van y m) (hm : m ≤ n) : WittCarryAtlas.Ternary.Van x m

WittCarryAtlas.Ternary.Van.raise {n m : ℕ} {x y : Polynomial (ZMod 3)} (h : WittCarryAtlas.Ternary.Van (x - y) n)
  (hy : WittCarryAtlas.Ternary.Van y m) (hm : m ≤ n) (j : ℕ) :
  WittCarryAtlas.Ternary.Van (x ^ (j + 1) - y ^ (j + 1)) (n + j * m)

WittCarryAtlas.Ternary.const_sq {b : ZMod 3} (hb : b ≠ 0) : Polynomial.C b ^ 2 = 1

WittCarryAtlas.Ternary.EntryBase.first_A {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.entryOne w b) - -Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 2)
    (3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.first_B {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hh : 10 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.entryOne w b) -
      (WittCarryAtlas.Witt.B w ^ 3 + Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 4))
    (5 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.second_A {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hc : c ≠ 0) (hh : 10 * WittCarryAtlas.Ternary.depth w ≤ 9 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.entryTwo w b c) -
      (WittCarryAtlas.Witt.B w ^ 3 + Polynomial.C (b - c) * WittCarryAtlas.Ternary.zeroA w ^ 4))
    (5 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.second_B {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.entryTwo w b c) -
      (-Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 6 + Polynomial.C c * WittCarryAtlas.Ternary.zeroA w ^ 8))
    (9 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.TwoSource.repeated {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.entryTwo w b b) -
      (WittCarryAtlas.Witt.B w ^ 3 +
        WittCarryAtlas.Ternary.zeroA w ^ 3 * WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w))
    (2 * WittCarryAtlas.Ternary.secondDepth w + 3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.D (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.sourceDiff (w : List (ZMod 3)) (b : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.EntryBase.z_van {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.EntryBase w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.zeroA w) (WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.OneSource.disc {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.OneSource w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryOne w b) -
      (WittCarryAtlas.Witt.B w ^ 9 - Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 10))
    (11 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.cube_B {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.entryTwo w b c) ^ 3 -
      -Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 18)
    (24 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.TwoSource.disc {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryTwo w b c) - WittCarryAtlas.Ternary.sourceDiff w b ^ 3)
    (4 * WittCarryAtlas.Ternary.depth w + 12 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.Van.linear_fifth {s n m k : ℕ} {x y z : Polynomial (ZMod 3)}
  (ha : WittCarryAtlas.Ternary.Van (x - (y + z)) n) (hy : WittCarryAtlas.Ternary.Van y m)
  (hz : WittCarryAtlas.Ternary.Van z k) (h₁ : m ≤ k) (h₂ : k ≤ n) (h₃ : s ≤ 4 * m + n) (h₄ : s ≤ 3 * m + 2 * k) :
  WittCarryAtlas.Ternary.Van (x ^ 5 - (y ^ 5 - y ^ 4 * z)) s

WittCarryAtlas.Ternary.TwoSource.repeat_disc {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryTwo w b b) -
      (WittCarryAtlas.Ternary.sourceDiff w b ^ 3 -
        WittCarryAtlas.Witt.B w ^ 12 * WittCarryAtlas.Ternary.zeroA w ^ 3 * WittCarryAtlas.Witt.A w *
          WittCarryAtlas.Witt.B w))
    (14 * WittCarryAtlas.Ternary.secondDepth w + 3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.D_ne_zero (w : List (ZMod 3)) : WittCarryAtlas.Ternary.D w ≠ 0

WittCarryAtlas.Ternary.sourceDiff_ne_zero {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.sourceDiff w b ≠ 0

WittCarryAtlas.Ternary.First.competition {a b : ZMod 3} {n m : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hy : WittCarryAtlas.Ternary.First (y - x) m b) :
  (n < m → WittCarryAtlas.Ternary.First y n a) ∧
    (m < n → WittCarryAtlas.Ternary.First y m b) ∧
      (n = m → (a + b ≠ 0 → WittCarryAtlas.Ternary.First y n (a + b)) ∧ (↑n < y.trailingDegree ↔ a + b = 0))

WittCarryAtlas.Ternary.TwoSource.next_term {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryTwo w b b) - WittCarryAtlas.Ternary.sourceDiff w b ^ 3)
    (13 * WittCarryAtlas.Ternary.secondDepth w + 4 * WittCarryAtlas.Ternary.depth w)
    (-WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.TwoSource.survivor {w : List (ZMod 3)} {a b : ZMod 3} {j : ℕ}
  (hw : WittCarryAtlas.Ternary.TwoSource w) (hb : b ≠ 0)
  (hf :
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.sourceDiff w b) (6 * WittCarryAtlas.Ternary.depth w + j) a) :
  have u := WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryTwo w b b);
  have r := 18 * WittCarryAtlas.Ternary.depth w + 3 * j;
  have t := 13 * WittCarryAtlas.Ternary.secondDepth w + 4 * WittCarryAtlas.Ternary.depth w;
  (15 * j < 8 * WittCarryAtlas.Ternary.depth w → WittCarryAtlas.Ternary.First u r a) ∧
    (8 * WittCarryAtlas.Ternary.depth w < 15 * j →
        WittCarryAtlas.Ternary.First u t (-WittCarryAtlas.Ternary.secondSign w)) ∧
      (15 * j = 8 * WittCarryAtlas.Ternary.depth w →
        (a ≠ WittCarryAtlas.Ternary.secondSign w →
            WittCarryAtlas.Ternary.First u r (a - WittCarryAtlas.Ternary.secondSign w)) ∧
          (↑r < u.trailingDegree ↔ a = WittCarryAtlas.Ternary.secondSign w))

WittCarryAtlas.Ternary.First.delay {a : ZMod 3} {n : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hy : WittCarryAtlas.Ternary.First y n a) (hn : x - y ≠ 0) :
  n < (x - y).natTrailingDegree

WittCarryAtlas.Ternary.TwoSource.delay {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.TwoSource w) :
  6 * WittCarryAtlas.Ternary.depth w <
    (WittCarryAtlas.Ternary.sourceDiff w (WittCarryAtlas.Ternary.secondSign w)).natTrailingDegree

WittCarryAtlas.Ternary.OneSource.survivor {w : List (ZMod 3)} {a b : ZMod 3} {j : ℕ}
  (hw : WittCarryAtlas.Ternary.OneSource w) (hb : b ≠ 0)
  (hf :
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w ^ 9 - Polynomial.C b * WittCarryAtlas.Ternary.zeroA w ^ 10)
      (10 * WittCarryAtlas.Ternary.depth w + j) a)
  (hj : j < WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.entryOne w b))
    (10 * WittCarryAtlas.Ternary.depth w + j) a

WittCarryAtlas.Ternary.repeatAt (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.turn (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.returnOne (w : List (ZMod 3)) (i c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.returnTwo (w : List (ZMod 3)) (b c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.Pivot (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.Crossing.base {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w) :
  WittCarryAtlas.Ternary.EntryBase w

WittCarryAtlas.Ternary.Crossing.pivot {w : List (ZMod 3)} {i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Pivot (w ++ [i]) ∧
    WittCarryAtlas.Ternary.depth (w ++ [i]) = WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (w ++ [i]) = 3 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.EntryBase.repeat_step {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hl : 5 * WittCarryAtlas.Ternary.depth w ≤ 3 * WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.EntryBase (WittCarryAtlas.Ternary.repeatAt w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.repeatAt w b) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.repeatAt w b) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.repeatAt w b) = -b

WittCarryAtlas.Ternary.EntryBase.repeat_z {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hl : 5 * WittCarryAtlas.Ternary.depth w ≤ 3 * WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.zeroA (WittCarryAtlas.Ternary.repeatAt w b) -
      (WittCarryAtlas.Witt.B w ^ 3 + WittCarryAtlas.Witt.A w ^ 4 * WittCarryAtlas.Witt.B w))
    (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.repeat_B {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hl : 5 * WittCarryAtlas.Ternary.depth w ≤ 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.repeatAt w b) - Polynomial.C (-b) * WittCarryAtlas.Witt.A w ^ 6)
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Pivot.source {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Pivot w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OneSource (WittCarryAtlas.Ternary.repeatAt w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.repeatAt w b) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.repeatAt w b) = -b

WittCarryAtlas.Ternary.Pivot.result {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Pivot w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.turn w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.turn w b) = 6 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.turn w b) = b

WittCarryAtlas.Ternary.Pivot.window {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Pivot w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.turn w b) -
      Polynomial.C b *
        (WittCarryAtlas.Witt.B w ^ 30 - WittCarryAtlas.Witt.A w ^ 54 +
          WittCarryAtlas.Witt.B w ^ 28 * WittCarryAtlas.Witt.A w ^ 4))
    (27 * WittCarryAtlas.Ternary.secondDepth w + 6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Van.rewrite_poly {n : ℕ} {x y : Polynomial (ZMod 3)} (h : WittCarryAtlas.Ternary.Van x n)
  (he : y = x) : WittCarryAtlas.Ternary.Van y n

WittCarryAtlas.Ternary.returnCore (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.Crossing.return_one {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.returnOne w i c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.returnOne w i c) = 18 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.returnOne w i c) = c

WittCarryAtlas.Ternary.Crossing.window_one {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.returnOne w i c) -
      Polynomial.C c *
        (WittCarryAtlas.Ternary.returnCore w + WittCarryAtlas.Witt.A w ^ 84 * WittCarryAtlas.Witt.B w ^ 4))
    (91 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Crossing.two_source {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.TwoSource (WittCarryAtlas.Ternary.repeatAt w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.repeatAt w b) = 5 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.repeatAt w b) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.repeatAt w b) = -b

WittCarryAtlas.Ternary.Crossing.return_two {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.returnTwo w b c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.returnTwo w b c) = 18 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.returnTwo w b c) = -b

WittCarryAtlas.Ternary.Crossing.source_window {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.sourceDiff (WittCarryAtlas.Ternary.repeatAt w b) (-b) -
      Polynomial.C (-b) * (WittCarryAtlas.Witt.A w ^ 30 - WittCarryAtlas.Witt.B w ^ 18))
    (32 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.Crossing.window_two {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.returnTwo w b c) -
      Polynomial.C (-b) * WittCarryAtlas.Ternary.returnCore w)
    (if c = -b then 96 * WittCarryAtlas.Ternary.depth w else 92 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.J (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.discSign (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.OppCross.initial {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OppCross w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A w ^ 5) (5 * WittCarryAtlas.Ternary.depth w)
      (WittCarryAtlas.Ternary.lowSign w) ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B w ^ 3) (5 * WittCarryAtlas.Ternary.depth w)
      (-WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.OppCross.delay {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OppCross w) :
  5 * WittCarryAtlas.Ternary.depth w < (WittCarryAtlas.Ternary.D w).natTrailingDegree

WittCarryAtlas.Ternary.OppCross.first {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OppCross w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D w)
    (5 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.J w) (WittCarryAtlas.Ternary.discSign w)

WittCarryAtlas.Ternary.First.disc_read {w : List (ZMod 3)} {a : ZMod 3} {j : ℕ}
  (hf : WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D w) (5 * WittCarryAtlas.Ternary.depth w + j) a) :
  WittCarryAtlas.Ternary.J w = j ∧ WittCarryAtlas.Ternary.discSign w = a

WittCarryAtlas.Ternary.OppCross.core {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OppCross w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.returnCore w)
    (90 * WittCarryAtlas.Ternary.depth w + 9 * WittCarryAtlas.Ternary.J w)
    (-(WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.discSign w))

WittCarryAtlas.Ternary.Crossing.extra {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.returnOne w i c) -
      Polynomial.C c * WittCarryAtlas.Ternary.returnCore w)
    (84 * WittCarryAtlas.Ternary.depth w + 4 * WittCarryAtlas.Ternary.secondDepth w) c

WittCarryAtlas.Ternary.OppCross.one_cut {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.OppCross w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  have r := WittCarryAtlas.Ternary.returnOne w i c;
  have t := 84 * WittCarryAtlas.Ternary.depth w + 4 * WittCarryAtlas.Ternary.secondDepth w;
  have q := WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.discSign w;
  (27 * WittCarryAtlas.Ternary.J w < 2 * WittCarryAtlas.Ternary.depth w →
      WittCarryAtlas.Ternary.J r = 9 * WittCarryAtlas.Ternary.J w ∧ WittCarryAtlas.Ternary.discSign r = c * -q) ∧
    (2 * WittCarryAtlas.Ternary.depth w < 27 * WittCarryAtlas.Ternary.J w →
        3 * WittCarryAtlas.Ternary.J r = 2 * WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.discSign r = c) ∧
      (27 * WittCarryAtlas.Ternary.J w = 2 * WittCarryAtlas.Ternary.depth w →
        (WittCarryAtlas.Ternary.D r).coeff t = c * (1 - q) ∧
          (↑t < (WittCarryAtlas.Ternary.D r).trailingDegree ↔
            WittCarryAtlas.Ternary.lowSign w = WittCarryAtlas.Ternary.discSign w))

WittCarryAtlas.Ternary.OppCross.two_cut {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.OppCross w)
  (hb : b ≠ 0) (hc : c ≠ 0)
  (hh :
    9 * WittCarryAtlas.Ternary.J w <
      if c = -b then 6 * WittCarryAtlas.Ternary.depth w else 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.J (WittCarryAtlas.Ternary.returnTwo w b c) = 9 * WittCarryAtlas.Ternary.J w ∧
    WittCarryAtlas.Ternary.discSign (WittCarryAtlas.Ternary.returnTwo w b c) =
      b * (WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.discSign w)

WittCarryAtlas.Ternary.blocksOne : Finset (List (ZMod 3))

WittCarryAtlas.Ternary.blocksTwo : Finset (List (ZMod 3))

WittCarryAtlas.Ternary.eightBlocks : Finset (List (ZMod 3))

WittCarryAtlas.Ternary.block_one {l : List (ZMod 3)} (hl : l ∈ WittCarryAtlas.Ternary.blocksOne) :
  ∃ i c, i ≠ 0 ∧ c ≠ 0 ∧ l = [i, 0, c, c, 0, -c]

WittCarryAtlas.Ternary.block_two {l : List (ZMod 3)} (hl : l ∈ WittCarryAtlas.Ternary.blocksTwo) :
  ∃ b c, b ≠ 0 ∧ c ≠ 0 ∧ l = [0, b, b, 0, -b, c]

WittCarryAtlas.Ternary.OppCross.halve {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.OppCross w)
  (hj : 27 * WittCarryAtlas.Ternary.J w < 2 * WittCarryAtlas.Ternary.depth w)
  (hl : l ∈ WittCarryAtlas.Ternary.eightBlocks) :
  WittCarryAtlas.Ternary.OppCross (w ++ l) ∧
    WittCarryAtlas.Ternary.depth (w ++ l) = 18 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.J (w ++ l) = 9 * WittCarryAtlas.Ternary.J w ∧
        WittCarryAtlas.Ternary.discSign (w ++ l) =
            -(WittCarryAtlas.Ternary.lowSign (w ++ l) * WittCarryAtlas.Ternary.lowSign w *
                WittCarryAtlas.Ternary.discSign w) ∧
          27 * WittCarryAtlas.Ternary.J (w ++ l) < 2 * WittCarryAtlas.Ternary.depth (w ++ l)

WittCarryAtlas.Ternary.First.match_low {a : ZMod 3} {n : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hy : WittCarryAtlas.Ternary.First y n a) :
  WittCarryAtlas.Ternary.Van (x - y) (n + 1)

WittCarryAtlas.Ternary.Pivot.small {w : List (ZMod 3)} {a c : ZMod 3} {y : Polynomial (ZMod 3)}
  (hw : WittCarryAtlas.Ternary.Pivot w) (hd : WittCarryAtlas.Ternary.depth w = 10)
  (hy : WittCarryAtlas.Ternary.First y 6 a) (hh : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w - y ^ 3) 20)
  (hc : c ≠ 0) : WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.turn w c)) 544 c

WittCarryAtlas.Ternary.TwoSource.seed {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.TwoSource w)
  (hd : WittCarryAtlas.Ternary.depth w = 5) (hb : b ≠ 0) (hc : c ≠ 0) :
  have v := WittCarryAtlas.Ternary.turn (WittCarryAtlas.Ternary.entryOne w b) c;
  WittCarryAtlas.Ternary.OppCross v ∧
    WittCarryAtlas.Ternary.depth v = 108 ∧
      WittCarryAtlas.Ternary.secondDepth v = 180 ∧
        WittCarryAtlas.Ternary.lowSign v = c ∧
          WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D v) 544 c ∧
            WittCarryAtlas.Ternary.J v = 4 ∧ WittCarryAtlas.Ternary.discSign v = c

WittCarryAtlas.Ternary.halvingSeed : List (ZMod 3)

WittCarryAtlas.Ternary.halving_seed :
  WittCarryAtlas.Ternary.OppCross WittCarryAtlas.Ternary.halvingSeed ∧
    WittCarryAtlas.Ternary.depth WittCarryAtlas.Ternary.halvingSeed = 108 ∧
      WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ternary.halvingSeed = 180 ∧
        WittCarryAtlas.Ternary.lowSign WittCarryAtlas.Ternary.halvingSeed = 1 ∧
          WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D WittCarryAtlas.Ternary.halvingSeed) 544 1 ∧
            WittCarryAtlas.Ternary.J WittCarryAtlas.Ternary.halvingSeed = 4 ∧
              WittCarryAtlas.Ternary.discSign WittCarryAtlas.Ternary.halvingSeed = 1

WittCarryAtlas.Ternary.validReturns (ls : List (List (ZMod 3))) : Prop

WittCarryAtlas.Ternary.fromSeed (ls : List (List (ZMod 3))) : List (ZMod 3)

WittCarryAtlas.Ternary.discWeight (w : List (ZMod 3)) : ℚ

WittCarryAtlas.Ternary.fromSeed_snoc (ls : List (List (ZMod 3))) (l : List (ZMod 3)) :
  WittCarryAtlas.Ternary.fromSeed (ls ++ [l]) = WittCarryAtlas.Ternary.fromSeed ls ++ l

WittCarryAtlas.Ternary.validReturns_snoc {l : List (ZMod 3)} {ls : List (List (ZMod 3))} :
  WittCarryAtlas.Ternary.validReturns (ls ++ [l]) ↔
    WittCarryAtlas.Ternary.validReturns ls ∧ l ∈ WittCarryAtlas.Ternary.eightBlocks

WittCarryAtlas.Ternary.block_length {l : List (ZMod 3)} (hl : l ∈ WittCarryAtlas.Ternary.eightBlocks) : l.length = 6

WittCarryAtlas.Ternary.validReturns.family {ls : List (List (ZMod 3))} (hl : WittCarryAtlas.Ternary.validReturns ls) :
  have w := WittCarryAtlas.Ternary.fromSeed ls;
  have n := ls.length;
  WittCarryAtlas.Ternary.OppCross w ∧
    27 * WittCarryAtlas.Ternary.J w < 2 * WittCarryAtlas.Ternary.depth w ∧
      w.length = 9 + 6 * n ∧
        WittCarryAtlas.Ternary.depth w = 108 * 18 ^ n ∧
          WittCarryAtlas.Ternary.J w = 4 * 9 ^ n ∧
            WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.discSign w = (-1) ^ n

WittCarryAtlas.Ternary.validReturns.weight {ls : List (List (ZMod 3))} (hl : WittCarryAtlas.Ternary.validReturns ls) :
  WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.fromSeed ls) = 1 / (3 * 2 ^ ls.length)

WittCarryAtlas.Ternary.weight_tends_zero {ε : ℚ} (hε : 0 < ε) :
  ∃ N,
    ∀ (ls : List (List (ZMod 3))),
      WittCarryAtlas.Ternary.validReturns ls →
        N ≤ ls.length →
          0 < WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.fromSeed ls) ∧
            WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.fromSeed ls) < ε

WittCarryAtlas.Ternary.WordSet : Type

WittCarryAtlas.Ternary.extendBy (S T : WittCarryAtlas.Ternary.WordSet) : WittCarryAtlas.Ternary.WordSet

WittCarryAtlas.Ternary.halvingWords : ℕ → WittCarryAtlas.Ternary.WordSet

WittCarryAtlas.Ternary.mem_extendBy {w : List (ZMod 3)} {S T : WittCarryAtlas.Ternary.WordSet} :
  w ∈ WittCarryAtlas.Ternary.extendBy S T ↔ ∃ v ∈ S, ∃ l ∈ T, w = v ++ l

WittCarryAtlas.Ternary.mem_halvingWords {w : List (ZMod 3)} {n : ℕ} :
  w ∈ WittCarryAtlas.Ternary.halvingWords n ↔
    ∃ ls, WittCarryAtlas.Ternary.validReturns ls ∧ ls.length = n ∧ w = WittCarryAtlas.Ternary.fromSeed ls

WittCarryAtlas.Ternary.extendBy_card (S : WittCarryAtlas.Ternary.WordSet) {T : WittCarryAtlas.Ternary.WordSet}
  (ht : T ⊆ WittCarryAtlas.Ternary.eightBlocks) :
  Finset.card (WittCarryAtlas.Ternary.extendBy S T) = Finset.card S * Finset.card T

WittCarryAtlas.Ternary.halving_count (n : ℕ) : Finset.card (WittCarryAtlas.Ternary.halvingWords n) = 8 ^ n

WittCarryAtlas.Ternary.terminalUnits (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.returnSign (l : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.block_class {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.Crossing w)
  (hl : l ∈ WittCarryAtlas.Ternary.eightBlocks) :
  WittCarryAtlas.Ternary.terminalUnits (w ++ l) = WittCarryAtlas.Ternary.terminalUnits l ∧
    WittCarryAtlas.Ternary.lowSign (w ++ l) = WittCarryAtlas.Ternary.returnSign l

WittCarryAtlas.Ternary.halving_word {w : List (ZMod 3)} {n : ℕ} (hw : w ∈ WittCarryAtlas.Ternary.halvingWords n) :
  WittCarryAtlas.Ternary.OppCross w ∧
    w.length = 9 + 6 * n ∧
      WittCarryAtlas.Ternary.depth w = 108 * 18 ^ n ∧
        WittCarryAtlas.Ternary.J w = 4 * 9 ^ n ∧
          WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.discSign w = (-1) ^ n ∧
            WittCarryAtlas.Ternary.discWeight w = 1 / (3 * 2 ^ n)

WittCarryAtlas.Ternary.halving_filter (n : ℕ) (p : ℕ → ZMod 3 → Prop) [(r : ℕ) → (s : ZMod 3) → Decidable (p r s)] :
  {w ∈ WittCarryAtlas.Ternary.halvingWords (n + 1) |
        p (WittCarryAtlas.Ternary.terminalUnits w) (WittCarryAtlas.Ternary.lowSign w)}.card =
    8 ^ n *
      {l ∈ WittCarryAtlas.Ternary.eightBlocks |
          p (WittCarryAtlas.Ternary.terminalUnits l) (WittCarryAtlas.Ternary.returnSign l)}.card

WittCarryAtlas.Ternary.halving_runs {s : ℕ} (n : ℕ) (hr : s = 1 ∨ s = 2) :
  {w ∈ WittCarryAtlas.Ternary.halvingWords (n + 1) | WittCarryAtlas.Ternary.terminalUnits w = s}.card = 4 * 8 ^ n

WittCarryAtlas.Ternary.halving_signed {b : ZMod 3} {s : ℕ} (n : ℕ) (hr : s = 1 ∨ s = 2) (hb : b ≠ 0) :
  {w ∈ WittCarryAtlas.Ternary.halvingWords (n + 1) |
        WittCarryAtlas.Ternary.terminalUnits w = s ∧ WittCarryAtlas.Ternary.lowSign w = b}.card =
    2 * 8 ^ n

WittCarryAtlas.Ternary.At17 (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ternary.zz (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ternary.start17 (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.mid17 (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.source17 (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.end17 (w : List (ZMod 3)) (b : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.delta_two_window {w : List (ZMod 3)} {b : ZMod 3} {N : ℕ} (hb : b ≠ 0)
  (hn : N < 12 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.delta w b 2)
    (Polynomial.C b * WittCarryAtlas.Witt.A w ^ 6 - Polynomial.C b * WittCarryAtlas.Witt.A w ^ 10 -
      WittCarryAtlas.Witt.A w ^ 11)

WittCarryAtlas.Ternary.At17.zeros {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.zz w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.zz w) = WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.zz w) = WittCarryAtlas.Ternary.lowSign w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.zz w) = 5 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.At17.aux_zero {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ternary.zz w))
    (9 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.first_unit {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.start17 w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.start17 w b) = 2 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.start17 w b) = 4 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.At17.ghost_low {w : List (ZMod 3)} {N : ℕ} (hw : WittCarryAtlas.Ternary.At17 w)
  (hn : N < 12 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ternary.zz w) 3) 0

WittCarryAtlas.Ternary.At17.aux_start {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ternary.start17 w b) -
      (Polynomial.C b * z ^ 6 - Polynomial.C b * z ^ 10 + z ^ 11))
    (12 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.z_first {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w)) (WittCarryAtlas.Ternary.depth w)
    (WittCarryAtlas.Ternary.lowSign w)

WittCarryAtlas.Ternary.At17.j_van {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.zz w)) (5 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.start_A {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) :
  WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.start17 w b) =
    Polynomial.C b * WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w) ^ 2 +
      WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.zz w)

WittCarryAtlas.Ternary.At17.mid_A {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.mid17 w b) -
      (Polynomial.C b * z ^ 4 + z ^ 5 + z ^ 2 * WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.zz w) - z ^ 7))
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.mid_B {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.mid17 w b) -
      (Polynomial.C b * z ^ 6 + Polynomial.C b * z ^ 8 + z ^ 11 +
        WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.zz w) * z ^ 6))
    (12 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.middle {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ternary.mid17 w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.mid17 w b) = 4 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.mid17 w b) = 6 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.half_pair {w : List (ZMod 3)} {b : ZMod 3} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w)
  (he : 2 * WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.A (w ++ [b, b]) -
        (WittCarryAtlas.Witt.A w ^ 3 - Polynomial.C b * WittCarryAtlas.Witt.B w ^ 2 -
          WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Witt.B w))
      (3 * WittCarryAtlas.Ternary.secondDepth w) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (w ++ [b, b]) -
        (WittCarryAtlas.Witt.B w - Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2) ^ 3)
      (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.source_windows {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.source17 w b) -
        (-z ^ 15 + z ^ 17 - WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.zz w) * z ^ 12))
      (18 * WittCarryAtlas.Ternary.depth w) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.source17 w b) - Polynomial.C b * (z ^ 18 + z ^ 24))
      (27 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.source_orders {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.TwoSource (WittCarryAtlas.Ternary.source17 w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.source17 w b) = 15 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.source17 w b) = 18 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.source17 w b) = -WittCarryAtlas.Ternary.lowSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.source17 w b) = b

WittCarryAtlas.Ternary.At17.end_orders {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.end17 w b) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.end17 w b) = 54 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.end17 w b) = 90 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.end17 w b) = b ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.end17 w b) = -b

WittCarryAtlas.Ternary.shift17 (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.At17.move {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w) - WittCarryAtlas.Ternary.zeroA w)
    (3 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.shift_window {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.shift17 w -
      (WittCarryAtlas.Witt.B w ^ 3 + WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w) ^ 4 * WittCarryAtlas.Witt.B w))
    (6 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.shift_first {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.shift17 w) (3 * WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.At17.Q_window {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.sourceDiff (WittCarryAtlas.Ternary.source17 w b) b -
      Polynomial.C b *
        (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w) ^ 81 * WittCarryAtlas.Ternary.shift17 w ^ 3))
    (99 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.Q_first {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.sourceDiff (WittCarryAtlas.Ternary.source17 w b) b)
    (98 * WittCarryAtlas.Ternary.depth w) (b * WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ternary.At17.cancel_iff {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  ↑(294 * WittCarryAtlas.Ternary.depth w) <
      (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 w b)).trailingDegree ↔
    WittCarryAtlas.Ternary.lowSign w = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.R (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.excess17 (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Ternary.sign17 (w : List (ZMod 3)) : ZMod 3

WittCarryAtlas.Ternary.At17.base_power {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w ^ 17 - (z ^ 17 + z ^ 16 * WittCarryAtlas.Witt.B w))
    (18 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.Q_cube {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.sourceDiff (WittCarryAtlas.Ternary.source17 w b) b ^ 3 -
      Polynomial.C b * (z ^ 243 * WittCarryAtlas.Witt.B w ^ 27 + z ^ 279 * WittCarryAtlas.Witt.B w ^ 9))
    (297 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.mixed {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  have p := WittCarryAtlas.Ternary.source17 w b;
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B p ^ 12 * WittCarryAtlas.Ternary.zeroA p ^ 3 * WittCarryAtlas.Witt.A p *
        WittCarryAtlas.Witt.B p +
      Polynomial.C b * z ^ 279 * WittCarryAtlas.Witt.A p)
    (297 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.At17.reduction {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) :
  have z := WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.zz w);
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 w b) -
      Polynomial.C b * (z ^ 243 * WittCarryAtlas.Ternary.R w ^ 3 + z ^ 279 * WittCarryAtlas.Ternary.R w))
    (297 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.R_ne_zero (w : List (ZMod 3)) : WittCarryAtlas.Ternary.R w ≠ 0

WittCarryAtlas.Ternary.At17.R_edge {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.R w) (17 * WittCarryAtlas.Ternary.depth w) ∧
    (WittCarryAtlas.Ternary.R w).coeff (17 * WittCarryAtlas.Ternary.depth w) =
      WittCarryAtlas.Ternary.secondSign w - WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ternary.At17.R_first {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.R w)
    (17 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.excess17 w) (WittCarryAtlas.Ternary.sign17 w)

WittCarryAtlas.Ternary.First.read_R {w : List (ZMod 3)} {a : ZMod 3} {k : ℕ}
  (hf : WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.R w) (17 * WittCarryAtlas.Ternary.depth w + k) a) :
  WittCarryAtlas.Ternary.excess17 w = k ∧ WittCarryAtlas.Ternary.sign17 w = a

WittCarryAtlas.Ternary.At17.positive_iff {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  0 < WittCarryAtlas.Ternary.excess17 w ↔ WittCarryAtlas.Ternary.lowSign w = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.At17.survives {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0)
  (hr : WittCarryAtlas.Ternary.excess17 w < WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 w b))
      (294 * WittCarryAtlas.Ternary.depth w + 3 * WittCarryAtlas.Ternary.excess17 w)
      (b * WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.sign17 w) ∧
    WittCarryAtlas.Ternary.J (WittCarryAtlas.Ternary.end17 w b) =
      24 * WittCarryAtlas.Ternary.depth w + 3 * WittCarryAtlas.Ternary.excess17 w

WittCarryAtlas.Ternary.At17.endpoint {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0)
  (hr : WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.excess17 w) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 w b))
    (297 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.short17 : List (ZMod 3)

WittCarryAtlas.Ternary.seedP (i : ℕ) : ℤ

WittCarryAtlas.Ternary.seedH (i : ℕ) : ℤ

WittCarryAtlas.Ternary.shortX (i : ℕ) : ℤ

WittCarryAtlas.Ternary.checkX (i : Fin 22) : ↑(WittCarryAtlas.Ternary.shortX ↑i) = if 20 ≤ ↑i then 1 else 0

WittCarryAtlas.Ternary.short_data :
  WittCarryAtlas.Ternary.depth WittCarryAtlas.Ternary.short17 = 16 ∧
    WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ternary.short17 = 24 ∧
      ∀ i ≤ 21,
        (WittCarryAtlas.Witt.A WittCarryAtlas.Ternary.short17).coeff (i + 16) = ↑(WittCarryAtlas.Ternary.seedP i) ∧
          (WittCarryAtlas.Witt.B WittCarryAtlas.Ternary.short17).coeff (i + 24) = ↑(WittCarryAtlas.Ternary.seedH i)

WittCarryAtlas.Ternary.pivot17 : List (ZMod 3)

WittCarryAtlas.Ternary.seed_windows :
  WittCarryAtlas.Ternary.Safe WittCarryAtlas.Ternary.pivot17 ∧
    WittCarryAtlas.Ternary.Van
        (WittCarryAtlas.Witt.A WittCarryAtlas.Ternary.pivot17 - (Polynomial.X ^ 68 + Polynomial.X ^ 69)) 70 ∧
      WittCarryAtlas.Ternary.Van
        (WittCarryAtlas.Witt.B WittCarryAtlas.Ternary.pivot17 - (Polynomial.X ^ 72 - Polynomial.X ^ 81)) 82

WittCarryAtlas.Ternary.pivot_data :
  WittCarryAtlas.Ternary.EntryBase WittCarryAtlas.Ternary.pivot17 ∧
    WittCarryAtlas.Ternary.depth WittCarryAtlas.Ternary.pivot17 = 68 ∧
      WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ternary.pivot17 = 72 ∧
        WittCarryAtlas.Ternary.lowSign WittCarryAtlas.Ternary.pivot17 = 1 ∧
          WittCarryAtlas.Ternary.secondSign WittCarryAtlas.Ternary.pivot17 = 1 ∧
            WittCarryAtlas.Ternary.First
              (WittCarryAtlas.Witt.A WittCarryAtlas.Ternary.pivot17 ^ 18 -
                WittCarryAtlas.Witt.B WittCarryAtlas.Ternary.pivot17 ^ 17)
              1233 1

WittCarryAtlas.Ternary.EntryBase.weak_A {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.entryTwo w b c) - WittCarryAtlas.Witt.B w ^ 3)
    (4 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.weak_B {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.entryTwo w b c) -
      Polynomial.C (-b) * WittCarryAtlas.Ternary.zeroA w ^ 6)
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.EntryBase.enter17 {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (he : 17 * WittCarryAtlas.Ternary.secondDepth w = 18 * WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.At17 (WittCarryAtlas.Ternary.entryTwo w b c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.entryTwo w b c) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.entryTwo w b c) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.entryTwo w b c) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.entryTwo w b c) = -b

WittCarryAtlas.Ternary.EntryBase.pivot_R {w : List (ZMod 3)} {b c : ZMod 3} (hw : WittCarryAtlas.Ternary.EntryBase w)
  (he : 17 * WittCarryAtlas.Ternary.secondDepth w = 18 * WittCarryAtlas.Ternary.depth w) (hb : b ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.entryTwo w b c) -
      (Polynomial.C (-b) * WittCarryAtlas.Witt.A w ^ 54 - WittCarryAtlas.Witt.B w ^ 51))
    (48 * WittCarryAtlas.Ternary.secondDepth w + 4 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ternary.seed17 : List (ZMod 3)

WittCarryAtlas.Ternary.control17 : List (ZMod 3)

WittCarryAtlas.Ternary.seed17_data :
  WittCarryAtlas.Ternary.At17 WittCarryAtlas.Ternary.seed17 ∧
    WittCarryAtlas.Ternary.depth WittCarryAtlas.Ternary.seed17 = 216 ∧
      WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ternary.seed17 = 408 ∧
        WittCarryAtlas.Ternary.lowSign WittCarryAtlas.Ternary.seed17 = 1 ∧
          WittCarryAtlas.Ternary.secondSign WittCarryAtlas.Ternary.seed17 = 1 ∧
            WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.R WittCarryAtlas.Ternary.seed17) 3699 1 ∧
              WittCarryAtlas.Ternary.excess17 WittCarryAtlas.Ternary.seed17 = 27 ∧
                WittCarryAtlas.Ternary.sign17 WittCarryAtlas.Ternary.seed17 = 1

WittCarryAtlas.Ternary.control17_data :
  WittCarryAtlas.Ternary.At17 WittCarryAtlas.Ternary.control17 ∧
    WittCarryAtlas.Ternary.depth WittCarryAtlas.Ternary.control17 = 216 ∧
      WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ternary.control17 = 408 ∧
        WittCarryAtlas.Ternary.lowSign WittCarryAtlas.Ternary.control17 = 1 ∧
          WittCarryAtlas.Ternary.secondSign WittCarryAtlas.Ternary.control17 = -1 ∧
            WittCarryAtlas.Ternary.excess17 WittCarryAtlas.Ternary.control17 = 0 ∧
              WittCarryAtlas.Ternary.sign17 WittCarryAtlas.Ternary.control17 = 1

WittCarryAtlas.Ternary.signed_witness {b : ZMod 3} (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.seed17 b))
      63585 b ∧
    WittCarryAtlas.Ternary.J (WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.seed17 b) = 5265

WittCarryAtlas.Ternary.control_witness {b : ZMod 3} (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.First
      (WittCarryAtlas.Ternary.D (WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.control17 b)) 63504 b ∧
    WittCarryAtlas.Ternary.J (WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.control17 b) = 5184

WittCarryAtlas.Ternary.witness_digits :
  WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.seed17 (-1) =
      [1, 0, 2, 0, 2, 1, 1, 1, 0, 2, 1, 0, 0, 1, 2, 2, 2, 0, 2, 2] ∧
    WittCarryAtlas.Ternary.end17 WittCarryAtlas.Ternary.control17 (-1) =
      [1, 0, 2, 0, 2, 1, 1, 1, 0, 1, 1, 0, 0, 1, 2, 2, 2, 0, 2, 2]

WittCarryAtlas.Ternary.six17 (w : List (ZMod 3)) (b i : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Ternary.At17.pair_step {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.At17 (WittCarryAtlas.Ternary.unitPair w i c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.unitPair w i c) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.unitPair w i c) =
          3 * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.unitPair w i c) = WittCarryAtlas.Ternary.lowSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.unitPair w i c) =
            WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ternary.At17.pair_R {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hi : i ≠ 0)
  (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.unitPair w i c) - WittCarryAtlas.Ternary.R w ^ 3)
    (48 * WittCarryAtlas.Ternary.depth w + 2 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.At17.pair_exact {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hi : i ≠ 0) (hc : c ≠ 0) (hr : 27 * WittCarryAtlas.Ternary.excess17 w < 7 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.excess17 (WittCarryAtlas.Ternary.unitPair w i c) = 3 * WittCarryAtlas.Ternary.excess17 w ∧
    WittCarryAtlas.Ternary.sign17 (WittCarryAtlas.Ternary.unitPair w i c) = WittCarryAtlas.Ternary.sign17 w

WittCarryAtlas.Ternary.At17.six_step {w : List (ZMod 3)} {b i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.At17 (WittCarryAtlas.Ternary.six17 w b i) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.six17 w b i) = 18 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.six17 w b i) = 34 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.six17 w b i) = -b ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.six17 w b i) = -b

WittCarryAtlas.Ternary.At17.six_R {w : List (ZMod 3)} {b i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hb : b ≠ 0)
  (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.six17 w b i) -
      Polynomial.C (-b) * WittCarryAtlas.Ternary.R w ^ 9 *
        (WittCarryAtlas.Witt.B w ^ 9 + WittCarryAtlas.Witt.A w ^ 17) ^ 9)
    (288 * WittCarryAtlas.Ternary.depth w + 12 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.At17.six_exact {w : List (ZMod 3)} {b i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hb : b ≠ 0) (hi : i ≠ 0) (hs : WittCarryAtlas.Ternary.lowSign w = WittCarryAtlas.Ternary.secondSign w)
  (hr : 27 * WittCarryAtlas.Ternary.excess17 w < 14 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.excess17 (WittCarryAtlas.Ternary.six17 w b i) = 9 * WittCarryAtlas.Ternary.excess17 w ∧
    WittCarryAtlas.Ternary.sign17 (WittCarryAtlas.Ternary.six17 w b i) =
      b * WittCarryAtlas.Ternary.lowSign w * WittCarryAtlas.Ternary.sign17 w

WittCarryAtlas.Ternary.Move17 : Type

WittCarryAtlas.Ternary.digit17 (s : Bool) : ZMod 3

WittCarryAtlas.Ternary.block17 : WittCarryAtlas.Ternary.Move17 → List (ZMod 3)

WittCarryAtlas.Ternary.input17 (ls : List WittCarryAtlas.Ternary.Move17) : List (ZMod 3)

WittCarryAtlas.Ternary.halves17 (ls : List WittCarryAtlas.Ternary.Move17) : ℕ

WittCarryAtlas.Ternary.Run17 (w : List (ZMod 3)) (n : ℕ) : Prop

WittCarryAtlas.Ternary.Run17.small {w : List (ZMod 3)} {n : ℕ} (hw : WittCarryAtlas.Ternary.Run17 w n) :
  8 * WittCarryAtlas.Ternary.excess17 w ≤ WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ternary.Run17.pair {w : List (ZMod 3)} {c i : ZMod 3} {n : ℕ} (hw : WittCarryAtlas.Ternary.Run17 w n)
  (hi : i ≠ 0) (hc : c ≠ 0) : WittCarryAtlas.Ternary.Run17 (WittCarryAtlas.Ternary.unitPair w i c) n

WittCarryAtlas.Ternary.Run17.six {w : List (ZMod 3)} {b i : ZMod 3} {n : ℕ} (hw : WittCarryAtlas.Ternary.Run17 w n)
  (hb : b ≠ 0) (hi : i ≠ 0) : WittCarryAtlas.Ternary.Run17 (WittCarryAtlas.Ternary.six17 w b i) (n + 1)

WittCarryAtlas.Ternary.digit17_ne (s : Bool) : WittCarryAtlas.Ternary.digit17 s ≠ 0

WittCarryAtlas.Ternary.family17 (ls : List WittCarryAtlas.Ternary.Move17) :
  WittCarryAtlas.Ternary.Run17 (WittCarryAtlas.Ternary.input17 ls) (WittCarryAtlas.Ternary.halves17 ls)

WittCarryAtlas.Ternary.Run17.finish {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hw : WittCarryAtlas.Ternary.Run17 w n)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.OppCross (WittCarryAtlas.Ternary.end17 w b) ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.end17 w b) = b ∧
      WittCarryAtlas.Ternary.discSign (WittCarryAtlas.Ternary.end17 w b) = b * (-1) ^ n ∧
        WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.end17 w b) = 4 + 1 / (16 * 2 ^ n)

WittCarryAtlas.Ternary.weight_to_four {ε : ℚ} (hε : 0 < ε) :
  ∃ N,
    ∀ (ls : List WittCarryAtlas.Ternary.Move17),
      N ≤ WittCarryAtlas.Ternary.halves17 ls →
        ∀ (b : ZMod 3),
          b ≠ 0 →
            4 < WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.end17 (WittCarryAtlas.Ternary.input17 ls) b) ∧
              WittCarryAtlas.Ternary.discWeight (WittCarryAtlas.Ternary.end17 (WittCarryAtlas.Ternary.input17 ls) b) <
                4 + ε

WittCarryAtlas.Ternary.every_weight17 {b : ZMod 3} (n : ℕ) (hb : b ≠ 0) :
  ∃ w,
    WittCarryAtlas.Ternary.OppCross w ∧
      WittCarryAtlas.Ternary.lowSign w = b ∧
        WittCarryAtlas.Ternary.discSign w = b * (-1) ^ n ∧ WittCarryAtlas.Ternary.discWeight w = 4 + 1 / (16 * 2 ^ n)

WittCarryAtlas.Ternary.parse17 : Function.Injective (List.flatMap WittCarryAtlas.Ternary.block17)

WittCarryAtlas.Ternary.Plan17 (m : ℕ) : Type

WittCarryAtlas.Ternary.moves17 {m : ℕ} (p : WittCarryAtlas.Ternary.Plan17 m) : List WittCarryAtlas.Ternary.Move17

WittCarryAtlas.Ternary.moves17_inj {m : ℕ} : Function.Injective WittCarryAtlas.Ternary.moves17

WittCarryAtlas.Ternary.moves17_count {m : ℕ} (p : WittCarryAtlas.Ternary.Plan17 m) :
  WittCarryAtlas.Ternary.halves17 (WittCarryAtlas.Ternary.moves17 p) = p.1.card

WittCarryAtlas.Ternary.moves17_all (ls : List WittCarryAtlas.Ternary.Move17) :
  ∃ p, WittCarryAtlas.Ternary.moves17 p = ls

WittCarryAtlas.Ternary.input_length17 (ls : List WittCarryAtlas.Ternary.Move17) :
  (WittCarryAtlas.Ternary.input17 ls).length = 11 + 2 * ls.length + 4 * WittCarryAtlas.Ternary.halves17 ls

WittCarryAtlas.Ternary.entry17 {m : ℕ} (b : ZMod 3) (p : WittCarryAtlas.Ternary.Plan17 m) : List (ZMod 3)

WittCarryAtlas.Ternary.entry17_inj {m : ℕ} (b : ZMod 3) : Function.Injective (WittCarryAtlas.Ternary.entry17 b)

WittCarryAtlas.Ternary.entries17 (m n : ℕ) (b : ZMod 3) : Finset (List (ZMod 3))

WittCarryAtlas.Ternary.entries17_card (m n : ℕ) (b : ZMod 3) :
  (WittCarryAtlas.Ternary.entries17 m n b).card = m.choose n * 4 ^ m

WittCarryAtlas.Ternary.mem_entries17 {w : List (ZMod 3)} {b : ZMod 3} {n m : ℕ} :
  w ∈ WittCarryAtlas.Ternary.entries17 m n b ↔
    ∃ ls,
      ls.length = m ∧
        WittCarryAtlas.Ternary.halves17 ls = n ∧ w = WittCarryAtlas.Ternary.end17 (WittCarryAtlas.Ternary.input17 ls) b

WittCarryAtlas.Ternary.entries17_spec {w : List (ZMod 3)} {b : ZMod 3} {n m : ℕ} (hb : b ≠ 0)
  (hw : w ∈ WittCarryAtlas.Ternary.entries17 m n b) :
  WittCarryAtlas.Ternary.OppCross w ∧
    w.length = 20 + 2 * m + 4 * n ∧
      WittCarryAtlas.Ternary.lowSign w = b ∧
        WittCarryAtlas.Ternary.discSign w = b * (-1) ^ n ∧ WittCarryAtlas.Ternary.discWeight w = 4 + 1 / (16 * 2 ^ n)

WittCarryAtlas.Ternary.signed_count17 (m n : ℕ) :
  Disjoint (WittCarryAtlas.Ternary.entries17 m n 1) (WittCarryAtlas.Ternary.entries17 m n (-1)) ∧
    (WittCarryAtlas.Ternary.entries17 m n 1 ∪ WittCarryAtlas.Ternary.entries17 m n (-1)).card = 2 * (m.choose n * 4 ^ m)

WittCarryAtlas.Ternary.modA17 (x y : Polynomial (ZMod 3)) (i c : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.modB17 (x y : Polynomial (ZMod 3)) (i : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.At17.scale {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) :
  ∃ k, 0 < k ∧ WittCarryAtlas.Ternary.depth w = 9 * k ∧ WittCarryAtlas.Ternary.secondDepth w = 17 * k

WittCarryAtlas.Ternary.At17.sharp {w : List (ZMod 3)} {c i : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w) (hi : i ≠ 0)
  (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.unitPair w i c) -
        WittCarryAtlas.Ternary.modA17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) i c)
      ((9 * WittCarryAtlas.Ternary.depth w + 1) / 2) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.unitPair w i c) -
        WittCarryAtlas.Ternary.modB17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) i)
      (4 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ternary.model17 (x y : Polynomial (ZMod 3)) :
  List (ZMod 3 × ZMod 3) → Polynomial (ZMod 3) × Polynomial (ZMod 3)

WittCarryAtlas.Ternary.res17 (v : Polynomial (ZMod 3) × Polynomial (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.First.plus_high {a : ZMod 3} {n m : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hy : WittCarryAtlas.Ternary.Van y m) (hn : n < m) :
  WittCarryAtlas.Ternary.First (x + y) n a

WittCarryAtlas.Ternary.model17_step {a b : ZMod 3} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x (9 * k) a) (hy : WittCarryAtlas.Ternary.First y (17 * k) b) (hk : 0 < k)
  (i c : ZMod 3) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.modA17 x y i c) (9 * (3 * k)) a ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.modB17 x y i) (17 * (3 * k)) b

WittCarryAtlas.Ternary.derivative_modB17 (x y : Polynomial (ZMod 3)) (i : ZMod 3) :
  Polynomial.derivative (WittCarryAtlas.Ternary.modB17 x y i) = 0

WittCarryAtlas.Ternary.derivative_modA17 (x y : Polynomial (ZMod 3)) (i c : ZMod 3) :
  Polynomial.derivative (WittCarryAtlas.Ternary.modA17 x y i c) =
    (Polynomial.C i * Polynomial.C c * y * x + Polynomial.C (i - c) * x ^ 3) * Polynomial.derivative x +
      (Polynomial.C c * y - Polynomial.C i * Polynomial.C c * x ^ 2) * Polynomial.derivative y

WittCarryAtlas.Ternary.derivative_model_cube {y : Polynomial (ZMod 3)} (hy : Polynomial.derivative y = 0)
  (x : Polynomial (ZMod 3)) (i c : ZMod 3) :
  Polynomial.derivative (WittCarryAtlas.Ternary.modA17 x y i c) =
    (Polynomial.C i * Polynomial.C c * y * x + Polynomial.C (i - c) * x ^ 3) * Polynomial.derivative x

WittCarryAtlas.Ternary.derivative_res17 (x y : Polynomial (ZMod 3)) :
  Polynomial.derivative (y ^ 9 - x ^ 17) = x ^ 16 * Polynomial.derivative x

WittCarryAtlas.Ternary.derivative_obstruct {a : ZMod 3} {n : ℕ} {x : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First (Polynomial.derivative x) n a) : x.coeff (n + 1) ≠ 0 ∧ x.trailingDegree ≤ ↑(n + 1)

WittCarryAtlas.Ternary.Primitive17 (v : Polynomial (ZMod 3) × Polynomial (ZMod 3)) (k g : ℕ) : Prop

WittCarryAtlas.Ternary.Primitive17.step {c i : ZMod 3} {k : ℕ} {x y : Polynomial (ZMod 3)} {g : ℕ}
  (h : WittCarryAtlas.Ternary.Primitive17 (x, y) k g) (hk : 0 < k) (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Primitive17 (WittCarryAtlas.Ternary.modA17 x y i c, WittCarryAtlas.Ternary.modB17 x y i)
    (3 * k) g

WittCarryAtlas.Ternary.Primitive17.iterate {k : ℕ} {x y : Polynomial (ZMod 3)} {ds : List (ZMod 3 × ZMod 3)} {g : ℕ}
  (h : WittCarryAtlas.Ternary.Primitive17 (x, y) k g) (hk : 0 < k) (hd : WittCarryAtlas.Ternary.validSteps ds) :
  WittCarryAtlas.Ternary.Primitive17 (WittCarryAtlas.Ternary.model17 x y ds) (3 ^ ds.length * k) g

WittCarryAtlas.Ternary.Primitive17.orders {k g : ℕ} {v : Polynomial (ZMod 3) × Polynomial (ZMod 3)}
  (hv : WittCarryAtlas.Ternary.Primitive17 v k g) :
  WittCarryAtlas.HasOrder (Polynomial.derivative v.1) (13 * k - g) ∧
    WittCarryAtlas.HasOrder (Polynomial.derivative (WittCarryAtlas.Ternary.res17 v)) (157 * k - g) ∧
      (WittCarryAtlas.Ternary.res17 v).coeff (157 * k - g + 1) ≠ 0 ∧
        (WittCarryAtlas.Ternary.res17 v).trailingDegree ≤ ↑(157 * k - g + 1)

WittCarryAtlas.Ternary.first_X17 (n : ℕ) : WittCarryAtlas.Ternary.First (Polynomial.X ^ n) n 1

WittCarryAtlas.Ternary.primitive_start {a b c : ZMod 3} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x 9 a) (hy : WittCarryAtlas.Ternary.First y 17 b) (i : ZMod 3) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Primitive17 (WittCarryAtlas.Ternary.modA17 x y i c, WittCarryAtlas.Ternary.modB17 x y i) 3 6

WittCarryAtlas.Ternary.model17_positive {a b : ZMod 3} {x y : Polynomial (ZMod 3)} {ds : List (ZMod 3 × ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x 9 a) (hy : WittCarryAtlas.Ternary.First y 17 b)
  (hd : WittCarryAtlas.Ternary.validSteps ds) (hn : ds ≠ []) :
  WittCarryAtlas.Ternary.Primitive17 (WittCarryAtlas.Ternary.model17 x y ds) (3 ^ ds.length) 6

WittCarryAtlas.Ternary.model17_exact {ds : List (ZMod 3 × ZMod 3)} (hd : WittCarryAtlas.Ternary.validSteps ds)
  (hn : ds ≠ []) :
  have v := WittCarryAtlas.Ternary.model17 (Polynomial.X ^ 9) (Polynomial.X ^ 17) ds;
  WittCarryAtlas.HasOrder (Polynomial.derivative v.1) (13 * 3 ^ ds.length - 6) ∧
    WittCarryAtlas.HasOrder (Polynomial.derivative (WittCarryAtlas.Ternary.res17 v)) (157 * 3 ^ ds.length - 6) ∧
      (WittCarryAtlas.Ternary.res17 v).coeff (157 * 3 ^ ds.length - 5) ≠ 0 ∧
        (WittCarryAtlas.Ternary.res17 v).trailingDegree ≤ ↑(157 * 3 ^ ds.length - 5)

WittCarryAtlas.Ternary.First.factor17 {a : ZMod 3} {n : ℕ} {x : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) : ∃ f, x = Polynomial.X ^ n * f ∧ f.coeff 0 = a

WittCarryAtlas.Ternary.First.subst17 {a b : ZMod 3} {n k : ℕ} {x t : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (ht : WittCarryAtlas.Ternary.First t k b) (hk : 0 < k) :
  WittCarryAtlas.Ternary.First (x.comp t) (n * k) (b ^ n * a)

WittCarryAtlas.Ternary.First.cancel17 {a : ZMod 3} {n m : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hv : WittCarryAtlas.Ternary.Van (x * y) (n + m)) :
  WittCarryAtlas.Ternary.Van y m

WittCarryAtlas.Ternary.First.divide17 {a b : ZMod 3} {n k : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x n a) (hy : WittCarryAtlas.Ternary.First y (n + k) b) (m : ℕ) :
  ∃ t, WittCarryAtlas.Ternary.First t k (b * a⁻¹) ∧ WittCarryAtlas.Ternary.Van (t * x - y) (n + k + m)

WittCarryAtlas.Ternary.parameter17 {a b : ZMod 3} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x (9 * k) a) (hy : WittCarryAtlas.Ternary.First y (17 * k) b)
  (hr : WittCarryAtlas.Ternary.Van (y ^ 9 - x ^ 17) (157 * k)) :
  ∃ t u,
    WittCarryAtlas.Ternary.First t k u ∧
      WittCarryAtlas.Ternary.Van (x - t ^ 9) (13 * k) ∧ WittCarryAtlas.Ternary.Van (y - t ^ 17) (22 * k)

WittCarryAtlas.Ternary.pairs17 (w : List (ZMod 3)) : List (ZMod 3 × ZMod 3) → List (ZMod 3)

WittCarryAtlas.Ternary.pairs17_all {l : List (ZMod 3)} (hl : WittCarryAtlas.Ternary.posEven l.length) (hu : 0 ∉ l)
  (w : List (ZMod 3)) :
  ∃ ds, WittCarryAtlas.Ternary.validSteps ds ∧ ds ≠ [] ∧ w ++ l = WittCarryAtlas.Ternary.pairs17 w ds

WittCarryAtlas.Ternary.Tracks17 (w : List (ZMod 3)) (x y : Polynomial (ZMod 3)) (k : ℕ) : Prop

WittCarryAtlas.Ternary.Tracks17.bounds {w : List (ZMod 3)} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Tracks17 w x y k) :
  WittCarryAtlas.Ternary.secondDepth w = 17 * k ∧
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A w) (9 * k) ∧
      WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B w) (17 * k) ∧
        WittCarryAtlas.Ternary.Van x (9 * k) ∧ WittCarryAtlas.Ternary.Van y (17 * k)

WittCarryAtlas.Ternary.Tracks17.step {w : List (ZMod 3)} {c i : ZMod 3} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Tracks17 w x y k) (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Tracks17 (WittCarryAtlas.Ternary.unitPair w i c) (WittCarryAtlas.Ternary.modA17 x y i c)
    (WittCarryAtlas.Ternary.modB17 x y i) (3 * k)

WittCarryAtlas.Ternary.Tracks17.residual {w : List (ZMod 3)} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Tracks17 w x y k) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.R w - (y ^ 9 - x ^ 17)) (157 * k)

WittCarryAtlas.Ternary.Tracks17.iterate {w : List (ZMod 3)} {k : ℕ} {x y t : Polynomial (ZMod 3)}
  {ds : List (ZMod 3 × ZMod 3)} (h : WittCarryAtlas.Ternary.Tracks17 w (x.comp t) (y.comp t) k)
  (hd : WittCarryAtlas.Ternary.validSteps ds) :
  WittCarryAtlas.Ternary.Tracks17 (WittCarryAtlas.Ternary.pairs17 w ds)
    ((WittCarryAtlas.Ternary.model17 x y ds).1.comp t) ((WittCarryAtlas.Ternary.model17 x y ds).2.comp t)
    (3 ^ ds.length * k)

WittCarryAtlas.Ternary.Tracks17.detect {w : List (ZMod 3)} {b : ZMod 3} {n m k : ℕ} {x y t : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Tracks17 w (x.comp t) (y.comp t) k) (ht : WittCarryAtlas.Ternary.First t m b) (hm : 0 < m)
  (hf : (y ^ 9 - x ^ 17).coeff n ≠ 0) (hn : n * m < 157 * k) : (WittCarryAtlas.Ternary.R w).natTrailingDegree ≤ n * m

WittCarryAtlas.Ternary.At17.isolated_pairs {w : List (ZMod 3)} {ds : List (ZMod 3 × ZMod 3)}
  (hw : WittCarryAtlas.Ternary.At17 w)
  (hr : 157 * WittCarryAtlas.Ternary.depth w ≤ 9 * (WittCarryAtlas.Ternary.R w).natTrailingDegree)
  (hd : WittCarryAtlas.Ternary.validSteps ds) (hn : ds ≠ []) :
  WittCarryAtlas.Ternary.At17 (WittCarryAtlas.Ternary.pairs17 w ds) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds) =
        3 ^ ds.length * WittCarryAtlas.Ternary.depth w ∧
      9 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree +
          5 * WittCarryAtlas.Ternary.depth w ≤
        157 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds)

WittCarryAtlas.Ternary.At17.isolation {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w)
  (hr : 157 * WittCarryAtlas.Ternary.depth w ≤ 9 * (WittCarryAtlas.Ternary.R w).natTrailingDegree)
  (hl : WittCarryAtlas.Ternary.posEven l.length) (hu : 0 ∉ l) :
  WittCarryAtlas.Ternary.At17 (w ++ l) ∧
    9 * (WittCarryAtlas.Ternary.R (w ++ l)).natTrailingDegree < 157 * WittCarryAtlas.Ternary.depth (w ++ l)

WittCarryAtlas.Ternary.At17.no_second_failure {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w)
  (hr : 18 * WittCarryAtlas.Ternary.depth w ≤ (WittCarryAtlas.Ternary.R w).natTrailingDegree)
  (hl : WittCarryAtlas.Ternary.posEven l.length) (hu : 0 ∉ l) :
  (WittCarryAtlas.Ternary.R (w ++ l)).natTrailingDegree < 18 * WittCarryAtlas.Ternary.depth (w ++ l)

WittCarryAtlas.Ternary.At17.run_parity {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w) (hu : 0 ∉ l)
  (he : 9 * WittCarryAtlas.Ternary.secondDepth (w ++ l) = 17 * WittCarryAtlas.Ternary.depth (w ++ l)) : l.length % 2 = 0

WittCarryAtlas.Ternary.At17.run_isolation {w l : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.At17 w)
  (hr : 157 * WittCarryAtlas.Ternary.depth w ≤ 9 * (WittCarryAtlas.Ternary.R w).natTrailingDegree) (hn : l ≠ [])
  (hu : 0 ∉ l) (he : 9 * WittCarryAtlas.Ternary.secondDepth (w ++ l) = 17 * WittCarryAtlas.Ternary.depth (w ++ l)) :
  9 * (WittCarryAtlas.Ternary.R (w ++ l)).natTrailingDegree < 157 * WittCarryAtlas.Ternary.depth (w ++ l)

WittCarryAtlas.Ternary.State17 : Type

WittCarryAtlas.Ternary.update17 (i c : ZMod 3) (v : WittCarryAtlas.Ternary.State17) : WittCarryAtlas.Ternary.State17

WittCarryAtlas.Ternary.bracket17 (x y : Polynomial (ZMod 3)) (v : WittCarryAtlas.Ternary.State17) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.num17 (x y : Polynomial (ZMod 3)) (v : WittCarryAtlas.Ternary.State17) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.num17_factor (x y : Polynomial (ZMod 3)) (v : WittCarryAtlas.Ternary.State17) :
  WittCarryAtlas.Ternary.num17 x y v = y ^ 27 * WittCarryAtlas.Ternary.bracket17 x y v - x ^ 54

WittCarryAtlas.Ternary.bracket17_transport {c i : ZMod 3} {k : ℕ} {x y z t : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.Van x (9 * k)) (hy : WittCarryAtlas.Ternary.Van y (17 * k))
  (hz : WittCarryAtlas.Ternary.Van (z - WittCarryAtlas.Ternary.modA17 x y i c) (40 * k))
  (ht : WittCarryAtlas.Ternary.Van (t - WittCarryAtlas.Ternary.modB17 x y i) (68 * k))
  (hz' : WittCarryAtlas.Ternary.Van (z - x ^ 3) (34 * k)) (ht' : WittCarryAtlas.Ternary.Van (t - y ^ 3) (54 * k))
  (hi : i ≠ 0) (v : WittCarryAtlas.Ternary.State17) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.bracket17 z t (WittCarryAtlas.Ternary.update17 i c v) -
      WittCarryAtlas.Ternary.bracket17 x y v ^ 3)
    (112 * k)

WittCarryAtlas.Ternary.At17.num_transport {w : List (ZMod 3)} {c i : ZMod 3} {k : ℕ}
  (hw : WittCarryAtlas.Ternary.At17 w) (hd : WittCarryAtlas.Ternary.depth w = 9 * k) (hi : i ≠ 0) (hc : c ≠ 0)
  (v : WittCarryAtlas.Ternary.State17) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.unitPair w i c))
        (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.unitPair w i c)) (WittCarryAtlas.Ternary.update17 i c v) -
      WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) v ^ 3)
    (1489 * k)

WittCarryAtlas.Ternary.Pivots17 (w : List (ZMod 3)) (k : ℕ) (v : WittCarryAtlas.Ternary.State17) : Prop

WittCarryAtlas.Ternary.At17.pivots {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ternary.At17 w)
  (hd : WittCarryAtlas.Ternary.depth w = 9 * k) : ∃! v, WittCarryAtlas.Ternary.Pivots17 w k v

WittCarryAtlas.Ternary.At17.pivot_update {w : List (ZMod 3)} {c i : ZMod 3} {k : ℕ} (hw : WittCarryAtlas.Ternary.At17 w)
  (hd : WittCarryAtlas.Ternary.depth w = 9 * k) (hi : i ≠ 0) (hc : c ≠ 0) (v : WittCarryAtlas.Ternary.State17) :
  WittCarryAtlas.Ternary.Pivots17 (WittCarryAtlas.Ternary.unitPair w i c) (3 * k)
      (WittCarryAtlas.Ternary.update17 i c v) ↔
    WittCarryAtlas.Ternary.Pivots17 w k v

WittCarryAtlas.Ternary.At17.num_first {w : List (ZMod 3)} {a c i : ZMod 3} {n k : ℕ}
  (hw : WittCarryAtlas.Ternary.At17 w) (hd : WittCarryAtlas.Ternary.depth w = 9 * k) (hi : i ≠ 0) (hc : c ≠ 0)
  {v : WittCarryAtlas.Ternary.State17}
  (hf :
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) v) n
      a)
  (hn : 3 * n < 1489 * k) :
  WittCarryAtlas.Ternary.First
    (WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A (WittCarryAtlas.Ternary.unitPair w i c))
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Ternary.unitPair w i c)) (WittCarryAtlas.Ternary.update17 i c v))
    (3 * n) a

WittCarryAtlas.Ternary.At17.pivot_bound {w : List (ZMod 3)} {a : ZMod 3} {n k : ℕ} (hw : WittCarryAtlas.Ternary.At17 w)
  (hd : WittCarryAtlas.Ternary.depth w = 9 * k) {v : WittCarryAtlas.Ternary.State17}
  (hp : WittCarryAtlas.Ternary.Pivots17 w k v)
  (hf :
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) v) n
      a) :
  27 * k + 3 * (WittCarryAtlas.Ternary.R w).natTrailingDegree ≤ n

WittCarryAtlas.Ternary.At17.short_run {w : List (ZMod 3)} {a : ZMod 3} {n k : ℕ} {ds : List (ZMod 3 × ZMod 3)}
  (hw : WittCarryAtlas.Ternary.At17 w) (hd : WittCarryAtlas.Ternary.depth w = 9 * k)
  {v : WittCarryAtlas.Ternary.State17} (hp : WittCarryAtlas.Ternary.Pivots17 w k v)
  (hf :
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.num17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) v) n
      a)
  (hn : 3 * n < 1489 * k) (hs : WittCarryAtlas.Ternary.validSteps ds) :
  81 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree <
    1408 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds)

WittCarryAtlas.Ternary.update17_bijective (i c : ZMod 3) : Function.Bijective (WittCarryAtlas.Ternary.update17 i c)

WittCarryAtlas.Ternary.near17 (u v : WittCarryAtlas.Ternary.State17) : ℕ → Bool

WittCarryAtlas.Ternary.near17_step (u v : WittCarryAtlas.Ternary.State17) (n : ℕ) :
  WittCarryAtlas.Ternary.near17 u v (n + 1) = true ↔
    u = v ∨ ∃ i c, i ≠ 0 ∧ c ≠ 0 ∧ WittCarryAtlas.Ternary.near17 (WittCarryAtlas.Ternary.update17 i c u) v n = true

WittCarryAtlas.Ternary.diameter17 :
  Fintype.card WittCarryAtlas.Ternary.State17 = 27 ∧
    (∀ (u v : WittCarryAtlas.Ternary.State17), WittCarryAtlas.Ternary.near17 u v 4 = true) ∧
      WittCarryAtlas.Ternary.near17 (0, 2, 0) (0, 0, 0) 3 = false

WittCarryAtlas.Ternary.fine17 (x y : Polynomial (ZMod 3)) (p q : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.startFine17 (p q : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Ternary.fine_parameter {a b : ZMod 3} {k : ℕ} {x y : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x (9 * k) a) (hy : WittCarryAtlas.Ternary.First y (17 * k) b)
  (hr : WittCarryAtlas.Ternary.Van ((y ^ 9 - x ^ 17) ^ 3) (466 * k)) :
  ∃ t u,
    WittCarryAtlas.Ternary.First t k u ∧
      WittCarryAtlas.Ternary.Van (x ^ 3 - t ^ 27) (34 * k) ∧ WittCarryAtlas.Ternary.Van (y - t ^ 17) (22 * k)

WittCarryAtlas.Ternary.fine_window {a u : ZMod 3} {k : ℕ} {x y t : Polynomial (ZMod 3)}
  (hx : WittCarryAtlas.Ternary.First x (9 * k) a) (ht : WittCarryAtlas.Ternary.First t k u)
  (ha : WittCarryAtlas.Ternary.Van (x ^ 3 - t ^ 27) (34 * k)) (hb : WittCarryAtlas.Ternary.Van (y - t ^ 17) (22 * k))
  (p q : ZMod 3) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.fine17 x y p q - t ^ 459 * (x ^ 3 - (WittCarryAtlas.Ternary.startFine17 p q).comp t))
    (498 * k)

WittCarryAtlas.Ternary.Error17 (x : Polynomial (ZMod 3)) (n m : ℕ) : Prop

WittCarryAtlas.Ternary.Error17.transfer {n j m : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.Error17 x n m) (hv : WittCarryAtlas.Ternary.Van (y - x) j) (hj : n ≤ j)
  (hs : n < m → n < j) : WittCarryAtlas.Ternary.Error17 y n m

WittCarryAtlas.Ternary.Error17.cube {n m : ℕ} {x : Polynomial (ZMod 3)} (h : WittCarryAtlas.Ternary.Error17 x n m) :
  WittCarryAtlas.Ternary.Error17 (x ^ 3) (3 * n) (3 * m)

WittCarryAtlas.Ternary.FineTrack (w : List (ZMod 3)) (x y : Polynomial (ZMod 3)) (k j : ℕ) : Prop

WittCarryAtlas.Ternary.FineTrack.step {w : List (ZMod 3)} {c i : ZMod 3} {j k : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.FineTrack w x y k j) (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.FineTrack (WittCarryAtlas.Ternary.unitPair w i c) (WittCarryAtlas.Ternary.modA17 x y i c)
    (WittCarryAtlas.Ternary.modB17 x y i) (3 * k) (3 * j)

WittCarryAtlas.Ternary.FineTrack.iterate {w : List (ZMod 3)} {j k : ℕ} {x y t : Polynomial (ZMod 3)}
  {ds : List (ZMod 3 × ZMod 3)} (h : WittCarryAtlas.Ternary.FineTrack w (x.comp t) (y.comp t) k j)
  (hd : WittCarryAtlas.Ternary.validSteps ds) :
  WittCarryAtlas.Ternary.FineTrack (WittCarryAtlas.Ternary.pairs17 w ds)
    ((WittCarryAtlas.Ternary.model17 x y ds).1.comp t) ((WittCarryAtlas.Ternary.model17 x y ds).2.comp t)
    (3 ^ ds.length * k) (3 ^ ds.length * j)

WittCarryAtlas.Ternary.FineTrack.residual {w : List (ZMod 3)} {j k : ℕ} {x y : Polynomial (ZMod 3)}
  (h : WittCarryAtlas.Ternary.FineTrack w x y k j) :
  WittCarryAtlas.Ternary.Error17 (WittCarryAtlas.Ternary.R w ^ 3 - (y ^ 9 - x ^ 17)) (459 * k + j) (471 * k)

WittCarryAtlas.Ternary.At17.fine_track {w : List (ZMod 3)} {j k : ℕ} {p q : ZMod 3} (hw : WittCarryAtlas.Ternary.At17 w)
  (hd : WittCarryAtlas.Ternary.depth w = 9 * k)
  (hr : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.R w ^ 3) (466 * k)) (hj : 0 < j) (hl : j ≤ 12 * k)
  (hf :
    WittCarryAtlas.Ternary.Error17
      (WittCarryAtlas.Ternary.fine17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) p q) (486 * k + j) (498 * k)) :
  ∃ t u,
    WittCarryAtlas.Ternary.First t k u ∧
      WittCarryAtlas.Ternary.FineTrack w ((WittCarryAtlas.Ternary.startFine17 p q).comp t) ((Polynomial.X ^ 51).comp t)
        k j

WittCarryAtlas.Ternary.primitive_fine {p : ZMod 3} (hp : p ≠ 0) (q : ZMod 3) :
  WittCarryAtlas.Ternary.Primitive17 (WittCarryAtlas.Ternary.startFine17 p q, Polynomial.X ^ 51) 3 6

WittCarryAtlas.Ternary.model17_cube (x y : Polynomial (ZMod 3)) (ds : List (ZMod 3 × ZMod 3)) :
  WittCarryAtlas.Ternary.model17 (x ^ 3) (y ^ 3) ds =
    ((WittCarryAtlas.Ternary.model17 x y ds).1 ^ 3, (WittCarryAtlas.Ternary.model17 x y ds).2 ^ 3)

WittCarryAtlas.Ternary.res17_cube (x y : Polynomial (ZMod 3)) (ds : List (ZMod 3 × ZMod 3)) :
  WittCarryAtlas.Ternary.res17 (WittCarryAtlas.Ternary.model17 (x ^ 3) (y ^ 3) ds) =
    WittCarryAtlas.Ternary.res17 (WittCarryAtlas.Ternary.model17 x y ds) ^ 3

WittCarryAtlas.Ternary.fine_survives {ds : List (ZMod 3 × ZMod 3)} {p q : ZMod 3}
  (hd : WittCarryAtlas.Ternary.validSteps ds) (h : ds ≠ [] ∨ p ≠ 0 ∨ q ≠ 0) :
  ∃ n < 471 * 3 ^ ds.length,
    (WittCarryAtlas.Ternary.res17
            (WittCarryAtlas.Ternary.model17 (WittCarryAtlas.Ternary.startFine17 p q) (Polynomial.X ^ 51) ds)).coeff
        n ≠
      0

WittCarryAtlas.Ternary.Error17.nonmultiple {w : List (ZMod 3)} {u : ZMod 3} {n m k : ℕ} {x t : Polynomial (ZMod 3)}
  (ht : WittCarryAtlas.Ternary.First t k u) (hk : 0 < k)
  (he : WittCarryAtlas.Ternary.Error17 (WittCarryAtlas.Ternary.R w ^ 3 - x.comp t) n m) (hn : n < m) (hd : ¬k ∣ n) :
  3 * (WittCarryAtlas.Ternary.R w).natTrailingDegree ≤ n

WittCarryAtlas.Ternary.Error17.detect {w : List (ZMod 3)} {u : ZMod 3} {n m k : ℕ} {x t : Polynomial (ZMod 3)}
  (ht : WittCarryAtlas.Ternary.First t k u) (hk : 0 < k)
  (he : WittCarryAtlas.Ternary.Error17 (WittCarryAtlas.Ternary.R w ^ 3 - x.comp t) m m) (hc : x.coeff n ≠ 0)
  (hn : n * k < m) : 3 * (WittCarryAtlas.Ternary.R w).natTrailingDegree < m

WittCarryAtlas.Ternary.At17.fine_error {w : List (ZMod 3)} {j k : ℕ} {ds : List (ZMod 3 × ZMod 3)} {p q : ZMod 3}
  (hw : WittCarryAtlas.Ternary.At17 w) (hd : WittCarryAtlas.Ternary.depth w = 9 * k)
  (hr : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.R w ^ 3) (466 * k)) (hj : 0 < j) (hl : j < 12 * k)
  (hf :
    WittCarryAtlas.HasOrder (WittCarryAtlas.Ternary.fine17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) p q)
      (486 * k + j))
  (hn : ∀ (n : ℕ), ¬k ∣ 3 ^ n * j) (hs : WittCarryAtlas.Ternary.validSteps ds) :
  3 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree ≤
      3 ^ ds.length * (459 * k + j) ∧
    9 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree <
      157 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds)

WittCarryAtlas.Ternary.At17.fine_complete {w : List (ZMod 3)} {k : ℕ} {ds : List (ZMod 3 × ZMod 3)} {p q : ZMod 3}
  (hw : WittCarryAtlas.Ternary.At17 w) (hd : WittCarryAtlas.Ternary.depth w = 9 * k)
  (hr : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.R w ^ 3) (466 * k))
  (hf :
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.fine17 (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) p q)
      (498 * k))
  (hs : WittCarryAtlas.Ternary.validSteps ds) (hn : ds ≠ [] ∨ p ≠ 0 ∨ q ≠ 0) :
  9 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree <
    157 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds)

WittCarryAtlas.Ternary.At17.low_run {w : List (ZMod 3)} {ds : List (ZMod 3 × ZMod 3)}
  (hw : WittCarryAtlas.Ternary.At17 w)
  (hl : 27 * WittCarryAtlas.Ternary.excess17 w < 7 * WittCarryAtlas.Ternary.depth w)
  (hs : WittCarryAtlas.Ternary.validSteps ds) :
  WittCarryAtlas.Ternary.excess17 (WittCarryAtlas.Ternary.pairs17 w ds) =
      3 ^ ds.length * WittCarryAtlas.Ternary.excess17 w ∧
    9 * (WittCarryAtlas.Ternary.R (WittCarryAtlas.Ternary.pairs17 w ds)).natTrailingDegree <
      157 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.pairs17 w ds)

WittCarryAtlas.Witt.doubling_gap {p r : ℕ} (hp : 5 ≤ p) (hr : 0 < r) : 2 ^ (r + 1) < p ^ r

WittCarryAtlas.Witt.valuation_odd {p s k : ℕ} (h : 5 ≤ p) (hk : 0 < k) (ht : k ≤ 2 ^ (2 * s + 1 + 1)) :
  Nat.log p (k - 1) + padicValNat p k < 2 * s + 1

WittCarryAtlas.Witt.valuation_even {p s k : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (hs : 0 < s) (hk : 0 < k)
  (ht : k ≤ 2 ^ (2 * s + 1)) : Nat.log p (k - 1) + padicValNat p k < 2 * s

WittCarryAtlas.Witt.valuation_budget {p r k : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (hr : 0 < r) (hk : 0 < k)
  (ht : k ≤ 2 ^ (r + 1)) : Nat.log p (k - 1) + padicValNat p k < r

WittCarryAtlas.Witt.product_not_dvd {p r k j : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (hr : 0 < r)
  (ht : k ≤ 2 ^ (r + 1)) (hj : 0 < j) (hk : j < k) : ¬p ^ r ∣ j * k

WittCarryAtlas.Witt.carryF_scalar (p r : ℕ) (b : ℤ) :
  WittCarryAtlas.Witt.carryF p r (Polynomial.C b) Polynomial.X =
    Polynomial.C (↑p ^ r)⁻¹ * ((Polynomial.X + Polynomial.C ↑b) ^ p ^ r - Polynomial.C (↑b ^ p ^ r))

WittCarryAtlas.Witt.scalar_constant (p r : ℕ) (b : ℤ) :
  (WittCarryAtlas.Witt.carryF p r (Polynomial.C b) Polynomial.X).coeff 0 = 0

WittCarryAtlas.Witt.scalar_choose {p : ℕ} [hp : Fact (Nat.Prime p)] {k r : ℕ} (b : ℤ) (hk : 0 < k) :
  (WittCarryAtlas.Witt.carryF p r (Polynomial.C b) Polynomial.X).coeff k =
    ↑b ^ (p ^ r - k) / ↑k * ↑((p ^ r - 1).choose (k - 1))

WittCarryAtlas.Witt.unit_power_gap {p : ℕ} [hp : Fact (Nat.Prime p)] {k r : ℕ} {b : ℤ} (hb : ↑b ≠ 0) (ht : k ≤ p ^ r) :
  ↑p ^ (r + 1) ∣ b ^ (p ^ (r + 1) - k) - b ^ (p ^ r - k)

WittCarryAtlas.Witt.product_precision {p : ℕ} [hp : Fact (Nat.Prime p)] {k r j : ℕ} (h : 5 ≤ p) (hr : 0 < r)
  (ht : k ≤ 2 ^ (r + 1)) (hj : r ≤ j) :
  ∃ z ∈ WittCarryAtlas.Witt.integralAt p, WittCarryAtlas.Ternary.scalarProduct (p ^ j) k = 1 + ↑p * ↑k * z

WittCarryAtlas.Witt.scalar_approx {p : ℕ} [hp : Fact (Nat.Prime p)] {k r j : ℕ} (b : ℤ) (h : 5 ≤ p) (hr : 0 < r)
  (hk : 0 < k) (ht : k ≤ 2 ^ (r + 1)) (hj : r ≤ j) :
  (WittCarryAtlas.Witt.carryF p j (Polynomial.C b) Polynomial.X).coeff k - ↑b ^ (p ^ j - k) * (-1) ^ (k - 1) / ↑k ∈
    WittCarryAtlas.Witt.negligible p

WittCarryAtlas.Witt.scalar_unit {p : ℕ} [hp : Fact (Nat.Prime p)] {k r : ℕ} {b : ℤ} (hb : ↑b ≠ 0) (h : 5 ≤ p)
  (hr : 0 < r) (hk : 0 < k) (ht : k ≤ 2 ^ (r + 1)) :
  (WittCarryAtlas.Witt.carryF p (r + 1) (Polynomial.C b) Polynomial.X).coeff k -
      (WittCarryAtlas.Witt.carryF p r (Polynomial.C b) Polynomial.X).coeff k ∈
    WittCarryAtlas.Witt.negligible p

WittCarryAtlas.Witt.scalar_zero {p : ℕ} [hp : Fact (Nat.Prime p)] {k r : ℕ} (h : 5 ≤ p) (hr : 0 < r)
  (ht : k ≤ 2 ^ (r + 1)) : (WittCarryAtlas.Witt.carryF p r (Polynomial.C 0) Polynomial.X).coeff k = 0

WittCarryAtlas.Witt.scalar_window {p : ℕ} [hp : Fact (Nat.Prime p)] {r : ℕ} (h : 5 ≤ p) (hr : 0 < r) (b : ℤ) :
  WittCarryAtlas.Witt.AgreeThrough p (2 ^ (r + 1)) (WittCarryAtlas.Witt.carryF p (r + 1) (Polynomial.C b) Polynomial.X)
    (WittCarryAtlas.Witt.carryF p r (Polynomial.C b) Polynomial.X)

WittCarryAtlas.Witt.scalar_substitute {p : ℕ} [hp : Fact (Nat.Prime p)] {r n m : ℕ} (h : 5 ≤ p) (hr : 0 < r) (b : ℤ)
  {u : Polynomial ℤ} (hu : ↑m ≤ ((WittCarryAtlas.Witt.reducePoly p) u).trailingDegree)
  (hn : n < (2 ^ (r + 1) + 1) * m) :
  WittCarryAtlas.Witt.AgreeThrough p n (WittCarryAtlas.Witt.carryF p (r + 1) (Polynomial.C b) u)
    (WittCarryAtlas.Witt.carryF p r (Polynomial.C b) u)

WittCarryAtlas.Witt.quadraticLift (p : ℕ) (b : ℤ) (u : Polynomial ℤ) : Polynomial ℤ

WittCarryAtlas.Witt.quadratic_scalar {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (b : ℤ) :
  WittCarryAtlas.Witt.AgreeThrough p 2
    (WittCarryAtlas.Witt.carryF p 0 (Polynomial.C b) Polynomial.X -
      WittCarryAtlas.Witt.carryF p 1 (Polynomial.C b) Polynomial.X)
    (WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.quadraticLift p b Polynomial.X))

WittCarryAtlas.Witt.quadratic_substitute {p : ℕ} [hp : Fact (Nat.Prime p)] {n m : ℕ} (h : 5 ≤ p) (b : ℤ)
  {u : Polynomial ℤ} (hu : ↑m ≤ ((WittCarryAtlas.Witt.reducePoly p) u).trailingDegree) (hn : n < 3 * m) :
  WittCarryAtlas.Witt.AgreeThrough p n
    (WittCarryAtlas.Witt.carryF p 0 (Polynomial.C b) u - WittCarryAtlas.Witt.carryF p 1 (Polynomial.C b) u)
    (WittCarryAtlas.Witt.rational
      (WittCarryAtlas.Witt.quadraticLift p b (WittCarryAtlas.Witt.zeroLift ((WittCarryAtlas.Witt.reducePoly p) u))))

WittCarryAtlas.Witt.two_unit {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) : 2 ≠ 0

WittCarryAtlas.Witt.quadratic_reduce {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (b : ℤ) (u : Polynomial ℤ) :
  (WittCarryAtlas.Witt.reducePoly p) (WittCarryAtlas.Witt.quadraticLift p b u) =
    if ↑b = 0 then (WittCarryAtlas.Witt.reducePoly p) u
    else Polynomial.C (1 / (2 * ↑b)) * (WittCarryAtlas.Witt.reducePoly p) u ^ 2

WittCarryAtlas.Witt.AgreeThrough.reduced {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} {x y : Polynomial ℤ}
  (h : WittCarryAtlas.Witt.AgreeThrough p n (WittCarryAtlas.Witt.rational x) (WittCarryAtlas.Witt.rational y)) {i : ℕ}
  (hi : i ≤ n) : ((WittCarryAtlas.Witt.reducePoly p) x).coeff i = ((WittCarryAtlas.Witt.reducePoly p) y).coeff i

WittCarryAtlas.Witt.digitRow {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n j : ℕ) :
  Polynomial ℚ

WittCarryAtlas.Witt.reducedResponse {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n : ℕ) :
  Polynomial (ZMod p)

WittCarryAtlas.Witt.HighRows {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n m : ℕ) : Prop

WittCarryAtlas.Witt.digitRow_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n : ℕ) :
  WittCarryAtlas.Witt.digitRow x n 0 = WittCarryAtlas.Witt.rational (WittCarryAtlas.Witt.response x Polynomial.X n)

WittCarryAtlas.Witt.digitRow_next {p : ℕ} [hp : Fact (Nat.Prime p)] (x : WittVector p (Polynomial ℤ)) (n j : ℕ) :
  WittCarryAtlas.Witt.digitRow x (n + 1) j =
    WittCarryAtlas.Witt.digitRow x n (j + 1) +
      (WittCarryAtlas.Witt.carryF p j (x.coeff n) (WittCarryAtlas.Witt.response x Polynomial.X n) -
        WittCarryAtlas.Witt.carryF p (j + 1) (x.coeff n) (WittCarryAtlas.Witt.response x Polynomial.X n))

WittCarryAtlas.Witt.HighRows.initial {p : ℕ} [hp : Fact (Nat.Prime p)] {x : WittVector p (Polynomial ℤ)} {b : ℤ}
  (h : 5 ≤ p) (hb : x.coeff 0 = Polynomial.C b) : WittCarryAtlas.Witt.HighRows x 1 1

WittCarryAtlas.Witt.HighRows.next {p : ℕ} [hp : Fact (Nat.Prime p)] {j n m : ℕ} {x : WittVector p (Polynomial ℤ)}
  {b : ℤ} (h : 5 ≤ p) (hs : WittCarryAtlas.Witt.HighRows x n m) (hb : x.coeff n = Polynomial.C b)
  (hu : WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.reducedResponse x n) m) (hm : 0 < m) (hj : j ≤ 2 * m) :
  WittCarryAtlas.Witt.HighRows x (n + 1) j

WittCarryAtlas.Witt.HighRows.quadratic {p : ℕ} [hp : Fact (Nat.Prime p)] {n m : ℕ} {x : WittVector p (Polynomial ℤ)}
  {b : ℤ} (h : 5 ≤ p) (hs : WittCarryAtlas.Witt.HighRows x n m) (hb : x.coeff n = Polynomial.C b)
  (hu : WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.reducedResponse x n) m) (hm : 0 < m) (i : ℕ) :
  i ≤ 2 * m →
    (WittCarryAtlas.Witt.reducedResponse x (n + 1)).coeff i =
      (if ↑b = 0 then WittCarryAtlas.Witt.reducedResponse x n
          else Polynomial.C (1 / (2 * ↑b)) * WittCarryAtlas.Witt.reducedResponse x n ^ 2).coeff
        i

WittCarryAtlas.Witt.initial_response {p : ℕ} [hp : Fact (Nat.Prime p)] {x : WittVector p (Polynomial ℤ)} {b : ℤ}
  (h : 5 ≤ p) (hb : x.coeff 0 = Polynomial.C b) (ha : ↑b ≠ 0) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.reducedResponse x 1) 1 ∧
    (WittCarryAtlas.Witt.reducedResponse x 1).coeff 1 = -1

WittCarryAtlas.Witt.digitFactor {p : ℕ} [hp : Fact (Nat.Prime p)] (b : ZMod p) : ℕ

WittCarryAtlas.Witt.nextLow {p : ℕ} [hp : Fact (Nat.Prime p)] (a b : ZMod p) : ZMod p

WittCarryAtlas.Witt.HighRows.propagate {p : ℕ} [hp : Fact (Nat.Prime p)] {n m : ℕ} {x : WittVector p (Polynomial ℤ)}
  {b : ℤ} (h : 5 ≤ p) (hs : WittCarryAtlas.Witt.HighRows x n m) (hb : x.coeff n = Polynomial.C b)
  (hu : WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.reducedResponse x n) m) (hm : 0 < m) :
  have j := m * WittCarryAtlas.Witt.digitFactor ↑b;
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.reducedResponse x (n + 1)) j ∧
    (WittCarryAtlas.Witt.reducedResponse x (n + 1)).coeff j =
        WittCarryAtlas.Witt.nextLow ((WittCarryAtlas.Witt.reducedResponse x n).coeff m) ↑b ∧
      WittCarryAtlas.Witt.HighRows x (n + 1) j

WittCarryAtlas.Witt.nonzeroDigits {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : ℕ

WittCarryAtlas.Witt.firstValue {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) : ZMod p

WittCarryAtlas.Witt.digits_snoc {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.nonzeroDigits (w ++ [b]) = WittCarryAtlas.Witt.nonzeroDigits w + if b = 0 then 0 else 1

WittCarryAtlas.Witt.firstValue_snoc {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.firstValue (w ++ [b]) = WittCarryAtlas.Witt.nextLow (WittCarryAtlas.Witt.firstValue w) b

WittCarryAtlas.Witt.response_doubling {p : ℕ} [hp : Fact (Nat.Prime p)] {a : ZMod p} {w : List (ZMod p)} (h : 5 ≤ p)
  (x : WittVector p (Polynomial (ZMod p))) (ha : a ≠ 0) (hx : x.coeff 0 = Polynomial.C a)
  (hw : ∀ i < w.length, x.coeff (i + 1) = Polynomial.C (w[i]?.getD 0)) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.response x Polynomial.X (w.length + 1))
      (2 ^ WittCarryAtlas.Witt.nonzeroDigits w) ∧
    (WittCarryAtlas.Witt.response x Polynomial.X (w.length + 1)).coeff (2 ^ WittCarryAtlas.Witt.nonzeroDigits w) =
      WittCarryAtlas.Witt.firstValue w

WittCarryAtlas.Witt.response_silent.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} {R : Type u_1} [CommRing R]
  (x : WittVector p R) (hx : x.coeff 0 = 0) (t : R) (hn : 0 < n) : WittCarryAtlas.Witt.response x t n = 0

WittCarryAtlas.Witt.doubling {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (w : List (ZMod p)) :
  WittCarryAtlas.Witt.d w = ↑(2 ^ WittCarryAtlas.Witt.nonzeroDigits w) ∧
    (WittCarryAtlas.Witt.A w).trailingCoeff = WittCarryAtlas.Witt.firstValue w

WittCarryAtlas.Witt.firstValue_ne {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (w : List (ZMod p)) :
  WittCarryAtlas.Witt.firstValue w ≠ 0

WittCarryAtlas.Witt.doubling_zero {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (w : List (ZMod p)) :
  WittCarryAtlas.Witt.d (w ++ [0]) = WittCarryAtlas.Witt.d w ∧
    (WittCarryAtlas.Witt.A (w ++ [0])).trailingCoeff = (WittCarryAtlas.Witt.A w).trailingCoeff

WittCarryAtlas.Witt.doubling_nonzero {p : ℕ} [hp : Fact (Nat.Prime p)] {b : ZMod p} (h : 5 ≤ p) (w : List (ZMod p))
  (hb : b ≠ 0) :
  WittCarryAtlas.Witt.d (w ++ [b]) = 2 * WittCarryAtlas.Witt.d w ∧
    (WittCarryAtlas.Witt.A (w ++ [b])).trailingCoeff = (WittCarryAtlas.Witt.A w).trailingCoeff ^ 2 / (2 * b)

WittCarryAtlas.Witt.interiors (p : ℕ) [Fact (Nat.Prime p)] : ℕ → Finset (List (ZMod p))

WittCarryAtlas.Witt.mem_interiors {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} {w : List (ZMod p)} :
  w ∈ WittCarryAtlas.Witt.interiors p n ↔ w.length = n

WittCarryAtlas.Witt.sum_interiors {p : ℕ} [hp : Fact (Nat.Prime p)] (f : List (ZMod p) → ℕ) (n : ℕ) :
  ∑ w ∈ WittCarryAtlas.Witt.interiors p (n + 1), f w = ∑ w ∈ WittCarryAtlas.Witt.interiors p n, ∑ b, f (w ++ [b])

WittCarryAtlas.Witt.interiors_card (p : ℕ) [Fact (Nat.Prime p)] (n : ℕ) :
  (WittCarryAtlas.Witt.interiors p n).card = p ^ n

WittCarryAtlas.Witt.sum_zero_units {p : ℕ} [hp : Fact (Nat.Prime p)] (a b : ℕ) :
  (∑ i, if i = 0 then a else b) = a + (p - 1) * b

WittCarryAtlas.Witt.support_count (p : ℕ) [Fact (Nat.Prime p)] (n k : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors p n, if WittCarryAtlas.Witt.nonzeroDigits w = k then 1 else 0) =
    n.choose k * (p - 1) ^ k

WittCarryAtlas.Witt.nextLow_iff {p : ℕ} [hp : Fact (Nat.Prime p)] {b z : ZMod p} (h : 5 ≤ p) (hb : b ≠ 0) (hz : z ≠ 0)
  (a : ZMod p) : WittCarryAtlas.Witt.nextLow a b = z ↔ b = a ^ 2 / (2 * z)

WittCarryAtlas.Witt.firstValue_step_count {p : ℕ} [hp : Fact (Nat.Prime p)] {z : ZMod p} (h : 5 ≤ p) (hz : z ≠ 0)
  (w : List (ZMod p)) (k : ℕ) :
  (∑ b,
      if WittCarryAtlas.Witt.nonzeroDigits (w ++ [b]) = k + 1 ∧ WittCarryAtlas.Witt.firstValue (w ++ [b]) = z then 1
      else 0) =
    (if WittCarryAtlas.Witt.nonzeroDigits w = k + 1 ∧ WittCarryAtlas.Witt.firstValue w = z then 1 else 0) +
      if WittCarryAtlas.Witt.nonzeroDigits w = k then 1 else 0

WittCarryAtlas.Witt.firstValue_count {p : ℕ} [hp : Fact (Nat.Prime p)] {z : ZMod p} (h : 5 ≤ p) (hz : z ≠ 0) (n k : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors p n,
      if WittCarryAtlas.Witt.nonzeroDigits w = k + 1 ∧ WittCarryAtlas.Witt.firstValue w = z then 1 else 0) =
    n.choose (k + 1) * (p - 1) ^ k

WittCarryAtlas.Witt.DigitWord (p : ℕ) : Type

WittCarryAtlas.Witt.digitWords (p : ℕ) [Fact (Nat.Prime p)] (n : ℕ) : Finset (WittCarryAtlas.Witt.DigitWord p)

WittCarryAtlas.Witt.mem_digitWords {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} {v : WittCarryAtlas.Witt.DigitWord p} :
  v ∈ WittCarryAtlas.Witt.digitWords p n ↔ v.2.1.length = n

WittCarryAtlas.Witt.readWord {p : ℕ} [hp : Fact (Nat.Prime p)] (v : WittCarryAtlas.Witt.DigitWord p) :
  Polynomial (ZMod p)

WittCarryAtlas.Witt.readWord_silent {p : ℕ} [hp : Fact (Nat.Prime p)] {v : WittCarryAtlas.Witt.DigitWord p}
  (ha : v.1 = 0) : WittCarryAtlas.Witt.readWord v = 0

WittCarryAtlas.Witt.readWord_active {p : ℕ} [hp : Fact (Nat.Prime p)] {v : WittCarryAtlas.Witt.DigitWord p} (h : 5 ≤ p)
  (ha : v.1 ≠ 0) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.readWord v) (2 ^ WittCarryAtlas.Witt.nonzeroDigits v.2.1) ∧
    (WittCarryAtlas.Witt.readWord v).trailingCoeff = WittCarryAtlas.Witt.firstValue v.2.1

WittCarryAtlas.Witt.readWord_zero_iff {p : ℕ} [hp : Fact (Nat.Prime p)] {v : WittCarryAtlas.Witt.DigitWord p}
  (h : 5 ≤ p) : WittCarryAtlas.Witt.readWord v = 0 ↔ v.1 = 0

WittCarryAtlas.Witt.readWord_order_iff {p : ℕ} [hp : Fact (Nat.Prime p)] {v : WittCarryAtlas.Witt.DigitWord p}
  (h : 5 ≤ p) (k : ℕ) :
  (WittCarryAtlas.Witt.readWord v).trailingDegree = ↑(2 ^ k) ↔ v.1 ≠ 0 ∧ WittCarryAtlas.Witt.nonzeroDigits v.2.1 = k

WittCarryAtlas.Witt.readWord_signed_iff {p : ℕ} [hp : Fact (Nat.Prime p)] {v : WittCarryAtlas.Witt.DigitWord p}
  (h : 5 ≤ p) (k : ℕ) (z : ZMod p) :
  (WittCarryAtlas.Witt.readWord v).trailingDegree = ↑(2 ^ k) ∧ (WittCarryAtlas.Witt.readWord v).trailingCoeff = z ↔
    v.1 ≠ 0 ∧ WittCarryAtlas.Witt.nonzeroDigits v.2.1 = k ∧ WittCarryAtlas.Witt.firstValue v.2.1 = z

WittCarryAtlas.Witt.active_population {p : ℕ} [hp : Fact (Nat.Prime p)] (n : ℕ)
  (P : WittCarryAtlas.Witt.DigitWord p → Prop) [DecidablePred P] (Q : List (ZMod p) → Prop) [DecidablePred Q]
  (he : ∀ (v : WittCarryAtlas.Witt.DigitWord p), P v ↔ v.1 ≠ 0 ∧ Q v.2.1) :
  (Finset.filter P (WittCarryAtlas.Witt.digitWords p n)).card =
    (p - 1) * ((∑ w ∈ WittCarryAtlas.Witt.interiors p n, if Q w then 1 else 0) * p)

WittCarryAtlas.Witt.order_population {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (n k : ℕ) :
  {v ∈ WittCarryAtlas.Witt.digitWords p n | (WittCarryAtlas.Witt.readWord v).trailingDegree = ↑(2 ^ k)}.card =
    p * (p - 1) * n.choose k * (p - 1) ^ k

WittCarryAtlas.Witt.signed_population {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (n k : ℕ) {z : ZMod p}
  (hz : z ≠ 0) :
  {v ∈ WittCarryAtlas.Witt.digitWords p n |
        (WittCarryAtlas.Witt.readWord v).trailingDegree = ↑(2 ^ (k + 1)) ∧
          (WittCarryAtlas.Witt.readWord v).trailingCoeff = z}.card =
    p * n.choose (k + 1) * (p - 1) ^ (k + 1)

WittCarryAtlas.Witt.firstValue_no_units {p : ℕ} [hp : Fact (Nat.Prime p)] (w : List (ZMod p))
  (hw : WittCarryAtlas.Witt.nonzeroDigits w = 0) : WittCarryAtlas.Witt.firstValue w = -1

WittCarryAtlas.Witt.unit_order_population {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (n : ℕ) (z : ZMod p) :
  {v ∈ WittCarryAtlas.Witt.digitWords p n |
        (WittCarryAtlas.Witt.readWord v).trailingDegree = 1 ∧ (WittCarryAtlas.Witt.readWord v).trailingCoeff = z}.card =
    if z = -1 then p * (p - 1) else 0

WittCarryAtlas.Witt.silent_population {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (n : ℕ) :
  {v ∈ WittCarryAtlas.Witt.digitWords p n | WittCarryAtlas.Witt.readWord v = 0}.card = p ^ (n + 1)

WittCarryAtlas.Witt.single_population (p : ℕ) [Fact (Nat.Prime p)] :
  {a | WittCarryAtlas.Witt.response ((WittVector.teichmuller p) (Polynomial.C a)) Polynomial.X 0 = Polynomial.X}.card =
    p

WittCarryAtlas.Witt.normalized_signed_population {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (n k : ℕ) {z : ZMod p}
  (hz : z ≠ 0) :
  {w ∈ WittCarryAtlas.Witt.interiors p n |
        WittCarryAtlas.Witt.d w = ↑(2 ^ (k + 1)) ∧ (WittCarryAtlas.Witt.A w).trailingCoeff = z}.card =
    n.choose (k + 1) * (p - 1) ^ k

WittCarryAtlas.Witt.last_unit_iff {p : ℕ} [hp : Fact (Nat.Prime p)] (h : 5 ≤ p) (w : List (ZMod p)) (n : ℕ)
  {b z : ZMod p} (hb : b ≠ 0) (hz : z ≠ 0) :
  (WittCarryAtlas.Witt.A (w ++ [b] ++ List.replicate n 0)).trailingCoeff = z ↔
    b = (WittCarryAtlas.Witt.A w).trailingCoeff ^ 2 / (2 * z)

WittCarryAtlas.Binary.first_carry.{u_1} {R : Type u_1} [CommRing R] (a b : R) :
  WittCarryAtlas.Witt.response ((WittVector.teichmuller 2) a) b 1 = -(a * b)

WittCarryAtlas.Binary.bit (a : ZMod 2) : a = 0 ∨ a = 1

WittCarryAtlas.Binary.active_top (w : List (ZMod 2)) :
  (WittCarryAtlas.Witt.A w).natDegree = 2 ^ (w.length + 1) - 1 ∧ (WittCarryAtlas.Witt.A w).leadingCoeff = 1

WittCarryAtlas.Binary.child_one (w : List (ZMod 2)) : WittCarryAtlas.Witt.A (w ++ [1]) = WittCarryAtlas.Witt.B w

WittCarryAtlas.Binary.siblings (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.A (w ++ [0]) + WittCarryAtlas.Witt.A (w ++ [1]) = WittCarryAtlas.Witt.A w

WittCarryAtlas.Binary.sibling_coeff (w : List (ZMod 2)) (i : ℕ) :
  (WittCarryAtlas.Witt.A (w ++ [0])).coeff i = (WittCarryAtlas.Witt.A (w ++ [1])).coeff i ↔
    (WittCarryAtlas.Witt.A w).coeff i = 0

WittCarryAtlas.Binary.branch_orders (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d (w ++ [0]) = WittCarryAtlas.Witt.e w ∧
      WittCarryAtlas.Witt.d (w ++ [1]) = WittCarryAtlas.Witt.e w ∧ WittCarryAtlas.Witt.e w < WittCarryAtlas.Witt.d w ∨
    WittCarryAtlas.Witt.d (w ++ [0]) = WittCarryAtlas.Witt.d w ∧
        WittCarryAtlas.Witt.d w < WittCarryAtlas.Witt.d (w ++ [1]) ∨
      WittCarryAtlas.Witt.d (w ++ [1]) = WittCarryAtlas.Witt.d w ∧
        WittCarryAtlas.Witt.d w < WittCarryAtlas.Witt.d (w ++ [0])

WittCarryAtlas.Binary.full_active (w : List (ZMod 2)) (b : ZMod 2) :
  WittCarryAtlas.Witt.readWord (1, w, b) = WittCarryAtlas.Witt.A w

WittCarryAtlas.Binary.full_silent_iff (v : WittCarryAtlas.Witt.DigitWord 2) :
  WittCarryAtlas.Witt.readWord v = 0 ↔ v.1 = 0

WittCarryAtlas.Binary.high_scalar {r : ℕ} (hr : 2 ≤ r) (b : ℤ) (hb : b = 0 ∨ b = 1) :
  WittCarryAtlas.Witt.AgreeThrough 2 3 (WittCarryAtlas.Witt.carryF 2 r (Polynomial.C b) Polynomial.X)
    (WittCarryAtlas.Witt.carryF 2 (r + 1) (Polynomial.C b) Polynomial.X)

WittCarryAtlas.Binary.high_carry {r : ℕ} (hr : 2 ≤ r) {b : ℤ} (hb : b = 0 ∨ b = 1) {u : Polynomial ℤ}
  (hu : u.coeff 0 = 0) :
  WittCarryAtlas.Witt.AgreeThrough 2 3 (WittCarryAtlas.Witt.carryF 2 r (Polynomial.C b) u)
    (WittCarryAtlas.Witt.carryF 2 (r + 1) (Polynomial.C b) u)

WittCarryAtlas.Binary.jet (s : Fin 7) (i : ℕ) : ℤ

WittCarryAtlas.Binary.twiceAux (s : Fin 7) (i : ℕ) : ℤ

WittCarryAtlas.Binary.step (s : Fin 7) (b : Bool) : Fin 7

WittCarryAtlas.Binary.squares (a : ℕ → ℤ) : ℕ → ℕ → ℤ

WittCarryAtlas.Binary.squares_coeff {a : ℕ → ℤ} {f : Polynomial ℤ} {N : ℕ} (ha : ∀ i ≤ N, a i = f.coeff i) (j i : ℕ) :
  i ≤ N → WittCarryAtlas.Binary.squares a j i = (f ^ 2 ^ j).coeff i

WittCarryAtlas.Binary.numerator (a : ℕ → ℤ) (b : ℤ) (j i : ℕ) : ℤ

WittCarryAtlas.Binary.correction (a : ℕ → ℤ) (b : ℤ) (j i : ℕ) : ℤ

WittCarryAtlas.Binary.correction_coeff {a : ℕ → ℤ} {f : Polynomial ℤ} {N : ℕ} (ha : ∀ i ≤ N, a i = f.coeff i) (b : ℤ)
  (j i : ℕ) (hi : i ≤ N) :
  (WittCarryAtlas.Witt.carryF 2 j (Polynomial.C b) f).coeff i -
      (WittCarryAtlas.Witt.carryF 2 (j + 1) (Polynomial.C b) f).coeff i =
    ↑(WittCarryAtlas.Binary.correction a b j i) / 2 ^ (j + 1)

WittCarryAtlas.Binary.table_step (s : Fin 7) (b : Bool) (i : Fin 4) :
  4 ∣
      WittCarryAtlas.Binary.twiceAux s ↑i +
          WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet s) (↑b.toNat) 0 ↑i -
        2 * WittCarryAtlas.Binary.jet (WittCarryAtlas.Binary.step s b) ↑i ∧
    8 ∣
      WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet s) (↑b.toNat) 1 ↑i -
        2 * WittCarryAtlas.Binary.twiceAux (WittCarryAtlas.Binary.step s b) ↑i

WittCarryAtlas.Binary.table_initial (i : Fin 4) :
  4 ∣
      WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet 0) 1 0 ↑i -
          WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet 0) 0 0 ↑i -
        2 * WittCarryAtlas.Binary.jet 0 ↑i ∧
    8 ∣
      WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet 0) 1 1 ↑i -
          WittCarryAtlas.Binary.correction (WittCarryAtlas.Binary.jet 0) 0 1 ↑i -
        2 * WittCarryAtlas.Binary.twiceAux 0 ↑i

WittCarryAtlas.Binary.jet_bit (s : Fin 7) (i : Fin 4) :
  WittCarryAtlas.Binary.jet s ↑i = 0 ∨ WittCarryAtlas.Binary.jet s ↑i = 1

WittCarryAtlas.Binary.forecast (s : Fin 7) (j i : ℕ) : ℚ

WittCarryAtlas.Binary.tracks (w : List ℤ) (s : Fin 7) : Prop

WittCarryAtlas.Binary.tracks_empty : WittCarryAtlas.Binary.tracks [] 0

WittCarryAtlas.Binary.tracks_coeff {s : Fin 7} {w : List ℤ} (h : WittCarryAtlas.Binary.tracks w s) (i : ℕ)
  (hi : i ≤ 3) :
  ((WittCarryAtlas.Witt.reducePoly 2) ((WittCarryAtlas.Witt.integralSuffix 2 w).coeff 0)).coeff i =
    ↑(WittCarryAtlas.Binary.jet s i)

WittCarryAtlas.Binary.tracks_step {s : Fin 7} {w : List ℤ} (h : WittCarryAtlas.Binary.tracks w s) (b : Bool) :
  WittCarryAtlas.Binary.tracks (w ++ [↑b.toNat]) (WittCarryAtlas.Binary.step s b)

WittCarryAtlas.Binary.state (w : List (ZMod 2)) : Fin 7

WittCarryAtlas.Binary.state_append (w : List (ZMod 2)) (b : ZMod 2) :
  WittCarryAtlas.Binary.state (w ++ [b]) = WittCarryAtlas.Binary.step (WittCarryAtlas.Binary.state w) (decide (b = 1))

WittCarryAtlas.Binary.cubic_coeff (w : List (ZMod 2)) (i : ℕ) (hi : i ≤ 3) :
  (WittCarryAtlas.Witt.A w).coeff i = ↑(WittCarryAtlas.Binary.jet (WittCarryAtlas.Binary.state w) i)

WittCarryAtlas.Binary.order_test (w : List (ZMod 2)) (k : ℕ) (hk : k ≤ 3) :
  WittCarryAtlas.Witt.d w = ↑k ↔
    (∀ (i : Fin 4), ↑i < k → ↑(WittCarryAtlas.Binary.jet (WittCarryAtlas.Binary.state w) ↑i) = 0) ∧
      ↑(WittCarryAtlas.Binary.jet (WittCarryAtlas.Binary.state w) k) ≠ 0

WittCarryAtlas.Binary.order_one_state (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d w = 1 ↔ WittCarryAtlas.Binary.state w = 0 ∨ WittCarryAtlas.Binary.state w = 1

WittCarryAtlas.Binary.order_two_state (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d w = 2 ↔ WittCarryAtlas.Binary.state w = 4 ∨ WittCarryAtlas.Binary.state w = 5

WittCarryAtlas.Binary.order_three_state (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d w = 3 ↔ WittCarryAtlas.Binary.state w = 2

WittCarryAtlas.Binary.empty_state (w : List (ZMod 2)) : WittCarryAtlas.Binary.state w = 0 ↔ w = []

WittCarryAtlas.Binary.order_one (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d w = 1 ↔ WittCarryAtlas.Witt.nonzeroDigits w = 0

WittCarryAtlas.Binary.order_three (w : List (ZMod 2)) : WittCarryAtlas.Witt.d w = 3 ↔ w = [1]

WittCarryAtlas.Binary.full_order_three (v : WittCarryAtlas.Witt.DigitWord 2) :
  (WittCarryAtlas.Witt.readWord v).trailingDegree = 3 ↔ v.1 = 1 ∧ v.2.1 = [1]

WittCarryAtlas.Binary.no_three (w : List (ZMod 2)) (hn : 2 ≤ w.length) : WittCarryAtlas.Witt.d w ≠ 3

WittCarryAtlas.Binary.three_drops :
  WittCarryAtlas.Witt.d [1] = 3 ∧ WittCarryAtlas.Witt.d [1, 0] = 2 ∧ WittCarryAtlas.Witt.d [1, 1] = 2

WittCarryAtlas.Binary.split_sum (f : List (ZMod 2) → ℕ) (n : ℕ) :
  ∑ w ∈ WittCarryAtlas.Witt.interiors 2 (n + 1), f w =
    ∑ w ∈ WittCarryAtlas.Witt.interiors 2 n, (f (w ++ [0]) + f (w ++ [1]))

WittCarryAtlas.Binary.first_count (n : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors 2 n, if WittCarryAtlas.Witt.d w = 1 then 1 else 0) = 1

WittCarryAtlas.Binary.first_unit_count (n : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors 2 (n + 1),
      if WittCarryAtlas.Binary.state w = 2 ∨ WittCarryAtlas.Binary.state w = 3 then 1 else 0) =
    1

WittCarryAtlas.Binary.second_count (n : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors 2 n, if WittCarryAtlas.Witt.d w = 2 then 1 else 0) = 2 * (n - 1)

WittCarryAtlas.Binary.third_count (n : ℕ) :
  (∑ w ∈ WittCarryAtlas.Witt.interiors 2 n, if WittCarryAtlas.Witt.d w = 3 then 1 else 0) = if n = 1 then 1 else 0

WittCarryAtlas.Binary.full_count (n k : ℕ) :
  {v ∈ WittCarryAtlas.Witt.digitWords 2 n | (WittCarryAtlas.Witt.readWord v).trailingDegree = ↑k}.card =
    (∑ w ∈ WittCarryAtlas.Witt.interiors 2 n, if WittCarryAtlas.Witt.d w = ↑k then 1 else 0) * 2

WittCarryAtlas.Binary.small_populations (n : ℕ) :
  {v ∈ WittCarryAtlas.Witt.digitWords 2 n | (WittCarryAtlas.Witt.readWord v).trailingDegree = 1}.card = 2 ∧
    {v ∈ WittCarryAtlas.Witt.digitWords 2 n | (WittCarryAtlas.Witt.readWord v).trailingDegree = 2}.card = 4 * (n - 1) ∧
      {v ∈ WittCarryAtlas.Witt.digitWords 2 n | (WittCarryAtlas.Witt.readWord v).trailingDegree = 3}.card =
        if n = 1 then 2 else 0

WittCarryAtlas.Binary.silent_count (n : ℕ) :
  {v ∈ WittCarryAtlas.Witt.digitWords 2 n | WittCarryAtlas.Witt.readWord v = 0}.card = 2 ^ (n + 1)

WittCarryAtlas.Binary.balanced (parents : Finset (List (ZMod 2))) :
  {v ∈ parents ×ˢ Finset.univ | WittCarryAtlas.Witt.d (v.1 ++ [v.2]) = WittCarryAtlas.Witt.d v.1}.card =
    {v ∈ parents ×ˢ Finset.univ | WittCarryAtlas.Witt.d v.1 < WittCarryAtlas.Witt.d (v.1 ++ [v.2])}.card

WittCarryAtlas.Binary.first_unit_iff (w : List (ZMod 2)) :
  WittCarryAtlas.Binary.state w = 2 ∨ WittCarryAtlas.Binary.state w = 3 ↔
    ∃ u, WittCarryAtlas.Witt.nonzeroDigits u = 0 ∧ w = u ++ [1]

WittCarryAtlas.Binary.order_two_append (w : List (ZMod 2)) (b : ZMod 2) :
  WittCarryAtlas.Witt.d (w ++ [b]) = 2 ↔
    (WittCarryAtlas.Binary.state w = 2 ∨ WittCarryAtlas.Binary.state w = 3) ∨ WittCarryAtlas.Witt.d w = 2 ∧ b = 0

WittCarryAtlas.Binary.order_two (w : List (ZMod 2)) :
  WittCarryAtlas.Witt.d w = 2 ↔
    ∃ u b n, WittCarryAtlas.Witt.nonzeroDigits u = 0 ∧ w = u ++ [1] ++ [b] ++ List.replicate n 0

WittCarryAtlas.Binary.high_state (w : List (ZMod 2)) :
  3 < WittCarryAtlas.Witt.d w ↔ WittCarryAtlas.Binary.state w = 3 ∨ WittCarryAtlas.Binary.state w = 6

WittCarryAtlas.Binary.high_dichotomy (w : List (ZMod 2)) (hw : 3 < WittCarryAtlas.Witt.d w) :
  ((∃ u, WittCarryAtlas.Witt.nonzeroDigits u = 0 ∧ w = u ++ [1]) ∧
      ∀ (b : ZMod 2), WittCarryAtlas.Witt.d (w ++ [b]) = 2) ∨
    ∀ (v : List (ZMod 2)), 3 < WittCarryAtlas.Witt.d (w ++ v)

WittCarryAtlas.Ratios.Interior (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ratios.Admissible (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ratios.Interior.admitBlock {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Interior w) :
  WittCarryAtlas.Ratios.Admissible w

WittCarryAtlas.Ratios.Admissible.rows {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ternary.aligned (WittCarryAtlas.Ternary.oddRows w) 0 (WittCarryAtlas.Ternary.secondDepth w) ∧
    WittCarryAtlas.Ternary.above (WittCarryAtlas.Ternary.evenRows w) 1
        (min (3 * WittCarryAtlas.Ternary.depth w) (2 * WittCarryAtlas.Ternary.secondDepth w) - 1) ∧
      WittCarryAtlas.Ternary.windows w 2
        (3 * min (3 * WittCarryAtlas.Ternary.depth w) (2 * WittCarryAtlas.Ternary.secondDepth w))
        (12 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ratios.Admissible.precision {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hh : 5 * WittCarryAtlas.Ternary.depth w ≤ 3 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.rowAgree w 0 (3 * WittCarryAtlas.Ternary.secondDepth w - 2 * WittCarryAtlas.Ternary.depth w) ∧
    WittCarryAtlas.Ternary.rowAgree w 2 (4 * WittCarryAtlas.Ternary.depth w + 3 * WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ratios.end_unit {b : ZMod 3} (w : List (ZMod 3)) (hb : b ≠ 0) : WittCarryAtlas.Ternary.unitEnd (w ++ [b])

WittCarryAtlas.Ratios.seed : List (ZMod 3)

WittCarryAtlas.Ratios.base12 :
  WittCarryAtlas.Ratios.Interior [1, 2] ∧
    WittCarryAtlas.Ternary.depth [1, 2] = 4 ∧
      WittCarryAtlas.Ternary.secondDepth [1, 2] = 6 ∧ WittCarryAtlas.Ternary.lowSign [1, 2] = -1

WittCarryAtlas.Ratios.seed_orders :
  WittCarryAtlas.Ternary.depth WittCarryAtlas.Ratios.seed = 6 ∧
    WittCarryAtlas.Ternary.secondDepth WittCarryAtlas.Ratios.seed = 12 ∧
      WittCarryAtlas.Ternary.secondSign WittCarryAtlas.Ratios.seed = -1

WittCarryAtlas.Ratios.seed_admissible : WittCarryAtlas.Ratios.Admissible WittCarryAtlas.Ratios.seed

WittCarryAtlas.Ratios.Z (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.I (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.S (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.Y (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.Range (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ratios.Admissible.range {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.Range w

WittCarryAtlas.Ratios.zero_bounds {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Z w) = WittCarryAtlas.Ternary.depth w ∧
    min (3 * WittCarryAtlas.Ternary.depth w) (2 * WittCarryAtlas.Ternary.secondDepth w) ≤
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.Z w)

WittCarryAtlas.Ratios.zero_aux {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w ≤ 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ratios.Z w))
    (3 * WittCarryAtlas.Ternary.secondDepth w) (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ratios.short_A {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.S w))
    (3 * WittCarryAtlas.Ternary.secondDepth w) (WittCarryAtlas.Ternary.secondSign w)

WittCarryAtlas.Ratios.Range.start {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Z w) = WittCarryAtlas.Ternary.depth w ∧
    min (3 * WittCarryAtlas.Ternary.depth w) (2 * WittCarryAtlas.Ternary.secondDepth w) ≤
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.Z w) ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w) = 2 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.I w) = 4 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.trigger (WittCarryAtlas.Ratios.I w) = 1 ∧
            WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ratios.I w) = -1

WittCarryAtlas.Ratios.Range.next {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ratios.Range (WittCarryAtlas.Ratios.I w)

WittCarryAtlas.Ratios.Range.second {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  4 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w) ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ratios.S w) = -1

WittCarryAtlas.Ratios.zero_delta {w : List (ZMod 3)} {k N : ℕ} (hN : N < 3 ^ k * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.delta w 0 k) 0

WittCarryAtlas.Ratios.fourth_cube {w : List (ZMod 3)} {N : ℕ} (hw : WittCarryAtlas.Ratios.Range w)
  (hr : WittCarryAtlas.Ternary.rowAgree w 2 N)
  (hc : N < 3 * (2 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w)) :
  WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 4)
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z w) ^ 3)

WittCarryAtlas.Ratios.Admissible.fourth {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ternary.Through (4 * WittCarryAtlas.Ternary.depth w + 3 * WittCarryAtlas.Ternary.secondDepth w)
    (WittCarryAtlas.Ternary.wordGhost w 4) (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z w) ^ 3)

WittCarryAtlas.Ratios.Range.fourth_next {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ternary.Through (12 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w) - 1)
    (WittCarryAtlas.Ternary.wordGhost (WittCarryAtlas.Ratios.I w) 4)
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.I w)) ^ 3)

WittCarryAtlas.Ratios.Drift (w : List (ZMod 3)) (r : ℕ) : Prop

WittCarryAtlas.Ratios.open_A (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w) =
    WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z w) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 2

WittCarryAtlas.Ratios.Range.drift {w : List (ZMod 3)} {N : ℕ} (hw : WittCarryAtlas.Ratios.Range w)
  (hn : N < 12 * WittCarryAtlas.Ternary.depth w)
  (hc :
    WittCarryAtlas.Ternary.Through N (WittCarryAtlas.Ternary.wordGhost w 4)
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z w) ^ 3)) :
  WittCarryAtlas.Ratios.Drift w (N + 1)

WittCarryAtlas.Ratios.Range.shift_one {w : List (ZMod 3)} {N : ℕ} (hw : WittCarryAtlas.Ratios.Range w)
  (hn : N < 12 * WittCarryAtlas.Ternary.secondDepth w) (hn' : N < 21 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.rowAgree (WittCarryAtlas.Ratios.I w) 1 N

WittCarryAtlas.Ratios.Admissible.endpoint_K {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w)
  (he : WittCarryAtlas.Ternary.secondDepth w = 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z w))
    (4 * WittCarryAtlas.Ternary.depth w) 1

WittCarryAtlas.Ratios.Admissible.endpoint_pair {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w)
  (he : WittCarryAtlas.Ternary.secondDepth w = 2 * WittCarryAtlas.Ternary.depth w) :
  6 * WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w)

WittCarryAtlas.Ratios.Admissible.initial_Y {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.S w)) =
    3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.three_zero : 3 = 0

WittCarryAtlas.Ratios.core (x u j : Polynomial (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Ratios.factor_core {m r : ℕ} {x u v j h t : Polynomial (ZMod 3)}
  (hv : WittCarryAtlas.Ternary.Van v (2 * m)) (hh : WittCarryAtlas.Ternary.Van h (4 * m))
  (ht : WittCarryAtlas.Ternary.Van t (10 * m)) (hx : x = v + h)
  (hk : WittCarryAtlas.Ternary.Van (j - (t - v * h * x)) r) (hu : WittCarryAtlas.Ternary.Van (u - h ^ 3) (16 * m))
  (hr : r ≤ 12 * m) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ratios.core x u j - ((h - v ^ 2) ^ 3 + v ^ 4 * (1 - v) * (h - v ^ 2) - v ^ 2 * t)) (r + 4 * m)

WittCarryAtlas.Ratios.square_remainder {m : ℕ} {x v j : Polynomial (ZMod 3)} (hx : WittCarryAtlas.Ternary.Van x m)
  (hj : WittCarryAtlas.Ternary.Van j (3 * m)) (hk : WittCarryAtlas.Ternary.Van (j - x ^ 3) (4 * m))
  (he : v = j - x ^ 2) : WittCarryAtlas.Ternary.Van (v ^ 2 - (x ^ 4 + x ^ 5)) (6 * m)

WittCarryAtlas.Ratios.factor_replace {m r : ℕ} {x y z v : Polynomial (ZMod 3)} (hx : WittCarryAtlas.Ternary.Van x m)
  (hv : WittCarryAtlas.Ternary.Van v (2 * m)) (hc : WittCarryAtlas.Ternary.Van (y - (z - x ^ 6)) (8 * m))
  (hn : r ≤ 12 * m) (hs : 10 * m < r → WittCarryAtlas.Ternary.Van (v ^ 2 - (x ^ 4 + x ^ 5)) (6 * m)) :
  WittCarryAtlas.Ternary.Van (v ^ 4 * (1 - v) * z - v ^ 2 * (x ^ 10 + x ^ 11) - v ^ 4 * (1 - v) * y) (r + 4 * m)

WittCarryAtlas.Ratios.zero_A (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) = WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w

WittCarryAtlas.Ratios.pair_A (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.S w) =
    WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.I w) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w) ^ 2

WittCarryAtlas.Ratios.Range.next_drift {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ratios.Drift (WittCarryAtlas.Ratios.I w)
    (12 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w))

WittCarryAtlas.Ratios.Range.next_aux {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.I w)) -
      WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.I w) ^ 3)
    (16 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Drift.next_K {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : r ≤ 12 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.I w)) -
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 10 + WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 11 -
        WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w) * WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.I w) *
          WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.I w))))
    r

WittCarryAtlas.Ratios.Drift.K_bound {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : 8 * WittCarryAtlas.Ternary.depth w ≤ r) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.I w)))
    (4 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w))

WittCarryAtlas.Ratios.Drift.last_B {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : 8 * WittCarryAtlas.Ternary.depth w ≤ r) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.S w) - -WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 6)
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Drift.last_A {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : 8 * WittCarryAtlas.Ternary.depth w ≤ r) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Y w) -
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.S w) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 6))
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Drift.core_window {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : 8 * WittCarryAtlas.Ternary.depth w ≤ r)
  (hk :
    WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z w))
      (4 * WittCarryAtlas.Ternary.depth w)) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Y w) -
      WittCarryAtlas.Ratios.core (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w))
        (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ratios.Z w))
        (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z w)))
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Stable (w : List (ZMod 3)) : Prop

WittCarryAtlas.Ratios.Drift.stable {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hr : 8 * WittCarryAtlas.Ternary.depth w ≤ r) :
  WittCarryAtlas.Ratios.Stable (WittCarryAtlas.Ratios.I w)

WittCarryAtlas.Ratios.Drift.transport {w : List (ZMod 3)} {r : ℕ} (hh : WittCarryAtlas.Ratios.Drift w r)
  (hw : WittCarryAtlas.Ratios.Range w) (hl : 8 * WittCarryAtlas.Ternary.depth w ≤ r)
  (hu : r ≤ 12 * WittCarryAtlas.Ternary.depth w)
  (hk :
    10 * WittCarryAtlas.Ternary.depth w < r →
      WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z w))
        (4 * WittCarryAtlas.Ternary.depth w))
  (hs : r + 4 * WittCarryAtlas.Ternary.depth w ≤ 3 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w)) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.I w)) -
      WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w) ^ 4 * (1 - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w)) *
        WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Y w))
    (r + 4 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Drift.transport_depth {w : List (ZMod 3)} {n : ℕ}
  (hh : WittCarryAtlas.Ratios.Drift w (4 * WittCarryAtlas.Ternary.depth w + n + 1)) (hw : WittCarryAtlas.Ratios.Range w)
  (hd : WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y w) = n) (hl : 4 * WittCarryAtlas.Ternary.depth w < n)
  (hu : n < 8 * WittCarryAtlas.Ternary.depth w)
  (hk :
    6 * WittCarryAtlas.Ternary.depth w ≤ n →
      WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.K (WittCarryAtlas.Ratios.Z w))
        (4 * WittCarryAtlas.Ternary.depth w)) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.I w)) =
    8 * WittCarryAtlas.Ternary.depth w + n

WittCarryAtlas.Ratios.Admissible.first_step {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.Stable (WittCarryAtlas.Ratios.I w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.I w)) =
      8 * WittCarryAtlas.Ternary.depth w + 3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.Stable.advance {w : List (ZMod 3)} {n : ℕ} (hw : WittCarryAtlas.Ratios.Stable w)
  (hd : WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y w) = n) (hl : 6 * WittCarryAtlas.Ternary.depth w < n)
  (hu : n < 8 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ratios.Stable (WittCarryAtlas.Ratios.I w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.I w)) =
      8 * WittCarryAtlas.Ternary.depth w + n

WittCarryAtlas.Ratios.stem (w : List (ZMod 3)) : ℕ → List (ZMod 3)

WittCarryAtlas.Ratios.prefix_word (w : List (ZMod 3)) (k : ℕ) :
  WittCarryAtlas.Ratios.Z (WittCarryAtlas.Ratios.stem w k) = w ++ [0] ++ (List.replicate k [1, 0]).flatten

WittCarryAtlas.Ratios.M (w : List (ZMod 3)) (k : ℕ) : ℕ

WittCarryAtlas.Ratios.tau (w : List (ZMod 3)) (k : ℕ) : ℕ

WittCarryAtlas.Ratios.lam (w : List (ZMod 3)) (k : ℕ) : ℕ

WittCarryAtlas.Ratios.Admissible.prefix {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.Stable (WittCarryAtlas.Ratios.stem w k) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.stem w k) = WittCarryAtlas.Ratios.M w k ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.stem w k)) =
          WittCarryAtlas.Ratios.tau w k ∧
        6 * WittCarryAtlas.Ratios.M w k < WittCarryAtlas.Ratios.tau w k ∧
          WittCarryAtlas.Ratios.tau w k < 8 * WittCarryAtlas.Ratios.M w k

WittCarryAtlas.Ratios.finish_pair {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w < 2 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.Range.unit_cube {w : List (ZMod 3)} {b : ZMod 3} {N : ℕ} (hw : WittCarryAtlas.Ratios.Range w)
  (hb : b ≠ 0) (hn : N < 12 * WittCarryAtlas.Ternary.secondDepth w) (hm : N < 18 * WittCarryAtlas.Ternary.depth w)
  (hd' : N < 9 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w ++ [b]))
  (he' : N < 3 * WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.I w ++ [b])) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ratios.I w ++ [b]) -
      WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w ++ [b]) ^ 3)
    (N + 1)

WittCarryAtlas.Ratios.Wing (w : List (ZMod 3)) (l : ℕ) : Prop

WittCarryAtlas.Ratios.Wing.pair {w : List (ZMod 3)} {l : ℕ} (hw : WittCarryAtlas.Ratios.Wing w l) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.leftArm (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.Wing.left {w : List (ZMod 3)} {l : ℕ} (hw : WittCarryAtlas.Ratios.Wing w l) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.leftArm w) = 2 * l ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.leftArm w) = 18 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.branch (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.turn (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.rightArm (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Ratios.Range.right {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Range w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.branch w) = 4 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.branch w) = 6 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.turn w) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.turn w) = 12 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.rightArm w) = 18 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.fifth_window {m : ℕ} {x v : Polynomial (ZMod 3)} (hx : WittCarryAtlas.Ternary.Van x m)
  (hv : WittCarryAtlas.Ternary.Van v (2 * m)) (hc : WittCarryAtlas.Ternary.Van (v ^ 3 - -x ^ 6) (9 * m))
  (hs : WittCarryAtlas.Ternary.Van (v ^ 2 - (x ^ 4 + x ^ 5)) (6 * m)) :
  WittCarryAtlas.Ternary.Van (v ^ 5 + (x ^ 10 + x ^ 11)) (12 * m)

WittCarryAtlas.Ratios.turn_window {m : ℕ} {z u v j h t : Polynomial (ZMod 3)}
  (hz : WittCarryAtlas.Ternary.Van z (6 * m)) (he : u = z - v ^ 2)
  (hc : WittCarryAtlas.Ternary.Van (j - (v ^ 3 + t)) (12 * m)) (hf : WittCarryAtlas.Ternary.Van (v ^ 5 + t) (12 * m))
  (hb : WittCarryAtlas.Ternary.Van (h - (j - v ^ 4 + v ^ 5)) (12 * m)) :
  WittCarryAtlas.Ternary.Van (h + u ^ 2 - (v ^ 3 + v ^ 2 * z)) (12 * m)

WittCarryAtlas.Ratios.turn_square {m : ℕ} {z v j : Polynomial (ZMod 3)} (hv : WittCarryAtlas.Ternary.Van v (2 * m))
  (hz : WittCarryAtlas.Ternary.Van z (6 * m)) (hr : WittCarryAtlas.Ternary.Van j (6 * m))
  (hc : WittCarryAtlas.Ternary.Van (j - (v ^ 3 + v ^ 2 * z)) (12 * m)) :
  WittCarryAtlas.Ternary.Van (j ^ 2 - (v ^ 6 - v ^ 5 * z)) (18 * m)

WittCarryAtlas.Ratios.bridge_window {m : ℕ} {x y z u v j h t : Polynomial (ZMod 3)}
  (hv : WittCarryAtlas.Ternary.Van v (2 * m)) (hz : WittCarryAtlas.Ternary.Van z (6 * m))
  (hy : WittCarryAtlas.Ternary.Van y (6 * m)) (he : u = z - v ^ 2)
  (hc : WittCarryAtlas.Ternary.Van (v ^ 3 - -x ^ 6) (9 * m)) (hf : WittCarryAtlas.Ternary.Van (v ^ 5 + t) (12 * m))
  (ha : WittCarryAtlas.Ternary.Van (y - (z - x ^ 6)) (8 * m))
  (hs : WittCarryAtlas.Ternary.Van (j ^ 2 - (v ^ 6 - v ^ 5 * z)) (18 * m))
  (hb : WittCarryAtlas.Ternary.Van (h - (u ^ 3 - u ^ 4)) (18 * m)) :
  WittCarryAtlas.Ternary.Van (h + j ^ 2 - t * y) (18 * m)

WittCarryAtlas.Ratios.two_A (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (w ++ [2]) = WittCarryAtlas.Witt.B w + WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.Ratios.two_B {w : List (ZMod 3)} {n : ℕ} (hn : n ≤ 7 * WittCarryAtlas.Ternary.depth w)
  (he : n ≤ 4 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Ternary.secondDepth w)
  (hx : n ≤ 2 * WittCarryAtlas.Ternary.depth w + 2 * WittCarryAtlas.Ternary.secondDepth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (w ++ [2]) -
      (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 4 + WittCarryAtlas.Witt.A w ^ 5))
    n

WittCarryAtlas.Ratios.branch_A (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.branch w) =
    WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.S w) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.I w) ^ 2

WittCarryAtlas.Ratios.Wing.last {w : List (ZMod 3)} {l : ℕ} (hw : WittCarryAtlas.Ratios.Wing w l) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.turn w) -
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.branch w) ^ 3 -
        WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.branch w) ^ 4))
    (18 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Wing.bridge {w : List (ZMod 3)} {l : ℕ} (hw : WittCarryAtlas.Ratios.Wing w l) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.rightArm w) -
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 10 +
          WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w) ^ 11) *
        WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Y w))
    (18 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.Wing.right {w : List (ZMod 3)} {l : ℕ} (hw : WittCarryAtlas.Ratios.Wing w l) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.rightArm w) = 10 * WittCarryAtlas.Ternary.depth w + l ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.rightArm w) = 18 * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.headBlock (w : List (ZMod 3)) (k : ℕ) : List (ZMod 3)

WittCarryAtlas.Ratios.F (w : List (ZMod 3)) (k : ℕ) : List (ZMod 3)

WittCarryAtlas.Ratios.F_word (w : List (ZMod 3)) (k : ℕ) :
  WittCarryAtlas.Ratios.F w k = WittCarryAtlas.Ratios.headBlock w k ++ [1, 1, 0, 1, 0, 1, 1]

WittCarryAtlas.Ratios.G (w : List (ZMod 3)) (k : ℕ) : List (ZMod 3)

WittCarryAtlas.Ratios.G_word (w : List (ZMod 3)) (k : ℕ) :
  WittCarryAtlas.Ratios.G w k = WittCarryAtlas.Ratios.headBlock w k ++ [1, 1, 0, 1, 0, 1]

WittCarryAtlas.Ratios.E (w : List (ZMod 3)) (k : ℕ) : List (ZMod 3)

WittCarryAtlas.Ratios.E_word (w : List (ZMod 3)) (k : ℕ) :
  WittCarryAtlas.Ratios.E w k = WittCarryAtlas.Ratios.headBlock w k ++ [1, 2, 2, 2, 0, 1, 1]

WittCarryAtlas.Ratios.D (w : List (ZMod 3)) (k : ℕ) : List (ZMod 3)

WittCarryAtlas.Ratios.D_word (w : List (ZMod 3)) (k : ℕ) :
  WittCarryAtlas.Ratios.D w k = WittCarryAtlas.Ratios.headBlock w k ++ [1, 2, 2, 2, 0, 1]

WittCarryAtlas.Ratios.Admissible.wing {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.Wing (WittCarryAtlas.Ratios.stem w k) (WittCarryAtlas.Ratios.tau w k) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.stem w k) = WittCarryAtlas.Ratios.M w k

WittCarryAtlas.Ratios.finish_single {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : 3 * WittCarryAtlas.Ternary.secondDepth w < 4 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.I w) = 2 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.I w) = 3 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.Admissible.blockF {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.F w k) = 54 * WittCarryAtlas.Ratios.M w k ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.F w k) = 12 * WittCarryAtlas.Ratios.tau w k ∧
      WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.F w k)

WittCarryAtlas.Ratios.Admissible.blockG {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) (hg : 27 * WittCarryAtlas.Ratios.M w k < 4 * WittCarryAtlas.Ratios.tau w k) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.G w k) = 4 * WittCarryAtlas.Ratios.tau w k ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.G w k) = 54 * WittCarryAtlas.Ratios.M w k ∧
      WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.G w k)

WittCarryAtlas.Ratios.Admissible.blockE {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.E w k) = 54 * WittCarryAtlas.Ratios.M w k ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.E w k) = 6 * WittCarryAtlas.Ratios.lam w k ∧
      WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.E w k)

WittCarryAtlas.Ratios.Admissible.blockD {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.D w k) = 2 * WittCarryAtlas.Ratios.lam w k ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.D w k) = 54 * WittCarryAtlas.Ratios.M w k ∧
      WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.D w k)

WittCarryAtlas.Ratios.Admissible.FG {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w) (hk : 1 ≤ k) :
  (27 * WittCarryAtlas.Ratios.M w k < 4 * WittCarryAtlas.Ratios.tau w k ↔
      3 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.F w k) <
        2 * WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.F w k)) ∧
    (27 * WittCarryAtlas.Ratios.M w k < 4 * WittCarryAtlas.Ratios.tau w k →
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.F w k) *
          WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.G w k) =
        3 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.F w k) *
          WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.G w k))

WittCarryAtlas.Ratios.Admissible.ED {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w) (hk : 1 ≤ k) :
  WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.E w k) *
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.D w k) =
    3 * WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.E w k) *
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.D w k)

WittCarryAtlas.Ratios.seed_blocks {k : ℕ} (hk : 1 ≤ k) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.F WittCarryAtlas.Ratios.seed k) = 324 * 2 ^ k ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.F WittCarryAtlas.Ratios.seed k) = 576 * 2 ^ k - 144 ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.E WittCarryAtlas.Ratios.seed k) = 324 * 2 ^ k ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.E WittCarryAtlas.Ratios.seed k) = 648 * 2 ^ k - 72

WittCarryAtlas.Ratios.family : ℕ → List (ZMod 3)

WittCarryAtlas.Ratios.family_orders (n : ℕ) :
  WittCarryAtlas.Ratios.Admissible (WittCarryAtlas.Ratios.family n) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.family n) = 6 * 108 ^ n ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.family n) = 8 * 108 ^ n + 4 * 36 ^ n

WittCarryAtlas.Ratios.ratio (w : List (ZMod 3)) : ℚ

WittCarryAtlas.Ratios.family_ratio (n : ℕ) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.family n) = 4 / 3 + 2 / 3 ^ (n + 1)

WittCarryAtlas.Ratios.family_limit :
  Filter.Tendsto (fun n => WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.family n)) Filter.atTop (nhds (4 / 3))

WittCarryAtlas.Ratios.Interior.finish {w : List (ZMod 3)} {b : ZMod 3} (hw : WittCarryAtlas.Ratios.Interior w)
  (hb : b ≠ 0) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w ++ [b]) = 6 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.S w ++ [b]) = 9 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ratios.S w ++ [b]) = WittCarryAtlas.Ternary.secondSign w

WittCarryAtlas.Ratios.finish_triple {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Interior w) :
  WittCarryAtlas.Ternary.depth (w ++ [0, 1, 1, 1]) = 6 * WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.secondDepth (w ++ [0, 1, 1, 1]) = 9 * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.low_rows {w : List (ZMod 3)} {i s : ℕ} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hu : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w) (hs : 2 ≤ s)
  (hi : i < (2 * s + 1) * WittCarryAtlas.Ternary.secondDepth w)
  (hm : i < (2 * s + 5) * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.AtWeight (WittCarryAtlas.Ternary.errorRow w (s + 2)) i 0

WittCarryAtlas.Ratios.low_tail {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hu : 2 * WittCarryAtlas.Ternary.secondDepth w < 3 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) =
          3 * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.zeroTail (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ratios.zero_law {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w)
  (hc :
    3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w →
      WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w)
  (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w (2 + g)) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w (2 + g)) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (2 + g)) =
          min (3 * WittCarryAtlas.Ternary.secondDepth w) (5 * WittCarryAtlas.Ternary.depth w) +
            2 * g * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w (2 + g)) =
          (-1) ^ g * WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w)

WittCarryAtlas.Ratios.zero_law_iff {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  (∀ (g : ℕ),
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w (2 + g)) =
        min (3 * WittCarryAtlas.Ternary.secondDepth w) (5 * WittCarryAtlas.Ternary.depth w) +
          2 * g * WittCarryAtlas.Ternary.depth w) ↔
    3 * WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w →
      WittCarryAtlas.Ternary.secondSign w ≠ WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Ratios.odd_family (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap [1] (g + 1)) = 2 ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap [1] (g + 1)) = (2 * (g + 1) + 1) * 2

WittCarryAtlas.Ratios.even_family (g : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap [1, 2, 0, 1, 1] (2 + g)) = 18 ∧
    WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap [1, 2, 0, 1, 1] (2 + g)) = 2 * (2 + g) * 18

WittCarryAtlas.Ratios.endpoint_obstruction :
  WittCarryAtlas.Ternary.tied [1] ∧
    WittCarryAtlas.Ternary.unitEnd [1] ∧
      3 * WittCarryAtlas.Ternary.secondDepth [1] < WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y [1]) ∧
        ¬WittCarryAtlas.Ratios.Admissible [1]

WittCarryAtlas.Ratios.endpoint_blocks :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Y (WittCarryAtlas.Ratios.I [1])) = 29 ∧
    WittCarryAtlas.Ratios.tau [1] 1 = 28 ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.F [1] 1) = 216 ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.F [1] 1) = 348 ∧
          WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.E [1] 1) = 216 ∧
            WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.E [1] 1) = 414

WittCarryAtlas.Ratios.Descent.Central (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.Switch (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.allowed (e : Bool) (h : ℕ) : Prop

WittCarryAtlas.Ratios.Descent.offset (e : Bool) : ℤ

WittCarryAtlas.Ratios.Descent.forward (e : Bool) (h : ℕ) (y : ℚ) : ℚ

WittCarryAtlas.Ratios.Descent.back (e : Bool) (h : ℕ) (x : ℚ) : ℚ

WittCarryAtlas.Ratios.Descent.Closed (P : ℚ → Prop) : Prop

WittCarryAtlas.Ratios.Descent.Bad (P : ℚ → Prop) (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.switch_pair {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Switch x) :
  WittCarryAtlas.Ratios.Descent.Switch (27 / x) ∧ 27 / (27 / x) = x

WittCarryAtlas.Ratios.Descent.inverse (e : Bool) (h : ℕ) (x : ℚ) :
  WittCarryAtlas.Ratios.Descent.forward e h (WittCarryAtlas.Ratios.Descent.back e h x) = x

WittCarryAtlas.Ratios.Descent.back_forward (e : Bool) (h : ℕ) (y : ℚ) :
  WittCarryAtlas.Ratios.Descent.back e h (WittCarryAtlas.Ratios.Descent.forward e h y) = y

WittCarryAtlas.Ratios.Descent.forward_bounds {y : ℚ} {h : ℕ} {e : Bool} (ha : WittCarryAtlas.Ratios.Descent.allowed e h)
  (hy : WittCarryAtlas.Ratios.Descent.Central y) :
  4 < WittCarryAtlas.Ratios.Descent.forward e h y ∧
    WittCarryAtlas.Ratios.Descent.forward e h y < 6 ∧
      if e = true then 16 < 3 * WittCarryAtlas.Ratios.Descent.forward e h y
      else 3 * WittCarryAtlas.Ratios.Descent.forward e h y < 16

WittCarryAtlas.Ratios.Descent.Closed.special {P : ℚ → Prop} (hp : WittCarryAtlas.Ratios.Descent.Closed P) : P (16 / 3)

WittCarryAtlas.Ratios.Descent.doubling {x : ℚ} (hl : 0 < x) (hu : x < 4) :
  ∃ h, 2 ≤ 2 ^ h * x ∧ 2 ^ h * x < 4 ∧ ∀ j < h, 2 ^ j * x < 2

WittCarryAtlas.Ratios.Descent.Bad.strict {P : ℚ → Prop} {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Bad P x)
  (hp : WittCarryAtlas.Ratios.Descent.Closed P) : 4 < x ∧ x < 6

WittCarryAtlas.Ratios.Descent.Bad.swap {P : ℚ → Prop} {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Bad P x)
  (hp : WittCarryAtlas.Ratios.Descent.Closed P) (hs : WittCarryAtlas.Ratios.Descent.Switch x) :
  WittCarryAtlas.Ratios.Descent.Bad P (27 / x)

WittCarryAtlas.Ratios.Descent.Bad.move {P : ℚ → Prop} {x : ℚ} {h : ℕ} {e : Bool}
  (hx : WittCarryAtlas.Ratios.Descent.Bad P x) (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (ha : WittCarryAtlas.Ratios.Descent.allowed e h)
  (hy : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.back e h x)) :
  WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.back e h x)

WittCarryAtlas.Ratios.Descent.Bad.next {P : ℚ → Prop} {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Bad P x)
  (hp : WittCarryAtlas.Ratios.Descent.Closed P) :
  ∃ e h,
    WittCarryAtlas.Ratios.Descent.allowed e h ∧
      WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.back e h x) ∧ (0 < h → 14 / 3 < x)

WittCarryAtlas.Ratios.Descent.Block : Type

WittCarryAtlas.Ratios.Descent.Legal : List WittCarryAtlas.Ratios.Descent.Block → ℚ → Prop

WittCarryAtlas.Ratios.Descent.Reachable (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.Legal.toggle {x : ℚ} {p : List WittCarryAtlas.Ratios.Descent.Block}
  (hl : WittCarryAtlas.Ratios.Descent.Legal p (27 / x)) (hs : WittCarryAtlas.Ratios.Descent.Switch x) :
  ∃ q, WittCarryAtlas.Ratios.Descent.Legal q x ∧ q.length = p.length

WittCarryAtlas.Ratios.Descent.reachable_closed :
  WittCarryAtlas.Ratios.Descent.Closed WittCarryAtlas.Ratios.Descent.Reachable

WittCarryAtlas.Ratios.Descent.frac (a b : ℤ) : ℚ

WittCarryAtlas.Ratios.Descent.S (P : ℚ → Prop) (b t a : ℤ) : Prop

WittCarryAtlas.Ratios.Descent.num (e : Bool) (h : ℕ) (a b : ℤ) : ℤ

WittCarryAtlas.Ratios.Descent.Base (P : ℚ → Prop) (b : ℤ) : Prop

WittCarryAtlas.Ratios.Descent.Smaller (P : ℚ → Prop) (b : ℤ) : Prop

WittCarryAtlas.Ratios.Descent.frac_bounds {P : ℚ → Prop} {a b : ℤ} (hb : 0 < b)
  (ha : WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.frac a b)) : 4 * b < a ∧ a ≤ 6 * b

WittCarryAtlas.Ratios.Descent.num_step {b : ℤ} (hb : 0 < b) (e : Bool) (h : ℕ) (a : ℤ) :
  WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.num e h a b) b =
    WittCarryAtlas.Ratios.Descent.back e h (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.maximum {P : ℚ → Prop} {b t : ℤ} (hb : 0 < b)
  (hs : ∃ a, WittCarryAtlas.Ratios.Descent.S P b t a) :
  ∃ a, WittCarryAtlas.Ratios.Descent.S P b t a ∧ ∀ (z : ℤ), WittCarryAtlas.Ratios.Descent.S P b t z → z ≤ a

WittCarryAtlas.Ratios.Descent.positive_step {P : ℚ → Prop} {a b t : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ht : t ∣ 8) (ha : WittCarryAtlas.Ratios.Descent.S P b t a)
  (hm : ∀ (z : ℤ), WittCarryAtlas.Ratios.Descent.S P b t z → z ≤ a) :
  WittCarryAtlas.Ratios.Descent.Switch (WittCarryAtlas.Ratios.Descent.frac a b) ∧
    ∃ e h,
      WittCarryAtlas.Ratios.Descent.Bad P
        (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.num e (h + 1) a b) b)

WittCarryAtlas.Ratios.Descent.eight_empty {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) : ¬∃ a, WittCarryAtlas.Ratios.Descent.S P b 8 a

WittCarryAtlas.Ratios.Descent.four_exists {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (hs : ∃ a, WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.frac a b)) :
  ∃ a, WittCarryAtlas.Ratios.Descent.S P b 4 a

WittCarryAtlas.Ratios.Descent.dyadic_step {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ih : ∀ (a : ℤ), ¬WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.frac a b)) (a : ℤ) :
  ¬WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.frac a (b * 2))

WittCarryAtlas.Ratios.Descent.jump (e : Bool) (a b : ℤ) : ℤ

WittCarryAtlas.Ratios.Descent.pull (e : Bool) (x : ℚ) : ℚ

WittCarryAtlas.Ratios.Descent.pull_jump {b : ℤ} (hb : 0 < b) (e : Bool) (a : ℤ) :
  WittCarryAtlas.Ratios.Descent.pull e
      (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.jump e a b) b) =
    WittCarryAtlas.Ratios.Descent.frac a b

WittCarryAtlas.Ratios.Descent.four_residue {P : ℚ → Prop} {a b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) (ha : WittCarryAtlas.Ratios.Descent.S P b 4 a) :
  a % 8 = 4

WittCarryAtlas.Ratios.Descent.four_step {P : ℚ → Prop} {a b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) (ha : WittCarryAtlas.Ratios.Descent.S P b 4 a) :
  ∃ e, WittCarryAtlas.Ratios.Descent.S P b 4 (WittCarryAtlas.Ratios.Descent.jump e a b)

WittCarryAtlas.Ratios.Descent.four_top {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P) (hb : 0 < b)
  (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) (hs : ∃ a, WittCarryAtlas.Ratios.Descent.S P b 4 a) :
  (∃ a,
      WittCarryAtlas.Ratios.Descent.S P b 4 a ∧
        WittCarryAtlas.Ratios.Descent.S P b 4 (WittCarryAtlas.Ratios.Descent.jump true a b)) ∧
    ∀ (z : ℤ), WittCarryAtlas.Ratios.Descent.S P b 4 z → WittCarryAtlas.Ratios.Descent.frac z b ≤ 28 / 5

WittCarryAtlas.Ratios.Descent.base_induction {P : ℚ → Prop} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (close :
    ∀ (b : ℤ),
      0 < b →
        ¬2 ∣ b → WittCarryAtlas.Ratios.Descent.Smaller P b → (∃ a, WittCarryAtlas.Ratios.Descent.S P b 4 a) → False)
  (b : ℤ) (hb : 0 < b) : WittCarryAtlas.Ratios.Descent.Base P b

WittCarryAtlas.Ratios.Descent.Point : Type

WittCarryAtlas.Ratios.Descent.val (p : WittCarryAtlas.Ratios.Descent.Point) : ℚ

WittCarryAtlas.Ratios.Descent.liftPoint (e : Bool) (p : WittCarryAtlas.Ratios.Descent.Point) :
  WittCarryAtlas.Ratios.Descent.Point

WittCarryAtlas.Ratios.Descent.endpoint (w : List Bool) (p : WittCarryAtlas.Ratios.Descent.Point) :
  WittCarryAtlas.Ratios.Descent.Point

WittCarryAtlas.Ratios.Descent.lo (w : List Bool) : WittCarryAtlas.Ratios.Descent.Point

WittCarryAtlas.Ratios.Descent.hi (w : List Bool) : WittCarryAtlas.Ratios.Descent.Point

WittCarryAtlas.Ratios.Descent.lift_val (e : Bool) (p : WittCarryAtlas.Ratios.Descent.Point) (hp : 0 < p.2) :
  0 < (WittCarryAtlas.Ratios.Descent.liftPoint e p).2 ∧
    WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.liftPoint e p) =
      WittCarryAtlas.Ratios.Descent.pull e (WittCarryAtlas.Ratios.Descent.val p)

WittCarryAtlas.Ratios.Descent.endpoint_val (w : List Bool) (p : WittCarryAtlas.Ratios.Descent.Point) (hp : 0 < p.2) :
  0 < (WittCarryAtlas.Ratios.Descent.endpoint w p).2 ∧
    WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.endpoint w p) =
      List.foldr WittCarryAtlas.Ratios.Descent.pull (WittCarryAtlas.Ratios.Descent.val p) w

WittCarryAtlas.Ratios.Descent.pull_mono {x y : ℚ} (w : List Bool) (h : x ≤ y) :
  List.foldr WittCarryAtlas.Ratios.Descent.pull x w ≤ List.foldr WittCarryAtlas.Ratios.Descent.pull y w

WittCarryAtlas.Ratios.Descent.cylinder {x : ℚ} (w : List Bool) (hl : 4 ≤ x) (hu : x ≤ 28 / 5) :
  WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.lo w) ≤
      List.foldr WittCarryAtlas.Ratios.Descent.pull x w ∧
    List.foldr WittCarryAtlas.Ratios.Descent.pull x w ≤
      WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.hi w)

WittCarryAtlas.Ratios.Descent.value (A B : ℤ) (x : ℚ) : ℚ

WittCarryAtlas.Ratios.Descent.top (A B : ℤ) (p : WittCarryAtlas.Ratios.Descent.Point) : ℤ

WittCarryAtlas.Ratios.Descent.inside (A B : ℤ) (p : WittCarryAtlas.Ratios.Descent.Point) : Bool

WittCarryAtlas.Ratios.Descent.exitTest (A B D : ℤ) (p : WittCarryAtlas.Ratios.Descent.Point) : Bool

WittCarryAtlas.Ratios.Descent.value_frac {a b A B : ℤ} (ha : 0 < a) :
  WittCarryAtlas.Ratios.Descent.value A B (WittCarryAtlas.Ratios.Descent.frac a b) =
    WittCarryAtlas.Ratios.Descent.frac (A * b + B * a) a

WittCarryAtlas.Ratios.Descent.inside_sound {A B : ℤ} {p : WittCarryAtlas.Ratios.Descent.Point} (hp : 0 < p.1)
  (ht : WittCarryAtlas.Ratios.Descent.inside A B p = true) :
  WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.value A B (WittCarryAtlas.Ratios.Descent.val p))

WittCarryAtlas.Ratios.Descent.exit_sound {A B D : ℤ} {p : WittCarryAtlas.Ratios.Descent.Point} (hp : 0 < p.1)
  (hq : 0 < p.2) (ht : WittCarryAtlas.Ratios.Descent.exitTest A B D p = true) :
  WittCarryAtlas.Ratios.Descent.Switch (WittCarryAtlas.Ratios.Descent.value A B (WittCarryAtlas.Ratios.Descent.val p)) ∧
    0 < ↑A + ↑B * WittCarryAtlas.Ratios.Descent.val p ∧ ↑A + ↑B * WittCarryAtlas.Ratios.Descent.val p < ↑D

WittCarryAtlas.Ratios.Descent.value_anti {x y : ℚ} {A B : ℤ} (hA : 0 ≤ A) (hx : 0 < x) (hy : x ≤ y) :
  WittCarryAtlas.Ratios.Descent.value A B y ≤ WittCarryAtlas.Ratios.Descent.value A B x

WittCarryAtlas.Ratios.Descent.linear_window {x : ℚ} {A B D : ℤ} {l u : ℚ} (hl : l ≤ x) (hu : x ≤ u)
  (h₁ : 0 < ↑A + ↑B * l ∧ ↑A + ↑B * l < ↑D) (h₂ : 0 < ↑A + ↑B * u ∧ ↑A + ↑B * u < ↑D) :
  0 < ↑A + ↑B * x ∧ ↑A + ↑B * x < ↑D

WittCarryAtlas.Ratios.Descent.Route : Type

WittCarryAtlas.Ratios.Descent.Row : Type

WittCarryAtlas.Ratios.Descent.nextA (h : ℕ) (A : ℤ) : ℤ

WittCarryAtlas.Ratios.Descent.nextB (e : Bool) (h : ℕ) (B : ℤ) : ℤ

WittCarryAtlas.Ratios.Descent.testRoute (l u : WittCarryAtlas.Ratios.Descent.Point) (C H D : ℤ) :
  WittCarryAtlas.Ratios.Descent.Route → ℤ → ℤ → Bool

WittCarryAtlas.Ratios.Descent.startTest (p : WittCarryAtlas.Ratios.Descent.Point) : Bool

WittCarryAtlas.Ratios.Descent.valid (row : WittCarryAtlas.Ratios.Descent.Row) : Bool

WittCarryAtlas.Ratios.Descent.start_sound {l : WittCarryAtlas.Ratios.Descent.Point}
  (hs : WittCarryAtlas.Ratios.Descent.startTest l = true) :
  0 < l.1 ∧ 0 < l.2 ∧ WittCarryAtlas.Ratios.Descent.Switch (WittCarryAtlas.Ratios.Descent.val l)

WittCarryAtlas.Ratios.Descent.next_value (e : Bool) (h : ℕ) (A B : ℤ) (x : ℚ) :
  WittCarryAtlas.Ratios.Descent.value (WittCarryAtlas.Ratios.Descent.nextA h A)
      (WittCarryAtlas.Ratios.Descent.nextB e h B) x =
    WittCarryAtlas.Ratios.Descent.back e h (WittCarryAtlas.Ratios.Descent.value A B x)

WittCarryAtlas.Ratios.Descent.route_sound {P : ℚ → Prop} {x : ℚ} {A B C H D : ℤ}
  {l u : WittCarryAtlas.Ratios.Descent.Point} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (sl : WittCarryAtlas.Ratios.Descent.startTest l = true) (su : WittCarryAtlas.Ratios.Descent.startTest u = true)
  (hl : WittCarryAtlas.Ratios.Descent.val l ≤ x) (hu : x ≤ WittCarryAtlas.Ratios.Descent.val u)
  (r : WittCarryAtlas.Ratios.Descent.Route) (ht : WittCarryAtlas.Ratios.Descent.testRoute l u C H D r A B = true)
  (ha : 0 ≤ A) (hy : WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.value A B x)) :
  WittCarryAtlas.Ratios.Descent.Bad P (27 / WittCarryAtlas.Ratios.Descent.value C H x) ∧
    0 < ↑C + ↑H * x ∧ ↑C + ↑H * x < ↑D

WittCarryAtlas.Ratios.Descent.valid_window {P : ℚ → Prop} {x : ℚ} {C H D : ℤ} {w : List Bool}
  {r : WittCarryAtlas.Ratios.Descent.Route} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hx : WittCarryAtlas.Ratios.Descent.Bad P x) (ht : WittCarryAtlas.Ratios.Descent.valid (w, r, C, H, D) = true)
  (hl : WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.lo w) ≤ x)
  (hu : x ≤ WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.hi w)) :
  WittCarryAtlas.Ratios.Descent.Bad P (27 / WittCarryAtlas.Ratios.Descent.value C H x) ∧
    0 < ↑C + ↑H * x ∧ ↑C + ↑H * x < ↑D

WittCarryAtlas.Ratios.Descent.residue_test {A B D : ℤ} :
  (∀ (a b : ℤ), a % 8 = 4 → ¬2 ∣ b → D ∣ A * b + B * a) ↔ D ∣ A + 4 * B ∧ D ∣ 8 * B

WittCarryAtlas.Ratios.Descent.smaller_exit {P : ℚ → Prop} {a b D : ℤ} (ih : WittCarryAtlas.Ratios.Descent.Smaller P b)
  (hd : D = 32 ∨ D = 64) (hn : D ∣ a) (hl : 0 < a) (hu : a < D * b) (z : ℤ) :
  ¬WittCarryAtlas.Ratios.Descent.Bad P (WittCarryAtlas.Ratios.Descent.frac z a)

WittCarryAtlas.Ratios.Descent.row_excludes {P : ℚ → Prop} {a b A B D : ℤ} {w : List Bool}
  {r : WittCarryAtlas.Ratios.Descent.Route} (hp : WittCarryAtlas.Ratios.Descent.Closed P) (hb : 0 < b) (ho : ¬2 ∣ b)
  (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) (ha : WittCarryAtlas.Ratios.Descent.S P b 4 a)
  (ht : WittCarryAtlas.Ratios.Descent.valid (w, r, A, B, D) = true)
  (hl : WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.lo w) ≤ WittCarryAtlas.Ratios.Descent.frac a b)
  (hu :
    WittCarryAtlas.Ratios.Descent.frac a b ≤ WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.hi w)) :
  False

WittCarryAtlas.Ratios.Descent.route_guards {x : ℚ} {h : ℕ} {e : Bool} (ha : WittCarryAtlas.Ratios.Descent.allowed e h)
  (hc : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.back e h x)) :
  4 < x ∧
    x < 6 ∧
      (if e = true then 16 < 3 * x else 3 * x < 16) ∧
        2 ≤ 2 ^ h * (↑(WittCarryAtlas.Ratios.Descent.offset e) - 3 * x) ∧
          2 ^ h * (↑(WittCarryAtlas.Ratios.Descent.offset e) - 3 * x) < 4

WittCarryAtlas.Ratios.Descent.table : List WittCarryAtlas.Ratios.Descent.Row

WittCarryAtlas.Ratios.Descent.table_valid :
  WittCarryAtlas.Ratios.Descent.table.all WittCarryAtlas.Ratios.Descent.valid = true

WittCarryAtlas.Ratios.Descent.table_size :
  WittCarryAtlas.Ratios.Descent.table.length = 52 ∧
    (List.filter (fun r => r.2.2.2.2 == 32) WittCarryAtlas.Ratios.Descent.table).length = 48 ∧
      (List.filter (fun r => r.2.2.2.2 == 64) WittCarryAtlas.Ratios.Descent.table).length = 4

WittCarryAtlas.Ratios.Descent.hit (rows : List WittCarryAtlas.Ratios.Descent.Row) (rev : List Bool) : Bool

WittCarryAtlas.Ratios.Descent.combine : Option (ℕ × ℕ) → Option (ℕ × ℕ) → Option (ℕ × ℕ)

WittCarryAtlas.Ratios.Descent.tree (rows : List WittCarryAtlas.Ratios.Descent.Row) : ℕ → List Bool → Option (ℕ × ℕ)

WittCarryAtlas.Ratios.Descent.Occurs (rows : List WittCarryAtlas.Ratios.Descent.Row) (w : List Bool) : Prop

WittCarryAtlas.Ratios.Descent.hit_sound {rows : List WittCarryAtlas.Ratios.Descent.Row} {rev : List Bool}
  (ht : WittCarryAtlas.Ratios.Descent.hit rows rev = true) (tail : List Bool) :
  WittCarryAtlas.Ratios.Descent.Occurs rows (rev.reverse ++ tail)

WittCarryAtlas.Ratios.Descent.tree_sound {rows : List WittCarryAtlas.Ratios.Descent.Row} {rev : List Bool} {n : ℕ}
  (ht : WittCarryAtlas.Ratios.Descent.tree rows n rev ≠ none) (tail : List Bool) (hl : tail.length = n) :
  WittCarryAtlas.Ratios.Descent.Occurs rows (rev.reverse ++ tail)

WittCarryAtlas.Ratios.Descent.tree_checked :
  WittCarryAtlas.Ratios.Descent.tree WittCarryAtlas.Ratios.Descent.table 15 [true] = some (108, 215)

WittCarryAtlas.Ratios.Descent.coverage (tail : List Bool) (hl : tail.length = 15) :
  ∃ row ∈ WittCarryAtlas.Ratios.Descent.table,
    WittCarryAtlas.Ratios.Descent.valid row = true ∧ ∃ left right, true :: tail = left ++ row.1 ++ right

WittCarryAtlas.Ratios.Descent.coverage_sharp :
  ∃ tail, tail.length = 14 ∧ ¬WittCarryAtlas.Ratios.Descent.Occurs WittCarryAtlas.Ratios.Descent.table (true :: tail)

WittCarryAtlas.Ratios.Descent.Walk (Q : ℤ → Prop) (b : ℤ) : ℤ → List Bool → Prop

WittCarryAtlas.Ratios.Descent.walk_exists {a b : ℤ} {Q : ℤ → Prop}
  (step : ∀ (z : ℤ), Q z → ∃ e, Q (WittCarryAtlas.Ratios.Descent.jump e z b)) (ha : Q a) (n : ℕ) :
  ∃ w, w.length = n ∧ WittCarryAtlas.Ratios.Descent.Walk Q b a w

WittCarryAtlas.Ratios.Descent.Walk.drop {a b : ℤ} {Q : ℤ → Prop} {w : List Bool} (l : List Bool)
  (hw : WittCarryAtlas.Ratios.Descent.Walk Q b a (l ++ w)) : ∃ z, WittCarryAtlas.Ratios.Descent.Walk Q b z w

WittCarryAtlas.Ratios.Descent.Walk.start {a b : ℤ} {Q : ℤ → Prop} {w : List Bool}
  (hw : WittCarryAtlas.Ratios.Descent.Walk Q b a w) : Q a

WittCarryAtlas.Ratios.Descent.Walk.segment {a b : ℤ} {Q : ℤ → Prop} {w : List Bool} (hb : 0 < b) (m : List Bool)
  (hw : WittCarryAtlas.Ratios.Descent.Walk Q b a (m ++ w)) :
  ∃ z,
    Q z ∧
      WittCarryAtlas.Ratios.Descent.frac a b =
        List.foldr WittCarryAtlas.Ratios.Descent.pull (WittCarryAtlas.Ratios.Descent.frac z b) m

WittCarryAtlas.Ratios.Descent.Walk.locate {a b : ℤ} {Q : ℤ → Prop} (hb : 0 < b)
  (band : ∀ (z : ℤ), Q z → 4 ≤ WittCarryAtlas.Ratios.Descent.frac z b ∧ WittCarryAtlas.Ratios.Descent.frac z b ≤ 28 / 5)
  (l m r : List Bool) (hw : WittCarryAtlas.Ratios.Descent.Walk Q b a (l ++ m ++ r)) :
  ∃ z,
    Q z ∧
      WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.lo m) ≤ WittCarryAtlas.Ratios.Descent.frac z b ∧
        WittCarryAtlas.Ratios.Descent.frac z b ≤ WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.hi m)

WittCarryAtlas.Ratios.Descent.four_empty {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) (ho : ¬2 ∣ b) (ih : WittCarryAtlas.Ratios.Descent.Smaller P b) :
  ¬∃ a, WittCarryAtlas.Ratios.Descent.S P b 4 a

WittCarryAtlas.Ratios.Descent.Closed.all_bases {P : ℚ → Prop} {b : ℤ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hb : 0 < b) : WittCarryAtlas.Ratios.Descent.Base P b

WittCarryAtlas.Ratios.Descent.Closed.central {P : ℚ → Prop} {x : ℚ} (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hx : WittCarryAtlas.Ratios.Descent.Central x) : P x

WittCarryAtlas.Ratios.Descent.program_exists {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Central x) :
  ∃ p, WittCarryAtlas.Ratios.Descent.Legal p x

WittCarryAtlas.Ratios.Descent.Move (x y : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.Within (G : ℚ → Prop) : ℕ → ℚ → Prop

WittCarryAtlas.Ratios.Descent.End (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.Exit (b : ℤ) (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.done_in {x : ℚ} {G : ℚ → Prop} (hg : G x) (n : ℕ) :
  WittCarryAtlas.Ratios.Descent.Within G n x

WittCarryAtlas.Ratios.Descent.Within.step {x y : ℚ} {G : ℚ → Prop} {n : ℕ}
  (hy : WittCarryAtlas.Ratios.Descent.Within G n y) (hm : WittCarryAtlas.Ratios.Descent.Move x y) :
  WittCarryAtlas.Ratios.Descent.Within G (n + 1) x

WittCarryAtlas.Ratios.Descent.Within.mono {x : ℚ} {G : ℚ → Prop} {m n : ℕ}
  (hx : WittCarryAtlas.Ratios.Descent.Within G n x) (hl : n ≤ m) : WittCarryAtlas.Ratios.Descent.Within G m x

WittCarryAtlas.Ratios.Descent.Within.closure {P : ℚ → Prop} {x : ℚ} {G : ℚ → Prop} {n : ℕ}
  (hx : WittCarryAtlas.Ratios.Descent.Within G n x) (hp : WittCarryAtlas.Ratios.Descent.Closed P)
  (hg : ∀ (z : ℚ), G z → P z) : P x

WittCarryAtlas.Ratios.Descent.next_move {x : ℚ} (hx : WittCarryAtlas.Ratios.Descent.Central x)
  (ht : ¬WittCarryAtlas.Ratios.Descent.End x) :
  ∃ e h,
    WittCarryAtlas.Ratios.Descent.allowed e h ∧
      WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.back e h x) ∧
        (0 < h → WittCarryAtlas.Ratios.Descent.Switch x)

WittCarryAtlas.Ratios.Descent.num_move {h : ℕ} {e : Bool} {a b : ℤ} (hb : 0 < b)
  (ha : WittCarryAtlas.Ratios.Descent.allowed e h)
  (hc :
    WittCarryAtlas.Ratios.Descent.Central
      (WittCarryAtlas.Ratios.Descent.back e h (WittCarryAtlas.Ratios.Descent.frac a b))) :
  WittCarryAtlas.Ratios.Descent.Central
      (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.num e h a b) b) ∧
    WittCarryAtlas.Ratios.Descent.Move (WittCarryAtlas.Ratios.Descent.frac a b)
      (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.num e h a b) b)

WittCarryAtlas.Ratios.Descent.increasing_phase {a b : ℤ} {G : ℚ → Prop} {n : ℕ} (hb : 0 < b) {Q : ℤ → Prop}
  (step :
    ∀ (z : ℤ),
      Q z →
        WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac z b) →
          WittCarryAtlas.Ratios.Descent.Within G n (WittCarryAtlas.Ratios.Descent.frac z b) ∨
            ∃ t,
              z < t ∧
                Q t ∧
                  WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac t b) ∧
                    WittCarryAtlas.Ratios.Descent.Move (WittCarryAtlas.Ratios.Descent.frac z b)
                      (WittCarryAtlas.Ratios.Descent.frac t b))
  (ha : Q a) (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within G (n + 2 * b.toNat) (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.route_cost {x : ℚ} {l u : WittCarryAtlas.Ratios.Descent.Point} {A B C H D : ℤ}
  (sl : WittCarryAtlas.Ratios.Descent.startTest l = true) (su : WittCarryAtlas.Ratios.Descent.startTest u = true)
  (hl : WittCarryAtlas.Ratios.Descent.val l ≤ x) (hu : x ≤ WittCarryAtlas.Ratios.Descent.val u)
  (r : WittCarryAtlas.Ratios.Descent.Route) (ht : WittCarryAtlas.Ratios.Descent.testRoute l u C H D r A B = true)
  (ha : 0 ≤ A) :
  WittCarryAtlas.Ratios.Descent.Switch (WittCarryAtlas.Ratios.Descent.value C H x) ∧
    (0 < ↑C + ↑H * x ∧ ↑C + ↑H * x < ↑D) ∧
      ∀ (G : ℚ → Prop),
        G (27 / WittCarryAtlas.Ratios.Descent.value C H x) →
          WittCarryAtlas.Ratios.Descent.Within G (List.length r + 1) (WittCarryAtlas.Ratios.Descent.value A B x)

WittCarryAtlas.Ratios.Descent.certificate_cost {a b C H D : ℤ} {w : List Bool} {r : WittCarryAtlas.Ratios.Descent.Route}
  (hb : 0 < b) (ho : ¬2 ∣ b) (ha : a % 8 = 4) (ht : WittCarryAtlas.Ratios.Descent.valid (w, r, C, H, D) = true)
  (hl : WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.lo w) ≤ WittCarryAtlas.Ratios.Descent.frac a b)
  (hu :
    WittCarryAtlas.Ratios.Descent.frac a b ≤ WittCarryAtlas.Ratios.Descent.val (WittCarryAtlas.Ratios.Descent.hi w)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) 16
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.eight_cost {a b : ℤ} (hb : 0 < b) (ha : 8 ∣ a)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (1 + 2 * b.toNat)
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.four_cases {a b : ℤ} (hb : 0 < b) (ha : 4 ∣ a)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (2 + 2 * b.toNat)
      (WittCarryAtlas.Ratios.Descent.frac a b) ∨
    ∃ e,
      4 ∣ WittCarryAtlas.Ratios.Descent.jump e a b ∧
        WittCarryAtlas.Ratios.Descent.Central
            (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.jump e a b) b) ∧
          WittCarryAtlas.Ratios.Descent.Move (WittCarryAtlas.Ratios.Descent.frac a b)
            (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.jump e a b) b)

WittCarryAtlas.Ratios.Descent.high_cost {a b : ℤ} (hb : 0 < b) (ha : 4 ∣ a)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) (hh : 28 * b < 5 * a) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (2 + 4 * b.toNat)
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.Band (b a : ℤ) : Prop

WittCarryAtlas.Ratios.Descent.Hard (b a : ℤ) : Prop

WittCarryAtlas.Ratios.Descent.Hard.step {a b : ℤ} (ha : WittCarryAtlas.Ratios.Descent.Hard b a) (hb : 0 < b) :
  ∃ e,
    WittCarryAtlas.Ratios.Descent.Band b (WittCarryAtlas.Ratios.Descent.jump e a b) ∧
      WittCarryAtlas.Ratios.Descent.Move (WittCarryAtlas.Ratios.Descent.frac a b)
        (WittCarryAtlas.Ratios.Descent.frac (WittCarryAtlas.Ratios.Descent.jump e a b) b)

WittCarryAtlas.Ratios.Descent.hard_walk {a b : ℤ} (hb : 0 < b) (ha : WittCarryAtlas.Ratios.Descent.Band b a) (n : ℕ)
  (hh :
    ¬WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (16 + 4 * b.toNat + n)
        (WittCarryAtlas.Ratios.Descent.frac a b)) :
  ∃ w, w.length = n ∧ WittCarryAtlas.Ratios.Descent.Walk (WittCarryAtlas.Ratios.Descent.Hard b) b a w

WittCarryAtlas.Ratios.Descent.no_hard_E {a b : ℤ} (hb : 0 < b) (ho : ¬2 ∣ b) {tail : List Bool} (hl : tail.length = 15)
  (hw : WittCarryAtlas.Ratios.Descent.Walk (WittCarryAtlas.Ratios.Descent.Hard b) b a (true :: tail)) : False

WittCarryAtlas.Ratios.Descent.four_cost {a b : ℤ} (hb : 0 < b) (ho : ¬2 ∣ b) (ha : 4 ∣ a)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (32 + 6 * b.toNat)
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.gain_cost {a b t : ℤ} {n : ℕ} (hb : 0 < b) (ht : t = 1 ∨ t = 2)
  (next :
    ∀ (z : ℤ),
      2 * t ∣ z →
        WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac z b) →
          WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) n
            (WittCarryAtlas.Ratios.Descent.frac z b))
  (ha : t ∣ a) (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (n + 1 + 2 * b.toNat)
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.odd_cost {a b : ℤ} (hb : 0 < b) (ho : ¬2 ∣ b)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a b)) :
  WittCarryAtlas.Ratios.Descent.Within (WittCarryAtlas.Ratios.Descent.Exit b) (34 + 10 * b.toNat)
    (WittCarryAtlas.Ratios.Descent.frac a b)

WittCarryAtlas.Ratios.Descent.dyadic_cost {a b : ℤ} (hb : 0 < b)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a (b * 2))) :
  WittCarryAtlas.Ratios.Descent.Within
    (fun y => WittCarryAtlas.Ratios.Descent.End y ∨ ∃ z, y = WittCarryAtlas.Ratios.Descent.frac z b)
    (1 + 2 * (b * 2).toNat) (WittCarryAtlas.Ratios.Descent.frac a (b * 2))

WittCarryAtlas.Ratios.Descent.Within.map {x : ℚ} {G H : ℚ → Prop} {n : ℕ}
  (hx : WittCarryAtlas.Ratios.Descent.Within G n x) (hc : WittCarryAtlas.Ratios.Descent.Central x)
  (f : ∀ (y : ℚ), WittCarryAtlas.Ratios.Descent.Central y → G y → H y) : WittCarryAtlas.Ratios.Descent.Within H n x

WittCarryAtlas.Ratios.Descent.budget (b : ℤ) (i : ℕ) : ℕ

WittCarryAtlas.Ratios.Descent.Bounded (b : ℤ) (i : ℕ) (x : ℚ) : Prop

WittCarryAtlas.Ratios.Descent.bounded_descent (b : ℤ) (i : ℕ) (a : ℤ) (hb : 0 < b)
  (hx : WittCarryAtlas.Ratios.Descent.Central (WittCarryAtlas.Ratios.Descent.frac a (b * 2 ^ i))) :
  WittCarryAtlas.Ratios.Descent.Bounded b i (WittCarryAtlas.Ratios.Descent.frac a (b * 2 ^ i))

WittCarryAtlas.Ratios.Descent.Bounded.sound {P : ℚ → Prop} (b : ℤ) (i : ℕ) (x : ℚ)
  (ht : WittCarryAtlas.Ratios.Descent.Bounded b i x) (hp : WittCarryAtlas.Ratios.Descent.Closed P) : P x

WittCarryAtlas.Ratios.Descent.local_budget (b : ℤ) : WittCarryAtlas.Ratios.Descent.budget b 0 ≤ 12 * b.toNat + 64

WittCarryAtlas.Ratios.positive_orders (w : List (ZMod 3)) :
  0 < WittCarryAtlas.Witt.d w ∧ WittCarryAtlas.Witt.d w < ⊤ ∧ 0 < WittCarryAtlas.Witt.e w ∧ WittCarryAtlas.Witt.e w < ⊤

WittCarryAtlas.Ratios.secondDepth_pos (w : List (ZMod 3)) : 0 < WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.ratio_pos (w : List (ZMod 3)) : 0 < WittCarryAtlas.Ratios.ratio w

WittCarryAtlas.Ratios.ratio_eq_iff {w : List (ZMod 3)} {r : ℚ} :
  WittCarryAtlas.Ratios.ratio w = r ↔ ↑(WittCarryAtlas.Ternary.secondDepth w) = r * ↑(WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.ratio_gt_iff {w : List (ZMod 3)} {r : ℚ} :
  r < WittCarryAtlas.Ratios.ratio w ↔ r * ↑(WittCarryAtlas.Ternary.depth w) < ↑(WittCarryAtlas.Ternary.secondDepth w)

WittCarryAtlas.Ratios.ratio_lt_iff {w : List (ZMod 3)} {r : ℚ} :
  WittCarryAtlas.Ratios.ratio w < r ↔ ↑(WittCarryAtlas.Ternary.secondDepth w) < r * ↑(WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Ratios.seed_ratio : WittCarryAtlas.Ratios.ratio WittCarryAtlas.Ratios.seed = 2

WittCarryAtlas.Ratios.Admissible.scaled_F {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) (h : ℕ) :
  3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.F w (h + 1)) =
    WittCarryAtlas.Ratios.Descent.forward false h (3 * WittCarryAtlas.Ratios.ratio w)

WittCarryAtlas.Ratios.Admissible.scaled_E {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.E w k) =
    WittCarryAtlas.Ratios.Descent.forward true k (3 * WittCarryAtlas.Ratios.ratio w)

WittCarryAtlas.Ratios.scaled_flip {u v : List (ZMod 3)}
  (hh :
    WittCarryAtlas.Ternary.secondDepth u * WittCarryAtlas.Ternary.secondDepth v =
      3 * WittCarryAtlas.Ternary.depth u * WittCarryAtlas.Ternary.depth v) :
  3 * WittCarryAtlas.Ratios.ratio v = 27 / (3 * WittCarryAtlas.Ratios.ratio u)

WittCarryAtlas.Ratios.Admissible.scaled_G {w : List (ZMod 3)} {h : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hs :
    WittCarryAtlas.Ratios.Descent.Switch
      (WittCarryAtlas.Ratios.Descent.forward false h (3 * WittCarryAtlas.Ratios.ratio w))) :
  WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.G w (h + 1)) ∧
    3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.G w (h + 1)) =
      27 / WittCarryAtlas.Ratios.Descent.forward false h (3 * WittCarryAtlas.Ratios.ratio w)

WittCarryAtlas.Ratios.Admissible.scaled_D {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.D w k) =
    27 / WittCarryAtlas.Ratios.Descent.forward true k (3 * WittCarryAtlas.Ratios.ratio w)

WittCarryAtlas.Ratios.appendBlock (w : List (ZMod 3)) : WittCarryAtlas.Ratios.Descent.Block → List (ZMod 3)

WittCarryAtlas.Ratios.interpret : List WittCarryAtlas.Ratios.Descent.Block → List (ZMod 3)

WittCarryAtlas.Ratios.interpret_legal {x : ℚ} {p : List WittCarryAtlas.Ratios.Descent.Block}
  (hl : WittCarryAtlas.Ratios.Descent.Legal p x) :
  WittCarryAtlas.Ratios.Admissible (WittCarryAtlas.Ratios.interpret p) ∧
    x = 3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.interpret p) ∧
      (p ≠ [] → WittCarryAtlas.Ratios.Interior (WittCarryAtlas.Ratios.interpret p))

WittCarryAtlas.Ratios.interpret_orders {x : ℚ} {p : List WittCarryAtlas.Ratios.Descent.Block}
  (hl : WittCarryAtlas.Ratios.Descent.Legal p x) :
  0 < WittCarryAtlas.Witt.d (WittCarryAtlas.Ratios.interpret p) ∧
    WittCarryAtlas.Witt.d (WittCarryAtlas.Ratios.interpret p) < ⊤ ∧
      0 < WittCarryAtlas.Witt.e (WittCarryAtlas.Ratios.interpret p) ∧
        WittCarryAtlas.Witt.e (WittCarryAtlas.Ratios.interpret p) < ⊤ ∧
          x = 3 * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.interpret p)

WittCarryAtlas.Ratios.central_realization {r : ℚ} (hl : 4 / 3 < r) (hu : r ≤ 2) :
  ∃ w,
    WittCarryAtlas.Ratios.Admissible w ∧ WittCarryAtlas.Ratios.ratio w = r ∧ (r < 2 → WittCarryAtlas.Ratios.Interior w)

WittCarryAtlas.Ratios.interior_realization {r : ℚ} (hl : 4 / 3 < r) (hu : r < 2) :
  ∃ w, WittCarryAtlas.Ratios.Interior w ∧ WittCarryAtlas.Ratios.ratio w = r

WittCarryAtlas.Ratios.pair_ratio {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : 1 < WittCarryAtlas.Ratios.ratio w) (hu : WittCarryAtlas.Ratios.ratio w < 2) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.S w) = 2 / WittCarryAtlas.Ratios.ratio w

WittCarryAtlas.Ratios.Interior.triple_ratio {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Interior w) :
  WittCarryAtlas.Ratios.ratio (w ++ [0, 1, 1, 1]) = 3 * WittCarryAtlas.Ratios.ratio w / 2

WittCarryAtlas.Ratios.ratio_1011 : WittCarryAtlas.Ratios.ratio [1, 0, 1, 1] = 1

WittCarryAtlas.Ratios.ratio_12011 : WittCarryAtlas.Ratios.ratio [1, 2, 0, 1, 1] = 4 / 3

WittCarryAtlas.Ratios.lower_realization {r : ℚ} (hl : 1 < r) (hu : r < 4 / 3) :
  ∃ w,
    WittCarryAtlas.Ratios.Interior w ∧
      WittCarryAtlas.Ratios.ratio w = 2 / r ∧ WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.S w) = r

WittCarryAtlas.Ratios.unit_realization {r : ℚ} (hl : 1 ≤ r) (hu : r < 3) :
  ∃ w, WittCarryAtlas.Ternary.unitEnd w ∧ WittCarryAtlas.Ratios.ratio w = r

WittCarryAtlas.Ratios.split_upper {r : ℚ} (hl : 3 ≤ r) : ∃ s g, 3 ≤ s ∧ s < 5 ∧ r = s + 2 * ↑g

WittCarryAtlas.Ratios.gap_ratio {w : List (ZMod 3)} (hw : WittCarryAtlas.Ternary.unitEnd w)
  (hl : 1 < WittCarryAtlas.Ratios.ratio w) (hu : WittCarryAtlas.Ratios.ratio w < 5 / 3) (g : ℕ) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ternary.gap w (2 + g)) = 3 * WittCarryAtlas.Ratios.ratio w + 2 * ↑g

WittCarryAtlas.Ratios.upper_strip {s : ℚ} (hl : 3 ≤ s) (hu : s < 5) (g : ℕ) :
  ∃ w,
    WittCarryAtlas.Ternary.unitEnd w ∧
      ∃ n, 0 < n ∧ WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ternary.gap w n) = s + 2 * ↑g

WittCarryAtlas.Ratios.upper_realization {r : ℚ} (hl : 3 ≤ r) :
  ∃ w, WittCarryAtlas.Ternary.unitEnd w ∧ ∃ n, 0 < n ∧ WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ternary.gap w n) = r

WittCarryAtlas.Ratios.realize (r : ℚ) (hr : 1 ≤ r) : ∃ w, WittCarryAtlas.Ratios.ratio w = r

WittCarryAtlas.Ratios.ratio_fraction_iff {w : List (ZMod 3)} {a b : ℕ} (hb : 0 < b) :
  WittCarryAtlas.Ratios.ratio w = ↑a / ↑b ↔
    b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.realize_nat (a b : ℕ) (hb : 0 < b) (hab : b ≤ a) :
  ∃ w,
    0 < WittCarryAtlas.Ternary.depth w ∧
      0 < WittCarryAtlas.Ternary.secondDepth w ∧
        b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w

WittCarryAtlas.Ratios.realize_orders (a b : ℕ) (hb : 0 < b) (hab : b ≤ a) :
  ∃ w,
    0 < WittCarryAtlas.Witt.d w ∧
      WittCarryAtlas.Witt.d w < ⊤ ∧
        0 < WittCarryAtlas.Witt.e w ∧
          WittCarryAtlas.Witt.e w < ⊤ ∧ ↑b * WittCarryAtlas.Witt.e w = ↑a * WittCarryAtlas.Witt.d w

WittCarryAtlas.Ratios.realize_sum {u v : List (ZMod 3)} (hu : 1 ≤ WittCarryAtlas.Ratios.ratio u)
  (hv : 1 ≤ WittCarryAtlas.Ratios.ratio v) :
  ∃ w, WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.ratio u + WittCarryAtlas.Ratios.ratio v

WittCarryAtlas.Ratios.realize_product {u v : List (ZMod 3)} (hu : 1 ≤ WittCarryAtlas.Ratios.ratio u)
  (hv : 1 ≤ WittCarryAtlas.Ratios.ratio v) :
  ∃ w, WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.ratio u * WittCarryAtlas.Ratios.ratio v

WittCarryAtlas.Ratios.realize_quotient {u v : List (ZMod 3)}
  (hq : 1 ≤ WittCarryAtlas.Ratios.ratio u / WittCarryAtlas.Ratios.ratio v) :
  ∃ w, WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.ratio u / WittCarryAtlas.Ratios.ratio v

WittCarryAtlas.Ratios.Admissible.ratio_F_one {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.F w 1) = 8 / 9 + WittCarryAtlas.Ratios.ratio w / 3

WittCarryAtlas.Ratios.Admissible.bounds {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  4 / 3 < WittCarryAtlas.Ratios.ratio w ∧ WittCarryAtlas.Ratios.ratio w ≤ 2

WittCarryAtlas.Ratios.Admissible.fixed_addition {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) (g : ℕ) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ternary.gap (WittCarryAtlas.Ratios.F w 1) (2 + g)) =
    WittCarryAtlas.Ratios.ratio w + 8 / 3 + 2 * ↑g

WittCarryAtlas.Ratios.Admissible.add_suffix {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.ratio (w ++ [0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0]) = WittCarryAtlas.Ratios.ratio w + 8 / 3

WittCarryAtlas.Ratios.Admissible.ratio_E_one {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.E w 1) = 14 / 9 + WittCarryAtlas.Ratios.ratio w / 6

WittCarryAtlas.Ratios.Admissible.F_linear {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  9 * 2 ^ k * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.F w k) =
    6 * WittCarryAtlas.Ratios.ratio w + 16 * (2 ^ k - 1)

WittCarryAtlas.Ratios.Admissible.E_linear {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  9 * 2 ^ k * WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.E w k) =
    3 * WittCarryAtlas.Ratios.ratio w + 18 * 2 ^ k - 8

WittCarryAtlas.Ratios.fixedF (k : ℕ) : ℚ

WittCarryAtlas.Ratios.fixedE (k : ℕ) : ℚ

WittCarryAtlas.Ratios.Admissible.F_fixed_iff {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.F w k) = WittCarryAtlas.Ratios.ratio w ↔
    WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.fixedF k

WittCarryAtlas.Ratios.Admissible.E_fixed_iff {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.E w k) = WittCarryAtlas.Ratios.ratio w ↔
    WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.fixedE k

WittCarryAtlas.Ratios.fixedF_interior {k : ℕ} (hk : 2 ≤ k) :
  4 / 3 < WittCarryAtlas.Ratios.fixedF k ∧ WittCarryAtlas.Ratios.fixedF k < 2

WittCarryAtlas.Ratios.fixedE_interior {k : ℕ} (hk : 1 ≤ k) :
  4 / 3 < WittCarryAtlas.Ratios.fixedE k ∧ WittCarryAtlas.Ratios.fixedE k < 2

WittCarryAtlas.Ratios.Admissible.F_one_ne {w : List (ZMod 3)} (hw : WittCarryAtlas.Ratios.Admissible w) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.F w 1) ≠ WittCarryAtlas.Ratios.ratio w

WittCarryAtlas.Ratios.Scales (f : List (ZMod 3) → List (ZMod 3)) (r : ℚ) (m : ℕ) : Prop

WittCarryAtlas.Ratios.Scales.iterate {w : List (ZMod 3)} {r : ℚ} {f : List (ZMod 3) → List (ZMod 3)} {m : ℕ}
  (hf : WittCarryAtlas.Ratios.Scales f r m) (hw : WittCarryAtlas.Ratios.Interior w)
  (hr : WittCarryAtlas.Ratios.ratio w = r) (n : ℕ) :
  WittCarryAtlas.Ratios.Interior (f^[n] w) ∧
    WittCarryAtlas.Ratios.ratio (f^[n] w) = r ∧
      WittCarryAtlas.Ternary.depth (f^[n] w) = m ^ n * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (f^[n] w) = m ^ n * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.Scales.injective {w : List (ZMod 3)} {r : ℚ} {f : List (ZMod 3) → List (ZMod 3)} {m : ℕ}
  (hf : WittCarryAtlas.Ratios.Scales f r m) (hm : 2 ≤ m) (hw : WittCarryAtlas.Ratios.Interior w)
  (hr : WittCarryAtlas.Ratios.ratio w = r) : Function.Injective fun n => f^[n] w

WittCarryAtlas.Ratios.Scales.infinite {r : ℚ} {f : List (ZMod 3) → List (ZMod 3)} {m : ℕ}
  (hf : WittCarryAtlas.Ratios.Scales f r m) (hm : 2 ≤ m) (hl : 4 / 3 < r) (hu : r < 2) :
  {w | WittCarryAtlas.Ratios.Interior w ∧ WittCarryAtlas.Ratios.ratio w = r}.Infinite

WittCarryAtlas.Ratios.F_scales {k : ℕ} (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.Scales (fun w => WittCarryAtlas.Ratios.F w k) (WittCarryAtlas.Ratios.fixedF k) (54 * 2 ^ k)

WittCarryAtlas.Ratios.E_scales {k : ℕ} (hk : 1 ≤ k) :
  WittCarryAtlas.Ratios.Scales (fun w => WittCarryAtlas.Ratios.E w k) (WittCarryAtlas.Ratios.fixedE k) (54 * 2 ^ k)

WittCarryAtlas.Ratios.infinite_F {k : ℕ} (hk : 2 ≤ k) :
  {w | WittCarryAtlas.Ratios.Interior w ∧ WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.fixedF k}.Infinite

WittCarryAtlas.Ratios.infinite_E {k : ℕ} (hk : 1 ≤ k) :
  {w | WittCarryAtlas.Ratios.Interior w ∧ WittCarryAtlas.Ratios.ratio w = WittCarryAtlas.Ratios.fixedE k}.Infinite

WittCarryAtlas.Ratios.E_one_scales : WittCarryAtlas.Ratios.Scales (fun w => WittCarryAtlas.Ratios.E w 1) (28 / 15) 108

WittCarryAtlas.Ratios.fixed_family :
  ∃ w,
    WittCarryAtlas.Ratios.Interior w ∧
      WittCarryAtlas.Ratios.ratio w = 28 / 15 ∧
        (Function.Injective fun n => (fun v => WittCarryAtlas.Ratios.E v 1)^[n] w) ∧
          ∀ (n : ℕ),
            have u := (fun v => WittCarryAtlas.Ratios.E v 1)^[n] w;
            WittCarryAtlas.Ratios.Interior u ∧
              WittCarryAtlas.Ratios.ratio u = 28 / 15 ∧
                WittCarryAtlas.Ternary.depth u = 108 ^ n * WittCarryAtlas.Ternary.depth w ∧
                  WittCarryAtlas.Ternary.secondDepth u = 108 ^ n * WittCarryAtlas.Ternary.secondDepth w

WittCarryAtlas.Ratios.infinite_28_15 :
  {w | WittCarryAtlas.Ratios.Interior w ∧ WittCarryAtlas.Ratios.ratio w = 28 / 15}.Infinite

WittCarryAtlas.Ratios.paired_ratio {u v : List (ZMod 3)}
  (hp :
    WittCarryAtlas.Ternary.secondDepth u * WittCarryAtlas.Ternary.secondDepth v =
      3 * WittCarryAtlas.Ternary.depth u * WittCarryAtlas.Ternary.depth v) :
  WittCarryAtlas.Ratios.ratio u * WittCarryAtlas.Ratios.ratio v = 3

WittCarryAtlas.Ratios.Admissible.G_ne {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w) (hk : 1 ≤ k)
  (hg : 27 * WittCarryAtlas.Ratios.M w k < 4 * WittCarryAtlas.Ratios.tau w k) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.G w k) ≠ WittCarryAtlas.Ratios.ratio w

WittCarryAtlas.Ratios.Admissible.D_ne {w : List (ZMod 3)} {k : ℕ} (hw : WittCarryAtlas.Ratios.Admissible w)
  (hk : 1 ≤ k) : WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ratios.D w k) ≠ WittCarryAtlas.Ratios.ratio w

WittCarryAtlas.Binomial.residual (x y : Polynomial (ZMod 3)) (a b : ℕ) (s : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Binomial.order_off {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (hs : s ≠ 0)
  (hne : b * e ≠ a * d) : WittCarryAtlas.HasOrder (WittCarryAtlas.Binomial.residual x y a b s) (min (b * e) (a * d))

WittCarryAtlas.Binomial.rise_iff {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (hs : s ≠ 0)
  (ht : b * e = a * d) : ↑(a * d) < (WittCarryAtlas.Binomial.residual x y a b s).trailingDegree ↔ s * α ^ a = β ^ b

WittCarryAtlas.Binomial.order_mismatch {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (hs : s ≠ 0) (ht : b * e = a * d)
  (hne : s * α ^ a ≠ β ^ b) : WittCarryAtlas.HasOrder (WittCarryAtlas.Binomial.residual x y a b s) (a * d)

WittCarryAtlas.Binomial.unitPart (x : Polynomial (ZMod 3)) (d : ℕ) (α : ZMod 3) : Polynomial (ZMod 3)

WittCarryAtlas.Binomial.normalize {x : Polynomial (ZMod 3)} {α : ZMod 3} {d : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) :
  x = Polynomial.C α * Polynomial.X ^ d * WittCarryAtlas.Binomial.unitPart x d α ∧
    (WittCarryAtlas.Binomial.unitPart x d α).coeff 0 = 1

WittCarryAtlas.Binomial.strip_iff {u v : Polynomial (ZMod 3)} {s : ZMod 3} {d h : ℕ} (hs : s ≠ 0) :
  WittCarryAtlas.Ternary.Van (Polynomial.C s * Polynomial.X ^ d * v - Polynomial.C s * Polynomial.X ^ d * u) (d + h) ↔
    WittCarryAtlas.Ternary.Van (v - u) h

WittCarryAtlas.Binomial.excess (u v : Polynomial (ZMod 3)) (a b : ℕ) : ℕ∞

WittCarryAtlas.Binomial.order_normalized {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (ht : b * e = a * d)
  (hs : s * α ^ a = β ^ b) :
  (WittCarryAtlas.Binomial.residual x y a b s).trailingDegree =
    ↑(a * d) +
      WittCarryAtlas.Binomial.excess (WittCarryAtlas.Binomial.unitPart x d α) (WittCarryAtlas.Binomial.unitPart y e β) a
        b

WittCarryAtlas.Binomial.window_iff {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e h : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (ht : b * e = a * d)
  (hs : s * α ^ a = β ^ b) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Binomial.residual x y a b s) (a * d + h) ↔
    ∀ i < h, (WittCarryAtlas.Binomial.unitPart y e β ^ b).coeff i = (WittCarryAtlas.Binomial.unitPart x d α ^ a).coeff i

WittCarryAtlas.Binomial.exact_iff {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e j : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (ht : b * e = a * d)
  (hs : s * α ^ a = β ^ b) :
  WittCarryAtlas.HasOrder (WittCarryAtlas.Binomial.residual x y a b s) (a * d + j) ↔
    (∀ i < j,
        (WittCarryAtlas.Binomial.unitPart y e β ^ b).coeff i = (WittCarryAtlas.Binomial.unitPart x d α ^ a).coeff i) ∧
      (WittCarryAtlas.Binomial.unitPart y e β ^ b).coeff j ≠ (WittCarryAtlas.Binomial.unitPart x d α ^ a).coeff j

WittCarryAtlas.Binomial.power_gain {u v : Polynomial (ZMod 3)} {g : ℕ} (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1)
  (hg : 0 < g) : (v ^ g - u ^ g).trailingDegree = 3 ^ padicValNat 3 g * (v - u).trailingDegree

WittCarryAtlas.Binomial.scale_excess {u v : Polynomial (ZMod 3)} {a b g : ℕ} (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1)
  (hg : 0 < g) :
  WittCarryAtlas.Binomial.excess u v (g * a) (g * b) = 3 ^ padicValNat 3 g * WittCarryAtlas.Binomial.excess u v a b

WittCarryAtlas.Binomial.scale_residual {x y : Polynomial (ZMod 3)} {α β s : ZMod 3} {a b d e g : ℕ}
  (hx : WittCarryAtlas.Ternary.First x d α) (hy : WittCarryAtlas.Ternary.First y e β) (ht : b * e = a * d)
  (hs : s * α ^ a = β ^ b) (hg : 0 < g) :
  (WittCarryAtlas.Binomial.residual x y (g * a) (g * b) (s ^ g)).trailingDegree =
    ↑(g * a * d) +
      3 ^ padicValNat 3 g *
        WittCarryAtlas.Binomial.excess (WittCarryAtlas.Binomial.unitPart x d α) (WittCarryAtlas.Binomial.unitPart y e β)
          a b

WittCarryAtlas.Binomial.eighteen {u v : Polynomial (ZMod 3)} {a b : ℕ} (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1) :
  WittCarryAtlas.Binomial.excess (u ^ 18) (v ^ 18) a b = 9 * WittCarryAtlas.Binomial.excess u v a b

WittCarryAtlas.Binomial.transfer {x y u v : Polynomial (ZMod 3)} {a b L : ℕ} (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1)
  (hx : WittCarryAtlas.Ternary.Van (x - u ^ 18) L) (hy : WittCarryAtlas.Ternary.Van (y - v ^ 18) L) :
  min (9 * WittCarryAtlas.Binomial.excess u v a b) ↑L ≤ WittCarryAtlas.Binomial.excess x y a b ∧
    (9 * WittCarryAtlas.Binomial.excess u v a b < ↑L →
      WittCarryAtlas.Binomial.excess x y a b = 9 * WittCarryAtlas.Binomial.excess u v a b)

WittCarryAtlas.Binomial.common_gap {x y u v : Polynomial (ZMod 3)} {h L : ℕ} (hu : WittCarryAtlas.Ternary.Van (u - 1) h)
  (hv : WittCarryAtlas.Ternary.Van (v - 1) h) (hx : WittCarryAtlas.Ternary.Van (x - u ^ 18) L)
  (hy : WittCarryAtlas.Ternary.Van (y - v ^ 18) L) :
  WittCarryAtlas.Ternary.Van (x - 1) (min (9 * h) L) ∧ WittCarryAtlas.Ternary.Van (y - 1) (min (9 * h) L)

WittCarryAtlas.Binomial.boundary :
  9 * WittCarryAtlas.Binomial.excess 1 (1 + Polynomial.X) 1 1 = 9 ∧
    WittCarryAtlas.Ternary.Van (1 - (1 + Polynomial.X) ^ 18) 9 ∧ WittCarryAtlas.Binomial.excess 1 1 1 1 = ⊤

WittCarryAtlas.Binomial.empty_identity : WittCarryAtlas.Witt.B [] = -WittCarryAtlas.Witt.A [] ^ 4

WittCarryAtlas.Binomial.witness_121 :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A [1, 2, 1]) 6 (-1) ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B [1, 2, 1]) 12 (-1) ∧
      WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B [1, 2, 1] + WittCarryAtlas.Witt.A [1, 2, 1] ^ 2) 14 1

WittCarryAtlas.Binomial.witness_122 :
  WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.A [1, 2, 2]) 6 (-1) ∧
    WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B [1, 2, 2]) 12 (-1) ∧
      WittCarryAtlas.Ternary.First (WittCarryAtlas.Witt.B [1, 2, 2] + WittCarryAtlas.Witt.A [1, 2, 2] ^ 2) 15 1

WittCarryAtlas.Binomial.wordExcess (w : List (ZMod 3)) (a b : ℕ) : ℕ∞

WittCarryAtlas.Binomial.word_order {w : List (ZMod 3)} {a b : ℕ} {s : ZMod 3}
  (ht : b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w)
  (hs : s * WittCarryAtlas.Ternary.lowSign w ^ a = WittCarryAtlas.Ternary.secondSign w ^ b) :
  (WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b s).trailingDegree =
    ↑(a * WittCarryAtlas.Ternary.depth w) + WittCarryAtlas.Binomial.wordExcess w a b

WittCarryAtlas.Binomial.different_excess :
  WittCarryAtlas.Binomial.wordExcess [1, 2, 1] 2 1 = 2 ∧ WittCarryAtlas.Binomial.wordExcess [1, 2, 2] 2 1 = 3

WittCarryAtlas.Binomial.Band (w : List (ZMod 3)) : Prop

WittCarryAtlas.Binomial.block (w : List (ZMod 3)) (i : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Binomial.zero_windows {w : List (ZMod 3)} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hl : WittCarryAtlas.Ternary.depth w < WittCarryAtlas.Ternary.secondDepth w) :
  have z := w ++ [0];
  WittCarryAtlas.Ternary.Safe z ∧
    WittCarryAtlas.Ternary.depth z = WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth z = 3 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.Van
            (WittCarryAtlas.Ternary.K z + WittCarryAtlas.Witt.A w * WittCarryAtlas.Witt.B w * WittCarryAtlas.Witt.A z)
            (min ((9 * WittCarryAtlas.Ternary.depth w + 1) / 2) (3 * WittCarryAtlas.Ternary.secondDepth w)) ∧
          WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC z - WittCarryAtlas.Witt.B w ^ 3)
            (min ((9 * WittCarryAtlas.Ternary.secondDepth w + 1) / 2) (9 * WittCarryAtlas.Ternary.depth w))

WittCarryAtlas.Binomial.unit_window {w : List (ZMod 3)} {i : ZMod 3}
  (he : 3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.B (w ++ [i]) - (WittCarryAtlas.Ternary.auxC w + Polynomial.C i * WittCarryAtlas.Witt.A w ^ 4))
    (5 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Binomial.repeat_A {w : List (ZMod 3)} {i : ZMod 3}
  (he : 3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w) (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Witt.A (w ++ [i, i]) -
      (WittCarryAtlas.Ternary.auxC w - WittCarryAtlas.Witt.A w ^ 2 * WittCarryAtlas.Ternary.K w -
        Polynomial.C i * WittCarryAtlas.Witt.B w ^ 2))
    (7 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Binomial.repeat_B {w : List (ZMod 3)} {i : ZMod 3} (hs : WittCarryAtlas.Ternary.Safe w)
  (he : 3 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w)
  (hc : WittCarryAtlas.Ternary.Van (WittCarryAtlas.Ternary.auxC w) (3 * WittCarryAtlas.Ternary.depth w)) (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.B (w ++ [i, i]) - Polynomial.C (-i) * WittCarryAtlas.Witt.A w ^ 6)
    (8 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Binomial.sixth_window {n h : ℕ} {x y : Polynomial (ZMod 3)} (hx : WittCarryAtlas.Ternary.Van x n)
  (hy : WittCarryAtlas.Ternary.Van y n) (hxy : WittCarryAtlas.Ternary.Van (x - y) h) :
  WittCarryAtlas.Ternary.Van (x ^ 6 - y ^ 6) (3 * h + 3 * n)

WittCarryAtlas.Binomial.Band.block_windows {w : List (ZMod 3)} {i : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) :
  WittCarryAtlas.Ternary.Van (WittCarryAtlas.Witt.A (WittCarryAtlas.Binomial.block w i) - WittCarryAtlas.Witt.B w ^ 3)
      (3 * WittCarryAtlas.Ternary.secondDepth w +
        min ((3 * WittCarryAtlas.Ternary.secondDepth w + 1) / 2)
          (4 * WittCarryAtlas.Ternary.depth w - 2 * WittCarryAtlas.Ternary.secondDepth w)) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Binomial.block w i) - Polynomial.C (-i) * WittCarryAtlas.Witt.A w ^ 6)
      (6 * WittCarryAtlas.Ternary.depth w +
        min (3 * (WittCarryAtlas.Ternary.secondDepth w - WittCarryAtlas.Ternary.depth w))
          (2 * WittCarryAtlas.Ternary.depth w))

WittCarryAtlas.Binomial.Band.block_data {w : List (ZMod 3)} {i : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) :
  WittCarryAtlas.Binomial.Band (WittCarryAtlas.Binomial.block w i) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Binomial.block w i) = 3 * WittCarryAtlas.Ternary.secondDepth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Binomial.block w i) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Binomial.block w i) = WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Binomial.block w i) = -i

WittCarryAtlas.Binomial.turn (w : List (ZMod 3)) (i c : ZMod 3) : List (ZMod 3)

WittCarryAtlas.Binomial.margin (w : List (ZMod 3)) : ℕ

WittCarryAtlas.Binomial.unitA (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Binomial.unitB (w : List (ZMod 3)) : Polynomial (ZMod 3)

WittCarryAtlas.Binomial.Band.margin_pos {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Band w) :
  0 < WittCarryAtlas.Binomial.margin w

WittCarryAtlas.Binomial.Band.turn_data {w : List (ZMod 3)} {i c : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Binomial.Band (WittCarryAtlas.Binomial.turn w i c) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Binomial.turn w i c) = 18 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Binomial.turn w i c) =
          18 * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Binomial.turn w i c) = -i ∧
          WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Binomial.turn w i c) = -c ∧
            WittCarryAtlas.Binomial.margin (WittCarryAtlas.Binomial.turn w i c) = 18 * WittCarryAtlas.Binomial.margin w

WittCarryAtlas.Binomial.Band.turn_windows {w : List (ZMod 3)} {i c : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.A (WittCarryAtlas.Binomial.turn w i c) - Polynomial.C (-i) * WittCarryAtlas.Witt.A w ^ 18)
      (18 * WittCarryAtlas.Ternary.depth w + WittCarryAtlas.Binomial.margin w) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Witt.B (WittCarryAtlas.Binomial.turn w i c) - Polynomial.C (-c) * WittCarryAtlas.Witt.B w ^ 18)
      (18 * WittCarryAtlas.Ternary.secondDepth w + WittCarryAtlas.Binomial.margin w)

WittCarryAtlas.Binomial.Band.turn_units {w : List (ZMod 3)} {i c : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) (hc : c ≠ 0) :
  WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Binomial.unitA (WittCarryAtlas.Binomial.turn w i c) - WittCarryAtlas.Binomial.unitA w ^ 18)
      (WittCarryAtlas.Binomial.margin w) ∧
    WittCarryAtlas.Ternary.Van
      (WittCarryAtlas.Binomial.unitB (WittCarryAtlas.Binomial.turn w i c) - WittCarryAtlas.Binomial.unitB w ^ 18)
      (WittCarryAtlas.Binomial.margin w)

WittCarryAtlas.Binomial.Choice : Type

WittCarryAtlas.Binomial.turns (w : List (ZMod 3)) : List WittCarryAtlas.Binomial.Choice → List (ZMod 3)

WittCarryAtlas.Binomial.Gap (w : List (ZMod 3)) (h : ℕ) : Prop

WittCarryAtlas.Binomial.gap_one (w : List (ZMod 3)) : WittCarryAtlas.Binomial.Gap w 1

WittCarryAtlas.Binomial.Gap.cut {w : List (ZMod 3)} {n h : ℕ} (hg : WittCarryAtlas.Binomial.Gap w h) (hn : n ≤ h) :
  WittCarryAtlas.Binomial.Gap w n

WittCarryAtlas.Binomial.Band.turn_gap {w : List (ZMod 3)} {i c : ZMod 3} {h : ℕ} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) (hc : c ≠ 0) (hg : WittCarryAtlas.Binomial.Gap w h) :
  WittCarryAtlas.Binomial.Gap (WittCarryAtlas.Binomial.turn w i c) (min (9 * h) (WittCarryAtlas.Binomial.margin w))

WittCarryAtlas.Binomial.Band.turn_excess {w : List (ZMod 3)} {i c : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w)
  (hi : i ≠ 0) (hc : c ≠ 0) (a b : ℕ) :
  min (9 * WittCarryAtlas.Binomial.wordExcess w a b) ↑(WittCarryAtlas.Binomial.margin w) ≤
      WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turn w i c) a b ∧
    (9 * WittCarryAtlas.Binomial.wordExcess w a b < ↑(WittCarryAtlas.Binomial.margin w) →
      WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turn w i c) a b =
        9 * WittCarryAtlas.Binomial.wordExcess w a b)

WittCarryAtlas.Binomial.Band.turns_data {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Band w)
  (ps : List WittCarryAtlas.Binomial.Choice) :
  WittCarryAtlas.Binomial.Band (WittCarryAtlas.Binomial.turns w ps) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Binomial.turns w ps) =
        18 ^ ps.length * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Binomial.turns w ps) =
          18 ^ ps.length * WittCarryAtlas.Ternary.secondDepth w ∧
        WittCarryAtlas.Binomial.margin (WittCarryAtlas.Binomial.turns w ps) =
          18 ^ ps.length * WittCarryAtlas.Binomial.margin w

WittCarryAtlas.Binomial.Band.strict_turns {w : List (ZMod 3)} {a b : ℕ} (hw : WittCarryAtlas.Binomial.Band w)
  (ps : List WittCarryAtlas.Binomial.Choice)
  (hj : 9 * WittCarryAtlas.Binomial.wordExcess w a b < ↑(WittCarryAtlas.Binomial.margin w)) :
  WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turns w ps) a b =
      9 ^ ps.length * WittCarryAtlas.Binomial.wordExcess w a b ∧
    9 * WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turns w ps) a b <
      ↑(WittCarryAtlas.Binomial.margin (WittCarryAtlas.Binomial.turns w ps))

WittCarryAtlas.Binomial.Band.turns_excess {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Band w)
  (p : WittCarryAtlas.Binomial.Choice) (ps : List WittCarryAtlas.Binomial.Choice) (a b : ℕ) :
  9 ^ ps.length * min (9 * WittCarryAtlas.Binomial.wordExcess w a b) ↑(WittCarryAtlas.Binomial.margin w) ≤
    WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turns w (p :: ps)) a b

WittCarryAtlas.Binomial.Band.turns_gap {w : List (ZMod 3)} {h : ℕ} (hw : WittCarryAtlas.Binomial.Band w)
  (p : WittCarryAtlas.Binomial.Choice) (ps : List WittCarryAtlas.Binomial.Choice)
  (hg : WittCarryAtlas.Binomial.Gap w h) :
  WittCarryAtlas.Binomial.Gap (WittCarryAtlas.Binomial.turns w (p :: ps))
    (9 ^ ps.length * min (9 * h) (WittCarryAtlas.Binomial.margin w))

WittCarryAtlas.Binomial.turns_last (w : List (ZMod 3)) (ps : List WittCarryAtlas.Binomial.Choice)
  (p : WittCarryAtlas.Binomial.Choice) :
  WittCarryAtlas.Binomial.turns w (ps ++ [p]) =
    WittCarryAtlas.Binomial.turn (WittCarryAtlas.Binomial.turns w ps) ↑p.1 ↑p.2

WittCarryAtlas.Binomial.Band.last_signs {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Band w)
  (ps : List WittCarryAtlas.Binomial.Choice) (p : WittCarryAtlas.Binomial.Choice) :
  WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Binomial.turns w (ps ++ [p])) = -↑p.1 ∧
    WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Binomial.turns w (ps ++ [p])) = -↑p.2

WittCarryAtlas.Binomial.Band.deep {w : List (ZMod 3)} {i c : ZMod 3} (hw : WittCarryAtlas.Binomial.Band w) (hi : i ≠ 0)
  (hc : c ≠ 0) (n h : ℕ) :
  ∃ z,
    WittCarryAtlas.Binomial.Band z ∧
      n ≤ WittCarryAtlas.Ternary.depth z ∧
        WittCarryAtlas.Ternary.depth z * WittCarryAtlas.Ternary.secondDepth w =
            WittCarryAtlas.Ternary.depth w * WittCarryAtlas.Ternary.secondDepth z ∧
          WittCarryAtlas.Ternary.lowSign z = i ∧
            WittCarryAtlas.Ternary.secondSign z = c ∧ WittCarryAtlas.Binomial.Gap z h

WittCarryAtlas.Binomial.seed_data :
  WittCarryAtlas.Binomial.Band [1, 0, 2, 2, 0, 0, 1, 1] ∧
    WittCarryAtlas.Ternary.depth [1, 0, 2, 2, 0, 0, 1, 1] = 63 ∧
      WittCarryAtlas.Ternary.secondDepth [1, 0, 2, 2, 0, 0, 1, 1] = 72 ∧
        WittCarryAtlas.Ternary.lowSign [1, 0, 2, 2, 0, 0, 1, 1] = -1 ∧
          WittCarryAtlas.Ternary.secondSign [1, 0, 2, 2, 0, 0, 1, 1] = -1

WittCarryAtlas.Binomial.seed_linear :
  (WittCarryAtlas.Binomial.unitA [1, 0, 2, 2, 0, 0, 1, 1]).coeff 1 = 1 ∧
    (WittCarryAtlas.Binomial.unitB [1, 0, 2, 2, 0, 0, 1, 1]).coeff 1 = 0

WittCarryAtlas.Binomial.seed_excess : WittCarryAtlas.Binomial.wordExcess [1, 0, 2, 2, 0, 0, 1, 1] 8 7 = 1

WittCarryAtlas.Binomial.family (n : ℕ) : List (ZMod 3)

WittCarryAtlas.Binomial.seed_turns (ps : List WittCarryAtlas.Binomial.Choice) :
  WittCarryAtlas.Binomial.Band (WittCarryAtlas.Binomial.turns [1, 0, 2, 2, 0, 0, 1, 1] ps) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Binomial.turns [1, 0, 2, 2, 0, 0, 1, 1] ps) = 18 ^ ps.length * 63 ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Binomial.turns [1, 0, 2, 2, 0, 0, 1, 1] ps) =
          18 ^ ps.length * 72 ∧
        WittCarryAtlas.Binomial.wordExcess (WittCarryAtlas.Binomial.turns [1, 0, 2, 2, 0, 0, 1, 1] ps) 8 7 =
          9 ^ ps.length

WittCarryAtlas.Binomial.family_plus (n : ℕ) :
  have u := WittCarryAtlas.Binomial.family n;
  WittCarryAtlas.Binomial.Band u ∧
    WittCarryAtlas.Ternary.depth u = 18 ^ n * 63 ∧
      WittCarryAtlas.Ternary.secondDepth u = 18 ^ n * 72 ∧
        WittCarryAtlas.Ternary.lowSign u = -1 ∧
          WittCarryAtlas.Ternary.secondSign u = -1 ∧
            WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B u ^ 7 + WittCarryAtlas.Witt.A u ^ 8) (504 * 18 ^ n + 9 ^ n)

WittCarryAtlas.Binomial.family_minus (n : ℕ) :
  have u := WittCarryAtlas.Binomial.family n ++ [0, 1, 1, 0, 2, 2];
  WittCarryAtlas.Binomial.Band u ∧
    WittCarryAtlas.Ternary.depth u = 18 ^ (n + 1) * 63 ∧
      WittCarryAtlas.Ternary.secondDepth u = 18 ^ (n + 1) * 72 ∧
        WittCarryAtlas.Ternary.lowSign u = -1 ∧
          WittCarryAtlas.Ternary.secondSign u = 1 ∧
            WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B u ^ 7 - WittCarryAtlas.Witt.A u ^ 8)
              (504 * 18 ^ (n + 1) + 9 ^ (n + 1))

WittCarryAtlas.Binomial.safe_interpret {r : ℚ} {p : List WittCarryAtlas.Ratios.Descent.Block}
  (hl : WittCarryAtlas.Ratios.Descent.Legal p r) : WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ratios.interpret p)

WittCarryAtlas.Binomial.safe_band {r : ℚ} (hl : 1 < r) (hu : r < 2) :
  ∃ w, WittCarryAtlas.Binomial.Band w ∧ WittCarryAtlas.Ratios.ratio w = r

WittCarryAtlas.Binomial.interior_gap {i c : ZMod 3} {r : ℚ} (hl : 1 < r) (hu : r < 2) (hi : i ≠ 0) (hc : c ≠ 0)
  (n h : ℕ) :
  ∃ w,
    WittCarryAtlas.Binomial.Band w ∧
      WittCarryAtlas.Ratios.ratio w = r ∧
        n ≤ WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.lowSign w = i ∧
            WittCarryAtlas.Ternary.secondSign w = c ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.Jet (x : Polynomial (ZMod 3)) (n : ℕ) (α : ZMod 3) (h : ℕ) : Prop

WittCarryAtlas.Binomial.jet_iff {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Ternary.First x n α) :
  WittCarryAtlas.Binomial.Jet x n α h ↔ WittCarryAtlas.Ternary.Van (WittCarryAtlas.Binomial.unitPart x n α - 1) h

WittCarryAtlas.Binomial.Jet.first {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hα : α ≠ 0) (hh : 0 < h) : WittCarryAtlas.Ternary.First x n α

WittCarryAtlas.Binomial.Jet.van {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) : WittCarryAtlas.Ternary.Van x n

WittCarryAtlas.Binomial.Jet.cut {n h : ℕ} {x : Polynomial (ZMod 3)} {k : ℕ} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hk : k ≤ h) : WittCarryAtlas.Binomial.Jet x n α k

WittCarryAtlas.Binomial.Jet.transfer {n h : ℕ} {x y : Polynomial (ZMod 3)} {m : ℕ} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hv : WittCarryAtlas.Ternary.Van (y - x) m) (hl : n + h ≤ m) :
  WittCarryAtlas.Binomial.Jet y n α h

WittCarryAtlas.Binomial.Jet.add {n h : ℕ} {x y : Polynomial (ZMod 3)} {α β : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hy : WittCarryAtlas.Binomial.Jet y n β h) :
  WittCarryAtlas.Binomial.Jet (x + y) n (α + β) h

WittCarryAtlas.Binomial.Jet.sub {n h : ℕ} {x y : Polynomial (ZMod 3)} {α β : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hy : WittCarryAtlas.Binomial.Jet y n β h) :
  WittCarryAtlas.Binomial.Jet (x - y) n (α - β) h

WittCarryAtlas.Binomial.Jet.scale {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (β : ZMod 3) : WittCarryAtlas.Binomial.Jet (Polynomial.C β * x) n (β * α) h

WittCarryAtlas.Binomial.Jet.mul {n h : ℕ} {x y : Polynomial (ZMod 3)} {m : ℕ} {α β : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hy : WittCarryAtlas.Binomial.Jet y m β h) :
  WittCarryAtlas.Binomial.Jet (x * y) (n + m) (α * β) h

WittCarryAtlas.Binomial.Jet.sq {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) (hα : α ≠ 0) : WittCarryAtlas.Binomial.Jet (x ^ 2) (2 * n) 1 h

WittCarryAtlas.Binomial.Jet.cube {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) : WittCarryAtlas.Binomial.Jet (x ^ 3) (3 * n) α (3 * h)

WittCarryAtlas.Binomial.Jet.third {n h : ℕ} {x : Polynomial (ZMod 3)} {α : ZMod 3}
  (hx : WittCarryAtlas.Binomial.Jet x n α h) : WittCarryAtlas.Binomial.Jet (x ^ 3) (3 * n) α h

WittCarryAtlas.Binomial.Jet.zero {n h : ℕ} {x : Polynomial (ZMod 3)} {m : ℕ} (hx : WittCarryAtlas.Ternary.Van x m)
  (hn : n + h ≤ m) : WittCarryAtlas.Binomial.Jet x n 0 h

WittCarryAtlas.Binomial.Gap.jets {w : List (ZMod 3)} {h : ℕ} (hg : WittCarryAtlas.Binomial.Gap w h) :
  WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Ternary.depth w)
      (WittCarryAtlas.Ternary.lowSign w) h ∧
    WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.B w) (WittCarryAtlas.Ternary.secondDepth w)
      (WittCarryAtlas.Ternary.secondSign w) h

WittCarryAtlas.Binomial.jet_pair {w : List (ZMod 3)} {n h m : ℕ} {α β : ZMod 3}
  (ha : WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.A w) n α h)
  (hb : WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.B w) m β h) (hα : α ≠ 0) (hβ : β ≠ 0) (hh : 0 < h) :
  WittCarryAtlas.Ternary.depth w = n ∧
    WittCarryAtlas.Ternary.secondDepth w = m ∧
      WittCarryAtlas.Ternary.lowSign w = α ∧ WittCarryAtlas.Ternary.secondSign w = β ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.low_ne (w : List (ZMod 3)) : WittCarryAtlas.Ternary.lowSign w ≠ 0

WittCarryAtlas.Binomial.high_ne (w : List (ZMod 3)) : WittCarryAtlas.Ternary.secondSign w ≠ 0

WittCarryAtlas.Binomial.Rich (r : ℚ) (i c : ZMod 3) : Prop

WittCarryAtlas.Binomial.Tie (w : List (ZMod 3)) : Prop

WittCarryAtlas.Binomial.flipTie (w : List (ZMod 3)) : List (ZMod 3)

WittCarryAtlas.Binomial.Tie.step {w : List (ZMod 3)} {h : ℕ} (hw : WittCarryAtlas.Binomial.Tie w)
  (hg : WittCarryAtlas.Binomial.Gap w h) (hh : 0 < h) :
  WittCarryAtlas.Binomial.Tie (WittCarryAtlas.Binomial.flipTie w) ∧
    WittCarryAtlas.Ternary.depth (WittCarryAtlas.Binomial.flipTie w) = 3 * WittCarryAtlas.Ternary.depth w ∧
      WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Binomial.flipTie w) = WittCarryAtlas.Ternary.lowSign w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Binomial.flipTie w) = -WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Binomial.Gap (WittCarryAtlas.Binomial.flipTie w) (min (3 * h) (WittCarryAtlas.Ternary.depth w))

WittCarryAtlas.Binomial.tie_start :
  WittCarryAtlas.Binomial.Tie [1] ∧ WittCarryAtlas.Ternary.depth [1] = 2 ∧ WittCarryAtlas.Ternary.secondSign [1] = 1

WittCarryAtlas.Binomial.tie_growth (n : ℕ) :
  have u := WittCarryAtlas.Binomial.flipTie^[n + 1] [1];
  WittCarryAtlas.Binomial.Tie u ∧ WittCarryAtlas.Ternary.depth u = 6 * 3 ^ n ∧ WittCarryAtlas.Binomial.Gap u (2 * 3 ^ n)

WittCarryAtlas.Binomial.tie_gap {c : ZMod 3} (hc : c ≠ 0) (n h : ℕ) :
  ∃ w,
    WittCarryAtlas.Binomial.Tie w ∧
      n ≤ WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.secondSign w = c ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.Band.inflate {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Band w) (h : ℕ) :
  ∃ z k,
    WittCarryAtlas.Binomial.Band z ∧
      h ≤ k ∧
        WittCarryAtlas.Ternary.depth z = k * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.secondDepth z = k * WittCarryAtlas.Ternary.secondDepth w ∧
            WittCarryAtlas.Ternary.lowSign z = WittCarryAtlas.Ternary.lowSign w ∧
              WittCarryAtlas.Ternary.secondSign z = WittCarryAtlas.Ternary.secondSign w ∧
                WittCarryAtlas.Binomial.Gap z h

WittCarryAtlas.Binomial.wide_interior {i c : ZMod 3} {r : ℚ} (hl : 1 < r) (hu : r < 2) (hi : i ≠ 0) (hc : c ≠ 0)
  (h : ℕ) :
  ∃ w,
    WittCarryAtlas.Binomial.Band w ∧
      WittCarryAtlas.Ratios.ratio w = r ∧
        h ≤ WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.lowSign w = i ∧
            WittCarryAtlas.Ternary.secondSign w = c ∧
              WittCarryAtlas.Binomial.Gap w h ∧
                WittCarryAtlas.Ternary.depth w + h ≤ WittCarryAtlas.Ternary.secondDepth w ∧
                  WittCarryAtlas.Ternary.secondDepth w + h ≤ 2 * WittCarryAtlas.Ternary.depth w ∧
                    (3 * WittCarryAtlas.Ternary.secondDepth w < 5 * WittCarryAtlas.Ternary.depth w →
                      3 * WittCarryAtlas.Ternary.secondDepth w + h ≤ 5 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Binomial.middle_step {w : List (ZMod 3)} {i : ZMod 3} {h : ℕ} (hw : WittCarryAtlas.Binomial.Band w)
  (hg : WittCarryAtlas.Binomial.Gap w h) (hh : 0 < h)
  (hl : WittCarryAtlas.Ternary.depth w + h ≤ WittCarryAtlas.Ternary.secondDepth w)
  (hu : WittCarryAtlas.Ternary.secondDepth w + h ≤ 2 * WittCarryAtlas.Ternary.depth w) (hi : i ≠ 0) :
  have u := WittCarryAtlas.Binomial.block w i ++ [1];
  WittCarryAtlas.Ternary.Safe u ∧
    WittCarryAtlas.Ternary.unitEnd u ∧
      WittCarryAtlas.Ternary.depth u = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth u = 9 * WittCarryAtlas.Ternary.secondDepth w ∧
          WittCarryAtlas.Ternary.lowSign u = -i ∧
            WittCarryAtlas.Ternary.secondSign u = WittCarryAtlas.Ternary.secondSign w ∧ WittCarryAtlas.Binomial.Gap u h

WittCarryAtlas.Binomial.middle_gap {i c : ZMod 3} {r : ℚ} (hl : 2 < r) (hu : r < 3) (hi : i ≠ 0) (hc : c ≠ 0) (n h : ℕ)
  (hh : 0 < h) :
  ∃ w,
    WittCarryAtlas.Ternary.Safe w ∧
      WittCarryAtlas.Ternary.unitEnd w ∧
        WittCarryAtlas.Ratios.ratio w = r ∧
          n ≤ WittCarryAtlas.Ternary.depth w ∧
            WittCarryAtlas.Ternary.lowSign w = i ∧
              WittCarryAtlas.Ternary.secondSign w = c ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.zero_jets {w : List (ZMod 3)} {h : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hg : WittCarryAtlas.Binomial.Gap w h)
  (hl : WittCarryAtlas.Ternary.depth w + h ≤ WittCarryAtlas.Ternary.secondDepth w) (hh : 0 < h)
  (hm : h ≤ WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.Z w)) (WittCarryAtlas.Ternary.depth w)
      (WittCarryAtlas.Ternary.lowSign w) h ∧
    WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.B (WittCarryAtlas.Ratios.Z w)) (3 * WittCarryAtlas.Ternary.depth w)
      (WittCarryAtlas.Ternary.lowSign w) h

WittCarryAtlas.Binomial.endpoint_pair {w : List (ZMod 3)} {i c : ZMod 3} {h : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hg : WittCarryAtlas.Binomial.Gap w h)
  (he : 2 * WittCarryAtlas.Ternary.depth w ≤ WittCarryAtlas.Ternary.secondDepth w)
  (hb : WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.B w) (2 * WittCarryAtlas.Ternary.depth w) c h) (hi : i ≠ 0)
  (hh : 0 < h) (hm : 2 * h ≤ WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.A (WittCarryAtlas.Binomial.block w i))
      (6 * WittCarryAtlas.Ternary.depth w) (c + c - i) h ∧
    WittCarryAtlas.Binomial.Jet (WittCarryAtlas.Witt.B (WittCarryAtlas.Binomial.block w i))
      (6 * WittCarryAtlas.Ternary.depth w) (-i) h

WittCarryAtlas.Binomial.tie_block {w : List (ZMod 3)} {h : ℕ} (hw : WittCarryAtlas.Binomial.Tie w)
  (hg : WittCarryAtlas.Binomial.Gap w h) (hh : 0 < h) (hm : 2 * h ≤ WittCarryAtlas.Ternary.depth w)
  (hy : WittCarryAtlas.Ternary.secondSign w = 1) :
  WittCarryAtlas.Ternary.Safe (WittCarryAtlas.Ratios.S w) ∧
    WittCarryAtlas.Ternary.unitEnd (WittCarryAtlas.Ratios.S w) ∧
      WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w ∧
          WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ratios.S w) = 1 ∧
            WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ratios.S w) = -1 ∧
              WittCarryAtlas.Binomial.Gap (WittCarryAtlas.Ratios.S w) h

WittCarryAtlas.Binomial.one_opposite : WittCarryAtlas.Binomial.Rich 1 1 (-1)

WittCarryAtlas.Binomial.one_same : WittCarryAtlas.Binomial.Rich 1 1 1

WittCarryAtlas.Binomial.divided (x : Polynomial (ZMod 3)) : Polynomial ℚ

WittCarryAtlas.Binomial.error_aux (w : List (ZMod 3)) (n : ℕ) :
  WittCarryAtlas.Ternary.Through n
    (WittCarryAtlas.Ternary.errorRow w 2 - WittCarryAtlas.Binomial.divided (WittCarryAtlas.Witt.B w))
    (WittCarryAtlas.Ternary.auxC w)

WittCarryAtlas.Binomial.divided_agree {n : ℕ} {x y : Polynomial (ZMod 3)} {m k : ℕ}
  (hx : WittCarryAtlas.Ternary.Van x n) (hy : WittCarryAtlas.Ternary.Van (y - x) m) (hn : n < m) (hk : k < m + 2 * n) :
  WittCarryAtlas.Witt.AgreeThrough 3 k (WittCarryAtlas.Binomial.divided y) (WittCarryAtlas.Binomial.divided x)

WittCarryAtlas.Binomial.Tie.aux_twenty {w : List (ZMod 3)} (hw : WittCarryAtlas.Binomial.Tie w)
  (hd : WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.S w) = 6 * WittCarryAtlas.Ternary.depth w) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Ternary.auxC (WittCarryAtlas.Ratios.S w) - WittCarryAtlas.Witt.A (WittCarryAtlas.Ratios.S w) ^ 3)
    (20 * WittCarryAtlas.Ternary.depth w)

WittCarryAtlas.Binomial.three_gap {i : ZMod 3} (hi : i ≠ 0) (n h : ℕ) (hh : 0 < h) :
  ∃ w,
    WittCarryAtlas.Ternary.secondDepth w = 3 * WittCarryAtlas.Ternary.depth w ∧
      n ≤ WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign w = i * WittCarryAtlas.Ternary.lowSign w ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.WideTail (w : List (ZMod 3)) (h : ℕ) : Prop

WittCarryAtlas.Binomial.WideTail.step {w : List (ZMod 3)} {h : ℕ} (ht : WittCarryAtlas.Binomial.WideTail w h)
  (hh : 0 < h) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ratios.Z w) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ratios.Z w) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ratios.Z w) =
          WittCarryAtlas.Ternary.secondDepth w + 2 * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ratios.Z w) = -WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Binomial.WideTail (WittCarryAtlas.Ratios.Z w) h

WittCarryAtlas.Binomial.WideTail.iterate {w : List (ZMod 3)} {h : ℕ} (ht : WittCarryAtlas.Binomial.WideTail w h)
  (hh : 0 < h) (n : ℕ) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.gap w n) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.gap w n) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.gap w n) =
          WittCarryAtlas.Ternary.secondDepth w + 2 * n * WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.gap w n) =
            (-1) ^ n * WittCarryAtlas.Ternary.secondSign w ∧
          WittCarryAtlas.Binomial.WideTail (WittCarryAtlas.Ternary.gap w n) h

WittCarryAtlas.Binomial.double_gap {w : List (ZMod 3)} {i c : ZMod 3} {h m : ℕ} (hs : WittCarryAtlas.Ternary.Safe w)
  (hu : WittCarryAtlas.Ternary.unitEnd w) (hg : WittCarryAtlas.Binomial.Gap w h) (hh : 0 < h)
  (hl : WittCarryAtlas.Ternary.depth w + h ≤ WittCarryAtlas.Ternary.secondDepth w)
  (hm : h ≤ WittCarryAtlas.Ternary.depth w)
  (hi :
    3 * WittCarryAtlas.Ternary.secondDepth w = m ∧ WittCarryAtlas.Ternary.secondSign w = i ∨
      m + h ≤ 3 * WittCarryAtlas.Ternary.secondDepth w ∧ i = 0)
  (hc :
    5 * WittCarryAtlas.Ternary.depth w = m ∧ WittCarryAtlas.Ternary.lowSign w = c ∨
      m + h ≤ 5 * WittCarryAtlas.Ternary.depth w ∧ c = 0)
  (hne : i - c ≠ 0) :
  WittCarryAtlas.Ternary.depth (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.depth w ∧
    WittCarryAtlas.Ternary.lowSign (WittCarryAtlas.Ternary.twoZeros w) = WittCarryAtlas.Ternary.lowSign w ∧
      WittCarryAtlas.Ternary.secondDepth (WittCarryAtlas.Ternary.twoZeros w) = m ∧
        WittCarryAtlas.Ternary.secondSign (WittCarryAtlas.Ternary.twoZeros w) = i - c ∧
          WittCarryAtlas.Binomial.WideTail (WittCarryAtlas.Ternary.twoZeros w) h

WittCarryAtlas.Binomial.WideTail.ratio {w : List (ZMod 3)} {h : ℕ} (ht : WittCarryAtlas.Binomial.WideTail w h)
  (hh : 0 < h) (g : ℕ) :
  WittCarryAtlas.Ratios.ratio (WittCarryAtlas.Ternary.gap w g) = WittCarryAtlas.Ratios.ratio w + 2 * ↑g

WittCarryAtlas.Binomial.five_gap {i : ZMod 3} (hi : i ≠ 0) (n h : ℕ) (hh : 0 < h) :
  ∃ w,
    WittCarryAtlas.Binomial.WideTail w h ∧
      WittCarryAtlas.Ternary.secondDepth w = 5 * WittCarryAtlas.Ternary.depth w ∧
        n ≤ WittCarryAtlas.Ternary.depth w ∧ WittCarryAtlas.Ternary.secondSign w = i * WittCarryAtlas.Ternary.lowSign w

WittCarryAtlas.Binomial.odd_gap {i : ZMod 3} (hi : i ≠ 0) (g n h : ℕ) (hh : 0 < h) :
  ∃ w,
    WittCarryAtlas.Ratios.ratio w = 3 + 2 * ↑g ∧
      n ≤ WittCarryAtlas.Ternary.depth w ∧
        WittCarryAtlas.Ternary.secondSign w = i * WittCarryAtlas.Ternary.lowSign w ∧ WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.upper_gap {i c : ZMod 3} {r : ℚ} (hl : 3 < r) (hu : r < 5) (hi : i ≠ 0) (hc : c ≠ 0) (g : ℕ) :
  WittCarryAtlas.Binomial.Rich (r + 2 * ↑g) i c

WittCarryAtlas.Binomial.choose_signs {a b : ℕ} {s : ZMod 3} (hab : a.Coprime b) (hs : s ≠ 0) :
  ∃ i c, i ≠ 0 ∧ c ≠ 0 ∧ s * i ^ a = c ^ b

WittCarryAtlas.Binomial.signed_gap {a b : ℕ} {s : ZMod 3} (hb : 0 < b) (hle : b ≤ a) (hab : a.Coprime b) (hs : s ≠ 0)
  (n h : ℕ) (hh : 0 < h) :
  ∃ w,
    b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w ∧
      n ≤ WittCarryAtlas.Ternary.depth w ∧
        s * WittCarryAtlas.Ternary.lowSign w ^ a = WittCarryAtlas.Ternary.secondSign w ^ b ∧
          WittCarryAtlas.Binomial.Gap w h

WittCarryAtlas.Binomial.degree_dvd {w : List (ZMod 3)} {a b : ℕ} {s : ZMod 3} (hs : s ≠ 0)
  (hz : WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b s = 0) :
  (WittCarryAtlas.Witt.A w).natDegree ∣ 2 * b

WittCarryAtlas.Binomial.finite_of_deep {w : List (ZMod 3)} {b : ℕ} {s : ZMod 3} (hs : s ≠ 0) (hb : 0 < b)
  (hd : 2 * b < WittCarryAtlas.Ternary.depth w) (a : ℕ) :
  (WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b s).trailingDegree < ⊤

WittCarryAtlas.Binomial.Gap.residual_window {w : List (ZMod 3)} {a b h : ℕ} {s : ZMod 3}
  (hg : WittCarryAtlas.Binomial.Gap w h)
  (ht : b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w)
  (hs : s * WittCarryAtlas.Ternary.lowSign w ^ a = WittCarryAtlas.Ternary.secondSign w ^ b) :
  WittCarryAtlas.Ternary.Van
    (WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b s)
    (a * WittCarryAtlas.Ternary.depth w + h)

WittCarryAtlas.Binomial.prescribed_sign {a b h : ℕ} {s : ZMod 3} (hb : 0 < b) (hle : b ≤ a) (hab : a.Coprime b)
  (hs : s ≠ 0) (hh : 0 < h) (n : ℕ) :
  ∃ w,
    w ≠ [] ∧
      n ≤ WittCarryAtlas.Ternary.depth w ∧
        b * WittCarryAtlas.Ternary.secondDepth w = a * WittCarryAtlas.Ternary.depth w ∧
          s * WittCarryAtlas.Ternary.lowSign w ^ a = WittCarryAtlas.Ternary.secondSign w ^ b ∧
            WittCarryAtlas.Binomial.Gap w h ∧
              ↑(a * WittCarryAtlas.Ternary.depth w + h) ≤
                  (WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b
                      s).trailingDegree ∧
                (WittCarryAtlas.Binomial.residual (WittCarryAtlas.Witt.A w) (WittCarryAtlas.Witt.B w) a b
                      s).trailingDegree <
                  ⊤

WittCarryAtlas.Binomial.prescribed_orders {a b h : ℕ} {s : ZMod 3} (hb : 0 < b) (hle : b ≤ a) (hab : a.Coprime b)
  (hs : s ≠ 0) (hh : 0 < h) :
  ∃ w,
    w ≠ [] ∧
      0 < WittCarryAtlas.Witt.d w ∧
        WittCarryAtlas.Witt.d w < ⊤ ∧
          0 < WittCarryAtlas.Witt.e w ∧
            WittCarryAtlas.Witt.e w < ⊤ ∧
              ↑b * WittCarryAtlas.Witt.e w = ↑a * WittCarryAtlas.Witt.d w ∧
                ↑a * WittCarryAtlas.Witt.d w + ↑h ≤
                    (WittCarryAtlas.Witt.B w ^ b - Polynomial.C s * WittCarryAtlas.Witt.A w ^ a).trailingDegree ∧
                  (WittCarryAtlas.Witt.B w ^ b - Polynomial.C s * WittCarryAtlas.Witt.A w ^ a).trailingDegree < ⊤

WittCarryAtlas.Binomial.A_eval_neg_one (w : List (ZMod 3)) : Polynomial.eval (-1) (WittCarryAtlas.Witt.A w) = 0

WittCarryAtlas.Binomial.A_eval_one (w : List (ZMod 3)) :
  Polynomial.eval 1 (WittCarryAtlas.Witt.A w) = if ∀ x ∈ w, x = 1 then 1 else 0

WittCarryAtlas.Binomial.no_identity {w : List (ZMod 3)} {a b : ℕ} {s : ZMod 3} (hw : w ≠ []) (hb : 0 < b) (hs : s ≠ 0) :
  WittCarryAtlas.Witt.B w ^ b ≠ Polynomial.C s * WittCarryAtlas.Witt.A w ^ a

WittCarryAtlas.Binomial.identity_iff {w : List (ZMod 3)} {a b : ℕ} {s : ZMod 3} (hb : 0 < b) (hs : s ≠ 0) :
  WittCarryAtlas.Witt.B w ^ b = Polynomial.C s * WittCarryAtlas.Witt.A w ^ a ↔ w = [] ∧ a = 4 * b ∧ s = (-1) ^ b
```
