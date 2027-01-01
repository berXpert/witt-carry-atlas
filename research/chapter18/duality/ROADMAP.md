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

## D3 · Results and handoff

D3 started on `25564c69e6aa8b944d64029ba515f2f858da51b7`.
The independent assignments used this D2 base. Vela incorporated
integrated K2 at `3e2ae8d` before the sample comparison.
[Two controls](orbit3/prediction.md) `753fbd0`,
[joint sample](orbit3/joint-prediction.md) `7b2f52b` and
[wider window](boundary3/prediction.md) `58cd145` record the
predictions. The reports include commands, exact cuts and output.

1. **Joint orbit recovery fails under both allowed signs taken
   together.** [Orbit comparison](orbit3/README.md) `25f7c64` on
   `codex/vela-18-dual3`. Contrary to the forecast, 1221121 and
   1221122 have depths 396 and 378 but the same joint orbit of
   projected E below 162 and H below 432, with x and s retained.
   Reversing the parameter sign is essential. Their residuals
   $[H]+t^{270}[E]$ are opposite at 431. No unequal-depth pair
   survives the joint tangent tests among K2's 2,280 ties.
   The original five-unit K2 collision survives even modulo ninth
   powers. The third quotient separates it. With both first
   projections instead, the sharp cuts for that pair are 51 and 141.
   Vela reviewed the tower and joint readings independently.
   The contact track was notified of the sign-reversing example.
2. **Wider boundary.** [Astra Researcher](boundary3/README.md)
   `ab2011a` on `codex/astra-18-dual3`. The additional auxiliary
   terms justify T below 4698 for both controls. Joint rank on the
   162 D2 cube directions rises to 82 at exclusive cut 4376 and
   reaches 162 at 4616. With synchronized cuts X alone attains
   this rank. The old multiplier first fails modulo cubes at 4618.
   The degree-1458 omission causes no V change below 4698, while
   omitting degree 1461 changes a cube at 4377. The wider window
   is a paper argument with finite checks, and omissions are formal.
3. **Lean milestone.** [Astra Lean](formal3/README.md) `b6a2a67`
   on `codex/lean-18-dual3`. D2's representation now descends to
   the actual Cohom20 polynomial quotient. The normalized extension
   criterion is proved on retained generators for the first quotient.
   The full dependency build and 16 D2/D3 axiom checks passed. No
   Lean claim covers the orbit census or the wider response formulas.

## D4 candidates

* Coordinate with [the contact track](../contact-class/ROADMAP.md)
  before expanding the sample. Ask whether joint tangent equivalence
  forces equal depth on genuine histories. Try successive residuals
  only while the shift error bound holds. Record the first loss of
  that bound and test a stabilizer calculation there. Keep the
  orientation and fixed-coordinate questions distinct.
* After the degree-4618 failure, classify cube multipliers that could
  replace the old one on the correction image. Compare with the
  already proved triangular recovery. A later noncube change in V
  requires a new justified word window.
* In Lean, package the tail and its substitution action, then compare
  higher Frobenius quotients with the graph dual. A separate finite
  certificate for each orbit witness would isolate its dependence
  on the response equations.

Keep these questions in Chapter 18 pending synthesis. The collision
rules out a decoder for the specified observations. It gives no
obstruction to retaining extra measurements.

## D4 · Results and handoff

Start `b14612eed364c772da6818fade787834ab8d18c2`. The four
assignments have disjoint directories below this roadmap. Vela and
K3 agreed that the [contact track](../contact-class/k3/README.md)
owns the census through eleven units. K3 supplied two controls and
was integrated at `564e596`. D4 independently regenerated their
jets. All references below include reproduction instructions.

1. **Joint tangent orbits.** [Vela](orbit4/README.md) `5990cbc` on
   `codex/vela-18-dual4`, [forecast](orbit4/prediction.md)
   `92187c1`. After normalizing projected E, successive coefficient
   readings give an exact stabilizer algorithm for projected H.
   In the K3 controls 12111222122 and 12121212212 the individual
   shift bound ends at relative cut 431. The two shift errors
   cancel at 431. With E fixed, the first moving slots are 440
   and 437 respectively, with 6 and 15 moving slots below 486.
   A formal two-term control moves already at 431. K3's 9,000
   sampled ties admit tangent recovery. The general implication
   for all genuine histories is open. Fixed word coordinates and
   orientation reversal remain separate questions.
