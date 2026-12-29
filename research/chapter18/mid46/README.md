# One prefix tree for all insertion degrees

Cycle 46 · base f8682965edac8ab642cac62745936e7a855e812f ·
[forecast](prediction.md)

**Research theorem.** At every exact pair count n ≥ C m R(m) one
can prescribe the full sparse width m and all four readings, where
the increasing overhead defined below satisfies

    R(m) = log m (log log m)^(1+o(1)).

At linear length one can prescribe the first floor(m/R(m)) slots
and as many additional arbitrary slots. A second implementation
uses O(m² R(6t)/t) pairs and exp(O(t)) poly(m) search time for
√m ≤ t ≤ m. All constants are absolute.

Use [cycle 45 conventions](../mid45/README.md). After first unit −ℓ
and n unit pairs take M = 3ⁿ. In the original parameter the slots
are Xᵢ = A[3M−M/3ⁱ], Yᵢ = B[5M−M/3ⁱ], with X₀ = ℓ.
Include arbitrary Y₀ and both trits per selected slot, both
midpoints A[3M], B[5M], and A[3M+1] without leading zeros and
with any positive count. One unit string serves all these initial
zero counts. No interior zeros or claims about random survival.

## Audit and new order of selection

Use the admissible loops and matrix variable x of
[cycle 43](../mid43/README.md). These preserve Y₀ = 0, the
midpoint zero or (1,0), and both offset readings. Matrices have
constant I. Write H = diag(1,−1), K with rows (0,−1),(1,0), S for
the coordinate exchange. Products are in matrix order.

