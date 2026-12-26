# 16.69 · How many readings fit before wire cost rises?

Base `b4f6cbac177023c5954cd40e5bbdce5dbcb5ed7b`.
[Proof](proof.md) · [Replay](check.py) · [Degree lists and witnesses](results.txt)

**At six bits, 75 readings fit. A 76th forces a larger wire.**
The 75 survive any five known erasures. At ten bits, 1,081 readings
fit, but their protection is weaker than at nine bits.

## The experiment

Keep every Chapter 15 pivot and allow any other distinct nonconstant
ordinary coefficient degree. Distinct degrees count separately even
if the corresponding functions agree. Use all binary words, digits
at sites 1 to m in order, and one augmented numeric vector at a freely
chosen integer site 0 to m+1. Wires have [linear line cost](../cost/README.md).
Local computation and output size are uncharged. We measure the cost
of producing the intact vector. Known erasures refer to losing output
entries afterwards. They do not model broken internal wires.

For each row the baseline is the cheapest placement of the m pivots.
K is the largest possible number of readings at that cost. Every
intermediate count is attained by taking a subset containing the pivots.
The table reports **rank products**. Take log base two for wire cost.
The last column minimizes over all sets of size K+1 retaining the pivots
and over all sites.

| Bits | Best site | Informative degrees | K | Extra | Erasures at K | Baseline product | Product at K+1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 25 | 19 | 15 | 3 | 12 | 16 |
| 5 | 3 | 56 | 42 | 37 | 5 | 48 | 64 |
| 6 | 3 | 120 | 75 | 69 | 5 | 240 | 288 |
| 7 | 4 | 247 | 156 | 149 | 13 | 1,920 | 2,304 |
| 8 | 4 | 501 | 282 | 274 | 13 | 17,280 | 19,200 |
| 9 | 5 | 1,013 | 572 | 563 | 30 | 276,480 | 307,200 |
| 10 | 5 | 2,036 | 1,081 | 1,071 | 25 | 4,700,160 | 4,976,640 |

The first increase can occur much earlier with a poor choice of degrees.
At six bits a single extra reading at degree 24 already forces the jump.
The 75 compatible degrees are 44 and 47–120.


## Reading count, dimension and protection

At ten bits those 1,081 readings with the constant span **544** dimensions.
The restrictive pair is 0001000000 and 0001000001 (indices 64 and 65).
Only 26 readings distinguish them. Losing those 26 destroys recovery.
At nine bits a closest pair has indices 448 and 449 and distance 31.
The last bit has more witnesses of a change on the worst
prefix at nine than at ten, counting ordinary positions. Every pair
is checked, including pairs differing earlier. Distance minus one is
the exact erasure tolerance. No subset of the compatible readings can
improve that distance.

[Chapter 15's protected schedules](../../chapter15/sixbit/README.md)
use 9, 11, 13, 15 and 17 readings for lengths six through ten. They
can replace pivots. Their intact vectors and all 65 individual deletion
cases match the pivot minimum. For seven bits the pivot and protected
rank products at the right endpoint are 442,368 and 2,064,384.
At their best site both are 1,920. Location matters even when recovery
is identical. We have not optimized the baseline over all replacement
codes.

## Reproduction

Run `python3 check.py 10 | diff -u results.txt -` from this directory
with assertions enabled. The packed integer ghost calculation uses
48-bit lanes. Squaring congruent integers or polynomials modulo a
positive power of two gains at least one binary digit of precision.
Thus a coordinate known modulo two suffices after h squarings and
division by 2^h. Lane widths bound each convolution. A per-lane multiple
of a higher power of two prevents borrows during subtraction. Every
ghost division is checked. Through seven digits the script also compares
all entries with the integral Chapter 15 generator. The final-bit
identity is tested on every degree and input pair through ten digits.

The globally affine count in the output requires the final-bit flip to
be independent of the entire prefix. The larger K permits dependence
on digits already on the output side of the central cut.
