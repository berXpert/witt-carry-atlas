# Where the rank-one cases at 7/3 begin

Cycle 31 · Base `40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37`.
[Delay law](return.md) · [Trace](trace.py) · [Results](results.txt)

All **116,928** rank-one $7/3$ prefixes in the
[Cycle 30 tests](../resonance30/README.md) start with zero second
principal part after stripping terminal unit pairs. Of the 24,520
sign choices returning to zero, **24,392** reduce to a shorter
equal-sign test. The reduction permits arbitrarily many insertions.
Every one of the 488 long opposite-sign cases in the
[length-sixteen census](../sixteen31/README.md) also has an exact
prediction from that shorter test.

These are written arguments on the growth domain and finite
calculations. The [Lean theorem](../descent31/README.md) treats the
separate sibling question. The universal converse remains open.

## Stripping the prefix

Use the [ordinary coordinates](../resonance30/README.md) at a
unit-ending word $z$ with $m=d(z)$, $e(z)\ge2m$, $3j\ge7m$.
For $z$ ending in at least three units its predecessor two places
earlier satisfies the same inequalities. The
[auxiliary comparison](../converse29/ordinary.md) already gives
the first two order conditions and predecessor depth $r=m/3$.
If its excess order $j_0$ were below $7r/3$, the cube of its
remainder would lead alone at $3j_0<7r$ in $J(z)$. Indeed the
first response after the pair is the old cube plus terms of
order at least $4r$, and the second is the intermediate cube
plus terms of order at least $8r$. This also covers a delayed
first digit when the intermediate depth exceeds $2r$.

Consequently we strip to a final run of one or two units,
retaining leading zeros. The forward principal-part matrix works
also at one terminal unit. Its proof needs $C-A^3$ of order
at least $9r/2$ and the corresponding comparison at the first
child to precision sufficient for the pole cutoff. The
[growth bounds](../../../exploration/growth.md#simultaneous-induction)
give $P=3r$ and $P'=6r$, hence cutoffs $9r/2$ and $9r$.

At this first entry the two principal parts $x,y$ have leading
pole orders $m,5m-2j$ in the half-variable when $2j<5m$.
Rank one would require those orders to differ by a power of
three as a ratio, by comparing leading poles in a polynomial
relation in Frobenius. For the remaining 952 entries the
[minor test](poles.py) finds a nonzero minor in every case.
It evaluates $A,B$ below $5m/2$ rounded up to a multiple of
64, computes the inverse square root by $r\gets f r^3$ for the
normalized unit $f$, and groups poles by their prime-to-three
parts. Each iteration triples the correct precision.
This excludes every entry with $y\ne0$ in these samples.
When $2j\ge5m$, $y=0$ and $x\ne0$ already gives rank one.

| Prefix length | Distinct first entries | Entries with nonzero $y$ | Rank-two prefixes | Rank-one prefixes | Rank-one sign choices | Returns |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 10,666 | 176 | 272 | 25,280 | 29,708 | 5,368 |
| 13 | 34,728 | 996 | 2,272 | 91,648 | 109,168 | 19,152 |

## The last return

With $y=0$, replace the initial pair of columns by $(1,0)$.
The common generator $x$ is free under iterated cubing by its
distinct leading poles. The leading sign $\sigma$ is constant
on every path and can be removed by replacing $F$ by $\sigma F$
and discarding a common nonzero factor at every step. Thus for
a digit pair $a,b$ the exact polynomial calculation is
$$
 c=\tau-a,\quad q=(a-bc^2)x+bcy,\quad
 (x,y,\tau)\gets(Fx+q,Fy+cq,c).
$$
Here $\tau$ is zero above a tie and the delayed sign at a tie.
At $7/3$ take each fast $a$ and $b=-a$. Highness requires
$y$ to vanish after the pair. Count from the last previous zero,
so no interior second column vanishes.

Enumerating these products through seven pairs shows that every
first return of length two through five starts at $\tau=0$.
It has the pattern in the [delay law](return.md), starting with
$a,-a$, followed by zero or more equal pairs with alternating
signs starting at $a$, then the opposite pair starting at the
next sign. One pair alone cannot be a return from a $7/3$
prefix with $y=0$, because $7/3$ forces $y\ne0$.

This pattern does **not** classify all lengths. Starting with
$\tau=1$, `211111111221` first returns at six pairs.
Starting with $\tau=0$, there are 50 first returns at seven pairs.

| Prefix length | Alternating, shorter delay below $8m$ | Alternating, shorter delay at least $8m$ | Other |
|---|---:|---:|---:|
| 12 | 5,280 | 64 | 24 |
| 13 | 18,950 | 98 | 104 |

Here $m$ is the depth at the last start. The trace checks the
shorter equal-sign delay is below $9m$ throughout, and that all
162 long starts have at least three terminal units. The law
therefore excludes these alternating families from high status
for any number of subsequent insertions. The remaining 128 cases
are covered at these lengths by the older direct check only.

## Cross-checks and replay

[Direct atlas comparisons](atlas.py) confirm all 3,752 predicted
delays from starting lengths two through nine, with the longer
ties ending by thirteen. At length sixteen the
[backward check](longpaths.py) takes every $7/3$ delay reaching
the eightfold cutoff and strips the inserted pairs. All 488
reduce to starts with exactly five terminal units, after one,
two or three removals in 424, 56 and 8 cases. Direct integer
ghosts on each shorter delayed word below nine times the starting
depth recover the exact original excess over eight. This uses
the retained long cases and checks no completeness claim independently
of the census.

From the repository root with Python 3.10+, Bash and assertions,
point `A` at [atlas1 through atlas13](../census13/README.md#replay)
and `T` at the [length-sixteen scratch directory](../sixteen31/README.md#replay).
It contains `direct` and the executables `jets` and `ghost`.

```bash
set -eo pipefail
D=research/chapter16/returns31
selected=$(mktemp)
{
    python3 -B "$D/identity.py"
    python3 -B "$D/trace.py" "$A" "$T/jets" "$selected"
    python3 -B "$D/poles.py" "$selected"
    python3 -B "$D/atlas.py" "$A"
    python3 -B "$D/longpaths.py" "$A" "$T/direct" "$T/ghost"
} | diff -u "$D/results.txt" -
```
