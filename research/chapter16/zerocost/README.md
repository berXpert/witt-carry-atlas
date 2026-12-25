# Cost of reversal failure when zeros are allowed

Base `9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d`. Finite census and a
prospective test on two selected branches. Use the [line model](../cost/README.md)
with a single two-valued basis output on the right. A word is positive
if at least one orientation is tied and its signed orders disagree with
the reversed mirror pair. First failure additionally requires that no
proper prefix failed. Complementing either Boolean label preserves cost
by a permutation of the output basis.

## Full inputs through thirteen

| Length | Failures | With zeros | Cost, all inputs | Cost, zero-free inputs | First failures with zeros |
|---|---:|---:|---:|---:|---:|
| 7 | 4 | 0 | 10.50978 | 9.92481 | 0 |
| 9 | 18 | 4 | 17.59842 | 16.52803 | 0 |
| 11 | 84 | 30 | 24.74235 | 23.15738 | 0 |
| 12 | 24 | 24 | 16.09474 | 0 | 0 |
| 13 | 420 | 250 | 34.13466 | 30.07625 | 12 |

Both orientations are counted. Unlisted positive lengths through 13
have no failures. At length 13 the highest full rank is 20 after digit
nine. Requiring a zero as well as failure reduces that rank to 16 and
cost to 33.60628. This is a conjunction on the full ternary domain.
Restricting the inputs to words with at least one zero would destroy
the product structure of the input sites.

**Length twelve admits a short description.** The census gives precisely
the words `1222u1120v0s` with u and s nonzero and v arbitrary, and
their digitwise negatives. These are all repeats. At cuts one through
seven two disjoint positive suffix sets occur, distinguished by digit
eight. An empty set occurs too, so the one-hot rank is three. At cuts
eight through twelve both orientations share one nonempty suffix set
and the empty alternative, giving rank two. Hence the exact cost is
$7\log_2 3+5$. Even-length exclusion applies only in the zero-free case.

[Output](costs.txt) lists input length, task, positive count, ranks and
cost. The suffix `-unit` restricts to the two nonzero choices at each
site. The suffix `-zero` uses the conjunction above. Rows `fixed-i`
pin digit i to zero and remove that input site, closing the spacing.
Only nonempty positive slices are listed. At a cut, two indicator
columns per suffix span the constant and the positive indicators.
[Replay](census.py) uses these columns, collapses repeated empty rows
and eliminates over the ternary field.

## Four more digits on two branches

We took the first length-13 zero-containing onset in each of two depth
classes (972 and 648) in the [previous census](../predict/results.txt).
We tested all 81 ternary four-digit continuations of each root against
its negative. Only the four new sites count toward the costs below.
This tests returns of failure, not first occurrences.

The [predictions](forecast-20261225.txt) were generated and hashed in
scratch on 2026-12-25 at 23:43:39 UTC before running the new endpoint
calculation. [SHA-256](forecast.sha256) is a local record, without an
external timestamp. The roots and their two-digit continuations were
known from earlier work. No claim of a globally unseen sample is made.

The forecast carries forward only length-15 failures. Following the
[branch rule](../tree/README.md), append 0a to those, or aa when
the predicted delays still differ after capping at eight times depth.
Here a is the fast digit at length 15. This gives `0201`, `2201`,
`2211` on the first branch and `0201` on the second.

| Root | Predicted positives | Actual positives | Predicted ranks | Actual ranks | Predicted cost | Actual cost |
|---|---:|---:|---|---|---:|---:|
| 1222022011122 | 3 | 10 | 3,3,2,2 | 3,5,3,2 | 5.16993 | 6.49185 |
| 1222022012201 | 1 | 7 | 2,2,2,2 | 3,3,3,2 | 4.00000 | 5.75489 |

All four predicted positives occurred, with **13 misses**. Twelve misses
came through prefixes off tie on both sides at length 15. The remaining
miss, `0122` on the first root, came through a symmetric tie. Thus
restricting prediction to active failures at the midpoint missed most
returns. [Scores](scores.txt) give suffix, prediction, observation and
the two signed pairs in their own order for every positive or alert.

## Reproduction

Run from this directory, using the earlier atlas1 to atlas13 files in
the specified directory. The endpoint recomputation uses GMP, OpenMP
and [the residual traversal](../states/direct.cpp) with a 40,000-term
cutoff. It reads both orientations at lengths 15 and 17. Every reported
order is witnessed. [Rows](orders.txt) contain word, d, e, plus and
minus child orders.

```sh
python3 census.py /tmp | diff -u costs.txt -
python3 freeze.py | diff -u forecast-20261225.txt -
python3 score.py | diff -u scores.txt -
python3 measure.py | diff -u orders.txt -
```
