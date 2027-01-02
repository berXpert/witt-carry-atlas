# Chapter 16 · Tensor Geometry of Witt Carries

[Chapter 20 application](../chapter20/tree/signed-entropy/notes/Entropy-729.md) cuts 816 missing ternary histories at the last zero. The twelve-sign incidence matrix is a full 12 by 8 rectangle after reflection. Its rank concerns membership in a finite omission set, distinct from carry tensor rank.

**[Where the rank difference lives](../knowledge/family-389/geometry/README.md)** depends on the population.
At cut 10 and length 17 the raw and normalized ranks split as (10,6) and (9,6) in even and odd sectors.
The odd maps agree throughout the original generated family under the descendant transfer.
Negating just the prefix preserves all 200 checked seed memberships for the difference.
Adding the first B or C batch separately gives that difference odd rank one. The A control retains odd rank zero.

[The product example at 34](../chapter20/tree/Beyond-35.md) separates the rank of a supplementary first-digit flag from the cut ranks of the entire failure tensor. [Moving tests](../chapter20/tree/Conservation.md) keep a difference of (6,8) despite equal factor histories.

**What is the minimum amount of shared information required for this arithmetic to happen?**

The Atlas began by asking what changes inside a number under addition.
Let the addend vary and a carry becomes a function. Its first nonzero
terms and points of cancellation give that function a geometry.
[Chapter 15](../chapter15/README.md) asked whether we can recover the
number from that geometry. Here we separate the digits across sites
and ask what must cross the boundaries between them.

A concrete example motivates the distinction. Six ternary digits
give 729 words. Six carefully chosen coefficients recover a single
word. The full responses of those words span 729 dimensions. On a
line with unit spacing and one output site, the exact numeric
reconstruction tensor costs 17.40 and the full tensor costs 33.28.
Both identify the input. The [output representation and allowed
operations](cost/README.md) determine what has to be shared.

## The five original experiments

