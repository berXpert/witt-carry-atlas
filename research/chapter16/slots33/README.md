# C16.55 · Two coefficient spaces at twelve and thirteen

Vela with Astra Researcher, independent review and Astra Lean.
Base 2a3fb9d85b97a0305ad905b4466570ab861bfaf9.

**Finite result.** The [frozen projection](FREEZE.md) gives both
kernel gains equal to 121 and 364. At thirteen the single last
intercept already has a **729 by 729 determinant of one** before
projection. The one-half limit remains open. Two ways of propagating
witnesses have different scopes.

* [Across cuts](propagate.md), a defect at the earlier cut costs
  at least two dimensions at the next cut of the same table.
  [Lean](../slotslean/README.md) verifies this for stack defect.
* [Across lengths](../odd33/README.md), a written Witt argument with
  an exact seed gives four independent odd witnesses at fixed cut
  two from length 69 onward. At the moving center we have only the
  finite chains below and the [earlier single witness](../oppositerecurrence/README.md#a-uniform-witness-in-the-sum).

## Frozen experiment

Work over the ternary field. For $q=3^n$, $j=\lfloor(n-1)/2\rfloor$,
$s=(3^j-1)/2$, set $X_n=0$ and take $U,V$ at $q+2,2q+1$ in
$Z_{n+1}$. The [two-slot identity](../oppositerecurrence/README.md)
gives $A=1-V$, $B=U+V-1$, $J=A+B=U$ and intercept $f_n=U-1$.
Use every suffix through digit $n-1$. Apply the same P to both
blocks, row x minus row $-x$ for $x<-x$ in lexicographic trit order.
Then $PA=-PV$, $PB=PU+PV$. The vertical stacks differ by an invertible
block change.

| n | $r(PU)$ | $r(PV)$ | common dimension | stack | $r(PB)$ | both kernel gains | both quotient gains |
|---|---:|---:|---:|---:|---:|---:|---:|
| 12 | 121 | 121 | 0 | 242 | 121 | 121 | 0 |
| 13 | 364 | 364 | 0 | 728 | 364 | 364 | 0 |

The kernel gains subtract $r(PB)$ or $r(PA)$ from the stack rank.
Both equal $r(PJ)$. The quotient gains are zero because each block
already fills the common codomain of dimension s. The same pattern
holds at [three through eleven](../opposite32/results.txt).
In the [independent audit](audit.txt) the $PU,PV$ stack minors
use all rows and suffix columns 486 and 488–728 at twelve, 1–728
at thirteen, numbered from zero. Their determinants are 1 and 2.

[lift.py](lift.py) returns actual suffix combinations. For the
reverse gain solve for $(PUz,PVz)=(e_i,0)$ and for the forward gain
solve for $(e_i,-e_i)$. Each system uses the same stack. Eliminate
its columns followed by the negatives of these targets, tracking the
relations. The script multiplies the solutions back and checks every
target, so the odd tests are just the individual row differences.
For cut $k<j$, take the targets indexed by x followed by $j-k$
zeros and place the same weights only on that zero tail. Direct
substitution in the raw tables verifies both identities at all
earlier nonempty cuts. [Digests](lift.txt) use one byte per trit
in target order, reverse before forward.

## Where the two spaces overlap

[Last-trit interpolation](../slotsreview/README.md) separates linear,
quadratic and constant parts in $X_{n-1}$. At twelve either
nonconstant part alone gives stack rank 242. At thirteen each part
alone fills its 243 coordinates in **both** slots. Together the
nonconstant parts have rank 364 in each slot but only 486 stacked.
Their overlap has dimension 242. The comparison of constant parts
on this common space has rank 242, removing the whole overlap.
The nonconstant stack alone certifies at least $486-364=122$
dimensions by rank subtraction.

A different comparison in [panel.txt](panel.txt) subtracts the row
at prefix zero from every other row. This quotients prefix functions
by constants and retains both parities. At twelve the two row spaces
have dimensions 242 and 242 with zero intersection. At thirteen they
have dimensions 728 and 728 with intersection **727** in dimension
729. Hence disjointness cannot be extrapolated to this larger test.
The sum of these two matrices has rank 727 at thirteen.

The raw intercept has rank 243 at twelve. At thirteen the
[previous 486 columns](../cuts31/README.md) extend to a basis of all
729. The [second elimination](minors.txt) gives determinant one.
Allowing the final digit adds the direction of the constant function
by the nonzero slope, so the scalar ranks stay 243 and 729.
These results concern one reading at these lengths.

## Following the same witnesses as n increases

The [test record](WITNESSES.md) separates the original column rule,
the additional search fixed before the new ranks, and the repair
experiments specified after twelve. None changes P. All indices
below are zero-based. Across an increase by two in n, both the row
and column families triple.

1. **Individual slots.** Interpolate the suffix and keep $3^{j-1}$
   columns, with arbitrary first $j-1$ exponents and then all squares.
   Both slots have independent columns at every length 5–13. At
   three U fails and at four both fail. Requiring the prefix to
   begin with 1 fails repeatedly, including for both slots at
   thirteen. [Pivot repairs](panel.txt) list omitted and added rows.
2. **Same coordinate rows.** Choose nine of the thirteen length-three
   representatives and append every tail of length $j-3$. Four of
   the 715 choices give invertible individual minors for **both**
   slots throughout 7–11. None survives twelve. Through thirteen
   [18 work for U and 9 for V](nested.txt) separately.
3. **One mixed row.** Keep eight coordinates and replace the ninth
   by the sum or difference of two unused ones, with identical tails.
   Of 25,740 choices, [39 work through twelve and 14 through thirteen](mixed.txt).
   For example keep 0,1,2,3,6,8,10,11 and take 5 minus 7.
   These individual minors do not certify disjoint row spaces.

### Joint minors

Keep the same nine-parent coordinate rule but double the columns
by also allowing a linear exponent at the last free trit. With
$t=3^{j-1}$ this gives a square stack of size $2t$. Order the
blocks U then V, the parents and tails lexicographically within each
block, and the suffix exponents lexicographically. A nonzero
determinant certifies both gains at least t **on the selected rows**,
and hence projected sum rank at least t on all rows. Removing rows
of the nuisance block can enlarge its kernel, so this implication
alone does not certify the full-table kernel gains.

[Six choices](joint.txt) survive 7–13. Two give determinant 2 at
**every** tested length, with parent sets
$$
 \{0,1,2,3,5,6,7,8,10\},\quad \{0,1,3,4,5,6,10,11,12\}.
$$
No complement of a projective line works through twelve.
[minors.py](minors.py) rechecks both chains by direct final
moments, retaining evaluations at the free positions. Changing
these to coefficients has determinant squared because the terminal
exponent has two choices. The check uses byte elimination in place
of the bit masks in [joint.py](joint.py).

## Evidence and replay

The [arithmetic](scan.md) uses a randomized product check. At twelve
and thirteen respectively the scanner checked 548,208 and 1,646,568
FFT products, with maximum rounding residuals below 0.0011 and 0.0020.
The stated conditional bound on a missed rounding error is below
$1.05\cdot10^{-18}$ for the two lengths together. [Comparisons](extract.txt)
match all 9,828 earlier coefficients at twelve, 354,294 earlier
intercepts at thirteen and twelve exact GMP words. The stored trits
are [pairs12.txt](pairs12.txt) and [pairs13.txt](pairs13.txt).
Their ranks and witness checks are exact over the field.

[Replay from the repository root](../../../CHECKS.md#two-coefficient-spaces)
with Python 3.9 or later and assertions. Full table regeneration is
separate. [Formal scope](../slotslean/README.md) includes the
conditional gain identities and the odd witness equivalences.
The [nearby-cut criterion](propagate.md#how-much-can-parity-hide)
and [fixed-cut witnesses](../odd33/README.md) are written arguments.
No GLN assumptions enter.

## Next test

Freeze the two displayed parent sets at fourteen, retaining suffix
endings 21 and 22. Check both determinants and report defects even
if both fail. This needs only the [four nonconstant formulas](../slotsreview/recurrence.md)
on the selected rows. A uniform lower bound $3^{j-o(n)}$ on the
selected stack rank **minus** t would suffice for C16.55. The
[relaxed countermodel](../slotsreview/recurrence.md) permits any
overlap when earlier ghost equations are dropped. The challenge is
to exploit those equations, or to construct independent odd
witnesses at slowly moving cuts by a method beyond square insertion.
