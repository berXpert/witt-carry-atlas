# Chapter 18 roadmap

## Family 389 · D1 and D13

On $\mathbf F_{3^m}[t]/(t^N)$ let $F$ be cubing and $u=\pm1$.
For $r\ge1$, [the residual kernel](../knowledge/family-389/lean/README.md)
of $(uI-F)^r$ lies in the constants. Its ternary dimension is
$\min(r,3^{v_3(m)})$ when $u^m=1$ and zero otherwise.
Cubing is nilpotent on the positive ideal. On constants the proof uses
a polynomial gcd and a separable linearized polynomial.
The 576 checks cover $m=1,2,3,4,6,9$ and $N=1,2,4,10$,
residual powers 1–10 and cube powers 1–4. The trace adjoint takes
inverse Frobenius of the coefficient at $3i$ with zero padding.
Formalize this separately and keep the degree-123 Hahn question open.

[D13](duality/ROADMAP.md#d13-results) now requires a direction outside
the current span for a six-form solution retaining the square bit.
The KJ7 and D14 targets are unchanged.

## KJ6 · Linear readings

From `f554ca67e66f7ef735916b2d9d37800f0129ecef`,
[the optimum](knowledge-jet/kj6/README.md) is four fixed ternary
linear readings at either KJ5 pair. [Astra Researcher](knowledge-jet/kj6/population/README.md)
(`b182733e`, prediction `f03e1688`) rules out three at k=191.
[Independent ghosts](knowledge-jet/kj6/review/README.md) (`fc6c59ac`)
witness the 64 directions for a 28-point obstruction.
[Vela](knowledge-jet/kj6/decoder/README.md) (`30299e3c`) gives one
matrix and lookup for both settings. [Astra Lean](formal-kj6/README.md)
(`d053e502`) verifies the explicit clique calculation and conditional
optimum. See C18.KJ6.1–4 in the [register](../CONJECTURES.md)
and [checks](../../CHECKS.md#kj6-linear-readings).

**Next KJ7 question.** How many linear readings are needed if the
matrix can depend on the supplied key x,s,k,c? Determine the minima
by key and the worst case for each KJ5 pair. Keep the same normalized
words and select the matrix before seeing any quotient trits.

## KJ5 · Projected E prefix

From `2a3fb9d85b97a0305ad905b4466570ab861bfaf9`,
[the minimal E and quotient lengths](knowledge-jet/kj5/README.md)
are (6,120) and (4,123) including the supplied head. Degree 842
is the sharp absolute E endpoint with that head supplied.
[Astra Researcher](knowledge-jet/kj5/population/README.md)
(`1f5c8e03`, prediction `b9d3d92c`) classifies the head-specific
drops. [Direct ghosts](knowledge-jet/kj5/review/README.md)
(`097eebb1`) verify nine matches. [Vela](knowledge-jet/kj5/decoder/README.md)
(`6874b8f6`) gives normalized lookups with 11 and 13 shared coordinates.
[Astra Lean](formal-kj5/README.md) (`20d6d185`) verifies parameter
forcing, extension and the conditional classification. See C18.KJ5.1–4
in the [register](../CONJECTURES.md) and [checks](../../CHECKS.md#kj5-projected-e-prefix).

See [KJ6](#kj6--linear-readings) for compression after normalization.

## KJ4 · Tangent frontier

From `d37490ec2070022e292a1b300975f07e2d68fa5a`,
[the tangent-only frontier](knowledge-jet/kj4/README.md) has four
minimal H,E,A cutoffs. [Astra Researcher](knowledge-jet/kj4/population/README.md)
(`0cf18cba`, prediction `5c449572`) proves (0,311,311) by finite
search. [Vela](knowledge-jet/kj4/hybrid/README.md) (`56b191ce`)
recovers (311,311,299). KJ2 and Cycle 41 supply (300,0,300)
and (312,312,0). [Direct ghosts](knowledge-jet/kj4/review/README.md)
(`06a1090c`) certify all six maximal failures.
[Astra Lean](formal-kj4/README.md) (`340b00c0`) verifies stable
prefixes and the conditional frontier classification. See C18.KJ4.1–4
in the [register](../CONJECTURES.md) and [checks](../../CHECKS.md#kj4-tangent-frontier).

See [KJ5](#kj5--projected-e-prefix) for separate quotient retention.

## KJ3 · Unequal cutoffs

From `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`,
[the Pareto frontier](knowledge-jet/kj3/README.md) is (300,0,300)
and (297,320,320) in H,E,A order for either common orientation
within the 324-term windows. [Astra Researcher](knowledge-jet/kj3/population/README.md)
(`a6490379`, prediction `818d5131`) excludes 15162 comparisons.
[Vela](knowledge-jet/kj3/normal/README.md) (`2a35090`) gives a
six-coordinate decoder after normalization. [Direct ghosts](knowledge-jet/kj3/review/README.md)
(`c7c7eb69`) certify both new obstructions. [Astra Lean](formal-kj3/README.md)
(`14093e91`) proves ratio precision and conditional H redundancy.
See C18.KJ3.1–4 in the [register](../CONJECTURES.md) and
[checks](../../CHECKS.md#kj3-unequal-cutoffs).

See [KJ4](#kj4--tangent-frontier) for the tangent-only frontier.

## KJ2 · Sharp joint cutoff

From fetched main `dd308b00691a8598475dfc6796bbae44b529d5c5`,
[the common exclusive cut is 300](knowledge-jet/kj2/README.md) for
H,E,A and H,A under tangent or either orientation. The 245760-parent
[census](knowledge-jet/kj2/population/README.md) (`465cfb65`, prediction
`173cc246`) needs only an offset test and a head trit at k=196.
The [ghost witnesses](knowledge-jet/kj2/review/README.md) (`e6be885c`)
rule out 299 even for depths. With both companions at 324 and either
orientation, [H needs 297 and A needs 300](knowledge-jet/kj2/windows/README.md)
(`ddcf5166`). [Astra Lean](formal-kj2/README.md) (`3af5179c`)
verifies the precision and first-correction argument. See C18.KJ2.1–4
in the [register](../CONJECTURES.md) and [checks](../../CHECKS.md#kj2-sharp-joint-cutoff).

See [KJ3](#kj3--unequal-cutoffs) for the unequal windows.

## KJ1 · Joint differential contact

From fetched main `2d7f5306e5537ff0df6f4f7c549898a6b2a73c2e`,
[the census](knowledge-jet/population/README.md) (`77bdce3c`, forecast
`7ea9bbf9`) finds 20480 false negatives for the broad relative-72
test. The narrower frozen test passes on 7680 parents. Three words
share projected heads and Q,N heads but require three depth pairs.

[The signed decoder](knowledge-jet/signed/README.md) (`803440d`)
uses projected H,E,A with either common orientation and supplied x,s.
Degree 108 is sharp for its F prefix on the Cycle 39 domain. At
k=196 one key needs the leading trit as well as the order.
[Independent review](knowledge-jet/review/README.md) (`fb637593`)
reconstructs every lookup row. [Astra Lean](formal-kj1/README.md)
(`336af262`) verifies transport and a finite truncation bound.
See C18.KJ1.1–4 in the [register](../CONJECTURES.md) and
[reproduction steps](../../CHECKS.md#kj1-joint-differential-contact).

The sharp cutoff question is [resolved in KJ2](#kj2--sharp-joint-cutoff).

## SM1 · Small model complete

[Paper III at five and seven units](small-model/README.md) distinguishes
the cost of rejecting impossible observations from that of recovering
contact. At seven units a second pair resolves precisely the opposite-sign
ambiguity. The [review](small-model/review/README.md) explains both images.
The [formal result](small-model/formal/README.md) covers the five-unit
finite model. K14, D14 and Cycle 48 remain separate.


[Chapter 19](../chapter19/README.md) uses these fibers to distinguish
polynomial degree from the number of linear readings.

## S2 · Papers III–V · 29 December 2026 UTC

[Results and assumptions](synthesis/s2/README.md) ·
[Research assignments](synthesis/s2/assignments.md) ·
[Replay](../../CHECKS.md#synthesis-s2)

From integrated `f6cada44` and review `cf75a282`, fresh checks
`8d7dfdf7` confirm all three results. III §6 needs exactly 291
states without supplied labels. IV §8 excludes every nonzero centered
direction in each old candidate space separately. V §2 settles
the shortest horizons of 4, 10 and 14 pairs. See C18.S2.1–4 in
the [claim register](../CONJECTURES.md).

| Resume | First decision |
|---|---|
| [K14](contact-class/ROADMAP.md#next-independent-cycle-k14) | Which reachable cancellations extend to silent ties? Keep the 29-unit check separate. |
| [D14](duality/ROADMAP.md#d14-candidates) | Which new spans pass the exact frequency constraints on all four suffixes? |
| [Cycle 48](#resume-here--cycle-48) | What can a second reading recover with the initial count or terminal fixed? |

## Dedicated synthesis milestone · S1

[Common definitions and comparison](synthesis/README.md) ·
[Original five-paper plan](synthesis/series.md) ·
[Replay](../../CHECKS.md#synthesis-s1)

S1 integrates Cycle 45, K11 and D11. The comparison derives the
48 labeled parent classes from the joint unlabeled orbit and
strict contact future, and gives the exact sizes of their fibers
in the 1,024-state prediction problem. Use the [comparison record](synthesis/series.md#standard-record-for-a-comparison)
for new results. The three research tracks continue at
[48](#resume-here--cycle-48), [K14](contact-class/ROADMAP.md#next-independent-cycle-k14)
and [D14](duality/ROADMAP.md#d14-candidates).

[Definitions and examples](README.md) · [Cycle 1 assignments](assignments.md) · [Claim register](../CONJECTURES.md)

Planning base on fetched origin/main is `31c7e7a334b62f37f3a178d9857427b886ffa640`.
This plan leaves [Chapter 17 cycle 7](../chapter17/ROADMAP.md) available
at its existing return point. The two investigations can proceed independently.

## Cycle 1 · Results

Common base `d57976e7d6c43fd19a648956a825760d91228f8c`.
[The chart](arcs/README.md) isolates the excess. Formal arcs have
no uniform bound even at fixed orders. [The return proof](returns/README.md)
confirms the scope of §3 for arbitrary unit pairs, including the
strict comparison $3h<D/2$ at each iteration. See the [comparison
table](README.md#predicted-and-observed-contact). This review does
not certify the earlier termination or general isolation arguments.

[Lean](formal/README.md) proves that monomial substitution cannot
increase $J/d$. The substituted seed and the first return already
differ in their excess at identical depths.

### Original questions

1. Derive the two monomial coordinates and the contact formula. Check
   that changing the Bézout solution preserves the measurement.
2. Compare parameter substitution, the repeated return block and the
   proposed intervening unit pairs. Which operations multiply $J$ and
   $d$ by the same factor? Distinguish equality of two orders from
   equality of arcs after substitution.
3. Establish the polynomial substitution law in Lean. Use it to state
   exactly what a search for increasing normalized contact must beat.

Meet at the seed and the two signed returns in the [brief](assignments.md).
Close the cycle with a comparison table of predicted and observed orders,
the scope of each proof, and the first failed step for any disputed row.
A counterexample or a documented precision gap is a valid review outcome.
Keep the variable-length family conditional until its uniform estimates
have been checked. Record accepted results in the register at integration.

## Cycle 2 · Results

Common base `92ef1aaefcf28d789741f2bdb8f623becc19fad2`.
The [scale-six witnesses](screen/README.md) refute the proposed
constant. The [family](entrance/README.md) attains $J/d=4/189$
infinitely often. [Lean](formal2/README.md) isolates precisely
the collision in the assumed windows. The [fixed-order review](spectra/termination.md)
gives a finite representative bound that depends on the orders.

### Original questions

**Where can improvement enter?** The reviewed family has
$63J/d=1/(2\cdot2^m)$ for matching signs. Adding more unit pairs
cannot produce an improvement. Prioritize the double-zero entrance
at scales divisible by three, where the previous argument stops.

Start from the reviewed $8/7$ cases. Test the concrete candidate
$63J\le d$ separately for each sign. This candidate is a search target.
A violation eliminates this constant alone.

- Revisit the [archived spectra](../arithmetic/astra/normalized-excess/checks.txt)
  at $(63,72),(126,144),(189,216)$. Audit reachability and precision
  before claiming all-length coverage. Review the fixed-pair termination
  argument separately from those finite graphs.
- Examine the double-zero entrance in §3 of the earlier study. Preserve
  its safety, ending and $3\nmid s$ hypotheses. Investigate $3\mid s$
  and other entrances separately. Predict a bound before extending a scan.
- For any improvement save a shortest known witness, the exact leading
  residual and the preceding digit transitions. Ask whether it can
  return to the same slope with a strictly larger ratio repeatedly.

Proceed to a global bound only with an argument covering all entrances
and returns. Otherwise publish the restricted result and identify the
missing class. A bounded list of scales cannot settle a fixed ray.

## Resume here · Cycle 48

Use the [S2 assignments](synthesis/s2/assignments.md#cycle-48--which-second-observations-suffice)
from fetched and integrated main. Freeze predictions before
scans. Preserve the [S1 conventions](synthesis/README.md) in the
[manuscript series](papers/README.md). Keep arithmetic availability
separate from the freedom to choose a formal input.

1. **Paper II.** Can two probes always attain the action width?
   Test the zero and slot-one X probes first. Classify collisions
   outside the moving-bridge family to bound the full liminf.
   At length twenty, test whether a terminal-dependent probe
   still needs nine slots.
2. **Astra Researcher.** Seek a construction of dense split levels
   with bounded translation cost, or a general obstruction using
   correlations of actual prefixes. Compare effective path counts
   with the number of realized controls.
3. **Vela.** Bound the precision needed at fixed initial zero count
   for the 28 classes, and test whether a single fixed pair can
   agree to all orders. Compare the paired head with the data
   needed after a second continuation.
4. **Visibility.** Continue the [row-21 list](cost47/remaining.txt)
   from its individual cuts. At positive states include the cross
   terms at j=3645, check subsequent errors on the same lattice
   and audit the second joint cancellation independently.
5. **Astra Lean.** In Loop47 verify the first difference at slot
   2n for powers of three, then the split-loop valuation law
   for a general positive difference of positions.

## Cycle 47 · Results

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`, the integrated S1 [manuscripts](papers/README.md).
[Paper II §§50–51](synthetic2/README.md#50-exact-width-for-a-moving-bridge)
computes the exact moving-bridge quotient and exhibits a one-slot
penalty for one probe at length twenty. [Loop47](formal47/README.md)
proves the signed low-action collision in §48. [Realization](mid47/README.md)
bounds the necessary number of pairs and the cost of translated
levels. [Contact](contact47/README.md) separates higher precision
from an additional intrinsic coefficient. [Visibility](cost47/README.md)
resolves 624 of 896 unprefixed histories and extends the positive
test to j=3644. The full liminf, linear construction and 59-unit
upper bound remain open.
See [C18.267–274](../CONJECTURES.md#chapter-18) and
[replay](../../CHECKS.md#cycle-47).

### Cycle 47 assignments

Fetch the integrated base and freeze predictions before scans.
Use the [S1 comparison record](synthesis/series.md#standard-record-for-a-comparison)
to distinguish widths, sign information and continuation targets.

1. **Paper II.** At lengths between the powers-of-three examples,
   determine the liminf of required width divided by length.
   Test if a common input attains the entire-action minimum beyond
   the first twelve lengths. Separate arithmetic availability from
   algebraic evaluation.
2. **Astra Researcher.** Audit the projective insertion and search
   tradeoff. Can a family of shifts sharing one prefix remove
   the logarithmic number of copies? Seek a lower bound on the
   cost of fixed-length simultaneous controls.
3. **Vela.** On the 32 ambiguous classes ask for the least
   additional intrinsic measurement that determines the sign.
   Test whether higher precision alone suffices before adding
   labels. Improve the first-return growth bounds independently.
4. **Visibility.** Use [the two residual lists](cost46/README.md#next-inputs).
   Restart the 896 unprefixed histories at row 21 or later using
   their actual prior cuts. For the 192 per positive state track
   stage-three terms on the post-boundary lattice. Check when
   the current input reduction ceases to apply.
5. **Astra Lean.** Verify the two-loop matrix power and low-slot
   collision of §48, including the bridge and signed path
   assumptions. Maintain a separate statement for probe access.

## Cycle 46 · Results

Base `f8682965edac8ab642cac62745936e7a855e812f`, after publication
of S1. [Paper II §§48–49](synthetic2/README.md#48-a-lower-bound-even-with-every-probe)
gives an infinite family where even every probe together needs
at least j−4 slots. [Lean](formal46/README.md) proves the
single-input equivalence at width j. [Realization](mid46/README.md)
improves the pair bound and trades length for search time.
[Contact](contact46/README.md) classifies next ties and bounds
the common first-return rate. [Visibility](cost46/README.md)
closes all remaining depth-one tests at 59 units. Sufficiency
of the alternating endpoint remains open.
See [C18.259–266](../CONJECTURES.md#chapter-18) and
[replay](../../CHECKS.md#cycle-46).

The parallel [D12 result](duality/review12/README.md) closes
D11's seven-output question on the 1,024 oriented normalized
classes. Slot 135 is used internally for orientation. This still
leaves [five E readings with labels](duality/orbit12/README.md)
open on the full domain.

### Cycle 46 assignments

Fetch integrated main, record the base and freeze predictions before
new searches. Keep formal, arithmetic and probabilistic results distinct.

1. **Paper II.** Close the width gap in §46. Find infinite families
   of collisions on the specified probe and test if an optimized
   common input beats it. Compare a prescribed low input under
   uniform readings with one available from a short arithmetic prefix.
2. **Astra Researcher.** Audit the insertion argument and seek a
   saving in the number of shifted copies or aligned windows.
   Quantify the tradeoff between search cost and pair count.
3. **Vela.** Among the 40 unlabeled classes classify which predict
   the next tie and which need one more trit. Look for a growth
   rate for first returns and compare it with the constant-state
   construction. Preserve the one-interior-zero hypothesis.
4. **Visibility.** Start with the [saved cases](cost45/README.md#restart-and-remaining-cases).
   Separate the 1504 no-zero depth-zero words from the 176 at depth
   one. For the 7040 positive cases per state prove a reduction
   before reusing any direct ghost. Test row 19 and account for
   direct division terms. The 59-unit upper bound is open.
5. **Astra Lean.** Prove the chosen-probe converse, including the
   degree-one entrance and restoration of the omitted top coefficient.
   Keep the ghost and stable-seed assumptions visible.

## Cycle 45 · Results

Base `0367447fe00c8e105fc1801ef653cbce8228963c`.
[Paper II §§46–47](synthetic2/README.md#46-one-input-identifies-the-reading)
recovers a length-j reading with one input of width j and counts
uniform readings for every endpoint pair under the mixing bound.
[Lean](formal45/README.md) proves the forward action theorem.
[Realization](mid45/README.md) reduces the overhead to a
polylogarithmic factor. [Contact](contact45/README.md) removes
both sign labels and a fixed orientation from the current-trit
decoder on constructed jets. [Visibility](cost45/README.md)
resolves the local plus test and saves weighted minus cases.
See [C18.251–258](../CONJECTURES.md#chapter-18) and
[replay](../../CHECKS.md#cycle-45).

The [comparison table](#which-observations-can-be-compared)
records the earlier domains. Two parallel conclusions now extend it.

* [D11](duality/ROADMAP.md#d11-results) gives ten necessary and
  sufficient normalized B coordinates at the projected cuts.
  Eight linear outputs suffice after using slot 135 to orient.
  Seven outputs remain open.
* [K11](contact-class/k11/README.md) extends the exact 23-unit
  result to arbitrary initial zeros with 265 ratio-retaining states.
  The all-length law concerns the four D6 parents. K11 excludes
  interior zeros, so the 40 classes above address a separate domain.

### Cycle 45 assignments

Fetch main, record its SHA and freeze new tests before running them.
Use the comparison below to choose the target before optimizing cost.

1. **Astra Researcher.** Independently audit the shared shifts
   and projective correction in [mid44](mid44/README.md). Seek
   a quantitative subpower overhead by varying h with scale.
   Can deterministic shifts or more concentrated branching give
   a positive fraction of freely prescribed slots at linear cost?
2. **Paper II.** Determine when a low affine action identifies
   its ratio. Compare one input with simultaneous tests on a
   basis. Seek endpoint information bounds for uniform readings
   and for individual endpoint fibers. Keep existential coverage
   separate from probabilistic mixing.
3. **Vela.** At the eighteen-unit stop remove sign labels or
   allow both parameter orientations, changing one assumption
   at a time. Seek a recurrence for first returns beyond gap
   eight. Keep K11's uninterrupted histories separate.
4. **Visibility.** Extend sparse descent to 16 entries, checking
   the two 59-unit screens independently. Save weighted residual
   histories by depth. Test the plus cap and restart the minus
   branch only after checking the terminal and derivative windows.
5. **Astra Lean.** Prove diagonal entrance with a stated finite
   seed table or formalize the low permutation over signed paths.
   Record the remaining interface to the ghost calculation.

## Cycle 44 · Results

Base `aa4beaabe64cc055009aa1544bc5db7357042913`.
[Full prescribed slots](mid44/README.md) cost $O_\varepsilon(m^{1+\varepsilon})$
pairs for every fixed ε > 0. [Paper II §§44–45](synthetic2/README.md#44-the-graph-of-a-reading)
give the exact joint graph and its conditional information.
[Lean](formal44/README.md) proves the predecessor count.
[Contact](contact44/README.md) resolves the signed tangent cut
and [visibility](cost44/README.md) counts the two initial gates.
See [claims C18.243–250](../CONJECTURES.md#chapter-18) and
[replay](../../CHECKS.md#cycle-44).

### Which observations can be compared?

| Domain | Orientation | Observation | Continuation | Target | Precision or cost |
|---|---|---|---|---|---|
| [Paper II](synthetic2/README.md#44-the-graph-of-a-reading), diagonal survival at fixed sign, deficit and terminal state | normalized word | reversed ratio and low input | j pairs after a ≥ 7 | low output and multiplicity | ratio through j+1, m positive slot pairs |
| [Vela](contact44/README.md), five units, zero, specified tails to 18 | common tangent, signs supplied | H and E modulo cubes | current stop | current trit | sharp exclusive relative cut 25586 |
| [D10](duality/orbit10/README.md), four D6 parents at 13 | original, no sign labels | parent orbit and E modulo cubes | any next pair | full child orbit or nontie | six forms on 122 positions below relative 1305 |
| [K9](contact-class/k9/README.md), nine-unit entrance | original, signed ratio | A through 254, B through 416 | unit continuations through 21 and K2 | normalized contact or nontie | four extra forms, sharp |
| [K10](contact-class/k10/README.md), same entrance | same | same | add 23 | clipped at 729 retaining K2 for any initial zeros | K9 forms suffice, 257 states |
| [K10 exact](contact-class/k10/README.md), zero or one initial zero | same | same | add 23 | exact within tested window | 265 states, K9 forms fail, five suffice |

In the last row two outputs have offset 4374 and opposite centered
trits. An order test alone misses that distinction. [K11](contact-class/ROADMAP.md#next-independent-cycle-k11)
owns the remaining initial-zero problem. [D11](duality/ROADMAP.md#d11-candidates)
separately tests the five-form question with labels.

### Cycle 44 assignments

Fetch integrated main and freeze predictions before new scans.
For cycle 45 prepare a common table of domain, orientation,
observation, continuation, target and precision. Compare
[D9](duality/ROADMAP.md#d9-results) on orbit prediction with
[K9](contact-class/ROADMAP.md#k9-result-and-paper-iii-handoff)
on contact. A six-form unlabeled orbit result and a four-form
contact result answer different questions.

1. **Paper II · Arithmetic fibers.** Use the [one-or-three rule](synthetic2/README.md#41-how-many-histories-give-one-ratio)
   to study a ratio together with its low endpoints. Determine
   how growing low windows affect entropy and identify joint
   compatibility conditions beyond the two-pair threshold.
2. **Vela · Contact.** Test whether the [25586 lower bound](contact43/README.md#joint-tangent-tests-at-eighteen-units)
   suffices across all earlier histories. Reduce the remaining
   head classes before enumerating. Use the all-length negative
   rule to classify repeated silence beyond the first stop.
3. **Visibility.** At 59 units freeze a sparse gate audit before
   extending the census. Bound restart depth using the [order
   identity](cost43/README.md#exact-first-possible-error-scale).
   Check the separate plus branch and inherited tie exclusions.
4. **Astra Researcher · Realization.** Can a larger uniform
   initialization or successive applications of [the band construction](mid43/README.md)
   improve the square-root bound? Quantify the advantage over
   independent lifts and separate constructive and existential costs.
5. **Astra Lean.** After [signed reachability](formal43/README.md),
   certify diagonal entrance from a stated finite seed table
   or formalize the one-or-three subset invariant. Keep the
   ghost-to-seed interface explicit.

## Cycle 43 · Results

Base `1b3f59581c2189e2aa73400ba966b4a021628b6a`.
[Paper II §§41–43](synthetic2/README.md#41-how-many-histories-give-one-ratio)
counts histories per reading and separates two sampling laws.
[Lean](formal43/README.md) checks all ordered pairs of states.
[Realization](mid43/README.md) reaches a square-root number of
arbitrary slots. [Contact](contact43/README.md) reduces negative
silence at all even stops to the ordinary odd-unit criterion.
[Visibility](cost43/README.md) verifies the last 64 hits from a
later row and bounds the first possible error after a restart.
See [C18.234–242](../CONJECTURES.md#chapter-18) and [checks](../../CHECKS.md#cycle-43).

### Original questions

Start from fetched integrated main. Record the base and freeze
predictions before scans. Align the cycle 45 synthesis with
[D8 and successors](duality/ROADMAP.md) and [K8 and successors](contact-class/ROADMAP.md).
Distinguish present contact, future contact and full orbit prediction.

1. **Paper II · Realizability.** For the [minimal language](synthetic2/README.md#38-counting-arithmetic-ratios-by-a-minimal-backward-test)
   determine the distribution of arithmetic histories per ratio.
   Compare path growth, distinct readings and the entropy of the
   induced law. Find effective joint thresholds for two low pairs.
2. **Vela · Contact.** Starting with the [four survivors](contact42/README.md),
   test whether the missing current trit returns at greater joint
   precision. Prove an arbitrary-length criterion for negative
   silence or a new recurrence for this interior-zero position.
3. **Visibility.** Independently audit the [57-unit ledger](cost42/README.md)
   and its inherited windows. For 59 units separate the alternating
   lower bound from sufficiency. Seek a uniform restart criterion
   by comparing the last two scales before enlarging the census.
4. **Astra Researcher · Length.** Can [paired rotations](mid42/README.md)
   support more than logarithmically many arbitrary slots? Compare
   character decay for chosen controls with the law of actual
   surviving words. Keep these probability measures distinct.
5. **Astra Lean.** Discharge finite reachability in [Reverse42](formal42/README.md)
   or certify the 25-state refinement. Separate graph data from
   arithmetic seed and affine update assumptions.

## Cycle 42 · Results

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`.
[Paper II §§38–40](synthetic2/README.md#38-counting-arithmetic-ratios-by-a-minimal-backward-test)
counts distinct ratios and adds a low pair. [Lean](formal42/README.md)
proves conditional recognition. [Realization](mid42/README.md)
handles arbitrary selected slots within a logarithmic budget.
[Contact](contact42/README.md) resolves all four silent tails.
[Visibility](cost42/README.md) closes the local tests and gives
the 57-unit endpoint under the inherited comparison and censuses.
See [C18.226–233](../CONJECTURES.md#chapter-18) and [checks](../../CHECKS.md#cycle-42).

### Original questions

Use fetched integrated main, record the SHA and freeze predictions
before extending the samples. Keep the [D7](duality/ROADMAP.md)
and [K7](contact-class/ROADMAP.md) domains distinct from the
interior-zero family. Coordinate shared conventions with those
independent threads. Target a joint synthesis in cycle 45.

1. **Paper II · Arithmetic realizability.** Minimize the backward
   state test for [shifted ratios](synthetic2/README.md#36-which-shifted-ratios-are-arithmetic).
   Count distinct admissible ratios by a recurrence and determine
   their growth rate. Can the same criterion accommodate an
   additional midpoint or low-slot measurement? Bound the worst
   moving trit separately from typical low completions.
2. **Vela · Intrinsic prediction.** For the [four silent tails](contact41/README.md#eighteen-units)
   certify the first nonnegative hit or a new exclusive cutoff.
   Track dependence on earlier units and initial zeros. Test if
   equal tangent observations predict a common further pair,
   distinguishing contact prediction from orbit prediction.
3. **Visibility.** At $3K$ on the [64 remaining words](cost41/pending.txt)
   include the next dilations, newly tied routes and midpoint
   products. Exploit the two common prefixes. Audit upstream
   derivative comparisons and alternating witnesses before
   proposing a sharp endpoint or induction.
4. **Astra Researcher · Simultaneous realization.** Extend the
   [interval construction](mid41/README.md) to prescribed
   locations or two disjoint intervals. Identify what limits
   the width and compare with independent lifts at equal cost.
5. **Astra Lean.** Bridge [shifted comparison](formal41/README.md)
   to arithmetic recognition. Formalize the ratio image of a
   labeled path under explicit reachability assumptions, separating
   the finite graph and word-seed obligations.

## Cycle 41 · Results

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`.
[Paper II §§36–37](synthetic2/README.md#36-which-shifted-ratios-are-arithmetic)
gives an arithmetic image test, sharp shifted cutoff and bounds
on typical linear readings. [Lean](formal41/README.md) verifies
the iterated equivalence. [Simultaneous lifts](mid41/README.md)
control consecutive upper slots. [Contact](contact41/README.md)
gives sharp tangent windows and four eighteen-unit ties silent
before the center. [Visibility](cost41/README.md) leaves two
prefixes of length fifteen among 64 unresolved words.
See [C18.218–225](../CONJECTURES.md#chapter-18) and [checks](../../CHECKS.md#cycle-41).

### Original questions

Start from fetched integrated main. Freeze predictions and control
words before extending the samples. Preserve the stated sign,
survival and zero-placement domains.

1. **Contact · Vela.** In the [tangent separation](contact40/README.md)
   find the smallest sufficient truncations of H and the derivative
   ratio. Give witnesses for any necessary levels. Test whether
   the negative offsets form the same progression at eighteen units,
   separating tied and nontied parents before aggregation.
2. **Visibility.** At [index 1458](cost40/README.md) include the
   slot-two products with the midpoint, the adjusted input and
   the stage-one error in stage two. Test the two guards again
   on the 128 unprefixed-only and 64 recurring words. Audit
   upstream derivative costs before proposing sharpness.
3. **Paper II.** Compute limiting deficit frequencies from the
   [entrance table](synthetic2/README.md#34-diagonal-recovery-after-a-bounded-shift).
   Prove or disprove sharpness of the shifted ratio cutoff.
   At the entropy boundary bound moving linear trits separately
   from fixed ones, starting with the transfer on characters.
4. **Length · Astra Researcher.** Can the [nilpotent lifts](mid40/README.md)
   be combined to control a growing interval in linear length?
   Look for a primitive reaching anchors of large signed weight.
   Compare simultaneous and single-slot cost on the same targets.
5. **Astra Lean.** Iterate the [reverse equivalence](formal40/README.md)
   with varying precision. Start at an arbitrary stable degree
   and state separately the hypotheses needed for diagonal entry.

## Cycle 40 · Results

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41`.
[Oriented joint orbits](contact40/README.md) recover both children
on the tied ten-unit sample. The unoriented measurement fails.
[Paper II §§34–35](synthetic2/README.md#34-diagonal-recovery-after-a-bounded-shift)
recovers the diagonal suffix after a bounded shift and compares
single linear trits with full measurements. [Lean](formal40/README.md)
proves exact local precision loss. [Length](mid40/README.md)
is linear at all-ones anchors. [Visibility](cost40/README.md)
still has 192 pending words through 1457.
See [C18.210–217](../CONJECTURES.md#chapter-18) and [checks](../../CHECKS.md#cycle-40).

### Original questions

Fetch the integrated base, record its SHA and freeze controls
before extending any census. Keep the odd all-unit, even
interior-zero and signed-survival domains explicit.

1. **Astra Researcher · Length.** Find a positive inverse or a
   direct lift outside the [rotation rules](mid39/README.md#construction-rules).
   Can it beat the dense-anchor obstruction? Compare coverage of
   the upper half of the slots with the sparse geometric example.
2. **Vela · Contact.** Decide whether the full simultaneous
   projected H,E orbit predicts both signed children on the
   [tied ten-unit sample](contact39/README.md). Test the equal
   ratio-head control before enlarging the measurement. Derive a
   recurrence for the negative hits through sixteen units with
   the same zero, tracking nontied parents separately.
3. **Visibility.** Start with [192 prefixes](cost39/pending.txt).
   Extend the coupled row-13 precision at lattice index 990 and
   account for the next cross term at 1215. Compare the 128
   unprefixed-only cases with the 64 recurring ones. Reconcile
   the upstream ledger and alternating controls before claiming
   a sharp endpoint.
4. **Paper II.** On the diagonal offset class the [reverse
   ratio](synthetic2/README.md#32-reading-recent-digits-from-the-opposite-end)
   loses its unit denominator. Classify the leading degree loss and
   test whether shifting to the first nonzero coefficient restores
   a suffix decoder. Seek a small observable away from the terminal
   slots at the entropy scale.
5. **Astra Lean.** Prove the terminal-slot propagation and the
   single reverse step, including the degree loss of the inverse.
   Separate the five-unit identity, affine truncation and survival
   assumptions from the local algebra.

## Cycle 39 · Results

Base `b07326cf07698c62ecdac07ba757fba690ab5d31`.
[Recursive rotations](mid39/README.md) improve sufficient length
and have a matching lower bound for the specified implementation.
[Lean](formal39/README.md) verifies complementary products and the
first variation. [Contact](contact39/README.md) needs one invariant
trit above the projected orbit and has four negative offsets at
fourteen units. [Visibility](cost39/README.md) resolves 448 of 640
remaining prefixes. [Paper II §§31–33](synthetic2/README.md#31-a-single-moving-slot-remembers-an-offset)
recovers an offset difference and recent digits from high slots.
See [C18.202–209](../CONJECTURES.md#chapter-18) and [replays](../../CHECKS.md#cycle-39).

### Original questions

Record the integrated fetched base and freeze thresholds and controls
before new scans. Coordinate with the [parallel threads](../HANDOFF.md#chapter-18)
before changing their measurement conventions.

1. **Astra Researcher · Length.** Can the cost of a single
   [rotation family](mid38/README.md) be made linear in its anchor,
   closing the remaining log log factor for this method? Compare
   with designs that use more than logarithmically many independent
   digits per word. Keep all four arithmetic readings fixed.
2. **Vela · Contact.** On the [projected orbit collision](contact38/README.md#what-the-parent-can-predict),
   find a minimal extra reading restoring prediction on tied
   parents. Test a simultaneous parameter change on the parent and
   auxiliary response. Ask whether the negative offsets persist at
   fourteen units, especially after a nontied parent. Check the
   hypotheses before using the [K5 memory bounds](contact-class/k5/README.md) on this domain.
3. **Visibility.** Start with the [640 prefixes](cost38/residual.txt)
   at the [Y boundary](cost38/README.md#what-remains-at-twice-k).
   Derive the nonlinear corrections at $2K$ before using offsets
   486 and 1458. Split the 512 recurring prefixes from the 128
   unprefixed-only cases. Reconcile the derivative ledger and
   alternating controls before claiming a sharp endpoint.
4. **Paper II.** Is there a slow statistic visible in a small
   projection of the sparse lists? Compare the [entropy window](synthetic2/README.md#29-fluctuations-at-the-entropy-bound)
   with the [sufficient time](synthetic2/README.md#30-a-sufficient-time-from-shared-controls).
   Test whether the shared digits improve contraction on several
   slot differences at once.
5. **Astra Lean.** Starting from [Swap38](formal38/README.md),
   formalize the complementary product invariant and first change
   under insertion of a smaller degree in the rotating families.
   State separately the congruence for positive inverses and the
   word-level hypotheses.

## Cycle 38 · Results

Base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`.
[Shared controls](mid38/README.md) give subquadratic sufficient
length. [Swap38](formal38/README.md) verifies the preceding swap
identities and their first changed slot. [Twelve-unit contact](contact38/README.md)
separates word coordinates from projected orbits.
[Paper II §§28–30](synthetic2/README.md#28-recovering-both-signed-vectors-in-the-survival-law)
gives the signed limit and sharper bounds on conditional mixing.
[Visibility](cost38/README.md) leaves 640 unit prefixes at twice the first cutoff.
See the [claims](../CONJECTURES.md#chapter-18) and [replays](../../CHECKS.md#cycle-38).

### Original questions

Start from integrated fetched main. Record its SHA, freeze controls
and cutoffs before each new scan, and coordinate shared targets
through the [handoff](../HANDOFF.md#chapter-18).

1. **Astra Researcher · Length.** Can a single family of positive
   loops encode a block of adjacent slots at once? Test whether the
   swaps in [cycle 37](mid37/README.md) can share letters. Count
   independent controls per pair and keep both arithmetic readings.
   Separate lower bounds on a method from bounds on all words.
2. **Vela · Contact.** Continue the [ten-unit law](contact37/README.md)
   to twelve units after the same zero. Compare tied and untied
   ten-unit parents, locate the first possible auxiliary contribution
   and predict the projected parent precision before enumeration.
   Compare with [K4](contact-class/k4/README.md) only after checking
   its odd all-unit hypotheses.
3. **Visibility.** Extend [the gate](cost37/README.md) to full
   57-unit minus descent. Record each division depth, first error
   cutoff and the largest necessary tied index. Check the input
   guard and the derivative ledger separately before any endpoint
   claim. Keep the plus filter and its required cap explicit.
4. **Paper II.** Retain the actual surviving midpoint and offset
   vectors. Determine the communicating classes, seed weights and
   conditional laws inside each offset direction. Seek a statistic
   with slower relaxation than the [support test](synthetic2/README.md#27-how-much-randomness-reaches-the-slots).
5. **Astra Lean.** Formalize the equal-length swap with a nonidentity
   baseline and its action at the first changed slot. Connect it to
   [Offset37](formal37/README.md) and isolate the positive loop
   certificates needed for arithmetic realization.

## Cycle 37 · Results

Base `b760d5453bd9503b6c3511f47042190de7446653`.
[Adaptive swaps](mid37/README.md) give a nearly quadratic
sufficient length for simultaneous realization. [Paper II §§25–27](synthetic2/README.md#25-joint-escape-and-a-change-of-base-law)
computes joint survival and proves a conditional uniform law.
[Ten-unit contact](contact37/README.md) has two depths, with a
sharp projected cutoff at tied parents. [Visibility](cost37/README.md)
bounds the first possible error by depth. [Lean](formal37/README.md)
checks conditional offset propagation and matrix lifts.
See [C18.187–194](../CONJECTURES.md) and [replays](../../CHECKS.md#cycle-37).

### Original questions

Record the integrated fetched base, then freeze controls and
comparison windows before extending the censuses. Coordinate with
the separate [duality](duality/ROADMAP.md) and [contact class](contact-class/ROADMAP.md)
threads through the [handoff](../HANDOFF.md#chapter-18).

1. **Astra Researcher · Realization length.** Can one prescribe the
   four trits of [cycle 36](mid36/README.md) at linear cost in m?
   Compare the two interpolating blocks with the offset-preserving
   loops. If a restriction survives, identify the invariant and
   check at the first missing low target.
2. **Vela · Contact.** At ten units classify the first hit after
   the specified interior zero. Derive the effect of the auxiliary
   term before testing the [equal-parent control](contact36/controls.py)
   one pair farther. Seek unequal depths from a common parent
   measurement and distinguish word coordinates from orbit equality.
3. **Visibility.** For 57 units the alternating lower bound is
   118055546249062 and the gate predicts 10599967356 matching
   histories. Derive the next precision requirement and an upper
   bound on the first contributing midpoint as a function of depth.
   Use the [55-unit scans](cost36/README.md) as controls. Keep
   64-bit weights throughout and revisit the dilation length and
   tied corrections before extending either branch.
4. **Paper II.** Determine the exact joint escape rate for midpoint
   and offset survival. Does conditioning on both change the
   distribution of positive slots? Identify the communicating
   classes before applying the uniform-fiber comparison. Improve
   the cubic mixing upper bound or exhibit a slow statistic.
5. **Astra Lean.** Verify the offset-one propagation and commutator
   lifting identities for the sparse matrices. Separate the
   five-unit seeds and the positive word lengths from the algebra.

## Cycle 36 · Results

Base `b14612eed364c772da6818fade787834ab8d18c2`.
[Paper II §§22–24](synthetic2/README.md#22-exact-survival-of-the-midpoint)
computes midpoint survival and the conditional sparse law.
[Realization](mid36/README.md) extends to offset one. [Lean](formal36/README.md)
proves the three-pair matrices and interpolation. [Returning ties](contact36/README.md)
admit the transfer. [The 55-unit ledger](cost36/ledger.md) and
[finite replay](cost36/README.md) establish the twenty-first
sharp endpoint. See [C18.180–186](../CONJECTURES.md).

### Original questions

Record the fetched integrated base. Freeze predictions, allowed
inputs, precision and comparison controls before new censuses.
Leave [duality](duality/ROADMAP.md) and the [contact class](contact-class/ROADMAP.md)
to their independent threads.

1. **Astra Researcher · Realization.** At the [joint targets](mid35/README.md)
   determine the first positive midpoint offset whose value can vary
   with the history. Compare exact lengths and prescribe both midpoint
   trits. Derive its recurrence before extending the construction.
2. **Vela · Contact.** Classify the returning ties at even unit counts
   after the same interior zero, starting at eight units. Which admit
   the chosen transfer? Compare the six-unit graph controls in word
   coordinates. Give the independent threads explicit histories and
   distinguish failure of eligibility from coincidence of classes.
3. **Visibility.** Complete the remaining minus midpoint tests using
   the [cycle 35 replay](cost35/README.md#replay). Include depth two
   and all tied corrections strictly below twice the cutoff. Isolate
   any surviving boundaries before increasing precision. Test the
   plus branch separately and supply the 55-unit comparison ledger.
   Retain 39351848749690 as a lower bound until all three steps pass.
4. **Paper II.** Determine the exact survival law of the nonzero
   midpoint using the second constant and projective midpoint.
   Compare the conditional law given survival with the unconditioned
   sparse law. Seek a mixing estimate between the current linear
   lower and cubic upper bounds.
5. **Astra Lean.** Formalize the three-pair matrices and interpolation
   with evaluation at one on polynomials before truncation. Keep the
   exceptional second pair, the finite prefix table and arithmetic
   identification explicit.

## Cycle 35 · Results

Base `e6419552126ddee2522d81a361bdd2993674d310`.
[Joint realization](mid35/README.md) reaches all nine midpoint
pairs over every sparse target with linear length. [Paper II §§19–21](synthetic2/README.md#19-the-full-recognition-tradeoff)
completes the recognition tradeoff, bounds mixing from below and
proves concentration at the zero midpoint. [Basis35](formal35/README.md)
checks the swapped-block formula and power basis.
[One interior zero](contact35/README.md) rules out the specified
entrance and separates the ten pairs in an earlier relative class.
[The 55-unit descent](cost35/README.md) leaves 2,328,304 minus
midpoint candidates. See [C18.173–179](../CONJECTURES.md).

### Original questions

Start from integrated fetched main and record the SHA. Freeze the
prediction and comparison window before each new census.

**Independent threads.** [D1 · Duality](duality/ROADMAP.md) and
[K1 · Cohomological contact](contact-class/ROADMAP.md) each have
their own roadmap, file ownership and stopping criterion. They can
run without waiting for cycle 35. Send them stable results through
the chapter handoff. Reserve the numbered contact directories for
the main cycle.

1. **Vela · Contact.** At the prescribed entrance introduce one
   interior zero after five units. First rederive the response
   orders and eligibility. Identify which of the ten signed
   collisions from [cycle 34](contact34/README.md) split. If the
   entrance fails, characterize the obstruction before comparing
   maxima. Supply counterexamples or valid controls to K1.
2. **Astra Researcher · Arithmetic realization.** Extend the
   [linear construction](cost34/coverage.md) by one simultaneous
   midpoint measurement. Determine which values can occur at a
   fixed sparse target across lengths. Test whether the two blocks
   can control the extra coefficient or exhibit a dependency.
3. **Visibility.** The 55-unit candidate 39351848749690 is a
   lower bound. Extend the shortened reducer to recover Y at 3417 on the
   [two controls](cost34/README.md) and compare to the known ghost
   values. Check which new histories actually need that precision. Use the six-slot counts as independent checks before
   deeper descent. Seek a bound on the first contributing midpoint
   in terms of division depth, allowing linear depth.
4. **Paper II.** Bound mixing from below for growing width and
   compare with §18. Can the common random control be used more
   efficiently? Separate distribution from coverage. On the mixed
   classes determine the full tradeoff for recognition when the
   parent is read beyond 420.
5. **Astra Lean.** Formalize the swapped-block difference and the
   basis of powers of R from the linear construction. Separate
   low-slot coverage from the triangular argument.

## Cycle 34 · Results

Base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`.
[Paper II §§17–18](synthetic2/README.md#17-recognizing-the-mixed-child)
gives joint recognition at (1260,420), child-only recognition at
1288 and a cubic upper bound for mixing. [Sparse coverage](cost34/coverage.md)
has linear order. [Shear34](formal34/README.md) checks the two-pair
actions. The [signed suffix tests](contact34/README.md) divide the
64 labels into 54 classes. The [55-unit calculation](cost34/README.md)
confirms the predicted gate count. It does not establish sufficiency
at the forecast endpoint. See [C18.167–172](../CONJECTURES.md).

### Original questions

Record the fetched starting SHA. Freeze forecasts, precision
limits and comparison controls before expanding any census.

1. **Vela · Paper II.** Can the two mixed classes of §15 be
   recognized using the shorter child prefix through 1269?
   Determine the least child precision for recognition given
   the low signature. Include every competing class and all
   transports. Compare recognition with decoding the initial
   zero predicate when membership is already promised.
2. **Astra Researcher · Sparse realization and visibility.**
   Bound the least pair count for full coverage of m slots.
   Close the gap between counting and the quartic construction
   in §16, or find a new word obstruction. For 55 units the
   alternating candidate is 39351848749690 and the gate predicts
   2563344718 matches. Use 64-bit totals. Before increasing the
   census, derive the next surviving input route and test the
   two unprefixed boundary controls with the corrected reducer.
3. **Vela · Contact.** What can the first-hit function over all
   eligible suffixes recover about the five-unit prefix? Classify
   inputs with identical outputs. Compare observations with and
   without a trit, negative silence and eligibility information.
   Seek explicit separating suffixes for the distinct classes.
4. **Astra Lean · Realization.** Formalize the truncated sparse
   pair action in the coefficient ring. Prove the two shear
   identities on the zero fiber, with the signed length accounting
   separate. State what remains to formalize eventual coverage.

## Cycle 33 · Results

Base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`.
[Paper II §§14–16](synthetic2/README.md#14-when-the-sign-selects-the-decoder)
proves the cost of sign-dependent selection, identifies the mixed
label as the absence of an initial zero and derives asymptotic
uniformity of fixed sparse projections. [Lift33](formal33/README.md)
certifies the 24 listed parents and their labels after substitution.
The census that produced these inputs remains external.

[Contact](contact33/README.md) recovers every first nonnegative hit
below 54 with four readings on eligible inputs. [Visibility](cost33/README.md)
reaches 53 units. [Sparse realization](cost33/realization.md) gives
unbounded division depth on genuine words. This conclusion concerns
the sparse tests only. The [independent ghost replay](ghost33/README.md)
resolved the 32 boundary inputs and exposed errors in the shared
[coefficient reducer](scale13/README.md). See [C18.160–166](../CONJECTURES.md).

### Original questions

Record the fetched base. Freeze forecasts, maps and precision
limits before extending the census. Report the hypotheses needed
to pass from formal jets to arithmetic histories.

1. **Vela · Paper II.** In §13 the same seven readings work across
   signs given s. How many suffice if s may also select the decoder,
   with the forms still fixed? Separate the costs of a lookup and
   a cubic in the readings. Compare with choosing the forms after
   seeing s. Test whether mixed forms save a reading in this model.
2. **Astra Researcher · Visibility.** Test 13117282916566 at 53
   units and the gate prediction of 615287922 matching survivors.
   Follow 181,040 residuals. Prepare for the twice-cutoff boundary
   by locating the earliest input coefficient whose uncertainty
   survives both routes. Which long formal division chains are
   excluded by a word constraint?
3. **Vela · Contact.** All eligible paths hit before 54. Determine
   the linear cost of recovering the exact offset on this open
   window, with and without the trit. Does a single optimal map
   handle all finite cutoffs? Separate recovering the first
   nonnegative hit from deciding negative silence.
4. **Astra Lean · Realization.** Connect the canonical orbit theorem
   to explicit representatives of the two mixed signatures. Start
   with a certificate that each listed arithmetic parent lies in
   the indicated translated set. Distinguish checking a finite
   list from establishing that it exhausts the arithmetic inputs.

## Cycle 32 · Results

Starting SHA `c2027239c567e188e245f9e985e1a7eea5f11015`.
[Paper II §13](synthetic2/README.md#13-fixed-linear-readings-across-both-signs)
proves that the uniform cubic needs seven fixed linear readings
plus the sign, even allowing both arcs in one reading. Either
three or four readings can be assigned to the child in a separate
optimal design. [Lift32](formal32/README.md) derives all seven
substitution identities and proves the label on canonical models.

[Contact](contact32/README.md) gives the exact unbounded sequence
of first-hit periods for finite cutoffs approaching 54. Every
eligible path hits strictly below 54. [Visibility](cost32/README.md)
reaches 51 units and verifies the matching count and all 48,800
previous returns. See [C18.155–159](../CONJECTURES.md).

### Original questions

Record the fetched base and freeze forecasts, maps and precision
limits before extending a census. Separate finite checks from proofs.

1. **Vela · Paper II.** Determine the sharp number of fixed joint
   linear forms for one cubic across both signs. Count s separately
   as a degree-one input. Compare mixed forms with forms each reading
   just one arc. Start from the plane obstruction in §12 and allow
   all slots through 1269 and 423 for lower bounds.
2. **Astra Researcher · Visibility.** Test 4372427638858 at 51 units.
   Use the gate bijection to predict the matching count. Follow
   48,800 residuals, including 256 at depth three. Decide before
   scanning which unknown input terms can enter at or beyond twice
   the first correction. Seek a stopping rule for repeated divisions.
3. **Vela · Contact.** Determine the smallest period of the first
   hit, including silence, as the cutoff tends to 54 from below.
   Distinguish the whole correction series from the first hit.
   Compare the three-reading silence test through 51 with the tests
   through 53 and 53 + 2/3. Derive new error bounds before using 54.
4. **Astra Lean · Substitution.** Derive the seven identities
   required by Lift31 from the canonical series under tangent
   substitution. Start with the child coefficients at 407, 409
   and 411. Keep arithmetic orbit realization as a separate input.

## Cycle 31 · Results

Base `9bbacc3f80a0f0da3b9930f557f477ace2288886`.
[Paper II §12](synthetic2/README.md#12-how-many-positions-must-the-cubic-read)
settles raw and linear costs at fixed sign. [Lift31](formal31/README.md)
proves the preceding joint label under seven identities and rules
out a common quadratic part at two shears.
[Contact](contact31/README.md) classifies the moving paths, settles
silence at three readings and finds the first failure of period
three at 53 + 2/3. [Visibility](cost31/README.md) reaches 49 units.
The gate recurrence explains the return of all 14,272 previous
residuals. See [C18.150–154](../CONJECTURES.md).

### Original questions

Record the fetched starting SHA. Freeze the proposed maps, error bounds
and first possible failures before extending any census.

1. **Vela · Paper II.** How many coefficients must the joint cubic
   read? At the sharp prefixes of §11, try deleting one of the five
   child and four parent slots. Allow other positions for a lower
   bound. Count the sign separately and distinguish raw slots from
   linear combinations.
2. **Astra Researcher · Visibility.** Test 1457475879622 at 49 units.
   Apply the gate recurrence to the 14,272 residuals and follow the
   eight unprefixed exceptions separately. Bound the first omitted
   correction beyond 53/27 before expanding the search. Which parts
   of the stopping rule can be made independent of the length?
3. **Vela · Contact.** Characterize the 134 moving paths by the
   retained coefficients. Does the insertion action persist beyond
   offset 51? Derive the next terms of the free-tail window first.
   Determine the cost of detecting silence alone on eligible inputs.
4. **Astra Lean · Joint measurement.** Prove the cubic orbit label
   given the substitution identities in §11 and isolate the polar
   obstruction to joint quadratics. List the identities still needed
   to apply the result to arithmetic inputs.

## Cycle 30 · Results

Starting SHA `e4728979bf40f90815ada9cd5251f99e771cf546`.
[Paper II §11](synthetic2/README.md#11-selecting-a-formula-or-reading-the-child-directly)
finds a sharp joint cubic. With the child restricted to choosing
one of [two parent formulas](lifts30/README.md), degree four is
necessary and sufficient. [Lift30](formal30/README.md) verifies
the translation obstruction and the conditional square from §9.

[Contact](contact30/README.md) reduces all eligible lengths to
6 through 12 by three insertions. One insertion can change the
answer. Forgetting the trit saves no fixed linear reading.
[Visibility](cost30/README.md) reaches 47 units with a further
correction at 53/27. See [C18.145–149](../CONJECTURES.md).

### Original questions

Use fetched main. Freeze forecasts and precision bounds before
extending the census. Separate the measured child, the parent
output and the choice of formula.

1. **Vela · Paper II.** Determine the least degree permitting a
   two-polynomial menu on the mixed fibers. Use reduced ternary
   polynomials and the sharp prefixes in §9. Can the parent
   supply the shear at lower degree? Distinguish choice by one
   child bit from a single polynomial in joint measurements.
2. **Astra Researcher · Visibility.** Test the alternating bound
   485825293210 at 47 units. Follow the 2,736 residual cases,
   including the 16 matching cases. Derive the next admissible
   correction after the five-thirds boundary before extending
   the scan. Seek a recurrence for the first delayed pair.
3. **Vela · Contact.** Test the four-reading decoder beyond the
   three base lengths by proving compatibility with oriented
   insertion or finding its first failure. Separate the promised
   continuation problem from deciding eligibility. Compare the
   cost of recovering just the offset with the cost including
   the leading trit.
4. **Astra Lean · Separation.** Formalize the obstruction from
   three translations of the mixed orbit pair. Allow arbitrary
   output types. Prove the centered-square upper bound with
   shear and translation supplied. Keep the arithmetic realization
   and the precision required for those inputs separate.

## Cycle 29 · Results

Base `e3e891459c6ff0aee17ff70e0726c35a382574c0`.
[Paper II §9](synthetic2/README.md#9-measuring-an-orbit-by-one-value)
proves sharp prefix endpoints 1269 and 423 for the two mixed
children. [Orbit-constant readings](lifts29/README.md) require
child information and have exact menu sizes. [Lift29](formal29/README.md)
proves the three-reading lower bound under the §8 configurations.
[Contact](contact29/README.md) reduces the five-unit label to
five linear readings and a promised first hit to four.
[Visibility](cost29/README.md) reaches 161941764406 at 45 units.

### Original questions

Start from fetched main and record the base. Freeze forecasts
and precision bounds before new censuses. State the parameter,
available child information and whether readings separate points
or stabilizer orbits.

1. **Vela · Paper II.** For the two six-point orbits in each mixed
   class, find the least polynomial degree of an orbit-constant
   separator in canonical coordinates. Can a fixed polynomial
   work after every common substitution? Compare with allowing
   a child-dependent choice. Keep translation of a representative
   explicit when using nonlinear readings.
2. **Astra Researcher · Visibility.** Test the alternating lower
   bound 161941764406 at 45 units. Track the 3,592 residual paths
   and the first failure of the precision rule for composed
   Frobenius polynomials. Seek a structural rule for the stopping
   depth before scaling up the census. Include opposite controls.
3. **Vela · Contact.** Determine whether the seven readings for
   the unlabelled five-unit problem can be reduced by linear
   combinations through degree 33. Give a lower bound and an
   explicit decoder. Separate recovery of the whole label from
   prediction of just the first graph hit.
4. **Astra Lean · Separation.** Strengthen the §6 triangular span
   to attainment of every translated vector by one composed
   tangent change. Use this to prove the three-reading lower
   bound of §8 conditional on the two orbit models. Keep the
   arithmetic census separate.

## Cycle 28 · Results

Base `86edb940fb5e74229dd3ed779cfa0a913e4c0494`.
[Paper II §8](synthetic2/README.md#8-how-much-does-knowing-the-child-save)
gives exact measurement costs over [24 child classes](lifts28/README.md).
Three fixed linear readings separate parent orbits uniformly.
One child bit lowers this to two. [Lift28](formal28/README.md)
proves the earlier scalar obstruction under the §6 configurations.
[Visibility](cost28/README.md) reaches 53980588138 at 43 units.
[Contact](contact28/README.md) identifies the second Frobenius
power at offsets 18 and 36 and a two-coefficient first-hit test.

### Original questions

Use fetched main and record the base. Freeze predictions before
extending finite checks. Keep formal jets, actual parent points
and orbits of joint observations distinct.

1. **Vela · Paper II.** For the 24 classes with nonzero agreement
   at width 81, ask how the 19 single-history classes differ from
   the five exceptional classes. Can two fixed linear readings
   separate the parent orbits in every parameter? Specify whether
   the readings must be constant on orbits or only have disjoint
   sets of values. Give a smallest obstruction if the answer is no.
2. **Astra Researcher · Visibility.** Test the alternating candidate
   53980588138 at 43 units. Track the 320 residual paths and
   the four longest plus tests. Derive a precision bound for
   the quadratic correction before increasing the enumeration.
   Record a counterexample or exact remaining gap if it fails.
3. **Vela · Contact.** Find a structural explanation for the
   changes at 18 and 36. Can the degree-62 state be replaced
   by a small set of coefficients of five-unit responses?
   Test whether the first-hit law survives on paths outside the
   negative-silence test and distinguish changes of order from
   changes of trit.
4. **Astra Lean · Separation.** Formalize the obstruction in
   [Paper II §6](synthetic2/README.md#6-one-reading-in-a-chosen-parameter-two-uniformly).
   First prove the triangular span for the six tangent steps,
   then the impossibility of a uniform scalar linear reading
   under the displayed fiber hypotheses. Keep the census external.

## Cycle 27 · Results

Base `536c036e222338e3afb6a20a9cffad9ac38b3f85`.
[Paper II](synthetic2/README.md) proves that changing the parameter
raises the cost of fixed linear measurements from one to two on
the five exceptional fibers. [Lift27](formal27/README.md) proves
the formal residual sequence and naturality. The [parent census](lifts27/README.md)
extends the cutoff predictor to all 1,045 child orbits at width 81.
The [41-unit calculation](cost27/README.md) establishes 17993529382
and refutes the old midpoint bound. [Contact](contact27/README.md)
explains the lost winners by a first change at normalized offset 18.

### Original questions

Start from fetched main. Freeze predictions before extending finite tests.
Keep the fixed word, its joint orbit and the entire observation fiber separate.

1. **Vela · Paper II.** Classify the projected parent points and their
   stabilizer orbits in the five classes requiring distinct histories.
   Can a sparse set of parent coefficients distinguish the different
   histories after transport to a common child? Test whether the
   degree-426 predictor survives when the pivot hypotheses fail.
2. **Astra Researcher · Visibility.** Test the candidate 17993529382
   at 41 units. Determine which of the 96 exceptional histories
   recur and whether a uniform midpoint bound can replace a new
   census. Include opposite-digit controls and record any precision gap.
3. **Vela · Contact.** Explain why the first zero removes four even
   winners and two odd winners. Identify the earliest changed
   projection coefficient and test whether a smaller state proves
   equality of the positive-zero lists. Keep the derivative and
   projection precision requirements separate.
4. **Astra Lean · Comparison.** Formalize the kernel and image of
   the Paper II residual at arbitrary positive truncation. Check
   compatibility with forgetting slots before adding substitution.
   Keep word realizability outside the formal linear statement.

## Cycle 26 · Results

Base `845d5a44c4693904056ab528fea970b91a3f38d5`.
[Paper II](synthetic2/README.md) opens with the transport residual
and an orbit criterion for single-history agreement.
[Joint substitutions](lifts26/README.md) distinguish the 72 and 80
cutoffs by degree 426 in two child orbits. [Lift26](formal26/README.md)
proves the general first-change law including tied minima.
[Visibility](cost26/README.md) reaches 5997843130 at 39 units.
[Contact](contact26/README.md) extends the free-tail theorem to
arbitrary initial zeros. Positive zero counts preserve the maximum
and give 8 even and 12 odd winners per count.

### Original questions

Freeze predictions before extending a census. Record the word domain,
precision and parameter action. Distinguish a fixed history, a fixed
joint jet and a class of observations under changes of parameter.

1. **Realization · Vela.** For the [20 groups](lifts25/README.md)
   with equal low signature, E and degree-405 coefficient but different
   purity cutoffs, find the shortest parent prefix that predicts the
   cutoff. Test a criterion using the first incompatible coefficients
   of the joint substitution equations. Give controls where the two
   equations restrict the same parameter.
2. **Visibility · Astra Researcher.** Test the alternating lower bound
   5997843130 at 39 units. Separate delayed from matching signs before
   descent. Specify when the [two vanishing multipliers](cost25/README.md)
   still suffice for the plus calculation and audit index sizes for
   cutoffs beyond 32 bits.
3. **Contact · Vela.** Allow initial zeros before the [nine-unit
   seed](contact25/README.md). Determine the finite state precision
   needed for the derivative tests and re-entry calculations. Check
   the first zero separately, then classify stabilizing states where
   feasible. Keep a separate count per initial zero count. Test the
   record and both parities before extending the theorem.
4. **Lean · Astra Lean.** Extend the [quadratic law](formal25/README.md)
   to the first possible change under $t+c t^{h+1}$. Include the
   vanishing sum when several input terms reach that degree together.
   Separate the leading coefficient calculation from the existence
   of a substitution solving all remaining equations.

## Cycle 25 · Results

Base `0aec704783e6d29f52bb326d5c75494f7816f732`.

[Contact](contact25/README.md) gives all-length parity counts in
the unprefixed unit family from N = 6. [Lift25](formal25/README.md)
proves the first movement law. The [width-81 comparison](lifts25/README.md)
separates 19 single-history classes from five requiring distinct
histories. The [37-unit endpoint](cost25/README.md) is sharp.

### Original questions

Freeze predictions before extending a census. Record word and parameter
domains, inclusive cutoffs and any assumptions inherited from earlier
proofs. Separate formal solutions, actual histories and changes of
parameter on a single history.

1. **Realization · Vela.** At width 81 separate the [24 agreeing
   classes](lifts24/README.md) according to whether a single history
   suffices. Give explicit representatives where distinct histories
   are necessary. Can the stabilizer of E predict the first width
   at which a single-history witness disappears?
2. **Visibility · Astra Researcher.** Test the alternating lower bound
   1999281046 at 37 units. Track the [derivative descent](cost24/README.md)
   by depth and determine whether its error window stays sufficient.
   Bound the plus gaps independently and justify any increase beyond
   the degree-814 representatives.
3. **Contact · Vela.** Partition the 512 nine-unit prefixes by the
   negative equations and derivative data needed in the [free-tail
   proof](contact24/README.md). Identify which admit the two-loss
   reduction. For any that escape it, give the missing hypothesis or
   a witness. Test both length parities before claiming a global bound.
4. **Lean · Astra Lean.** Formalize the effect of the quadratic
   substitution coefficient at 405 and 1215 under the [sparse
   support hypotheses](lifts24/README.md). Separate invariance of the
   early coefficients from existence of a substitution preserving
   the entire measured discrepancy.

## Cycle 24 · Results

Base `8c392b1bffd18d3e6e27932eeeead99c994b7263`.

[Lift24](formal24/README.md) characterizes the exceptional direction.
[All eleven-unit ties](lifts24/README.md) lose it in word coordinates
by width 28, while [one history](example24/README.md) realizes it
under tangent substitutions at width 81. The [35-unit proof](cost24/README.md)
closes at 666427018. The [two-seed classification](contact24/README.md)
removes both the first-pair and suffix restrictions.

### Original questions

Freeze predictions before extending a census. State the word domain,
substitution rules and inclusive precision. Separate formal kernels
from actual word differences and linked comparisons from pooled ones.

1. **Realization · Vela.** Classify when a degree-405 difference is
   realized across the full family of eleven-unit ties. Which observed
   signatures allow agreement for a nonzero difference? Track new
   histories under narrowing and the effect of order-one substitutions.
2. **Visibility · Astra Researcher.** Test the alternating lower bound
   666427018 at 35 units. Check whether matching signs again descend
   to the previous exceptional set. Identify a reproducible criterion
   for when the derivative test has to go one pair earlier. Keep an
   independent bound on plus gaps.
3. **Contact · Vela.** Remove the first-pair restriction in the
   [reverse calculation](contact23/README.md). Classify the paths
   with at most two losses that pass the seed equations. Determine
   which cycles and terminal words survive the positive-coefficient
   test. Distinguish equality from a possible strict improvement.
4. **Lean · Astra Lean.** Extend [Lift23](formal23/README.md) to
   variable widths in the guaranteed window. Prove the kernel cutoff
   and characterize equality when the source begins at 405, including
   truncation and the multiplier sign. Keep arithmetic occurrence
   separate from the polynomial statement.

## Cycle 23 · Results

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34`.

[Widths 1–81](lifts23/README.md) separate the last actual difference
from the formal kernel cutoff. [Lift23](formal23/README.md) identifies
the first mismatch and [two words](example23/README.md) realize the
exception at width six. The [33-unit endpoint](cost23/README.md)
is sharp despite failure of the opposite-sign pattern.
[Moving the cut](contact23/README.md) excludes all longer returns
after initial 11 or 12, even with an arbitrary tail.

### Original questions

Freeze predictions before extending a census. Specify the word domain,
parameter changes and inclusive endpoints. Separate finite evidence,
research proofs and formal statements.

1. **Realization · Vela.** Vary the width in [§4](synthetic/README.md)
   within its guaranteed window. Derive the first precision at which
   the formal kernel vanishes and compare with the last actual difference.
   Track whether changing width splits the eight keys. Report linked
   equality separately from membership in pooled raw and saturated sets.
2. **Visibility · Astra Researcher.** Test the alternating lower bound
   222142342 at 33 units. Determine whether the opposite-sign condition
   resolving the [eight exceptions](cost22/README.md) propagates or
   identify the next missing coefficient. Check plus gaps independently.
3. **Contact · Vela.** Move the aligned insertion cut one pair into
   the fixed suffix, keeping the original word at empty insertion.
   Recompute signs and derivative orders for both seeds before applying
   the [K and W recurrences](contact22/README.md). Test whether the
   equality block rotates and record any failure of the hypotheses.
4. **Lean · Astra Lean.** In the fixed source window prove the first
   degree mismatch between negative cubing and the nonzero formal
   shift. State the truncation and fixed-signature hypotheses explicitly.
   Separate this polynomial lemma from occurrence in actual words.

## Cycle 22 · Results

Base `0b6a70dd3d413c640a8b8f6a603c58cadba793c4`.
[Formal transport](formal22/README.md) commutes with forgetting.
[Arithmetic differences](lifts22/README.md) disagree until the
kernel vanishes at r = 28. The [31-unit test](cost22/README.md)
closes at 74047450. The [second seed](contact22/README.md) forces
the same block and the derivative recurrence explains offset 506.
Neither the endpoint induction nor a general contact formula follows.

### Original questions

State the word domain, precision and permitted parameter changes.
Freeze predictions before extending a census. Keep the formal
obstruction spaces and the arithmetic sets separate.

1. **Realization · Vela.** In the [eight linked fibers](lifts21/README.md),
   vary the number of g coefficients observed. For each surviving
   source difference, compare the formal shift with actual cubing
   and identify the first precision at which the counterexample
   disappears. Distinguish a zero kernel from arithmetic agreement.
2. **Visibility · Astra Researcher.** Test 74047450 at 31 units.
   Resolve the eight [minus-branch constant failures](cost20/sparse.txt)
   by identifying the first surviving higher term. Check the plus
   gaps separately and give the necessary input precision or an
   explicit obstruction to induction.
3. **Contact · Vela.** At the [second seed](contact21/README.md)
   study the first pair taking the sign to zero. Can the shifted
   row force an early hit on this last branch? Retain the five-pair
   counterexamples to a purely sparse argument. For the derivative
   calculation isolate the term at 506 after the second cancellation.
4. **Lean · Astra Lean.** Formalize the fixed-width lift map of
   [Paper I §4](synthetic/README.md#4-transport-of-the-precision-sequence)
   from M = 243 to 729. Start with the differential square, then
   the induced relative map and its compatibility with forgetting.
   Distinguish the map of complexes from any choice of affine lift.

## Cycle 21 · Results

Base `90c02510226e82f3e2336eeb8e73f259d77e4e64`.
[Lean](formal21/README.md) proves the specified local cokernel
comparison. [The eight-fiber test](lifts21/README.md) rules out
an affine realization with the proposed linear part. The [eighth
endpoint](cost21/README.md) is sharp. [One seed](contact21/README.md)
forces powers of `2211` at all lengths for the fixed cut and suffix.

### Original questions

The first paper, [Synthetic Cohomology of Witt Carries I](synthetic/README.md),
is the starting point. Separate operations on formal complexes from
statements about words. Record predictions before each extension.

1. **Realization and comparison · Vela.** Fix the eight largest
   [depth-486 fibers](fibers12/README.md). Under a nonzero pair map,
   does the linear isomorphism on lift kernels carry the differences
   of realizable parents to realizable differences? Specify which
   child data and substitutions are held fixed. Give a criterion
   or a counterexample before proposing a map on the affine fibers.
2. **Uniform visibility · Astra Researcher.** Test the next endpoint
   24682486 at 29 units. Track the plus-branch tie separately from
   the minus-branch constant test. Explain where the earlier sparse
   reduction needs a higher coefficient, with a realizable witness.
3. **Contact · Vela.** Resolve the [remaining derivative cancellation](contact20/README.md#a-direct-reduction-of-the-strict-derivative-estimate)
   or identify the next necessary term. Test whether the delayed
   discrepancy projection for the second seed follows from sparse
   silence alone, independently of inserted length.
4. **Formalization · Astra Lean.** Link [Lift18](formal11/README.md)
   to [Cohom20](formal20/README.md) by implementing the relative
   cokernel comparison in §3, first at the 31 local precisions.
   Verify compatibility with forgetting one coefficient. Keep
   the [boundary correction](formal20/README.md) as a separate target.

### Longer-term questions

A second paper needs an arithmetic prediction beyond this first
comparison. Seek a natural pairing or a secondary obstruction that
retains the cube term lost by the first quotient. Test a proposed
contact invariant on the two individually oriented seeds before
using it to predict the record. A general theory of interior zeros
also requires new word windows.

## Cycle 20 · Results

Base `c03f0a53a48cd9db9d742a0dd8f3ce05bebee562`.
[Paper I](synthetic/README.md) compares the two obstruction problems.
[Lean](formal20/README.md) verifies the quotient and path operations.
[Linear measurements](linear20/README.md) distinguish the triangles
from the parallel lines. [Contact](contact20/README.md) resolves
the longer finite single-seed tests and reduces the strict bound.
[The seventh endpoint](cost20/README.md) is sharp at 27 units.
Two exceptional prefixes require coefficients beyond the sparse data.

### Original questions

Freeze predictions before extending a census. Record the measurement
menu, word domain and precision of each result.

1. **Comparison.** Vela should test whether the [two-form argument](linear19/README.md)
   extends to the remaining triangle and parallel-line cases. Identify
   the free directions under substitution and compare recognition
   with promised membership.
2. **Composition.** Astra Researcher should test 8227498 for 27 units
   and isolate what would close the [sixth comparison](cost19/README.md)
   under induction. Track the precision actually required from the
   degree-814 inputs.
3. **Contact.** Vela should seek a direct proof of the strict
   [derivative bound](contact19/README.md) independent of matching
   endpoints. Test whether [two-seed rigidity](blocks/README.md)
   leaves a genuine improvement for a single seed.
4. **Lean.** Astra Lean should investigate the two missing coefficients
   in each [short jet](formal19/README.md) at the previous pair.
   Identify the first correction outside the current pair window
   and verify it or give a smaller kernel-checkable input.

## Cycle 19 · Results

Base `18cd603a6fc6574e07a67ec3fd57740aa375ed82` includes the
[block census and rigidity proof](blocks/README.md) from PR #36.
[Two linear forms](linear19/README.md) solve recognition on T.
[The sixth endpoint](cost19/README.md) is sharp and supplies the
last derivative bound for [alternating descent](contact19/README.md).
[Lean](formal19/README.md) reduces the remaining two controls to
eleven-unit data and finite polynomial tests.

### Original questions

Record predictions before extending any census. Give exact
precision and distinguish formal series from realizable words.

1. **Comparison.** Vela should explain the adaptive saving on T
   in terms of the substitution action. Which competing labels
   force the final choice? Test whether a single linear
   measurement can replace that choice at the same total cost.
   Specify the measurement menu and membership assumption.
2. **Composition.** Astra Researcher should investigate the sixth
   endpoint 2742502 for 25 units. Is the repeated derivative
   comparison closed under an explicit induction, or does it need
   a new input beyond the current degree-814 rows? Separate the
   alternating family from other trajectories.
3. **Contact.** Vela should study starts of the [alternating test](contact18/README.md)
   where the order exceeds $16h+1$. Can this occur at all?
   For the central case test whether the possible isolated term
   survives the next coefficient, including initial zeros.
4. **Lean.** Astra Lean should target the remaining first-response
   hypotheses through 3889 for the two [auxiliary controls](formal18/README.md).
   Seek a shorter word reduction or a kernel-checked finite
   certificate, and state the cost of verification.

## Cycle 18 · Results

Base `5cc8af42cfd865de4aa57b79ccf2e2b1de4d1405`.
[Adaptive recognition](queries18/README.md) saves one reading on
triangle T. [The fifth endpoint](cost18/README.md) is sharp.
[Opposite digits](contact18/README.md) face a new obstruction,
and [Lean](formal18/README.md) removes the auxiliary hypothesis.

### Cycle 18 · Original assignments

Record predictions before extending a census. State the measured
windows, word class and exact hypotheses for every conclusion.

1. **Comparison.** Vela should test whether adaptive queries ever
   save a coefficient over fixed queries on the two triangles
   and the other residual orbits. Use the [line-pair costs](lines17/README.md)
   as controls. Separate promised membership and recognition.
2. **Composition.** Astra Researcher should test the fifth
   endpoint 914170 for twenty-three units. Can a common induction
   replace the increasing chain of derivative cancellations?
   Identify the first input not covered by the degree-814 rows
   or prove they still suffice at this scale.
3. **Contact.** Vela should consider the remaining `21` case
   in the [scalar test](contact17/README.md). When the earlier
   tie ends opposite its trigger, can its centered response have
   the necessary term at $44m/27$? Compare the alternating image
   with the other histories. Keep formal series separate from
   realizable prefixes.
4. **Lean.** Astra Lean should target the auxiliary noncube
   interval in the [short hypotheses](formal17/README.md).
   Determine which terms follow from the general word bounds and
   which still require a finite certificate. Preserve both
   leading-zero controls.

## Cycle 17 · Results

Base `8606d33e198661b2888dc9205a834419e3522918`.
[Parallel lines](lines17/README.md) have sharp probe counts.
[The fourth endpoint](cost17/README.md) is sufficient and
[the fixed suffix](contact17/README.md) admits a restricted
upper bound. [Lean](formal17/README.md) explains the 246-degree
difference under the stated fourteen-unit hypotheses.

### Cycle 17 · Original assignments

Record forecasts before extending a census. Give exact cutoffs
and keep word theorems separate from coefficient hypotheses.

1. **Comparison.** Vela should classify the least joint cutoffs
   for the two parallel-line cases and compare them with the
   [triangle tradeoffs](triangles16/README.md). Can a parent-only
   observation detect the component? Require truncated collisions
   and account for the full substitution action.
2. **Composition.** Astra Researcher should test the fourth endpoint
   304726 for twenty-one units. Separate histories in the alternating
   image from other histories. Identify which derivative estimates
   can be iterated and where the finite reduction grows.
3. **Contact.** Vela should use the [centered formula](contact16/README.md)
   to ask which sparse states could cancel the term at relative
   degree 51. Seek a realizable improvement or a restricted upper
   bound for the fixed suffix before considering other tails.
4. **Lean.** Astra Lean should target the [inner coefficient](bridge16/README.md)
   with no leading zeros. Can the shorter delayed response and
   the two product orders certify the first surviving coefficient
   without expanding the whole stem? Distinguish what changes
   under a leading zero.

## Cycle 16 · Results

Base `42fbe51b15cd573f9f7675d1b48250d24b95b954`.
[Sharp precision](triangles16/README.md) resolves both triangles.
[The third endpoint](cost16/README.md) is sufficient, and
[block insertion](contact16/README.md) gives an infinite family
at the record ratio. [Lean](formal16/README.md) proves a wider
window after the last zero multiplier.

### Cycle 16 · Original assignments

Record predictions before extending a census. Work from the
[cycle 15 results](README.md) and state which earlier reductions
are needed in each argument.

1. **Realizability.** Vela should isolate the missing distinction in
   the two triangles. What is the least jet precision that separates
   their components under arbitrary joint substitution? Give
   matching truncated collisions or a gap between bounds.
2. **Composition.** Astra Researcher should test sufficiency at
   101578 for the third scale under the same initial-zero and
   trigger assumptions as the earlier decoder. Reduce possible
   longer delays by reversing the transition and treat histories
   outside its image separately.
3. **Contact.** Vela should track the first post-sparse coefficients
   under repeated insertion just before the twelve-digit suffix.
   Does even one seed attain the record indefinitely? Compare
   against the two misplaced blocks and explain the two additional
   matches at eleven. A selected family cannot certify a maximum.
4. **Lean.** Astra Lean should turn the restart bound into a theorem
   indexed by the last vanishing multiplier. Determine which extra
   coefficient data would suffice to detect the first surviving
   class outside that bound. Separate conditional lemmas from word
   consequences.

## Cycle 15 · Results

Base `b4810d5ca3b3c35392f92867cccf99505c653878`.
[Joint equations](fibers15/README.md) resolve all 33 cases.
[Delay propagation](delay15/README.md) gives an infinite lower
bound family. [Shorter prefixes](contact15/README.md) distinguish
all 144 comparisons and [Lean](formal15/README.md) proves arbitrary
list transport with precision gains.

### Cycle 15 · Original assignments

Record predictions before extending a census.

1. **Realizability.** In the 33 cases where the initial-zero flag
   fails, which additional unit digits can be detected by intrinsic
   equations in the joint child and parent? Test the two parallel
   lines and the three-point cases. Distinguish recovering a digit
   from recovering the component that contains a parent.
2. **Composition.** Determine when the weighted delay identity
   propagates to a third scale. Test the first unaccounted scalar
   correction and give a sufficient seed window or an obstruction.
3. **Contact.** Compare the twelve level-ten matches to the twelve
   at level nine beyond their leading terms. Can one predict the
   first discrepancy from a shorter prefix? At level eleven the
   offset for equality is 12393. Seek a family or a mechanism
   forcing the repeated ratio to stop.
4. **Lean.** Package the five-unit start and regeneration as an
   induction over arbitrary lists of unit pairs. Derive a word-level
   consequence for discrepancy classes with the precision tracked
   along the entire list, including vanishing multipliers.

## Cycle 14 · Results

Common base `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75`.
[History coordinates](fibers14/README.md) resolve the 54 unions
and [the seed calculation](cost14/README.md) explains both sharp
endpoints. [Graph contact](contact14/README.md) separates equality
of orders from tripling. [Lean](formal14/README.md) establishes
the complete start at five units, including arbitrary leading zeros.

### Cycle 14 · Original assignments

Record predictions before extending a census.

1. **Realizability.** Separate ambiguity caused by the child
   stabilizer from ambiguity caused by multiple histories. For the
   54 non-affine unions of affine parts, does conditioning on
   initial zeros or their absence restore affineness? Find a
   second intrinsic coefficient test or a counterexample.
2. **Composition.** The last two endpoints come from sums of two
   offsets. Can the surviving scalar costs predict these offsets
   from a shorter prefix? Give a sufficient window and compare
   the sharp cases before moving to the next scale.
3. **Contact.** Explain the repeated coefficient at offsets 243
   and 405 from the pair recurrence. Determine whether the twelve
   level-nine matches inherit an earlier graph comparison. At
   level ten $D=19683$, the current ratio requires offset 4131.
   Distinguish recurrence of this ratio from growth.
4. **Lean.** Establish the starting hypotheses of
   [response propagation](formal13/README.md) at $M=9$. Start
   with five units, then permit leading zeros. State precisely
   where any finite seed verification is needed.

## Cycle 13 · Results

Common base `71f23a33cde26a237fae8f044d1af270e7f9504e`.
[Child orbits](fibers13/README.md) exhibit two different sources of
non-affine parent sets. [Digit recovery](scale13/README.md) uses
a correction at power ten. [Graph contact](contact13/README.md)
gives twelve matches. [Lean](formal13/README.md) derives response
windows and their propagation.

### Cycle 13 · Original assignments

Freeze predictions before extending a census.

1. **Realizability.** At depth 486, which of the remaining raw
   fibers become affine over a fixed child after invertible substitution?
   Group children by orbit first. Test for a non-affine union when
   distinct raw observations coalesce. Seek an equation explaining
   the first exception.
2. **Composition.** Use the differentiated auxiliary estimate to
   predict a noncube endpoint at scale $3^8$. Can the correction
   terms be bounded uniformly over the number of initial zeros?
   Identify the first scalar cost that survives differentiation.
3. **Contact.** Explain the four offset-459 cases by studying contact
   with $g=-U^3/(1+U)$, $U=E/g^2$. At level nine $D=6561$,
   matching $1102/45927$ requires offset 1377 above $45D$.
   Separate agreement to this threshold from strict improvement.
4. **Lean.** Derive the response-class assumptions of the transport
   theorem from explicit unit updates and row bounds. Track which
   support hypotheses still require word-level arguments.

## Cycle 12 · Results

Common base `8ae92ce7a663253a1773e3c2b5474eb3b5cee05e`.
The [digit calculation](scale12/README.md) and [Lean transport](formal12/README.md)
isolate the correction beyond the leading map. The [parent equations](fibers12/README.md)
show exactly how parameter choice changes the eight largest fibers.
The [new contact record](contact12/README.md) exceeds the forecast.

### Cycle 12 · Original assignments

Record predictions before extending a census.

1. **Composition.** At scale $M=3^7$, predict the last visible
   noncube degree needed for digit recovery. Can one propagate a
   bound with the two leading coefficients and a small set of
   correction terms? Separate the zero-prefix family from any
   claim about unrestricted histories.
2. **Realizability.** Can equations on the measured child itself
   characterize the attainable parent jets without enumerating
   seeds? Start with the eight largest fibers. Check whether the
   criterion survives invertible substitution.
3. **Contact.** For level eight $D=2187$, matching $122/5103$
   requires $J=27D+243$. Predict which silent ties reach an H
   offset of 243 above $45D$. Include a direct precursor check
   for a maximal candidate, and distinguish ties from improvements.
4. **Lean.** Prove the leading transport on truncated representatives
   with explicit support assumptions. Identify where the multiplier
   descends modulo cubes and where the wider formula needs a lift.

## Cycle 11 · Results

Common base `6263f188bccfc48646ea890db2fa3ec03599095c`.
[Two consecutive pairs](compose/README.md) and [a reconstruction of
parent sets](realize/README.md) complement the [formal lifting
sequence](formal11/README.md). The [contact argument](contact11/README.md)
explains the five offsets and leaves the earlier ratio unbeaten.

### Cycle 11 · Original assignments

Use the [post-cycle assessment](cohomology/README.md) as a starting
point. Freeze predictions before testing new word families.

1. **Composition.** Determine what data must accompany the discrepancy
   class to predict its image after a genuine unit pair. Check two
   successive pairs and explain the failures at depth 1458. Simple
   cubic substitution kills the whole class.
2. **Realizability.** Use the next ghost equation to reduce the formal
   freedom in the lifting complex. Explain at least one impossible
   extension and test on the [parent fibers](lift10/expected.txt).
3. **Contact.** Derive a transfer beyond the last comparison slot or
   find a counterexample. Test the 51 remaining level-seven words by
   an independent contact calculation.
4. **Formal work.** Verify the lifting kernel and precision exact
   sequence for truncated polynomials. Keep word realizability and
   coefficient query costs distinct from dimensions.

## Cycle 10 · Results

Base `0fe2294786c639faedcc27391ef48c581d814ca4`.
The [derivative law](differential10/README.md), [probe certificate](probes/README.md)
and [parent boundary](lift10/README.md) answer the first two questions
below. [Five independent checks](beyond10/README.md) test the third.
The [next cycle](contact11/README.md) extends the transfer on unit histories.

### Cycle 10 · Original assignments

1. **Explain the differential rule.** Derive the two exceptional
   early tuples from the parent recursion. At depth 486 close the
   18–20 gap for fixed raw measurements of the parent coefficient
   and digit under invertible substitutions.
2. **Can the parent be recovered further?** Test how much more of
   parent A is determined when g stops at 728 and E reaches 1244.
   Separate recovery in a chosen parameter from recovery up to
   substitution. Look for the first genuinely distinct parent jets
   after the digit is known.
3. **What follows the last comparison slot?** The first four silent
   examples occur at depth 1458. Predict the next term before testing
   the 56 silent examples one level later. Extend the transfer
   precision before inferring a new J from H alone.

## Cycle 9 · Results

Base `45377255f85c452803039c3a5f87e2ad00fbd7cc`.
[Lean reconstruction](formal9/README.md) supplies the two parent
candidates. [Source analysis](source9/README.md), [sparse support](support/README.md)
and [parameter orbits](orbits/README.md) give the third-scale
comparison. The [differential test](source9/differential.md) selects
the digit. The contact examples improve the earlier lower bound.

### Cycle 9 · Original assignments

1. **Which parent information is intrinsic to a child?** At depth 486,
   classify the orbits of the [two difficult pairs](tripling/README.md)
   under common changes of parameter. Does the raw E endpoint 1242
   suffice after substitution? Keep g fixed through 728.
2. **Why these offsets?** Prove the gaps and the sparse support of
   G and F from the unit recursion. Test whether the comparison
   $i \mapsto (i+54k)/3$ predicts every possible first term.
3. **Which words are covered?** Extend safety and classify incoming
   parents before attempting all lengths at $(486,972)$. Separate
   arbitrary words from the nonzero length-11 census. Only then
   price a general third-scale decoder.

## Cycle 8 · Results

Base `ef17ce16c0a21933c879eefc7cd8bb10ed989f3f`. The
[formal law](formal8/README.md) uses parent and child together.
[Sibling equations](parent/README.md) explain the two-scale
compression with a finite table. [Individual costs](cost/README.md)
separate robust adaptive policies from invariant readings.
[Third-scale tests](tripling/README.md) refute both unchanged lookups.

### Cycle 8 · Original assignments

Keep recovery and equivalence together. [Cycle seven](scaling/README.md)
gives a common decoder at two depths. Freeze predictions before
enlarging the domain.

1. **Which measurements are intrinsic?** Replace the single order
   query by individual coefficient tests. At $(162,324)$ determine
   the cost of detecting the first nonzero term through 411.
   Separate invariant queries from policies whose final answer alone
   is invariant. Start with the [sharp pair](decoder/README.md).
2. **Can we explain the table?** Derive the dependency of the omitted
   coordinates on the eight joint readings, or a direct formula for
   the last digit from the parent unit step. Compare histories giving
   the same signed output and different digits. Seek a Lean theorem
   connecting these tests to actual words.
3. **Does the decoder extend?** Before tripling again, justify the
   parent classification and raw precision at $(486,972)$. The
   archive clips both orders and safety through 863 no longer suffices.
   Treat shorter finite searches as discovery only.

The normalization and earlier minimum problems below remain open.
The new decoder does not improve the contact record or certify the
exceptional traversal at vertex 917.

## Cycle 7 · Results

Base `a4e410d9f16498f7df819639036f8dcb15ce10c4`. The
[scaled four](equivalence/README.md) fail even with the trigger.
The [order correction](decoder/README.md) recovers the digit.
The [two-scale decoder](scaling/README.md) works across 191 profiles.
[Lean](formal7/README.md) verifies polynomial invariance and two
failure examples. This cycle prioritized the first two questions.

### Original questions

[Assessment after six cycles](assessment.md). Keep the three
recovery questions distinct. Freeze predictions before new searches.

1. **Contact.** At $(162,324)$, do the trigger and the four scaled
   readings at 162, 216, 234 and 378 recover the last digit?
   Use every incoming edge before deduplicating. Track changes under
   invertible substitution. A signed first term can survive a cache
   alignment that alters other coefficients.
2. **Comparison.** For the same population, test the directed
   contact separately. Tabulate which classes split when adding the
   trigger, require explicit conflicting words for every failed
   implication, and compare fixed and adaptive reading costs.
3. **Normalization.** At $D=729$ extend the comparison from
   $J<27D$ through $27D+27$. Identify the first omitted terms that
   explain the new excess. Formalize the next window with its raw
   input precision. Test $15309J>365d$ at each fixed sign. Improving
   a constant and exhibiting a divergent family are different goals.
4. **Earlier minimum.** [Vertex 917](twelve/README.md) was resolved
   in cycle 9. Resume at the surviving unit histories. Record the reason for any
   traversal abort. Do not use safety above the proved range without
   checking the exceptional zero.

## Cycle 6 · Results

Base `a6d738959f616d3bbec24ae5c1f994fda1218dee`. The
[new example](record/README.md) and its [final replay](direct/README.md)
beat the record. The [formal result](formal6/README.md) recovers the
five terms from two unit estimates. The [measurement comparison](clipped/windows.md)
and [clipped spectra](clipped/README.md) address the inverse question.

### Original questions

**Can any word on this ray beat $121/5103$?** Keep the curve sign
fixed when comparing a family. The two exact spectra are restricted
to one directed suffix and two starting pairs.

1. Revisit the [99 equal outcomes](nine/README.md). Identify the
   earliest coefficient that must change to pass the record. Freeze
   the prediction before testing further histories or larger scales.
2. Extend the [clipped-order analysis](paths/README.md) to a new
   starting pair. Preserve distinct paths when the same vertex can
   yield different excesses. Prove the input precision before pruning.
3. Connect the [Lean transfer](formal5/README.md) to the two
   earlier unit steps, or prove a sufficient digit-level hypothesis
   for its input windows. Keep the computational coverage separate.
4. Resume the [minimum-depth investigation](six/README.md) for
   $189J>4d$. At $e\ge864$ the existing safety screen alone cannot
   justify the safe scale reduction.

## Cycle 5 · Results

Base `ae86302543d980a95cfce6f4533d59d9aa9d82b0`. The
[fifth term](nine/README.md) separates the nine ties.
The [directed spectra](paths/README.md) cover arbitrary lengths
at two pairs, and [Lean](formal5/README.md) reaches both observed
orders. The [earlier minimum](six/README.md) has a new lower bound.

### Original questions

**Can $5103J>121d$ occur at $8/7$?** A positive answer would
improve the observed ratio. The finite search gives no upper bound.

1. Compare the [nine ties](next/expected.txt) surviving through $26D$.
   Eight give $J/D=80/3$ and one gives $242/9$. Derive the terms
   that distinguish them. The transfer with remainder $O(27D)$
   still covers both readings. Keep intermediate coefficients.
2. At [vertex 397](comparison/README.md) extend the shortest-path comparison
   to longer paths. Seek a sufficient precision for distinguishing continuations
   without a length cutoff. Record a prediction before enlarging
   the sample. Treat clipped order labels separately.
3. Formalize the initial tie test under explicit transfer hypotheses.
   Check whether the verified interval can reach the stronger witness.
4. Continue the [minimum-depth investigation](minimum/README.md) for
   $189J>4d$. Cover every surviving history before claiming a minimum.

## Cycle 4 · Results

Base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8`. The
[directed search](next/README.md) refutes the candidate with both
signs. [Lean](formal4/README.md) proves the conditional criterion.
The [comparison](comparison/README.md) explains the 19 equalities
and the loss of information from choosing one path per vertex.

### Original questions

Can the next term after the second collision disappear? At $k=6D$
the new family leaves a term at $26D$. Test $567J>13d$ as a search
target. No upper bound is inferred from its absence in the current
samples.

1. At the second collision compare the next two coefficient conditions
   for $k=6$ with their scaled versions. Derive a candidate mechanism
   for canceling the surviving term before extending the scan.
2. Separate the doubling construction from other ways to reach the
   same ties. Compare the 19 equal outcomes in the [directed test](prefix/follow.txt)
   with the lower outcomes. Retain both signs and earlier discrepancies.
3. To establish a minimum for $189J>4d$, first exclude all smaller
   feasible pairs at arbitrary lengths. The [six prefix traversals](prefix/README.md)
   cover one entrance only. Extend the safety range or explicitly
   handle every exceptional path before applying safe-word reductions.

## Cycle 3 · Results

Base `5ef98c0548981333c578c7229970f935e49e6fc0`. The [second collision](collision/README.md)
refutes the candidate when $3\mid k$ and the [conditional Lean proof](formal3/README.md)
isolates its coefficient test. [The controls](prefix/README.md)
require the eighth relative degree even after fixing the first
cancellation coefficient. The [previous minimum](depth/README.md)
is settled by a research proof with finite calculations.

### Original questions

**Can $189J>4d$ occur at $8/7$?** This is a search target arising
from the doubling family. The finite maximum alone gives no upper
bound. Freeze a prediction before increasing the search range.

1. At $s=3k$, condition on the [collision](formal2/README.md).
   Determine which next coefficient makes $J=4k$ and what could
   cancel it. Separate the cases $3\mid k$ and $3\nmid k$.
2. Compare the length-twelve controls at $(378,432)$ with $J=6$
   and $J=8$. Track the entering tie, then test entrances outside
   the doubling construction. Keep signs and precision explicit.
3. A shortest word need not have the smallest depth. To establish a
   depth minimum, cover every smaller feasible pair at arbitrary
   lengths, including any multiplier not excluded by a proved rule.

### Which measurements predict the next contact?

Choose a transition still unresolved in cycle 2. Compare arcs having
the same slope, signs and normalized contact. Test whether the first
nonzero coefficient of $Y-\lambda$ separates different outcomes, then
increase precision only as required. Record a separating example or
prove a sufficient window with explicit hypotheses. Compare the method
with [Chapter 15](../chapter15/README.md), where contact concerns two
words rather than one arc and a prescribed curve.

For an unboundedness claim require a family on one fixed ray and sign
with a proved divergent lower bound on $J/d$. For boundedness require
a uniform estimate independent of length and scale. Mark any dependence
on earlier unreviewed arguments explicitly.
