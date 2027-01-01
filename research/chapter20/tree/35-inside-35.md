# Three meanings of 35 inside 35

Exploratory research. The arguments build on Tree-inside-35, Conservation-54 and the earlier local lemmas included with the replay. The new proofs use some exact finite calculations. See [Lean scope](lean/README.md) for the verified fragments.

Read words low digit first. The local readings D and E must satisfy D/10=E/8 at every stop for strict survival from the four-digit seed 35. Begin with the safe 000. In a sign run, 2 represents −1. The safe four-sign loops B=2112 and C=2211 act after a first sign 1. Address a at width four has the 325-digit word H(a)=1 C^(81−a) B^a. All addresses begin at the same seed. Address a denotes a reachable slope, not the raw Witt residual of the integer a.

## 1. Nesting a copy of the tree

The depth-four cylinder of address 35 consists of 35+81x for x in the 3-adic integers. This is the natural identification that retains the four low trits and puts the new address immediately above them. It shrinks every 3-adic distance by 1/81. Starting at zero and applying this identification n times gives

    x_n = 35(81^n−1)/80,       16x_n+7 = 7·81^n.

The first three addresses are 35, 2870 and 232505. In ordinary ternary notation they are 1022, 10221022 and 102210221022. The limit is −7/16. The n-th approximation matches exactly 4n low trits of the limit. Ordinary integer magnitude grows without bound.

This construction happens within the slope series. Write ⊕ for (U+V)/(1+UV). Since R_81(z)=z^81, the map on slopes is

    U(z) ↦ R_35(z) ⊕ U(z^81).

It has a unique fixed series with zero constant term by contraction in the z-adic topology. The fixed slope is R_(−7/16), and taking (1+U)/(1−U) gives the algebraic relation

    (1+U)^16 (1+z)^7 = (1−U)^16 (1−z)^7.

At finite depth this can be realized by appending 35·81^n further copies of B when extending x_n to x_(n+1). This uses long blocks. Simply repeating H(35) is a different experiment addressed below.

## 2. Multiplication is substitution

For slope R_a, the Cayley transform K(U)=(1+U)/(1−U) satisfies

    K(R_a(z)) = K(z)^a.

For nonnegative integers this follows by expanding the B matrix, or induction from its action R ↦ (R+z)/(1+zR). Since the constant term of R_b is zero, substitution is well defined and gives

    K(R_a(R_b(z))) = K(R_b(z))^a = K(z)^(ab).

Invert K. Together with the established addition law this proves

    R_(a+b) = R_a ⊕ R_b,        R_(ab) = R_a ∘ R_b.

Both identities extend to 3-adic addresses by continuity. Indeed ord_z(R_a−R_b)=3^v₃(a−b) for distinct addresses. At modulus z^(3^m) the map is therefore an isomorphism of the residue ring onto the slope image with these two operations. The multiplicative identity is z and zero is the zero series. Composition commutes on this image. General series do not have that property.

In particular R_5 ∘ R_7 = R_35, R_35 ∘ R_35 = R_1225, and the latter is R_10 at precision z^81. The direct coefficient check ringcheck.py computes every substitution through the five-trit universe using truncated powers of the inner series. No answer from the address product is used to build those powers. The interactive page uses a second algorithm at width four.

### How much is an ordinary digit action?

A known integer multiplier b can be compiled by replacing each repeated B in the address encoder by b copies of B and reducing the resulting exponent modulo the chosen width. This is an action on the encoding. For b=3 the corresponding action on the series is cubing. One fixed appended sequence of sign pairs at a fixed incoming sign state generally cannot multiply every current slope by b. Such a sequence acts by a degree-one fractional linear transformation over F₃(z), invertible with constant matrix identity at z=0.

