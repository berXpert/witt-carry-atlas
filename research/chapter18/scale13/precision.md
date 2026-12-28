# Eleven-unit rows · precision audit

Audit base `b98746a55b712f4703c04a29bf02ba478172e737` after the
D₈ shift correction. All endpoints below are inclusive. The
[reduction](reduce.cpp) returns stripped R,S at eleven units with
absolute origins 486,972. It certifies both **values through 652**
and the **Euler derivative of S through 814**. The derivative of
R can be wrong at 653. Use only the stated slots or prove that
the omitted terms cancel. These are research calculations.

## Why the offset 648 term is needed

Use the notation and rational ghost comparisons of the
[scalar calculation](README.md#the-surviving-scalar-cost).
Write ℓ for the leading sign at odd lengths, p for unit eight
and e for unit nine. Here brackets on a response denote offsets
from its ordinary baseline, even when its constant is zero.
The order estimates in this section use absolute degrees.

For C₉ through 1138 the first three scalar power limits are
10,21,31 from input orders at least 108,54,36. Beyond the shorter
value window the new surviving costs are −eT¹⁰ at position zero
and −T²¹ at position one. For C₁₀ through 1624 the limits are
10,15,30 from orders 162,108,54, so only −iT¹⁰ is new. The
[scalar checks](verify.py) include these coefficients before
differentiation. The earlier costs and the divided ninth powers
are outside both windows by the same bounds as before.

First, C₈ through 490 equals D₈³ + D₅²⁷. Indeed the preceding
orders 54,36,18 give limits 9,13,27, and the next bounds start at
81·12 and 189·6. The divided-cube cancellation applies below
10·54. The exact unit identity therefore gives

    B = D₈³ + N,    N = eD₈⁴ + D₅²⁷ + O(491).

The omitted products start at or beyond 540. Choose integral lifts
so the equality B = D₈³ + N holds, which is harmless in the
divided cube. Subtracting the scalar costs and the divided cube
then gives through 1138

    C₉ = A³ + D₆²⁷ + D₇²¹ + eD₈¹⁰ − D₈⁶ N.

Indeed the other cross term starts at 324 + 864 and N³ starts
at 1296. Thus the tenth powers cancel. The remaining difference
D₇²¹ − D₈⁶D₅²⁷ starts at 1134 and contributes only there in
this window, with coefficient ℓ(1−D₈[0]⁶). The sparse gaps of
D₇,D₈ exceed four. At C₁₀ use V = A³ + iA⁴ + O(810) instead.
The analogous tenth powers cancel through 1624, leaving U³ + D₇²⁷.

For D₆²⁷ in C₉ the archive supplies offsets 0 through 3.
Offsets 4 and 5 vanish by the sparse support of the five-unit
responses and D₆ = B₅ − digit₆ A₅². Offset 6 is needed at
27·42 − 486 = 648. By the [slot recursion](../support/README.md),

    D₇[18] = A[54] − p + eD₈[0]²,
    D₆[6] = B₇[18] = D₈[18] − pℓ D₇[18].

Here B₇ agrees with D₆³ at absolute degree 126. In particular
A[54] alone cannot replace D₇[18]. The all-ones prefix detects
that mistake. Thus the one correction at relative 648 is

    D₆[6] + ℓ(1−D₈[0]⁶).

In C₁₀ the omitted D₇ offsets 4 through 6 vanish by its sparse
gap. The remaining products in R,S use the existing data through
absolute degree 814. In particular U² at shift 162 uses exactly
the 491 coefficients through offset 490. Its later coefficients
are omitted, explaining the first possible R discrepancy at 653.
The longer derivative calculation for S in the scalar proof uses
only the available V coefficients through offset 328 in V²∂V,
and the other S products use U through 490 and V through 166.

## Effect on later rows

In the pair taking row 11 to row 13 call the digits i,j, write
H = S − iR² and v = H[0]. In stripped coordinates the first
output X through 1138 uses R,H through 652 at shift 486,
through 166 at shift 972 and through 379 in the cube. The
second output W through 1457 uses H through 485 in the cube
and fourth power. This is the input window of the
[cost scans](../cost30/plus.inc). For subsequent computations
that access placeholder coefficients higher than these bounds,
the separate route cancellations in each scan remain necessary.

For the level-eight endpoint itself use the notation of the
[last two pairs](README.md#last-two-pairs). Replacing R by R+δ,
ord δ ≥ 653, leaves X and W unchanged through offset 1058.
Changes in S beyond 652 through 814 are cubes, and hence
cannot change any relevant derivative since the first noncube
offset in R,H is at least 242. In the formulas below t marks
the stripped degree. The two routes of the R uncertainty give

    Δ∂P = −i(1+jv) t^486 ∂δ  modulo t^1301,
    Δ∂W = ijvℓ t^972 ∂δ      modulo t^1787.

Indeed ∂X uses the shifted fourth power and H², and ∂W the
shifted fourth power of H. All positive input offsets are at
least 162, and 653+162 exceeds 814. The first noncube offset of
P through 1084 is unchanged. For the remaining branches write
T = P + bY and z = Y[0]. Since T has gap at least 486, the first
possible effect on ∂Q is at 972+653 = 1625. The finite scan checks
that T vanishes from 487 through 647 and that

    a(1+jv) T[486] + b z j v ℓ = 0

on every branch whose tentative first hit reaches 1625. This
kills the entire change through 1786, since Y has no positive
slot below 486. The assertion is in [unit.cpp](unit.cpp), with
the extra parameters supplied only by the reduced scan. The
direct unit control already has the longer inputs.

## Regression checks

[precision.py](precision.py) compares all 2,048 unprefixed
eleven-unit words directly against integer ghosts through
absolute degree 1786. It checks both value windows and the S
derivative window and retains the first noncube failures at
offset 653 on binary indices 1068 and 1132. This finite check
does not replace the argument for arbitrary initial zeros.
See the [replay commands](README.md#finite-coverage-and-replay).

At code commit `91b431eec899fc4b07c0a7609eb47f370d461e97` the
403-state scan matched [reduced.txt](reduced.txt) byte for byte
with all late cancellation assertions enabled. The scalar and
endpoint replay matched [verify.txt](verify.txt), and the direct
eleven-unit comparison passed on all 2,048 rows. The preliminary
commit `c2a4886` lacked the first-slot translation in D₇[18] and
is superseded by the audited version.
