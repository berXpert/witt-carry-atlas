# Returns after a quiet midpoint

**Cycle eighteen correction.** The frozen forecast below records the
original rule. For prediction beyond that panel, the [conditional
formulas](../multipliers/README.md) require strict inequalities and
additional hypotheses. Applying the long rule at equality fails,
including at `1011001`.

Base `b4f6cbac177023c5954cd40e5bbdce5dbcb5ed7b`.
The [pilot](../zerocost/README.md) missed 13 returns, 12 through
off-tie midpoints and one through an equal tie. We retained the old
positive suffixes and added exactly those misses to two templates.

## First holdout

The [census](../predict/results.txt) has 28 first-failure representatives
at length 13. Of the six with zeros, two supplied the pilot templates.
We took the other four and four selected zero-free representatives with
four distinct pairs of delays. Each root gets all 81 four-digit ternary
continuations. Compare signed orders to the reversed mirror pair. A
failure requires a tie on at least one side and unequal pairs after
reversal. The 648 trials predict a **return at length 17**. None can
be first failures. Each mirror pair counts once.

The [file](frozen.txt) was generated and hashed locally at 2026-12-26
00:01:55 UTC before measuring these endpoints. The [digests](frozen.sha256)
are local records. Midpoints were known. The roots were held out from
the two pilot templates but include closely related families. This is
a selected test, with no guarantee of global novelty.

Orient the suffix so digit 2 is faster at the root. Exchange 1 and 2
throughout the suffix if necessary. Let m be the representative's
delayed order and d its depth. Predict positive on the following lists
and negative elsewhere.

| Condition | Old list | Additional positive list |
|---|---|---|
| m below 3d | 0201, 2201, 2211 | 0122, 1001, 1002, 1111, 1122, 1211, 1222 |
| m at least 3d | 0201 | 1001, 1002, 1011, 1012, 1021, 1022 |

Only one held-out root uses the second row. The old lists agree with
the restricted pilot rule here. The frozen columns are word, new label,
old label.

| State after two digits | Trials | Actual returns | Old hits | New hits |
|---|---:|---:|---:|---:|
| Failure | 135 | 22 | 22 | 22 |
| Equal tie | 153 | 7 | 0 | 7 |
| Off tie | 360 | 48 | 0 | 48 |
| Total | 648 | 77 | 22 | 77 |

Neither model raised a false alarm. All 37 returns on zero-bearing
roots and 40 on zero-free roots were found. With each root fixed and
the four suffix digits at consecutive sites, the observed line cost
is 6.49185 for the first template and 5.75489 for the second. The old
lists cost 5.16993 and 4.00000. [Scores](results.txt) show counts in
TP, FP, FN, TN order, and costs in new, old, observed order. Listed
suffixes are in the original orientation.

## Second holdout

After inspecting the first batch we fit sorted child-order formulas
on its 77 positives. For each side use its own d and m. The suffix
is normalized once using the representative's fast sign. These
formulas matched all 77 positives retrospectively.

| Normalized suffix | Condition | Smaller | Larger |
|---|---|---:|---:|
| 0201 | both | 8d | 12d + m |
| 0122 | m below 3d | 12d | 14d + m |
| 2201 | m below 3d | 12d | 17d + m |
| 2211 | m below 3d | 18d | 20d + m |
| 1001, 1002 | m below 3d | 4m | 5m |
| 1111, 1122, 1211, 1222 | m below 3d | 18d | 15d + 3m |
| 1001, 1002 | m at least 3d | 12d | 6d + 3m |
| 1011, 1012, 1021, 1022 | m at least 3d | 18d | 9d + 3m |

The [second forecast](extra-frozen.txt) covers all 18 remaining
zero-free onset roots. It was generated and hashed at 2026-12-26
00:03:30 UTC before this second traversal. The four columns after the
word are sorted orders on the representative followed by its mirror.
Four zeros predict no failure and make no numerical claim. None of
these 18 roots uses the second regime.

The second batch matched **all 1,458 labels and all 180 positive
sorted-order predictions on both sides**. Of the 180 returns, 108
passed through an off-tie midpoint, 18 through a symmetric tie and
54 through an earlier failure. The first two categories alone account
for 70 percent of returns. The signed difference in the larger order
is predicted to be the original difference multiplied by 1, 3 or 5.
The signed difference in the smaller order can also become nonzero
on 1001 and 1002.

As an additional retrospective check, all 11 failure roots of lengths
seven and nine matched on the 891 four-digit extensions in the older
census. All 104 positives matched both sorted pairs. See [numerical
checks](affine.txt). The flag after each earlier word records whether
it was itself a first failure. These are finite observations. They
leave the exact domain of the formulas open, particularly since all
18 second-batch roots have the same depth and share ancestry.

## Reproduction

Run from this directory. Both panels use the [Atlas direct traversal](../states/direct.cpp)
with cutoff 60,000, calculating prefix depth, difference order and
the two signed child orders. All are witnessed below the cutoff.
The C++ build uses OpenMP and GMP. The measured panels include both
orientations at lengths 15 and 17.

```sh
sha256sum -c frozen.sha256
python3 forecast.py | diff -u frozen.txt -
python3 extra.py | diff -u extra-frozen.txt -
python3 score.py | diff -u results.txt -
python3 affine.py | diff -u affine.txt -
python3 measure.py | diff -u panel.txt -
python3 measure.py --extra | diff -u extra-panel.txt -
```