Here is a stronger check. Suppose a single such transformation realizes multiplication by b on all 3-adic slopes. Since zero is fixed it has form L(U)=dU/(1+cU). Test U=z^q for q=3^r. Then L(z^q)=R_b(z^q), so division by z^q and passage to the limit forces d to be the linear coefficient of R_b, necessarily one by the constant matrix condition. Since R_b is odd, subtract z^q, divide by z^(2q) and take the limit. This forces c=0. Injectivity gives b=1. This obstruction concerns fixed sign-pair suffixes at all precisions. It does not prohibit width-dependent circuits or transformations with extra stored inputs.

### Why 8 and 62 appear in the multiplication orbit

For m≥2, the order of 35 modulo 3^m is 2·3^(m−2). Indeed 35≡−1 modulo 9, and 35²−1=1224 has 3-adic order two. Cubing 1+u with v₃(u)≥1 raises the order of its difference from one by exactly one. Raising to a power prime to three preserves that order. Odd powers of 35 are not one modulo three. This proves the formula. The orbit of one is contained in the residues ±1 modulo 9 and has exactly their cardinality, so it fills those two classes. In the limit the powers are dense in their union.

Modulo 81 the orbit is

    1,35,10,26,19,17,28,8,37,80,46,71,55,62,64,53,73,44.

Since 35^6≡28=1+27 modulo 81, taking six steps cycles 35→8→62→35. At any width m≥3, a third of the order similarly generates the three lifts of each unit in this orbit over its parent. The subgroup of elements congruent to one modulo 3^(m−1) has three elements. The indicated power lies there by the order at the preceding width and has order three.

By the same valuation proof, 5 generates all units and 7 generates the units congruent to one modulo three. Their product 35 is already −1 modulo nine. This explains the orbit sizes 54,27,18 at width four.

The nesting limit −7/16 is −1 modulo nine, hence is approached by powers of 35. For example, powers 1,829,56233 match the first one, two and three nested addresses modulo 81,6561,531441 respectively. These are finite congruences. The exponent sequence and the nested address sequence are different.

## 3. Repeating the actual word forever

For every a from 0 through 80, the infinite extension 000 H(a) H(a) … survives strictly from 35. This is a computer-assisted statement about the two local orders. It neither identifies all residual coordinates nor asserts a periodic return of the entire residual.

After one sign initialize β=1 and (P₁,P₂)=(1,0). For each following pair u,c set b=β−u and l=u−cb². Update the column by adding z(lP₁+cbP₂)(1,b) and put β=b. All arithmetic here is in F₃[z]. The earlier local sign lemma gives a common factor two for a nontied first sign, and 2+(1−3^(−j))/2 when u=β and the first nonzero index of P₂ is j. At the pair endpoint the order is always three times the incoming order. The lemma continues the column across a tied stop. Only a tie with P₂ identically zero needs additional order information.

For H=H(a) the aligned period following the first sign is H with its first sign removed, then H, then 1. This has 325 pairs. Iterate the recurrence modulo z^k, checking every tied first stop until the truncated column and β return. Products never lower z-adic precision. A detected nonzero coefficient at each tie resolves infinitely many future repetitions. The bit-plane code certify.py supplies the following distribution.

| Largest required nonzero index at a tie | Addresses |
|---:|---:|
| 4 | 27 |
| 5 | 18 |
| 6 | 9 |
| 10 | 18 |
| 28 | 4 |
| 29 | 2 |
| 81 | 2 |
| Unbounded, including an exact cancellation | 1 |

At address 35 the truncated column and sign state modulo z^11 return after 81 aligned periods, or 162 word lengths. Across 26,325 pairs the tied indices are 1,2,3,4,5,7,9,10. The largest index for 8 and 62 is also 10. Literal repetition leaves the original address family in midstream. For instance just before the last digit of H(35)² the slope has order 10. No nonzero address slope has order 10 since its order must be a power of three. The final multiplier of that double word is 9^162(5−3^(−10)).

### The exceptional address zero

