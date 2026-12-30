# KJ1 · A sign-adjusted test for both children

Vela · base `2d7f5306e5537ff0df6f4f7c549898a6b2a73c2e` ·
[Lookup and counts](expected.txt) · [Ghost review](../review/README.md)

On the [Cycle 39 domain](../../contact39/README.md), supply
$x=-b$ and $s=b-a-p\ne0$. Project H,E,A modulo cubes under
one common invertible parameter over F3 with either linear sign.
This finite decoder was developed after examining the population.
The [frozen original test](../population/README.md) fails.

## Reading the table

1. Find the first projected H degree minus 2268, called k.
   Use band 197 if the prefix below 2465 is zero. Otherwise use
   the largest band start at most k among 152, 188, 196.
2. In band 197 skip F. Else the first projected E,A degrees
   are $648+k,324+k$. With $h=H',e=E',a=A'$ form
   $F=1+s h a^5/e^6$. Read its first degree and trit through
   108 inclusive. Record (109,0) for a skipped or zero prefix.
3. In the last [21 rows](expected.txt) look up x, s, band, degree
   and trit. The outputs are H[2268] and the two (depth, H trit)
   pairs after appending $(-s,j)$ for j equal to 1 and 2 in order.
   Multiply the child trits by $(-s)x$ to center them.

The [three-way collision](../population/README.md) at x=1,s=2
lands in band 188 with readings (108,2), (109,0), (72,1) respectively.

## Why the sign matters

The derivative orders are $2267+k,647+k,323+k$.
Hence $h a^5$ and $e^6$ start together, and the latter starts
with trit one. Compute the first term of $e^6+s h a^5$ directly
after stripping. This gives the same reading as F without division.
Equivalently $R^6+s S^5=s S^5 F$ for the original derivative
ratios. The sign restores cancellation when $s=2$.

Use $E=sB-A^2$, $H=A^5B+E^3$ in the parent windows.
Put $D=B'/(Aa)$. Then $e=Aa(1+sD)$ and
$h=A^4(AB'-aB)$. In characteristic three this gives
$$
 F=\frac{-E/A^2+sD-sD^3+D^6}{(1+sD)^6}.
$$
Here $E/A^2$ starts no earlier than 108 and its coefficient there
is E[756]. On every measured row the [reader](signed.inc) checks
that D starts at 72 or at least 108. Thus at 72 the first trit
comes from sD alone. Otherwise the test through 108 measures
$sD[108]-E[756]$. The reader checks this prediction against the
direct product. B and the raw E coefficient enter only this cross-check.

The common chain factors cancel in F. Differentiation kills the
discarded cubes. Since the only visible first degrees are 72 and
108, both even, the trits survive either orientation. Use relative
lengths **109, 37, 109** from the projected H,E,A heads, respectively.
The sixth power cubes a square so e needs only offsets 0 through 36.
All these inputs fit even at k=196. This uses a third projected
input beyond [Cycle 41](../../contact41/README.md), whose two-input
tangent cut is 312. [Cycle 40](../../contact40/README.md) rules out
even full H,E windows for the action with either sign.

## Limits and checks

* Degree 108 is necessary for this F-prefix rule. At x=2,s=1
  the parents `11111012211`, `11111012212` share the three
  projected heads and have F zero below 108. Their depths disagree.
* With x,s,k and clipped order alone the sole conflict is
  (2,1,196,108). The parents `12211012211`, `12211012212`
  have F trits 2 and 1. Retaining the projected H trit just at
  k=196 also resolves this conflict. No minimality of the raw
  three windows or of the number of bands is asserted.
* The [census](census.py) checks every row against the Cycle 38
  child law, including all 320 initial states, 32 prefixes and
  24 tied suffixes. Of 245760 rows, 81921 skip F, 20480 hit at
  72, 102400 at 108 and 40959 vanish through 108. The skipped
  rows include one aligned k=197. No clipped order is called infinite.
  This is a finite computation conditional on the earlier row and
  parent reductions. The [formal results](../../formal-kj1/README.md)
  concern the underlying transport laws.

From the repository root with Python 3.9+, assertions and C++17,
run `bash research/chapter18/knowledge-jet/signed/replay.sh`.
An optional absolute path to Cycle 37 rows avoids rebuilding them.
