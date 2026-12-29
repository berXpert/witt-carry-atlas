# Positive insertions and a polylogarithmic overhead

Cycle 45 · base 0367447fe00c8e105fc1801ef653cbce8228963c ·
[frozen controls](prediction.md)

**Research theorem.** Put G(m) = (log m)² (log log m)³ for large m.
Full width m is realizable at **every exact pair count n ≥ C m G(m)**
for an absolute C. At linear length one can prescribe the first
floor(m/G(m)) slots and any floor(m/G(m)) more. Both statements
include both trits in each slot, the second constant, and the
four arithmetic readings.

As in [cycle 44](../mid44/README.md), take either first unit −ℓ
and n unit pairs. With M = 3ⁿ, the original-parameter slots are
Xⱼ = A[3M−M/3ʲ], Yⱼ = B[5M−M/3ʲ], X₀ = ℓ. Prescribe Y₀,
A[3M], B[5M] and the values of A[3M+1] without initial zeros and
with any positive count. One string of units serves all those
counts. Interior zeros and uniform sampling are outside this proof.

## Rich windows without a growth inequality

Use [admissible loops](../mid43/README.md#rich-fibers-of-positive-words)
on Y₀ = 0, preserving midpoint (1,0) or zero and both offset trits.
Products below are in matrix order, with constant matrix I.
Write H = diag(1,−1), K with rows (0,−1),(1,0), and S exchanging
coordinates.

Fix a large window length h and any k ≥ 1 with T = k+h−1 ≤ m.
We seek exponentially many jets **in h** agreeing below degree k.
Use two positive pulses U with leading terms I + x^k H and
I + x^k K. The cost of one family member will be O(m) pairs
plus the cost of **one** such pulse.

Let r = floor(h/1000), N = ceil(32(m+1)/r). Take every sequence
of N blocks Wᵢ, each a binary product of r signed-positive H or K
primitives of length 21. More precisely use the sign +1 primitives
of [cycle 36](../mid36/construct.py). The 2^r blocks are distinct
projectively through h−1. Indeed the polynomial matrices have
entry degrees ≤ 21r, so proportionality through h−1 forces all
cross minors to vanish identically since 42r ≤ h−1. Cancel common
letters up to the first different sign in application order.
The leading ratio of the top row of the remainder is
e/(P(1+e)) in the [surviving pair notation](../mid37/README.md#counting-distinct-surviving-choices).
It distinguishes the two first signs at the common state, since
from zero they give opposite units and otherwise exactly one
gives zero. Subsequent letters preserve the ratio of coefficients
at full length since the bottom row has smaller degree.

Put Lᵢ = W₁⋯Wᵢ, L₀ = I. Pigeonhole the entire baseline L_N
through T. At most 3^(4(m+1)) values occur, so one fiber retains
at least 2^(Nr/2) sequences. For each sequence record the 2N jets

    Lᵢ U Wᵢ₊₁ ⋯ W_N through T,     1 ≤ i ≤ N,   U of either type.

Every reading agrees with the common baseline through k−1.
Together these readings distinguish **all** retained sequences.
Right division by the common baseline gives Lᵢ U Lᵢ⁻¹ through T.
If both types agree between two sequences then (Lᵢ')⁻¹ Lᵢ commutes
with both pulses through T. Its first nonscalar coefficient at any
degree j ≤ h−1 would have to commute with H and K by comparing
degree j+k, impossible since their common centralizer is scalar.
Thus the projective prefixes agree through h−1. Successive division
recovers the projective blocks there, hence the actual sequence.

By the product bound on the number of transcripts, one fixed
position and type gives at least 2^(r/4) distinct output jets.
All words have length 21rN plus one fixed pulse length. Their
first differences are traceless. In fact all inserted products
have the same determinant through T, the common baseline determinant
times det U. At a first difference between matrices with constant I,
the determinant difference at that degree is its trace.
No inverse is needed in the positive words.

Use the [binary tree extraction](../mid44/README.md#dense-branching-in-a-short-window).
It gives ≥ c h independent binary split degrees in this window,
for an absolute c > 0. To recall the steps, encode each matrix by
seven bits. The product of the seven maximum retained leaf counts
allowing splits at just one residue modulo seven is at least the
original number of leaves, by addition at the allowed split and
maxima elsewhere. Repeat with colors given by the oriented first
matrix differences. This keeps exp(Ω(h)) leaves with one common
nonzero traceless difference D at all splits. The number of sets
of levels realizable on every retained path is at least the leaf
count by the union and intersection induction of cycle 44. The
binomial sum through c h is smaller for sufficiently small c.
Thus we can select fixed levels with all choices independent.

## Audit of the projective recursion

The following details matter for reusing [the shared shifts](../mid44/README.md#sharing-a-shift-across-all-windows).

* F(m) budgets a family of one common length controlling every
  traceless difference at degrees **2 through m**. Each earlier
  setting permits every difference independently of later choices.
  The first jet is fixed. For projective matching use a bounded
  initial correction with H,K,S to set the first jet modulo scalars.
  Its length may vary with the one requested first jet. At later
  degrees the free scalar coefficient and traceless differences
  span the full matrix space since 2 is invertible. This permits
  one common projective inverse for a whole family agreeing at
  low precision. It introduces no variation of length among its
  options. For actual sparse inputs use the fixed-length signed
  H,K choices at degree one instead, doubled to supply both trits.
  Thereafter traceless differences acting on (ℓ,0) give all vector
  changes. Scalar freedom alone would not suffice for this step.
* Suppose W and W' agree through j with a scalar unit matrix
  series and their difference starts at d > j with coefficient D.
  For U = I + x^j A + higher terms, the change in W U W² through
  d+j is concentrated there with coefficient [D,A]. Indeed,
  subtract the common scalar part through j from W and W' before
  cubing. The scalar commutes, and in characteristic three the
  change of cubes starts at least at d+2(j+1) by telescoping.
  The remaining W(U−I)W² contributes DA+2AD. This argument works
  with D = 0 as a vanishing bound. The new family is scalar
  **below** j, sufficient for a strictly smaller next shift.
* After two or more nested shifts all control words must use the
  same choice in every repetition within one sandwich. Separate
  copies can choose independently. Concatenation preserves each
  first difference because the surrounding constant terms are I.
  Assign distinct degrees within each copy in increasing order.
  There is no requirement to commute the positive words.

## Aligned windows and two place values

Fix a sufficiently large absolute B, chosen below. Take h the
largest power of three at most m/(B log m). Use every full window
[k,k+h−1] with k a multiple of h and [k,k+h−1] contained in
[m/2−7h,m]. For large m all starts exceed 5h. The insertion
pulse at k costs O(m (log log m)³) pairs by
[cycle 39's direct bound](../mid39/README.md#faster-direct-pulses).
Indeed k/h has O(log log m) ternary digits and we restore h by
cubing with the appropriate sign. There are O(B log m) windows.
Concatenate all their families. Normalize this concatenation by
one common projective inverse through 5h at cost F(5h)+O(1).
It is now scalar through 5h for every option.

For every upper degree floor(m/2) < s ≤ m, the interval
[s−5h−2,s−h−2] contains a full aligned window. Hence at least
c h different shifts j in [h,5h] give s = d+j+2 for selected
degrees d. Greedily choose a shift covering the most remaining
targets. Each step removes at least c/5 of them by averaging,
so C₀ log m shifts suffice with C₀ independent of B.

Using a general direct pulse at j could spend too much here.
Take p the largest power of three at most h/(log m)² and put

    u = p + (j mod p),       t = j−u.

For large m, t > u ≥ 2 and p divides t. The degree-t direct
pulse costs O(h (log log m)³) pairs since t/p = O(log² m).
The degree-u pulse costs O(p log³ m) = O(h log m) by the same
direct bound. Apply the sandwich operation first at t then u,
then twice at degree one. After the first degree-one shift
correct its common first jet by appending two copies of the
same degree-one pulse. The audit above justifies all four steps.
For a selected degree d the new leading difference at d+j+2 is

    [[[[D,A],B₁],C],E]

using the four pulse directions. The 81 choices in H,K,S span
the traceless space for every nonzero traceless D by the
[finite check](check45.py). Concatenate two independent copies
per choice and shift. For each upper degree choose one successful
shift and three spanning directions. Doubling each binary choice
gives all trits. Fix unused controls. As the shift is constant
within each copy, distinct assigned degrees use distinct original
levels in increasing order. The full upper family is fixed through
floor(m/2). Combine with the lower family as in cycle 44.

## Cost and scope

One sandwich triples the cost of its input plus a pulse.
There are only four nestings per copy. Thus for a constant K
independent of B, including all copies of the normalization,

    F(m) ≤ F(floor(m/2)) + K log m F(5h) + O_B(m G(m)).

The final term includes the O(B log m) windows per shift and
O(log m) shifts. Choose B > 20K. In induction against C m G(m)
the recursive terms use at most 1/2 + 5K/B < 3/4 by monotonicity
for large m. Increase C for the additive term and finite base.
The [cycle 36 assembly](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
handles every larger exact length. The bound counts pairs.
Enumerating the binary sequences alone takes exponential time
in m in this implementation.

The suggested width h near m exp(−√log m) would make the old
growth bound exp(O(m/h)) too costly to certify this estimate,
and even with insertions the number of windows in that tiling
would exceed a polylogarithm. The scale here absorbs the cost
of O(log m) copies of the smaller normalization. It does not
give a lower bound for other constructions.

Finally initialize the [cycle 43 bands](../mid43/README.md#assembly-and-scope)
at ceil(L m/G(m)) for sufficiently large constant L. Full coverage
there costs O(m). The lower indices tested by the bands lie above
floor(m/G(m)) for L > 20 and large m. Summed bias is at most
exp(−γ L m/G(m)) for an absolute γ > 0. Choose γ L > 2 log 3
to prescribe the claimed additional slots by Fourier inversion.
This is a designed distribution. A positive fraction of arbitrary
slots at linear length and a law for actual surviving histories
remain open.

## Replay

From this directory with pipe failure enabled run

    set -eo pipefail
    python3 -B check45.py | diff -u expected.txt -

The import repeats the [cycle 44 tests](../mid44/check44.py).
The 4096 twelve-block inputs give 583 baseline jets. All joint
transcripts distinguish their inputs within each fiber. The selected
largest fiber has 38 inputs, with up to three different readings
at one cut and type. This small example uses first jets to identify
the two letters. The asymptotic floor(h/1000) choice is unnecessary
there. The check also verifies all 26 bracket spans and 243 positive
changes through degree 18 using shifts 3 and 2. These are finite
controls, separate from the asymptotic counting argument.
