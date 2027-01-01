# A square of seeds, two growth rules and the 22 primes

Exploratory research. Proofs use the preceding local residual lemmas and the pair estimates in Conservation.md. The finite witnesses are reproducible. No Lean verification. All addresses are low digit first with leading and trailing zeros retained. D,E are local orders at zero and one. The seed has four ternary digits. Order pairs written below are raw unless explicitly normalized.

## 1. Where the difference comes from

Use the two tests 00 followed by 12221112 or 21111221, in that order. Subtract the first pair from the second. The entire census of 81 seeds gives exactly four with absolute differences (6,8) coordinatewise.

| Seed | Digits | First test | Second test |
|---|---|---|---|
| 32 | 2101 | (1152,1152) | (1158,1160) |
| 34 | 1201 | (1152,1152) | (1158,1160) |
| 59 | 2102 | (1158,1160) | (1152,1152) |
| 61 | 1202 | (1158,1160) | (1152,1152) |

They are exactly 27b+r for b in {1,2} and r in {5,7}. The top digit reverses the orientation. The low pair switches the contact depth at one, but the output saturates. The seeds have the same initial orders (8,8). This finite digit classification makes no claim for other widths or other tests.

Here is the local calculation. At the entry after 00 take residual coordinates X,J and d=v(X)=8. For these four seeds the weights in D/Background/Minimum.md apply. For the low two digits 12 or 21 the first order is four at both places and the positive odd and following even bounds are 6Q and 12Q, Q=3^h. At zero use the empty bounds and the first two sign shifts in Witt-neighborhoods.md (changing a sign preserves the bounds). For 21 at one the first digit cancels the constant and the ordinary second sign gives the same estimates. For 12 at one use the variable residual in Witt-memory.md. After the first 1 the variable undergoes a negative sign, giving bounds 4,6,12. The following 2 cancels the constant, giving the variable zero step. The first orders are checked by prefix.cpp. The remaining 0,b,0,0 give successively (4,12,18), (8,16,24), (8,24,48), (8,36,72) using the earlier triple update.

Put C± = X⁵+(1±X)J. The contact theorem gives

    v(F±) = min(126d+3v(C±),145d)

away from equality of the two terms. The plus sign corresponds to 12221112. Both contacts have base order at least 48. The four sets of measured orders are

| Seed | v₀(C+) | v₀(C−) | v₁(C+) | v₁(C−) |
|---|---:|---:|---:|---:|
| 32 | 48 | 50 | 48 | 56 |
| 34 | 48 | 50 | 48 | 52 |
| 59 | 50 | 48 | 60 | 48 |
| 61 | 50 | 48 | 52 | 48 |

A contact excess r above 48 contributes min(3r,8) beyond 1152. Thus 2 gives 6 at zero. Every observed excess at one exceeds 8/3, giving exactly 8. For 34 the first extra orders are 2 and 4. probe.cpp independently reconstructs the two coordinates before the sign words by integral ghosts, with the high-place parameter squared. The printed coefficients for 34 at one use that squared parameter. The two curves differ by 2XJ of order 48, so both cannot have higher contact at the same place.

The identity with the seed orders of 17 is exact. It is not exclusive to that factor. The prime 23 also starts at (6,8), yet 46=2·23 gives (1116,2592) on both tests. The pair (6,8) at 34 has a sufficient explanation entirely internal to its digit geometry. This does not exclude a deeper multiplication identity.

## 2. Arbitrarily many powers of three

Use the symbols of Conservation.md. At an odd sign boundary write β for the current sign state. A test reads the last sign β≠0. The first-order unit is d and T=B−βA² has order 5d/2+δ. A_h,B_h denote rooted coordinate pairs. Assume the spread estimates (1) there. In particular T₁−T has order at least 8d/3. Assume 0<δ<d/6. The second local place of 17 instead uses (2) throughout. Digits 1 and 2 mean +1 and −1.

There are two operations on the terminal test. Everything before its final digit is retained.

* P replaces β by (−β,−β,−β). The new boundary d is 3d and the excess stays δ by the preceding conservation theorem.
* Q replaces β by (β,c,a,a,−a), with c and a arbitrary signs. The new boundary d is 9d and the excess becomes 3δ.

