# Moving the cut across the first zero

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34` · [Forecast](prediction.md) `a4a60af` · [Check](check.py) · [Output](expected.txt)

**Theorem.** Start with either `122211211` or `211112122`. Append

~~~text
11 | k arbitrary unit pairs | 2112121222
~~~

Exchange 1 and 2 throughout the appended part for the second seed.
For either seed separately, only the empty insertion attains the record
among ties. In particular the equality block does **not** rotate to
`1122`. For k positive the first graph hit is at most $54/153$ of the
target offset for the first seed and $253/459$ for the second. These
are upper bounds on offsets, not on $J/d$. We use the chapter's
response windows in the original word parameter.

## What changes at the cut

Write $D=t\\,d/dt$. Use [the centered rows](../blocks/README.md#the-row-and-its-valuation)
and orient both seeds to first sign $x=-1$ and second sign 1.
Direct ghosts give the following orders on the stripped rows A,B
for both seeds.

| Normalized pairs read | Scale | Second sign | ord DA | ord DB |
|---|---:|---:|---:|---:|
| none | 81 | 1 | 82 | 136 |
| 11 | 243 | 0 | 244 | 568 |
| 11 then 11 or 22 | 729 | −1 or 1 | 892 | 1216 |
| 11 then 12 or 21 | 729 | −1 or 1 | 730 | 1216 |

At the new cut B has order 162. The oriented tie formulas for K and W
do not start here. An immediate loss gives $892-729=163=1+162$.
For re-entry without loss use the [entry from zero](../contact22/README.md#enter-from-zero)
with $m=243,w=162$. In particular K starts at 486 while W starts
at zero. Later visits to zero require restarting at the last one.

## Why one common power must be lost

Put $Tg=g^3$. Pull the final graph row back to the **old** cut
before 11. Let d be its common T-adic valuation. Assume silence
at the negative sparse offsets, since any earlier hit suffices.
Then the primitive first constant at the old cut is zero by the
[seed equations](../contact21/README.md#a-forced-boundary-coefficient).

Write R = `2112121222`. If the second trit entering R is 1 the
final trigger is zero. For 2 the suffix valuation is two, so the
$k+1$ earlier pairs give $d\\le k+3$. For zero the row is
$$
 T^3(-T-xT^2,1+xT^3).
$$
These are five applications of the [row rule](../blocks/README.md#the-row-and-its-valuation)
for each entering trit, checked for both x. The forecast incorrectly
predicted a zero first polynomial. Its linear coefficient is −1.

Suppose $d=k+4$. Every earlier pair must gain one T. For $k>0$
pull back first through the last inserted pair a,b. Its output
trit is zero, so b drops out. Divide the resulting row by $T^4$.

* If $a=-1$, the first polynomial starts at degree two and the
  second has constant one. The next reverse step gains one T but
  leaves first constant $a' x\\ne0$ after division, where $a'$ is
  that step's first digit. This prevents another gain, or violates
  the seed equation if already at the old cut.
* If $a=1$, the row is $(T+x)^2(T,1+xT)$ and the current trit is 1.
  The [forced reverse transitions](../blocks/README.md#the-forced-digits)
  now apply to the k remaining pairs. They must alternate back to
  trit 1, beginning forward with 22. Their actual first pair is 11.

Thus $d\\le k+3$ for every nonempty insertion under sparse silence.

## Convert the loss to a graph hit

The target is $51\\cdot81\\cdot3^k$. The first seed has a forced
[boundary coefficient](../contact21/README.md#a-forced-boundary-coefficient)
at $54\\cdot3^d$. For the second seed the initial 11 has $e=0$
and reaches zero before the first loss. The [first-loss proof](../contact22/README.md#stop-at-the-first-pair-that-loses-a-power)
needs only the bound on d just proved, the initial seed equation
and the pair updates. With i pairs before the loss, $i\\ge1$,
$h=81\\cdot3^i$ and $j=d-i$, the hit is no later than
$$
 (h+10)3^j\\le253\\cdot3^{k+2}.
$$
Both bounds are inside the graph window and give the stated fractions.
For k zero the original record words are unchanged.

## Even a free continuation cannot restore equality

**Stronger result.** For either normalized seed, fix the first pair
to 11 or 12 and take **any** remaining unit pairs, for $6+k$ pairs
in total with $k>0$. The same strict bounds hold among ties. In
particular, this excludes nonempty insertions anywhere after the
first pair of the original suffix, even at its end.

Here is a finite proof using [reverse rows](cuts.py). The two
[additional forecasts](prediction.md) preceded the respective
computations in commits `6d47ab1` and `e13222c`.
Only the case $d\\ge k+4$ needs exclusion. Out of $6+k$ reverse
steps, at most two can then fail to gain a power of T.

1. Start with either final trigger s and row $(1+sT,s-T)$, since
   $x=-1$. Keep the current second trit z, loss count and primitive
   row $(U,V)$. Multiplying by the pair matrix with $e=bz,c=ax$
   changes z to $z+a$ in reverse. Divide by T exactly when $U_0=0$,
   otherwise increment the count. Discard counts above two. Degree
   increases by at most one on a loss and cannot increase on a gain.
   So **four coefficients per entry are exact**.
2. For n arbitrary trailing pairs take the union over all four
   possible reverse steps n times. Pull back once more through
   11 and impose the necessary seed equations
   $z=1, U_0=0, U_1=V_0, U_2+V_2=U_3$. Using 12 instead is
   identical because the required output trit of this pair is zero.
3. The [exact sets](cuts.txt) before this last pullback have sizes
   2, 7, 22, 44, 47, 16, 12, 16, 12, 12 for n from 0 to 9.
   Only n = 5 permits a seed state. The set at n = 10 equals the
   set at n = 8, including all trits and coefficients. The update
   is deterministic on sets, hence this covers every n.

The first pair takes the sign to zero without loss, so the same
first-loss estimate applies. The first seven output lines also
test each original cut independently by closing under one or more
arbitrary reverse steps between its fixed suffix and prefix.
Only the old cut admits a nonempty return under the two-loss budget.
Acceptance is necessary for matching the record and by itself gives
no positive-coefficient test.

## Replay

From this directory with Python 3.9+, C++17 and GMP run

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B cuts.py | diff -u cuts.txt -
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The ghost cutoff is eight times each scale, at most 5832 inclusive.
The sparse census uses the first seed through eight inserted pairs.
It also represents the second because the oriented sparse inputs
agree and the same updates apply. Eight insertions pass sparse
silence at five pairs. The proof uses positive offsets to exclude
those and does not depend on a length cutoff.
