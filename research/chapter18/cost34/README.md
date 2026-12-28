# Cycle 34 · Linear sparse coverage and the 55-unit gate

Base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46` ·
[forecast](prediction.md) committed at `7b54338`.

[Complete sparse coverage](coverage.md) takes order m
pairs at precision m. In particular, at most $20m-38$
pairs suffice for $m\ge4$. The proof uses two blocks of
swaps and a finite three-slot calculation. It gives
actual words with arbitrarily many divisions and only
linear length. This research result applies to the sparse
projection.

At **55 units** the [delay construction](../delay15/README.md)
with $r=20$ gives the inclusive **lower bound**
$418\cdot3^{23}+4=39351848749690$ for trigger and discrepancy
class. The eight witnesses begin with `2111e21`, then
twenty pairs alternating 22,11, then 212, an arbitrary
unit and four equal units. Change just the last unit for
the opposite control. Sufficiency is open.

## Exact first gate

[Dynamic programming](gates.cpp) records the second
constant and six positive slot pairs, giving $3^{13}$
states at fixed first sign. Initially $X=2,Y=1$. Propagate
each multiplicity along all four pair choices, retaining
multiplicity even on coincident images. Update Y's constant
first and positive indices from high to low, so the previous X
slots are still available and the needed new Y slot can
be computed in place. These are the exact pair formulas
in [the proof](coverage.md). No prefix beyond six slots
can affect these outputs. Totals are $4^n$ after n pairs.

Before coalescing the last transition retain q to test
the branch. Use both raw choices of g, the [cycle 33
tests](../cost33/descent.inc) through $D_0$ and $C_1$,
and the [same sign multiplicities](../cost33/README.md).
The separate initial-zero-sign test uses the three-slot
table and a factor four for reversal and the free unit.
Its delay counters at indices 4,5 and silent through 5
are 67983830356, 21673131752, 20512347008.
For the nonzero sign use a factor two for reversal.
The [output](gates.txt) at 19 pairs reproduces the
preceding counts. At 20 pairs, i.e. a 41-unit prefix,
the nonzero-sign counts are as follows.

| Branch | Pass gate | First step | Still to test |
|---|---:|---:|---:|
| Delayed | 5132040224 | 3424956032 | 1707084192 |
| Opposite | 2904582414 | 2904582414 | 0 |
| Matching | 2563344718 | 1718979746 | 844364972 |

The predicted matching count equals the preceding gate
total. The new total is **10599967356**. Counts are for
these projected tests alone. Further descent requires
additional slots. In particular one cannot treat the
2551449164 remaining histories as midpoint cases.

## Two wide controls

[The check](controls.py) selects the two unprefixed
fifteen-unit inputs of the [independent ghost calculation](../ghost33/README.md).
It verifies all 16 associated oriented residuals per
prefix in the preceding descent file have the stated
cutoff and multipliers. Appending the pair $(sg,s)$
and using orientation $-s$, $g'=1$, resolves all 32
at comparison one. This is a check of those extensions,
without a classification of new residuals.

Here are the precision details for a second check on the
same two inputs. Use stripped series and the corrected
[eleven-unit reducer](../scale13/precision.md). Take R through
652 and S through 701. For the latter the absolute bound
becomes 1673. The scalar limits at orders 162,108,54
remain 10,15,30. In the divided cube comparison with
$V=A_9^3+iA_9^4+O(t^{810})$ in absolute degrees,
the discarded cross terms begin at
$2\cdot486+810=486+2\cdot648=1782$ or later.
The auxiliary $D_7^{27}$ now needs through offset seven,
still below its first positive slot at 18. The remaining
products at shifts 324 and 648 use at most 377 and 53
respectively. Thus the same calculation of S suffices.

With $V=S+R^2$ now in stripped coordinates, use the
[pair expansion](../delay15/README.md) for digits
$(-1,-1)$, then $(1,-1)$, writing $U=B-A^2$.
Through the indicated inclusive bounds the expressions are

| Array | Expression | Through |
|---|---|---:|
| A | $R^3+t^{486}(-R^4+V^2)+t^{972}R^5$ | 1187 |
| B | $V^3-t^{972}V^4+t^{1458}A_9^{27}$ | 1673 |
| X | $A^3+t^{1458}(A^4+U^2)+t^{2916}A^5$ | 3131 |
| Y | $U^3-t^{2916}U^4$ | 3417 |

Here $A_9$ in the table is stripped. The bounds describe
the expansion given exact inputs. The last Y coefficient
is used to test dependence. For the two controls
$R_0=1,V_0=-1,A_0=U_0=1$, $A_{486}=U_{486}=-1$.
R,S have no positive slots below 162 and A,U have
only slot 486 below 648. The replay asserts these facts.

Vary R,S from 653 by $t^{653}(r,s)$ and compare the
first 49 possible slots of each change, working modulo
$t^{49}$ after stripping the stated shift. Then
$\Delta V/t^{653}=s-r$,
$\Delta A/t^{1139}=s+r$ and
$\Delta B/t^{1625}=s-r$.
The linear change in $A^4+U^2$ is
$(A^3-AU)\Delta A-U\Delta B$. Its first multiplier
vanishes at zero and equals $-1$ at 486, with no other
terms below 648. This also explains why placeholder
A slots above 1187 in the product are harmless.
The change of $A^3$ begins at 3417, and the shifted
fifth power changes later. Consequently the change
of X from 3083 through 3131 is
$-(s+r)-(s-r)=s$, zero with certified S.
The forecast's first possible loss at 3083 therefore
cancels for these inputs. By contrast, Y at 3417
sees $r_0$ directly from $U^3$. The [three variants](controls.txt)
agree with the ghost through 3131 and 3416 respectively,
then realize all three possible Y trits at 3417.
These are formal perturbations of the available R jet,
without a claim of three distinct word realizations.

For the common multiplier the first nonzero dilation
is $3^6$ and the next coefficient is zero. Relative to
2187 the Y uncertainty at 1230 therefore has no
cancelling X term at dilation $3^7$. This is a direct
input limit if reading that far. Actual hits here are
already at offset 729. X beyond 944 relative to 2187
was not certified by this shortened calculation.

## Remaining work

Carry out the deeper minus divisions and the separate
plus analysis, classify midpoint forms, and check the
corrections on all initial-zero states. The projected
caps are $3^{19-d}$ for minus at depth d and $3^{15}$
for plus. The next scan must include every integral
$(2-3^{-j})K$ below $2K$ at its actual first cutoff K,
with the joint guard of [cycle 33](../cost33/README.md#conservative-replay).
If a surviving form approaches an input bound, recalculate
its own multipliers and precision. The two-control
cancellation depends on their particular signs and
slots. At twice K the nonlinear comparison itself needs
extra terms. Neither the gate counts nor sparse coverage
supply this missing calculation.

## Replay

Run from this directory with assertions enabled and GMP
available as in [ghost33](../ghost33/README.md#replay).
A prior degree-814 rows directory and four-line ghost
file can be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost32/triangular.py | diff -u ../cost32/triangular.txt -
python3 -B linear.py | diff -u linear.txt -
c++ -O3 -std=c++17 gates.cpp -o "$work/gates"
"$work/gates" | diff -u gates.txt -
python3 -B ../scale13/rows.py "$work/rows"
c++ -O3 -std=c++17 ../ghost33/ghost.cpp -lgmpxx -lgmp -o "$work/ghost"
"$work/ghost" >"$work/ghost.txt"
python3 -B controls.py "$work/rows/0" "$work/ghost.txt" | diff -u controls.txt -
~~~
