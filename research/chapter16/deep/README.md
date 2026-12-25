# The eight deep unit cases

Base `19e7c42d4f425049374bca011b7c5780928e7fcc`. Research deduction
using the [horizon proof](../horizon/README.md) and the
[wide-window rule](../states/README.md). No new endpoint measurements.

All eight zero-free pairs left open by the [length-17 adaptive test](../states/adaptive.txt)
are first failures postponed at least three times. Reversing the
postponement reveals the exact delays, including the two readings
censored by the [four-digit test](../unitstates/README.md).

## Recognizing the paths

A skip replaces the last digit c by $(-c),c,(-c)$. Take the 208
zero-free representatives in the [fixed panel](../cover/frozen.txt)
and undo skips while possible, stopping by length nine. Exactly ten
reach length eleven or nine. Use either digit at each question mark,
independently. The two columns of orders below put the representative
first and its digitwise negative second.

| Exit before skips | Count | Skips | Initial delays | Length-17 delays | Gap | Earliest wide seed |
|---|---:|---:|---:|---:|---:|---:|
| `122111?11` | 2 | 4 | 426, 411 | 34506, 33291 | −1215 | 13 |
| `1222?1212` | 2 | 4 | 423, 433 | 34263, 34993 | 730 | 15 |
| `1222?221?11` | 4 | 3 | 1233, 1242 | 33291, 33534 | 243 | 13 |
| `12211222?11` | 2 | 3 | 1233, 1221 | 33291, 32967 | −324 | 11 |

The last two rows share the representative delay. Their negative
delays fall on opposite sides of the adaptive cutoff 33048. Thus
counting skips alone would overstate the unresolved set by two.

## Why this works for any number of skips

For each exit $zc$ the [replay](check.py) uses the
[seed certificate](../horizon/seeds.py) at z and its negative, with
$r=54$ or $162$ according to length. It checks the order and window
hypotheses and the reversal of all proper prefixes. It derives the
delays m from coordinates at z using the unit identity below $9r$.
All satisfy $15r/2<m<9r$. By the horizon argument all skipped
intermediate vertices reverse exactly. The depth at the exit is
$d=3r$. One skip gives

$$
r'=3r,\qquad m'=\min(3m,16r+m).
$$

Consequently $m'-8r'=\min(3(m-8r),m-8r)$. All initial delays
below $8r$ triple forever. Only 433 exceeds that threshold. Its
excess over $8r$ stays one. In particular the second row after k
skips has signed gap $9\cdot3^k+1$, so that the exact negative
delay at length 17 is $432\cdot81+1=34993$. Each pair retains
distinct delays, proving first failure at every new exit.

For the wide test the relevant quantity is the **smaller** of the
two delayed orders less $5d/2$. Initially this excess $\delta$ is
6, 18, 18, 6 in table order. The smaller delay always starts below
$8r$, so the excess after k skips is exactly $3^k\delta$.
The [wide first step](../states/wide.py) from an odd seed length n
at least five retains offsets $0\le j<3^{(n-1)/2}$ at the endpoint.
The digit-only part cannot resolve these exits because both delays
exceed $5d/2$. The wide rule can decide failure as soon as it sees
the smaller delay, even when the other is censored. Hence its precise
condition for these families is

$$
3^{(n-1)/2}>3^k\delta.
$$

For endpoint length N this makes the earliest usable n respectively
$N-4,N-2,N-4,N-6$. These bounds concern this specific coefficient
rule. The seed recurrence above can predict the same outcomes with
a fixed starting prefix. In particular, for any fixed n all four
families eventually escape the wide test, despite having predictable
first failures.

## Replay

Run `python3 research/chapter16/deep/check.py` from the repository
root. It selects the ten paths from the frozen words, derives the
predictions from short prefixes, checks all signed orders against the
[archive](../cover/results.txt) and independently reproduces the
adaptive abstentions through seed length eleven. The classification
of the ten paths in this selected panel is retrospective.