2. **Cube multipliers.** [Astra Researcher](boundary4/README.md)
   `b523908` on `codex/astra-18-dual4`, [forecast and window
   proof](boundary4/prediction.md) `8368633`. For synchronized
   cuts K=N−1458 on the same 162 directions, a shared multiplier
   exists through exclusive N=4867. Individual multipliers exist
   through 4868. The forecast obstruction at degree 4862 cancels.
   At 4868 both controls fail in the second residue class, so
   no multiplier works at N=4869. Triangular recovery continues
   through N=5022. Changes in V remain cubes in this wider window.
   This is a research argument with finite evidence for corrected
   words and formal omissions.
3. **Lean theory.** [Astra Lean](formal4/README.md) `ca174c9` on
   `codex/lean-18-dual4`. Polynomial substitution acts on the
   bundled tail in Cohom20. The normalized extension criterion
   holds also for readings defined on that tail alone. Iterated
   Cartier describes the higher graph annihilator on finite jets.
   The higher quotient action is still open in Lean. The replay
   includes 27 axiom audits across D2–D4.
4. **Finite certificates.** [Vela review](witness4/README.md)
   `ae084c1` on `codex/vela-18-dual4-witness`. Six axiom-free
   Lean checks cover the D3 five- and seven-unit witness arithmetic.
   Eight literal raw jets are checked separately against integer
   ghosts. Neither their derivation from the word equations nor the
   general packing argument is formalized by these certificates.

## D5 candidates

* Coordinate with the current contact cycle before extending the
  census. On thirteen-unit ties with a silent negative graph,
  test whether two different depths have the same canonical
  projected pair. Use exact stabilizers when shift bounds shorten
  the observation. Keep fixed-coordinate controls and record the
  earliest separating invariant or an explicit common parameter.
* Study the linear map on the two noncube residue classes after a
  scalar cube multiplier fails. Determine whether a two-by-two
  matrix over the cube series gives a filtered replacement and how
  its transpose changes under substitution. A later noncube effect
  in V requires new response bounds.
* For Lean, compare the bundled tail with the higher graph quotient
  action and prove the packing interpretation of the literal
  certificates. Separate arithmetic jet verification from the
  substitution calculation.

Keep D4 local to Chapter 18. A procedure for finite orbit comparison
does not establish a uniform decoder or an unrestricted word theorem.

## D5 results

Started from `b760d5453bd9503b6c3511f47042190de7446653`. Integrated
[K4](../contact-class/k4/README.md) at `b11b358` before completing
the silent sample. The four reports give reproduction commands and
the scope of their checks. Cuts below are exclusive.

1. **Joint orbits.** [Vela](orbit5/README.md) `6a6eb0a` on
   `codex/vela-18-dual5`, forecast `2809a38`. All four silent
   thirteen-unit strings have depth 10962 for every initial zero
   count by the finite row reduction. The predicted unequal depths
   do not occur. Their leading trits differ. For zero counts 0–4,
   hold x and s fixed and compare E and H modulo cubes under a
   common parameter, allowing either sign. At cuts 4M+L and 14M+L,
   the least L recovering the leading trit is 1413 (20 histories).
   At fifteen and seventeen units the least L recovering **depth**
   is 3933 and 12807 respectively (280 and 1340 histories).
   Exact stabilizer tests and pairs agreeing one step earlier
   certify these finite thresholds. Arbitrary zero counts at
   thirteen units concern the word rows, not the orbit thresholds.
2. **Matrix transport.** [Astra Researcher](matrix5/README.md)
   `3f9c3b4` on `codex/astra-18-dual5`, forecast `329cb41`.
   The two D4 controls determine one filtered matrix over cube
   series on synchronized tails for 4374 ≤ N ≤ 5022. Its first
   nonscalar row enters at N = 4868. Fixed entries work through
   4868 for tangent changes and 4861 for both signs. Beyond those
   bounds transport the matrix and dual together. The 649 cuts
   and 324 shifted columns concern the specified formal omissions.
3. **Higher graph.** [Astra Lean](formal5/README.md) `97d0ef4`
   on `codex/lean-18-dual5` proves the quotient action, equivariant
   tail projections and unique polar representation. Replay covers
   19 new and 27 inherited axiom audits.
