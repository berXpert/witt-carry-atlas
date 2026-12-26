# Why the first twelve digits agree

The 27 pairs actually agree on **exactly thirteen digits**. A small
set of readings explains the exclusion within the 65,536-word family
at K = 26784. No fitted word classifier or list of vulnerable pairs
enters this calculation.

## Three scales of the transfer

The [two-unit transfer](../localization/README.md) takes the form
$A_{j+1}=A_j^3+R_j$, where $R_j$ collects the correction terms.
Three pairs after a length-twelve seed, Frobenius gives

$$
A_3=A_0^{27}+R_0^9+R_1^3+R_2.
$$

Work through the cutoff at the precision of the [holdout](../holdout/README.md).
Over the ternary field each power of three stretches the support by
that factor. Only multiples of 27 can carry the direct seed term.
Away from them, multiples of nine can see the first correction.
Away from multiples of nine, multiples of three can see only the
last two corrections. Later terms can also contribute on earlier
scales, so these projections do not isolate the seed.

Count unordered opposite-flag pairs at Hamming distance at most
three on each projection. Each column includes the preceding column's
coordinates. The row gives the exact length of agreement from the left.

| Common digits | Multiples of 27 | Multiples of 9 | Multiples of 3 | All degrees |
|---:|---:|---:|---:|---:|
| 10 | 87 | 0 | 0 | 0 |
| 11 | 54 | 0 | 0 | 0 |
| 12 | 183 | 3 | 0 | 0 |
| 13 | 138 | 27 | 27 | 27 |

No other row occurs. The direct seed scale alone forces ten digits.
The next scale rules out all 141 earlier splits. Three pairs still
split at digit thirteen, and the next scale rules these out too.
All differences of the final 27 pairs themselves lie on multiples of
27. The other scales matter because they exclude competing pairs.

## A finite certificate

Keep the 37 nonconstant multiples of 27 listed in [the output](results.txt).
There are two separate augmentations of this fixed set.

* Adding **26694, 26721, 26739, 26766** forces twelve digits of agreement
  for any opposite-flag pair at distance at most three. Four additions
  are necessary. For instance 210121221212121122 and 210121221211222111
  agree on all 37 coordinates despite differing at digit twelve.
* Adding **26712, 26736, 26739, 26748, 26766, 26778** instead leaves
  exactly the full 27 pairs with their full supports. Six additions are
  necessary among arbitrary individual coefficient positions for this
  fixed starting set. This bound concerns retaining the same close
  pairs. It does not bound the cost of a repair checksum.

These sets were selected after examining the family. To verify them,
[the program](check.cpp) partitions the 37 positions into four disjoint
strings. A close pair agrees on at least one string. Group by exact
string equality and count each pair at its first agreeing string.
Check full supports for only these 462 pairs. For each of the 435
discarded pairs at projected distance m, an augmentation must hit at
least 4 − m distinct positions of its remaining support. The program
tries every possible next member of an unmet constraint recursively.
No set of five meets all constraints.

This is a finite exclusion proof conditional on the seed data and
transfer. The powers of three motivate the projections. They alone
do not imply the counts or a law at other lengths.

## Reproduction

From the repository root with the length-twelve ghost seeds prepared
as in the holdout, run with assertions enabled.

```sh
g++ -std=c++17 -O3 research/chapter17/prefix/check.cpp -o prefix-check
./prefix-check s12 > prefix-results.txt
diff research/chapter17/prefix/results.txt prefix-results.txt
diff research/chapter17/holdout/pairs.txt prefix-pairs.txt
```

The program also sorts full rows through 26865. Every group sharing
a shorter reading is contiguous, so an opposite-flag collision would
give an adjacent flag change. The first separating degree is 26784.
There are 62,788 different readings there and 62,836 through 26865.
For example, 210212211221121122 and 210212211221121211 have the same
flag and still coincide at the longer window.
