# Three insertions close the contact decoder

Cycle 30 · base `e4728979bf40f90815ada9cd5251f99e771cf546` · [Forecast](prediction.md) `2cf1154` · [Replay](expected.txt)

**Research theorem under the free-tail windows.** The two
[cycle 29 matrices](../contact29/README.md#explicit-maps) work for
every N ≥ 6. Read fixed ternary linear combinations through degree
33 after any initial zeros and five units in word coordinates.
Give the decoder the remaining four units and the N pairs.

| Decoder task | Offset only | Offset and trit |
|---|---:|---:|
| Continuation promised eligible | 4 | 4 |
| Decide eligibility and answer if eligible | 5 | 5 |

These costs are minimal. The observation is the first **nonnegative**
graph hit through normalized offset 51. Silence is a separate symbol
(52,0). Eligibility requires the two-loss reverse row with zero
first constant and the correct seed trit, before imposing negative
silence. A rejected negative test means that the actual first hit
is earlier. No claim concerns interior zeros or other reverse rows.

## Why ordinary insertion is insufficient

Use the [complete 16 paths per sign](../contact25/README.md#the-remaining-paths-and-the-positive-comparison)
for N ≥ 7. Each consists of a first pair, an alternating run and
six terminal pairs. One insertion puts 2211 immediately before
the terminal pairs, exchanging digits when their first digit is
2. It increases N by two. At 6 keep the direct table.

Of the 5,376 paths at 7 and 8, all 1,280 with negative silence
keep the same reading after insertion. Of the 4,096 others,
134 change for at least one zero choice. For example, start with
`11111112211112111121222` at N = 7.

| N | No initial zero | Positive initial zeros |
|---:|---|---|
| 7 | silent | (27,2) |
| 9 | (27,2) | (27,1) |
| 11 | (27,1) | (45,1) |
| 13 | silent | (27,2) |

So a lookup using just parity fails even though the same
four-reading matrix survives.

## A finite recurrence on the corrections

Normalize offsets by $3^{N-2}$ as in [cycle 27](../contact27/README.md).
The [reverse loop](../contact25/tails.py) verifies that pulling
the terminal row back through the inserted block restores the
same primitive row, including its incoming second trit. Two
additional Frobenius powers are removed by normalization.
Thus the linear row on the nine-unit seed stays unchanged. So
do the normalized corrections on all pairs before the insertion
site. Indeed the downstream row there has acquired exactly two
powers, compensating the change in normalization. Injections have
negative degree. This uses no negative silence assumption.

Only the corrections at 27, 45 and 51 enter the window. Keep
the leading signs and first three sparse slots of both incoming
rows just before the terminal pairs. These close under the
[forward update](../blocks/predict.py) because slot j uses
only slots j and earlier. They suffice for each correction by
the sparse square formula of cycle 27. Keep also the three
total correction differences relative to the starting path.

For fixed terminal digits, one insertion updates this state
deterministically. Advance the sparse slots through the oriented
block. Subtract the old six-pair correction and add the new
eight-pair correction. Both local calculations depend only on the
saved slots and the terminal digits. In the projection formula
the downstream exponents enter relative to the site, so these
increments are independent of how long the preceding run was.
[periods.py](periods.py) obtains each increment by recomputing
the full projection and checks the seed row is unchanged.
On every starting path the first repeated state is the initial
state after three insertions. Induction now gives period dividing
six in N for the readings. The example attains that period along
the insertion sequence in the sense of three distinct stages.

The degree-62 calculation has six distinct seed arrays including
all initial-zero counts. At every stage all five positive choices
give identical readings. Full series need not coincide.

## Lookup and lower bounds

For N ≥ 7 reduce to $7+((N-7)\bmod 6)$. First check the removed
digits are copies of the required oriented block. Invalid copies
are ineligible by the path pattern. Conversely the pattern extends
every eligible representative by these copies. Hence both the
continuation reduction and its validity test use only the supplied
suffix. The first pair, incoming condition and terminal orientation
are unchanged. For instance, in this directory:

~~~python
from offset import all_tables, decoder, reduce_suffix
full, promised = decoder(all_tables())
# key is the four-trit output of the cycle 29 HIT matrix.
def answer(key, suffix):
    return promised[key, reduce_suffix(suffix)]

# label is the five-trit output of the cycle 29 LABEL matrix.
def including_eligibility(label, suffix):
    return full[label].get(reduce_suffix(suffix))  # None if ineligible
~~~

The [lookup](offset.py) checks the four-trit map on all representatives
6 through 12. The projective differences forbidden in the kernel
are exactly those for lengths 6 through 8, even after including
the new stages. Dropping the trit leaves 608 forbidden directions
for promised inputs and 1,874 for full tables. The same
[exhaustive column search](../contact29/README.md#why-fewer-readings-fail)
rules out three and four readings respectively on the smaller
offset-only targets. This proves both columns of the table.

## Replay

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B offset.py | diff -u expected.txt -
~~~