| Question | Current evidence | What remains |
|---|---|---|
| 1 · Construct the carry tensor | [Pilot](#pilot) with one input factor per digit and coefficients as output. [Research proof](independence/README.md) of independence at every prime and length. [Every high-degree cutoff](independence14/README.md) now has a rank formula. | Complete the nonlinear part of the Lean proof. Explain which [admissible start](window/README.md) wins beyond the small census. |
| 2 · Measure information across digit boundaries | [Cut ranks](cost/README.md) give exact collinear costs. At length 13 without zeros, the tie and failure flags both have output rank two, but after digit seven their ranks are 3 and 11. | Prove the [balanced exponent criterion](suffix27/README.md) for exponential growth. Extend the [matched base comparison](matched/README.md) to different layouts. |
| 3 · Find the geometry of cancellation | [Marginal cycles](ties/README.md), [sign theorem](sign/README.md), [zero resets](zero/README.md), [deep delays](deep/README.md), a [six-digit forecast](panel/README.md) and [four-step formulas](multipliers/README.md) and [the equality correction](equality/README.md). | Quantify the information needed when a cutoff hides both delays. Keep first failures separate from repeats. |
| 4 · Connect to Chapter 15 | [Numeric reconstruction cuts](cost/README.md#the-chapter-15-bridge-on-all-ternary-inputs) meet a triangular upper bound at [all 45 internal cuts through length ten](central/README.md), [all 21 more at eleven and twelve](balanced28/README.md) and [all twelve at thirteen](cuts31/README.md), subject to the stated randomized arithmetic checks. [Binary exchange](nested/README.md) and [individual counterexamples](order/README.md) separate wire budgets from reading counts. [Sparse recovery](six/README.md) studies the separate joint-histogram problem. | Prove the [central equalities](central/README.md) or the weaker [growth condition](central/limit.md). Decide whether [seven readings](pivots29/README.md) protect the five-digit flag. |
| 5 · Establish a genuine ATG bridge | [Exact full-response geometry](geometry.md) gives a single-output cost in the plane under independence. [Line model](cost/README.md) compares five requested outputs. | [Three-site layouts](three/README.md) attain the minimum at seven and ten digits. [Joint widths](polygon26/README.md) are settled on the regular square, pentagon and hexagon. [The hexagon](private29/README.md) costs six from [2,14]. Test [2,13]. |

Throughout, a cut rank measures linear dimension over the specified field.
A number of probes, a state count, an entropy and a geometric wire cost
answer different questions. Every cost claim here specifies the output,
allowed maps and positions.

## Roadmap

**C16.55 · Two coefficient spaces.** The [frozen projection](slots33/README.md)
certifies 121 and 364 dimensions at twelve and thirteen, with
randomized product checks. At thirteen the last intercept alone has
determinant one. The [constant comparison](slotsreview/README.md)
removes all 242 common nonconstant dimensions there.
[Four witnesses](odd33/README.md) persist from 69 at fixed cut two.
[Lean](slotslean/README.md) transfers stack defects across cuts of
one table. The [nearby odd criterion](slots33/propagate.md) still
needs exponential growth. [Replay](../../CHECKS.md#two-coefficient-spaces).

**After cycle thirty-one.** All twelve numeric cuts at thirteen
reach the predicted bounds. Every high stem through sixteen has
the predicted form. The one-half limit C16.55, the exact rank
conjecture C16.47 and the universal converse C16.115 remain open.

| Cycle | Main question | Parallel work |
|---|---|---|
| 32 | **Smaller open problems.** Decide whether the [regular hexagon](private29/README.md) costs six at [2,13]. Test [seven readings](pivots29/README.md) with one high degree and no original pivot. | The [frozen test](slots33/README.md) passed at twelve and thirteen. In Lean connect the unique $4/3$ triple to the entry tests. |
| 33 | **Universal questions.** Explain the five terminal units at the shorter starts in the [return law](returns31/return.md). Test the remaining six- and seven-pair patterns and the corrected $5/2$ case. | The [486 independent intercepts](cuts31/README.md) extend to 729. Test the [two joint minors](slots33/README.md#joint-minors) at fourteen and bound the overlap using earlier ghost equations. |
| 34 | **Predictions.** Expand the fourteen-digit test in the prefix direction. Seek a minor over the full baseline and a separate lower bound from a single late reading. | Use the known [short-window exclusion](converse29/README.md#short-window-through-seventeen) to focus a length-seventeen census on the ordinary and zero-boundary cases. |

[Claim register](../CONJECTURES.md#chapter-16) · [Replay](../../CHECKS.md#cycle-thirty-one)
· [Research handoff](../HANDOFF.md#chapter-16)

## Cycle thirty-one · Predictions at thirteen, fourteen and sixteen

**Numeric rank.** The [two missing cuts](cuts31/README.md) have ranks
243 and 729. Each saved minor has determinant one modulo three.
On the unit-spaced line the cost is 70.582352 bits, or 48.94% of
full cost. At cut six the last reading alone supplies at least
487 dimensions, including the constant. The large products use
randomized arithmetic checks. Elimination on the saved tables is exact.

**Fourteen digits.** All 198,135 pairs of [balanced columns](panel31/README.md)
are independent modulo constants on thirteen prefixes. Among the
three signed groups with three differences, the gains are 12, 11
and 11 out of twelve. Test the last two on more prefixes. Joint
independence of all 630 columns modulo the full baseline remains open.

**High stems.** The [length-sixteen census](sixteen31/README.md)
finds 12,951,998 ties. Each side has 1,429,838 high stems and
314,060 parents have unequal high orders on a last-sign flip.
All 4,080 retained delayed words fell below the ordinary threshold.
[Lean](descent31/README.md) proves the ordinary sign split and
at most one high tied triple per unit-ending predecessor above
a tie at $7/3$. Existence remains open.

**A shorter test.** Of 24,520 returning sign choices in the
[rank-one trace](returns31/README.md), 24,392 reduce to shorter
equal-sign tests. The [insertion law](returns31/return.md) excludes
an arbitrary number of alternating insertions under its hypotheses.
All 488 long $7/3$ cases at sixteen preserve the exact excess
over eight on stripping one, two or three insertions.

## Cycle thirty · What persists through every later pair?

**High stems.** The [exhaustive result](converse29/README.md)
still reaches length fifteen. The new proofs go beyond that cutoff
on specified families, before a first exceptional zero.

- At the ordinary $7/3$ resonance a [two-coordinate comparison](resonance30/README.md)
  rules out high stems after every positive number of unit pairs
  from 272 tested prefixes at length twelve and 2,272 at thirteen.
  At $5/2$ the [square test](resonance30/local.md) excludes all 22,328
  sign choices passing the first filter without the auxiliary correction
  in those two levels. Arbitrary formal series can meet either threshold.
- At $4/3$, [Lean](thirdslean/README.md) proves that a fixed safe
  unit-ending prefix admits at most one high tied triple. The
  [four-thirds calculation](fourths30/entries.md) excludes both
  high continuations under study at every tied state in the listed
  trees, including arbitrarily many pairs. Unrestricted entries
  and the separate rising-zero case remain open.

**Numeric wire cost.** The [prefix calculation](prefix30/README.md)
expresses actual readings in a rank-three polynomial algebra.
At the last intercept only two signed sums remain modulo constants.
The exact formula passed 1,395 tests at lengths three through six.
Individual high rank need not survive addition. Even with symmetry
and a sublinear number of differentiated ghost constraints, an
[auxiliary change](prefix30/controls.md) can prescribe every entry
on an exponentially large balanced rectangle. Actual Witt prefixes
must obey the full recurrence.

## Cycle twenty-nine · Which predictions hold at larger lengths?

**The converse holds through fifteen.** Every high stem in the
[extended census](converse29/README.md) is a tie followed by zero
and a unit. The argument combines written reductions and exact
finite checks. It covers 1,460,068 high stems in 6,555,322 ties.

| Length | Ties | High on each side | Unequal last-sign flips |
|---:|---:|---:|---:|
| 13 | 491,562 | 55,194 | 12,532 |
| 14 | 1,429,838 | 157,030 | 34,252 |
| 15 | 4,395,450 | 491,562 | 110,388 |

This makes the [410 raw and 326 normalized pairs](fifteen/README.md)
at fifteen complete among high stems. At sixteen and seventeen only
the short-window cases have been excluded in the new calculation.
[Lean](entrylean/README.md) restricts safe high short stems with a
unit-ending predecessor to ratios $4/3,5/3,14/9$. It gives stronger
polynomial comparisons for the latter two and an obstruction that
can persist through any number of unit pairs.

**The numeric rank test.** At thirteen all [90 balanced columns](signed29/README.md)
are independent modulo the 14-dimensional baseline. At fourteen,
50 of 630 columns tested on 13 prefixes add 12 dimensions modulo
constants. The full test remains open.
The [right central cut](recover29/README.md) at thirteen reaches
372. This settles the later cuts by propagation. Cut four also reaches
81, settling earlier cuts. Cuts five and six still need full witnesses.
Elimination is exact on the sampled trits. Their fast generation uses
randomized product checks with separate integer spot checks.

**What would a proof of the limit have to show?** The
[signed recurrence](signed29/recurrence.md) locates the coefficients
that matter. In an auxiliary model a single perturbation can prescribe
an entire matrix while fixing the baseline. The actual Witt prefixes
do not supply free parameters. A [new determinant](signed29/layer.md)
gives full rank with a single antisymmetric pair at slowly growing
early cuts. With three columns of equal total drop its leading term
cancels.
An [entropy inequality](pencil29/local.md) shows that near the
required growth rate, after excluding a vanishing fraction of
positions, every remaining pair must retain at least about one
third of the rank on its antisymmetric part. A [matrix pencil](pencil29/README.md)
explains why adding the penultimate reading repairs the losses at
seven and eleven yet creates a new loss at nine.

**Changing the population changes the ranks.** Adding the strict
$u0b$ roots specified in the [expanded panel](expanded29/README.md)
gives 822 raw and 566 normalized pairs at seventeen under transfer.
The raw, normalized and signed ranks at cut ten change from
$(16,15,17)$ to $(17,16,17)$. The signed advantage disappears.
Other roots remain outside this comparison.

**Two smaller problems.** All five original pivots are
[excluded](pivots29/README.md) from any seven readings protecting
the five-digit flag or word against one erasure. Both minima remain
seven or eight. For the regular hexagon the [exact cost](private29/README.md)
is six in units of $\log_2 3$ for every interval $[2,K]$ with
$K\ge14$. Every optimum has the geometry of the six spokes.

## Cycle twenty-eight · What changes at the next cut?

**Balanced suffixes.** Each of the three balanced types at eleven
adds 30 dimensions modulo the baseline. Together they add 90.
At twelve the single balanced type adds 90. The central ranks are

| Digits | Left cut 5 | Right cut 6 | Numeric line cost in bits | Fraction of full cost |
|---:|---:|---:|---:|---:|
| 11 | 243 | 128 | 51.671 | 49.39% |
| 12 | 243 | 371 | 60.652 | 49.06% |

All 66 internal cuts through twelve meet the triangular bound.
At eleven digits the last reading alone reaches only 242 at cut five,
echoing the [one missing dimension at seven](central/README.md).
Adding the penultimate reading gives 243. At twelve the last reading
alone reaches 243 when the sixth digit can vary. Elimination is exact
on the saved trits. Their generation uses randomized product checks.
See the [rank witnesses and arithmetic checks](balanced28/README.md).
These finite results leave the one-half limit open.

**The high-side test now includes the boundary.** For the specified
cutoffs, [Lean](boundarylean/README.md) proves that the coefficient at
$5m$ determines which side, if either, is high when the lower terms match. For a safe
short-window tie of depth $6x$, the delay and support conditions
reduce the comparison from degree $30x$ to $10x$. The
[entry argument](precursor28/README.md) leaves at most one long match
per entry in each of two ratio families before the first exceptional zero.
The [finite check](precursor28/short.md) excludes high short stems
for 19,224 entries through thirteen and all their unit-pair extensions.
Other entries, ordinary windows and the zero cases remain open.

**A rank split persists.** At length fifteen the raw and normalized
gap indicators have equal ranks everywhere. Among the [generated
descendants](descendants28/README.md), cut ten has ranks 16 and 15
at seventeen and every subsequent generation. A signed combination
has rank 17. There are 502 raw gap pairs and 326 normalized at seventeen.
Direct integer calculations confirmed both orders on 36 selected words.

**Protection and wire cost.** To protect either the five-digit flag or
the word against one loss, [seven readings](erasure28/README.md) need
at least six degrees in 1 through 484 and at least five unbalanced columns.
Cases with one or zero higher degrees remain open.
For the regular hexagon the [neighboring cuts](neighbors28/README.md)
rule out simultaneous low products on the two deficient triples.
With output at the center the exact cost is six units of $\log_2 3$
from [2,16] onward. Every optimum has the star geometry, even allowing
auxiliary sites and cycles.

## Cycle twenty-seven · What one late reading can carry

**Growing prefix cuts.** The [new determinant](suffix27/scalar.md) proves
full rank for a single late reading at a prefix of length
$\lfloor\frac12\log_3\log_3 n\rfloor$ for sufficiently large $n$.
The whole vector has full rank at $j$ once $n\ge6\cdot3^j-3j-5$.
The central cut is farther away. In the [finite test](suffix27/README.md),
70 of 71 exponent types reached their maximum possible rank modulo the
baseline. At ten digits the three balanced types add 30 dimensions each
in isolation and 70 together.

**A necessary match for high stems.** [Lean](cutoffslean/README.md)
discharges the two numerical assumptions of Cycle 26 for every safe tie.
For a safe high tie ending in two units, the ordinary case requires delayed
order at least $3m$. The short case requires order exactly $5m/2$ and
agreement with a 27th power below $5m$. A [written reduction and finite
checks](fifteen/short.md) exclude all 661,036 short-window ties at fifteen.
The universal converse remains open.

**Equal ranks can hide different spaces.** Among generated length-fifteen
stems the [direct check](fifteen/README.md) confirms 410 raw and 326
normalized gap pairs and 94 controls. Eight gaps came from four parents
that passed child reversal. The two indicators have identical ranks at
all fourteen internal cuts, but only one side of the flattening has the
same span at each cut. The other side changes after cut nine.

**Two open minima.** A [seven-reading solution](erasure27/README.md) for
either the flag or the whole word needs at least five low degrees and
at least five unbalanced columns. The [regular hexagon](polygon27/README.md)
at [2,17] costs more than 5.99881 and at most six in units of $\log_2 3$.
The lower bound uses nine tilted and axial projections.

## Cycle twenty-six · What crosses the middle cut?

**A growing family of independent columns.** The [research proof](growth26/README.md)
raises the ternary central lower bound from $j+2$ to $11j/9-O(1)$.
At length 35 a direct calculation finds five new directions beyond
the first 17 readings and the constant, certifying rank at least 23.
The exact ranks and the limiting cost ratio are still open.

**Where depth matters.** The [thirteen-digit census](census13/README.md)
covers all 1,594,323 words using written root tests, transfer and
direct calculations. It confirms 55,194 high stems per side and
12,532 unequal pairs under the final-sign flip. Of 13,434 short
windows requiring a coefficient test, 408 match at the leading
term. All 408 differ before degree $5m$.

Of 84 pairs with different high orders under digitwise negation,
eight agree after dividing by depth. Of the remaining 76 pairs,
38 have matching immediate child orders after reversal. With scalar
flags on all words, the peak cut ranks are 19 for reversal failure
and 11 for a high-order discrepancy. These comparisons use different
pairs from the final-sign test.

Four root pairs pass reversal at thirteen yet already differ below
the high threshold. These supply eight predicted pairs at length
fifteen. On generated branches the full prediction is 410 raw gaps
and 326 after normalization. New roots require a separate check.

**Actual word recurrence.** For orders $(m,2m)$ with $m>0$,
[Lean](windowslean/README.md) now derives the descent sign and the
high-side exchange from $W_0>4m$ and $W_1\ge8m$. Both conditions
propagate on either generated branch. If both starting response orders
are below $8m$, exact transfer follows along every finite branch path.
When the starting orders agree, complementing all branch choices exchanges the two final orders.

**Normalization can cost more.** On [descendants of length-twelve
ties](census13/ranks.md) after $k\ge1$ two-digit blocks, the raw
discrepancy flag costs seven bits on the unit line. Dividing by
depth selects just 16 negated pairs. Its cost is $4k+3$ bits,
so it becomes more expensive from the second block onward.
The calculation assumes the depth law and excludes newly born roots.

**Two cost questions.** [Six readings cannot protect the flag](erasure26/README.md)
at five digits. Its one-loss minimum is now seven or eight.
For the [regular square, pentagon and hexagon](polygon26/README.md)
the shortest intervals identifying all words already retain full
cost, at widths 6, 8 and 10. The hexagon also retains full cost at
$[2,18]$ even with two deficient triple directions.

## Cycle twenty-five · Where high stems come from

[Every high stem through twelve](roots/README.md) has a unique earlier
tie two digits back. The [forecast](roots12/README.md) held with
17,126 on each side and 3,660 unequal pairs on flipping the last sign.
The [Lean exchange](highlean/README.md) is conditional. The converse
remains open. The [122 and 211 comparison](roots/reversal.md) reveals
a four-degree gap that survives in the companion even after the two
ordinary child orders agree under reversal.

## Cycle twenty-four · Why 312 equals 312

Each of 312 earlier ties gives [one stem on each side](exchange7/README.md).
The last sign exchanges the side, but 64 pairs disagree on magnitude.
The [recursive pairing](balance/README.md) exchanges the exact orders.
[Checks through length eleven](mirror7/README.md) cover 81,442 ties.
A [Lean proof](companionlean/README.md) treats the signed comparison
and abstract tree recursion. The [Witt derivation](balance/proof.md)
is a written argument. Exhaustion of all high stems beyond this
range remains open.

## Cycle twenty-three · Where a descent begins

[All 17,126 descents at length thirteen](backward/README.md) have the
predicted earlier tie. The [converse argument](converse/README.md)
restricts possible counterexamples. [Lean](descentlean/README.md)
proves the forward coefficient calculation given explicit hypotheses.
The [companion identity](origin/README.md) links the descent to a
zero rise on the other branch. [Measurement controls](origin/cost.md)
give the exact ordinary five-digit flag minimum and direct cut ranks.

## Cycle twenty-two · Protecting cancellation

With degrees 2 through 757, [one extra degree](guard/README.md) protects
the cancellation event against loss of any one reading. The minimum
for identity is six additions within the same pool. From scratch the
two minima coincide for lengths 2–4. [Lean](protect/README.md) proves
the general distance condition. At [twelve digits](twelve/README.md)
the flag and gap both have endpoint 990 as predicted. The
[cube comparison](revisit/README.md) and [sign calculation](guard/descent.md)
give a new forward implication for the original descending pairs.

## Cycle twenty-one · Why cancellation survives

For eleven digits, [2,757] determines whether cancellation occurs,
[2,837] determines its size, and [2,887] determines which sign is
delayed. [Two last pairs](loss/README.md) exchange the child orders.
Keeping the first window and adding selected degrees through 1023
costs three extra readings for the ordered pair and four for the word.
The [forecast](forecast/README.md) missed all four predeclared targets.
The [collision mechanism](survival/README.md) explains the previous
two word endpoints. [Lean](fiber/README.md) proves the group criterion
and threshold logic. The [hexagon bounds](loss/polygon.md) address
geometry separately.

## Cycle twenty · How much response can disappear?

On a centered regular hexagon, degree 32 alone retains the full
six-digit cost while collapsing 729 words into three classes.
A contiguous interval [40,50] retains both cost and word identity.
For arbitrary linear superpositions the [shortest interval](window/README.md)
is [2,730]. The [planar proof](compress/README.md) shows how a choice
of digit locations forces a strict cost drop at the first lost cut.
The [cancellation study](truncate/README.md) tracks which labels survive
truncation. [Lean](project/README.md) handles independent projection
and the conditional scheduled minor.

## Cycle nineteen · Two meanings of optimal order

Base `3a31126d21fdeacbf748de06c4143bae92f3d7bc` · [Replay](../../CHECKS.md#cycle-nineteen)

**Whole groups nest as wire budget grows. Individual readings need
not nest as reading count grows.** At four bits, the unique six-set
surviving one loss requires degree 17. All six optimal nine-sets
surviving two losses omit it. Both goals use the same pivot baseline.

- [16.80 · Binary order](order/README.md) tests all 148 reachable
  spaces at eleven bits and gives 80 new budget levels at lengths
  eleven through thirteen. The [exchange proof](nested/README.md)
  certifies simultaneous pairwise domination through thirteen bits.
  Its sufficient inequalities are open at arbitrary length.
- [16.81 · Matched comparison](matched/README.md). With an augmented
  vector at a movable site, every valid minimum-size encoder ties
  within each tested base and length, binary and ternary two through five.
- [16.82 · Full tensor](matched/windows.txt). Ten shortest consecutive
  windows are unique. The five-digit ternary window has width 244.
- [16.83 · Lean](stairs/README.md). Derivative restriction and the
  product lower bound, with explicit rank assumptions.
- [16.84 · Equality](equality/README.md). Two valuations account for
  all 4,036 earlier misses. The depth restriction remains open.
- [16.85 · Exchange certificates](nested/results.txt). All 1,188
  exchanges passed. Ties in pair separation can occur.
- [16.86 · Planar equivalence](geometry.md). Shortening a response to
  a full-rank window leaves the exact one-output geometry unchanged.

## Cycle eighteen · The price of the next erasure

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f` · [Replay](../../CHECKS.md#cycle-eighteen)

At six bits **22 readings suffice and are necessary** to tolerate five
known erasures while keeping the pivots at their optimal cost. Allowing
replacement in the same 75-degree pool lowers that minimum to 21.
Neither construction needs all 75. With the pivots retained, raising
the wire cost by log₂(6/5) increases the available protection from
five to nine losses.

- [16.74 · Smallest protected sets](distance/README.md). Two explicit
  witnesses and a search in which integer inequalities certify pruning.
- [16.75 · Wire cost and protection](distance/frontier.md). All 44
  improvements at four through ten bits are attained by nested sets.
  Restriction of the derivative functions explains the cost formula.
- [16.76 · Ternary alternatives](alternative/README.md). At a fixed
  right endpoint without a constant coordinate, replacing degree 160
  with 156 at four digits saves a dimension. All seven-digit valid
  sets require a larger final rank to append any informative degree.
- [16.77 · Two binary cuts](binarycuts/README.md). The last two
  pivots plus the constant certify placement from five to fifteen bits.
- [16.78 · Lean](bit/README.md). Binary derivative, representation,
  dimension and the simultaneous preservation criterion.
- [16.79 · Four-step return formulas](multipliers/README.md).
  Explicit conditions explain the factors 1, 3 and 5. Extending the
  long regime to equality fails.

## Cycle seventeen · How much redundancy fits?

Base `b4f6cbac177023c5954cd40e5bbdce5dbcb5ed7b` · [Replay](../../CHECKS.md#cycle-seventeen)

**At six binary digits, six pivots and 75 carefully chosen readings
have the same minimum wire cost.** The 75 include the pivots. They
survive any five known erasures. A 76th informative degree forces
the rank product up from 240 to 288. An incompatible seventh can
already force that jump. Here the output is one augmented vector
at a freely chosen site and local output size carries no charge.

- [16.69 · Capacity and protection](capacity/README.md) give exact
  thresholds from four through ten bits. Keeping all compatible
  readings protects against 30 losses at nine bits and 25 at ten.
- [16.70 · Why it works](capacity/proof.md). The final-bit difference
  is a reading one level earlier. If that reading only sees digits
  through the output site, its coefficient fits. Two high-degree
  minors show the compatible readings span every allowed function.
- [16.71 · Ternary moments](repair/README.md). A correction supported
  entirely on words starting with zero repairs the seven-digit rank
  without changing any of the four earliest broken mirrors.
- [16.72 · Returning failures](returns/README.md). Two frozen panels
  matched all 2,106 labels on related roots. The second also matched
  the two sorted order pairs for all 180 positives.
- [16.73 · Lean](mixed/README.md). Separating readings six and seven
  across cut three forces rank at least 35 given the checked ranks and
  layout selectors. The unrestricted minimum at that cut is 27.

## Cycle sixteen · A lost dimension and a broken mirror

Base `9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d` · [Replay](../../CHECKS.md#cycle-sixteen)

**The four first failures detect the missing dimension.** At cut three
the last scalar reading has one relation on 27 prefixes. The failure
flag breaks it. So does moving that flag to any of the other three
zero-free mirror pairs. The zero-free matrix itself has full row rank.
The two phenomena coincide in length, but the controls give no evidence
that reversal failure is necessary for the loss.

- [16.63 · Matched controls](link/README.md) compare actual failures,
  omitted suffixes and reassigned labels.
- [16.64 · Distributed readings](three/README.md) close the missing
  lower bound. Every partition into augmented blocks costs at least
  log₂(58,320) on the unit line. Three distinct sites attain it.
- [16.65 · Scalar repair](defect/README.md) gives an affine criterion.
  Adding the second reading to the last reaches all 44 internal rank
  ceilings at lengths three through ten.
- [16.66 · Zeros and returns](zerocost/README.md) find 24 failures
  at length twelve, all with zeros. A frozen forecast found 4 of 17
  returns with no false alerts on 162 continuations.
- [16.67 · Lean](earlysite/README.md) proves the two-block cut
  comparisons over every prime field.
- [16.68 · Binary erasures](../chapter15/sixbit/README.md#does-redundancy-cost-wire-length)
  compare 21 optimal codes, 189 deletion cases and the six pivots.
  All share one optimal central profile. Endpoint costs vary.

## Cycle fifteen · Does distributing the readings help?

Base `ae76a13c89fe4a5078f43c75cd9e37546a0192fa` · [Replay](../../CHECKS.md#cycle-fifteen)

**Ten digits, two sites.** Put inputs at positions 1 through 10.
Give each output block a constant coordinate so that both sets of
readings can be recovered. For a fixed five-plus-five product, the
cost is 54.26 with both blocks at 11, 49.83 at opposite ends, 33.91
at sites 5 and 6, and 33.34 together at 5. A four-plus-six split
at sites 4 and 5 reaches that same lower bound. These numbers use
exact linear maps on a line. The earlier single vector at site 11
did not include the product coordinates.

- [16.58 · Placement experiment](layout/README.md). All 1,022 ordered
  assignments and 78 site choices each. Fifteen assignments reach
  the global minimum with distinct sites.
- [16.59 · Why it works](layout/placement.md). A late scalar reading
  bounds every arrangement from below. A construction for early
  readings matches it under a rank condition.
- [16.60 · Raw product](product/README.md). Without constant coordinates,
  the five-plus-five tensor collapses 485 words to zero.
- [16.61 · Scalar growth](late/README.md). A single square controls
  many cuts. The final scalar reaches 43 of 44 internal ceilings
  from length three to ten.
- [16.62 · Lean](neighbors/README.md). Neighboring input ranks differ
  by at most a factor p, and the generator deficit cannot grow to the right.

## Cycle fourteen · Is half the cost inevitable?

Base `e5074cf83ce1ec52b608ad8c166fa1b21f1eb0be` · [Replay](../../CHECKS.md#cycle-fourteen)

**The two ten-digit ranks are certified. The universal equalities
and the limiting ratio remain open.** In the unit-spaced line model
with ternary inputs, reconstruction costs 49.63% of the full response
at length ten. It stays strictly below half for every greater length
by a written proof that only needs the upper bound and full-response
independence. Convergence to half needs a separate lower bound.

- [16.53 · Central minors](central/README.md). Among 59,049 words,
  the central ranks are 81 and 127. A single reading gives the
  left rank. A finite difference isolates 121 additional dimensions
  on the right. All 45 internal cuts through ten digits agree.
- [16.54 · Lean propagation](propagate/README.md). Over any prime,
  adjacent rank hypotheses imply the complete internal rank profile.
  This is a conditional theorem on the actual Chapter 15 readings.
- [16.55 · One-half criterion](central/limit.md). The limit is
  equivalent to central rank growing as $3^{n/2-o(n)}$ in the ternary
  case. It suffices to find this rate in one reading per length.
  The final reading alone can lose a dimension, as at length seven.
- [16.56 · Full responses](independence14/README.md). A power lemma,
  nested determinants and a recursive rank formula establish how
  consecutive high coefficients separate inputs. Sparse reconstruction
  uses a different selection.
- [16.57 · Other primes](primes/README.md). At binary length three
  the second rank is three instead of four, even with bijectivity.
  Quinary cuts through five digits attain their bounds.

## Cycle thirteen · How close are we to C16.47?

Base `c5ba70c949d64b9b77615aaee9f0797552495f88` · [Replay](../../CHECKS.md#cycle-thirteen)

**The general equality is open.** For ternary words of length n,
write $r_j$ for the numeric reconstruction rank after j digits.
At internal cuts the conjecture says

$$
r_j=\min\left(3^j,j+1+\frac{3^{n-j}-1}{2}\right).
$$

| Part | Evidence |
|---|---|
| 16.48 · Upper bound and output | [Lean](probeslean/README.md) proves the upper bound and exact output rank n for every prime. |
| 16.49 · Finite verification | [Ranks through nine digits](high/README.md) agree at all 36 internal cuts, with a separate full traversal at lengths 3–9. |
| 16.50 · Left edge | Written proofs with finite certificates give the [first](structure/README.md) and [second](structure/second.md) cuts at every applicable length. At lengths 358 + 243s the first five probes give only eight dimensions at cut two. Probe six supplies the ninth. |
| 16.51 · Right edge | A [nonzero monomial](middle/README.md) gives $r_j\ge j+2$ inside and equality with the proposed bound at the last internal cut. Research proof with finite certificate. |
| 16.52 · Remaining work | [Two adjacent cuts suffice](middle/reduction.md) at each length. If the conjecture holds, the modeled cost divided by the full response cost tends to one half. |

At nine digits the ranks are **3, 9, 27, 81, 46, 20, 12, 10, 9**.
The fourth boundary distinguishes every prefix linearly. Across the
fifth, only 46 dimensions remain available from the readings. To
settle the general case we need matching lower bounds where these
two regimes meet.

## Cycle twelve · Forecasts and the cost of an answer

Base `19e7c42d4f425049374bca011b7c5780928e7fcc`. [Replay](../../CHECKS.md#cycle-twelve)

- [16.43 · Frozen predictions](panel/README.md) correctly classify
  382 of 384 endpoints six digits ahead. Two abstentions resolve on
  a retrospective four-digit retry.
- [16.44 · Lean](sign/README.md) proves the sign rule on all zero-free words.
- [16.45 · Zeros](zero/README.md) gives sufficient reset conditions
  and a counterexample to an unconditional reset.
- [16.46 · Long delays](deep/README.md) explains all eight previously
  unresolved length-17 pairs as three families.
- [16.47 · Costs](cost/README.md) compares the exact ranks of several
  outputs and states a new conjecture for Chapter 15 probes.

## Research history

The cycle entries below record the evidence available at each stage.
Later cycles supersede earlier forecasts and open tasks.

## Cycle eleven · Does arithmetic cross state boundaries?

Base `5729b70248c4d470b10b837ca3eef96d3420d136`. [Replay](../../CHECKS.md#cycle-eleven)

- [16.39 · Arithmetic across states](states/README.md) gives a digit
  law on all zero-free words and tests increasing precision. The
  seven length-23 groups give 36 first failures and six matches.
- [16.40 · Finite classification](partition/README.md) needs 34
  states to include normalized readings through length 13.
- [16.41 · Four-digit prediction](unitstates/README.md) resolves
  232 selected endpoints across eight starting states.
- [16.42 · Lean signed gaps](shared/README.md) proves the shared
  polynomial order and a conditional three-to-one relation.

## Cycle ten · What state 19 forgets

Base `993a4173789309bfd8948ce642afe3ea7faf02cb`. [Replay](../../CHECKS.md#cycle-ten)

- [16.35 · State filter](filter/README.md) distinguishes the three
  length-19 groups ten digits ahead. Twelve frozen six-digit forecasts
  matched through both sides of each length-21 target.
- [16.36 · Six endings](triplet/README.md) proves the three-to-one
  gap relation under explicit order and window bounds.
- [16.37 · Earlier readings](contrast/README.md) compares three ways
  to recover the excess and tests 384 selected endpoints.
- [16.38 · Lean boundary](boundary/README.md) derives the 411/407
  split conditional on the retained expansion and initial data.

## Cycle nine · The unpaired word and new families

Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`. [Replay](../../CHECKS.md#cycle-nine)

- [16.31 · Unpaired](unpaired/README.md) explains how a boundary
  cancellation produces 411 and 407 with incompatible partners.
- [16.32 · Predictive covers](cover/README.md) checks 125 alerts and
  121 controls at 17, certifies continuation laws for 104 hits and
  tests three more groups of six at 19.
- [16.33 · Paired resets](resets/README.md) derives the common term
  behind all 18 false alarms from the previous branch test.
- [16.34 · Lean binary tree](binary/README.md) proves growth from
  qualifying paired seeds, including an injective construction.

## Cycle eight · Mapping the arithmetic tree

Base `ee735141dfa70ceaed268503de61fa23048390ff`. [Replay and explorer build](../../CHECKS.md#cycle-eight)

- [16.27 · Branch map](tree/README.md) scores 2,520 continuations.
  Eight misses reveal a binary subtree with a tripling gap.
- [16.28 · Unit forks](forks/README.md) proves conservation along
  selected all-unit paths even as the depth triples.
- [16.29 · Paired subtrees](language/README.md) pairs 46 of 47 first
  failures and gives two minimal finite covers through 13.
- [16.30 · Lean first occurrence](first/README.md) proves an exact
  skipped-child identity and the conditional horizon theorem.

## Cycle seven · How far ahead?

Base `94dd9270a0558b475373962fcfa8e431b7ed8221`. [Replay](../../CHECKS.md#cycle-seven)

- [16.23 · First failures](horizon/README.md) gives a construction for
  every odd forecast horizon from two eight-digit prefixes. Direct
  checks through thirteen generations matched, including all proper prefixes.
- [16.24 · Six gaps](sixgaps/README.md) relates the gaps 6 and 18 by
  a truncated cube and constructs at least 3t+9 different gap magnitudes
  at length 13+2t.
- [16.25 · Lean](residue/README.md) closes both ghost comparisons and
  proves conservation from two seeds for arbitrarily many returns.
- [16.26 · Early readings](early/README.md) measures ancestor recognition
  and the limits of reusing fitted coefficient dictionaries.

## Cycle six · Predicting symmetry failures

Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`. [Replay](../../CHECKS.md#cycle-six)

- [16.19 · Forecasts](predict/README.md) identifies 128 of 210
  length-13 failures two digits ahead, with no false alerts. Six missed
  first failures share 12220220. All ten subsequent predictions for
  that family matched at length 15.
- [16.20 · Amplification](amplify/README.md) gives a research proof
  of the two replacement laws via a threshold at eight times the
  earlier depth.
- [16.21 · Formal precision](precision/README.md) proves window
  propagation and the zero shift. Scalar residue and seed instances
  remain open.
- [16.22 · Sparse warnings](latent/README.md) gives minimum readings
  in finite windows. The offset-11 signal fails to transfer.

## Cycle five · The 122 and 211 prefixes

Base `fd070d9cba0c95cb8950c2cf7cf15c49816150ad`. [Replay](../../CHECKS.md#cycle-five)

- [16.15 · Ancestry](ancestry/README.md) finds all 65 reversal failures
  through twelve digits inside these two subtrees. One leading zero restores
  symmetry in every tested exceptional pair. A coefficient difference
  precedes the first order difference.
- [16.16 · Amplification](origins/README.md) follows two substitutions
  through length seventeen. These change the previous last digit.
- [16.17 · Formal transport](transport/README.md) verifies the actual
  Witt transition under two local bounds, with their propagation still open.
- [16.18 · Offset recovery](offset/README.md) shows why even a full
  offset histogram can lose the pairing at length nine.

## Cycle four · The return of the four-degree gap

Base `56840a0d11f89fe912ec392505dcf83515701afa`. [Reproduction](../../CHECKS.md#cycle-four)

- [16.11 · Transfer](transfer/README.md) gives a written proof of
  conservation on alternating zero-sign blocks. The offsets 75 and 71
  stay fixed as the two depths double. Their difference is four.
- [16.12 · Families](families/README.md) finds absolute gaps 4, 10 and 15
  and compares every extension of one to three digits on nine pairs.
- [16.13 · Lean](nonlinear/README.md) reduces ternary independence to
  nonlinear prefixes with terminal exponents zero or one.
- [16.14 · Sparse recovery](six/README.md) studies all 6,561 possible
  degrees at length six. The exact unrestricted minima remain open.

## Cycle three · Proof progress, symmetry and sparse recovery

Base `11f8d9a2551de60ef9da04c62a5df7d84e7db8a2`. [Reproduction](../../CHECKS.md#cycle-three)

- [16.7](formal/README.md) Lean verifies injectivity of the degrees and
  independence of the zero and single-unit words at all primes and lengths.
  The general nonlinear leading terms are still open in Lean.
- [16.8](symmetry/README.md) tracks the four-degree discrepancy through
  a generation without asymmetric ties and its return at length nine.
- [16.9](sparse/README.md) certifies the global five-digit optima of
  two histogram or four numeric readings across all tie words.
- [16.10](design/README.md) gives nested optimal schedules from five
  through eight digits for the first word on each edge.

## Cycle two · Independence, cycles and wire cost

Base `659e75206941222c3ca2d2034bab50df38de7eb1`. Research arguments and finite checks.
No new Lean certification.

- [16.3 · Independence](independence/README.md) gives a fixed invertible
  coefficient minor at every prime and length. Review corrected the
  support comparison when the smaller weight starts beyond the last
  differing index. [Descendant summation](suffix.md) holds at every prime.
- [16.4 · Cycle structure](cycles/README.md) explains the first triangle
  and the reversal failure at seven. [16.5 · Readings](readings/README.md)
  distinguishes one representative per edge from all words on each edge.
- [16.6 · Exact geometry](geometry.md) derives the minimum pairwise wire
  cost for a single output site. The two-error question remains open.
- [Numeric replay](seven.py) uses a residual ghost generator and the
  original rank elimination. Its [output](seven.txt) lists length, rank,
  first full precision and skipped degrees below that precision.
  Length seven reaches 2,187 at precision 2,191. The generator keeps
  the residual for each future coordinate divided by one more factor of
  three at each step. Lifts modulo three suffice by the cubing congruence
  in the pilot. The cutoff is 3^n + 16. See [checks](../../CHECKS.md#chapter-16).

## Pilot

Cycle one starts at `827903f1cd2607597cbd700fb732919ec91930ea`.
[Independent replay and suffix proof](review/README.md) · [Cancellation](ties/README.md) · [Raw thresholds](ranks.txt)

## 16.1 · Distinguishing words and separating linear combinations

For each of the $3^n$ ternary interior words, including leading zeros,
take $x_k(w)=[t^k]U(w)$ for $0\le k<N$. A cut after $j$ digits puts
prefixes on rows and (suffix, degree) on columns. The numeric entries are
$x_k$ over $\mathbb F_3$. Indicators add a column index $c$ and use
$[x_k=c]$ over the indicated field. Binary here changes only the field of
the indicator matrix. The Witt arithmetic stays ternary.

Smallest precision $N$ at the last cut $j=n$ for each task

| n | words | distinct rows | full indicator rank mod 2 | full indicator rank mod 3 | full numeric rank mod 3 |
|---|---|---|---|---|---|
|1|3|3|3|3|5|
|2|9|9|9|9|14|
|3|27|11|16|17|29|
|4|81|18|43|43|83|
|5|243|32|124|125|246|
|6|729|50|367|368|731|

These are consecutive low coefficients, not optimal arbitrary probes as
in [Chapter 15](../chapter15/README.md). At six digits, `111112` and
`112112` still agree modulo $t^{49}$. At precision 50 a lookup can
identify every single word. To recover arbitrary ternary linear combinations
of numeric rows one needs 731 coefficients. This gap is partly dimensional.
Numeric rank is at most $N-1$ since the constant vanishes. Indicator rank
is at most $1+2(N-1)$ since each triple sums to the same ones column.
Thus 730 and 365 are necessary at length six. The conjecture that the
numeric threshold always equals $3^n+2$ already fails at five digits.

**Finite tensor consequence.** For each tested length at the numeric
threshold, the tensor with one factor per input digit and one degree factor
has ordinary tensor rank exactly $3^n$ over $\mathbb F_3$. The final
flattening gives the lower bound. Expanding over words gives one simple
tensor per word, the digit basis vectors tensored with its response.
Every earlier cut has independent rows too, by restricting to a common
suffix. The same rank argument works for indicators when (degree, value)
is grouped as one output factor. Separating those factors needs a new
upper bound. This gives no ATG wire cost or asymptotic theorem.

## 16.2 · Signed child orders

For each prefix use the two orders of $U(w1),U(w2)$. The one-hot row
records each signed order separately. At length five two triples of
distinct rows have equal sums, even over the integers.

| Group | Words in order | Ordered pairs |
|---|---|---|
| L | 10202, 10121, 20201 | (16,24), (24,28), (28,16) |
| R | 10101, 10212, 10102 | (24,16), (28,24), (16,28) |

Both signs see the same multiset of orders. Degree 18 is the first
coefficient at which the histograms differ on either sign. This is a
loss from taking separate marginal counts. Keeping the joint pair
distinguishes the groups immediately. See the [graph proof](ties/README.md).

## Replay and status

Run from the repository root with Python 3.10+ and assertions enabled.

```sh
python3 research/chapter16/ranks.py > /tmp/witt16-ranks.txt
diff -u research/chapter16/ranks.txt /tmp/witt16-ranks.txt
python3 research/chapter16/review/check.py
python3 research/chapter16/witness.py
```

The main replay truncates to $\min(3^{n+1},3^n+15)$ terms. Every
reported threshold was reached. Cubes use disjoint 64-bit slots with a
checked bound. Ghost numerators are computed modulo $3^{n+2}$ before
division at coordinate $j$, leaving precision $3^{n+2-j}$.
Cubing gains a factor of three in congruence precision, so later ghost
steps preserve this invariant. Elimination uses bit masks for residues.
The independent review uses integral ghosts and column elimination
through length four. Lengths five and six have a single full rank replay.
The signed witness has two independent calculations. No Lean changes.
