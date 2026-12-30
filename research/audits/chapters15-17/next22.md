# Chapter 17 · A different branch wins the 22-digit suffix test

**Do not screen out stems whose fourth digit is 1.** At twenty digits
the last two pairs came from the 210 branch and both started with 2102.
At 22 digits, for the same ending comparison on residue-two stems, two stems starting
with **1201** survive longer than every stem passing the old residual
test. This addresses the [cycle 7 question](../../chapter17/ROADMAP.md#resume-here--cycle-7).
It does not change any of the twenty-digit results.

## A checkable lower bound

Take any of these fourteen-digit stems and append `11211211` on the
left and `11221121` on the right. All four stems have residue 2. The
two resulting residues are 0 and 2 by the
[ancestry formula](../../chapter17/ancestry/README.md), hence the
flags differ. These are the first five differences, written as signed
degrees for the left response minus the right.

| Stem | First | Second | Third | Fourth | Fifth |
|---|---:|---:|---:|---:|---:|
| `12011121221122` or `12011221221122` | +236196 | +242010 | +242016 | +242022 | −242024 |
| `21011121221122` or `21011221221122` | +236196 | −240570 | −242010 | +242016 | +242022 |

For the first pair, losing degree 236196 hides the flag through 242009.
Losing the next two differences as well hides it through 242021.
Consequently the first possible endpoints for one, two and three
known erasures in the **entire two-seed family** are bounded below
by **242010, 242016 and 242022**. Each exceeds the corresponding
tripled twenty-digit value 241056, 241542 or 241704. A claim about
the first endpoint without erasures needs separate evidence.

## What happened to the 210 advantage?

Use the [digit rule](../../chapter17/stems/README.md) with five pairs
after `120b` or `210b`. For $b=g_5=2$ we have
$\sum g_i p_i=5\bmod3$ by telescoping. Thus $h=1$ requires
$\sum g_iq_i=1\bmod3$. The return $g_5=2$ requires one or four ones
among the five $p_i$. The [register tests](../../chapter17/last/README.md)
give the successive populations below.

| Test | Stems remaining |
|---|---:|
| Residue 2 | 1,344 |
| Fourth digit 2 | 640 |
| $h=1$ | 224 |
| $C=0$ | 64 |
| $J=0$ | 28 |
| $L=0$ | 4 |

The last four have the form `120212212?2121` or `210212212?2121`.
The fourth change is 240516 for the 120 stems and 240588 for the 210
stems. Thus 210 still wins **among the four**, by 72. The two free
digit choices in each branch first change the signed difference at
240624. A later fourth change is possible even among the other 220
pure shifts. The strongest competitors fail the pure-shift test itself.

| Group in this comparison | Stems | Latest first | Latest second | Latest third | Latest fourth |
|---|---:|---:|---:|---:|---:|
| Pure shift | 224 | 236196 | 240408 | 240570 | 241056 |
| Outside it | 1,120 | 236196 | 242010 | 242016 | 242022 |

Exactly four of the 1,344 pairs remain within distance three at
241785. They are the four stems in the first table. The digit rule
predicts a particular algebraic cancellation. It does not order
all pairs by how late they reach four changes.

## Evidence and limits

* [Suffix replay](next22.py) uses the 4,096 length-14 ghosts, one
  fixed pair of endings and all 1,344 stems of residue 2 with `--all`.
  Depth $d=1944$. In the [cycle 5 calculation](../../chapter17/forecast/README.md),
  use the six-digit difference after the common `11` through weight
  $\lfloor4\cdot242027/(3d)\rfloor=165$, then pull back through
  `11` to weight 497. Specialize to $A$ below $3d$ and
  $Z=B-2A^2$ below $4d$. The termwise precision assertions in
  [derive.py](../../chapter17/fourth/derive.py) use the extra precision
  gained by cubing. The test also checks that adding the cube of
  the old six-digit difference leaves only $-t^{236196}$ through
  degree **242027** exactly on the 224 selected stems.
* [Forward control](forward22.sh) starts instead with two length-16
  integer ghost rows, one from each branch of the first table, using
  the first free-digit choice. It appends three pairs separately to
  each row via the [two-unit update](../../chapter17/localization/README.md).
  Starting at $(d,h)=(5832,11664)$ and iterating $(3d,d+h)$ gives
  $(157464,87480)$, hence a last valid degree of **244943**.
  Both first-five lists agree. The temporary seed generator extends
  powers through $3^{19}$, which fits in a signed 32-bit integer.
  Twice this bound fits unsigned 32-bit and
  $23328^2(3^{19})^3<2^{128}$ bounds the packed cube.
  These routes share the ghost engine and transfer mathematics.
  Neither is a full-length independent ghost census.
* The full family has $2^{20}$ words. The comparison samples a single
  pair of endings per eligible stem. It gives exact maxima inside
  that list and lower bounds for the family as a whole. The same pair
  of endings also gives opposite flags on residue-zero stems. Those
  stems are outside this test. Full-family transcript counts,
  the earliest separating degree, minimum check counts and competing
  suffixes remain unmeasured here. The scalar middle flag rank remains
  three by the [same residue argument](../../chapter17/twenty/README.md).
  On either side of the 11-digit cut there are at least two free
  summands in the residue. Their possible sums cover the three trits.
  After permuting columns the resulting three-state block has ones
  off the diagonal and determinant 2.

## Next experiment

Freeze 242022 as the candidate three-erasure endpoint before expanding
to other endings. Use a projection by multiples of 27 and then nine.
The witnesses above show why extra pairs require full comparisons.
For the strongest witnesses 242010 is divisible by nine but not 27,
while 242016 and 242022 are divisible by neither. Even the finer
projection alone leaves them vulnerable. Add the missing degrees
before using the projection to exclude the surviving pairs. A projected
distance of at least four for all
opposite flags proves the upper bound. Otherwise recover exact differences
and retain the first real competitor with a later fourth change. Run
the identity and signed-label controls on the same family and cutoff.

The [twenty-digit scanner](../../chapter17/twenty/census.cpp) stores
$2i+v-1$ in an unsigned short and enforces $H\le32768$. Even 242022
requires $H=84559$ at depth 157464. Widen the row elements, the
precision guard and seed-length checks before reusing it. The
[seed generator](../../chapter17/localization/seed.cpp) also needs the
larger power table for 16 digits. Keep the earlier regression cases.
