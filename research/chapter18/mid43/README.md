# A square-root number of arbitrary slots in linear length

Cycle 43 · base 1b3f59581c2189e2aa73400ba966b4a021628b6a ·
[forecast](prediction.md)

**Research theorem.** For absolute constants c,C > 0, every sufficiently
large width m and every exact n ≥ Cm pairs, prescribe simultaneously

* both sparse trits through q = floor(√m/4) and at any floor(c√m)
  additional slots up to m,
* the second constant and the four arithmetic readings.

Either first unit −ℓ works. With M = 3ⁿ use the original parameter
and [cycle 36](../mid36/README.md) slots Xⱼ = A[3M−M/3ʲ],
Yⱼ = B[5M−M/3ʲ], X₀ = ℓ. The readings are A[3M], B[5M] and
A[3M+1] without initial zeros and with any positive count.
One unit string works for all these initial zero counts, with no interior
zeros. The [forecast](prediction.md) of a positive linear fraction
is unresolved. The smallest band limits the proved character decay.

## Rich fibers of positive words

Use x for slot degree, truncating **through** the indicated index.
Call a loop admissible when it returns to Y₀ = 0, fixes both the zero
midpoint and (1,0), and has offset multiplier one, using the
[cycle 37](../mid37/README.md) survival letters. Its matrix has
constant I and acts linearly on the sparse column. Write H = diag(1,−1),
K with rows (0,−1),(1,0) and S for coordinate interchange.

Fix a large integer b. Set T = floor(0.90 b) and let k be the least
anchor ≥ 0.55 b among t, (3t−1)/2, 2t for powers t of three ≥ 3.
Then k ≤ 0.825 b by the ratios. At k both H and K have admissible
pulses U = I + x^k D + higher terms costing O(b), by the
[cycle 40 powers](../mid40/README.md) and repeated cubes at t and 2t.

Work in the finite matrix group of invertible jets through T.
Let A(l) be all matrices of admissible words of at most l pairs,
including the empty word. We show that for some absolute a > 0
there are at least exp(ab) **different** jets at one common length
O(b) agreeing through k−1.

First choose l₀ = O(b) large enough for both pulses and for every
product W of r = floor(b/1000) degree-one H or K primitives
of length 21. For any l ≥ l₀ put A = A(l). The set
A² A⁻² contains exp(Ω(b)) different elements reducing to I
through k−1, where the negative powers are set products of inverses.
Indeed consider the two group commutators U W U⁻¹ W⁻¹ for each W.
They reduce to I as asserted. Equality of the two readings for W
and W' implies (W')⁻¹ W commutes with both pulses through T.
It must be scalar through T−k. Its first nonscalar coefficient
at degree j ≤ T−k would fail to commute with H or K at j+k,
since earlier scalar terms commute with the entire pulse.

Thus W and W' are projectively equal through T−k. Every polynomial
entry has degree at most 21r, so their pairwise cross products
testing proportionality have degree ≤ 42r ≤ T−k. They must therefore
be proportional over the rational function field. This distinguishes
all the binary strings. Cancel common initial blocks on the right.
For the remaining product the leading top-row ratio (right over left)
is the ratio in its first letter, namely 1/(2P), where P is the
first normalized sign. Indeed from second constant zero this first
letter has e = 1 and top row (1+2Px,x). Each subsequent letter
multiplies both leading coefficients by the same nonzero P(1+e)
as the bottom row has strictly lower degree. The H and K primitives
in [construct.py](../mid36/construct.py) start with **the same**
sign, so here and in this argument cancel also the maximal common
initial letter string within their first differing block. At that
state the two possible leading ratios e/(P(1+e)) are distinct.
If the state is zero they are opposite units, otherwise one is zero
and the other a unit. The leading ratio means coefficients at the
full remaining length, allowing zero on the right. Hence the pair
of commutator readings distinguishes 2^r inputs, and at least
2^(r/2) different group elements occur.

To pass from mixed products to positive words, take η = (log 2)/20000
with natural logarithms. For some l = 4^j l₀ with j bounded absolutely,
|A(4l)| ≤ exp(η b)|A(l)|. Otherwise even the bound 3^(4(T+1))
on the ambient size fails after a constant number of steps.
For finite sets use |XY| |Z| ≤ |XZ| |Z⁻¹Y| by fixing one
representation xy per product and injecting (xy,z) into (xz,z⁻¹y).
With Z = A⁻¹ then Z = A this gives

    |A² A⁻² A| ≤ |A² A⁻³| |A²| / |A|
                ≤ |A³| |A⁴| |A²| / |A|²
                ≤ exp(3η b) |A|.

Take one A representative of each jet through k−1. Left multiplying
each by the kernel elements above gives distinct products in A² A⁻² A.
Thus some fiber in A has size ≥ 2^(r/2) exp(−3η b). The exponent
has strictly positive linear coefficient. Choose a positive word
representing each member and pigeonhole its length among l+1 choices.
This proves the claim. Inverses have only counted jets.

## Fixing two leading coefficients

