# Pairing the two excesses

Base `7b9946ce83b0b613c9a3db60620f82f1947c34b9`. Finite verification of
the [companion split](../origin/README.md) on every unit-ending tie
through stem length eleven. For a stem s of depth m write F and G for
the descending and companion **orders**, respectively. Record the pair
$(F-7m,G-7m)$. Call a stem active if either entry is positive.

## Which sign changes work?

* Flipping just the last digit of an active stem exchanges the positive
  side, but 10101 has pair (0,5) and 10102 has (4,0).
* Negating every digit keeps the positive side. It can change the size,
  first at length nine on eight active stems.
* The recursive map below exchanges the entries exactly and keeps the
  depth and all zero positions. Thus even within each fixed zero pattern
  and depth the two excess distributions agree.

For a tied parent u consider the two stems u0c with c a unit. Map each
to v0d, where v is the recursively paired parent and d has the opposite
role at v from the role of c at u (fast versus delayed). Fix stems
without this decomposition. The code checks the involution directly,
including that every image belongs to the same tested domain.

There is a simpler equivalent sign mask on this panel. Strip final
zero-unit blocks while the remaining prefix is a unit-ending tie.
In the stripped suffix read from **left to right**, negate the sign in
blocks 1, 3, 5 and so on. For example 1010101 pairs with 1020102.
The [results](results.txt) give the one-based flipped positions and
number of stems using them. Through length eight the parent counts sum
to the original 312 on each side.

| Length | Ties | Both below | Both equal | Parents | Last flip misses size | Negation changes size |
|---:|---:|---:|---:|---:|---:|---:|
|9|6,266|4,470|368|714|344|8|
|10|17,126|12,666|800|1,830|776|0|
|11|55,194|39,638|3,024|6,266|2,856|36|

Each parent accounts for two active stems. The last two columns count
active stems, including both orientations. The replay also checks the
numerical recursion. If u has depth h, the positive excess on the fast
extension is F(u) minus 6h, and on the delayed extension it is G(u)
minus 6h.

## Measurement and scope

Use Python 3.10+, g++, OpenMP, GMP and atlas1 through atlas12.
Run `OMP_NUM_THREADS=4 python3 research/chapter16/mirror7/check.py /tmp`.
The [driver](check.py) uses [targeted ghost scans](gen.py) built from
the census source. Through eight both depths come from the atlas.
At lengths nine through eleven both depths are directly recomputed for
all ties with delayed order at least 3m.

For the remaining shorter delays r, the replay verifies the windows
$W_0>4m,W_1\ge8m,W_2\ge12m$. The two-step window growth gives the
remaining [comparison bounds](../revisit/README.md). Through ten, F
comes from the signed child orders two levels later. At eleven, 21,926
short cases satisfy $W_0>2m+r$ and use [transfer](../transfer/README.md)
to give F equal to $4m+r$. The other 17,712 use a direct F scan.
In every short case F is below 7m, so the companion comparison gives
G equal to F. This part uses the written identities. No all-length
classification is inferred.
