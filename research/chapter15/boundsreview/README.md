# Cycle three · One known erasure

Vela · `codex/vela-15-bounds` · fetched `origin/main` at
`2a4b921f223a69072a1f84f612357358cb5a1844`

[Model](../erasure/README.md#measurement-model) · [Review of C15.8 and C15.11](review.md) · [Replay](../../../CHECKS.md#chapter-15-cycle-three)

**C15.13 · Research proof with a finite certificate.** For binary words of
known length $m=n-1$ and one known erasure, distinct ordinary coefficients
suffice while retaining all reconstruction pivots, with
$$
 q_*(2,m)\le q_D(2,m)\le 2m-2\qquad(m\ge4).
$$
For $n\ge7$ the bound improves to $2m-3$ on the levels specified below.
The exact classification concerns a six-digit prefix subject to a window
and six required pivots. Both whole-word inequalities are upper bounds.
The [independent review](../binaryreview/README.md) confirms both bounds
and gives an alternative schedule. No Lean claim is made.

## The six-digit window

Write $D_i=2^n-2^i-(n-i)$ including $D_n=0$. At $n\ge7$ use
$D_7<d\le D_1$, exactly 120 degrees. An offset $s$ denotes **degree**
$D_1-s$. By [15.1](../README.md#151-reconstruction-at-infinity), this
window depends only on the first six bits, and offsets
$0,1,4,11,26,57$ give a bijection on the 64 prefixes.

Keeping those six offsets, the minimum number of **additional** window
readings is three when the following rule holds and four otherwise.

1. Mark the levels whose $n\bmod64$ belongs to
   $\{5,8,13,15,19,24,31,34,39,40,41,47,49,53,54,55,56,62,63\}$.
2. Reverse the decision at $n=8,14,19,21,24,32,34,39,48,49,51$.

Use the numeric row for $n$ in [windows.txt](windows.txt), or for
$126+((n-126)\bmod128)$ if $n>253$. The first number is the level.
The remaining numbers give the backup offsets. The **witness** uses the
128-step return even though the eventual **cost** repeats after 64.

For example, $n=13$ needs three additions. For $n=8$ the window needs
four, yet the [whole seven-bit search](../erasure/README.md#cost-in-the-measured-range)
attains 11 readings, one fewer than this construction. Allowing degrees
outside the window can matter.

## Certificate and proof

For each level label the 64 rows by their six pivot readings. Only the
$6\cdot32=192$ edges of this cube have distance one. For each unused
offset record the edges it misses, meaning the two entries agree.
A tuple works exactly when its miss sets have empty intersection.
[windows.py](windows.py) excludes every singleton and pair, then searches
triples. When no triple works it branches on an uncovered edge and tries
offsets separating that edge until it finds a four-set. Each selected
offset covers the branching edge and cannot be selected again. The script
also deletes each chosen reading in turn, including pivots, and checks
injectivity on all rows.

The [direct ghost calculation and return argument](review.md#finite-windows)
compute levels 7 through 254. At level 126 and later the shifted differences
obey a fixed recurrence over $\mathbb F_2[z]/(z^{120})$ with six lags.
All six rows of levels in the state, each storing all 64 prefix differences,
agree at levels $120,\ldots,125$ and $248,\ldots,253$ respectively.
This gives the return. The extra transition at 254 agrees as well.
Checking the rule through 253 covers the initial segment and a complete
period. The 128 returning levels contain 38 three-addition and 90
four-addition levels.

[crosscheck.py](crosscheck.py) uses the earlier integral ghost engine
through level 126, with reversal exponent $2^j$ through degree 246
inclusive. It advances by carryless polynomial multiplication from 126,
checks the overlap, the six-lag return and the minimum pair distance of
each of the 247 displayed sets. A first attempt using only five bits
fails at $n=11$. In its 57 offsets, no three additions to $0,1,4,11,26$
cover all 80 edges. Offsets $17,25,27,38$ do.

## Extending to the whole word

For each $i=7,\ldots,m$ add $D_i$ and $D_i-s_i$, where $s_i=1$ for
even $n-i$ and $s_i=3$ otherwise. These belong to disjoint intervals
$(D_{i+1},D_i]$ below the prefix. A pair differing in its prefix already
differs twice. Otherwise the [binary tail calculation](review.md#short-tails)
gives two differences at its first unequal slot. This gives
$6+4+2(m-6)=2m-2$, or one fewer on marked levels after the reversals.

For $m=4,5$ use the [checked sets](../erasure/finite.txt) with additions
at degrees $6,17$ and $27,28,45$, respectively. These are ordinary
degrees, not offsets. At $m=3$ the old five-reading bound is sharp.
Neither of the two shorter lengths admits a distinct set.
