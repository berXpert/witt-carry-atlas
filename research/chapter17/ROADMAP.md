# Chapter 17 roadmap · Three objects, one shadow

[Chapter overview](README.md) · [Claim register](../CONJECTURES.md#chapter-17) · [Replay](../../CHECKS.md#chapter-17)

## The question to return to

Given an allowed set of words, a coefficient window and a target, can
we predict the cost of identifying a word, computing its cancellation
and protecting that cancellation from the digit dynamics? The aim is a
prediction **before** generating the pair census.

Cycle 1 started at `1e5f6934fb0bc3dc5b73f7b17665fe1ce04ef295`.
The small census separates the questions. The twelve-digit census
locates the obstruction. The fourteen-digit family shows that the
obstruction can disappear as the arithmetic scales. No universal
redundancy law is claimed.

## Resume here · Cycle 7

Cycle 6 started at `a3eb3bda2904b3229f4b7f4afdc8abb3e643b7f0`.
We have a [digit rule for 68](stems/README.md), a [last tie](last/README.md)
and a [finite exclusion](exclusion/README.md). The latter still
generates every row. The eight-digit filter was fitted after the
twenty-digit census and remains to be tested elsewhere.

**Does the 210 branch keep its advantage when we add two digits?**

1. Derive the conditions for the same monomial residual at the next
   depth. Revisit the telescoping sum for five pairs. Balance as two
   ones and two twos belongs to four pairs. Predict the surviving
   fourteen-digit stems before examining twenty-two-digit rows.
2. Track the seven ternary registers, then derive the coefficient
   breaking the branch tie. Check whether the digit with zero weight
   remains free in later coefficients. Stop at the first differing
   suffix, retaining its first four changes and the fifth if available.
3. Freeze a competitor test before checking a larger family. Compare
   the eight-digit formal ties plus the last-pair test with projections
   at multiples of 27 and nine. A projected extra pair needs a full
   difference check. A witness by itself gives only a lower bound.
4. Preserve identity, flag rank and protection controls. Formal track
   the telescoping sum and digit count separately from the unformalized
   arithmetic bridge. Return here if a new residual replaces the
   leading monomial.

## Cycle 6 · Original plan

Cycle 5 started at `7fd812ff40ad485f5b65a70ad12759acb79367bf`.
The [forecast and comparison](forecast/README.md) separate predicting
the final cutoff from knowing every vulnerable pair. The six-digit
rule explains the earlier nine, and the inserted 11 accounts for
the final change at twenty digits on two stems.

**Can we predict the winner without listing every competitor?**

1. Start with the 352 twelve-digit stems of residue 2. The sum of
   the new difference and the cube of the old one reduces to a
   single monomial on 68 stems. Derive a digit criterion and retain
   the first failing stem for any proposed rule. Determine which
   additional cancellations distinguish the final two.
2. Explain the 1,470 misses at 80136. Keep the four pairs sharing
   18 digits separate from the 1,466 earlier splits. Seek an upper
   bound on their fourth changes using prefix projections. Stop at
   a certificate through 80316 or a concrete obstruction. Do not
   assume formal agreement is necessary after substitution.
3. Before increasing length, test whether the same argument bounds
   competitors independently of the census. Keep identity collisions,
   scalar rank, linear check count and arbitrary check count separate.
4. Formal track. Prove the index shift when a new leading term precedes
   a cubed difference. Record the precision needed for the fifth term.

## Cycle 5 · Original plan

Cycle 4 started at `7a6a4419d8e0e0fbe20e10c6aa2cbc123a5c95e9`.
The [prefix certificate](prefix/README.md) excludes earlier splits at
eighteen digits. The [suffix predictor](suffix4/README.md) assumes
formal agreement through weight 161. The full test verifies coverage
here. Agreement on just twelve digits is too weak to describe the
observed split. All pairs agree at digit thirteen as well.

**Next question. Does the last six-digit calculation predict where
the final vulnerable pair disappears?**

1. Derive the fourth difference for the two singleton families.
   Their fourth degrees are 26856 and 26865. Increase the seed
   precision explicitly. The weight-165 truncation can miss later terms.
2. Before a twenty-digit census, freeze the candidate routes and
   predict the first and fourth differences from fourteen-digit
   prefixes. Check for formal ties that only occur after substitution.
   Stop at the first missed pair and preserve its first four changes,
   or certify completeness at the independently measured first cutoff.
3. Compare distinct transcripts, scalar middle rank and [optimal
   appended symbols](prediction/README.md) at both endpoints. Test
   whether the uniquely forced exact sum survives. A different cutoff
   can change both coverage and optimality. Keep the unrestricted
   twelve-digit exclusion open.
4. Formal track. Prove the distance-deficit bound for shortest
   distance m and the monotonicity of the close-pair set under extension.

## Cycle 4 · Original plan

Cycle 3 started at `c81efd62ef35e03c022b5ae1b4cd2286616a0733`.
The [third residue](signs/README.md) constructs a partner. The
[continuation test](memory/README.md) rules out one extra trit as a
general solution in the stated model. The [eighteen-digit test](holdout/README.md)
found exactly 27 pairs at the first usable cutoff. They all share
twelve leading digits within each pair. Each pair meets the same
three selected degrees exactly once.

**Next question. Can the digits predict a shared repair sum?**

1. Start at the eighteen-digit first flag cutoff. Derive the competing
   last-six-digit patterns from the two-unit expansion. Compare equal
   twelve-digit prefixes with pairs that split earlier. The unresolved
   exclusion is why earlier splits never give an opposite flag within
   three differences here.
2. Predict the three degrees before testing another cutoff. Separate
   support alone from the signs needed when a pair hits multiple
   selected degrees. Stop at a proved sufficient condition or the
   first counterexample with its complete short difference.
3. Return to all three objects. Preserve an identity collision, recompute
   the flag threshold and compare the minimum number of symbols with
   the rank of the check map. Keep the family restriction visible.
4. Formal track: prove the repeated-check conclusion for a set meeting
   every short unequal-label support once. Keep the external pair
   enumeration separate from that implication.

Do not assume the first viable cutoff simply triples. Do not assume
the eleven-coordinate zero condition characterizes vulnerability.
Its acceptance fraction tends to one. The unrestricted twelve-digit
localization question remains open.

## Cycle 3 · Original plan

[Cycle 2](localization/README.md) started at `530dd42e6bb075b02b9827d5cdc7b67afa995d43`.
The fitted block test has zero errors at twelve digits. Its simple
residue extrapolation gives 76 false positives among 96 predictions
at fourteen. The arithmetic recurrence has wider scope. In the
sixteen-digit family the first flag endpoint is 8892, while the
last-digit boundary is 8910. One signed pair still blocks a
three-check linear solution at both windows.

**First priority — predict the remaining two-coordinate obstruction.**
Use the sibling law to explain 8748. Determine which earlier prefix
difference generates 8892. Track the two relative signs for this pair
at both cutoffs. Stop when a construction gives both signs and their
singleton witnesses, or record the first counterexample to the proposed
construction. Return here before increasing the word length.

- Reconstruction control: compare the collision witnesses across the
  two windows. Keep the layout and domain fixed.
- Computation control: retain the three residue states for the scalar
  flag. The [Lean seed theorem](formal/README.md) assumes the gap formula.
- Protection control: distinguish the one signed pair needed to defeat
  three checks from a triangle needed for the two-check argument.
- Open arithmetic question: why can no word outside the two seed
  families enter the twelve-digit list? The [block test](digits/README.md)
  classifies the observed endpoints without deriving that exclusion.
- Formalization: prove the three-check obstruction from two axes and
  their two relative signs. Keep the finite witness extraction separate.

## Cycle 2 · Original plan

**First priority — explain the localization.** Among 531,441 words,
only 80 occur in the short unequal-gap pairs. All 80 belong to a
family of 1,024 words. Is there an arithmetic reason the other
530,417 words cannot enter such pairs at this cutoff?

1. For each pair record the first differing digit, common seed, first
   three differing coefficients and whether the residue changes.
   Compare the 80 endpoints with other depth-648 words. Include the
   4,672−704 positive controls outside the family.
2. Use the first nonzero terms of the parent difference to predict
   which pairs can have weight at most three. Freeze a necessary
   condition before testing another length. A counterexample should
   retain the actual two words and their first four differences.
3. Compare both labels and the required check counts again. Stop this
   line after one proved exclusion or one minimal counterexample.
   Return to the table below even if the full classification is open.

## Parallel questions and stopping points

| Track | Cycle 1 evidence | Next discriminating test | Return after |
|---|---|---|---|
| Reconstruction | [Six outcomes at fixed ranks](geometry/README.md) | Match transcript counts as well as ranks and compare flag distances at three digits | First matched pair or exhaustive exclusion in a stated pool |
| Computation | [Rank three within both families](scale/README.md) | Predict the middle rank on the union of all equal-depth words from the residue states | A rank certificate or the first word needing an additional state |
| Protection | [13 supported directions](protection/README.md) | Predict whether the triangle reappears in the next family using actual differences before projection | A supported triangle or an explicit two-check design |
| Nonlinear cost | [Three quadratic checks](protection/quadratic.md) | Minimize shared multiplications instead of expanded terms | One lower bound and one circuit, even if they differ |
| Arithmetic origin | [Gap recurrence](ancestry/README.md) | Do all words of depth 8·3^k at length 4+2k have gap zero or 2·3^k? | A counterexample or a sufficient condition covering a new seed |
| Formalization | [Earlier distance theorem](../chapter16/protect/README.md) | Prove the two-check obstruction from the six signed pair directions over the ternary field | A conditional theorem with the finite census listed separately |

## Rules for comparisons

- Record the domain, digit order, degree endpoints, label, numeric or
  one-hot encoding, field, cut and erasure model. Separate a new
  arithmetic reading from a check of existing readings.
- Always report a word collision, the direct target rank where feasible,
  and the shortest unequal-label distances together. If a measurement
  is missing, mark it open. Do not infer these quantities from each other.
- Report rank, number of symbols and evaluation cost separately.
  Count genuine supported directions before projecting. Keep endpoints
  for nonlinear tests. Distinguish construction from minimality.
- Before going deeper, update this page with the strongest counterexample,
  one outstanding assumption and one next experiment. Preserve the
  [Chapter 16 questions](../ROADMAP.md#chapter-16) independently.