H(0)=1 C^81. The modulo z^82 check closes after 729 aligned periods. Limitations of this check occur precisely at pair offset 324 in digits (zero based) of aligned periods 3n, also zero based. These are the first digits of copies 6n+2. At n=0 the whole second polynomial is zero, and the earlier conservation theorem for 1 C^81 followed by 1 gives the common order factor 5·9^81+2.

For n≥1 take the matrix M of three aligned periods, which restore β. Its entries are denoted a,b,c,d in row order here. Direct multiplication in discr.py gives ord c=82 and ord Δ=2 for Δ=(a−d)²+4bc. At the exceptional location the column is C^81 M^n (1,0)ᵀ. The last C power scales its second entry by a unit. Write n=3^r h with h prime to three. Since M(0)=I, the lower left of M^h equals c times a unit with constant term h, by Cayley–Hamilton. In characteristic three the lower left of a matrix cube equals its lower left times the discriminant. Its discriminant is cubed. Also Δ(M^h)=Δ(M) times the square of that same unit, as follows by writing M^h as a scalar matrix plus a multiple of M. Thus the first nonzero index at the exceptional location is

    82 + 2(1+3+…+3^(r−1)) = 81 + 3^v₃(n).

This is always finite and is unbounded. The formula closes the one case the fixed-precision census cannot certify. It is an unbounded requirement for direct coefficient scanning, not a proof that no other compressed prediction method exists.

### Switching between companions, including deeper copies

There is a stronger statement than literal repetition. For any list of widths m≥3 and any addresses a modulo N=3^m satisfying a≡8 modulo 27, concatenate the words H_N(a)=1 C^(N−a) B^a in any order. The whole path after the safe 000 survives at every stop. In particular one may choose any sequence of 8,35,62 at width four. One may also use the increasing widths 4,8,12,… with addresses 35,2870,232505,…, entering a deeper copy each time. The latter assertion is about successful concatenation. To hold a particular slope R_a at an endpoint use the direct B-count encoding of §1.

Here is why one finite check suffices. After the initial 1 group successive words in pairs. With p=N−a, the first part after its leading digit is C^p B^a. The second part, including the first 1 of the next pair of words, is exactly

    1 C^p B^a 1 = (1221)^p 1211 (2211)^(a−1) 21

using the second word's own p,a. Each of the repeated four-digit words 2211,2112,1221 restores the entering β for every β. Its matrix is I+zL(z), so 27 copies act by the identity modulo z^11 in characteristic three. Every intermediate tied test during such a repeated block therefore also repeats with period dividing 27 in the truncated model.

The reference choice H_81(35) has four repetition counts 46,35,46,34. Every count is at least 27 and covers every phase of its loop. The corresponding counts of every allowed alternative have the same residues modulo 27. All loop exits are identical in the truncated model. Every interior stop is a phase already checked in the reference run. The intervening fixed digits agree as well. Induction over the word pairs now uses the 81-period finite certificate for address 35. This proves the switching statement for arbitrary lists, including infinite ones. At fixed width four these three distinct equal-length choices already give a full three-symbol shift on 325-digit blocks. Its dimension in the original ternary metric is 1/325, not one.

### What zero does at different widths

At the special test just before copy 6n+2 of H_N(0), n≥1, the first nonzero index is

    N + 3^v₃(n)         for even m,
    N − 1 + 3^v₃(n)     for odd m.

To see this put N=3^m, m≥1. For a double word after alignment the pair blocks are (2211)^N (1221)^N 11. Write K_b,D_b for the first and second four-digit matrices at entering state b. The last pair decreases b by one, hence the three successive starting states are 1,0,2. All K_b are upper triangular. Each block starts at I modulo z, so the N-th powers are I modulo z^N. The D_b have lower-left entries z+z²,z,z respectively and discriminants −z²+z⁴,−z²+z⁴,z² respectively. The matrix-cube identity above gives lower-left entries of their N-th powers, modulo z^(N+2), equal to s z^N(1+z), s z^N, z^N with s=(−1)^m. The final pairs have diagonal entries (1+z,1), (1,1+z), (1,1+z), with zero lower-left entries. Thus the full three-period lower left is z^N(1+z)²[2s(1+z)+1] modulo z^(N+2). Its order is N+1 for even m and N for odd m. The full discriminant has order two from the difference of its diagonal entries. The same powering argument proves the formula. This paragraph concerns these special stops only. The complete all-stops conclusion above for address zero was checked at width four.

