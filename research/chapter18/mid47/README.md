# Translation cost, effective paths and a longer radix expansion

Cycle 47 · base 02c0e2987b8cc39ab805d637f542d2e7919d08d1 ·
[forecast](prediction.md)

**Research bounds.** For full simultaneous coverage at fixed n
the necessary number of pairs satisfies

    n > 5.132 m + 15   for ℓ = 1,
    n > 5.132 m + 14   for ℓ = 2,       m ≥ 1.

For the stronger triangular family of admissible loops controlling
all traceless changes at degrees 2 through m one needs more than
7.698 m + 1 pairs for m ≥ 2. A logarithmic number of copies is
necessary in the worst case for a fixed dense tree used only by
translating its selected levels. The unrestricted linear question
remains open. We extend the [search tradeoff](../mid46/README.md)
below the square-root threshold.

The first two inequalities concern either fixed first unit −ℓ
followed by n unit pairs. With M = 3ⁿ the original-parameter
target includes Y₀, both trits Xᵢ = A[3M−M/3ⁱ] and
Yᵢ = B[5M−M/3ⁱ] for 1 ≤ i ≤ m, both midpoints A[3M], B[5M]
and A[3M+1] without initial zeros and with any positive count.
One unit string serves all initial zero counts. No interior zeros
are allowed.

## Lower bounds by endpoints

Use the [signed states](../synthetic2/signed38.py) after five units.
The entries are ℓY₀, midpoint line and scale, and scale of the
two offset readings in a fixed projective direction. A nonzero
midpoint and a nonzero offset vector must both survive throughout
by the [pair rules](../mid36/README.md). The offset direction
is preserved. For sign 1 restrict it to (0,1) and for sign 2 to
(2,1). The checked five-unit seed table leaves exactly one seed
in each case, at signed states 9 and 14 respectively (zero-based).

Form the 48 by 48 adjacency A for joint survival, counting each
nonempty edge once. Indeed distinct normalized first signs give
different new second constants, while at zero new constant the
two second signs have identical action on the sparse lists,
midpoints and offsets. At nonzero new constant survival forces
the second sign. Hence from the one seed each path gives at most
one target. Write fᵢ(s) = eᵢ A^s as a row. Full coverage requires
min fᵢ(n−2) ≥ 9^m since every signed terminal state must support
all m pairs. An admissible loop of length n fixes state 0
(second constant zero, midpoint (1,0), unit offset scale).
Its matrix is determined by the effective path. Therefore a
family with three free changes per degree from 2 through m
requires f₀(n)[0] ≥ 27^(m−1). Here n counts only loop pairs.

[The integer certificate](spectral.py) uses
λ = 1534380442927 / 10¹² and v = (1,…,1) A^200.
It checks vA ≤ λv entrywise. If g is minimum for starts 9,14
and coordinate zero for start 0, it checks

    maxⱼ(fᵢ(200)[j]/v[j]) g(v) ≤ L λ^(200+u−b)

with (i,L,u,b) equal to (9,1,2,15), (14,1,2,14), (0,27,0,1).
Thus g(fᵢ(n−u)) ≤ L λ^(n−b) from step 200 on.
The inequalities λ^5132 < 9^1000 and λ^7698 < 27^1000
give the stated bounds. For shorter paths the computation
finds the first count meeting the necessary threshold for each
m through 100, without assuming monotonicity. The width-100
first counts already exceed the short range, which excludes
every larger width there. Rounded decimals in the transcript
are informative only. These are counting bounds, with no
assumption that distinct paths attain distinct targets.

## Why translated levels alone can require logarithmically many copies

In [cycle 46](../mid46/README.md) the prefix tree has a common
set J₀ of at least c m binary split levels up to floor(m/10).
There exist **genuine subtrees** of the same linear order of
size for which fewer than

    r = floor(log₂ m − 6 log₂ log₂ m)

translations cannot cover the upper half. Here size counts split
levels. Retain each level independently with probability 1/2,
fixing a default branch at every omitted level on each path.
The remaining set J has at least c m/3 levels with probability
tending to one by the variance bound. All earlier translatability
properties survive this pruning.

Fix r shifts. At a target s only the at most r levels s minus a
shift can cover it. At least floor(m/(2(r²+1))) upper targets
have disjoint such neighborhoods by greedy deletion, since an
intersection requires a difference of two shifts. Each is missed
with probability ≥ 2^(−r) independently within this subcollection.
Thus the chance of covering them all is at most

    exp(−2^(−r) floor(m/(2(r²+1)))).

