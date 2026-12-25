# Nine readings suffice and eight fail

For one known erasure of distinct ordinary binary coefficient readings, the six-bit minimum is 9. There are 21 optimal degree sets. The minimum with all six prescribed pivots is 10 by the Atlas. The construction below gives q_*(2,m) ≤ 2m−3 for every m ≥ 6.

These are computational research results. The lower bound uses exhaustive replay. The infinite extension uses the return and tail lemmas in the Atlas. No Lean verification is claimed.

## Independent data and local check

The two source documents are [15.4](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/erasure/README.md) (blob 87bfd1dbd7dc8d750287ed05a78b396b35f91459) and [binary review](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/binaryreview/README.md) (blob 83f1abbf0c26b4ea20275369f15baf47aed41d53).

With input digits a₀=1, a₁,…,a₆ in displayed order and a₇=0, start X₀=1+t. For j=1,…,7 compute over the integers

    2^j X_j = t^(2^j) + sum_{i=0}^j 2^i a_i − sum_{i<j} 2^i X_i^(2^(j−i)).

generate.py squares by ordinary convolution, checks every division and reduces the final row modulo two. matrix.txt has 64 rows in lexicographic order, degree 0 first. Only degrees 1 through 120 vary. Degrees 118 and 120 induce equal cuts and both are kept. The upper degree bound follows by induction from the ghost equation.

For the proposed nine, only 000110/011111 and 000111/011110 differ just once, at 89. The other eight deletions each retain 64 distinct transcripts. With 89 erased there are 62. In verify.py a 2016-bit mask records pairs separated at least once and a second mask records pairs separated twice. For disjoint blocks combine the two double covers by union with the intersection of their single covers. Checking every replacement at distances 1, 2 and 3 rejects 999, 219780 and 18632460 sets respectively. Constant readings cannot help. See verification.txt for all 39 single additions.

Exactly two optima are at replacement distance four. One keeps 60,61,64,76,118 and replaces 68,74,89,106 with 91,101,103,107. The other keeps 60,61,64,74,106 and adds 80,82,101,115.

## Exhaustion proof

For a word pair p let C(p) be its 120-bit mask of separating degrees. A feasible set S must meet every C(p) twice. The following covers all C(120,9) = 10456592670160 choices.

1. Fix the six smallest degrees in increasing order, ending at x ≤ 117. This gives C(117,6) = 3127595016 prefixes. The program tracks pairs hit zero or one times after five selections.
2. Take the first at most 128 zero-hit pairs after five, then retain only those missed by x. Call the resulting sample Z. Every completing triple must separate every sampled pair twice. Across its three columns there are at most |Z| misses in total. Some column y therefore misses at most floor(|Z|/3). Try every such y above x, irrespective of its position within the triple.
3. Both other columns must cover every sampled pair missed by y. Intersect their candidate masks accordingly. Try the smaller partner b and require the larger to cover all sampled pairs missed by b too. For every pair hit once after five and missed by x,y,b require the last column to hit it.
4. Test each survivor against all 2016 original constraints. Sampling only discards constraints during pruning. Every viable set has at least one admissible designation of y, possibly several.

certificate.txt gives the designated witnesses and 112 numeric rows. Fields are smallest degree i, prefix count C(117−i,5), partial checks after partner filtering, full checks, successful designations. Totals are 3127595016, 8838633, 437, 45. Deduplicating yields solutions.txt. audit.py tests each of the 189 deletions directly. The summary counts alone do not prove exhaustiveness. Replay the search to verify the negative result.

Any feasible eight-set among the 120 degrees would extend to 112 different nine-sets, exceeding 21. A smaller solution or one with constant readings could first be padded to eight useful degrees. Hence the exact minimum is nine.

## A structural reduction

All optima have seven degrees above 63 and two from {60,61,63}. The pair counts are 14 for 60/61, 2 for 60/63 and 5 for 61/63. Each of these three columns flips on all 32 pairs differing only in the last bit. The seven high readings distinguish the 32 prefixes. Each optimum retains at most four of the six pivots.

More generally suppose two readings have form b XOR f(u), b XOR g(u) for last bit b and prefix u. All other readings form H(u). For different prefixes u,v the minimum distance over the last bits is exactly

    dist(H(u),H(v)) + [ (f XOR g)(u) differs from (f XOR g)(v) ].

Indeed the two low differences are either equal, in which case both can be canceled, or unequal, in which case exactly one remains. Siblings differ twice. Thus H must be injective and f XOR g must separate every distance-one pair of H. This is an exact test under the stated shape. The XOR is an analysis device, never an extra allowed probe. The six-bit census does not force this shape at longer lengths.

## Extension to every m ≥ 6