Proof for Q. First process the pair β,c. The new sign state is 0. The pair formula for the odd coordinate gives

    B' = B₁³−βA⁶+O(8d)
       = T₁³+β(A₁⁶−A⁶)+O(8d).

Here O denotes an absolute order bound. The sixth-power difference is of order at least 8d. Because 3δ<d/2, T₁³ is uniquely leading at 15d/2+3δ. Thus for d'=3d, the new B' has excess 3δ above 5d'/2.

Next process a,a. The sign state changes from 0 to −a. With X=A', Y=B' the first formula gives A''=X₁³−X²Y+O(5d'), since aX⁴−a(Y−aX²)²=−X²Y−aY² in characteristic three. The second gives B''=Y₁³−aX⁶+O(8d'). In B''+a(A'')² the contribution a X₁³ X²Y has order 15d'/2+3δ. The sixth-power difference and discarded terms have order at least 8d'. Also Y₁³ has strictly greater order since ord(Y₁−Y)≥8d'/3. This proves the rule. Both operations shrink δ/d by a factor of three, so they may be iterated in any order.

For the factor comparisons start at 122221111222 and 122222222111. Use the same operation on each. The ordinary excesses are at most 80 with d=3888 at 34, at most 18 with d=2916 at 17 and 12 with d=972 at 2. The hypotheses hold throughout. At the exceptional place of 17 the tied reading remains 9d/4. In Q the first new digit is the old tied test, then the pair boundary is at 3d, the sign from state zero gives 6d, and the next boundary is 9d. In P the intermediate orders are 2d and 3d. Thus the full factor histories agree. The products can already disagree at interior tests of Q. This is a terminal difference formula, not a claim that the histories of 34 match until the end.

With p applications of P and k of Q the two terminal product pairs are

    (B,B) and (B+6·3^k,B+8·3^k),
    B = 9720·3^(p+2k) + 72·3^k.

The count of operations affects the terminal geometry; the order of operations can still change the intervening history. In particular the terminal readings recover k from the gap and then p from the common baseline. For a separate check, the previous depth-12 family with gap (18,24) has excesses 216,234,240 within the required range. Applying Q with c=a=1 produced (88128,88128) and (88182,88200) in the direct sixteen-digit ghost evaluation. The differences are (54,72). The two histories of both factors agree at every stop.

The two fixed bits at positions 6 and 7 still distinguish these paired orientations. This is not a universal one-bit theorem. On a fixed starting side, the newly consumed nonterminal blocks are distinguishable as P starts with −β and Q with β. After the first digit the lengths are known and the choices for c,a are visible. With the seed fixed there are as many operation records of length 2j extra digits as given by R₀=R₁=1, R_j=R_{j−1}+4R_{j−2}. The corresponding infinite address construction has dimension log₃((1+√17)/2)/2. Indeed at each boundary a single cylinder of relative length two digits and four disjoint cylinders of length four digits are available. Their ratios to the power of the stated dimension sum to one. The induced probability measure and bounded block lengths give the matching lower bound. This dimension concerns the operation records, not the strict boundary of 35.

## 3. Entropy of exceptional contact

There is a full-entropy result on sign runs. It concerns a subalphabet and does not settle the ternary problem. Start at the high-contact entry after 000 for 35. Use the polynomial column rule from D/Background/Witt-primes.md. After the first sign β the column is (1,0). For each subsequent pair of signs a,c set b=β−a, multiply the column by

    I + z (1,b)ᵀ (a−cb², cb),

then replace β by b. The first column entry has constant term 1. A nonzero second polynomial makes the tied reading uniform by its first nonzero coefficient. Untied sign readings and the end of each pair are uniform anyway. An identically zero second polynomial is a request for deeper contact information. It need not signal failure.

### Rare endpoint contact

Take independent uniform signs. Write S=P₂/P₁. For every fixed m, modulo z^(m+1), the state (β,S) has 3·3^m possible values. Each choice of a,c gives a permutation: the old β follows from b,a and each matrix has unit determinant in the truncated ring (meaning an invertible element). The uniform measure is stationary.