Choose actual representatives and include their coefficient at T+1.
Encode each matrix coefficient by seven bits. In the binary prefix
tree retain exponentially many leaves whose pairwise first differences
all have the same bit position **modulo 14**. Indeed for each residue
take the largest size of a subtree allowing splits only at that residue.
At a split one size adds across children and all others take the
maximum, so the product of sizes is at least the number of leaves
by induction. This leaves at most one split per two consecutive
matrix coefficients. In particular at a retained split the difference
of the first differing matrix coefficient and the difference of the
next coefficient are fixed across the two children, oriented left
minus right. There is no second split before these bits end.

Color each retained split by this pair (D,E) of matrices. Apply
the same product argument to the bounded number of colors.
We obtain exp(Ω(b)) words all of whose pairwise differences start

    ± x^d (D + x E + higher terms),   k ≤ d ≤ T,   D ≠ 0.

All matrices have the same first jet. Multiply on the left by a
common admissible word to make that jet scalar at degree one.
This costs a constant since H,K,S span the traceless matrices and
the degree-one letters can be repeated. The normalization simply
updates E by a common multiple on the left of D.

## Four copies for a band

Use the normalized family of size P independently and uniformly
in each of four positions, in matrix order

    W₁ W₂ V W₃ W₄,

where V is the degree-one K primitive. Consider a character
χ(Z) = ω^f(Z) on a sparse column Z over the trits, with ω a primitive
cube root of unity. Let f have highest nonzero row u at s with
b ≤ s ≤ floor(1.05 b), and next row v at s−1. Through s the product
is a fixed matrix plus the four separate changes from a fixed default,
because 2k > s. In a difference at position i the matrix is
L (W−W') R with L,R the fixed products on either side. Both have
constant I. The leading row after pullback is ±uD at s−d. If this
vanishes, the row at s−d−1 is up to sign

    uE + (v + u L[1])D.

For the left pair L[1] is scalar, and for the right pair it is K
plus a scalar. Since u and uK are independent over the trits,
uD = 0 implies uKD ≠ 0. Thus one **whole pair** of positions
has all its off-diagonal differences pulling back to characters
with highest index in [s−T−1,s−k], uniformly over the word choices.

Suppose all such input characters have bias (absolute expectation)
at most ε under a random Z independent of the four choices.
Conditional on Z the character average is a fixed phase times four
averages of phases, one per position. For a good position i write
its average as aᵢ(Z). Expanding the squared modulus gives

    E |aᵢ(Z)|² ≤ 1/P + ε

by the diagonal terms and the difference calculation above.
Drop the other two factors of modulus at most one and apply
Cauchy–Schwarz to the two good factors. This bounds the output bias
by 1/P + ε, without a square root loss. Earlier covered characters
keep their bounds by invertible triangular pullback for every fixed
choice. The common low action can be nonidentity.

## Assembly and scope

Start at b₀ = ceil(10√m), then replace b by floor(1.05 b)+1 until
the bands cover m. For each band the input indices above are > q
and < b for sufficiently large m. All chosen products agree through q.
Reserve the [cycle 36 suffix](../mid36/README.md) for Y₀ and the
midpoint, undoing it on both offset readings. Undo the suffix
and all common band actions through q on the low targets.
By [cycle 38](../mid38/README.md) realize these initial data
on the zero fiber with all trits from q+1 through b₀−1 independently
uniform, selecting one prefix per draw at the same exact length.
This costs o(m) by subquadratic coverage and permits every larger
length. Higher slots may depend arbitrarily on the draw.

The initial bias is zero when the top index lies in the uniform
range. Run the bands in increasing order at total length O(m) by
geometric growth. The common prefix length absorbs any surplus.
The suffix acts affinely with invertible triangular linear part.
Every character with top index between q+1 and m therefore has
bias at most the sum of exp(−Ω(b)) over the bands, at most
exp(−γ√m) for some γ > 0. As in [cycle 42](../mid42/README.md),
Fourier inversion on any r trits in these slots gives every point
mass at least

    3^(−r) (1 − (3^r−1) exp(−γ√m)).

This is positive for r = 2 floor(c√m) with 2c log 3 < γ.
The proof is existential and its constants are large. Using a
linear starting band would require linear full coverage there
for this initialization. No such assertion is used.

## Two probability measures

The proof chooses representatives, then samples prefixes and
four independent family members per band. It gives no frequency
estimate among all surviving histories. In particular a uniform
positive-slot target at fixed width can already be sampled exactly
at sufficient length by full coverage and a selected representative.
By contrast [Paper II §35](../synthetic2/trits40.txt) counts actual
diagonal surviving paths, with multiplicities and summed terminal
states. At width two and N = 11 steps after the seeds, character
0200 has squared bias 1090684/45832900 and 1156528/54878464 for
the two signs. The designed uniform width-two target has zero
bias. These observations use different length conditions and
sampling rules. Decay for moving trits under actual survival
does not follow.

Replay from this directory with pipe failure enabled.

    set -eo pipefail
    python3 -B check43.py | diff -u expected.txt -

The check distinguishes all binary products of each length one
through six blocks projectively, tests all 466560 separator cases
(5184 need the K correction), and reads the two inherited count
rows. It does not enumerate the asymptotic fibers. To regenerate
the counts run the existing trits40.py check in synthetic2.
