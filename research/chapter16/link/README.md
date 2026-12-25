# 16.63 · Does the first broken mirror explain the lost rank?

**There is an exact overlap, but it is not specific to the first failures.**
Use the same 2,187 ternary inputs for both observations. The first
asks for a Chapter 15 coefficient. The second compares the two child
orders with those of the word obtained by swapping 1 and 2.
[Replay](check.py) · [Results](results.txt) · [Census](../zerocost/README.md)

| Prefix | Suffixes with failure | Signed orders | Weight in the relation |
|---|---|---|---|
| 122 | 2111, 2211 | 108, 141 | 2 |
| 211 | 1122, 1222 | 145, 108 | 2 |

All four parents have orders 54 and 108. The delay difference is four.
For the scalar last reading let F have three prefix digits on the rows
and four suffix digits on the columns. Its rank is 26 over the ternary
field. The unique left relation up to scale, in lexicographic order, is

    200112212200221112101021111

Its support has 21 prefixes. Both exceptional prefixes participate with
equal weight. Mirroring the rows does not preserve this relation
(the stack side by side has rank 27). There is no decomposition here
into a single symmetric or antisymmetric missing direction.

## Three controls

1. **Separate the domains.** On zero-free words F has rank 8 out of
   eight rows. Conversely, removing all four failure suffix columns
   from the full matrix leaves rank 26 out of 27. Removing the two
   prefix rows leaves 25 independent rows, as would deleting any two
   rows including one nonzero weight.
2. **Adjoin the failure indicator H.** Multiplying H on the left by
   the relation gives 2 at the four displayed suffixes and zero
   elsewhere. Hence [F H] has rank 27. The scalar sum F+H also has
   rank 27 by direct computation. The scalar alone does not determine
   failure. Each observed value on a failure occurs on a nonfailure.
3. **Move the flag, keeping its suffix pattern.** This is a synthetic
   control for [F H]. Replace the two prefixes with any distinct
   mirror pair. The four suffixes are distinct, so the rank rises iff
   one of the two weights is nonzero. That happens for 11 of 13 pairs,
   including all four zero-free pairs. In fact every unit suffix vector
   lies outside the row space, so a change at any one entry in any of
   the 21 supported rows restores rank. The old relation is then broken
   and the unchanged rows span the original row space.

The [early additions](../defect/README.md) are an arithmetic control.
With all readings retained, replacing the last by its sum with the
second is invertible. It removes the scalar drop while every child
order stays the same. This rules out a necessary rank loss under that
change of readings. It leaves open a shared explanation for the two
observations in the original coordinates. In particular the
[distributed cost](../three/README.md) has no seven-digit discount.