## 4. Comparing the actual series behind the two memory scales

Work separately at the two places of 35. Divide local orders by g=10 or 8 so the first slot after 000 has order one. Write X₀ for that slot. For a quotient of series the order is the difference of orders. All limits below are local series limits. The two compared observables are specified explicitly, since changing their normalization can change higher-order agreement.

### Residual ratios under continued zeros

Let r_j(k) be the j-th slot after k zeros on 35. Write X_k^*=r₀(k), J_k=r₁(k). Thus X₃^*=X₀. Since X_(k+1)^*=X_k^*+J_k and ord J_k=2k+1, the first slot tends to X with ord(X−X₀)=7. For every i≥1 the ratios

    G_i = lim r_(i+1)(k)/r_i(k)

exist, and for e_i=2·3^i,

    ord G_i = e_i,           ord(G_i/X^e_i − 1) = e_i−2.

To prove convergence put u_j(k)=r_j(k)/J_k for j≥1. Then u₁=1 and the settled-coordinate theorem in Tree-inside-35 gives ord u_j(k)=3^j−3 for j<k. Its tail estimate implies ord u_j(k)−3(j−1) tends to infinity uniformly in k≥3 as j increases. Indeed for j≥k the lower bound is (4/5)3^((j+k)/2)−2k−1−3(j−1). All j≥2 satisfy ord u_j(k)≥3(j−1).

At each fixed positive coordinate j the zero-update polynomial has linear part in the shifted input r_(j+1)−(X_k^*)^(3^j−1)J_k. All nonlinear terms after division by J_k vanish in the limit since every shifted coordinate has order at least ord J_k. Thus the normalized iteration differs by a vanishing error from the map

    F(u)_j = (u_(j+1)−X^(3^j−1))/(u₂−X²).

Use minimum weighted order min_{j≥2}(ord difference_j−3(j−1)). On the complete closed set u₁=1, ord u_j≥3(j−1), the denominator has order 2 and the numerator has order ≥3j for j≥2. Thus F maps this set into itself. Input differences of weighted order s give numerator differences ≥s+3j, and denominator differences ≥s+3. Quotient differences therefore have weighted order at least s+1. The vanishing errors are uniform in this metric by the tail estimate for u(k+1) and F(u(k)). The strict contraction then gives convergence to the unique fixed point: each iteration raises the accuracy by at least one until the current error intervenes, and those errors tend to zero.

At the fixed point put λ=u₂−X², of order two. Then

    λ u_j = u_(j+1) − X^(3^j−1).

Since ord u_j=3^j−3, the second term dominates the right side. Dividing adjacent identities gives the claims above. In detail the denominator correction u_(i+1)/X^(3^i−1) has order e_i−2 and the numerator correction has strictly higher order. It follows also that ord(G_(i+1)/G_i³ − 1)=3e_i−6. The leading Frobenius relation does not hold as an exact series equality.

### Programmed ratios

Start at the three-zero entry. Read 1 C² (1122)^i. Let A_i be the first slot and T_i be the second minus A_i². This T_i is also read by a final 1. Define

    d_i=162·9^i,    e_i=2·3^i,    M_i=T_i/X₀^(405·9^i).

Here M_i removes the principal growth using the actual starting series. The earlier program theorem gives ord M_i=e_i. A stronger identity is

    ord(M_i / X₀^e_i − 1) = 3^i.

