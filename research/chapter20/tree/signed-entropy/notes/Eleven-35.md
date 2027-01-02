# Why 11 returns inside 35

Chapter 20 research note. The discrepancy theorem below has a computer-assisted research proof. Its finite hypotheses use the earlier two-place ghost tables. The entropy bounds concern a sufficient graph and depend for their arithmetic meaning on the prior local proofs. No Lean verification or proof of dimension one is claimed.

## I. The shifted hierarchy

Use the Atlas residual convention r=y−Vy, with V Verschiebung, S dropping the first coordinate, and [x] the Teichmüller vector. A digit a sends r to Sr+D_a(r₀), with D_a(X)=S([X]+[a])+[X+a]−[a]. Work over series in characteristic three. See the [residual identity](https://github.com/berXpert/witt-carry-atlas/blob/main/exploration/residuals.md) and [local arithmetic](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter20/tree/astra-zero-memory/arithmetic.md). The formal initial residual is [x]. The two actual initial residuals are taken after 2201000 in low-first order. For the 228 distinct length-12 stems in the first twelve columns of special, let d=ord r₀ at the endpoint at the chosen place. In this section orders are in units of d, unless specified.

Write R_j=ord r_j/d and Δ_j=r_j−r_(j−2)³, with D_j its normalized order (distinct from the scalar operator D_a). Then

    R₂=5, R₃=9, R_(j+2)=3R_j  for j≥2,
    D₃=11,
    D_j=R_j+R_(j+1)−11         for j≥4.

In particular D₄=31, D₅=61, and D_(j+2)=3D_j+22 for j≥4. The leading coefficient from j=4 onward alternates, starting with the leading coefficient of r₀. This is an all-coordinate result for a specified finite set of stems. The frozen predictions 637 and 1123 were separately confirmed for 110012220210 at formal orders 171990 and 303210, with coefficients 1 and 2. The proof does not use those two predictions as inputs.

### 1. Removing an entire source of inherited terms

Put w=(1−3V)r. In characteristic three 3V=V²F where F cubes the coordinates. Thus w is a Witt subtraction, while Δ is ordinary subtraction in the coefficient ring. They have very different orders. After a digit, with X the incoming first coordinate,

    w' = Sw + B_a(X),     B_a(X) = 3[X]+(1−3V)D_a(X).

Indeed Sw=Sr−3r since the subtrahend has zero first coordinate. Also r=[X]+VSr. This is the key cancellation.

Here are reproducible bounds for B. For a sign use the integer lift ±1. A normalized ghost means ghost j divided by 3^j. Write F_j=((X+a)^(3^j)−a^(3^j))/3^j. The scalar D_a has normalized ghost H_j=F_j−F_(j+1)+X^(3^(j+1))/3^(j+1). For j≥1 the normalized ghost of B is

    4F_j − F_(j+1) − 3F_(j−1) + X^(3^(j+1))/3^(j+1).

The constant and linear dependence on 3^j in the binomial product both cancel. The resulting coordinate order bounds L_j in X units, starting at j=0, are

    2, 3, 9, 21, 27, 81, 189, 243, 729, 1701, 2187,
    6561, 15309, 19683, 59049, 137781, 177147.

For j=1 through 16, verify11.py tests every 1≤k<L_j by verifying 12 binom(3^j,k)−binom(3^(j+1),k)−27 binom(3^(j−1),k) is zero modulo 3^(j+2). The sign factor is common. It strips powers of three before modular division. At j=0 the first coordinate is −aX².

For j≥17 take L_j=3^(floor((2j−3)/3)+1). In F_j the coefficient up to sign is the product of (1−3^j/i) over 1≤i<k divided by k. For 2≤k<L_j, put m=floor(log₃ k). Each surviving term uses at least two factors of positive degree, so its valuation is at least 2(j−1−m)−m≥1. The case k=1 cancels exactly. To pass to coordinates, the prior lifted coordinate at index i is a multiple of X^L_i plus a multiple of three. Raising to 3^(j−i) preserves congruence modulo 3^(j−i+1), and L_j≤3^(j−i)L_i. This proves the coordinate bounds by induction. For a zero, B₀=[X]+V[X³]−V²[X³] over the field. Use the three separate summands with costs 1,3,3, and ∞ thereafter before closing under carries.

### 2. Checking the finite hypotheses

For the formal input w=[x]−V²[x³]. For the actual place zero before the seed, r=D₁(s)−[s], so w=B₁(s)−3[s]−[s]+3V[s]. At the second place after the first digit 2, use Y=−S([1]+[s])−S([1]+[−s]). The incoming auxiliary residual R=Y−VY=−D₁(s)−D₁(−s) has (1−3V)R=−B₁(s)−B₁(−s). The actual residual there is SR+[Y₀] with Y₀ of order two. These identities follow by expanding the suffix at 1+s using 3[1]=V[1]. The corresponding initial w is S((1−3V)R)+B₀(Y₀). The code uses a weaker cost 3 at auxiliary index 2. seed11.cpp checks the early first-coordinate orders.

Propagate lower bounds A on w by taking the smaller of A_(k+1) and the scalar cost at k times the first order. Close from left to right by also taking three times the preceding output bound. This follows from Witt homogeneity with weights 3^i. Only after closure, insert the measured first-coordinate order. Tables F,D,E give 1,009 stops per input, with scales 1,10,4 respectively. At the second place the stored variable has twice the original valuation, so the physical scale is 8.

Write p for the residual just before the final zero and x=p₀. Every stem ends in zero with ord x=d. The first six lower bounds for (1−3V)p, in d units, verified in all three inputs, are

    1, 3/2, 4, 5, 79/6, 190/6.

At the endpoint w₂,w₃,w₄ have lower bounds 3,9,27. For j≥5 the verified bounds strictly exceed T_j, where T₄=31, T₅=61, T_(j+2)=3T_j+22. Here is why the tail check is finite. Initial raw scalar costs satisfy L_(j+3)≥9L_j from 17 onward. Closure C_k=min over i≤k of 3^(k−i) times the raw cost at i preserves this growth from 19 onward. Indeed in C_(k+3) indices i≤k gain 27, and for i>k compare to i−3≥17. Shifting drops the threshold by one and closure adds at most two. Thus after initialization and at most 19 digits the threshold is at most 38. The formal initial tail is infinite in cost. The code checks the inequalities up to 40 including the stronger bound above T_j+11 at 38,39,40. Since T_(j+3)+11 is less than nine times T_j+11, the induction closes. Finite sentinels only weaken the inequalities inside the computed range.

### 3. Where the eleven comes from

At the last zero set b=p₁ and X=r₀=x+b. Write J=r₁ and K=r₂. The input tables verify ord(J−X³)=11/3 and ord(K+X⁵)>5. Since w before the zero has second-index coordinate p₂−x³ of order at least 4, and J=p₂−xb(x+b), the bound ord b≥3/2 forces ord b=5/3. In fact the term −x²b must give the observed order 11/3. Put t=b/x, of order 2/3. Thus J/x³=1−t+terms of order above 2/3.

For clarity, use arbitrary integral series lifts of the coordinates and compare normalized ghosts modulo three coefficient by coefficient. Congruent lifts produce the same normalized ghost modulo three because the 3^h power gains h digits of precision. In the following identities individual quotients may have denominators. Combine their numerators before reducing. Choose the lift X=x+b. Use simultaneously

    r = V²F r + w,         w = U+B₀(x),      U=S((1−3V)p).

At j=3 through order 13 the only contribution from U+B₀ is −x⁹/3. All U costs exceed 13 after raising to their required powers, by §2. Subtracting the V²F term on the left gives

    Δ₃ = (X⁹−x⁹)/3 = x⁹(t³+t⁶)   through order 13.

Here K³ costs 15 and J⁹ costs 27. This gives D₃=11. At j=4 through order 31, U contributes nothing and the corresponding term from B₀ is −x²⁷/9. The result is

    Δ₄ = (X²⁷−x²⁷)/9 − J⁶ Δ₃ − J³ Δ₃²    through order 31.

The dropped cubic Δ₃³ costs 33. The binomial contributions through this precision are x²⁷(t³+t⁶). The second term before subtraction gives x²⁷(t³+2t⁶), since (1−t)⁶ begins 1+t³ in the field. The third gives x²⁷t⁶. Consequently the t³ terms cancel and the surviving coefficient of t⁶ is 1 modulo three. Thus Δ₄ begins with x²¹b⁶ at order 31. Its coefficient is that of x because the two leading coefficients are signs.

### 4. The infinite step

For j≥5 compare normalized ghosts of r and V²F r using the same lift of each lower r_i on both sides. The earlier-coordinate differences for 2≤i<j occur as

    (r_i^(3^h) − (r_(i−2)³)^(3^h))/3^h,     h=j−i.

At i=j−1 the first term of the binomial difference is r_(j−3)^6 Δ_(j−1). All higher terms have greater order. Every lower i≥3 costs at least D_i+(3^h−1)R_i, since the inherited and actual terms have the same order. For h≥2 these bounds exceed T_j. Indeed delaying one more step multiplies the cost increment by three, while successive R ratios are strictly less than three. For i=3 the first comparison is 11+8·9=83>61. For i=2 the lower bound is 3·3^(j−2), already 81 at j=5. The first two coordinates cancel against w₀,w₁. All terms from w of index at least two cost more than T_j by §2 and cubing. These comparisons discard entire low-degree coefficient ranges before reducing, so divisions by three introduce no hidden low-order terms.

It follows that the first new term is

    Δ_j ∼ −r_(j−3)^6 Δ_(j−1),    D_j=D_(j−1)+2R_(j−1).

This order exceeds 3R_(j−2), so R_j=3R_(j−2) continues. The sixth power preserves unit sign and the minus sign reverses it. Now R_(j+2)=3R_j gives the conserved quantity

    R_j + R_(j+1) − D_j = 15+27−31 = 11    (j≥4).

Hence subtracting the inherited cube reveals exactly the same deficit at every subsequent scale. Tripling a quantity with fixed deficit 11 adds 22 to the tripled reading. No prime-divisibility hypothesis is required.

### 5. Relation to the old 72

For the earlier six probes, normalized by d, A=45+3δ and B=39+δ where δ is the normalized excess of K+X⁵. The prior local jet argument gives 3B−A=72. Here 45=R₆ and 39=R₃+2R₄. Therefore

    3B−A=3R₃+6R₄−R₆=R₅+R₆=D₅+11.

The old probe invariant and the new shifted discrepancy are equal on this family. The old probe identities are inherited hypotheses for this comparison only. The discrepancy proof does not use them. This identity supplies no general link to divisibility by eleven or to unrelated occurrences of 22.

## II. The 88 omissions

All words here extend 2201000. From state 215 reached by six ones in m4.npy, exhaustive traversal finds 88 missing length-15 continuations. They account for 691 distinct stops including the empty word in the formal replay. Grouping by the next three digits after the six ones gives 010 or 020 together (8), 110 (24), 200 (24), 201 (8), 210 (24). This is a census of missing certificates. Only the formal orders of these 88 have been replayed in this investigation.

The full formal order record through digit 20 has nine values. Five classes of eight need no additional information to recover the last order. Index digits from one after 2201000. Let a=+1 for digit 10 equal to 1 and −1 for 2. Let b=+1 when digits 12 and 18 agree and −1 otherwise. On the four ambiguous classes the following exact lookup uses the order at digit 17 to distinguish the classes within that subset.

|Order at 17|Count|Last order|
|---:|---:|---|
|9864|16|111498+264b|
|9072|16|103113+459b|
|7290|8|67176+108a|
|5832|8|68076−1944b+36ab|

Two binary probes are sufficient and necessary in the worst case because the last class has four distinct answers. Conditional on the entire earlier order record and uniform sampling of the 88, the entropy is (16+16+8+16)/88=7/11 bits. Flipping a at fixed b in the last class shifts the answer by 72 in absolute value. No derivation ties this further numerical observation to §I. The two-place survival and the minimum number of arithmetic edits for these words are open.

## III. Ordinary interruptions

The input m4.npy is the 9,718-state graph from Eight-35. The graph is a partial deterministic ternary automaton, with a negative transition denoting missing evidence. Its arithmetic interpretation depends on the inherited and extended local arguments in that report.

To obtain a true regeneration, check language containment by exhaustive paired traversal for each nonnegative state reachable after five zeros and the zero successor of the entry state. Every such continuation language contains the entry language. Redirect every zero edge landing in this set to the entry. A finite-word induction proves inclusion in the old language. Remove unreachable states, then fold states by their zero transition and unordered pair of sign transitions, retaining multiplicities. This preserves counts at every mask, though individual sign assignments must be sampled using the original redirected automaton. The folded system has 4,974 states and 501 possible live zero destinations. It returns to entry on five zeros whenever it survives. This is a sufficient graph construction. It does not prove that the exact arithmetic state resets.

For independent zeros of probability 1/3, partition the mask into successive blocks ending at the first occurrence of five consecutive zeros, and start afresh. Let L be block length, s the number of signs, N the number of admitted sign fillings, and p=N/2^s. These blocks are independent and identically distributed. The waiting time for five zeros has mean 3+9+27+81+243=363 and exponential tails. Thus the mean number of signs is 242 and the mean number of zeros is 121. Within each block choose a uniform admitted assignment. Counting the relative weight of cylinders at completed blocks and using the negligible last incomplete block gives

    bits per sign = 1 + E ln(p)/(242 ln 2),
    joint dimension = 1 + E ln(p)/(363 ln 3).

Indeed the probability of each completed ternary word equals 3^(−total length) divided by the product of the p values. The strong law and the exponential tail give the almost-sure local dimension. The same argument at fixed typical mask gives the sign entropy.

### Computation of the expected logarithm

interrupt.py adapts the earlier renewal calculation. A run means j signs followed by one zero, including j=0. Its normalized matrix H_j counts assignments from zero destination to zero destination, divided by 2^j. Runs are independent with law (2/3)^j/3. Use the first run and a variable amount of subsequent mask information to assign a nonnegative vector v to each context, with entry coordinate 1. There are 16,690 contexts including j≥58. At a context with known j<58, average the vector of the next context over the still unknown mask using coordinatewise geometric means for a lower test and arithmetic means for an upper test. The suffix code in tree() implements that conditional distribution. Multiply by H_j and compare componentwise with v. Take the smallest lower ratio and largest upper ratio on positive coordinates, with the zero-coordinate checks of rates().

For the lower inequality, propagate a vector of possible prefix weights u. Conditional on the known context, convexity of log of a sum of exponentials gives
E log(u H_j v_next) ≥ log(u H_j geom(v_next)).
The reverse upper estimate uses concavity in v_next. A zero in the geometric mean can simply drop that summand. For j≥58 the lower support calculation verifies continuation into a coordinate positive for every next context, with mass at least 2^(−j)/2^49 relative to the current indicator. The upper ratio is at most 4. The tail uses E[j | j≥58]=60. This gives telescoping bounds on the expected log growth. Equivalently stop after a completed five-zero block in run time. Whether to include a run is decided by the preceding runs. At the start and end only the entry coordinate matters, so the potential contributes zero. Future contexts are independent of the preceding runs, giving the mean reward times 121 by summing over included runs. To justify stopping, the lower inequalities propagate positive weight on the supported coordinates, and a positive term is bounded below by 2^(−number of signs so far−49). The block length is integrable. In particular N≥1 almost surely.

The proposed arrays use floating point. The certificate verifies all ratio, mean and logarithm inequalities by integer arithmetic. Per run, E ln(p_block)/121 lies between −0.000095388984 and −0.000092567325. The outward rounded results for the redirected graph are

* 0.999931191393 to 0.999933226790 bits per sign for almost every mask.
* 0.999971057735 to 0.999971913864 in joint dimension for the specified measure.

Only the lower endpoint is used for a lower bound on the arithmetic tree. The earlier unrestricted bound >0.99997200806 still exceeds this. There is no upper bound here on the full arithmetic tree below one.

### What must be edited?

hit.py solves a different question. Uniformly propose every digit and stop at the first complete five-zero block. Accumulate the probability that all steps were admitted. Lower and upper iterations begin with zero and one, impose absorbing success at the fifth zero and failure at a missing edge, and round outward after each average. The finite inequalities enclose E p between 0.9889666866727785 and 0.9889666866824731. The first line of hits additionally stops on any earlier entry return. A failed proposal requires a change for this graph if its full length and mask are retained. It can still be arithmetically valid.

There is a useful reduction here. For any family of sufficient constructions with this same five-zero regeneration law and at least one admitted assignment per mask, put ε=1−E p. Then

    ε ≤ E[−ln p] ≤ 2 ε + ln(2) sqrt(2 E[s²] ε).

On p≥1/2 use −ln p≤2(1−p), and on the complement use −ln p≤s ln 2, Cauchy–Schwarz and Markov. Hence driving the ordinary probability of a missing block to zero is equivalent to driving the entropy loss to zero. This would prove full dimension while preserving ordinary zeros. It is a demanding criterion. With a fixed entry and this fixed block law, every individual finite block has positive probability. A genuine forbidden block would obstruct this approach. One could also vary entry cylinders or regeneration lengths, in which case the constants and prefix costs must be controlled anew.

## Replay

In a scratch directory use Python 3, NumPy, g++ with C++17 and GMP/GMPXX. Run bash verify-new.sh with assertions enabled. It checks the input tables and scalar valuations, enumerates the 88, checks their predictor, reconstructs the redirected graph from the prior m4.npy and verifies the interval calculations. GHOST=1 bash verify-new.sh additionally regenerates the long formal controls and the inherited two-place input tables. The C++ replays can take substantial time. This round reran the deep formal prediction and the 88 formal histories, and checked the existing two-place inputs rather than regenerating their entire census. The optional full replay was not run end to end. The previous Eight-35 package documents the source graph. The arithmetic arguments, including the ghost lifting proof here, remain subject to mathematical review.
