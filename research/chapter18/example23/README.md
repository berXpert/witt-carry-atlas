# Two words at the boundary

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34` · [Prediction](prediction.md) `f1edfbd` · [Integer check](check.py) · [Output](expected.txt)

Take `22111211212` and `22112112111` in word coordinates. Append
`22` to each. In the [width comparison](../lifts23/README.md)
use r = 0 and reselect histories at the observed width. Here
s = u = p = 1. This example requires admitting histories outside
the original width-30 population.

The source g rows agree through 728 and E through 1221. The
target g rows agree through 2186 and E through 3651. The early
parents agree through 404 and 1214 respectively. Subtract the
second history from the first over the ternary field.

| Difference | First slot | Second slot | Third slot |
|---|---:|---:|---:|
| Source from 405 | 1 | 0 | 1 |
| Formal from 1215 | 2 | 0 | 2 |
| Linked from 1215 | 2 | 0 | 0 |

At width six we see two parent slots. Both rules give the same
nonzero difference. At width seven the third slot separates them.
The formal shift retains the source term at 407. Cubing moves
it to 1221, outside the three target slots. This is the boundary
case excluded by the strict degree hypothesis of [Lift23](../formal23/README.md).

The words were located with the [short windows](../lifts23/data.py).
Replay independently with the integer ghost driver from
[the cycle checks](../../../CHECKS.md#cycle-23) by running
`python3 -B check.py "$scratch/ghost" | diff -u expected.txt -`
here. The checker reads parents directly from the ten- and twelve-unit
prefixes and computes E from both responses of each child.