4. **Polynomial interpretation.** [Lean certificates](packing5/README.md)
   `ba3dc75` on `codex/lean-18-dual5-pack` give the polynomial
   meaning of all thirteen D4 packed readings in their absolute
   windows. Replay includes 14 new audits and six D4 checks.
   Derivation of the literal lists from word arithmetic remains open.

## D6 candidates

* Coordinate with K5 on its positive readings before enlarging the
  census. Can a finite reduction of the zero run preserve the full
  joint orbit test at thirteen units? Test the sharp trit threshold
  first. For varying depth seek a proof or an unequal-depth pair
  with one common parameter, retaining the fixed-coordinate control.
* Test the D5 matrix on a third independent control within proved
  response windows. Derive new bounds before probing a noncube
  contribution in V.
* In Lean, connect the literal jets to the word equations or prove
  the stabilizer extension step used by the orbit comparison.

Keep D5 in Chapter 18. The finite thresholds give no uniform decoder.

## D6 results

Started from `7cdce93296cfdcdda6d155769062822e25d3fe10` with
[K5](../contact-class/k5/README.md) integrated. K5 reads at nine
units before continuation. D6 observes the joint pair at the stop.
Both sharp cuts below hold for every initial zero count on the
specified silent ties, in a common parameter of either sign.
The decoder needs no separate x,s labels once given E,H modulo cubes.

1. **Thirteen units.** [Vela](orbit6/README.md) `b652c25` on
   `codex/vela-18-dual6`, forecast `dd95db3`. At relative exclusive
   cut 1413 one residue gives the leading trit. The complete state
   through degree 1943 stabilizes at 967 zeros, giving 3,872 cases.
   At full cut 1458 each suffix has twelve zero classes. Counts
   6,9,12 merge with their predecessors and all counts from 14
   agree. There are 48 orbits with labels and 30 without.
