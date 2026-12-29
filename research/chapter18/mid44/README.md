# Recursive normalization and shared shifts

Cycle 44 · base aa4beaabe64cc055009aa1544bc5db7357042913 ·
[forecast](prediction.md)

**Research theorem.** For every ε > 0 full width m is realizable at
every exact pair count n ≥ C(ε) m^(1+ε). Consequently for each fixed
0 < δ < 1, linear length suffices for **any floor(m^(1−δ)) slots**
together with the first floor(m^(1−δ)) slots. Both conclusions include
the second constant and all four arithmetic trits.

After first unit −ℓ and n unit pairs put M = 3ⁿ. Use the original
parameter slots Xⱼ = A[3M−M/3ʲ], Yⱼ = B[5M−M/3ʲ], with X₀ = ℓ.
The four readings are A[3M], B[5M] and A[3M+1] without initial
zeros and with any positive count. One unit string handles all
initial zero counts. We make no interior-zero claim.

## What recurses

Use [cycle 43 admissible words](../mid43/README.md) with slot
variable x, acting linearly on the Y₀ = 0 fiber and preserving the
offsets and either midpoint zero or (1,0). Their matrices start
at I. H is diag(1,−1), K has rows (0,−1),(1,0), and S swaps the
coordinates. They form a basis of the traceless matrices.

Construct a fixed-length family with three independent control
trits per degree from 2 through m. Changing just the controls
at degree d has no effect below d and the matrix change at d
is their linear difference in a traceless basis, possibly with
the basis depending on earlier settings. More precisely we need
only that, given earlier settings, the choices give all traceless
differences from the default independent of later settings.
Concatenation with other words of constant I preserves first
differences. Binary choices in a direction can be doubled to
get all three trits since the sums of two nonconstant binary
choices in the field fill it. The choices at a degree can thus
be indexed adaptively by the resulting differences.