The [insertion count](../mid45/README.md#rich-windows-without-a-growth-inequality)
is valid. Its common baseline must be fixed through the **output**
precision, since the comparison divides by that product. Fixing
only the precision at which the short blocks separate could lose
the first change. Here fix the baseline through m once and retain
the prefix itself before selecting any anchor.

Let a = floor(m/10), r = floor(a/1000), N = ceil(32(m+1)/r).
Take all sequences of N blocks, each a product of r independent
choices of the positive 21-pair H,K primitives. The 2^r blocks
are projectively distinct through a−1. Indeed all cross minors
have degree ≤ 42r ≤ a−1. Projective equality would therefore give
proportionality over the rational function field. Cancel all common
initial letters in order of application, including any common part
of the first differing primitive. At the first different letter
the ratios of top-row coefficients at degree one are distinct
by the [survival formula](../mid37/README.md#counting-distinct-surviving-choices)
e/(P(1+e)). Subsequent letters preserve the ratios at full degree
since the bottom row is of lower degree.

Pigeonhole the full product through m. At most 3^(4(m+1)) values
leave a fiber of at least 2^(Nr/2) sequences. For each sequence
record every left prefix Lᵢ ending at a block boundary projectively
through a−1, normalizing by its top left series. These records
together identify the sequence by successive division and block
separation. Some **single** index therefore gives at least 2^(r/2)
distinct normalized prefixes. Take one representative complete
sequence per such prefix, writing its product L Q with common jet
P₀ through m. The total pair count is 21rN = O(m).

Use [cycle 44 tree extraction](../mid44/README.md#dense-branching-in-a-short-window)
on those normalized prefixes. Encode each coefficient by seven
bits. Prune to one bit position modulo seven, then to one oriented
first difference D. At each pruning the product of maximal retained
sizes over colors bounds the initial size from above by induction
at a split. A fixed positive exponential rate survives. The union
and intersection induction then supplies a set J of at least c m
split degrees between 1 and a−1 with every binary choice independent,
for absolute c > 0. Here D has upper left entry zero and is nonzero,
so is nonscalar. Tracelessness at this stage is unnecessary.

## Free choice of anchor

Fix A in {H,K} with [D,A] nonzero, possible by the common centralizer.
Insert a pulse U projectively equal to I + x^k A through k between
L and Q. Thus U may have a scalar factor with constant one. We have

    L U Q = (L U L⁻¹) P₀    through m.

If normalized prefixes first differ by D at d in J, the inserted
products first differ by [D,A] at d+k whenever d+k ≤ m.
Indeed the ratio of normalized prefixes starts with I + x^d D,
and conjugation kills the scalar factor of each prefix. Compare
the two conjugates by commuting the ratio past U. The common
constant-I factors preserve the leading difference. This produces
the same independent levels translated by **any** k, without
new extraction. Inverses here compare positive words only.

Let F(m) bound the common length of the
[triangular projective family](../mid44/README.md#what-recurses)
with traceless choices H,K,S at degrees 2 through m. It can
supply a fixed projective pulse at degree v for F(v)+O(1)
pairs, using the bounded first-jet correction. Length of this
correction depends only on the single requested projective jet.
For a power h of three and k=h v, a pulse at k in H or K costs

    h (F(v) + O(1)).

Indeed take the h-th power after selecting the leading sign,
since H³ = H and K³ = −K. A scalar unit factors out before
cubing and the higher terms cannot affect the leading coefficient.

## One greedy cover

Fix a large absolute B. Take h the largest power of three at most
m/(B log m). For each upper target floor(m/2) < s ≤ m and each
d in J set

    j = h + ((s−d−2) mod h),     k = s−d−2−j.

Then k is a multiple of h, greater than 2h for large m, and
k/h ≤ 3B log m. The pairs (k,j) are distinct as d varies.
There are at most m possible pairs overall. Hence choosing the
pair hitting most remaining targets removes at least a c fraction.
At most C₀ log m pairs cover the upper half, independently of B.

For each chosen pair normalize its inserted family projectively
through 2h by one common correction of cost F(2h)+O(1).
This works since the insertion is scalar through 2h and the
baseline is fixed. All first differences survive. Apply the
[cycle 45 sandwich](../mid45/README.md#audit-of-the-projective-recursion)
with a degree-j pulse in H,K,S costing F(j)+O(1). Its possible
scalar factor multiplies the entire sandwich and has constant one,
so the shift and the resulting scalar first jet are unaffected.
Apply two further degree-one sandwiches, correcting the intervening
common first jet modulo scalars. The candidates at s have differences

    [[[[D,A],T],V],W]    with T,V,W in {H,K,S}.

They span the traceless space by [cycle 44's finite check](../mid44/check44.py)
since [D,A] is nonzero traceless. Use two copies of each triple
for the binary-to-ternary choices. Assign each target one pair
and three spanning directions. Within each copy assigned degrees
are distinct and in increasing order. Unused levels are fixed.
Thus variation below the upper targets is absent even if the
original prefix tree had earlier levels. Concatenate the lower
family through floor(m/2). For actual column control H,K suffice
at degree one with the fixed-length signed choices. Use the
[cycle 36 assembly](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
for exact lengths and the arithmetic readings.

## Solving the recurrence

Use F*(v) for the maximum length bound through floor(v). With
absolute K independent of B the preceding budget gives

    F(m) ≤ F(floor(m/2))
           + K log m (m + F*(2h) + h F*(3B log m)).

For the last term one should retain the actual quotient v = k/h
inside each summand when estimating h F(v), so h v ≤ m. Even
the displayed maximum suffices since 3B h log m ≤ 3m.

Choose B > 16K and D₀ > 24K. Above a large fixed threshold put

    R(x) = D₀ log x R(3B log x),

and below or at the threshold put R(x) = 1. Take the threshold
so that the argument decreases and D₀ log x ≥ 1. This is
nondecreasing. Induct against C m R(m). The recursive terms
consume at most the fraction 1/2 + 2K/B + 3K/D₀ of this budget.
The remaining additive cost is absorbed by increasing C, including
on the bounded initial range. To read the overhead, first bound
R(x) by O((log x)²) for large x by induction. Substituting the
recurrence twice then gives R(x) = log x (log log x)^(1+o(1)).

Initialize the [cycle 43 bands](../mid43/README.md#assembly-and-scope)
at ceil(L m/R(m)) with L fixed large. Full initialization costs
O(m) by monotonicity. Reduced indices exceed the fixed low slots
for L > 20. The summed bias is at most exp(−γ L m/R(m)) with
absolute γ > 0. Taking γ L > 2 log 3 proves the claimed additional
projections by Fourier inversion. A positive fraction at linear
cost remains open.

## Trading search time for length

The new baseline can be found by exhaustive enumeration in
exp(O(m)) time. The tree operations also fit this bound by recording
attainable subsets per node, as do the smaller recursive calls and
the subsequent greedy selections. Fixed controls may be solved
in increasing degree by evaluating truncated products. There is
no need to enumerate all combinations of the shifted copies.

For √m ≤ t ≤ m let p be the least power of three ≥ t. Use the
family through 2p, restricting the controls to degrees p through
2p−1 after setting its common lower action scalar through p−1
by the projective matching procedure. Call this variable product X.
Let N be the least power of three with Np > m. Then X^N is a
**common scalar through m** by cubing. For each k = p,2p,3p,…
below m take independent copies of

    X U X^(N−1)

with a projective pulse U of degree k in H or K. By the same
conjugation argument the degrees p through 2p−1 move to k+p
through k+2p−1 with differences [D,A] as D ranges over all
traceless matrices. H and K together span the required output
directions since [H,K], [S,H], [S,K] give a basis up to sign.
These copies cover all degrees above 2p−1, truncating at m.
A separate lower family covers the initial degrees including
the case 2p > m. Each quotient k/p is ≤ t, so the pulse costs
O(m R(6t)) by cubing. The repeated copies have the same bound
since Np = O(m) and 2p ≤ 6t. There are O(m/t) windows, so
O(m² R(6t)/t) pairs suffice with exp(O(t)) poly(m) search time.
For instance t = √m gives subexponential search and a length
of order at most m^(3/2) R(6√m).

## Replay

From this directory with pipe failure enabled run

    set -eo pipefail
    python3 -B check46.py | diff -u expected.txt -

All 120 pairs of four-block prefixes separate projectively by
degree four. The common baseline is the 27th power through
degree 26. Insertions at 3, 6, 9 and 12 give the predicted
brackets, including zero cases, and the two types jointly
separate every pair at every anchor. The toy greedy cover
checks all 1023 nonempty level sets in 1 through 10 at width
120 with h = 3. The full set takes six moves, the worst case
60. These finite checks do not sample the asymptotic fibers.