2. **Fifteen units.** [Vela review](review6/README.md) `fcbbcae`
   on `codex/vela-18-dual6-review`, forecast `a532472`. A shorter
   reduction through degree 692 covers 19,152 cases. The projected
   E head determines depth except at offset 2690. There test the
   normalized residual at 3824 and 3932. This proves the sharp
   relative cut 3933 with the D5 lower pair. The [integer ghost
   control](orbit6/README.md#independent-fifteen-unit-control)
   independently checks 168 stops using D5 normalization.
3. **Linear recovery.** [Astra Researcher](matrix6/README.md)
   `82e8417` on `codex/astra-18-dual6`, forecast `61913d5`.
   The third word breaks the D5 matrix at degree 4868. Among six
   histories, every triple admits a filtered ternary linear map
   through exclusive N = 5022. Full zero-input relations obstruct
   every quadruple at degree 4868 or 4871. These relations combine
   formal omissions across histories. They do not exhibit an
   arithmetic word collision.
4. **Stabilizer step.** [Astra Lean](formal6/README.md) `36ebb4a`
   on `codex/lean-18-dual6`. Ten audits cover the triangular action
   test, pivot correction, unique kernel coordinates and one-slot
   extension under the stated filtered group and action hypotheses.
   The orbit censuses remain research proofs with finite checks.

## D7 candidates

* Coordinate with the current contact cycle. At seventeen units
  try to extend the D5 depth cut 12807 to arbitrary initial zeros.
  Derive the required response windows before truncating. Check
  whether the leading ratio again removes both labels.
* Determine which thirteen-unit zero classes survive a common
  continuation. Distinguish stop measurements from predictive
  memory, including the extra mergers under sign reversal.
* For the six matrix controls, seek a structural explanation for
  the exceptional quadruple 1245 and a smaller witness among
  arithmetic differences. Keep the formal and word domains separate.
* In Lean construct the initial substitution stabilizer with its
  filtered coordinates and count, or connect the concrete projected
  matrices to the D6 one-slot theorem.

Keep D6 in Chapter 18. No uniform statement across lengths follows.

## D7 results

Started from `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` with
[K6](../contact-class/k6/README.md) integrated. Coordinate future
work with the contact track. K6 reads before the continuation,
while the orbit tests read the pair at a stop. The research
arguments below use finite checks at specified precisions.

1. **Seventeen units.** [Vela](orbit7/README.md) `12d5603` on
   `codex/vela-18-dual7`, forecast `44b66e9`. For every initial
   zero count on silent ties, joint E,H modulo cubes recover depth
   at the sharp relative exclusive cut 12807, allowing either sign
   without separate x,s labels. The complete state through degree
   1943 reduces this to 259,424 representatives. Six E heads give
   depth directly. Four require canonical residual slots. A shared
   error cancels in the aligned difference, with a substitution
   correction at 729. All 268 unprefixed stops agree with D5 full
   calculations, including 212 difficult normalized vectors.
2. **Continuations.** [Vela review](review7/README.md) `063daaa`
   on `codex/vela-18-dual7-review`, forecast `af9de58`. The D6
   parent orbit loses information needed after one pair. Five and
   six zeros before `1211111121222` agree at the parent. Appending
   `12` first separates them at relative degree 3889. For the four
   D6 suffixes and arbitrary initial zeros, the next full orbit or
   nontie requires 1,024 predictive states. Strict future contact
   on the K6 domain requires two. The common continuation `1122`
   distinguishes the opposite signs joined by D6 reversal.
3. **Matrix comparison.** [Astra Researcher](matrix7/README.md)
   `cb3f8da` on `codex/astra-18-dual7`, forecasts `62831f3` and
   `56e15a7`. Equal leading coordinates in 1245 explain the extra
   input step in the formal omission test. At degree 4871 the
   obstruction is $2c_2+c_4$. On actual differences in fixed word
   coordinates, every pair rejects a scalar, every triple admits
   a filtered cube-series matrix and every quadruple rejects one
   through exclusive cut 5022. All six admit a filtered ternary
   linear map. The formal relations give no word collision.
4. **Lean.** [Astra Lean](formal7/README.md) `232c808` on
   `codex/lean-18-dual7`. Projected polynomial substitution now
   instantiates the D6 triangular step under the stated group and
   prefix hypotheses. Replay passes 13 new and ten inherited axiom
   audits. The numerical classifications remain outside Lean.

## D8 candidates

* Compare the two-state strict future and the 1,024-state orbit
  prediction on the D6 parents. Which next measurements are
  determined by the parent through the first split, and what
  additional parent readings suffice at full child precision?
* Seek a structural explanation of the seventeen-unit aligned
  difference cancellation. Test necessity of the retained slots
  for each head separately. Coordinate with the contact track
  before changing the stopping domain. K6 excludes nineteen units.
* Characterize when the actual word matrix extends to one more
  control, and test whether changing parameter preserves the first
  obstruction. Keep affine contrasts separate from formal omissions.
* In Lean construct and count the initial filtered substitution
  stabilizer or certify the aligned shift correction in D7.

Keep D7 in Chapter 18. The stop results concern initial zeros and
fixed unit lengths. They do not cover interior zeros or supply a
uniform decoder.

## D8 results

Started from `b3fe23e78c8f54234afe098c09cd9bc56cbff045` with
[K7](../contact-class/k7/README.md#comparison-with-d7) integrated.
K7 confirms the two strict future contact states through nineteen
units on the four D6 parents. D8 studies the next projected orbit
on that parent domain and the existing D7 seventeen-unit stops.
K8's ancestor work remains separate. Cuts below are exclusive.

1. **Extra parent readings.** [Vela](orbit8/README.md) `3ff738e`
   on `codex/vela-18-dual8`, forecast `2f54ad1`. Given the labeled
   parent orbit, five extra trits suffice and are necessary for
   the full next orbit or nontie. The largest fiber has 242
   answers. Without labels the numbers are six and 484. The
   forecast of six with labels missed two mergers. Five linear
   forms chosen by suffix attain the labeled bound. Six adaptive
   individual E coefficients are optimal in both models. These
   readings need word coordinates through relative degree 1304.
   At 256 and 257 zeros even the unprojected parent A,B jets are
   jointly equivalent at the stated cuts, yet the children split.
   See the [memory costs by child precision](orbit8/README.md#when-more-memory-becomes-necessary).
2. **Seventeen-unit readings.** [Slot tests](orbit8/README.md#seventeen-units--sharp-cuts-and-fixed-slots-by-head)
   in the same commit. Given head 7046, 7054, 8036 or 8074, the
   respective sharp relative cuts are 12807, 12792, 11709 and
   12149. Minimum fixed selections from the D7 signatures cost
   3, 1, 2 and 3 readings. The short replay realizes all 60
   signatures counted by D7. These are costs after normalization.
3. **Alignment.** [Vela review](review8/README.md) `972f202`
   on `codex/vela-18-dual8-review`, forecast `bb2fc57`. The same
   leading column controls the high-tail error and the initial
   486-slot agreement. Two successive transfers explain the
   972-slot gap in the other branch. Both bounds are sharp at
   each applicable head. Seven integer-ghost controls check the
   gaps and the first possible defect, assuming D7's head domain.
4. **Word matrices.** [Astra Researcher](matrix8/README.md)
   `ef5cbd5` on `codex/astra-18-dual8`, forecast `36cefd2`.
   A minimum-order determinant gives the sharp extension test.
   A previous fit through 5022 fails earlier than a fresh fit
   in 26 of 60 extensions, by up to nine degrees. Both obstruction
   degrees survive every common parameter change. The arithmetic
   differences and D6 formal omissions remain separate.
5. **Lean.** [Astra Lean](formal8/README.md) `8c5c958` on
   `codex/lean-18-dual8` proves the restoration formula for both
   shifts through width 1458, including the correction at 729.
   Eleven audits passed. The normalizing jet is a hypothesis.
   Numerical censuses and word-window derivations remain research
   arguments with finite checks.

## D9 candidates

* Can one fixed set of five linear forms work across all labeled
  parents? Distinguish linear maps chosen after seeing the orbit
  from a single map, and compare with fixed individual coefficients.
  Investigate the least additional precision that restores prediction
  from a common-parameter invariant of A,B beyond the D8 obstruction.
* At the four difficult heads test linear combinations of canonical
  slots against the D8 coordinate minima. Specify the orientation
  convention. Seek an arithmetic explanation of the two exceptional
  7054 histories before increasing word length.
* Study extension to several new histories at once and whether a
  single choice of basis controls their simultaneous precision.
* In Lean construct the normalizing jet used by D8 or prove the
  initial filtered stabilizer count for D6–D7.

Coordinate with the contact track before changing the domain.
Keep the duality investigation local to Chapter 18.

## D9 results

Started from `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` with
[K8](../contact-class/k8/README.md) integrated. Coordinated with
K9 on the distinction between contact and the next projected
orbit. K8 distinguishes all four D6 suffixes at the extended
contact domain without splitting zero counts. D9 retains D8's
child-orbit problem. Cuts are exclusive.

1. **Fixed parent measurements.** [Vela](orbit9/README.md)
   `26a9756` on `codex/vela-18-dual9`, forecast `4d14e8d`.
   On the E prefix below relative cut 1305 a single six-form
   map works even without labels. It is optimal without labels.
   With labels the cost is five or six. D8's five forms depend
   on the suffix. Fixed individual coefficients cost nine in
   both models. All 4,429 minimum labeled supports need at least
   eight linear readings, and one attains eight. The 17 minimum
   supports without labels all need nine. A fixed five-form map
   with labels would therefore require at least ten positions.
2. **Parent precision.** In the [same investigation](orbit9/README.md#how-much-more-of-the-raw-parent-is-needed),
   given the labeled D6 orbit, keep the A length 1458. The least
   B length recovering prediction from the joint orbit is 1942
   for raw jets or 1943 modulo cubes. The 256/257-zero obstruction
   clears one step earlier with raw jets because degree 1941
   relative to B is divisible by three.
3. **Seventeen units.** [Vela review](review9/README.md)
   `fc30604` on `codex/vela-18-dual9-review`, forecast `3e3afcf`.
   At heads 7046, 7054, 8036 and 8074 the optimal linear counts
   on D8 canonical signatures are 2, 1, 1 and 1. A five-unit
   coefficient explains why exactly two unprefixed histories at
   7054 reach offset 243. The short replay uses D7's total counts.
4. **Simultaneous extension.** [Astra Researcher](matrix9/README.md)
   `c55b8be` on `codex/astra-18-dual9`, forecast `e6d3613`,
   theorem `8fb1b31`. A weighted determinant selects one triangle
   for both residue rows with unequal cuts. The six actual histories
   have 20 maximal cut vectors. Every five- or six-word set has
   common cut 4139. The replay compares 117,649 endpoint vectors
   and solves 41 direct systems.
5. **Lean.** [Astra Lean](formal9/README.md) `f7c3916` on
   `codex/lean-18-dual9`. The normalizing jet for a chosen
   representative exists, is unique modulo the cut and respects
   truncation. The D8 restoration theorem now uses this construction.
   All 22 combined audits passed. The word and orbit censuses
   remain research results with finite checks.

## D10 candidates

* Decide the labeled five-form question on the D8 E prefix beyond
  nine positions. For each suffix at least one of 251/252 or
  254/255 must collide. Use these required kernel directions
  before searching for a common linear map. Seek smaller support
  for the six-form certificate without labels.
* Vary both raw response cuts in D9. Determine which tradeoffs
  preserve prediction, and whether the two exceptional final
  comparisons suffice without a supplied D6 orbit.
* Test simultaneous extension when the normalized row lengths
  differ by more than one. Identify the exact hypotheses needed
  for a shared triangle.
* In Lean link the constructed jet to the coefficient residue
  recursion or construct and count the initial stabilizer.

Coordinate with the contact track before extending the stop
domain. Keep this work in Chapter 18.

## D10 results

Base `e18d176a9795d5b173f2e6bf485c0738c338355a`. Coordinated with
K10 on its contact and continuation questions. The prediction target
here stays the full fifteen-unit child orbit or nontie from the four
D6 thirteen-unit suffixes with arbitrary initial zero counts. K10's
strict contact tests use a different target. No stop domain changes.

1. **Fixed measurements.** [Vela](orbit10/README.md) `f633814`,
   forecast `ac32fd2`, on `codex/vela-18-dual10`. Six common forms
   on E below relative 1305 in the original parameter now use 122
   positions, down from 249, without sign labels. With labels five
   forms would require at least 12 positions. Forced mergers leave
   4,381 support cases through eleven. Completing the outputs to
   all 243 codes excludes all 70,096 merger assignments by a Gram
   rank test. Unrestricted existence remains open.
2. **Independent cuts.** [Vela review](review10/README.md)
   `6da99ea`, forecast `32c7550`, on `codex/vela-18-dual10-review`.
   In one common parameter of either orientation, the two responses
   alone suffice. Sharp exclusive stripped lengths are (1456, 1942)
   raw and (1457, 1943) if either is projected modulo cubes.
   Extra precision on one axis cannot compensate for a shorter
   measurement on the other. Projecting both at the minimum gives
   exactly the 1,024 predictive classes.
3. **Unequal row lengths.** [Astra Researcher](matrix10/README.md)
   `900e10f`, forecast `1b7e1e0`, on `codex/astra-18-dual10`.
   For the six histories with full inputs, 20 of 400 maximal
   independent requests admit one common triangle. Signed gap
   spread at most one suffices for feasible requests. Spread two
   can fail. Matching input truncations preserve the full-input
   tests for gaps from −78 through 82.
4. **Initial stabilizer.** [Astra Lean](formal10/README.md)
   `3dd1f7d` on `codex/lean-18-dual10`. The free slots S of the
   powered unit parameterize exactly the stabilizing jets, giving
   cardinality 3^|S|. A single free trit at d first changes the
   parameter at d+1. The numerical classifications above remain
   research arguments and finite checks.

## D11 candidates

* For the labeled five-form problem, impose the four completed
  Gram conditions together. Test higher moments or construct a
  common five-dimensional space. The support bound alone does
  not decide existence.
* On the minimal projected response orbit, seek fixed readings
  of normalized coordinates separating the 1,024 classes. Specify
  how orientation is chosen and how much precision it consumes.
* Characterize simultaneous fits beyond the matched-input gap
  interval with the off-diagonal divisibility conditions imposed
  directly. Compare to the six-history direct systems.
* In Lean supply the truncated jet composition law and connect
  the counted generators to D6 normal forms.

Coordinate any change of stop domain with the contact track.

## D11 results

Base `2df05d3f62a8d3ff262150fc21216918a0a78989`. Coordinated
with K11 on the distinction between its ratio-retaining contact
states through 23 units and our full orbit prediction from 13 to
15 units. The duality stop domain is unchanged.

1. **Simultaneous moments.** [Vela](orbit11/README.md) `035007f`,
   forecast `36a3813`, on `codex/vela-18-dual11`. Five common
   linear readings of E with labels require at least **14 positions**
   below relative cut 1305. At thirteen one support passes all
   four individual Gram rank bounds. Adding the first two matrices
   gives rank 18 against a bound of 16. On the unrestricted prefix
   independent columns can satisfy all completed moments through
   degree four while failing prediction. Through degree eight,
   163 distinct completed outputs per suffix suffice together with
   the moment and merger equations on the large classes.
2. **Normalized readings.** [Vela review](review11/README.md)
   `ca0e50f`, forecast `0eee8aa`, on `codex/vela-18-dual11-review`.
   At D10's projected cuts, ten coordinates of normalized B are
   necessary and sufficient. The chosen ten separate all 2,048
   signed representatives before identifying orientations.
   Eight linear outputs distinguish the 1,024 classes after using
   slot 135 internally to orient. This counts outputs after
   normalization. Seven remain open.
3. **Matched lengths.** [Astra Researcher](matrix11/README.md)
   `f9673e6`, forecast `2feae5b`, on `codex/astra-18-dual11`.
   For each row test 20 triangle fits subject to divisibility
   and 15 pair fits omitting the other input. This covers all
   matched lengths through 378. There are 1,068 maximal requests,
   yet shortening a length can destroy feasibility. The replay
   includes 186 direct row checks.
4. **Truncated group.** [Astra Lean](formal11/README.md)
   `4ded390` on `codex/lean-18-dual11`. The initial stabilizer
   has a verified group law and unique ordered generator forms
   at the parameter cut. All 64 audits passed. Higher matrix
   windows and numerical classifications remain separate.

## D12 candidates

* For the labeled five-form problem, combine the moment conditions
  with actual separation on nested final row sets. Determine how
  far one can extend a partial solution on the unrestricted prefix.
* Decide seven linear outputs on the oriented projected orbit or
  reduce support for eight. Distinguish orientation access from
  the number of output trits.
* Describe which one-slot reductions lose matched feasibility and
  when an additional reduction restores it. Compare independent
  input and output cuts.
* In Lean extend the parameter action to the absolute matrix
  windows and identify the kernel introduced by truncation.

Coordinate any change of stop domain with the contact track.

## D12 results

Base `f8682965edac8ab642cac62745936e7a855e812f`. Coordinated with
K12 on its 25-unit contact question. The duality prediction domain
remains the four D6 thirteen-unit suffixes with arbitrary initial
zeros and the full fifteen-unit child orbit or nontie.

1. **Nested separation.** [Vela](orbit12/README.md) `214fb23`,
   forecast `f07d364`, on `codex/vela-18-dual12`. Five common
   E readings at relative cut 1305 with labeled parents separate
   z ≥ 37 and satisfy all four completed Gram conditions. These
   particular final outputs cannot extend to 36. All four fail
   cubic tests. Over the full domain 82 of 946 keys need one
   additional bit, supplied by testing a sixth linear form for
   zero. Five alone on the full domain remains open.
2. **Optimal output count.** [Vela review](review12/README.md)
   `394015a`, forecast `3bf1dcf`, on `codex/vela-18-dual12-review`.
   Seven fixed linear outputs on oriented normalized B separate
   the 1,024 projected classes, attaining the counting bound.
   Seven use 70 positions and eight use 26, each plus slot 135
   for orientation. Neither support bound is known sharp.
3. **Feasibility transitions.** [Astra Researcher](matrix12/README.md)
   `4c02aaa`, forecast `3a5f28e`, theorem `486ce09`, on
   `codex/astra-18-dual12`. Of 12,816 one-slot reductions from
   D11 maxima, 2,280 lose feasibility. Each has exactly one
   one-slot repair, shortening the opposite row at the same
   history. Interior requests can admit another repair. The
   independent-cut test agrees with 13,884 matched checks and
   161 direct row systems.
4. **Absolute windows.** [Astra Lean](formal12/README.md)
   `b1a6472` on `codex/lean-18-dual12`. The truncated group acts
   on each admissible absolute window. Its kernel is tested on
   at most two noncube columns among the first three. Fixing
   the whole width w forces the parameter unit to agree with
   one below max(w−2,0), with sharp loss. All twelve new audits
   passed. The arithmetic searches remain finite checks.

## D13 candidates

* Change the last outputs in the five-trit construction. Track
  extension choices and cubic moments together. Seek a longer
  separated interval or fewer ambiguous full-domain keys.
* Bound the support needed for seven normalized outputs. Test
  direct sign-independent decoding without a separate orientation
  slot and compare it to the oriented support.
* Classify repair choices away from maximal requests. Determine
  when independent cuts admit fewer tests than the general minors.
* In Lean compute the exact kernel size by window residue and
  stabilizer cut, or describe the action on a sparse subspace
  with explicit stability hypotheses.

Coordinate any change of stop domain with the contact track.

## D13 results

**[Family 389 follow-up](../../knowledge/family-389/geometry/D13-result.md).**
For z = 0–79 and four suffixes, the two bit bins contain 118 and 202 rows.
Their same-bit differences cover 1,061 and 1,093 projective lines respectively.
The second bin alone hits every possible nonzero kernel in seven dimensions.
Affine shifts cancel in differences. Search on raw X for six even forms,
testing injectivity within each bit bin on all 1,024 classes. Nonlinear
recoding also remains outside this exclusion.

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`. Coordinated
with K13 on [Paper III](../papers/III.md). The D13 target remains
the full fifteen-unit orbit or nontie from the four D6 thirteen-unit
suffixes with arbitrary initial zeros. [Paper IV §§7–9](../papers/IV.md#7-optimal-output-count-after-normalization)
compares the parent trit with the 242-way fiber and gives the window
kernel count. [Paper V §2](../papers/V.md#a-sufficient-measurement-can-split-a-predictive-class)
shows the strict refinements with witnesses.

1. **Common readings.** [Vela](orbit13/README.md), forecast
   `82ec218`, initial result `8c2b844` on `codex/vela-18-dual13`.
   Fixing D12 centered values only from z = 67 forces a unique
   separated extension to 37 and none to 36. Ambiguous keys fall
   from 82 to 74 with all Gram equations or 25 without them.
   A full solution can retain at most one independent combination
   of D12 or the new Gram readings and none of the relaxed readings.
   Five common linear trits alone remain open.
2. **Orientation.** [Vela review](review13/README.md) `2a912f0`,
   forecast `0637eac` on `codex/vela-18-dual13-review`. Seven
   normalized outputs use 65 slots with sign lookup on ten of
   those slots. Seven even forms and one squared odd form work
   directly on 24 slots. The particular D11 ten-slot solution
   admits no linear compression. Other supports remain open.
3. **Repair supports.** [Astra Researcher](matrix13/README.md)
   `380cbca`, forecast `b655934` on `codex/astra-18-dual13`.
   A loss admits at most four repairs. All patterns with one
   through three repairs occur. For four, 4 of 60 patterns occur
   for failing row one and 54 for row two. Two weighted pivots
   leave at most five residual tests for independent cuts.
4. **Absolute kernel.** [Astra Lean](formal13/README.md) `57b5d67`
   on `codex/lean-18-dual13`. For widths at least four the
   cardinality is three to the number of invisible free shifts.
   All nine new audits passed. [Paper IV §9](../papers/IV.md#9-counting-substitutions-invisible-on-an-entire-window)
   extends the count to shorter widths by a separate argument,
   with 4,872 direct checks. The width-three coordinate can depend
   quadratically on the preceding trit.

## Orbit recovery after D13

[Fixed and adaptive recovery](recovery/README.md) compares fault models
on the 1,024 normalized classes. The D12 and D13 payloads both reach
8 outputs for one erasure and 10 for one substitution or two erasures.
Feedback lowers the latter to 9 with two-term questions. The next
questions are whether 9 suffice for one substitution without a trusted
orientation and whether 8 fixed outputs suffice with a known suffix.
These are separate from the direct linear measurement question below.

## D14 candidates

[S2 assignments and acceptance tests](../synthesis/s2/assignments.md#d14--can-five-new-common-readings-predict-every-child)
replace the old D12 line-retention question. [IV §8](../papers/IV.md#a-bound-on-reusing-readings)
excludes every old direction by exact counts.

* Search new common five-dimensional spans, varying the final
  differences at and above 67. Fix the merger pattern per suffix
  before testing balance. Check the small fibers too. Separately
  try to reduce the 25 ambiguous keys needing the conditional bit.
* Decide direct seven-output decoding on both orientations, or
  improve the oriented support bounds of 10 through 65.
* Explain the asymmetry of four-repair patterns in terms of
  valuations. Test how many independent-cut residuals are essential.
* In Lean handle the small widths, especially the quadratic
  visible coordinate, and compare kernel counts under truncation.

Coordinate any change of stop domain with the contact track.