The finite chain is irreducible. From β=1 the four-letter loops in Witt-tensor.md, section 3, realize every slope from 0. To recall the argument, the degree-one parts of loops A,B,C span the traceless matrices. Finite-ring inverses are positive powers. Commutators realize every traceless leading correction at every higher degree since brackets span the same space. A lower-left correction sets the next slope coefficient without disturbing earlier coefficients. Any other sign state is accessible by choosing a and the corresponding slope map is bijective. Since the transitions are permutations on a finite set, reachability from one state implies irreducibility. At slope zero the state β=1 admits loops of pair lengths two and three via 1→0→1 and 1→0→−1→1, choosing c=a when leaving 0 or changing between nonzero signs. Hence the chain is aperiodic.

The limiting probability of S=0 through index m is exactly 3^(−m). Consequently the probability of an identically zero polynomial tends to zero as the pair length grows, by first fixing m, then letting m increase. Exact counts for 10 pairs give 54787/1048576. They count zero slopes, including cases where a deeper test could still decide the order.

### Full sign entropy with safe intermediate stops

Rarity at a single endpoint would not suffice. Let H be the three exact zero-slope states. For each s in H write q_s(k) for the probability of no return to H in the next k pairs. At least one of these three sequences is nonsummable. Otherwise, starting in H and decomposing by the last visit to H through time n gives

    1 = Σ over j=0..n and s∈H of Pr(state at j = s) q_s(n−j).

For bounded n−j the factors Pr(state at j = s) tend to zero. The remaining sum is bounded by the tails of the three presumed summable series. This is impossible. Thus along a subsequence one state has q_s(k)=exp(−o(k)), since exponential decay would be summable.

Each of the three starts is safely available. Take the initial sign ±1, or take 111 to reach state 0 with zero slope. In the latter case the high-contact condition makes the 11 reading exactly five by the scalar X⁵ term (the incoming J is strictly above order five), then the next sign gives order six. In an escape from a zero-slope state with β nonzero the first sign cannot be tied, as b=0 would keep slope zero. From β=0 no sign ties. Every later pair starts with a nonzero slope. Hence all intermediate stops of the no-return words are uniformly certified. After k pairs there are 4^(k−o(k)) such words on the subsequence. At this odd boundary the triple has u≥2d,v≥3d. A zero reaches Z, and two more zeros restore high contact. The blocks are repeatable.

Thus the protected runs achieve the full binary information rate on the sign alphabet with bounded extra trits per block. In the ternary address metric the corresponding lower bounds approach log₃2, below the previous 0.980749847060 for the larger graph. The entropy statement is new information about the mechanism of exceptional contact. Inserting arbitrary zeros changes the state and the proof does not cover those inputs. A complete route to dimension one would control such restarts without paying a fixed loss per run. The previous graph bound stands.

## 4. Prime map

Each of 22 primes below 81 is read at width four. Normalize the pair for a test word w by dividing D and E independently by their initial values. Evaluate the endpoint even if a strict prefix has failed. Strict survival instead requires equal normalized orders at every stop. The formal reference is the order produced by [X]. The CSV reports fractions exactly. The positive index column is the first j with p dividing 5·3^j−1, left blank when absent, an independent scaling-family statistic.

For words of length at most 1 through 10 the numbers of distinct full normalized profiles among primes are 13,19,19,19,19,19,19,22,22,22. The only remaining collision through seven is the set {2,3,5,7}. The pair of endpoint tests 011 and 12221112 separates all 22 at depth eight. Through ten no one tested endpoint separates more than 18. Thus the depth is minimal and the number of endpoint probes is minimal within this horizon. No claim is made about a single longer probe. A seed known only to be between 0 and 80 may share a prime signature. Seed 40 has an undefined ratio and is omitted from the comparison with nonprimes.

There are 15 different strict survival trees through depth ten. For example 17 and 23 both start at (6,8) and have identical strict trees. The 12221112 readings are (138,243/2) and (139,243/2). For 5 and 7 the distinction instead appears at one. Their readings are (279/2,144) and (279/2,141). The first eight-digit probe where 2,3,5,7 split into four has exactly the same address as the positive contact test in section 1, with no prefixed zeros for the primes.

Correction to the earlier chat table: the previous file counts gives 55795 certified parents and 51973 complete parents at depth ten. Its depth-eight and depth-twelve totals are unchanged.