The base check unit.cpp gives ord(T₀−X₀^407)=408 at both places, with leading signs of X₀,A₀,T₀ all −1. It also gives ord(A₀+X₀^162)>163: the first correction of A₀ beyond its leading monomial has normalized offset 8.1 or 40.5, while raising X₀ to 162 multiplies its smallest possible positive offset by at least 81.

For clarity use O(c) for a series of normalized order at least c. The pair formulas of Conservation-54 give A_(i+1)=A_i^9(1+O(3d_i)), so ord(A_i/(−X₀^d_i)−1)>3^i inductively. For the first pair 11, write d=d_i, δ=e_i. The new first slot U is A_i³(1+O(d)), and the second slot V=T_i³+O(8d). The relative precision of V is at least d/2−3δ. For the second pair 22 the new discrepancy has leading expression −U⁵V. The omitted cubed V term costs an extra 6δ and the other error terms cost at least 3d/2−3δ, by the two pair formulas. Each of these precisions is strictly larger than 3^(i+1). Therefore

    T_(i+1) = −A_i^15 T_i³ (1 + error of order > 3^(i+1)).

In replacing −A_i^15 by X₀^(15d_i), the relative error gains a factor of three in order because 3 divides 15. Thus M_(i+1) equals M_i³ to relative order strictly beyond 3^(i+1). This proves the exact first correction by induction.

### The comparison

X and X₀ agree to relative order six, so replacing X^e_i by X₀^e_i has relative cost 6·3^i. Since e_i−2>3^i for i≥1, comparison gives

    ord(G_i/M_i − 1) = 3^i,      ord(G_i−M_i)=3^(i+1).

Thus the two observables agree in their leading term, including coefficient. The first disagreement is itself on the next ternary scale. At i=3 the common order is 54 and the discrepancy has order 81. At zero and one the corresponding raw orders of the difference are 810 and 648. These are deductions for the limiting ratios. For each fixed i the comparison also holds for sufficiently many finite zeros by local convergence. The proof does not require a uniform finite stopping width for every i.

## 5. Which zero interruptions cost no sign choices?

In a mask, 0 is a required zero and s can be either sign, independently at every occurrence. The earlier 9/4 state allows all signs during an uninterrupted run. A single sign followed by zero takes it back to the enhanced region with positive even lower bound 6Q, instead of the defining exact 4.5Q. Thus it is not invariant under arbitrary interruptions. Leaving it alone does not imply a disagreement.

There is a useful family of interruptions with no sign-choice loss. After the initial 000, every sequence of runs of at most seven signs separated by at least two zeros is safe, for every assignment of signs. Another sufficient rule allows nine signs with at least four zeros between runs. These are results of the graph audit described below. They are not claimed to be sharp arithmetic thresholds.

Use the 189328-state graph of Invisible-histories with the earlier local proofs as inputs. Minimize while marking the entry and the forbidden state separately, then track a set of states. For 0 take the zero successor of every member. For s take the union over both signs and all members. Reject if any such successor is forbidden. This universal test gives 388 reachable sets. Closing the entry under the single-zero block and each of the blocks of j signs followed by two zeros, j=1,…,7, avoids rejection. Similarly for four zeros and j=1,…,9. A final incomplete run is a prefix of a permitted block. The shortest masks left undecided by this certificate occur at length nine. Every length-nine word actually passes from 35 after 000 by the earlier direct calculation. A missing edge is not evidence of arithmetic failure.

For the live graph, weight an s edge by either one, to count masks, or two, to count actual ternary words. A zero edge always weighs one. For each matrix M take v=M^199 1. Exact minimum and maximum ratios of (Mv)_i/v_i give the following growth intervals.

| Language | Growth per digit | Entropy / dimension lower bound |
|---|---:|---:|
| Certified masks | [1.940694766013,1.940694766014] | 0.9565732276 bits per position |
| Certified addresses in those masks | [2.759808531738,2.759808531739] | 0.9240396409 in the ternary metric |

