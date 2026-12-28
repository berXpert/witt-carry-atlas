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

## D2 · Results and integration

Integrated base `e6419552126ddee2522d81a361bdd2993674d310`
includes K1. Vela synthesis on `codex/vela-18-dual2`.
[Graph forecast](graph2/prediction.md) `054a201` and
[boundary forecast](boundary2/prediction.md) `d16bc0e` preceded
their checks. Both sets of predictions held.

1. [Graph extension](graph2/README.md) · `deb9ce1`.
   The residual probe η lifts to (Cη,η) with both precisions respected.
   On a tail beginning at d only d and the first index at least d
   prime to three can give tangent-fixed readings, if retained.
   The offset twist reverses the sign test. Increasing the upper cut
   preserves old readings. Relaxing the earlier silence by a noncube
   slot obstructs every nonzero invariant extension. The two K1
   controls first survive at tower levels 6 and 4. Vela independently
   reviewed the argument and the check covers 836 tails.
2. [Nonlinear boundary](boundary2/README.md) · Astra Researcher
   `63e099a`. Removing the C18.97 cube in either control first changes a noncube
   slot of A at 2674 after 21 and 4132 after 212. The earlier reading
   at 3889 survives. These are differences against a formal omission.
   Each linear map of cube perturbations has rank 81 at the stated
   cuts. No second arithmetic history with that omission is assumed.
3. [Finite basis and adjoints](formal2/README.md) · Astra Lean
   `7c415ad`. Standalone Lean verifies the finite ternary
   representation, Cartier, graph, truncation and scaled shift
   identities. The Laurent model, parameter action, extension
   theorem and nonlinear propagation remain research arguments.
   The eight axiom checks and both Python replays can be run from
   the linked notes. K2 and shared synthesis retain separate ownership.

### Why observing both outputs still gives rank 81

Use the [boundary notation](boundary2/README.md) with X the response
after 21 and T after 212. For a cube perturbation starting at 1458,
write Δ for corrected minus omitted. Below 4374 one has
$\Delta T=-X\Delta X$ since the second response is unchanged and
$\operatorname{ord}\Delta X\ge2430$. In particular the omitted
square of the difference starts at 4860. The pair formula gives
$X=p^3\bmod t^{1944}$ since $p^4$ and $Y^2$ start at 1944.
Thus
$$
 [\Delta T]_{4374}=-p^3[\Delta X]_{2916}.
$$
The two precision errors start at $1944+2430=1458+2916=4374$.
This multiplication descends on classes because the factor is a
cube. It is injective by its leading shift 1458 and the invertible
cube unit remaining after stripping that shift. Dually the joint
probe $(\alpha,\beta)$ reads ΔX through $\alpha-p^3\beta$
using polar multiplication modulo regular forms. Hence the second
output adds no linear information at these cuts. This is a statement
for fixed p and the specified perturbations, not a transport law
on arbitrary K1 classes. The boundary replay checks this factorization
on every cube column for both controls.

## D3 candidates

* At 4374 the formal change of $Y^3+Y^4$ has competing terms
  $D^3+Y^3D$. Their leading coefficients cancel since $Y_{972}=2$
  and $D_{1458}^3=D_{1458}$. This degree lies outside the word
  comparison. Prove a wider window before testing whether joint rank
  changes. Separate a cube-only change from its first noncube effect.
* On the genuine K1 word locus, compare the linear obstruction to
  equivariant extension with the nonlinear recovery question in
  [the contact roadmap](../contact-class/ROADMAP.md). Coordinate
  with the current contact cycle before starting a census.
* Connect the standalone Lean pairing to the existing polynomial
  quotient, then formalize the filtered extension criterion. Keep
  this as a separate milestone.

Keep the track in Chapter 18 while these questions depend on its
response windows. No determinant, self-duality or realization claim
has been established.
