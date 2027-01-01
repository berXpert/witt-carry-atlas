# Zero, 89 and the fifth digit

Exploratory research. The finite census is exhaustive at the stated widths. The proofs use the previous local estimates and the certified graph as research inputs. No new Lean verification. See the included earlier notes, especially Prime-stories.md, Conservation.md, Encoding-35.md and D/Background/Minimum.md.

## 1. Two arithmetic families crossing at 89

Words run low digit first. At width five, the readings D and E are local orders at zero and one. A stop passes if both orders have scaled by the same factor from the original values. A strict word passes at every prefix. The seed 121 has initial E=0 and is excluded from ratio comparisons. The full 243 × 9841 table still records its raw orders.

11, 23 and 89 are linked by 23=2·11+1, 89=8·11+1, and 23·89=2047=2¹¹−1. Inside the same universe the primes of the form 22k+1, 1≤k≤10, are 23,67,89,199. The equality 89=3⁴+8 adds a different connection, this time to 35=3³+8. At width five their words are 22001 and 22010. Both start with (10,8), yet 35 first fails on 11, while 89 passes every word of length six.

| Seed | Digits | D,E | Strict words at depth eight |
|---:|---|---|---:|
| 11 | 20100 | 4,4 | 6561 |
| 12 | 01100 | 5,12 | 6553 |
| 22 | 11200 | 6,6 | 6557 |
| 23 | 21200 | 6,8 | 6557 |
| 44 | 22110 | 12,12 | 4365 |
| 45 | 00210 | 4,18 | 4365 |
| 67 | 11120 | 12,18 | 4365 |
| 88 | 12001 | 8,8 | 6555 |
| 89 | 22001 | 10,8 | 6549 |
| 176 | 21102 | 12,36 | 1061 |
| 177 | 02102 | 8,24 | 6561 |
| 199 | 10112 | 12,36 | 1467 |

89 has exactly four minimal failing prefixes through depth eight, all of length seven. Two are 1111111 and 1211111, with raw readings (684,548). The others are 2221112 and 2222112, with (684,580). Each rules out three descendants. For each of the first two words only 89 among the 242 eligible seeds fails on the final digit after passing all earlier stops. Its strict class contains 50 seeds at depth six and just one at seven. The related seed 170=2·81+8 first fails on the four sign-reversed words. Its two pairs of terminal readings are (684,548) and (684,576).

### Why 684, 548 and 580 occur

Regard 89 as 2200 followed by a 1. The four failures become eight-sign tests from 2200. At zero this starting residual has first order 5, odd and following even bounds 18Q,36Q with Q=3^h, and J (coordinate 1) has exact order 18. To check the bounds, start at 22 with (5,6,12), then 220 with (5,12,18). The next zero gives positive even bound 36. At index 1 the formula J'=K−XJ(X+J) gives at least 18. Higher odd bounds follow from the 36 bound and the shifted input. At one the corresponding initial triples are (4,6,12) and (4,12,18), again giving bounds 18,36. The exact contact measurements are in contact4.

At zero the independent-variable ghost expansion with doubled weights (10,36,72,108,216,324,648,972,1944) has first term ±X^126 J³ for all four words. Its order is 126·5+3·18=684. At one, d=4. For 11111111 and 11211111 the leading monomial is X^137 by the old high-contact calculation, giving 548. For 12221112 and 12222112 contact C+ has order 30 from contact4. The previous minimum gives min(126·4+3·30,145·4)=580. This explanation uses ternary placement. No assertion that congruence modulo 11 alone forces the behavior is needed.

## 2. A digit rule for the square

Take either low word 21 or 12 (the numbers 5 and 7). Insert k zeros and a sign b=±1, then append two observation zeros and one of W+ = 12221112 or 12222112, W− = 21111221 or 21112221. Let σ be the first sign of W. Here k=1 gives the old square; k=2 gives the new one.

