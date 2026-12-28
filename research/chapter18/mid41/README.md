# A growing interval with simultaneous arithmetic readings

Base b3fe23e78c8f54234afe098c09cd9bc56cbff045. The [forecast](prediction.md)
preceded the finite checks. This is a research argument.

For all sufficiently large m set q = floor(√m / 4), w = floor((log₃ m)/4).
There is an explicit interval J of w adjacent slots strictly above m/2
and at most m. At **every exact length n ≥ C m pairs** for an absolute C,
prescribe both sparse coefficients on slots 1 through q and on J, together
with Y₀ and the four arithmetic readings. The same prefix and suffix
suffice for every assignment on J once the other targets are fixed.

Use [cycle 40](../mid40/README.md) conventions after the initial unit −ℓ
and n unit pairs. With M = 3ⁿ the slots are Xⱼ = A[3M−M/3ʲ],
Yⱼ = B[5M−M/3ʲ], X₀ = ℓ. The readings are A[3M], B[5M] and the two
versions of A[3M+1], without leading zeros and with any positive number
of leading zeros. One unit word serves all these initial zero counts.
No interior zeros are allowed. Slots in the gaps can vary.

## A relative lift

Work on the Y₀ = 0 fiber with the positive loops preserving either
midpoint zero or (1,0) and both offset trits from [cycle 36](../mid36/README.md).
Use x for slot degree, H = diag(1,−1), K with rows (0,−1),(1,0)
and S exchanging the coordinates. Then [H,S] = K and [K,S] = H.

Take the least k ≥ m/2 among t, (3t−1)/2, 2t over t = 3ʳ ≥ 3.
Consecutive ratios are at most 3/2 so k ≤ 3m/4 for large m.
There is an O(k) pair loop U = I + xᵏH + O(x^(k+1)) by the
[cycle 40 nilpotent powers](../mid40/README.md) for the middle case,
or by cubing repeatedly from degree one or two for the other cases.
Take the greatest odd b below r−5 log₃(r+1). Put

    d = (3ᵇ+1)/4,   i = k+d.

Then √m = o(d) and d = o(k). A [cycle 39](../mid39/README.md) direct
pulse W = I + xᵈS + O(x^(d+1)) costs O(d b³) = o(k) pairs.
UW and WU first differ by xⁱK. They share a nonidentity baseline.
The [signed weight](../mid40/weight.md) of i counts the nonzero balanced
ternary digits of 2i. In the middle case 2i = 3^(r+1)+(3ᵇ−1)/2 has
weight b+1. Otherwise 2d = 3ᵇ−(3ᵇ−1)/2 has b negative low digits
and a separated high part from 2k for large m. Thus the weight is
log₃ m − O(log log m). Its concentration at the low end matters for
prefix density. This construction does not give an arbitrary identity
pulse at i.

## Rotations

Set P = 3^(2w), D = P/3, B = q+D+w and J = [i+q+D+1, i+B].
For large m, B ≤ √m, B < d and i+B < min(2k,m).
Use the 14-pair degree-one S word V and the least power of three N ≥ 2k.
In matrix order, with rightmost acting first, form

    R_h = V^h U V^(N−h),  T_h = V^h U² V^(N−h),
    F_h = R_h W T_h,      0 ≤ h < P.

Lengths are equal and O(k). Modulo x^(2k), V^N = U³ = I by cubing,
T_h is inverse to R_h and (R_h−I)² = 0. Thus F_h = W + [R_h−I,W−I]
since the term containing two factors R_h−I vanishes. In particular
F_h−I starts at d. For h'−h = δe with e a power of three and δ prime
to three, e ≤ D. Conjugation by V^(δe) = I + δ xᵉ S + O(x^(e+1))
changes R_h first by −δ x^(k+e) K. Consequently

    F_h' − F_h = −δ x^(i+e) H + O(x^(i+e+1)).

The leading matrix is invertible. Every difference starts at least at i+1.

## Selecting one prefix

Reserve the [cycle 36 suffix](../mid36/README.md) to obtain Y₀ and
the prescribed midpoint, adjusting offset signs beforehand. Its affine
sparse action has linear part L with invertible constant. Undo the suffix
through q. The F words preserve these low slots. Give the input column Z
these predetermined coefficients and choose the two trits independently
and uniformly at each slot q+1 through B. Every choice is realizable
with the required pre-suffix readings on Y₀ = 0 by
[cycle 38 coverage](../mid38/README.md) at width B, costing o(m)
by its subquadratic bound and allowing every larger exact prefix length.
No randomness of actual words is assumed.

Let π project to J and p_h = π L(F_h−F_0)Z. For distinct parameters
the difference at each s in J reads Z at s−i−e through an invertible
matrix plus earlier slots. These input indices are consecutive and all
in [q+1,B]. Thus the probability of p_h = p_h' is exactly 1/P by
triangular elimination, independent of any uncontrolled higher slots.
The expected number of ordered equalities including the diagonal is
P + P(P−1)/P = 2P−1. Some prefix has image E of size at least
P²/(2P−1) > P/2 by Cauchy–Schwarz. Then E+E fills the target group
since E intersects every translate of −E.

Through i+B the product F_j F_h equals
F_0² + (F_j−F_0) + (F_h−F_0) since omitted terms start at i+1+d.
Two independently parameterized copies followed by the suffix therefore
give a fixed translate of E+E. The prefix absorbs the surplus pair
count. The argument gives existence without an efficient prefix search.

For comparison, at s = i+a replace d by d+a and swap the degree-k
H or K loop against the degree-(d+a) S loop. The two differences lead
with K and H, independent on (ℓ,0). Two binary swaps per direction set
both trits. The low slots remain unchanged. Invert the default actions
and set slots in ascending order as in [cycle 37](../mid37/README.md).
These separate controls cost Θ(mw) in this implementation. This is
not a general lower bound. Full sparse coverage at linear length remains open.

## Finite controls

Run from this directory with pipe failure enabled.

    set -eo pipefail
    python3 -B interval.py | diff -u expected.txt -

[The replay](interval.py) uses q = 0, N = 2k+1 and hand-picked b,
checking B < d and i+B < 2k directly. With (r,b,w) = (3,3,1) at slot
51 the single images have sizes 7 and 6 for ℓ = 1 and 2. Both sums
cover 9. Central costs are 12636 joint versus 9612 separate pairs.
For (5,5,2) on slots 453–454, the sizes are 54 and 55 and both sums
cover 81. Costs are 129600 joint versus 254664 separate.

The inherited seed and prefix table plus six primitive loops give
midpoint (1,0) and offsets (1,2) for sign 1, midpoint zero and offsets
(2,0) for sign 2, with empty suffix. The script checks every parameter
difference at its leading matrix and every target by truncated matrix
action. For a selected concatenation per sign and width it also checks
the four readings by the inherited recurrence and recomputes the word
matrix. The short case includes a direct sparse walk. These checks
do not include a new long ghost computation.
