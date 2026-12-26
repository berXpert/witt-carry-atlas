# Cancellation from a truncated parent response

Base 50a886d884361ef3f7a5b01b894d930fa70d2cd4. Exhaustive ternary
measurements, including leading zeros. Read the coefficients of U(w)
at degrees **2 through K inclusive**, with no order information supplied.
All entries below are least K, so the number of coefficients is K−1.
The [two-child measurement problem](../readings/README.md) uses
different observations and prior information.

For signed child orders p and q (positive child first), the tie flag is
1 when p differs from q and 0 otherwise. The sign is +1 when p exceeds
q, −1 when q exceeds p and zero otherwise. Its square is the tie flag.
The pair is the ordered label (p,q), keeping integer orders distinct.

## One unknown word

Allow any function of the readings. The last column requires identifying
the input exactly.

| Length | Tie | Sign | Pair | Word |
|---:|---:|---:|---:|---:|
|1|3|3|3|3|
|2|5|5|5|8|
|3|9|9|9|10|
|4|11|11|13|17|
|5|29|31|31|31|
|6|34|34|41|49|
|7|83|93|93|93|
|8|104|114|117|147|
|9|253|279|279|290|
|10|328|342|361|452|

At length ten all four thresholds separate. The words 2102221212 and
2102112121 agree through degree 327 on this interval. Their orders are
(486,432) and (432,432), respectively. At degree 328 every collision
has a common tie flag. Even degree 451 leaves 2111222121 and 2111222111
indistinguishable, both with pair (486,486).

## Arbitrary ternary weights

Each coefficient now gives its weighted sum. Recover the weighted flag,
the weighted sign, the full histogram of pair labels, or every word
weight. The affine variant adds the total weight as a free reading.

| Length | Linear tie | Sign | Pair | Word | Affine tie | Sign | Pair | Word |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|4|3|4|4|3|3|3|3|
|2|13|7|13|13|7|7|10|10|
|3|26|24|28|28|26|24|28|28|
|4|80|82|82|82|80|81|81|81|
|5|245|245|245|245|243|240|243|243|
|6|730|730|730|730|730|730|730|730|
|7|2187|2187|2190|2190|2187|2187|2187|2187|

The pair histogram costs as much as all weights throughout this panel.
The sign can cost less than its square because squaring a weighted sum
does not give the weighted sum of squares. Even arbitrary postprocessing
cannot improve a linear aggregate threshold. Outside the reading span,
some weight vector invisible to the readings changes the target.

## Certificates

For a single word sort coefficient rows lexicographically starting at
degree two. Every prefix class is contiguous, so its label is constant
exactly when no adjacent pair inside it changes label. Maximize the
first differing degree over adjacent rows with different labels.

For weights insert coefficient columns in order into a ternary echelon
basis, keeping the insertion degree of every pivot. Each prefix spans
exactly the basis elements inserted so far. Reducing a target against
the completed basis therefore gives its least endpoint as the largest
pivot degree used. For the histogram take the maximum over all label
indicators.

Run `python3 research/chapter16/truncate/check.py /tmp` using atlas1
through atlas10 from [the census](../ancestry/README.md), g++ and GMP.
The [replay](check.py) temporarily adapts the census to output parent
rows in order. It uses complete rows through length seven, then 512
coefficients, checking that every row separates within this range.
[Output](results.txt) uses the column order tie, sign, pair, word.
No extrapolation to longer inputs is assumed.
