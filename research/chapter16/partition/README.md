# Two more states suffice to report the order ratios

Base `5729b70248c4d470b10b837ca3eef96d3420d136`. We use the same 47
[first failures](../language/README.md) in the 122 orientation through
length 13. A **live** word is a prefix of one of these failures, including
the failure itself. There are 133 proper live prefixes. The cutoff
determines which prefixes qualify. All results are retrospective.

## Minimal machines with arithmetic outputs

Start after 122. For all 88,573 inputs of total length 3 through 13,
a deterministic Moore machine must indicate whether the word is a first
failure. At each **proper live** prefix it must also report the chosen
arithmetic reading. The marker variant additionally distinguishes dead
words from proper live prefixes. Both variants leave longer inputs free.

Use the four census columns in order (d, e, positive and negative child
orders). Eight columns append the readings of the digitwise negative
in their original sign order. Shape divides the entire tuple by its gcd.

| Reading | Minimum states | With live marker | Colliding pairs | Colliding histories |
|---|---:|---:|---:|---:|
| None | 32 | 48 | 7,755 | 932 |
| d | 54 | 55 | 679 | 69 |
| e/d | 34 | 51 | 1,730 | 69 |
| d and e | 57 | 57 | 357 | 69 |
| Shape of four or eight | 34 | 51 | 1,282 | 8 |
| Raw four or eight | 57 | 57 | 255 | 8 |

For each minimum the [replay](partition.py) retains a set of prefixes.
Every pair has a common suffix within both horizons that forces distinct
outputs. This certifies a lower bound even for the variant with missing
readings on dead words. The search uses 1220 as the dead representative.
It assigns each prefix to the earliest compatible representative in
length and lexicographic order, adding a representative if necessary.
Each representative transitions according to its own three children.
The replay tests every permitted input against this machine for the
matching upper bound. Compatibility need not be transitive. Exhaustive
verification is essential here.

## Why the readings cannot substitute for states

Count unordered pairs of proper live prefixes with different first-failure
answers on some common suffix that fits both horizons. A collision means
the reading agrees now. A history collision requires the entire sequence
of readings starting at 122 to agree, which also requires equal lengths.
The input digits themselves are omitted from these histories.

For example, 122211 and 122212 end with identical readings
(36,54,54,54) on both sides and all earlier readings agree. Appending 1
gives a first failure only for 122211. In fact all eight surviving
full-history collisions admit suffix 1. They form two groups of four
cross-pairs under the earlier prefix exchanges 12221 ↔ 12222 and
1221111 ↔ 1221112. Thus the eight examples represent two basic splits.

## The original 32 states

[Results](results.txt) list all 32 states for each of the two
[original covers](../cover/README.md). Each row counts all arrivals and
live arrivals, then distinct readings for each population. State 1 is
the rejecting sink and 15 accepts. Among the remaining 30 states, the
following mix more than one eight-column shape.

| Cover | Proper live only | All arrivals |
|---|---|---|
| A | 6, 18, 20 | 4, 6, 11, 16, 18, 20, 24 |
| B | 18, 20 | 18, 20, 24 |

For instance both machines send 12211221 and 122202201220 to state 18.
Their respective ratios are 3/2 and 3. The new minima allow transitions
to change freely. They do not imply that splitting those two mixed B
states alone would suffice.

Run from the repository root with headerless census files atlas3 through
atlas13 in the specified directory, one row per ternary word in numeric
order. Run with Python assertions enabled.

```sh
python3 research/chapter16/partition/partition.py "$CENSUS" | diff -u research/chapter16/partition/results.txt -
```
