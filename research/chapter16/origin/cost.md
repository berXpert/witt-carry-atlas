# Computing the event and protecting the readings

For the exact ternary tensor with one digit per site and a terminal
output, compare computing the scalar cancellation flag directly
with producing numeric readings that determine it by a possibly
nonlinear decoder. Put the first j digits one unit away from all
other inputs and output. The exact two-site cost is the logarithm
base two of the j-cut rank. These tasks have different output tensors.

| Eleven digits | Direct flag rank | [2,757] reading rank, even after one deletion |
|---|---:|---:|
| First five across the cut | 21 | 243 |
| First six across the cut | 21 | 729 |

At the six-digit boundary the costs are about 4.39 and 9.51.
The [cycle 22 certificates](../guard/README.md) also apply to the
protected reading schedules. On the unit line, summing log ranks
gives 31.5863 for the eleven-digit flag and 104.6075 for the
full polynomial. At twelve digits these costs are 36.3236 and
123.6271 respectively. See [exact ranks](ranks.txt) from [direct
elimination](measure.py) and the [line model](../cost/README.md).
A scalar flag has no erasure protection built into this comparison.

## Five digits without a starting window

**The ordinary minimum for the flag is exactly five.** On 243 words
there are 86 positive and 157 negative cases. [Exhaustion](exclude.cpp)
tests the 13,502 cross-label pairs over degrees 1 through 716,
checking that the remaining slots are constant. For each increasing
triple, intersect the sets of possible higher fourth degrees over
all pairs still unresolved. No four-degree set works. Padding excludes
smaller sets as well. The five [Chapter 15 pivots](../../chapter15/erasure/README.md)
identify all words and attain the lower bound.

This first gave one-erasure bounds of six to eight. The [Cycle 26
exclusion](../erasure26/README.md) raises the lower bound to seven.
Deleting one degree must still leave five. The known eight-degree
word schedule works for the flag. The [control](controls.txt)
also tests a seven-degree candidate from a local search. It identifies
every word before deletion but leaves fourteen cross-label pairs
at distance one. This candidate is not an exclusion of seven.
The question of a strict saving over word protection at five digits
remains open.

[Replay](../../../CHECKS.md#cycle-twenty-three)