At the point just before b let X,J,K,L denote residual coordinates 0 to 3. Normalize by d=v(X). The Z lower weights are 1,3,4.5,9 and so on. After b00 call the first two coordinates Y,I. Then v(Y)=2d. With Cσ=Y⁵+(1+σY)I the symbolic calculation jets.py gives in characteristic three

    Cσ = b·[σ=b] X¹² + X⁸K + terms of normalized order ≥13.

Here [σ=b] is 1 or 0. It follows that the orientation is selected by the top sign. For the matching sign the normalized order after W is 144 in Y units. For the opposite sign it is min(126+3(8+v(K)/d)/2,145) if v(K)/d<5 away from the tie 14/3; it is 145 if v(K)/d≥5. This follows by applying the contact theorem after b00, whose output has the required positive weights. The tie requires a separate coefficient check.

For the low words at k=1 the previous square calculation gives (1152,1152) versus (1158,1160), in that order for b=1 and reversed for b=−1. For k≥2 the seed bounds (4,6,12) after 21 or 12 give (4,12,18) then (4,12,36). Each additional zero maintains these lower bounds. Consequently v(K)/d≥9, so the opposite sign saturates at both places. Both orders after b are 8. Thus at every k≥2, the square based on 3^(k+2) has readings (1152,1152) and (1160,1160), with order reversed by b. Direct confirmation at width five is in padded for 86,88,167,169. The old numbers padded out to five digits are different inputs.

The same calculation applies to low 22 with k≥2: the first orders after b are (10,8), and the two results are (1440,1152) and (1450,1160), reversing with b. Both scale. This is a statement about the specified padded tests. It is consistent with the unpadded failures of 89 in Section 1.

## 3. Information across two zeros

The following calculation extends the old graph at unresolved transitions. Use the rooted sign coordinates of Conservation.md and the polynomial column P=(P₁,P₂) in D/Background/Witt-primes.md. Begin in an enhanced Z state with orders at least 3Q and 6Q on odd and following even coordinates in units of the first order. The old high-contact entry suffices. After a positive odd number of signs write X,J,K,L for the four actual coordinates, now normalizing v(X)=1. The sign state is β, initially the first digit, updated to β−a for each subsequent pair a,c. The prior column estimates give

    K = X³ + O(4.5),   L = βX⁶ + O(7),   J = βX² + E.

Here E has order at least 7/3. For L use the cube of the rooted second slot. In the perfect closure write r_i=(1−3^(−i))/2, P₁=1+Σ c_i z^i and P₂=Σ d_i z^i. With the old reference variable U of order one,

    X = U(1+Σ c_i U^r_i) + O(1.5)
    E = U² Σ d_i U^r_i + O(2.5).

Adding a single zero in the odd state restores the enhanced Z bounds, since u≥2, v≥3 there. A second zero gives at least the contact weights for W. In these last two sentences u,v are the tail bounds of the triple, not valuations. The odd-run polynomial description starts again at the next sign.

For the two-zero output Y,I, odd.py expands the contact through weight 6.5. In X units

    Y⁵+(1+σY)I = −X²K+X⁵+L+XJK−σX³K+O(6.5)
                 = (2β−σ)X⁶ + X⁴E + O(6.5).

Thus σ≠−β gives scale 144. For σ=−β the two leading parts of the old W expansion combine as

    F = X^138 (E³ + X⁷) + O(145.5).

Indeed Y−X has order at least two, I has order at least five and the discarded contact error is cubed. Interpreting X^(7/3) in the perfect closure, the terms of E+X^(7/3) below order 5/2 are exactly the coefficients of P₂+zP₁: in X^(7/3) the first new exponent is 1/3, then 1/3+r_i/3=r_(i+1). The other powers of the correction have relative order above the cutoff. If j is the first positive index of P₂+zP₁ with nonzero coefficient, the order of F is exactly

    144 + 3 r_j = 145.5 − 3^(1−j)/2.

In particular j=1 gives 145 and j=2 gives 145⅓. The graph needs only a uniform value below 145.5. If the test vanishes at every retained index the new edge is omitted. This is not a failure verdict.

### Entropy of this test

