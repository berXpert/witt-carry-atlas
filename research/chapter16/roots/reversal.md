# Where 122 and 211 enter the high branches

[Digitwise negation](../ancestry/README.md) exchanges every 1 and 2
and leaves zeros fixed. Compare the two child orders at a tie with the
reversed child orders at its negative. All 65 exceptions through twelve
and [210 more at thirteen](../predict/README.md) start with 122 versus
211. Those prefixes themselves pass, with (12,15) versus (15,12).
Necessity beyond this exhaustive range is still open. Selected longer
[families](../tree/README.md) show how failures continue.

High stems arise even at 101 and 102. So the prefixes do not explain
the existence of high stems. They enter when we ask whether the
**size** of a high response is preserved under negating the whole word.

## An inherited difference can become invisible

Take a pair of negated ties of the same depth r with opposite delayed
signs. Assume both meet the [depth law](../balance/proof.md) including
$6r<f,g<8r$. Compare the same branch choice on both sides.

| Extension | Child orders, sorted | High order | Difference inherited |
|---|---|---|---|
| Zero then fast | $4r,f$ | $8r+f$ | Difference of f |
| Zero then delayed | $4r,6r$ | $8r+g$ | Difference of g |

Indeed the new delayed sign is the appended sign. Repeating it after
the fast extension gives F by definition. Repeating it after the
delayed extension gives the exact order $6r$ by the
[repeat coefficient](../exchange7/README.md). Apply the depth law.
The other response has order $14r$ on both sides, so **the first
switch of branch choice erases the inherited difference**. Repeating
the same choice preserves the absolute gap indefinitely under the
hypotheses, while doubling the depth at each step.

For 1222111 and 2111222 the depth is 54, the sorted child orders are
(108,141) and (108,145), and f and g coincide within each word at
357 versus 361. Thus the four-degree gap has two continuations.

| Negated pair | Sorted child orders | High orders |
|---|---|---|
| 122211101 and 211122202 | (216,357) and (216,361) | F 789 and 793 |
| 122211102 and 211122201 | both (216,324) | G 789 and 793 |

The second branch passes the original reversal test while retaining
the same discrepancy in its companion response. This accounts for
the difference between a restored child symmetry and a restored
response symmetry.

## Census

Count negated pairs once. The first column of counts includes all
ties. The last two include only high stems and compare high orders.

| Length | Child reversal failures | F gaps | G gaps |
|---|---:|---:|---:|
| 1–6 | 0 | 0 | 0 |
| 7 | 2 | 0 | 0 |
| 8 | 0 | 0 | 0 |
| 9 | 9 | 2 | 2 |
| 10 | 0 | 0 | 0 |
| 11 | 42 | 9 | 9 |
| 12 | 12 | 0 | 0 |

All 22 high-order gaps start with 122 versus 211. In particular
none of the twelve reversal failures at length twelve is a high-order
gap. The [script](check.py) uses atlas child orders, the equal-order
root results at nine and ten from [the previous census](../mirror7/README.md)
and the transfer for generated companions. It checks equal depth and
opposite delayed signs on the parents through ten. At eleven equal
parent depth already fails for some pairs, so the next step must
separate changes in depth from changes in excess. The 3,660 mismatches
at twelve concern the last sign only, a different comparison.

## First comparison across cuts

Use two scalar indicators on all ternary words. The first marks either
member of a failed reversal pair. The second marks either member of a
high-order gap pair, combining F and G. Both are zero outside their
respective sets. Flatten after each digit in turn, with prefixes on
rows and suffixes on columns, over the ternary field.

| Length | Reversal ranks | High-order gap ranks |
|---|---|---|
| 9 | 2,2,2,4,4,6,6,2 | 2,2,2,2,2,2,1,1 |
| 11 | 2,2,2,4,4,8,10,9,6,2 | 2,2,2,4,4,6,6,3,2,2 |

At nine, the gap support consists of the four original words of length
seven times the two suffixes 01 and 02. This product explains both
final ranks of one. At eleven, a change of branch can erase a gap.
Both final ranks rise to two. These are exact finite ranks of scalar
flags. A general comparison and the cost of computing the orders
themselves remain separate questions.
