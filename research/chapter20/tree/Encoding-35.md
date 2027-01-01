# Four digits to return, one bit to remember

Research notes. These are mathematical arguments with finite computational certificates, pending independent and Lean review. The preceding notes and dependencies are in D/Beyond-35.md. We retain their seed estimates, scalar leading terms and graph soundness as inputs.

Words are read in extension order, retaining zeros. Each test is a local order of the Witt response at zero (D) or one (E). The strict boundary for 35 requires D/10 = E/8 at every prefix. A length-n cylinder has diameter 3⁻ⁿ. For 34 the input is 00w and the factors 2 and 17 receive w without padding. A complete factor history means the four raw orders at every prefix, with the same stop positions. It does not include polynomial coefficients.

## 1. The first digit fails permanently

Take the two inputs 122221111222 and 122222222111. They share the first five digits. At each stop, including the twelfth, their four factor readings are identical. The product readings are identical through eleven. Then the factors give (2442,2442) and (7308,8748) on both sides. The product gives (9792,9792) and (9798,9800). The file proof lists positions, four common factor readings, then the two product pairs. The direct ghost calculation in confirmation uses the same basic polynomial arithmetic as the census but bypasses its specialized final two updates and tree traversal.

The census groups words recursively by the previous history class and the four current orders. This is exact by induction. No hashes are used as a substitute for equality. At depths 8 to 12 respectively, the numbers of conflicting classes are 1,1,5,6,24 and of conflicting unordered pairs are 4,4,32,48,488. All earlier counts vanish. Two classes at 12 retain eight pairs after the first-digit flag, even for the Boolean verdict. Any observation of only the first five digits fails on the displayed pair, regardless of bit count.

The flags [digit 6 = 1] and [digit 7 = 1] each resolve every conflict through depth 12, for the full pair of orders. Before the selected digit arrives no bit is needed. These are the only working positions among single fixed tests [digit j = 1] available by the first ambiguity at depth eight. Thus one bit is necessary and sufficient in the finite problem. Unlimited sufficiency on arbitrary words is open.

### Infinite persistence and a restricted decoder

