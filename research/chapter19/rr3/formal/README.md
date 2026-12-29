# RR3 · Exactly three pairs in each sign sector

Base `7c77d64668957e34cb14fd35b8c52bb15cfc1310`.
[Lean module](../../../../lean/WittCarryAtlas/RR3.lean) ·
[Sparse update](../../../chapter18/support/README.md)

At eleven units the signs and three slot pairs determine depth in the
sparse recurrence. **When the first three graph rows vanish, compare
$B_2$ with $A_3$.** Equality gives 3642 and inequality gives 3636.
Here the subscripts count sparse slots, so the comparison uses the
actual degrees 1188 and 720 respectively.

In namespace `WittCarryAtlas.RR3`, the first Boolean chooses the seed
unit and five Boolean pairs advance the state (false for 1 and true
for 2). State entries record x,s followed by interleaved sparse A and
B slots, padding by zeros and omitting the final identically zero B
slot. At M = 243 the A slots after x lie at 648,702,720,726,728 and
the B slots after s at 1134,1188,1206,1212,1214.

- `sufficient` uses kernel decision on all 2,048 inputs. At each tie
  the first nonzero graph row occurs at 3402,3564,3618,3636 or 3642.
  The first three tests use only the first three pairs. The final
  comparison above replaces the two remaining row tests on this image.
- `deepest` verifies the degree reviewer's characterization of 3642
  by the prefix $(0,-x,x,0,0,x)$, independently of s on ties.
- `conflict_11`, `conflict_12`, `conflict_21` and `conflict_22` exclude
  arbitrary decoders on two pairs. The witnesses agree with the census.

| x,s | Shared two pairs | First word and depth | Second word and depth |
|---|---|---|---|
| 1,1 | 0222 | 21111122121 · 3636 | 21121211111 · 3618 |
| 1,2 | 0210 | 21211111122 · 3642 | 21222111111 · 3636 |
| 2,1 | 0120 | 12111222122 · 3636 | 12121222211 · 3642 |
| 2,2 | 0102 | 11112111112 · 3636 | 12121121121 · 3618 |

The formal input is the sparse recurrence and graph row expressions.
Witt identification, contact transfer and degree costs remain outside
this proof. The minimum concerns prefixes in the stated order.

Replay from the repository root with the pinned Lean and Std.

```sh
(cd lean && lean WittCarryAtlas/RR3.lean)
```