There are at most (2m+1)^r relevant lists, allowing repetition.
The exponent in magnitude grows at least as (log m)^4, dominating
the logarithm of the list count. Hence some retained tree satisfies
both claims. The same proof permits any polynomial-size menu of
injective maps of levels. Each choice gives at most one preimage
per target and each preimage participates in at most r neighborhoods.

This proves a worst-case obstruction for a guarantee based on
linear density and assigning targets to translated first changes.
Concatenating separate full copies of that prefix costs Ω(m log m)
in this model. It does not rule out a better selected tree, sharing
letters, or exploiting later coefficients after cancellations.
Multiple pulses inserted together at the same cut reduce to a
single conjugation by the prefix. When the product has a first
nonscalar coefficient noncommuting with the common split direction,
the first change still moves by just one translation.

## Audit and extension of the search tradeoff

The [projective insertion](../mid46/README.md#free-choice-of-anchor)
uses a common product through the full output precision. Normalizing
each prefix by its top left entry is legitimate since the constant
matrix is I. The first difference D of normalized prefixes has
upper left entry zero and is nonzero, so at least one of H,K
fails to commute with it. Conjugation removes the prefix scalar
and transports D to [D,A] at the predicted sum of indices. The
single pulse type can be chosen once for the extracted tree.
Likewise the repeated-block construction there needs a common
scalar jet **below p** before taking the power. Agreement alone
is insufficient for the stated power argument.

Keep R from [cycle 46](../mid46/README.md#solving-the-recurrence).
For every fixed 0 < α ≤ 1 and m^α ≤ t ≤ m we obtain

    O_α(m² R(6t)/t) pairs,    exp(O(t)) poly(m) search time.

Take p the least power of three ≥ t and N the least power of
three with Np > m. Use the triangular family through 2p with
degrees p through 2p−1 free and lower action fixed scalar through
p−1, as in cycle 46. Write X for its matrix. If 2p > m just use
the initial family. Otherwise X^N is a common scalar through m
by cubing. For each multiple k of p with k+p ≤ m write k as a
sum of strictly decreasing nonzero base-p place values j = a p^i
with 1 ≤ a < p. There are at most 1/α such places.
Use H = diag(1,−1), K with rows (0,−1),(1,0), and S swapping
coordinates. At each j either H or K is available in a projective
pulse Uⱼ of cost O(j R(6t)) by raising the signed degree-a pulse
to the power p^i. This only needs the smaller family at width
a ≤ 3t. Adjust the K sign under cubing.

For the largest place replace X by X Uⱼ X^(N−1).
Through m this is conjugation times the common scalar. Thus a
change D at d moves to [D,A] at d+j for pulse direction A,
including a vanishing bound if the bracket is zero. The result
is scalar below j. At each smaller place use X Uⱼ X² on the
current X. The [sandwich calculation](../mid45/README.md#audit-of-the-projective-recursion)
applies since the previous place is strictly larger. A scalar
factor of Uⱼ pulls out unchanged. Each step preserves the full
span across all direction sequences because the brackets of the
traceless space with H and K together span it. Separate copies
for the sequences permit independent choices. This gives all
traceless changes at k+p through k+2p−1, clipped at m.
Use the usual lower family and exact-length assembly.

The largest-place operation costs O(m R(6t)) since Np ≤ 3m.
Each later step at most triples the preceding cost plus its pulse,
and there are at most 2^(1/α) sequences. Thus the constants can
depend exponentially on 1/α. There are O(m/t) windows, and
exhaustive tree search uses only widths ≤ 6t. Choosing controls
and composing truncated products adds polynomial work for fixed α.
This improves the range of the tradeoff. The near-linear upper
bound for unrestricted search is unchanged.

## Replay

From here with pipe failure enabled run

    set -eo pipefail
    python3 -B spectral.py | diff -u spectral.txt -
    python3 -B radix.py | diff -u radix.txt -

The radix check uses p = 3, N = 27 and truncation through 80.
The first test fixture with uncorrected swapped factors failed at
anchor 27 because it left a nonscalar first jet. The current
fixture appends a common inverse through degree two and verifies
that normalization explicitly. All 972 first-change comparisons
then pass. The script uses bit-sliced primitive jets and packed
integer products for the repeated words. It also replays the
cycle 46 cut and cover controls.