With a bounded preliminary correction such a family reaches any
matrix of constant I through m
**up to a scalar unit series**. For the first jet prepend a fixed correction by the degree-one
H,K,S pulses, repeated zero to two times each to adjust the common
first jet. Its length may depend on the requested first jet. Then
match coefficients successively.
At a new degree the free scalar coefficient supplies exactly the
missing scalar direction since 2 is invertible. For sparse outputs
instead, solve directly on the column with constant (ℓ,0).
Traceless matrices map this column onto the whole plane, so the
same ascending procedure sets the actual column without any scalar
ambiguity. Here include only fixed-length H,K choices at degree one
by the 21-pair signed primitives, enough on this column. Denote a sufficient family length in pairs by F(m).
For bounded widths use individual positive pulses in H,K,S and
their negatives via [cycle 39](../mid39/README.md#faster-direct-pulses).
For example a binary pair of alternatives at degree d is given by
swapping the two factors of a bracket of degrees 1 and d−1, choosing
directions to give the requested bracket.

## Dense branching in a short window

Fix small ρ > 0. Let h = ceil(A m / log m) with A a sufficiently
large constant depending on ρ. Work at large m so 10h < m/2.
For any interval [k,k+h−1] contained in [m/2−4h,m] use the
[rich fiber argument](../mid43/README.md#rich-fibers-of-positive-words)
with the following changes.

* Truncate through T = k+h−1. The two degree-k H,K pulses now
  cost O(m log³ m) by the direct construction. Start with a pair
  budget l₀ of that order covering them and all binary H,K strings
  of r = floor(h/1000) blocks of 21 pairs.
* Write B(l) for the set of jets of all admissible words of length
  at most l. For B = B(l) with l ≥ l₀ the set B² B⁻² contains at
  least 2^(r/2) distinct elements reducing to I through k−1.
  Indeed the two commutator readings with the pulses distinguish
  the binary words by projective separation since 42r ≤ T−k.
* With η = (log 2)/20000 choose l = 4^j l₀ where
  |B(4l)| ≤ exp(η h)|B(l)|. One can take
  j ≤ ceil(4(T+1) log 3 /(η h)) by the ambient size bound.
  Thus l ≤ O(m^(1+ρ)) for A sufficiently large, absorbing log³ m.
  By the same two counting inequalities as in cycle 43,

      |B² B⁻² B| ≤ |B³| |B⁴| |B²| / |B|² ≤ exp(3η h)|B|.

  Multiply the kernel elements by representatives of all reductions
  of B through k−1. Some positive fiber therefore contains at least
  2^(r/2) exp(−3η h) jets. Choose actual words and fix their length
  and the count of positive normalized first signs by pigeonhole.
  The loss is at most (l+1)², leaving exp(Ω(h)) jets.

All these words have the same determinant because each pair
contributes 1+Px for its normalized sign P. Thus each first
matrix difference is traceless, by taking the determinant
difference at that degree.

Apply the [tree pruning](../mid43/README.md#fixing-two-leading-coefficients)
to retain exp(Ω(h)) jets with the same oriented nonzero first
difference D at every split and at most one split per coefficient.
Only the first differing coefficient is needed here. In detail,
encode each coefficient by seven bits and allow splits at just
one bit position modulo seven. The product of the seven maximal
retained sizes is at least the original leaf count by induction,
since at a split one size adds and the others take maxima.
Apply the same argument to the colors given by oriented D.
Contract unary edges, keeping the original degree labels.

We can extract a binary subtree splitting on a **fixed set**
of at least c h degrees for an absolute c > 0. Call a set
attainable if all its levels can be retained as successive binary
splits on every path, keeping only one child at other splits.
At a root the attainable sets include the union from either child
and the intersection with the root degree adjoined. These two
parts are disjoint, so there are at least as many attainable sets
as leaves by induction. If every set had size below c h their
number would be at most the binomial sum through floor(c h),
at most exp(h(−c log c−(1−c) log(1−c))) for c < 1/2 by the binomial
theorem. Taking c small contradicts the exponential leaf bound.
Thus each retained degree has an independent binary choice
with first difference D regardless of earlier or later choices.

## Sharing a shift across all windows

Tile upwards from floor(m/2)−3h by full windows of length h
ending at or below m, dropping any terminal partial window.
Concatenate the extracted families. Let J be the union of their
selected degrees. Every s from floor(m/2)+1 through m has at
least c h members of J in [s−4h−2,s−4], since this contains
a full tiled window for large h. Take O(log m) shifts j in [2,4h]
so that every such s is d+j+2 for some d in J. Indeed each uniform
draw succeeds at s with probability at least c/4 and a union
bound suffices. This can also be done greedily by covering at least
that fraction of the remaining targets at every step.

Every option in the concatenation has the same matrix through 4h.
Append one common projective inverse through 4h by the smaller
family F(4h) and its bounded preliminary correction. The resulting
family W is scalar modulo x^(4h+1), with constant I. All first
differences D survive unchanged. This correction is paid once per
copy of the entire concatenation, not separately per window.

For each shift j take a direct degree-j pulse U with leading
direction A in H,K,S. Replace each option W by the positive word
with matrix W U W². If two options first differ at d by D,
their new difference vanishes below d+j and at d+j equals [D,A].
Indeed write W U W² as W³ + W(U−I)W². Removing the common
scalar part through j leaves order at least j+1. In characteristic
three cubing a scalar plus a matrix cubes the two terms separately,
so the difference of cubes starts no earlier than d+2(j+1)
by telescoping. In the second term the coefficient is DA+2AD.
This computation includes a zero bracket, understood as additional
vanishing. The new first jet is zero since j ≥ 2.

Repeat this operation twice with degree-one pulses B and C from
the same basis. Between the repetitions remove the new common
first jet B by appending two more B pulses. Thus the resulting
difference through degree d+j+2 is concentrated at that degree
and equals

    [[[D,A],B],C].

For each nonzero traceless D these 27 vectors span the traceless
space, as checked by [finite arithmetic](check44.py). Thus concatenate
two independent copies per triple and shift. For each upper degree
select one representation d+j+2, then three independent directions
from that shift and use the two binary choices per direction.
Different assigned degrees within a copy use different retained
levels in increasing order. Fix unused choices. The first-difference
property proves triangular control even with later choices arbitrary.
Every copy has fixed length and the full upper product is constant
through floor(m/2). Concatenate the lower family F(floor(m/2)).
The upper baseline does not alter the lower first differences.
This completes the recursive construction.

## Bounds

There are O(log m) windows and O(log m) shifted copies, with a
constant number of words in each bracket operation. Enlarging
constants to include the preliminary corrections and direct pulses,

    F(m) ≤ F(floor(m/2)) + O(log m) F(4h)
                            + O(m^(1+ρ) log² m).

For any ε > 0 choose ρ = ε/2 and fix A accordingly. In induction
against C m^(1+ε), the first two terms use at most the fraction
2^(−1−ε) + O((log m)^(−ε)) of that budget. The residual is
o(m^(1+ε)), so increasing C on the finite initial range suffices.
The [cycle 36 suffix and padding](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
give every larger exact length for the actual column, since only
fixed-length choices are used there. This improves the earlier
direct implementation, where a separate degree-d lift requires
at least d pairs by polynomial degree, totaling Ω(m²).

For the projection result fix δ and initialize the
[cycle 43 bands](../mid43/README.md#assembly-and-scope) at
b₀ = ceil(L m^(1−δ)), prescribing low slots through floor(m^(1−δ)).
Here L is a sufficiently large absolute constant. Draw all other
slots below b₀ uniformly after undoing the common low actions as
there. Full prefix coverage now costs o(m) by choosing ε with
(1−δ)(1+ε) < 1. Reduced indices remain above the fixed low slots
for L > 20. The summed bias is at most exp(−γ b₀) for some absolute
γ > 0, so L with γ L > 2 log 3 gives the claim by Fourier inversion.
In the upper half independent direct lifts for that many slots would
cost Ω(m^(2−δ)) pairs.

The pair bounds are existential. The construction can enumerate
all admissible words at the indicated lengths and compute the
finite trees, but no efficient search bound follows. This accounts
for neither typical survival frequencies nor uniform linear full
coverage.

## Replay

From this directory with pipe failure enabled run

    set -eo pipefail
    python3 -B check44.py | diff -u expected.txt -

The check tests all 26 directions, all 65535 nonempty subsets of
the depth-four binary tree, and 162 shifted differences with
two full concatenations independently multiplied. The equal-length
binary choices use the positive and negative versions at degrees
8 and 11, whose difference in the chosen order is the positive
direction. This implements the forecast's zero *relative* choice
without empty-word padding. The intermediate correction uses two
positive copies since the inherited primitive table has no separate
negative S. The check does not enumerate the asymptotic fibers.
