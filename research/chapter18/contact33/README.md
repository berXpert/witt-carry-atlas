# Exact first-hit decoding without a finite endpoint

Vela · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70` ·
[Forecast](prediction.md) at `1eb026e` · [Certificates](expected.txt)

**Four fixed ternary linear readings** recover the first nonnegative
offset on the entire open window below 54. They also recover the
trit and the answer to the separate negative-silence test. The
same map handles every smaller cutoff by truncation. The decoder
can output an exact offset even though these offsets have no
finite uniform insertion period.

## Domain and costs

Use the [cycle 32 eligible paths](../contact32/README.md) in word
coordinates. Read the first response after any initial zeros and
five units through absolute degree 33. The nonlinear decoder is
given the next four units and the N pairs, $N\ge6$. Eligibility
means the two-loss reverse row with zero first constant and the
matching seed trit. Negative silence means the negative graph
offsets are clear. Eligible paths can fail that test.

The first column below assumes eligibility. The second must also
reject every ineligible continuation. For each displayed cutoff
the minima hold **both with and without the trit**. Silence is
a distinct answer at finite cutoffs.

| Nonnegative offsets tested | Promised | With recognition |
|---|---:|---:|
| Inclusive cutoff $0\le C<3$ | 3 | 4 |
| Inclusive cutoff $3\le C<9$ | 3 | 5 |
| Inclusive cutoff $9\le C<54$ | 4 | 5 |
| Entire open window below 54 | 4 | 5 |

A map optimized for all cutoffs at once is therefore not separately
minimal for the smallest cutoffs. For the open window the previous
[HIT and LABEL maps](../contact29/README.md#explicit-maps) are
optimal. The four HIT rows are
$$
 A_{18}+2A_{28}+A_{32},\quad
 2A_{18}+A_{27}+A_{28}+A_{29}+A_{30},\quad
 A_{26},\quad A_{24}.
$$

## Negative silence changes the question

| Requested answer | Promised | With recognition |
|---|---:|---:|
| Negative silence only | 2 | 4 |
| Negative silence, plus signed hit if it passes | 3 | 4 |
| Negative silence and signed nonnegative hit regardless | 4 | 5 |

If eligibility **and** negative silence are already promised,
just two readings recover the signed hit, $A_{29}$ and $A_{24}$.
For the negative test alone on eligible inputs one can use
$A_{27}$ and $A_{18}+A_{24}+A_{26}$. The negative result is
invariant under insertions by the [reverse-loop argument](../contact25/README.md#the-remaining-paths-and-the-positive-comparison).

For example take no leading zeros and first five units `11111`
or `11112`. Use the same suffix consisting of `112211`, two
copies of `2211`, then `112111121222`. The first case fails
negative silence and the second passes. Both nonnegative answers
are $(27,1)$. Thus giving the nonnegative answer alone does not
settle the negative test, even with the suffix available.

## Turning unbounded offsets into a finite lookup

Let j count oriented insertions before the final six pairs. For
$N\ge7$, $j=\lfloor(N-7)/2\rfloor$. Remove these copies to recover
the base at 7 or 8. For recognition check that all removed blocks
have the required orientation, as in the [cycle 30 lookup](../contact30/README.md).
At 6 use the direct table with j zero.

Use a key consisting of the base suffix and j modulo three.
For each of the 64 input labels store one negative bit and one
of the following signed answers per eligible key.

* A constant hit at an integral offset through 53.
* The constant hit $(\rho_5,2)$, where $\rho_h=54-81/3^h$.
* A variable symbol, only at residue zero. Write
  $j/3+1=3^v u$ with $3\nmid u$. Return
  $(\rho_{6\cdot3^v-1},u\bmod3)$.

These possibilities are exhaustive by the [four variable paths](../contact32/README.md#first-hit-on-the-four-paths).
Distinct symbols represent distinct functions on the same residue
even without the trit. In particular j = 6 separates the variable
offset from $\rho_5$. No degree-54 term is evaluated. Index 54
inside the imported arrays represents $\rho_5$. The code emits
the exact pair `('rho', h)` for fractional offsets, avoiding a
large denominator. With promised eligibility, from this directory:

~~~python
from cost import cases, observations, decoder
answer = decoder(observations(list(cases())))
# answer(four_HIT_trits, suffix) gives negative_silence, offset, trit.
~~~

## Optimality and replay

For each task form all nonzero label differences whose two
required tables conflict and identify proportional vectors.
In promised mode only common eligible suffixes count. In
recognition mode a missing entry differs from a required entry.
This is the [cycle 29 search criterion](../contact29/README.md#why-fewer-readings-fail).
A linear map works exactly when its kernel misses every such
direction. For the signed output, adding the negative bit leaves
all forbidden directions unchanged, even though it may change
which pairs conflict.

For the cutoff table it suffices to exclude smaller maps on the
offset-only tasks through 0 and 9 (0 and 3 with recognition).
Upper bounds use the signed tasks through 6 (0 with recognition)
and on the open window. The only possible hits below 9 are
0,3,6. Truncation then proves every intervening case.
For each negative task the replay separately excludes one fewer
reading. The final `passing` promise restricts domains to the
negative-silent paths before comparing outputs.

[Output](expected.txt) lists task, promise or table, direction
count, reading count and ten packed columns in degree order
18,24,26,27,28,29,30,31,32,33. Read columns least significant
trit first. A following `none` row records exhaustive exclusion
of one fewer output. Use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B cost.py | diff -u expected.txt -
~~~

This calculation uses the prior graph bounds, free-tail recurrence,
initial-zero stabilization and reverse classification. It makes
no claim for other paths, interior zeros or other measurement
windows, and is outside Lean.