At length 15 the graph accepts 25576 masks and all 6884139 ternary assignments in them. Use probabilities per allowed digit proportional to the target weight v to obtain the usual cylinder bound. These are estimates for a stronger, simultaneous all-sign requirement. The prior lower bound 0.9807502030924 for the unrestricted strict set still stands. Neither estimate proves dimension one.

## 6. Can the 737 detector be compiled into a digit word?

Recall the earlier polynomial observable. Write Y for the native response of 737, Y₀ for its response after an extra zero, I=Y₀−Y. The polynomial

    L=(I−Y²+Y⁴)²+Y⁵(1+Y)²

has local orders (73,64). No ordinary extension of any finite length can give that pair. In fact any endpoint with min(D/10,E/8)<9√3 has equal normalized readings. This statement does not require earlier stops to pass.

### Reduction to finite length at bounded order

Put α=√3 and normalize orders by 10 or 8. At 737 the residual slot j has order at least α^j, from the leading sign and the bounds in Tree-inside-35. Indeed before the sign the high-contact bounds give after the sign first order 2, odd bounds 4Q and following even bounds 6Q in the old units. If s signs have been appended since 737 the bounds become at least α^(s+j). A sign shifts each coordinate by one and its scalar has order at least α^(j+1) times the incoming first order by Witt-neighborhoods. A zero preserves the bounds. Carries at slot j obey the same lower bounds by homogeneity with weights 3^i, since the lower input bounds divided by their weights decrease with i. Thus five signs suffice to reach the cutoff at both places, permanently.

After s signs put D*=α^s. During m≥1 consecutive zeros the first positive order is at least (2m+1)D* and each slot i≥2 is at least (α^i+2m)D*. For the first zero the shift into slot one costs at least 3D*. Subsequently it costs (3+2m)D* and the carry −XJ(X+J) reaches at least the same order. At i≥2 the shift gains at least α^i(α−1)>2 in D* units. For a carry use the lower slots of the shifted input and [X]. Each factor costs at least α^(2−i) per unit weight in D* units. At least one factor is shifted. For m≥1 this factor contributes an extra 2m beyond the per-weight bound, using that the shifted slot zero has order ≥2m+1 and all others have bounds α^(j+1)+2m at index j. The carry therefore costs at least 3^i α^(2−i)+2m, sufficient for the next bound.

With s=0,1,2,3,4 signs so far, cap the next zero run at 8,4,3,1,0 respectively. At each cap all positive slots have order ≥9√3 in normalized units, including the cap zero at s=4. Further zeros change nothing below that precision. This follows from [X]+Sr, since the shifted input is zero modulo the cutoff. Future digits are integral coordinate polynomials, so the congruence persists under any remaining suffix. Apply this truncation successively. There are only 9459 resulting words, of length at most 20, including the empty word.

small.cpp checks the entire reduced set by modular integral ghosts. In smalllog the pair 156,126 is a pair of truncation sentinels. The local expansion at one is even, hence E<8·9√3 means E≤124. The cutoff at zero retains D≤155. All 4810 sentinel cases clear both cutoffs, and every other pair agrees after normalization. No order 73 occurs at zero. In particular E=64 can occur but it is accompanied by D=80.

### Another obstruction for the whole family

For the family 3^k+8 the response of any single fixed digit suffix eventually has constant normalized orders by the separation principle. The detector orders (10k+13,8k+16) diverge with k. Thus no single fixed suffix can implement this family of detector readings for arbitrarily large k. The bounded-order argument above is stronger at 737, excluding even a specially chosen suffix for just that one seed and pair. Neither obstruction excludes other ways to witness disagreement.

### Depth thirteen

For seed 737 the ordinary extension census through length 13 gives 2,391,484 words including the empty continuation. All 1,594,323 new length-13 words have positive readings with 4D=5E. The preceding 797,161 rows agree line for line with the earlier depth-12 table. Hence an ordinary first failure, if any, requires at least 14 digits. The proposed length 15 remains open. This census concerns actual digits and is independent of the bounded-order reduction above.