Equivalently the exceptional slope is P₂/P₁=−z. Under fair independent sign choices, at fixed precision m the chain on β and the slope modulo z^(m+1) tends to the uniform distribution as proved in Prime-stories.md. Conditional on the matching sign state, the unresolved share for this one test tends to 3^(−m). The probability of the exact exceptional slope tends to zero by letting m grow. This result concerns the endpoint of an unrestricted random sign run. It does not give that distribution conditional on earlier survival or for short runs between random zeros.

### Counting certificate

The code uses the prior labeled graph larger.npz, first minimizing with the high-contact entry marked separately. It tracks the odd-run sign state and the slope modulo z^(m+1), with the update

    R' = (R + z b(l + cbR)) / (1 + z(l + cbR)),
    b=β−a, l=a−cb².

Only runs starting from a certified enhanced Z state are tracked. An unmatched run can always restart at the marked entry. The W prefix is tracked separately after the two zeros. Existing edges take priority. For a newly decidable final digit the seven earlier relative orders from the two-zero input are 2,4,6,15,18,36,54 as in the prior graph. The triple update and D/diag.py certify the final odd bound 162 is sharp and the even bound is 324. The final first order m' lies in [144,145.5). A following zero retains m' and gives bounds 324,486. A following sign reads 162 and gives the same bounds. Either way a zero then reaches Z and two further zeros reach the entry. This proves the recovery branch used by bridge.py.

At slope precision five the graph has 22020 reachable states. With M the live adjacency matrix and v=M^160 1, exact integer row ratios in slopelog give Mv≥2.93722196622741 v. Choosing each outgoing label with probability proportional to the target weight bounds cylinder masses by a fixed constant times 2.93722196622741^(−n). The rational logarithm comparison gives

    dim_H S₃₅ > 0.9807502030602.

This improves the old lower bound. The construction does not imply convergence to one. The loss per short run and the other unresolved contact families remain open.

## 4. Two, the twins, and the prime census

At width four the new audit compares both local orders of 2 with 2f(w) from the formal reference [X] at all 797161 stops through length twelve. No discrepancy occurs. The earlier four-coordinate estimate at this seed places it at the high-contact entry, so the infinite graph result above also applies. Neither check proves the all-word identity.

At four-digit width 17 and 23 have the same initial (6,8). Through depth twelve the raw readings differ at many words, but exactly one endpoint verdict differs:

    220120202111     17 (3687,4904)    23 (3678,4904).

For 23 both ratios are 613. For 17 they are 614.5 and 613. The earlier prefix 22 had already failed for both. Their strict trees still agree throughout this census. Using the same triple update as for 17, 23 starts at (6,18,36) and (8,18,36): its digits are 2120, the first two give (4,6,12), the next sign gives tail bounds 12,18, and the last zero gives 18,36. The endpoint triples from after.py have first orders as displayed and tail bounds 3888,7776 at zero and 5472,10944 at one. Four zeros preserve all four orders and return to high contact. Every common graph tail then preserves the two different endpoint verdicts indefinitely. This concerns endpoint recovery after an earlier failure. The all-length strict equivalence remains open.

At five-digit width, 53 primes have 50 normalized profile classes and 25 strict classes through depth eight. The normalized profile lists both order ratios at every word even after an earlier failure. The only nonsingleton normalized prime class is {2,3,5,7}; a fifth zero changes the problem from the 81-seed board. The minimum number of fixed endpoint probes of length at most eight to identify the 50 classes is four. One set is 20102011, 21111221, 1111221, 2221112. probes.py keeps one copy of each equality partition on class representatives (154 choices) and intersects their collision masks exhaustively through size three before finding a four-probe solution. Full profile counts at depths zero through eight are 1,24,44,44,44,44,44,46,50. On all 242 eligible seeds they are 1,76,182,186,190,191,195,207,222.

All results here are at the specified seed width. In particular the five-digit entry 35 is the four-digit seed after an extra zero. The strict dimension bound uses the original four-digit seed and its safe opening 000.
