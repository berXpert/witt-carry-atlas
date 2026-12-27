# One differential test recovers the missing parent choice

[Parent windows](README.md) · [Orbit study](../orbits/README.md) ·
[Replay](differential.txt) · [Code](differential.py)

At $(486,972)$ write $s$ for the leading sign of the second child
response. With the [usual orientation](../tripling/README.md), read

$$
 (u,v,w,r,p)=(g_{486},g_{648},g_{702},E_{1134},E_{1188}).
$$

Set D to one if $E'$ has any nonzero term through degree 1243,
and zero otherwise. The last digit is given by

$$
 b=\begin{cases}
 s & D=1\ \text{or}\ (v=-u,\ w=r=p=0),\\
 -s & \text{otherwise}.
 \end{cases}
$$

In particular the missing parent coefficient $B_{648}=b+s v$
now follows from child data alone. This rule is fitted to and
verified on the [684 orbits](../orbits/expected.txt). The transfer
to arbitrary lengths uses the [source classification](README.md).
It is a finite research argument at a specific depth. We have no
proof of the same rule at other scales.

## Why use a derivative?

An ordinary order cannot distinguish [two equal orders of 1233](../tripling/README.md#why-exact-order-cannot-repair-last-digit-recovery).
In characteristic three the derivative ignores all powers divisible
by three. Equivalently D tests whether E fails to be a cube modulo
$t^{1245}$. Indeed every coefficient is its own cube. By the chain
rule $(E\circ f)'=(E'\circ f)f'$ with $f'$ a unit for every
invertible substitution. Thus this bit is intrinsic. The first
nonmultiple of three, when present, has index $1+\operatorname{ord}E'$.
The replay uses 1245 as a sentinel for no such index through 1244.

There is also a test on g. The parent relation $E+g^2=sA^3$
holds below 1296. Differentiating gives $E'=gg'$ below 1295.
As g starts at 486, the bit says precisely that $g'$ has a term
through 757. This alternative extends the g window through 758.
The sharp E endpoint assumed g only through 728.

## What is the cost?

* In the menu of the trigger, the eleven early coefficients and D,
  the digit costs seven fixed or seven adaptive readings. The formula
  uses the unique smallest fixed set. Adding signed directed contact
  raises the fixed cost to eight. Reading $g_{720}$ as well suffices.
  Adaptive depth stays seven. The code tests every subset, then
  minimizes the maximum depth of a splitting query recursively.
  It labels signed contact by comparison slot and normalized sign,
  using the [third-scale formula](../tripling/README.md).
* When each raw coefficient costs one, computing D has a cost of
  its own. For the digit together with $B_{648}$, the fixed cost
  lies between **18 and 20**. The [canonical lower bound](../orbits/README.md#canonical-comparison-and-costs)
  applies because a fixed raw list must also handle canonical
  representatives. For the upper bound use the trigger, all six
  early g positions, $E_{1134},E_{1188}$ and the eleven E positions
  in the last line of the replay. The first nine readings determine
  whether the exception $v=-u,w=r=p=0$ holds. In groups allowing
  both digits, every possible first nonmultiple index is in the
  eleven-position list. A hit there gives $s$, silence gives $-s$.
  In constant groups use the group answer directly. Those same
  first nine readings already determine signed contact by the
  [seven-position test](../tripling/README.md#why-another-comparison-appears).

Only the first nonmultiple index needs to be invariant in the latter
argument. Later coefficients can change. No cost is charged for
forming g and E.
