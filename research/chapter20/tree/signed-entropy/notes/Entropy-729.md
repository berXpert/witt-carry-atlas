# Signed entropy and the waiting-time threshold inside 35

Exploratory Chapter 20 research. Read words low digit first. The graph bounds use the local arithmetic of PR 53, its subsequent rooted expansions, sign reflection, entrance and contact arguments described in the earlier bundled notes. This is a conditional computer-assisted research result. No complete independent two-place replay or Lean proof is claimed.

## 1. The next coefficients

Use D(w) and w_n from Signed-family.md. Let Δ_n be the first degree in D(w_n)+D(w_(n−1))³ less 53·3^n, meaning the difference between that degree and 53·3^n. The offsets through n=7 are 2,2,2,12,6,36,18. The signed leading term agrees at every tested stage. The last formal replay reaches degree 115911 with 399 further degrees of precision. The observations Δ_6=3Δ_4 and Δ_7=3Δ_5 suggest testing 108 and 54 next. They do not establish a recurrence. The chosen words alternate two seed branches and a repeated block, so a law for one itinerary need not apply to all signed words.

## 2. Counting signed returns

Start after 11222. The uniform state of Signed-family §1 has b=1, C_i=0, d_i=1. Restrict to pairs with h=b−a either zero or a=c. On a tie both second signs preserve a nonzero d. On a nontie require c=a=2, reversing d. Forgetting its sign for the count, the transition matrix in b order 0,1,2 is

    [0 1 0]
    [2 0 1]
    [2 0 0].

Its growth per pair solves λ³=2λ+2 and gives log_3(λ)/2 ≈ 0.259682 per digit. Tracking the sign doubles the states. The lifted graph is strongly connected and aperiodic (there are sign-preserving loops of lengths three and four at label one, and a sign-changing return of length two). Thus either required sign at the end has the same exponential rate. Appending the tied sign closes a word with the required leading term. This is an unconditional combinatorial count for these transitions, conditional on the earlier pair lemma for its arithmetic interpretation.

### Allowing intermediate departures

The larger count uses the Chapter 20 polynomial columns in g/returns.py. The application of those columns with arbitrary repeated polynomial reduction should be independently reviewed. Treat the resulting entropy as an exact graph computation and a candidate lower bound for this arithmetic family. It is not the entropy of all valid words.

Represent the two polynomial columns as P,Q with P(0)=1, Q(0)=0. The uniform endpoint coefficients here are the unshifted C,D from returns.update, retaining a common C even when all pairwise differences vanish. They are not just the differences C_i in Signed-family. Initially (P,Q,C,D)=(1,0,0,1). For signs a,c set h=b−a, ℓ=a−ch² and

    L=ℓP+chQ,  P'=P+zL,  Q'=Q+zhL,
    t=−(ℓC+chD),  C'=C+t,  D'=D+ht,  b'=h.

All entries are over F₃. A tied intermediate step requires Q≠0 or D≠0. Discard states with C=D=0. Reduce the polynomial pair by its gcd normalized to constant one. This keeps all future zero-column tests in this recursion because updates are homogeneous in the two columns and independent of the endpoint update. Keeping only D gave incorrect endpoint predictions in two controls. The common C contributes again when ℓ is nonzero.

Cap the number of coefficients retained in each reduced polynomial by discarding transitions that exceed the cap. Keep the strongly connected component containing the start. End at Q=0 with nonzero label and prescribed D, then append the label digit. shortentropy.py uses 400 integer path-count iterations and bounds the eigenvalue by componentwise ratios.

|Coefficient cap|States|Pair growth, rounded|Base-three exponent per digit|
|---:|---:|---:|---:|
|2|30|2.195823345|0.35797755|
|3|104|2.231830363|0.36538006|
|4|1,330|2.252205364|0.36951612|
|5|13,052|2.262077607|0.37150672|

For the last graph, pair growth lies between 2.2620776065 and 2.2620776066. Every state is reachable from the start in exactly 41 steps and the graph is strongly connected, so the exponential rate applies to both target signs. The per-digit count is about 0.588824 bits. No sign-only construction can exceed log_3(2) in ternary dimension. The direct formal controls check 41 short tests of endpoint order and sign and 46 selected positive endpoints through five extra pairs (some overlap). The latter check only the leading coefficient of the tied first slot. They do not verify the complete infinite reduction argument.

## 3. The 816 omissions

Cut immediately after the last zero and orient the following sign to 1. Ranks are ordinary indicator-matrix ranks. Reversal doubles the oriented counts.

