# Length thirteen · Which gaps survive a change of scale?

Cycle 26 base `5c395c7fa5eb2e6d4000f3a057d95163600ea982`.
[Checks](results.txt) · [Wire costs](ranks.md) · [Even forecast](forecast.md)

**All three [length-thirteen predictions](../../HANDOFF.md#chapter-16)
hold.** Of 84 negated pairs with unequal high orders, eight have
exactly the same order after dividing by stem depth. The
[calculation across cuts](ranks.md) shows why this distinction
matters. On one infinite family the raw gap flag costs seven while
the normalized flag costs $4k+3$ after $k$ blocks, under the transfer
hypotheses.

## Census

A tie here is a stem $s$ ending in a unit with orders $(m,2m)$. Let $b$ be
the delayed sign and $r$ its child order. Compare the orders $f$
at $s0(-b)(-b)$ and $g$ at $s0bb0$. Call $s$ high when
$H=\max(f,g)>7m$. An extension of a shorter such tie by zero and
a unit is generated. Every other tie is called a root.

| Quantity at length thirteen | Count |
|---|---:|
| Words including leading zeros | 1,594,323 |
| Unit-ending ties | 491,562 |
| Roots below seven times depth | 354,662 |
| Roots with both orders exactly seven times depth | 26,512 |
| High F stems | 55,194 |
| High G stems | 55,194 |
| Parents producing different high orders on changing only the last sign | 12,532 |

Every high stem has the unique earlier tie two places back. With
[earlier levels](../roots/README.md), this is 162,884 high stems
among 730,034 ties through thirteen. The maximum $H/m$ here is $1021/128$.
The census is exhaustive using written comparisons and direct
measurements. The universal converse remains open.

## What changes under negation

Exchange every 1 and 2 and retain zeros. Count a pair only once.
Reversal fails when the two immediate child orders disagree after
swapping their positions on the negative word. A raw gap compares
the two high orders. A normalized gap compares $H/m$. A hidden
gap is a raw gap with successful reversal. These tests use the
entire negative word, unlike the last-sign test in the census.

| Pair type | Equal stem depths | Unequal stem depths | Total |
|---|---:|---:|---:|
| Reversal failures | 164 | 46 | 210 |
| High F gaps | 38 | 4 | 42 |
| High G gaps | 38 | 4 | 42 |
| Hidden gaps | 38 | 0 | 38 |
| Normalized gaps | 76 | 0 | 76 |

On generated stems the depth is twice the corresponding parent
depth. The eight unequal-depth cases come from four length-eleven
pairs with depths 282 and 290. Both parent orders are $13/2$ times
depth. Either extension has high orders 4089 and 4205, each $29/4$
times its own depth. Subtracting $7m$ still gives different excesses,
141 and 145. All 84 raw gaps and all 210 reversal failures have
prefixes 122 versus 211. The prefix restriction beyond this
exhaustive range remains open.

Use scalar indicators on all words, with both orientations marked.
Over the ternary field the ranks after digits one through twelve are

| Event | Pairs | Internal cut ranks |
|---|---:|---|
| Reversal failure | 210 | 2,2,2,4,6,10,11,14,19,11,6,2 |
| Raw gap | 84 | 2,2,2,4,6,10,11,10,8,4,2,2 |
| Normalized gap | 76 | 2,2,2,4,6,10,11,9,8,4,2,2 |
| Hidden gap | 38 | 2,2,2,4,6,10,11,8,8,4,2,2 |

Only the cut after digit eight separates the last three profiles.

## How the roots were checked

The [driver](check.py) reads all thirteen atlas levels. It checks
the two unit orders against the next level whenever available and
all equal-depth zero edges through length thirteen against
$2d(w0)<3d(w)$. Thus the [growth argument](../../../exploration/growth.md)
can be used on these prefixes without assuming the universal
zero-rise conjecture. At every tie the driver checks $W_0>4m$,
$W_1\ge8m$, $W_2\ge12m$. Since $W_{j+2}\ge3W_j$, these imply
the [companion windows](../revisit/README.md). The [depth law](../balance/proof.md)
handles generated stems starting with the two directly checked
initial levels. It computes both orders and the predicted delayed
child, checked against the atlas.

For roots start from the [two-unit computation](../highroot/README.md)
and the [zero-boundary analysis](../roots/README.md).

* With two terminal units the ordinary window gives $r<3m$ in
  every case here, hence $f=g=4m+r$. In the short window write
  $s=ypab'$ with three terminal units and $y$ empty or ending
  in zero. Write $S=A(s)$, $E=A(sb)$ and $X=A(y)$. The two
  leading candidates in $S^2 E-X^{27}$ have orders $2m+r$
  and $9m/2$. If distinct, $f=g=\min(4m+r,13m/2)$.
* If $2r=5m$, the [targeted scan](target.cpp) measures the first
  difference at $9m/2+j$, checking $0\le j<m/2$. Then the
  factor $S^2$ in the repeat expansion gives $f=g=13m/2+j$.
  At thirteen 13,434 roots need this test. 408 match at the leading
  term. The largest $j/m$ is $5/72$. No match reaches $5m$.
* With $s=u0b'$ put $x=d(u)$, $h=e(u)$, so $m=2x$. On the
  unit-ending boundary $3h=4x$ the replay finds $r<5x$.
  For $u=v0$ it excludes a unit-ending $v$ with $3d(v)=4e(v)$.
  These are the two additional cases from the zero-boundary proof.
  In detail $r<5x$ makes $S^4 E$ lead. For $5x\le r<6x$ the
  correction $R+S^5$ vanishes through $10x$ by that proof
  (the case $P(u)<3x$ for zero-ending $u$ would force $r<5x$).
  At $r=6x$ both signed coefficients survive outside the excluded
  boundaries. Thus $f=g=4m+r$ throughout these roots.

The computed F orders agree with the atlas through eleven, using
the appropriate child entry two levels later. G agrees through
nine. For twelve and thirteen the direct endpoint checks include
both orientations of every flagged pair, each generated depth and
side, and each root class, delayed sign and measured shift in
combination. At thirteen this covers 692 stems including all
496 flagged words and the eight additional root words below. The checks share the same integer arithmetic
engine as the atlas.

## Longer controls and projections

The [even forecast](forecast.md) at `be0d08fa` recorded the length-fourteen test
after examining length twelve and before direct endpoint checks.
Both orders on all 48 selected words agree. The 24 raw gap pairs
give 16 normalized gaps, so equal normalized orders at unequal
depths cannot be extrapolated from length thirteen. This tests
selected extensions and leaves the full census at fourteen open.

For the generated length-fifteen stems the [projection](flags.py)
from thirteen gives **410 raw and 326 normalized gap pairs**, with
the same rank profile for both flags. These are conditional
predictions. For all high stems the counts require exclusion of
additional roots. A useful test of the calculation is to start
with the following four representatives and their negatives.

| Representative roots at thirteen | $f=g$ | $F=G$ on the negative |
|---|---:|---:|
| `1221110210122`, `1221110210211` | 6336 | 6338 |
| `1221110220122`, `1221110220211` | 6381 | 6336 |

All four pairs have depth 972 and child orders 1944 and 2430.
They pass reversal and neither side is high. Their short-window
shifts differ, so **both** extensions of each pair should have a
high gap at fifteen. Projecting from only the reversal failures
and already high stems would miss eight pairs. A direct test
would measure high orders $7776+f$ and $7776+F$ on the corresponding
sides.

## Replay

Use Bash, Python 3.10+, C++17 and GMP. Enable assertions. The atlas
can be reused from the earlier checks with length thirteen added.
For a fresh run from the repository root use

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..13}; do "$T/scan" "$n" > "$T/atlas$n"; done
JOBS=4 bash "$D/census13/replay.sh" "$T" | diff -u "$D/census13/results.txt" -
```

The initial atlas generation can use OpenMP where installed.
On Apple Silicon with Homebrew GMP, export
`CPATH=/opt/homebrew/include` and `LIBRARY_PATH=/opt/homebrew/lib`.
The [replay script](replay.sh) retains the atlas ghost routines and
widens the modulus to unsigned and its subtraction to 64 bits for
the extra level. The largest modulus is $3^{20}$, which fits in
32 unsigned bits. Each coefficient batch uses an exclusive cutoff
of at least $3m$ for the short-window test or $8m$ for direct
endpoints, rounded up to a multiple of 64. Missing witnesses fail
the check. [Rank replay](flags.py) uses sparse elimination and checks
the descendant formulas against the recursive model through five
blocks. Those longer expansions are deductions from the model.
