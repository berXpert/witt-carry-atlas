# How much redundancy survives a longer window?

Fix the 65,536 length-eighteen words starting in 120 or 210 with unit
digits thereafter. Read all coefficients from 2 through K over the
ternary field. Protect the zero versus nonzero residue flag against
three known erasures anywhere, including appended symbols.

## Signs at the first cutoff

The [digit calculation](../suffix4/README.md) gives eight supports.
A repeated linear check must meet every one. The disjoint singleton
and two pairs force at least three positions. For each minimum triple
the [signed replay](check.py) fixes the first coefficient to 1 by
rescaling, tries every other nonzero coefficient and tests each dot
product against the actual differences. Here * means either sign.

| Degrees in order | All working weights up to scaling |
|---|---|
| 26244, 26406, 26784 | 1, *, −1 |
| 26406, 26568, 26784 | 1, −1, * |
| 26568, 26649, 26784 | 1, *, * |

The first alternative can cancel on {26244,26730,26784}, the second
on {26406,26487,26568}. Only the third works with arbitrary nonzero
weights. For example 120111212211211212 and 120111212211221121 first
differ at 26784. The singleton forces a contribution there even when
a checksum is allowed to use other degrees.

## Freeze the sum and advance K

Hold the original three degrees fixed. Every close opposite-flag pair at
a later cutoff was close at 26784, since extending a row cannot decrease
distance. Recompute the 42 endpoint rows from the twelve-digit seeds
and retain the first four differences of each pair. The [prefix
certificate](../prefix/README.md) supplies completeness at the start.
This continuation of the same sample tests cost and minimality.
Persistence of the checksum itself follows from monotonicity.

| Inclusive K | Distances 1, 2, 3 (counts) | Minimum appended symbols | Smallest support of one repeated linear check |
|---|---|---:|---:|
| 26784–26810 | 4, 9, 14 | 3 | 3 |
| 26811–26837 | 2, 4, 12 | 3 | 3 |
| 26838–26855 | 0, 2, 10 | 2 | 2 |
| 26856–26864 | 0, 0, 2 | 1 | 1 |
| 26865 onward | 0, 0, 0 | 0 | 0 |

For shortest opposite distance m ≤ 3, fewer than 4 − m new symbols
leave a pair at distance at most three, even with nonlinear checks.
Each copy of the original sum adds one to every surviving distance.
Thus the lower bound is attained. The check map has rank one until
the last line, then zero. At 26838 one can use the sum at 26568 and
26784. At 26856 one can simply repeat 26784. See the [complete list
of minimum supports and witnesses](results.txt).

## Buying new arithmetic readings instead

Keep the base fixed through 26784. Allow distinct later coefficients
as extra symbols, each subject to loss. Through 26865 only four new
degrees separate any of the 27 pairs. All four are necessary and
sufficient. The singleton pairs starting in 120 need 26811, 26838
and 26856. Those starting in 210 need 26838, 26856 and 26865.

For exactly three fresh readings each must separate all four singleton
pairs. Intersect their later supports, enumerate triples by increasing
last degree and test the remaining pairs for distance at least four.
The earliest possible last degree is **26895**. One optimal triple is
**26838, 26856, 26895**. This gives a choice between three stored
copies of a sum at the first cutoff and three new arithmetic readings
with a later endpoint. Neither cost measures the work of generating
the coefficients.