Write a local triple (d,u,v) for the actual order of the first coordinate and lower bounds u·3ʰ, v·3ʰ at coordinates 2h+1, 2h+2. The seed bounds and update are in D/Beyond-35.md, Sections 5–6. Z means u≥3d and v≥4.5d. Two zeros from Z give the high-contact entry. Whenever u,v>d and v≥1.5d, two zeros preserve d and give Z. Indeed the first zero gives u' = min(v,3d)>d, v' = min(3u,3u')>3d. The second gives u''=3d and v''>3d, with the stronger v''≥4.5d if u'≥1.5d. We check this last requirement explicitly in the computations below. The bare strict inequalities alone guarantee Z after at most three zeros.

For the new pair the final triples in proof all have u,v>d and min(v,3d)≥1.5d. Four zeros therefore preserve all orders and reach high contact. Follow both by the same infinite path in the expanded graph of Section 2. Identical multipliers at the six places preserve the factor equality and the product split forever. These common tails have dimension greater than 0.980749847060. Multiplication by a fixed positive scale and adding a finite prefix do not reduce the address dimension.

For a restricted positive result, allow any eleven digits, then five zeros, then any graph path. At the twelfth stop, which ends in zero, tail.py checks all 177147 cases for D₂, D₃₄ and E₃₄. Four further zeros preserve the three orders and reach high contact. Hence the sixth bit and the factor histories determine the product forever on this family. After stop 16 multiply both known product orders by D₂(current)/D₂(16). This argument even allows two different tails in the comparison. Only the denominator and numerator of this ratio need be read from the factor at these two stops. The initial 12-stop lookup uses the full factor history. The same conclusion holds for a fixed shorter initial length followed by five zeros, using the shorter census. No claim is made for words without the specified reset.

## 2. An arithmetic block code for 35 and 7

Let f(w) be the formal order from [X]. The entry representing 35 after 000 also models D and E of 5 and 7 after 0 and E of 7 immediately. Their orders in units 10,8,4,4,4,4,4 respectively agree with f at every prefix in the certified graph. The entry has positive-coordinate bounds 4.5,9 in units of the current first order and first positive order strictly above 5. See the earlier common-path proof.

### Additional contact tests

We added 64 tests and their sign reflections. For each nine-digit word w in ready, the exact polynomial of the first output through doubled weight 2f(w) consists only of ±X^f(w), with input weights (2,9,18,27,54,81,162,243,486,729). D/extract.cpp computes this from independent variables using the integral ghost equations. The maximum cutoff is 234, below the weight of the final coordinate omitted in the text format. All proper prefixes are already certified from the entry. The updated triples check that two zeros reach Z without changing d, then another two return to the high-contact entry. Reflection uses simultaneous negation of the digits and of the residual.

gain.py keeps every pending match started at an actual high-contact entry. It retains the original graph edges. At a missing edge it permits one of the 128 proved completions, requiring four zeros next. Entering the high-contact state restarts the original rules. The result has 65204 reachable states. The full graph is deterministic in digits. At length 12 the certified count rises from 473981 to 474493. A missing edge is not a counterexample.

### Rate and guard

On the original 64819 states, 64801 accept 0000 as a return to entry. The other 18 accept 1000. In the expanded graph the corresponding counts are 65120 and 84. No shorter maximum length works for this exact state return, and no single four-digit word works for every state. These are properties of this certificate. The underlying arithmetic might permit cheaper returns.

For counting, merge states with the same language of permitted finite continuations by refining the partition into live states and one rejecting sink. Successive classes compare the three successor classes in digit order. At stabilization this is exact by induction on continuation length. There are 867 classes including the sink. The encoder retains the original states to choose the guard.

With M counting live labeled transitions on the quotient and v=M^96 1, componentwise integer comparisons give

    2.93722081746447 v ≤ Mv ≤ 2.93722081746451 v.

This yields 0.980749847060 < dim_H(graph) < 0.980749847061 by rational logarithm bounds. For the lower estimate assign outgoing labels probabilities proportional to the weight of the target. Telescoping bounds a cylinder mass by a constant times the lower growth factor to power −n. For the upper estimate iterate the upper inequality and cover by length-n cylinders. Only the lower estimate transfers to the whole strict boundary.

For a payload length n, enumerate permitted words lexicographically using the exact suffix counts. Write k=floor(log₃(count)). Unrank a k-trit message as an n-digit path and append its four-digit guard. The decoder reverses the rank and checks the guard. At n=1024 this encodes 1004 trits in 1028 digits. The rate tends to the graph dimension. This also proves that the present graph by itself cannot prove dimension one, even with an optimal encoder.

### A separate reset test beyond the graph

common.py checks all 797160 nonempty words through length 12 using the earlier tables one, three, D/m12 and D/pure12. At every stop the seven orders agree in the stated units. The triple from the high-contact bounds satisfies 3d<4u and 3d<2v. If u>d, two zeros reach Z, with the last bound checked in the code. Otherwise D/diag.py traces the leading term of the first positive coordinate and proves sharpness of u by strict comparison, including the carry bound. A sign then gives order u since u≤d<2d. The new triple has u'≥1.5u and v'≥3u, so one zero gives Z. Append two more zeros in either case. At depth 12 this uses 1000 on 15556 words and 0000 on the other 515885. Thus all 531441 words have a continuation into the common infinite tree, including 56948 outside the new graph's length-12 language. This is a one-time result on the actual inputs. The finite tables do not prove the same identities after every return.

The extremal d/u ratios at even depths 4 through 12 are 13/12, 29/24, 61/48, 125/96, 253/192. The complementary memory law explains a family approaching 4/3 from below. Take k alternating sign-zero blocks followed by the opposite pair. The terminal order is 8·2^k−3 because there is no repetition. The odd bound is 6·2^k by the tied pair calculation. Global extremality at larger depths is open.

A sufficient route to dimension one is now explicit. For arbitrarily large n certify, uniformly from the high-contact entry conditions, 3^(n−o(n)) different length-n words with every intermediate multiplier common and either of these four-digit returns valid. Concatenation gives dimension at least log₃(count)/(n+4). The unresolved part is the uniform count, not the cost of these guards.

## 3. A second contact threshold

For a Z input r=(X,J,K,L,M,…) normalize the valuation by v(X)=1. Denote by F the first coordinate after the word indicated. Use the Laurent field and put

    A = F1022 / X⁴            B = F10110 / X⁴
    C = F102011 / X²⁰         D = F101222 / X²⁴
    H = X⁴K + X⁹ − X⁶J + J³ − L.

The previous calculation gives A,B,C,D = H + terms of order at least 9.5. It also gives A−B = X¹⁰ + terms of order at least 10.5. Thus if v(H)<9.5 all four normalized orders coincide. In the remaining case v(H)≥9.5 forces v(K)≥5, since X⁴K would otherwise be the only term below nine. Write t=J/X², which has order at least one. Two further identities hold in that region.

    C = (1+t+t²)A − X¹² + O(12.5)
    D = (1−t+X²)B − X¹² + O(12.5)

To verify, solve the displayed definition for L, substitute into the four previously computed independent-coordinate polynomials, and reduce modulo 3. With weights (1,3,5,9.5,13.5,27,40.5,81) on X,J,K,H,M and the remaining coordinates, contact.py shows that each corrected difference has just −X¹² through weight 12. The input polynomials are retained through weight 41 before division, so omitted terms have order strictly above 12 even after division by X²⁴. The substitutions do not lower the old weights. The O notation always allows higher order or zero.

The multipliers are units. Thus A and C have equal orders below 12, and if either exceeds 12 its partner has exactly 12. The same holds for B and D. At most one pair can have a member above 10, by the first difference. Within that pair at most one can exceed 12. This is a local separation theorem for the four tests. It does not itself control the number of later contacts.

In particular at 35 after the first zero, the earlier orders v(H)=9.4 and 10 put the two places on opposite sides of the first comparison. At one, A and B have orders 10 and 11, so the new result predicts the orders 10 and 11 for C and D as well, explaining the observed 30 and 35 before dividing out their powers of X.

## 4. A prediction about the gap for 34

The two length-12 witnesses share 12222. Follow this prefix by 1111, then zero or more alternating pairs 22,11,22,11,…, then three copies of the sign opposite the most recent sign. For the other witness negate only the suffix after 12222. At lengths 12,14,16 the four factor histories match at every stop and the product agrees until the last stop. With n the length and B=40·3^(n/2−1)+72, the two final pairs are

    (B,B) and (B+6,B+8).

The successive B values are 9792, 29232, 87552. The length-16 prediction was recorded before that pair was evaluated, after testing a different length-16 guess that did not preserve factor histories. Direct ghost evaluation confirmed all four predicted product orders and the common factor histories. Only length 12 was exhaustive. This is a conjectured family, not an induction. The difference vector (6,8) equals the initial order pair of 17. The evidence alone does not establish causality. At length 18 the formula predicts (262512,262512) and (262518,262520).

A useful next distinction is between recovering an orientation from a fixed digit and recovering one from a coefficient measured later. The sixth digit separates the two orientations of this proposed family by construction. A proof for this family would still leave other continuations to investigate.
