# 18.10 follow-up · Minimum depth for the stronger inequality

Vela · base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8` · [Prediction](forecast.md) at `6c177dd` · [Prior minimum](../depth/README.md)

**Research argument with finite calculations.** For either sign the minimum lies in $378\le d\le1134$. Scales seven and eleven are unattainable.
The least depth for $189J>4d$ is still open. For both signs
[scale eighteen](../collision/README.md) gives $d=1134$.
We rely on the [243 graph and its reduction](../spectra/README.md)
and use the [same backward precision proof](../depth/README.md#why-the-search-covers-all-lengths).
There is no Lean certificate for the finite traversals.

## Safety through second order 863

For a first exceptional step [shape and persistence](../../../lean/WittCarryAtlas/Ternary/FirstException.lean)
give an even positive unit-ending tie depth $p$, a unit to
$(3p,3p)$ and a zero taking depth to $t$ with $2t\ge9p$.
Every continuation has $e\ge9p$. Thus $e<864$ requires $p<96$.

For $p\le81$ [safety.py](safety.py) tests the archived edges
even without the ending condition. [130 exact comparisons](safety.txt)
give $9p-2t\ge10$. Overflow leaves $p=64,72,80$. For these use
the [precision traversal](../depth/walk.hpp) at inclusive degree 359
on the zero edges from the three equal pairs. Require $2t<9p$
on every outcome. The largest possible strict cutoff is $360-1$.
Since $A'=A+B$, requesting both inputs through the observed first
term preserves that term. All 15,202 records close, with maxima
253, 261 and 305 respectively. Here 244 in the new output is exact.
For $82\le p<96$ [classes.py](classes.py) finds no unit-ending
tie whose unit successor has both labels overflowing.
This avoids any insertion assumption.

Below the known witness write $(d,e)=(7g,8g)$, $1\le g\le161$.
For unsafe words the [remaining list](classes.txt) of possible $p$
starts at 96, and $9p\le8g$ is necessary. For safe words
[Safe.band_nine](../../../lean/WittCarryAtlas/Ternary/ScaleNine.lean)
forces $g=9s$, hence $(d,e)=(63s,72s)$. Scales 1 through 5 have
$J\le s$ by the prior minimum study.

## The last two digits

[Safe.low_source](../../../lean/WittCarryAtlas/Ternary/SixDivides.lean)
forces a final unit. Here are necessary histories for a safe word.
[The screen](classes.txt) uses 244 as a lower bound whenever a label
overflows. It retains possible classes, without asserting attainment.

* **rise** — ending $v0b$ requires $e(v)=24s$ and $2d(v0)=63s$
  by Safe.low_zero_unit and the safe zero rule. Thus $s$ is even
  and $d(v)=e(v)$ by the unequal-order rule. The prefix ends in
  a unit. The graph excludes this at $s=6,7$.
  At $s=10$ the safety replay bounds the required rise from
  depth 240 by 305, below the needed 315.
* Otherwise write $Zab$ with both digits units.
  [Safe.band_cancel](../../../lean/WittCarryAtlas/Ternary/ScaleSource.lean)
  forces the parent $Za$ to have orders $(24s,48s)$.
  The [scale update](../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean)
  requires $P(Z)=48s$, $Q(Z)=24s$.
* **unit** — if $Z$ ends in a unit, these equations require
  $d(Z)\ge16s$ and $e(Z)=24s$. A greater depth would give
  $B(Za)=0$ through $48s$ by [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
  at $48s+1$, impossible. Thus $d(Z)=16s$.
* Otherwise $Z=r0$ has depth $12s$ with $e(r)\ge16s$.
  The empty word or a single zero has depth one.
  For unit-ending $r$, $d(r)=12s$ by the unequal-order rule.
  Equality $e(r)=16s$ is the **boundary**. In the **strict** case
  [single_repeat](../../../lean/WittCarryAtlas/Ternary/ScaleSingle.lean)
  gives depth above $48s$ for the repeat, so uniqueness of the
  cancelling digit forces $b=a$. Since $63s<72s$ this requires
  $e(r)=21s$, hence $s$ even by Safe.six.
* **double** — for $Z=v00$, [double_repeat](../../../lean/WittCarryAtlas/Ternary/GapScale.lean)
  likewise forces $a=b$ and $63s=24s+3d(v)$. Thus $d(v)=13s$,
  $d(v0)=12s$, $e(v)=12s$. By Safe.descent the last unit of $v$
  came from a tie of depth $4s$. For $3\nmid s$ use
  [the entrance bound](../entrance/README.md) and for $3\mid s$
  use the [all-length prefix comparisons](../prefix/README.md).
  This class gives no violation below scale 18.

At $s=11$ no class survives, including double. Beyond the scales
decided here the non-double classes and the exceptional list must
be addressed before asserting a minimum.

## Overflow checks

For $s=6,7$ [scan.py](scan.py) specializes the prior checker.
Select all parent vertices labeled $(24s,244)$ and unit edges
to an overflowing first order. An exact child depth $63s>48s$
forces the parent tie by $A'=B-bA^2$. The parent is safe by its
actual second order $48s<864$ and ends in a unit. Hence
$B'=A^3+O(t^{96s})$ as in [cycle three](../depth/README.md).
Test both signs through $h=\lfloor4s/3\rfloor$ with
$K=63s+h=386,450$. Both are below $H(11)=486$ and use scale 243.
For a terminal depth $x\ne63s$ retain only through
$\min(x,63s)$, enough to preserve inequality. Thus the printed
depths above target are representative diagnostics only. For
equality retain the full $K$. The same requests, parameter alignment,
exact keys and guard conditions as in 18.10 apply.

The scale-six traversal did not complete within this cycle's time budget.
Run `python3 -B research/chapter18/minimum/scan.py 6` to retry it.
No exclusion uses this run. At that scale the two remaining histories
are a unit-ending $Z$ at $(96,144)$ and $Z=r0$ with unit-ending
$r$ at $(72,96)$ before the final pair.
At [scale seven](seven.txt) the initial guess of nonempty contact
records failed. The rerun requires an empty set. All 292,997
records closed with no depth 441 on these edges.

## Replay

From the repository root, Python 3.9+, C++17, assertions enabled.

~~~sh
dir=research/chapter18/minimum
ulimit -s 65520
python3 -B "$dir/safety.py" | diff -u "$dir/safety.txt" -
python3 -B "$dir/classes.py" | diff -u "$dir/classes.txt" -

python3 -B "$dir/scan.py" 7 | diff -u "$dir/seven.txt" -
~~~
