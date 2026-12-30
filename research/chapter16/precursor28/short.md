# Which short windows does the reduction settle?

Work before a first exceptional zero. In the
[short-window notation](../fifteen/short.md) take $s=v0pab$ and
write $T=A(v), U=B(v)$ and $x=o(T)$. Assume $v$ ends in a unit.
The entry of $v$ is obtained by stripping pairs of units from
the end until the final run has length one or two.

**Conclusion for every entry of length at most thirteen.** If
$e(v)/x$ is $5/3$ or $14/9$, then $s$ is not high. There is
**no bound on the number of stripped pairs**. This uses the
[written reduction](README.md) and a finite calculation at the
entries. It is not a census of all words of an arbitrary length.

## Why these two ratios occur

Use $O(r)$ for order at least $rx$. Set $X=A(v0)=T+U$,
$V=B(v0)$ and $M=A(v0p)=V-pX^2$. Write $z=v0p$. In both
ratios $o(V)=3x$ with $V=T^3+O(7/2)$ and $C(v0)=U^3+O(6)$,
using [growth](../../../exploration/growth.md#simultaneous-induction).
Indeed $C(v)$ agrees with $T^3$ below $9x/2$ and the cubic
comparison at the zero reaches at least $7x$ since $9e(v)/2\ge7x$.
The leading term of $B(z)$ is $pT^4$ to weight four. For a tie
at $s$ this forces $a=-p$ by the
[three-unit reduction](../converse/README.md#three-units).
Then $c=a$ is the delayed sign at $s$ and
$$
 J=B(z)-pM^2=U^3+X^5-X^2V+O(6).
$$
In fact $X^3-V=O(7/2)$ and for $14/9$ this is $O(32/9)$
by the zero identity. Thus $o(J)=3e(v)$ in either row.

As in the [opening test](../../../exploration/two-units.md#3-the-opening-test),
a high stem requires $o(E)=15x$ for $E=A(sc)$. For $a=b$
this requires $o(J)=5x$ and for $a=-b$ it requires $3o(J)=14x$.
The estimates of the [short-window expansion](../fifteen/short.md)
hold here at every length. In the two shifts giving $C(z)-M^3=O(10)$
the original error has order at least $9P(v)/2=27x/2$.
The three subsequent units use the same $C(za)$ comparison below
$18x$ as in the opening test.

### Ratio 5/3

Use $a=b=-p$. By the [prefix comparison](../fifteen/short.md#a-test-at-the-prefix)
the first difference of $A(s)^2E$ and $X^{27}$ comes at $27x+j$
if $j=o(T^5+U^3)-5x<x$. This is strictly before the required
$30x$. The equal-sign case has $j=0$ at every return by cubing
the two leading terms. At opposite signs the new test leaves
at most one word per entry to check at precision beyond $x/3$.

### Ratio 14/9

Here $b=p$ and the two leading terms of $E$ can cancel at $14x$.
The [short expansion](../fifteen/short.md#removing-the-first-two-signs)
gives
$$
 E=J^3-M^7+O(14+2/3)=U^9+pT^{14}+O(14+5/9).
$$
Indeed the next mixed term has weight $10+14/3$.
In the seventh power replace $M$ by $-pX^2$ at relative
precision one and $X$ by $T$ at relative precision $5/9$.
In $J^3$ the correction to $U^9$ is even later because
$X^2(X^3-V)=O(50/9)$. Therefore only $p=-\operatorname{lc}U$
needs a second term. For this sign, with $j=o(T^{14}-(\operatorname{lc}U)U^9)-14x$
the delayed order is $14x+j<15x$ whenever $j<5x/9$.
The equality $j=5x/9$ is outside this strict calculation.
The new test leaves at most one word per entry requiring precision
beyond $5x/18$.

## Evidence

In either ratio the strict band $3/2<e/d<2$ persists under
unit pairs. It also propagates backwards across a unit when
the parent ends in a unit, by the [band rule](../../../exploration/entry-sources.md#1-exact-source-classification).
Thus the entry retains the ratio. A word made entirely of units
starts at a tie and cannot be in the strict band. Retain all
leading zeros in the entries.

[Entry generation](entries.py) checks the equal-depth zero
condition throughout the atlas and takes every such final run
through thirteen. It recomputes the coordinates from
[integer ghosts](../../../exploration/fast_suffix.cpp) with
exclusive cutoffs $7k$ and $21k$, respectively. These include
the retained windows and the two wider comparisons at the entries.
The [checker](check.py) works over the ternary field. Its
convolutions use integer slots of capacity strictly larger than
four times the output length. It follows both second signs when
the first sign has no off-grid term in $M$. Thus a three-node
check consists of the entry and two children. Every longer path
is accounted for by the proof.

| Ratio and signs | Entries | Long at entry | Three-node checks | Long on proper extensions |
|---|---:|---:|---:|---:|
| $5/3$, opposite | 6,384 | 2,209 | 440 | 0 |
| $5/3$, equal | 6,384 | 0 | not needed | 0 |
| $14/9$, either | 6,456 | 2,980 | 256 | 0 |

Long means reaching $x/3$ or $5x/18$ respectively. **None**
reached the wider threshold needed here. The disappearance of
long matches on every proper extension in these samples is
stronger than the general conclusion. The proof allows a single
long match at a positive number of pairs for a new entry.

The observed maximum $j/x=4/9$ in the first ratio does **not**
extend to all entries. The [earlier signed collision](../../../exploration/signed-cancellation.md#a-pair-of-words-that-isolates-the-sign)
at `10202111021001222022` gives $j/x=65/144>4/9$. The replay
independently checks $x=11664$ and $j=5265$ there using the
exclusive cutoff 27216. Safety uses the cited construction. Since this is
still below one, that entry passes the wider comparison and this
paper argument excludes every proper unit-pair extension as well.

The result does not rule out an exceptional entry outside the
cutoff. It leaves the $3e(v)=4x$ alternatives, zero-ending
prefixes including the equal-order comparison, ordinary windows
and exceptional zeros separate. No new Lean theorem is claimed.

## Replay

From the repository root with Python 3.10+, C++17, GMP, assertions
enabled and [atlas1 through atlas13](../census13/README.md#replay)
in `$T`, run in Bash

```bash
set -eo pipefail
D=research/chapter16/precursor28
scratch=$(mktemp -d)
c++ -std=c++17 -O3 exploration/fast_suffix.cpp -lgmp -o "$scratch/ghost"
python3 -B "$D/entries.py" "$T" "$scratch/ghost" |
    python3 -B "$D/check.py" | diff -u "$D/results.txt" -
```

With Homebrew GMP on Apple Silicon set `CPATH=/opt/homebrew/include`
and `LIBRARY_PATH=/opt/homebrew/lib` in the compiler environment.
