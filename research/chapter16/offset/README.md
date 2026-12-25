# Reading the conserved offset directly

Base `fd070d9cba0c95cb8950c2cf7cf15c49816150ad`. For any tie let
p and q be the orders of the two signed children. We study the integer

$$
c=4d-m=2\min(p,q)-\max(p,q).
$$

Only the [transfer hypotheses](../transfer/README.md) guarantee conservation
under the specified blocks. The measurement problem makes sense on every tie.

**First moment.** A single word with known orders needs no extra readings.
For mixtures the ternary weighted first moment also follows from signed
marginal totals alone. Indeed $c\equiv-p-q\pmod 3$. This general identity
does not recover the entire histogram of integer offsets.

## One word without order information

At a chosen degree read both signed child coefficients. For each fixed
length we distinguish words of unequal integer offset. Enumeration includes
all ties. K is the first sufficient final degree for consecutive readings
from zero. The smallest sparse subsets of this window have sizes 4, 4, 5.

| Length | Ties | K | One optimal set | Forced degrees |
|---|---:|---:|---|---|
|5|86|42|12,33,36,42|36,42|
|6|194|42|32,36,40,42|36,40,42|
|7|714|135|66,108,126,132,135|126,132,135|

At seven digits, words 1222211 and 2111111 agree through degree 134 but
have offsets 75 and 81. For minimality, removing any forced degree from
the full window leaves a collision. For each remaining pair of unequal
offsets still colliding on forced readings, collect all distinguishing
degrees. Delete redundant supersets and exhaust extra subsets in increasing
cardinality until every such set is hit. This is a lookup problem. A linear
decoder for arbitrary mixtures is a separate requirement.

## Mixtures with known signed marginals

Give every tie word an arbitrary weight in the ternary field. Recover the
total weight on each exact integer offset. Compare the column ranks of
signed marginals M, M augmented by offset indicators, M augmented by
unordered pair indicators, and the full directed pair indicators.

| Length | M | + offset | + unordered | Directed |
|---:|---:|---:|---:|---:|
|5|39|39|39|40|
|6|51|52|52|54|
|7|111|122|122|134|
|8|141|160|160|180|
|9|267|319|328|390|

Each column space lies in the next since the offset is symmetric. Thus
from lengths five through eight recovering the offset histogram is
equivalent, given marginals, to recovering the unordered pair totals.
At nine the offset loses nine dimensions. Here is an integer witness.
Each row represents one word in each group.

| Left | (p,q) | c | Right | (p,q) | c |
|---|---|---:|---|---|---:|
|220200121|(120,140)|100|022022202|(120,162)|78|
|021210202|(112,162)|62|020220202|(104,108)|100|
|202202002|(104,130)|78|021010122|(96,130)|62|
|222002102|(96,108)|84|212102002|(112,140)|84|

Both groups have identical p, q and offset histograms, yet the eight
unordered pairs are all different.

## Sparse weighted decoding

As in the [sparse experiment](../sparse/README.md), one degree buys both
signs. Indicators measure weighted coefficient histograms and numeric
readings measure weighted sums. Use the same simultaneous right-hand-side
elimination, replacing the joint target by the span of M and offset
indicators. Each minimum here is restricted to the first sufficient window.

| Length | Indicators K | Minimum | Numeric K | Minimum |
|---|---:|---:|---:|---:|
|5|none|0|none|0|
|6|24|10|82|66|
|7|164|151|313|302|

At six digits take degrees 10 through 24 except 11,12,13,16,23 for
indicators. For numeric take 10 through 82 except 11,12,15,37,46,50,63.
At seven the earlier joint recovery schedules remain optimal for this
weaker target in the same windows.

Run `python3 research/chapter16/offset/check.py` from the repository root
with assertions on. The script regenerates lengths five through seven,
computes the last two ranks from cached distinct edges of the earlier
[symmetry scan](../symmetry/README.md), and independently recomputes the
eight witness words with targeted ghosts. Repeated identical rows do not
affect those ranks. Add `--full` to regenerate the two cached edge sets.
These are finite checks. No unrestricted sparse minimum is asserted.