Set n=m+1 and D_i=2^n−2^i−(n−i). schedule.txt lists n followed by nine offsets below D₁, each in 0,…,119. This interval lies strictly above D₇, so it depends only on the first six bits. For n>253 use key 126+((n−126) mod 128). The binary review proves the normalized six-bit windows repeat every 128 levels. audit.py checks the normalized six-lag return and all explicit deletions. On keys 126–253 the witnesses retain 6,5,4,3,2 pivots on 38,65,17,6,2 keys respectively. This counts the supplied constructions only.

At n=11 use seven bits and eleven offsets 0,1,4,11,26,57,60,66,117,120,122. They lie above D₈ since D₁−D₈=247. exception.py checks all deletions on 128 prefixes. No impossibility for a six-bit window at that level is claimed.

For each later bit i use D_i and D_i−1 if n−i is even, or D_i and D_i−3 if odd. The binary review’s width-four first-difference lemma gives two distinctions at the first differing tail bit. These bands are disjoint and below the prefix window. A prefix difference already contributes two. The cost is 9+2(m−6), or 11+2(m−7) in the exceptional construction. probes.py returns ordinary degrees and checks lengths 6–8 directly. Longer minima are left open.

windows.py and seven.py independently evaluate reversed ghosts as in the review. They pack coefficients in 32-bit lanes, scale by 256 and keep residues modulo 512. At width at most 374, 374 times 511 squared fits in a lane. Positive shifts on the direct square use masked residues. For negative shifts the early coefficients are divisible by the required power of two. The direct term stabilizes in this width at step 18 since the only possible odd coefficient of the scaled series is at degree 256 and its square begins at 512. Ages above eight start outside the window. Each division is checked. The level-seven window is compared to the full integer computation.

## Replay

Extract to a fresh directory. Run **sh run.sh** with Python 3.10+ (assertions enabled), GNU C++17, OpenMP and standard Unix utilities. No network or external data is needed. Set OMP_NUM_THREADS to control parallelism. The AVX-512 population-count path has a scalar fallback. controls.py compares against direct enumeration of 2002 subsets in a positive control at level eight. The full search can take several minutes or longer. The final comparison is deterministic after sorting. Individual first-degree ranges can be replayed with ./replay START END <matrix.txt using zero-based half-open indices in [0,112].

For a quick witness check run python3 windows.py, python3 audit.py and python3 exception.py in sequence. This skips the exhaustive lower-bound replay.

## Independent exclusion and integration

This directory combines the first report's full census replay with
the two eight-set exclusions from the second report. Both supplied
nine-set lists agree after sorting. Run `sh exclude/check.sh` on
little-endian Linux to regenerate the rows in hexadecimal, compare
every bit against matrix.txt and replay the two shorter exclusions.
Use a scratch copy for run.sh because it writes intermediate files.

Both algorithms visit 167,549,733 five-column prefixes. In
[eight.cpp](exclude/eight.cpp) every pair missed after six choices
forces both remaining columns. A pair separated once forces at least
one. No candidate survives. The [second algorithm](exclude/independent.cpp)
groups words by the first five answers. A bucket larger than four
cannot survive losing one of three remaining readings. The 8,736,362
surviving prefixes yield 42,141 candidates, all rejected. These
exclusions suffice for minimality independently of the full census.

## Does redundancy cost wire length?

A new [Chapter 16 comparison](../../chapter16/README.md) uses the same
six ordered binary inputs, one output site and the numeric vector
with a leading one. For each of the 21 sets test the intact vector
and all nine possible surviving vectors separately. Include the
original six pivots as an unprotected baseline. The deletion index
is known. The calculation does not charge for a decoder or provide
a single circuit that withstands a broken wire.

**All 211 tensors give exactly the same ranks at site 3**,
(1,2,4,5,3,2,1) from left to right. This is their unique best site
among 0 through 7. The minimum is log₂(240) ≈ 7.906891.
The shared parity explains an upper bound. Every chosen component
is a function of the first five bits plus a constant multiple of
bit six. After cut j ≥ 3 with output on the left, this gives at
most 2^(5−j)+1 dimensions for j < 6. Before site 3 the prefix
count bounds the ranks. Exact elimination verifies equality.

At the right endpoint the pivot vector has rank product 25,088.
Intact optima range from 70,400 to 96,000. The unique cheapest there
uses 60,61,91,93,100,107,109,114,115. Thus a reading count alone
cannot determine the cost at a prescribed location. This comparison
does not minimize over arbitrary codes or over all six-probe sets.

Run `python3 geometry.py | diff -u geometry.txt -`. Each tuple gives
rank products at sites 0 through 7. A worst deletion maximizes the
product at a fixed site. The final counters check individual losses
and the shared central profile.
