# 16.64 · Seven digits and any number of output sites

In the [line model](../layout/placement.md), partition the readings
into nonempty blocks. Each block has a leading constant one and the
requested output is their tensor product. Any block may share a site
with another block or a digit. Keep input order fixed. At seven digits
the exact minimum with free sites is

$$
\log_2(3\cdot9\cdot27\cdot10\cdot4\cdot2)=15.831703\ldots
$$

This allows co-location. The same minimum is attainable at three
distinct sites. No partition or placement can exploit the rank 26 of
the seventh reading to save wire cost.

## Proof of the missing lower bound

At every other cut the [last reading](../late/README.md) already
certifies the required bound. At cut three write F and G for readings
seven and six as 27 by 81 matrices. The [finite check](check.py) gives
rank 26 for F, rank 27 on adjoining a constant row, rank 27 for
[F G], and rank 10 for G. Fix unused indices at their constant entry.

* If F is on the left, take its rows and a constant row.
* If both readings are on the right, take [F G]. The two readings
  can be selected separately even if they belong to different blocks.
* If F is on the right and G on the left, select rows with all left
  output indices constant. Their span has dimension at least 26 by
  projection onto F. Project those same rows onto the all-constant
  right output. Only constant suffix functions appear. A row selecting
  G gives a nonconstant suffix function for some prefix, since G has
  rank greater than one. It adds at least one dimension.

Thus 27 is necessary in every case. The argument uses ordinary
submatrices of the prescribed output. It never adds a reading across
a wire for free.

## Matching upper bound and distances

For any length place the block containing all readings numbered
$b=\lceil n/2\rceil$ through n at b. Place each other block no earlier
than its largest reading index and no later than b. Before b every
output already on the left just multiplies each prefix row by a scalar.
After b all but the final block still do so. The last block spans at
most the functions of the suffix excluding the last digit, plus that
digit. This proves the same upper profile as for two blocks. The
argument allows a single block as well. At seven the matching lower
profile is (1,3,9,27,10,4,2,1). Since the inequalities hold separately,
any positive interval lengths give the same optimal placements among
these constructions, with cost the weighted sum of log ranks.

[Replay](results.txt) checks sites 1,3,4 with blocks 1 / 23 / 4567
and sites 1,4,5 with 1 / 234 / 567890 (0 denotes reading ten).
The ten-digit cost is 33.33646. With sites instead fixed at 0,4,8
the unique optimum among all 1,806 ordered nonempty partitions at
seven is 1 / 23456 / 7. The rank product is 379,080. The same winner
survives making interval 3 or interval 4 five times as long, tested
separately. This fixed-site comparison is finite.
