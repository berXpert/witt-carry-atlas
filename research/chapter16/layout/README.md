# 16.58 · Where should the readings go?

Base `ae76a13c89fe4a5078f43c75cd9e37546a0192fa` · [Replay](../../../CHECKS.md#cycle-fifteen)
· [Placement proof](placement.md) · [All assignment summary](report.txt)

**With ten ternary digits, two distinct sites can match the best
single site.** Put readings 1–4 at site 4 and readings 5–10 at site 5.
Both groups together attain the lower bound of 33.33646. An equal
split has a small positive penalty if the sites must be distinct.
Forcing both sites to the outer ends has a much larger effect.

## Define the answer before measuring it

Use [the Chapter 15 readings](../../chapter15/README.md) on all 59,049
words. The digits sit at positions 1 through 10 in Atlas order.
The two sites are integers $0\le l\le r\le11$, so an output may
share an input site. The pairwise wires and local linear maps are those
of the [exact line model](../cost/README.md). A wire of dimension d
and length L costs $L\log_2 d$. The cost sums over all wires. No
assumption about the distribution of words is involved.

For a fixed choice of readings L and its complement R the requested
tensor on each input is
$$
(1,f_L)\otimes(1,f_R).
$$
Fixing the other index at the constant coordinate recovers either
block. Together they recover the word. This representation also
contains cross products. Both blocks remain in the tensor even when
located together. The [raw product](../product/README.md) loses
information. In the 5+5 example 485 words give the zero tensor.

This is a tensor realization task. It does not describe physical
receivers with independent copies of an input or a network protocol.
The term “both” in the tables requests the full augmented vector
at each site. The disjoint split only requires joint recovery.

## Same five-plus-five output, different locations

| Sites of readings 1–5 and 6–10 | Cost |
|---|---:|
| 11 and 11 | 54.26149 |
| 0 and 0 | 52.44510 |
| 0 and 11 | 49.83446 |
| 5 and 6 | 33.90965 |
| 5 and 5 | 33.33646 |

The change from sites (5,5) to (5,6) affects just the interval between
5 and 6. Its rank rises from 82 to 122, costing
$\log_2(122/82)=0.57319$ extra. The other intervals are unchanged.
The best equal split puts the first five readings on the left.

## All assignments at length ten

We checked all 1,022 nonempty proper choices for the left group,
including every one of the 252 balanced choices. Per assignment we
compared 12 colocated positions and 66 ordered distinct positions,
for 79,716 layouts. All minima and ties use integer products of ranks.
Across assignments the requested cross products can change. Each
within-assignment comparison holds the output fixed.

| Left readings | Right readings | Best distinct sites (one example) | Cost |
|---|---|---|---:|
| 1 | 2–10 | 1, 5 | 33.33646 |
| 1–4 | 5–10 | 4, 5 | 33.33646 |
| 1–5 | 6–10 | 5, 6 | 33.90965 |
| 1–6 | 7–10 | 5, 6 | 33.90965 |
| All | All | 5, 6 | 39.55432 |

The last row is a separate duplication experiment. With both copies
together at site 5 it costs 37.62, and at opposite ends it costs 69.50.

- **15 assignments** attain the global minimum at distinct sites.
  Their left groups are precisely the nonempty subsets of readings 1–4.
- For **16 assignments** the best distinct-site cost equals that
  assignment's best colocated cost. The extra tie is readings 1–9
  on the left, at a higher cost of 34.84963.
- For the other **1,006** the best colocated arrangement is cheaper.
  No assignment beats its own best colocated arrangement by separating.
- With sites fixed at 0 and 11, the unique cheapest assignment for each
  group size k sends the first k readings left. This is finite evidence.

The previous [cycle fourteen](../central/README.md) placed one unaugmented
numeric vector at site 11, costing 43.26702. Adding the constant raises
that to 43.40452. The 5+5 product at site 11 costs more because it also
specifies products of readings. The placement effect is measured by
comparing rows for the **same** representation.

## Reproduction data

[Profiles](profiles.txt) list n, encoding, left indices (or single/both),
then rank products for all-right, all-left and opposite ends, the
minimum colocated product and both positions, the minimum separated
product and both positions, then R,S,T rank vectors as defined in
[the proof](placement.md). Each cost is the base-two logarithm of its
product. A denotes reading 10 in the [sweep](sweep.py).
[Verification](verify.py) reconstructs four ten-digit cases by block
matrices and a second ternary elimination method. The measurements
share the cycle-fourteen coefficient tables.
