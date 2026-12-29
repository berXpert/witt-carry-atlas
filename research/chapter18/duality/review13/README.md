# D13 · Two ways to remove the separate orientation read

Shared base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`.
[Forecast](prediction.md) `0637eac`. [Checked output](expected.txt).

On [D11's normalized vectors](../review11/README.md) the following
two constructions work in both orientations. Neither reads slot 135.

| Output trits | Distinct slots | How reversal is handled |
|---:|---:|---|
| 7 | 65 | Recover the sign by lookup on ten of the inputs, then apply seven linear forms |
| 8 | 24 | Apply eight linear forms immediately, then square just the last output |

[D12](../review12/README.md) used 71 and 27 slots respectively
including orientation. The seven-trit count remains optimal by
cardinality. The support sizes are upper bounds. The forecast of
fewer than sixty slots for seven was not reached.

Both constructions use joint tangent reduction of projected A and B
at absolute exclusive cuts 2915 and 4859. A slot means a coordinate
of the resulting B vector starting at absolute degree 4184. These
counts concern access after reduction. Normalization still uses the
input jets. Reversing the parameter negates exactly the odd slots.

## Eight direct measurements

Read [even.txt](even.txt) as a sparse matrix with seven columns.
Each line gives a slot index and its row of trits. Unlisted rows are
zero. Multiply the normalized row vector by this matrix over the
ternary field. These seven outputs are invariant because only even
slots participate. They give 894 distinct codes. Append
$$
 (X_{659}-X_{671})^2.
$$
The eighth linear reading changes by sign under reversal. Its square
is the indicator of unequal inputs. This single bit resolves all ties
and gives exactly 1,024 distinct outputs. No table is needed to form
the code. Strictly invariant linear measurements on the whole vector
space could only use even slots, which give at most 1,012 classes
by D11. Here the last output is quadratic.

To find the map, first choose an odd linear form whose square resolves
all pairs agreeing on every even slot. Then run D12's descending
difference search on even slots, reserving candidate codes separately
for the two possible values of the bit. The final check evaluates the
matrix directly, independently of the search.

## Seven outputs using an internal sign lookup

Use [seven.txt](seven.txt) with the same file convention. In the
original orientation form the set of ten-tuples on the slots

```
395 419 443 479 491 509 527 563 653 671
```

over the D11 reference table. All ten are used in the matrix.
The set has 412 elements and is disjoint from its negative. The
[checker](check.py) constructs the dictionary from the regenerated
table. For an input in the promised family, leave its coordinates
unchanged on membership, and negate its odd slots otherwise. Only
the 65 matrix slots are needed. Now apply the matrix. This produces
the same 1,024 codes from either sign.

The search allowed a delayed choice of which slot to use in a block
of the descending D12 construction. The preconditioning step matters.
Feeding both signs directly to this particular matrix gives 1,586
distinct outputs and changes the code on every row upon reversal.
Since 1,586 is below 2,048, some collision must occur between
different classes. Direct decoding from these seven linear readings
alone fails. Existence for another seven-form matrix remains open.

## A support obstruction

At least ten coordinate slots are necessary even with orientation
supplied, by D11's hitting-set exclusion. Moreover D11's specific
optimal ten slots

```
485 569 632 638 650 653 665 668 671 674
```

realize **all 59,049 possible differences** between projected rows
including zero. Hence any linear map on these slots of rank below ten
kills some nonzero realized difference. Even nine linear outputs on
these ten slots cannot separate the oriented table. A decoder cannot
undo that collision. This obstruction is specific to that support.
The search over other ten-slot supports was stopped without a general
exclusion. The resulting oriented seven-form support bounds are 10
through 65.

## Replay and scope

Run `bash replay.sh` with C++17, GMP, pkg-config, Python 3 and NumPy,
or supply the absolute path of a complete D6 rows file. The checker
can also run as `python3 check.py /path/to/X.npy` on D11's table.
It checks both signs explicitly, the dictionary and all ordered
differences on the stated support. The interpretation as predictive
classes relies on D10–D11 for four thirteen-unit suffixes with
arbitrary initial zeros. These finite checks do not cover interior
zeros or other word families and are independent of Lean.
