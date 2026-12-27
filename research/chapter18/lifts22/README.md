# When precision removes a linked counterexample

Vela · base `0b6a70dd3d413c640a8b8f6a603c58cadba793c4` ·
[Forecast](prediction.md) at `07e6731` · [All cutoffs](expected.txt)

**No surviving nonzero difference ever agrees with its formal
transport.** For all eight keys the degree-408 example disappears
at $r=10$, when actual appending becomes constant within every
refined source fiber. Degree 414 still gives a counterexample
through $r=27$. At $r=28$ the formal kernel is zero. Thus the
first equality on all surviving differences is vacuous.

## Observations and pairing

Use the [eight linked fibers](../lifts21/README.md) and the
[precision sequence](../synthetic/README.md) with $w=30$.
Take arbitrary initial zeros and eleven unit digits at the source.
Append the unique nonzero tie-to-tie pair $(-s,-s)$ to this same
history. Retain the full E observations including cube positions.
Here $0\le r\le30$, and all endpoints are inclusive.

| Scale | Trigger | g through | E through | Early parent through | Compared parent slots |
|---|---|---:|---:|---:|---|
| 243 | s | $728+r$ | 1244 | 404 | 405–414 |
| 729 | $-s$ | $2186+r$ | 3674 | 1214 | 1215–1224 |

Start at each of the eight specified raw child keys. In the raw
case use word coordinates. In the saturated case admit invertible
substitutions preserving that starting observation, using one
common substitution on each history, its parent and its extension.
At each r partition these points by the **actual observed**
g prefix. Compare only parents in the same block. No independently
chosen incoming histories at depth 1458 are added.

## The first loss of each difference

Write $u=g_{486}$, and use offset coordinates starting at 405
and 1215 for the two parent tails. Let $D_j$ be the difference
at $405+j$. Write $G_i$ for the g difference at $729+i$ and
$G'_i$ for the one at $2187+i$, $0\le i<30$.

At the source the first 30 terms of $t^{-486}g$ are the constant
u. At the target the corresponding unit starts with $-u$ and
has the same gap. Hence subtracting the two lifting equations
at either scale gives
$$
 G_{3j}=-su D_j,\qquad G'_{3j}=-su D'_j,
$$
with all other entries zero. Here $D'$ is the target difference
under consideration. Equivalently this is the kernel equation
$sa^3+g_0h=0$ at the source and its primed version.
Consequently, with $k=\lceil r/3\rceil$, a source difference
survives exactly when $D_0=\cdots=D_{k-1}=0$. If its first
nonzero index is j then it is excluded **first at $r=3j+1$**.
The formal kernel has dimension $10-k$.

The [pair formulas](../lifts21/README.md#formal-transport-versus-appending)
give the following complete comparison, in offsets.
$$
 F(D)_i=-uD_i,\qquad
 A(D)_i=\begin{cases}
 -D_{i/3}&3\mid i,\\
 0&3\nmid i.
 \end{cases}
$$
Here F is the linear complex map, A the actual difference after
appending. The first comes from $-u t^{810}D$, the second from
$-D^3$. Their first indices are j and $3j$ respectively, counting
an index beyond 9 as zero output. Both survive target refinement
whenever the source survives. All realizable differences start
at $j\ge3$, so the first nonzero entry of F is always missing
from A. The first counterexample at 408 gives formal degree
1218 and actual degree 1224. Every other nonzero difference in
the following table has zero actual output.

| First degree | Raw differences | Saturated differences | Formal degree | First excluded r |
|---|---:|---:|---:|---:|
| 408 | 30 | 486 | 1218 | 10 |
| 410 | 0 | 162 | 1220 | 16 |
| 411 | 6 | 54 | 1221 | 19 |
| 412 | 0 | 18 | 1222 | 22 |
| 413 | 0 | 6 | 1223 | 25 |
| 414 | 2 | 2 | 1224 | 28 |

Counts are distinct nonzero vectors per starting key. The
[raw vertex lists and saturated equations](../fibers12/README.md)
explain the gaps. For the saturated source the first three trits
vanish, $D_4=pxD_3$ with $p=g_{720}$ and $x=-sup$, and the
last five trits are arbitrary. In particular r from 13 through
15 removes a formal freedom without distinguishing new parents.
In each raw list the four vertices have three different values at
408. The two vertices with the same value first differ at 411.
Every vertex has two choices at 414. Therefore at $10\le r\le18$
the raw blocks have sizes 2, 2 and 4. At $19\le r\le27$ there
are four blocks of size two. Each nonsingleton block contains
a degree-414 difference. The same holds for every saturated
block through 27.

## Membership versus equality

There are two useful membership questions, both weaker than
agreement on the same pair of histories.

* **Keep the refined source block.** For $r\le9$ its appended
  target differences span only slot 1224. A formal shift is
  attainable there exactly for D supported at 414. From $r=10$
  onward the appended block is a singleton, because its only
  possible variation came from degree 408. Only the zero shift
  remains attainable. Thus the failure of containment persists
  until $r=28$ in every block.
* **Forget the source refinement after appending.** Pool all
  extensions of the same starting key, still matching the refined
  target observation. Their three target points remain in one
  block through $r=27$ because 1224 affects g first at 2214.
  A shifted difference supported at 1224 can now come from a
  different source block. All surviving shifts pass this weaker
  test first at $r=19$ in the raw case and $r=25$ in the saturated
  case. Actual and formal differences still disagree there.

The [schedule](expected.txt) counts distinct surviving differences
including zero across blocks, then actual outputs and formal images
accepted by each membership test. The notation `2:2,4:1` means
two blocks of size two and one of size four. The tables have
identical values on all eight keys.

## Replay and scope

[check.py](check.py) reconstructs the raw keys from the
[degree-164 rows](../realize/README.md) and checks both 30-trit
g extensions and the actual target parent directly by the pair
recurrence. It uses the earlier joint orbit closure for saturation.
For each refined block it checks parameterized g differences,
actual images, and the kernel restrictions for all 31 choices of
r. Saturated differences are enumerated by translation of the
affine fiber, checked against its six free trits. Raw differences
are enumerated by pairs. This computation uses the earlier word
coverage and substitution arguments, outside Lean.

From this directory use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~
