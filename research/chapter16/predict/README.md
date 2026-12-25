# 16.19 · Predicting a reversal failure two digits ahead

Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`. The
[protocol](protocol.md) and [forecasts](predictions.txt) were fixed in
`beff761fc3db9eb6ae8a4d994e319a7f18edc875` before scoring length 13.
The search targets 122 against 211. There is no assumption in the
scoring that all failures must occur there.

## Why an alert works

Use the [row bounds and notation](../transfer/README.md) over the
ternary field. These are sufficient tests, with a research proof.
For each prefix w let A,B have orders d,e. For two unit digits b,c
write $X=B-bA^2$, $Y=B(wb)$ and

$$
L=\min(8d,3d+W_0(w),W_1(w)).
$$

Require $e\ge2d$, $L>6d$ and $\operatorname{ord}X=2d$.
Let s be the leading coefficient of X. We can predict the tie at wbc
and its delayed sign s before visiting either new digit.

Indeed $C(w)=A^3+O(\min(W_0,6d))$ by ghost comparison. The unit
identity gives $Y=A^3+bA^4+O(\min(W_0,5d))$ of order $3d$.
Since $W_0(wb)\ge\min(W_1(w),9d)$, the same comparison gives
$C(wb)=X^3+O(L)$. Thus $A(wbc)=Y-cX^2$ has order $3d$ and
$B(wbc)=X^3+O(L)$ has order $6d$. The short child has order $6d$.
For the delayed child, expanding in characteristic three gives

$$
\begin{aligned}
U(wbcs)&=X^3-sY^2-scX^2Y+O(L)\\
 &=B^3-(b+s)A^6+sbA^7-sc(B-bA^2)^2 A^3+O(L).
\end{aligned}
$$

Consequently the coefficients of A and B below $3d$ suffice. A first
nonzero degree below L is exact. Reaching L gives only a lower bound.
Compare with the negative prefix using opposite b,c. Different depths,
nonopposite delayed signs, or distinct delays with the smaller one
strictly below both cutoffs certify a failure. This is the jet test.
It never declares equality from two truncated zeros.

For a zero and a sign, use two other tests.

- **Depth.** Require $3e>4d$, $W_0>3d$, $W_1>4d$ on both sides
  and unequal d. At w0 the orders are d and $3d$ by the zero formulas
  $A_0=A+B$, $B_0=C-AB(A+B)$. Ghost two there agrees with ghost
  three of w below $9d$. The latter agrees with the tripled ghost
  one through degree $4d$, hence $C(w0)$ vanishes through that degree.
  At w0b the leading terms are therefore $-bA_0^2,bA_0^4$. Both
  signs give ties, with unequal short orders across the pair.
- **Return.** Apply the [alternating return](../transfer/README.md)
  to matched depths with opposite fast signs and unequal delayed orders,
  using its strict seed tests on both sides. The existing difference
  survives. This version deliberately omits later returns outside the
  initial seed window.

The prefix tables cache d,e and the two signed orders. The jet test
uses only d and the comparison of e with $2d$. The return test reads
the cached orders only for the seed condition with delay below $3d$,
which is decidable from the same truncated A,B. No forecast takes
a table from either of the two target steps. The scoring script reads
the complete census separately. The two routines share the Atlas
polynomial arithmetic, so agreement is not an independent software
implementation.

## Prospective check beyond the census

The [length-15 orders](length15.txt) were committed in
`42851f46a9f98c06741400dfadeb03db06b10de3` before direct traversal.
This targeted test uses eight thirteen-digit prefixes and their
negatives. Of the two-unit continuations, 16 pairs pass the jet
hypotheses. All 64 signed child orders agreed exactly with the
[direct sampler](verify15.py). Twelve pairs reversed as expected.
The four predicted exceptions are below. Both sides have depth 4374.

| Word | Signed orders | Orders on negative, reversed | Earlier failure |
|---|---|---|---|
|122222222211111|10953, 8748|10962, 8748|1222222222111|
|122222222211212|10989, 8748|11016, 8748|none|
|122222222221111|10953, 8748|10962, 8748|1222222222211|
|122222222221212|10989, 8748|11016, 8748|none|

For example at 1222222222112 the rule predicts the result of appending
12. The two delayed orders are both below 11664, the exclusive cutoff.
Their difference is 27. Directly checking all shorter prefixes on that
path finds no earlier failure. This is a first failure along a path,
which does not rule out a relationship to a different branch under
final-digit replacement.

Both examples with no earlier failure are in fact final-digit
replacements of the length-13 failures in the other two rows.
This distinction motivated the [lineage check](lineage.py).

## Census score

Run the [cycle-six replay](../../../CHECKS.md#cycle-six). In
[results.txt](results.txt) each exceptional row gives w, rule or miss,
two depths, the signed orders in natural order on each side, then the
first-failure and internal-zero test flags. Summary rows omit zero
counts. The cross-level check confirmed 1,062,882 signed edges.

| Length | Failing pairs | Correct alerts | False alerts | Missed | First failures caught |
|---|---:|---:|---:|---:|---:|
|7|2|2|0|0|2/2|
|8|0|0|0|0|–|
|9|9|9|0|0|5/5|
|10|0|0|0|0|–|
|11|42|34|0|8|12/12|
|12|12|8|0|4|–|
|13 (test)|210|128|0|82|22/28|

At 13 there are 1,594,323 words, 491,562 ties and 797,161 nonfixed
pairs. Every tie has a tied negative. All 210 failures are again in
122 against 211. Alerting for that prefix alone would give 58,839 false
alarms among 59,049 alerts. The frozen rules give 93 jet, 27 return and
8 depth alerts, with 100% observed precision and 61.0% recall. Of
the 82 misses, 61 end in a zero-sign block and 21 in two units.

The rule caught all 85 failures without a zero and 43 of 125 with
a zero. Among the 28 first failures, ten can be obtained from a
known failure by the final-digit edit. Of the other 18 the forecast
caught 12. On the separately reserved 523,710 pairs with an internal
zero, no leading zero and no earlier failure, the forecast was silent
and missed **all six**. That test gives no evidence of successful
prediction for first failures involving zeros.

## Six misses lead to ten new tests

The six are exactly the following first failures inside the common
prefix 12220220. The suffixes are counted on the 122 side.

| Suffixes | Depth | Delays | Gap |
|---|---:|---|---:|
|11122, 11222, 22111, 22211|972|2484, 2502|18|
|12201, 21102|648|2124, 2130|6|

In the first row the length-11 depth is 324 and $W_0=1458$.
The jet comparison stops at 2430, before either delay is visible.
In the second row the length-11 delays both equal 810, so there
is no previous gap to transport. The strict seed window fails too,
with $W_0=1458=2d+m$. These are two concrete precision barriers.

After scoring, we froze [ten further forecasts](family15.txt) in
`b1a80ab39173a3fcd08c37d5f45698425af510c2` before direct traversal.
Each row gives the target, depth, two delays and rule. All ten matched.

| Change | Pairs | Depth | Delays | Gap | Status |
|---|---:|---:|---|---:|---|
|Zero and fast sign on gap 18|4|1944|6372, 6390|18|Strict transfer seed|
|Zero and fast sign on gap 6|2|1296|4716, 4722|6|Extrapolation beyond the seed test|
|Final-digit replacement on gap 18|4|2916|7452, 7506|54|Empirical application of tripling|

This last test predicts continuations or edits of known failures.
It does not repair the six original misses. The [amplification proof](../amplify/README.md)
requires additional hypotheses for new seeds. No claim is made here
that these four edited examples satisfy them.
