# 16.32 · Can the 32-state models find new families?

Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`.
[Replay](../../../CHECKS.md#cycle-nine) · [Unpaired seed](../unpaired/README.md)

Both [minimal covers](../language/README.md) start after 122 and fit
the first failures through length 13. A takes the first compatible
state and B the last. We kept both tables unchanged, including after
reviewing their length-15 performance. A label predicts **first**
failure on the whole path. A repeat at the endpoint counts as a miss
for that prediction.

## Length 17

The [alerts and controls](frozen.txt) were fixed at
`030a2625e289eeee212a939ef4133a719eacdee3` before the batch traversal.
We checked the prior census through 13 and evaluated every remaining
prefix and its digitwise negative by integer ghost arithmetic.
The controls flip the last sign of an alert, excluding words already
flagged. Our earlier horizon work studied a few long paths, so this
is not a wholly unseen sample.

| Group | Tested | First failures | Direct edits of known length-15 firsts among hits | Other hits |
|---|---:|---:|---:|---:|
| A | 103 | 84 | 38 | 46 |
| B | 107 | 98 | 42 | 56 |
| Both | 85 | 78 | 38 | 40 |
| A only | 18 | 6 | 0 | 6 |
| B only | 22 | 20 | 4 | 16 |
| Union | 125 | 104 | 42 | 62 |
| Unflagged siblings | 121 | 0 | 0 | 0 |

The [score sheet](results.txt) lists word, group, outcome, edit flag,
two depths and the two pairs of signed child orders before reversal.
The edit replaces c by (−c),c,(−c). All 62 other hits lack even
the required three-digit ending. They may still have other relations.
Neither total recall nor the fraction of all length-17 failures can
be inferred from this design. The unpaired word itself has already
failed, so descendants of that word cannot be new first failures.

## A family that only A found

The state after 1221122 in A is 13. Digit 1 leads toward the
[unpaired failure](../unpaired/README.md) at 122112211. Digit 2
instead returns to state 3, also reached by 1222. This reuses a
known subtree. It predicts that inserting 1122 immediately after
the initial 122 of the six length-13 internal-zero examples reproduces
the whole six-ending pattern. All six are first failures at length
17. These are exactly the six A-only successes.

For each prefix below append one of the same two sets of endings.
The columns give the signed difference of delayed orders, negative
side minus representative. A zero entry here means exact reversal
was checked, including the short orders.

- Long group L uses 11122, 11222, 22111, 22211.
- Short group S uses 12201, 21102.

| Prefix | Length after appending | L gap | S gap | First failures |
|---|---:|---:|---:|---:|
| 12220220 | 13 | 18 | 6 | 6 |
| 122112220220 | 17 | −108 | −36 | 6 |
| 12220220220220 | 19 | 0 | 0 | 0 |
| 12221222220220 | 19 | 81 | 27 | 6 |
| 12222222220220 | 19 | 81 | 27 | 6 |

The last three rows were a follow-up after the length-17 test.
We looked for the marker 0220 followed by 11122 among length-19
alerts and tested the six endings on each matched prefix.
A predicted all 18 and B none. The [list](extra19.txt) was fixed
in `62086bca475de6fd5dbc44cd9717654e7102bda6` before traversal.
The [measurements](checked19.txt) include depths, delays, gap and
failure positions. This is evidence that the fitted state merges
can capture a repeated pattern while losing arithmetic information.
The observed relation L gap = 3 times S gap is not proved in general.

## From individual hits to infinite continuations

The automata do not supply orders or prove infinite behavior. We
checked the actual hypotheses of two earlier research arguments on
both sides of each hit. These are finite certificates plus written
induction, not formal Lean seed proofs.

- [86 positive-orientation seeds](familycheck.txt) meet the strict
  [unit fork](../forks/README.md) hypotheses, including 44 non-edits.
  They permit arbitrary postponement of first failure via final-digit
  replacement, as in [the horizon proof](../horizon/README.md).
  At each skip the new delayed orders are distinct since
  $m\mapsto\min(3m,16r+m)$ is strictly increasing. The resulting
  words lie on different branches.
- Another 16 meet the strict negative-orientation hypotheses. All
  102 strict seeds permit gap-preserving fast doubles. These are
  repeat failures.
- [Two short seeds](short.txt) from the A-only family use the
  [alternating transfer](../transfer/README.md) instead. The depth
  is 5832, delays 19008 and 18972, and windows 61236 and 78732.
  The corrected auxiliary polynomial vanishes below 31000, beyond
  the required 30672. Alternating returns preserve −36.

The [fork checker](families.py) uses the census for numeric windows.
At z=vh the [polynomial check](cert.hpp) measures the orders of
$U=A(v),X=A(z),Y=B(z)$ and verifies $Y=U^3+O(4r)$ and
$C(z)=(X+Y)^3+O(10r)$ for $r=\operatorname{ord}U$.
It recovers C from the zero child. The [short checker](short.cpp)
uses the same identity for the corrected polynomial. This establishes
at least one continuation law per hit. It does not establish 104
inequivalent families.

The [17-digit scanner](paths.cpp) uses the packing bounds from
[the earlier sampler](../origins/README.md) with cutoffs 40000 and
43740, within its 65536 bound. The [19-digit traversal](deep.cpp)
uses the wider [horizon engine](../horizon/path.cpp) with cutoff 80000.
Unresolved orders abort the check.