|Trailing signs|Words|Shape|Rank|
|---:|---:|---:|---:|
|12|192|12 × 8|1|
|10|40|6 × 8|2|
|6|64|16 × 2|1|
|5|8|1 × 4|1|
|4|184|56 × 2|2|
|2|200|100 × 2|2|
|1|128|64 × 1|1|

The 192 are a full rectangle. For starts beginning 00, drop those zeros using the entrance loop. The six remaining prefix digits use the earlier ck7 table for 110100 and its companions (weight 111/5) or 120100 and its variants (99/4). For the other four starts remove 100 or 200 and use 121001 or 212001, including the oriented sign. After the removed digits the first series has order 2, slot one has relative order at least 5 and subsequent rooted even and odd floors are at least 3 and 6. correct192.py repeats the Beyond-48 cubed correction with the weaker second-slot floor 5. For both words the surviving unique monomial has degree 242 at weight 1452 in sixths. This gives coefficient +1 at 25 and a nonzero residual at 76/3. The k values at 24 are respectively 0 and 2. The 8-digit floor checks are in floors192.py. The symbolic tests use five pairs and terminal d=1458. All 192 have a unique leading term with 0<5g<d. Of them 176 use the early destination and 16 at g=243, the 8/3 boundary, use the tie, either sign and 00 to contact.

The new graph has 640540 reachable subsets, return length at most five, and 11774 minimized states. The integer growth interval is [2.99991141575284,2.99991141575285). Thus the conditional strict bound is >0.99997312198. Exactly the 192 leave the universal omission set at length 20. The 624 remaining words still have unresolved certificate status.

## 4. Supplemental labels at width six

The earlier sample rules are retained. New minimal six-digit addresses use 000 padding, precision 500 for prefix reads and 9000 for full reads. Saturated required orders are excluded. Older measurements retain their original cutoffs. The sufficient tests qualify 502 and 516 addresses respectively, with 755 and 508 unordered products. The old two-parameter class of each factor is supplied along with its supplemental label. labels729.cpp exhausts assignments up to independent renaming inside each known class. Lower limits follow from infeasibility at K=13 and 17, upper limits from the tables in try0.13 and test17 independently verified by upper729.py. The exact minima are therefore 14 at zero and 18 at one. Separate conflict cliques give lower bounds 13 and 17. The exponent prediction 3^(w−3) fails on this sampled decoder problem. Different guard coverage or complete uncapped arithmetic classes could change its minima.

## 5. A weighted threshold and a first-failure criterion

For the admitted prefixes L_n let p_n=|L_n|/3^n and F(s)=Σ s^n p_n. The old and new graphs have thresholds 3/λ about 1.000029531083245 and 1.000029528954320. At s=1.00002953, crossing.py verifies s A v < 3v for the old graph and s A v > 3v for the new graph with positive integer v from 200 iterations. Comparing with the constant vector shows finite versus divergent F(s). This weight was chosen between the measured thresholds. The ordinary means rise from 33885.10593 to 33887.55053. A proof at every s arbitrarily close to one remains missing. The weighted crossing expresses the growth improvement in different coordinates.

A separate sufficient condition needs no return assumption beyond the established lower bound. Start with normalized uniform ternary mass on the entrance. Let B_n count length-n words whose first genuine arithmetic failure occurs at n. These cylinders are disjoint. If infinite survivors have mass zero, then

    p_n = Σ_(j>n) B_j 3^(−j)

for the actual survivor tree. If limsup B_n^(1/n) < ρ = 2.99991141575284, choose an intermediate rate r<ρ bounding B_n eventually. The sum gives |L_n|=O(r^n), contradicting the admitted graph's lower growth. Hence this strict rate gap would give positive uniform mass and Hausdorff dimension one. The same proof works for any larger prefix-closed safe tree whose paths are genuinely strict and which includes the measured lower bound. A stronger version needs only summability of Σ B_n/ρ^n, since the tail then gives |L_n|/ρ^n→0 while the positive graph vector gives a fixed positive lower bound.

For the fixed finite certificate the proposed separation cannot hold. Its failures have full graph growth in the limsup because every path has a uniformly bounded opportunity to meet a universally omitted block, and the graph has growth below three. At depth 20 there are 47436 first rejections, 70332 total entrance omissions and 624 universal omissions. These are distinct counts. At depth 80 the conditional loss is about 29.5281 per million. No corresponding arithmetic first-failure estimate has yet been proved.

## Replay

Run bash runentropy.sh with Python and NumPy. DEEP=1 also rebuilds the large computations with C++17 and GMP. The bundle includes earlier notes and source data. The default checks stored outputs, recomputes graph and entropy inequalities and verifies the label assignments. This note is exploratory and has not been integrated into the Atlas.
