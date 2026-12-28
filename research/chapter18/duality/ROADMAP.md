# Chapter 18 · Duality investigation

Independent track D1, proposed at cycle 34 from
`10d3a1ec2ba208e1b738b36e845e1be25e8efe46`. Keep this track in
Chapter 18 while the objects and tests are the chapter's measurements.
Consider Chapter 19 once a representation theorem for dual measurements
and a carry comparison give the subject an independent question.

## Starting handoff for a new thread

Start D1 from freshly fetched and integrated main. Record its SHA.
Use `codex/vela-18-dual1` in `../witt-vela-18-dual1` if available.
Own only `research/chapter18/duality/`, including this roadmap.
Follow the root working agreements. Coordinate integration through
the owning thread. Leave the chapter indexes and papers to synthesis.

**Question.** Which functionals on the [Paper I](../synthetic/README.md)
quotient admit a description independent of coordinates, and which
ones read arithmetic data after a carry?

1. Work over the ternary field with exclusive precision N. Write
   the evaluation pairing of the cube quotient with the annihilator
   of cubes. Test the proposed model of polar differentials
   $\sum_{0\le i<N,\,3\nmid i}b_i t^{-i-1}dt$ modulo regular
   differentials via the residue of the product with a jet. Check
   well-definedness, perfectness and independence under simultaneous
   changes of parameter. Specify when the inverse substitution enters
   the adjoint. Include both signs and wild tangent substitutions.
2. Compute the transpose of cubing on the ambient jets before
   passing to the quotient. Compare with the Cartier operation.
   Check inclusion of duals against forgetting precision. Dualize
   [the transport residual](../synthetic2/README.md#2-the-difference-between-transports)
   on its own truncated space for each sign. Identify the annihilators
   of kernel and image. Keep the offset action distinct from the
   ordinary jet action.
3. Test the transpose of the actual Paper I carry map, including
   the two boundary corrections, against a composition of two
   successive maps in a justified window. Try a digit witness at
   its first visible degree. Identify where a coefficient functional
   needs the earlier vanishing hypotheses to be intrinsic.

Freeze predictions before any new census. Include a proof or smallest
counterexample for each claimed diagram and a reproducible finite check
at precisions adjacent to multiples of three. Report what is formal,
what uses the word equations and what remains open. An evaluation
pairing alone gives neither a self-duality nor a determinant formula.

## D1 prediction freeze

Fetched base `9cc77538f6a2e855bfb3b366eb38bd46e268eb25`,
`codex/vela-18-dual1`. Before new enumerations, predict the following.

* At N = 1 through 10, simultaneous differential pullback preserves
  residues for both signs, while the transpose uses inverse pullback.
  The cube annihilator is the polar Cartier kernel. Only the first
  surviving slot on a tail is tangent invariant up to scalar.
* On q = 1 through 27 expect residual transpose nullities 1 and 0
  for signs + and −, with the offset sign twist on both duals.
* For nonzero multiplier expect exact simultaneous commutation on
  visibility at least N−M and failure below it for t+t².
* At M = 81 test N = 404,405,406,455,456,457,458. Predict reverse
  composition with shifts 810 then 2430 forward. For 111212211
  followed by 22 then 11 predict first slots (404,2), (1214,1),
  (3644,1). Switching 22 to 21 should kill the leading image.
  For 211112122 and 0211112122 followed by 11 then 21 expect
  both [C18.97](../../CONJECTURES.md) corrections +1 at B degree
  1458, no change in A through 973 or B at 1459, and no contribution
  to either leading transpose. Test the corrections separately on
  ambient jets, since even restarted leading precision excludes them.

## D1 completed

[Results and replay](README.md) · Prediction commit `6f93dc0`.
The predictions held. The sharp full-input dual commutation bound is
support below 11M. A fixed scalar on the whole quotient must vanish.
Astra Lean checked the existing forward theorem scope and C18.97,
Astra Researcher identified the sign witness and precision separation,
and Vela independently reviewed parameter invariance and sharpness.
These were read-only reviews. K1's graph comparison uses the annihilator
in §1. No shared index, paper or Lean source changed.

## D2 candidates

1. Compare the filtered graph annihilator with K1's retained residual,
   including the offset sign on the constant endpoints. Determine which
   restricted readings extend equivariantly through a precision step.
2. Track the two degree-1458 corrections through the first nonlinear
   window in which they could affect a noncube reading. Prove a valid
   window before interpreting any further word examples.
3. Offer the finite polar basis and transpose identities to Astra Lean
   as a separate milestone. The dual proofs here remain on paper.

Revisit Chapter 19 with synthesis once a question independent of
Chapter 18's measurements is selected. Keep this result here for now.
